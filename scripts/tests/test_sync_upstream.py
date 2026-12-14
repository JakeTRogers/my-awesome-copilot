"""Tests for sync_upstream against throwaway local git repositories."""

from __future__ import annotations

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sync_upstream as su  # noqa: E402

SKILL = "skills/demo"
LINES = "".join(f"line {n}\n" for n in range(1, 11))


def run_git(cwd: Path, *args: str) -> str:
    env = {k: v for k, v in os.environ.items() if k not in su.GIT_ENV_LEAKS}
    env.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.com",
               GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.com")
    return subprocess.run(["git", "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false", *args],
                          cwd=cwd, env=env, check=True, capture_output=True, text=True).stdout.strip()


class Upstream:
    """An upstream repo with a skill at skills/demo/."""

    def __init__(self, path: Path):
        self.path = path
        path.mkdir()
        run_git(path, "init", "-q", "-b", "main")
        (path / "LICENSE").write_text("MIT License\n\nCopyright (c) Upstream\n")

    def commit(self, files: dict[str, str | None], tag: str | None = None) -> str:
        for rel, content in files.items():
            target = self.path / SKILL / rel
            if content is None:
                target.unlink()
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content)
        run_git(self.path, "add", "-A")
        run_git(self.path, "commit", "-q", "-m", "change")
        if tag:
            run_git(self.path, "tag", tag)
        return run_git(self.path, "rev-parse", "HEAD")


class SyncTestCase(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        os.environ["SYNC_UPSTREAM_CACHE"] = str(self.tmp / "cache")
        self.addCleanup(os.environ.pop, "SYNC_UPSTREAM_CACHE")
        su._fetched.clear()
        self.root = self.tmp / "repo"
        self.root.mkdir()
        self.up = Upstream(self.tmp / "upstream")

    def sync(self, *args: str) -> tuple[int, str]:
        su._fetched.clear()
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = su.main(["--root", str(self.root), *args])
        return code, out.getvalue() + err.getvalue()

    def skill(self, rel: str) -> Path:
        return self.root / "skills" / "demo" / rel

    def record(self) -> su.Record:
        return su.load_record(self.root, "demo")

    def imported(self, files: dict[str, str], *extra: str) -> str:
        base = self.up.commit(files, tag="v1.0.0")
        code, out = self.sync("import", str(self.up.path), SKILL, *extra)
        self.assertEqual(code, 0, out)
        return base


class ImportTest(SyncTestCase):
    def test_copies_upstream_verbatim_minus_excludes(self) -> None:
        base = self.imported({"SKILL.md": LINES, "agents/openai.yaml": "x\n", "REF.md": "ref\n"},
                             "--exclude", "agents/**")
        self.assertEqual(self.skill("SKILL.md").read_text(), LINES)
        self.assertEqual(self.skill("REF.md").read_text(), "ref\n")
        self.assertFalse(self.skill("agents").exists())
        rec = self.record()
        self.assertEqual((rec.upstream, rec.path, rec.ref, rec.commit, rec.exclude),
                         (str(self.up.path), SKILL, "v1.0.0", base, ["agents/**"]))
        self.assertIn("## Adaptations", rec.body)

    def test_adds_upstream_license_to_notice_once(self) -> None:
        self.imported({"SKILL.md": LINES})
        notice = (self.root / "NOTICE").read_text()
        self.assertIn(f"\n{self.up.path}\n", notice)
        self.assertIn("Copyright (c) Upstream", notice)
        code, _ =self.sync("import", str(self.up.path), SKILL, "--name", "other")
        self.assertEqual(code, 0)
        self.assertEqual((self.root / "NOTICE").read_text(), notice)

    def test_refuses_existing_skill(self) -> None:
        self.imported({"SKILL.md": LINES})
        code, out = self.sync("import", str(self.up.path), SKILL)
        self.assertEqual(code, 2)
        self.assertIn("already exists", out)

    def test_adopt_records_base_without_touching_skill(self) -> None:
        base = self.up.commit({"SKILL.md": LINES}, tag="v1.0.0")
        self.up.commit({"SKILL.md": LINES + "more\n"}, tag="v1.1.0")
        self.skill("SKILL.md").parent.mkdir(parents=True)
        self.skill("SKILL.md").write_text("mine\n")
        code, out = self.sync("adopt", "demo", str(self.up.path), SKILL, "--ref", "v1.0.0")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.record().commit, base)
        self.assertEqual(self.skill("SKILL.md").read_text(), "mine\n")


