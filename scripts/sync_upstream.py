#!/usr/bin/env python3
"""Keep Adapted skills in step with their Upstream skills.

Each Adapted skill skills/<name>/ has an Adaptation record docs/adapted/<name>.md
naming its upstream repo, the skill's path there, and its Base (a readable ref plus
the commit it resolved to). Updates three-way merge each file from the Base to the
new upstream with git merge-file. See docs/adr/0001-adaptation-records-and-merge-file-sync.md.
"""

from __future__ import annotations

import argparse
import difflib
import fnmatch
import os
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

RECORD_DIR = Path("docs/adapted")
SKILLS_DIR = Path("skills")
NOTICE = Path("NOTICE")
LICENSE_NAMES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING")
VERSION_TAG = re.compile(r"^v?(\d+(?:\.\d+)*)$")
# Variables a git hook (pre-commit included) exports that would point our git
# calls at the wrong repository or index.
GIT_ENV_LEAKS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_COMMON_DIR",
    "GIT_PREFIX",
)
RECORD_BODY = """
# {name}

## Adaptations

<!-- One bullet per deliberate change to the upstream skill: what changed, then why. -->
"""


class SyncError(Exception):
    pass


# --- git -----------------------------------------------------------------------


def _git_env() -> dict[str, str]:
    env = {k: v for k, v in os.environ.items() if k not in GIT_ENV_LEAKS}
    env["GIT_TERMINAL_PROMPT"] = "0"
    return env


def git(*args: str | Path, cwd: Path | None = None, check: bool = True) -> subprocess.CompletedProcess[bytes]:
    proc = subprocess.run(
        ["git", *map(str, args)], cwd=cwd, env=_git_env(), capture_output=True
    )
    if check and proc.returncode != 0:
        raise SyncError(f"git {' '.join(map(str, args))} failed:\n{proc.stderr.decode(errors='replace').strip()}")
    return proc


def git_out(*args: str | Path, cwd: Path | None = None) -> str:
    return git(*args, cwd=cwd).stdout.decode().strip()


# --- Adaptation records --------------------------------------------------------


@dataclass
class Record:
    name: str
    upstream: str
    path: str
    ref: str
    commit: str
    exclude: list[str] = field(default_factory=list)
    body: str = ""

    def excluded(self, rel: str) -> bool:
        return any(fnmatch.fnmatchcase(rel, pattern) for pattern in self.exclude)


def _unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
        return value[1:-1]
    return value


def parse_record(name: str, text: str) -> Record:
    lines = text.split("\n")
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise SyncError(f"record {name}: missing --- frontmatter")
    end = lines.index("---", 1)
    fields: dict[str, str | list[str]] = {}
    key = None
    for line in lines[1:end]:
        if not line.strip():
            continue
        if line.startswith("  - ") and isinstance(fields.get(key), list):
            fields[key].append(_unquote(line[4:].strip()))  # type: ignore[union-attr]
        elif ":" in line and not line.startswith(" "):
            key, value = (part.strip() for part in line.split(":", 1))
            fields[key] = [] if value in ("", "[]") else _unquote(value)
        else:
            raise SyncError(f"record {name}: cannot parse frontmatter line {line!r}")
    missing = [k for k in ("upstream", "path", "ref", "commit") if not isinstance(fields.get(k), str)]
    if missing:
        raise SyncError(f"record {name}: missing {', '.join(missing)}")
    exclude = fields.get("exclude", [])
    return Record(
        name=name,
        upstream=fields["upstream"],  # type: ignore[arg-type]
        path=fields["path"],  # type: ignore[arg-type]
        ref=fields["ref"],  # type: ignore[arg-type]
        commit=fields["commit"],  # type: ignore[arg-type]
        exclude=exclude if isinstance(exclude, list) else [exclude],
        body="\n".join(lines[end + 1 :]),
    )


