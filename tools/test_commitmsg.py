"""Tests for commitmsg, the helper the commit-message checks share."""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import commitmsg as c


class CleanTest(unittest.TestCase):
    def test_comment_lines_go(self):
        self.assertEqual(c.clean("title\n\nbody\n# On branch x\n"), "title\n\nbody")

    def test_a_scissors_section_is_dropped(self):
        text = "title\n# ------------------------ >8 ------------------------\ndiff --git\n"
        self.assertEqual(c.clean(text), "title")

    def test_a_custom_comment_char(self):
        self.assertEqual(c.clean("title\n; note\n", ";"), "title")

    def test_comment_lines_stay_when_git_keeps_them(self):
        self.assertEqual(c.clean("# title\nbody\n", "#", strip_comments=False),
                         "# title\nbody")

    def test_subject_skips_blank_lines(self):
        self.assertEqual(c.subject("\n\n  title \n\nbody\n"), "title")
        self.assertEqual(c.subject(""), "")


class RepoTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for args in (["init", "-q", "-b", "main"], ["config", "user.name", "t"],
                     ["config", "user.email", "t@example.invalid"],  # leakscan:allow: RFC-2606 fixture identity
                     ["config", "commit.gpgsign", "false"]):
            subprocess.run(["git", "-C", str(self.root), *args], check=True,
                           capture_output=True)

    def tearDown(self):
        self.tmp.cleanup()

    def _commit(self, name, text):
        (self.root / name).write_text(text, encoding="utf-8")
        subprocess.run(["git", "-C", str(self.root), "add", name], check=True,
                       capture_output=True)
        subprocess.run(["git", "-C", str(self.root), "commit", "-q", "-m",
                        f"add {name}\n\nbody of {name}"], check=True,
                       capture_output=True)

    def test_commits_reads_a_range_newest_first(self):
        self._commit("a", "1\n")
        self._commit("b", "2\n")
        got = c.commits(self.root, "HEAD~1..HEAD")
        self.assertEqual(len(got), 1)
        self.assertEqual(c.subject(got[0].message), "add b")

    def test_commits_reads_history_as_stored(self):
        # 160/1390 MP1, 160/1420 QT2: `-m` keeps `#` lines and a scissors
        # line, so they landed and are read.
        (self.root / "h").write_text("1\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(self.root), "add", "h"], check=True)
        msg = ("# hash title\n\n# a heading\n"
               "# ------------------------ >8 ------------------------\nafter\n")
        subprocess.run(["git", "-C", str(self.root), "commit", "-q", "-m", msg],
                       check=True, capture_output=True)
        got = c.commits(self.root, "HEAD")[0].message
        self.assertEqual(c.subject(got), "# hash title")
        self.assertIn("# a heading", got)
        self.assertIn("after", got)

    def test_git_strips_comments_follows_the_editor_and_the_config(self):
        no_editor, editor = {"GIT_EDITOR": ":"}, {"GIT_EDITOR": "vi"}
        self.assertFalse(c.git_strips_comments(self.root, no_editor))
        self.assertTrue(c.git_strips_comments(self.root, editor))
        self.assertTrue(c.git_strips_comments(self.root, {}))
        cases = {"strip": (True, True), "whitespace": (False, False),
                 "verbatim": (False, False), "scissors": (False, False),
                 "default": (False, True)}
        for mode, want in cases.items():
            subprocess.run(["git", "-C", str(self.root), "config", "commit.cleanup", mode],
                           check=True)
            with self.subTest(mode=mode):
                self.assertEqual((c.git_strips_comments(self.root, no_editor),
                                  c.git_strips_comments(self.root, editor)), want)

    def test_read_message_keeps_a_hash_title_with_no_editor(self):
        p = self.root / "MSG"
        p.write_text("# hash title\n\nbody\n", encoding="utf-8")
        self.assertEqual(c.subject(c.read_message(p, self.root, {"GIT_EDITOR": ":"})),
                         "# hash title")
        self.assertEqual(c.subject(c.read_message(p, self.root, {"GIT_EDITOR": "vi"})),
                         "body")

    def test_commits_refuses_a_range_git_cannot_read(self):
        self._commit("a", "1\n")
        with self.assertRaises(RuntimeError):
            c.commits(self.root, "nosuch..HEAD")

    def test_commit_files_includes_a_deletion(self):
        self._commit("a", "1\n")
        subprocess.run(["git", "-C", str(self.root), "rm", "-q", "a"], check=True)
        subprocess.run(["git", "-C", str(self.root), "commit", "-q", "-m", "rm a"],
                       check=True, capture_output=True)
        sha = c.commits(self.root, "HEAD~1..HEAD")[0].sha
        self.assertEqual(c.commit_files(self.root, sha), ["a"])

    def test_branch_uses_the_ref_name_in_ci(self):
        self._commit("a", "1\n")
        self.assertEqual(c.branch(self.root, {"GITHUB_REF_NAME": "feature"}), "feature")
        self.assertEqual(c.branch(self.root, {"GITHUB_HEAD_REF": "pr-branch",
                                              "GITHUB_REF_NAME": "1/merge"}), "pr-branch")

    def test_pushed_range_from_the_event(self):
        self._commit("a", "1\n")
        self._commit("b", "2\n")
        base = c.commits(self.root, "HEAD~1..HEAD")[0].sha  # stand-in sha, resolvable
        with tempfile.NamedTemporaryFile("w", suffix=".json") as ev:
            json.dump({"before": base}, ev)
            ev.flush()
            spec, note = c.pushed_range(self.root, {"GITHUB_EVENT_PATH": ev.name})
        self.assertEqual(spec, f"{base}..HEAD")
        self.assertEqual(note, "")

    def test_pushed_range_for_a_new_branch_reads_head(self):
        self._commit("a", "1\n")
        self._commit("b", "2\n")
        with tempfile.NamedTemporaryFile("w", suffix=".json") as ev:
            json.dump({"before": "0" * 40}, ev)
            ev.flush()
            spec, note = c.pushed_range(self.root, {"GITHUB_EVENT_PATH": ev.name})
        self.assertEqual(spec, "HEAD^..HEAD")
        self.assertIn("HEAD only", note)

    def test_pushed_range_with_no_commits_reads_nothing_and_does_not_fail(self):
        spec, note = c.pushed_range(self.root, {})
        self.assertEqual(spec, "")
        self.assertIn("no commits", note)
        self.assertEqual(c.commits(self.root, spec), [])

    def _git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), *args], check=True,
                              capture_output=True, text=True).stdout.strip()

    def test_a_control_byte_in_a_message_does_not_cut_it(self):
        """160/1420 QT9: `\x01` was the record separator."""
        (self.root / "h").write_text("1\n", encoding="utf-8")
        self._git("add", "h")
        self._git("commit", "-q", "-m", "title\n\nbefore \x01 after the byte")
        self._commit("b", "2\n")
        got = c.commits(self.root, "HEAD~1")
        self.assertEqual(len(got), 1)
        self.assertIn("after the byte", got[0].message)

    def test_an_option_or_a_path_is_not_read_as_a_range(self):
        """160/1420 QT4 and QT14, 160/1410 NS7."""
        self._commit("a", "1\n")
        out = self.root / "written.txt"
        for spec in (f"--output={out}", "--since=2999-01-01", "."):
            with self.subTest(spec=spec), self.assertRaises(RuntimeError):
                c.commits(self.root, spec)
        self.assertFalse(out.exists())
        self.assertEqual(len(c.commits(self.root, "--all")), 1)

    def test_a_merge_s_own_change_is_read_and_a_failure_is_not_silence(self):
        """160/1420 QT5."""
        self._commit("a", "1\n")
        self._git("checkout", "-q", "-b", "side")
        self._commit("b", "2\n")
        self._git("checkout", "-q", "main")
        self._commit("c", "3\n")
        subprocess.run(["git", "-C", str(self.root), "merge", "-q", "--no-commit",
                        "side"], capture_output=True)
        (self.root / "a").write_text("changed in the merge\n", encoding="utf-8")
        self._git("add", "a")
        self._git("commit", "-q", "-m", "merge side")
        self.assertEqual(c.commit_files(self.root, self._git("rev-parse", "HEAD")), ["a"])
        with self.assertRaises(RuntimeError):
            c.commit_files(self.root, "0" * 40)

    def test_commit_files_takes_only_a_full_sha(self):
        """160/1390 MP8: nothing parsed from a log reaches git as an option."""
        for bad in ("--output=x", "HEAD", "abc123"):
            with self.subTest(bad=bad), self.assertRaises(RuntimeError):
                c.commit_files(Path("."), bad)

    def test_pushed_range_with_no_event(self):
        self._commit("a", "1\n")
        self.assertEqual(c.pushed_range(self.root, {})[0], "HEAD")


if __name__ == "__main__":
    unittest.main()