class ResolveTest(SyncTestCase):
    def test_latest_tag_uses_version_order(self) -> None:
        self.up.commit({"SKILL.md": "a\n"}, tag="v1.10.0")
        self.up.commit({"SKILL.md": "b\n"}, tag="v1.9.0")
        self.up.commit({"SKILL.md": "c\n"}, tag="release-candidate")
        ref, _ = su.resolve(su.upstream_cache(str(self.up.path)), None)
        self.assertEqual(ref, "v1.10.0")

    def test_falls_back_to_default_branch(self) -> None:
        head = self.up.commit({"SKILL.md": "a\n"})
        self.assertEqual(su.resolve(su.upstream_cache(str(self.up.path)), None), ("main", head))

    def test_unknown_ref_is_an_error(self) -> None:
        self.imported({"SKILL.md": LINES})
        code, out = self.sync("update", "demo", "--ref", "nope")
        self.assertEqual(code, 2)
        self.assertIn("'nope' not found", out)


class UpdateTest(SyncTestCase):
    def test_clean_merge_keeps_adaptation_and_moves_base(self) -> None:
        self.imported({"SKILL.md": LINES})
        self.skill("SKILL.md").write_text(LINES.replace("line 1\n", "adapted 1\n"))
        new = self.up.commit({"SKILL.md": LINES.replace("line 9\n", "upstream 9\n")}, tag="v1.1.0")
        code, out = self.sync("update", "demo")
        self.assertEqual(code, 0, out)
        text = self.skill("SKILL.md").read_text()
        self.assertIn("adapted 1\n", text)
        self.assertIn("upstream 9\n", text)
        self.assertEqual((self.record().ref, self.record().commit), ("v1.1.0", new))

    def test_conflict_leaves_zdiff3_markers_and_moves_base(self) -> None:
        self.imported({"SKILL.md": LINES})
        self.skill("SKILL.md").write_text(LINES.replace("line 5\n", "adapted 5\n"))
        new = self.up.commit({"SKILL.md": LINES.replace("line 5\n", "upstream 5\n")}, tag="v1.1.0")
        code, out = self.sync("update", "demo")
        self.assertEqual(code, 1)
        self.assertIn("CONFLICT: skills/demo/SKILL.md", out)
        text = self.skill("SKILL.md").read_text()
        self.assertIn("<<<<<<< adapted\nadapted 5\n||||||| upstream v1.0.0", text)
        self.assertIn("line 5\n=======\nupstream 5\n>>>>>>> upstream v1.1.0", text)
        self.assertEqual(self.record().commit, new)

    def test_local_deletion_stands_until_upstream_changes_the_file(self) -> None:
        self.imported({"SKILL.md": LINES, "EXTRA.md": "extra\n"})
        self.skill("EXTRA.md").unlink()
        self.up.commit({"SKILL.md": LINES + "more\n"}, tag="v1.1.0")
        self.assertEqual(self.sync("update", "demo")[0], 0)
        self.assertFalse(self.skill("EXTRA.md").exists())
        self.up.commit({"EXTRA.md": "extra changed\n"}, tag="v1.2.0")
        code, out = self.sync("update", "demo")
        self.assertEqual(code, 1, out)
        self.assertEqual(self.skill("EXTRA.md").read_text(),
                         "<<<<<<< adapted (deleted)\n=======\nextra changed\n>>>>>>> upstream v1.2.0 ("
                         + self.record().commit[:7] + ")\n")

    def test_upstream_additions_and_deletions(self) -> None:
        self.imported({"SKILL.md": LINES, "OLD.md": "old\n", "KEPT.md": "kept\n"})
        self.skill("KEPT.md").write_text("kept, adapted\n")
        self.up.commit({"OLD.md": None, "KEPT.md": None, "NEW.md": "new\n"}, tag="v1.1.0")
        code, out = self.sync("update", "demo")
        self.assertEqual(code, 1, out)
        self.assertEqual(self.skill("NEW.md").read_text(), "new\n")
        self.assertFalse(self.skill("OLD.md").exists())
        self.assertTrue(self.skill("KEPT.md").read_text().startswith("<<<<<<< adapted\nkept, adapted\n=======\n"))

    def test_refuses_upstream_folder_turned_file_before_writing(self) -> None:
        base = self.imported({"SKILL.md": LINES, "references/old.md": "old\n"})
        self.up.commit({"references/old.md": None})
        (self.up.path / SKILL / "references").rmdir()
        self.up.commit({"SKILL.md": LINES + "more\n", "references": "now a file\n"}, tag="v1.1.0")
        code, out = self.sync("update", "demo")
        self.assertEqual(code, 2, out)
        self.assertIn("upstream replaces skills/demo/references/ with a file", out)
        self.assertEqual(self.skill("SKILL.md").read_text(), LINES)
        self.assertEqual(self.skill("references/old.md").read_text(), "old\n")
        self.assertEqual(self.record().commit, base)

    def test_local_only_files_are_untouched(self) -> None:
        self.imported({"SKILL.md": LINES})
        self.skill("MINE.md").write_text("mine\n")
        self.up.commit({"SKILL.md": LINES + "more\n"}, tag="v1.1.0")
        self.assertEqual(self.sync("update", "demo")[0], 0)
        self.assertEqual(self.skill("MINE.md").read_text(), "mine\n")

    def test_upstream_mode_change_applies_unless_adapted(self) -> None:
        for name in ("run.sh", "own.sh"):
            script = self.up.path / SKILL / name
            script.parent.mkdir(parents=True, exist_ok=True)
            script.write_text("echo\n")
            script.chmod(0o755)
        self.imported({"run.sh": "echo\n", "own.sh": "echo\n"})
        self.skill("own.sh").chmod(0o644)  # an Adaptation: ours drops the bit
        (self.up.path / SKILL / "run.sh").chmod(0o644)
        self.up.commit({"own.sh": "echo changed\n"}, tag="v1.1.0")
        code, out = self.sync("update", "demo")
        self.assertEqual(code, 0, out)
        self.assertIn("updated: skills/demo/run.sh", out)
        self.assertFalse(self.skill("run.sh").stat().st_mode & 0o111)
        self.assertEqual(self.skill("own.sh").read_text(), "echo changed\n")
        self.assertFalse(self.skill("own.sh").stat().st_mode & 0o111)

    def test_excluded_only_change_leaves_base_alone(self) -> None:
        base = self.imported({"SKILL.md": LINES, "agents/openai.yaml": "x\n"}, "--exclude", "agents/**")
        self.up.commit({"agents/openai.yaml": "y\n"}, tag="v1.1.0")
        code, out = self.sync("update", "demo")
        self.assertEqual(code, 0, out)
        self.assertIn("changes no synced file", out)
        self.assertEqual(self.record().commit, base)
        self.assertFalse(self.skill("agents").exists())

    def test_never_moves_base_backwards(self) -> None:
        self.imported({"SKILL.md": LINES})
        ahead = self.up.commit({"SKILL.md": LINES + "more\n"})
        self.assertEqual(self.sync("update", "demo", "--ref", "main")[0], 0)
        code, out = self.sync("update", "demo")
        self.assertEqual(code, 0)
        self.assertIn("already past v1.0.0", out)
        self.assertEqual(self.record().commit, ahead)

    def test_update_needs_names_or_all(self) -> None:
        self.assertEqual(self.sync("update")[0], 2)