def format_record(rec: Record) -> str:
    lines = [
        "---",
        f"upstream: {rec.upstream}",
        f"path: {rec.path}",
        f"ref: {rec.ref}",
        f"commit: {rec.commit}",
    ]
    if rec.exclude:
        lines.append("exclude:")
        lines.extend(f"  - '{pattern}'" for pattern in rec.exclude)
    else:
        lines.append("exclude: []")
    lines.append("---")
    return "\n".join(lines) + "\n" + rec.body


def record_path(root: Path, name: str) -> Path:
    return root / RECORD_DIR / f"{name}.md"


def load_record(root: Path, name: str) -> Record:
    path = record_path(root, name)
    if not path.is_file():
        raise SyncError(f"{name}: no adaptation record at {path.relative_to(root)}")
    return parse_record(name, path.read_text())


def save_record(root: Path, rec: Record) -> None:
    path = record_path(root, rec.name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(format_record(rec))


def all_records(root: Path) -> list[Record]:
    folder = root / RECORD_DIR
    return [load_record(root, p.stem) for p in sorted(folder.glob("*.md"))] if folder.is_dir() else []


# --- Upstream cache ------------------------------------------------------------


def repo_url(spec: str) -> str:
    if re.fullmatch(r"[\w.-]+/[\w.-]+", spec) and not Path(spec).exists():
        return f"https://github.com/{spec}"
    return spec


def cache_root() -> Path:
    if override := os.environ.get("SYNC_UPSTREAM_CACHE"):
        return Path(override)
    xdg = os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache"
    return Path(xdg) / "my-awesome-copilot" / "upstream"


_fetched: set[str] = set()


def upstream_cache(url: str) -> Path:
    """A bare, blob-less clone of url, fetched at most once per run."""
    key = re.sub(r"^[a-z+]+://", "", url).strip("/").removesuffix(".git")
    key = re.sub(r"[^A-Za-z0-9._/-]", "_", key).lstrip("./")
    cache = cache_root() / f"{key}.git"
    if not cache.exists():
        cache.parent.mkdir(parents=True, exist_ok=True)
        git("clone", "--bare", "--quiet", "--filter=blob:none", url, cache)
        _fetched.add(url)
    if url not in _fetched:
        git("fetch", "--quiet", "--prune", "--force", "origin",
            "+refs/heads/*:refs/heads/*", "+refs/tags/*:refs/tags/*", cwd=cache)
        _fetched.add(url)
    return cache


def resolve(cache: Path, ref: str | None) -> tuple[str, str]:
    """Return (ref label, commit). With no ref: the highest version tag, else the
    newest tag, else the default branch."""
    if ref is None:
        tags = git_out("tag", "--list", cwd=cache).split()
        versions = [t for t in tags if VERSION_TAG.match(t)]
        if versions:
            ref = max(versions, key=lambda t: tuple(int(n) for n in VERSION_TAG.match(t)[1].split(".")))  # type: ignore[index]
        elif tags:
            ref = git_out("for-each-ref", "--sort=-creatordate", "--count=1",
                          "--format=%(refname:short)", "refs/tags", cwd=cache)
        else:
            ref = git_out("symbolic-ref", "--short", "HEAD", cwd=cache)
    proc = git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}", cwd=cache, check=False)
    if proc.returncode != 0:
        raise SyncError(f"ref {ref!r} not found upstream")
    return ref, proc.stdout.decode().strip()


@dataclass(frozen=True)
class Blob:
    mode: str
    oid: str


def upstream_files(cache: Path, commit: str, rec: Record) -> dict[str, Blob]:
    """Files of the skill at commit, keyed by path relative to the skill, minus excludes."""
    raw = git("ls-tree", "-r", "-z", "--full-tree", commit, "--", rec.path, cwd=cache).stdout.decode()
    files = {}
    for entry in filter(None, raw.split("\0")):
        meta, path = entry.split("\t", 1)
        mode, kind, oid = meta.split()
        rel = str(PurePosixPath(path).relative_to(rec.path))
        if rec.excluded(rel):
            continue
        if kind != "blob" or mode == "120000":
            raise SyncError(f"{rec.name}: upstream {path} is a {kind} ({mode}); only regular files are supported")
        files[rel] = Blob(mode, oid)
    return files


def read_blob(cache: Path, blob: Blob) -> bytes:
    return git("cat-file", "blob", blob.oid, cwd=cache).stdout


def short(commit: str) -> str:
    return commit[:7]


# --- Three-way merge -----------------------------------------------------------


@dataclass
class MergeReport:
    updated: list[str] = field(default_factory=list)
    added: list[str] = field(default_factory=list)
    deleted: list[str] = field(default_factory=list)
    conflicted: list[str] = field(default_factory=list)


def _write(path: Path, content: bytes, mode: str | None = None) -> None:
    """Write content; a mode sets or clears the executable bits, None leaves them."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)
    if mode is not None:
        bits = path.stat().st_mode
        path.chmod(bits | 0o111 if mode == "100755" else bits & ~0o111)


def _merged_mode(local: Path, base: Blob | None, theirs: Blob) -> str | None:
    """Upstream's mode, or None to keep ours when ours already differs from the Base's.
    A file new upstream has a non-executable Base, as its content merge has an empty one."""
    ours = "100755" if local.stat().st_mode & 0o100 else "100644"
    return theirs.mode if ours == (base.mode if base else "100644") else None


def _end_line(content: bytes) -> bytes:
    return content if not content or content.endswith(b"\n") else content + b"\n"


def _delete_conflict(ours: bytes, theirs: bytes, ours_label: str, theirs_label: str) -> bytes:
    return (
        f"<<<<<<< {ours_label}\n".encode() + _end_line(ours)
        + b"=======\n" + _end_line(theirs)
        + f">>>>>>> {theirs_label}\n".encode()
    )


def merge_file(ours: bytes, base: bytes, theirs: bytes, labels: tuple[str, str, str]) -> tuple[bytes, bool]:
    """Return (merged content, clean?) from git merge-file in zdiff3 style."""
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for name, content in zip(("ours", "base", "theirs"), (ours, base, theirs)):
            paths.append(Path(tmp) / name)
            paths[-1].write_bytes(content)
        proc = git("merge-file", "-p", "--zdiff3",
                   "-L", labels[0], "-L", labels[1], "-L", labels[2], *paths, check=False)
    if proc.returncode < 0 or proc.returncode > 127:
        raise SyncError(proc.stderr.decode(errors="replace").strip() or "git merge-file failed")
    return proc.stdout, proc.returncode == 0


def merge_skill(skill_dir: Path, cache: Path, base: dict[str, Blob], target: dict[str, Blob],
                base_label: str, target_label: str) -> MergeReport:
    # Checked before any write, so a refused update leaves the skill and its Base as they were.
    folders = [f"{SKILLS_DIR / skill_dir.name / rel}/" for rel, blob in sorted(target.items())
               if base.get(rel) != blob and (skill_dir / rel).is_dir()]
    if folders:
        raise SyncError(f"upstream replaces {', '.join(folders)} with a file; move the folder aside and rerun")
    report = MergeReport()
    ours_label = "adapted"
    for rel in sorted(base.keys() | target.keys()):
        b, t = base.get(rel), target.get(rel)
        if b == t:
            continue  # upstream left it alone, so ours stands, deleted or not
        local = skill_dir / rel
        ours = local.read_bytes() if local.is_file() else None
        theirs = read_blob(cache, t) if t else None
        if b is None:  # added upstream
            if ours is None:
                _write(local, theirs, t.mode)  # type: ignore[arg-type,union-attr]
                report.added.append(rel)
            elif ours != theirs:
                merged, clean = merge_file(ours, b"", theirs, (ours_label, base_label, target_label))  # type: ignore[arg-type]
                _write(local, merged, _merged_mode(local, None, t))  # type: ignore[arg-type]
                (report.updated if clean else report.conflicted).append(rel)
            continue
        base_content = read_blob(cache, b)
        if t is None:  # deleted upstream
            if ours is None:
                continue
            if ours == base_content:
                local.unlink()
                report.deleted.append(rel)
            else:
                _write(local, _delete_conflict(ours, b"", ours_label, f"{target_label} (deleted)"))
                report.conflicted.append(rel)
            continue
        if ours is None:  # we deleted it, upstream changed it
            _write(local, _delete_conflict(b"", theirs, f"{ours_label} (deleted)", target_label))  # type: ignore[arg-type]
            report.conflicted.append(rel)
            continue
        if ours == base_content:
            _write(local, theirs, _merged_mode(local, b, t))  # type: ignore[arg-type]
            report.updated.append(rel)
            continue
        merged, clean = merge_file(ours, base_content, theirs, (ours_label, base_label, target_label))  # type: ignore[arg-type]
        _write(local, merged, _merged_mode(local, b, t))
        (report.updated if clean else report.conflicted).append(rel)
    return report


# --- Commands ------------------------------------------------------------------


@dataclass
class Status:
    rec: Record
    state: str  # current | behind | ahead | unchanged | orphan
    ref: str = ""
    commit: str = ""
    changed: list[str] = field(default_factory=list)


def status(root: Path, rec: Record, ref: str | None) -> Status:
    if not (root / SKILLS_DIR / rec.name).is_dir():
        return Status(rec, "orphan")
    cache = upstream_cache(rec.upstream)
    target_ref, target = resolve(cache, ref)
    if target == rec.commit:
        return Status(rec, "current", target_ref, target)
    if git("merge-base", "--is-ancestor", target, rec.commit, cwd=cache, check=False).returncode == 0:
        return Status(rec, "ahead", target_ref, target)
    base, new = upstream_files(cache, rec.commit, rec), upstream_files(cache, target, rec)
    changed = sorted(p for p in base.keys() | new.keys() if base.get(p) != new.get(p))
    return Status(rec, "behind" if changed else "unchanged", target_ref, target, changed)


def describe(s: Status) -> str:
    rec = s.rec
    at = f"{rec.ref} ({short(rec.commit)})"
    if s.state == "orphan":
        return f"{rec.name}: record has no skill folder {SKILLS_DIR / rec.name}/"
    if s.state == "current":
        return f"{rec.name}: up to date at {at}"
    if s.state == "ahead":
        return f"{rec.name}: Base {at} is already past {s.ref} ({short(s.commit)})"
    if s.state == "unchanged":
        return f"{rec.name}: up to date at {at}; {s.ref} ({short(s.commit)}) changes no synced file"
    return f"{rec.name}: update available {at} -> {s.ref} ({short(s.commit)}): {', '.join(s.changed)}"


def pick_records(root: Path, names: list[str], every: bool) -> list[Record]:
    if every or not names:
        return all_records(root)
    return [load_record(root, n) for n in names]


def cmd_check(root: Path, args: argparse.Namespace) -> int:
    records = pick_records(root, args.skills, not args.skills)
    if not records:
        print(f"no adaptation records in {RECORD_DIR}/")
    for rec in records:
        print(describe(status(root, rec, args.ref)))
    return 0


def cmd_update(root: Path, args: argparse.Namespace) -> int:
    if not args.skills and not args.all:
        raise SyncError("name the skills to update, or pass --all")
    conflicts = False
    for rec in pick_records(root, args.skills, args.all):
        s = status(root, rec, args.ref)
        if s.state != "behind":
            print(describe(s))
            continue
        cache = upstream_cache(rec.upstream)
        base = upstream_files(cache, rec.commit, rec)
        target = upstream_files(cache, s.commit, rec)
        report = merge_skill(
            root / SKILLS_DIR / rec.name, cache, base, target,
            f"upstream {rec.ref} ({short(rec.commit)})", f"upstream {s.ref} ({short(s.commit)})",
        )
        old = f"{rec.ref} ({short(rec.commit)})"
        rec.ref, rec.commit = s.ref, s.commit
        save_record(root, rec)
        print(f"{rec.name}: {old} -> {s.ref} ({short(s.commit)})")
        for label, paths in (("updated", report.updated), ("added", report.added),
                             ("deleted", report.deleted), ("CONFLICT", report.conflicted)):
            for p in paths:
                print(f"  {label}: {SKILLS_DIR / rec.name / p}")
        conflicts |= bool(report.conflicted)
    return 1 if conflicts else 0


def _write_skill(root: Path, cache: Path, rec: Record) -> list[str]:
    files = upstream_files(cache, rec.commit, rec)
    if not files:
        raise SyncError(f"{rec.name}: no files at {rec.path} in {rec.ref} ({short(rec.commit)})")
    for rel, blob in files.items():
        _write(root / SKILLS_DIR / rec.name / rel, read_blob(cache, blob), blob.mode)
    return sorted(files)


def ensure_notice(root: Path, url: str, cache: Path, commit: str) -> str:
    notice = root / NOTICE
    text = notice.read_text() if notice.exists() else (
        "This repository includes skills adapted from the projects below.\n"
        "Each project's license covers the material taken from it.\n"
    )
    if url in text.splitlines():
        return "NOTICE already covers this upstream"
    names = set(git_out("ls-tree", "--name-only", commit, cwd=cache).splitlines())
    license_name = next((n for n in LICENSE_NAMES if n in names), None)
    if license_name is None:
        return f"WARNING: no license file at the root of {url}; add its notice to NOTICE by hand"
    license_text = git("show", f"{commit}:{license_name}", cwd=cache).stdout.decode()
    notice.write_text(text.rstrip("\n") + "\n\n" + "-" * 72 + f"\n{url}\n\n" + _end_line(license_text.strip("\n").encode()).decode())
    return f"NOTICE: added {license_name} of {url}"


def _new_record(root: Path, args: argparse.Namespace, name: str, ref: str | None) -> tuple[Record, Path]:
    if record_path(root, name).exists():
        raise SyncError(f"{name}: adaptation record already exists")
    url = repo_url(args.repo)
    cache = upstream_cache(url)
    ref, commit = resolve(cache, ref)
    rec = Record(name, url, args.path.strip("/"), ref, commit, args.exclude or [], RECORD_BODY.format(name=name))
    return rec, cache


def cmd_import(root: Path, args: argparse.Namespace) -> int:
    name = args.name or PurePosixPath(args.path.strip("/")).name
    if (root / SKILLS_DIR / name).exists():
        raise SyncError(f"{SKILLS_DIR / name}/ already exists; use adopt for a skill already adapted")
    rec, cache = _new_record(root, args, name, args.ref)
    files = _write_skill(root, cache, rec)
    save_record(root, rec)
    print(f"{name}: imported {rec.ref} ({short(rec.commit)}): {', '.join(files)}")
    print(ensure_notice(root, rec.upstream, cache, rec.commit))
    return 0


def cmd_adopt(root: Path, args: argparse.Namespace) -> int:
    if not (root / SKILLS_DIR / args.name).is_dir():
        raise SyncError(f"{SKILLS_DIR / args.name}/ does not exist; use import")
    rec, cache = _new_record(root, args, args.name, args.ref)
    if not upstream_files(cache, rec.commit, rec):
        raise SyncError(f"{args.name}: no files at {rec.path} in {rec.ref}")
    save_record(root, rec)
    print(f"{args.name}: recorded Base {rec.ref} ({short(rec.commit)})")
    print(ensure_notice(root, rec.upstream, cache, rec.commit))
    return 0


def cmd_diff(root: Path, args: argparse.Namespace) -> int:
    rec = load_record(root, args.skill)
    old = args.since or (rec.commit if args.ref else None)
    if old is None:
        proc = git("show", f"HEAD:{RECORD_DIR / (rec.name + '.md')}", cwd=root, check=False)
        if proc.returncode != 0:
            raise SyncError(f"{rec.name}: no committed record to diff from; pass --since")
        old = parse_record(rec.name, proc.stdout.decode()).commit
    cache = upstream_cache(rec.upstream)
    new = resolve(cache, args.ref)[1] if args.ref else rec.commit
    specs = [rec.path] + [f":(exclude){rec.path}/{p}" for p in rec.exclude]
    sys.stdout.write(git("diff", old, new, "--", *specs, cwd=cache).stdout.decode())
    return 0


def _lines(content: bytes) -> list[str]:
    lines = content.decode(errors="replace").splitlines(keepends=True)
    if lines and not lines[-1].endswith("\n"):
        lines[-1] += "\n\\ No newline at end of file\n"
    return lines


def cmd_compare(root: Path, args: argparse.Namespace) -> int:
    rec = load_record(root, args.skill)
    skill_dir = root / SKILLS_DIR / rec.name
    if not skill_dir.is_dir():
        raise SyncError(f"{SKILLS_DIR / rec.name}/ does not exist")
    cache = upstream_cache(rec.upstream)
    upstream = upstream_files(cache, rec.commit, rec)
    files = (p.relative_to(skill_dir).as_posix() for p in skill_dir.rglob("*") if p.is_file())
    local = {rel for rel in files if not rec.excluded(rel)}
    for rel in sorted(upstream.keys() | local):
        theirs = read_blob(cache, upstream[rel]) if rel in upstream else b""
        ours = (skill_dir / rel).read_bytes() if rel in local else b""
        sys.stdout.writelines(difflib.unified_diff(
            _lines(theirs), _lines(ours),
            f"upstream/{rel}" if rel in upstream else "/dev/null",
            f"adapted/{rel}" if rel in local else "/dev/null",
        ))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, help="repo root (default: this checkout)")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("check", help="report which Adapted skills have upstream changes")
    p.add_argument("skills", nargs="*")
    p.add_argument("--ref", help="upstream tag, branch or commit (default: latest version tag)")
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("update", help="three-way merge upstream changes into Adapted skills")
    p.add_argument("skills", nargs="*")
    p.add_argument("--all", action="store_true")
    p.add_argument("--ref", help="upstream tag, branch or commit (default: latest version tag)")
    p.set_defaults(func=cmd_update)

    for name, help_text in (("import", "copy an upstream skill verbatim and record its Base"),
                            ("adopt", "record the Base of a skill already adapted here")):
        p = sub.add_parser(name, help=help_text)
        if name == "adopt":
            p.add_argument("name", help="folder name under skills/")
        p.add_argument("repo", help="OWNER/REPO on GitHub, or a git URL")
        p.add_argument("path", help="the skill's folder in the upstream repo")
        if name == "import":
            p.add_argument("--name", help="folder name under skills/ (default: last path part)")
        p.add_argument("--ref", required=name == "adopt",
                       help="upstream tag, branch or commit" + (" the skill was adapted from" if name == "adopt" else " (default: latest version tag)"))
        p.add_argument("--exclude", action="append", metavar="GLOB",
                       help="upstream file to leave out, relative to the skill (repeatable)")
        p.set_defaults(func=cmd_import if name == "import" else cmd_adopt)

    p = sub.add_parser("diff", help="show what upstream changed, up to the record's Base or --ref")
    p.add_argument("skill")
    p.add_argument("--ref", help="diff up to this upstream tag, branch or commit (default: the record's Base)")
    p.add_argument("--since", help="older upstream commit (default: the Base in HEAD's record,"
                                   " or the record's Base with --ref)")
    p.set_defaults(func=cmd_diff)

    p = sub.add_parser("compare", help="diff upstream at the Base against the Adapted skill: its Adaptations as they stand")
    p.add_argument("skill")
    p.set_defaults(func=cmd_compare)

    args = parser.parse_args(argv)
    try:
        root = args.root or Path(git_out("rev-parse", "--show-toplevel"))
        return args.func(root.resolve(), args)
    except SyncError as err:
        print(f"error: {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