class CheckTest(SyncTestCase):
    def test_reports_available_update_and_orphans(self) -> None:
        self.imported({"SKILL.md": LINES})
        self.up.commit({"SKILL.md": LINES + "more\n"}, tag="v1.1.0")
        orphan = su.Record("gone", str(self.up.path), SKILL, "v1.0.0", self.record().commit)
        su.save_record(self.root, orphan)
        code, out = self.sync("check")
        self.assertEqual(code, 0)
        self.assertIn("demo: update available v1.0.0", out)
        self.assertIn("-> v1.1.0", out)
        self.assertIn("gone: record has no skill folder", out)
        self.assertEqual(self.skill("SKILL.md").read_text(), LINES)


class DiffTest(SyncTestCase):
    def test_diffs_from_committed_base(self) -> None:
        self.imported({"SKILL.md": LINES, "agents/openai.yaml": "x\n"}, "--exclude", "agents/**")
        run_git(self.root, "init", "-q")
        run_git(self.root, "add", "-A")
        run_git(self.root, "commit", "-q", "-m", "import")
        self.up.commit({"SKILL.md": LINES + "more\n", "agents/openai.yaml": "y\n"}, tag="v1.1.0")
        self.sync("update", "demo")
        code, out = self.sync("diff", "demo")
        self.assertEqual(code, 0, out)
        self.assertIn("+more", out)
        self.assertNotIn("openai", out)

    def test_ref_diffs_from_the_base_to_newer_upstream(self) -> None:
        base = self.imported({"SKILL.md": LINES, "agents/openai.yaml": "x\n"}, "--exclude", "agents/**")
        self.skill("SKILL.md").write_text("mine\n")
        self.up.commit({"SKILL.md": LINES + "more\n", "agents/openai.yaml": "y\n"})
        # self.root is not a git repo: --ref needs no committed record.
        code, out = self.sync("diff", "demo", "--ref", "main")
        self.assertEqual(code, 0, out)
        self.assertIn("+more", out)
        self.assertNotIn("mine", out)
        self.assertNotIn("openai", out)
        self.assertEqual(self.record().commit, base)
        self.assertEqual(self.skill("SKILL.md").read_text(), "mine\n")

    def test_since_overrides_the_base_with_ref(self) -> None:
        self.imported({"SKILL.md": LINES})
        since = self.up.commit({"SKILL.md": LINES + "second\n"})
        self.up.commit({"SKILL.md": LINES + "second\nthird\n"})
        code, out = self.sync("diff", "demo", "--since", since, "--ref", "main")
        self.assertEqual(code, 0, out)
        self.assertIn("+third", out)
        self.assertNotIn("+second", out)


class CompareTest(SyncTestCase):
    def test_shows_adaptations_against_base(self) -> None:
        self.imported({"SKILL.md": LINES, "DROP.md": "drop\n", "agents/openai.yaml": "x\n"},
                      "--exclude", "agents/**")
        self.skill("SKILL.md").write_text(LINES.replace("line 3\n", "adapted 3\n"))
        self.skill("DROP.md").unlink()
        self.skill("MINE.md").write_text("mine")
        self.skill("agents/openai.yaml").parent.mkdir()
        self.skill("agents/openai.yaml").write_text("x\n")
        code, out = self.sync("compare", "demo")
        self.assertEqual(code, 0, out)
        self.assertIn("--- upstream/SKILL.md\n+++ adapted/SKILL.md\n", out)
        self.assertIn("-line 3\n+adapted 3\n", out)
        self.assertIn("--- upstream/DROP.md\n+++ /dev/null\n", out)
        self.assertIn("+mine\n\\ No newline at end of file\n", out)
        self.assertNotIn("openai", out)


class RecordTest(unittest.TestCase):
    def test_round_trip_keeps_body(self) -> None:
        rec = su.Record("x", "https://github.com/o/r", "skills/x", "v1", "abc", ["agents/**", "*.yaml"],
                        "\n# x\n\n## Adaptations\n\n- asks: because\n")
        self.assertEqual(su.parse_record("x", su.format_record(rec)), rec)

    def test_empty_exclude(self) -> None:
        rec = su.Record("x", "u", "p", "r", "c", [], "\nbody\n")
        self.assertEqual(su.parse_record("x", su.format_record(rec)).exclude, [])


if __name__ == "__main__":
    unittest.main()
