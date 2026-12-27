"""Tests for namescan (no pytest needed): `python3 -m unittest`.

Board `160/360` finding NP2, slice 5 of `320/810`. Term lists are synthetic and
written to a temp file, so no real name ever enters the repo. Exit codes and
the date flip are tested through `main` with `_utc_today` patched."""

import contextlib
import datetime
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

import namescan as n

FAKE_TERM = "zephyrquill"


def _git(root, *args, env=None):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True,
                          text=True, env=env, check=False)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.terms = self.root / "terms.txt"
        self.terms.write_text(f"{FAKE_TERM}\n", encoding="utf-8")
        for args in (["init", "-q", "-b", "main"], ["config", "user.name", "t"],
                     ["config", "user.email", "t@example.invalid"],  # leakscan:allow: RFC-2606 fixture identity
                     ["config", "commit.gpgsign", "false"]):
            _git(self.root, *args)
        (self.root / ".atelier-floor.json").write_text(
            json.dumps({"visibility": "public"}), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def _msg(self, text):
        p = self.root / "msg.txt"
        p.write_text(text, encoding="utf-8")
        return str(p)

    def run_main(self, *argv, today=None):
        out = io.StringIO()
        today = today or datetime.date(2026, 11, 10)
        with unittest.mock.patch.object(n, "_utc_today", return_value=today):
            with contextlib.redirect_stdout(out):
                rc = n.main([*argv, "--root", str(self.root), "--terms", str(self.terms)])
        return rc, out.getvalue()


class ScopeTest(Base):
    def test_a_repo_not_declared_public_is_out_of_scope(self):
        (self.root / ".atelier-floor.json").write_text("{}", encoding="utf-8")
        rc, out = self.run_main("--message-file", self._msg(f"tools: {FAKE_TERM}\n"))
        self.assertEqual(rc, 0)
        self.assertIn("out of scope", out)


class MessagePlaneTest(Base):
    def test_a_clean_title_passes(self):
        rc, out = self.run_main("--message-file", self._msg("tools: add a check\n"))
        self.assertEqual(rc, 0, out)
        self.assertIn("clean", out)
        import floor
        self.assertEqual(floor._read_advisory_count(out, "namescan"), 0,
                         "the known zero the board reads")

    def test_a_term_in_the_title_warns_before_the_date(self):
        rc, out = self.run_main("--message-file", self._msg(f"tools: {FAKE_TERM} fix\n"))
        self.assertEqual(rc, 0)
        self.assertIn("warning; blocking from 2027-05-03", out)
        self.assertNotIn(FAKE_TERM, out, "a finding never prints the term")

    def test_a_term_in_the_branch_warns(self):
        _git(self.root, "checkout", "-q", "-b", f"report-{FAKE_TERM}-1")
        rc, out = self.run_main("--message-file", self._msg("tools: clean title\n"))
        self.assertEqual(rc, 0)
        self.assertIn("  branch: [local-term]", out)
        self.assertNotIn(FAKE_TERM, out)

    def test_it_blocks_on_the_flip_date(self):
        rc, out = self.run_main("--message-file", self._msg(f"tools: {FAKE_TERM}\n"),
                                today=datetime.date(2027, 5, 3))
        self.assertEqual(rc, 1, out)
        self.assertIn("commit blocked", out)

    def test_it_does_not_block_the_day_before(self):
        rc, _ = self.run_main("--message-file", self._msg(f"tools: {FAKE_TERM}\n"),
                              today=datetime.date(2027, 5, 2))
        self.assertEqual(rc, 0)

    def test_warn_never_blocks(self):
        rc, _ = self.run_main("--message-file", self._msg(f"tools: {FAKE_TERM}\n"),
                              "--warn", today=datetime.date(2027, 5, 3))
        self.assertEqual(rc, 0)

    def test_a_reasoned_marker_in_the_body_exempts(self):
        text = f"tools: {FAKE_TERM}\n\nnamescan:allow: a synthetic name, test fixture\n"
        rc, out = self.run_main("--message-file", self._msg(text),
                                today=datetime.date(2027, 5, 3))
        self.assertEqual(rc, 0, out)

    def test_a_bare_marker_exempts_nothing(self):
        text = f"tools: {FAKE_TERM}\n\nnamescan:allow\n"
        rc, _ = self.run_main("--message-file", self._msg(text),
                              today=datetime.date(2027, 5, 3))
        self.assertEqual(rc, 1)

    def test_a_marker_in_the_title_exempts_nothing(self):
        # 160/1410 NS4: a reasoned one, and a bare one that took the body's
        # first word as its reason
        for text in (f"{FAKE_TERM} namescan:allow: my own reason\n",
                     f"{FAKE_TERM} namescan:allow:\n\nbody text\n"):
            with self.subTest(text=text):
                rc, _ = self.run_main("--message-file", self._msg(text),
                                      today=datetime.date(2027, 5, 3))
                self.assertEqual(rc, 1)

    def test_a_body_marker_takes_its_reason_from_its_own_line(self):
        rc, _ = self.run_main(
            "--message-file", self._msg(f"{FAKE_TERM}\n\nnamescan:allow:\nbody text\n"),
            today=datetime.date(2027, 5, 3))
        self.assertEqual(rc, 1)

    def test_an_unreasoned_marker_is_noted_without_the_text_glued_to_it(self):
        # 160/1410 NS8
        import allowmarker
        allowmarker._NOTED.clear()
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            self.run_main("--message-file", self._msg(f"x\n\nnamescan:allow:-{FAKE_TERM}\n"))
        self.assertIn("unparseable", err.getvalue())
        self.assertNotIn(FAKE_TERM, err.getvalue())

    def test_require_terms_with_no_list_is_broken(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = n.main(["--message-file", self._msg("x\n"), "--root", str(self.root),
                         "--require-terms", "--terms", str(self.root / "no-such-list")])
        self.assertEqual(rc, 2)

    def test_one_source_exactly(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            self.assertEqual(n.main(["--root", str(self.root)]), 2)
            self.assertEqual(n.main(["--message-file", "a", "--range", "b",
                                     "--root", str(self.root)]), 2)


class BodyTest(Base):
    """320/550 part (b): the body is read and reported, and never blocks."""

    LATE = n.NAME_WARN_UNTIL + datetime.timedelta(days=400)

    def body(self, text, **kw):
        return self.run_main("--message-file", self._msg(f"tools: a fix\n\n{text}\n"), **kw)

    def test_a_term_in_the_body_is_reported_by_line_and_never_printed_or_blocked(self):
        for today in (None, self.LATE):
            rc, out = self.body(f"First line.\nSeen at {FAKE_TERM} today.", today=today)
            self.assertEqual(rc, 0, out)
            self.assertIn("body line 4:", out)
            self.assertIn("git commit --amend", out)
            self.assertNotIn(FAKE_TERM, out)
            import floor
            self.assertEqual(floor._read_advisory_count(out, "namescan"), 1)

    def test_a_credential_in_the_body_is_reported_and_never_printed(self):
        key = "AKIA" + "QWERTYUIOPASDFGH"
        rc, out = self.body(f"It ran with {key} set.")
        self.assertEqual(rc, 0)
        self.assertIn("body line 3:", out)
        self.assertNotIn(key, out)

    def test_authorship_trailers_and_a_reasoned_marker_are_not_findings(self):
        _, out = self.body("Clean.\n\nCo-Authored-By: A <a@example.invalid>")  # leakscan:allow: RFC-2606 fixture identity
        self.assertNotIn("body line", out)
        _, out = self.body(f"About {FAKE_TERM}.\n\nnamescan:allow: a public talk named it")
        self.assertNotIn("body line", out)

    def test_a_title_finding_still_blocks_on_its_date_beside_a_body_one(self):
        rc, out = self.run_main("--message-file", self._msg(f"{FAKE_TERM}: fix\n\nand {FAKE_TERM}\n"),
                                today=n.NAME_WARN_UNTIL)
        self.assertEqual(rc, 1)
        self.assertIn("body line 3:", out)

    def test_json_carries_the_body_apart(self):
        _, out = self.run_main("--message-file", self._msg(f"x\n\n{FAKE_TERM}\n"), "--json")
        got = json.loads(out)
        self.assertEqual((len(got["findings"]), len(got["body_findings"]), got["blocking"]), (0, 1, False))


class RangePlaneTest(Base):
    def _commit(self, msg):
        (self.root / "f").write_text(msg, encoding="utf-8")
        _git(self.root, "add", "f")
        _git(self.root, "commit", "-q", "-m", msg)

    def test_range_reports_and_never_blocks(self):
        self._commit("area: first\n")
        self._commit(f"area: {FAKE_TERM} second\n")
        rc, out = self.run_main("--range", "HEAD^..HEAD", "--warn",
                                today=datetime.date(2028, 1, 1))
        self.assertEqual(rc, 0, out)
        sha = _git(self.root, "rev-parse", "--short=12", "HEAD").stdout.strip()
        self.assertIn(f"  {sha}: [local-term]", out)

    def test_range_exits_zero_even_without_warn_after_the_date(self):
        self._commit("area: first\n")
        self._commit(f"area: {FAKE_TERM} second\n")
        rc, _ = self.run_main("--range", "HEAD^..HEAD",
                              today=datetime.date(2028, 1, 1))
        self.assertEqual(rc, 0)

    def test_a_broken_range_is_broken_not_clean(self):
        self._commit("area: first\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = n.main(["--range", "nosuch..HEAD", "--warn", "--root", str(self.root),
                         "--terms", str(self.terms)])
        self.assertEqual(rc, 2, out.getvalue())

    def test_a_title_starting_with_hash_is_read_in_history(self):
        # 160/1410 NS9, 160/1390 MP1: `-m` keeps a `#` title, so it landed.
        self._commit("area: first\n")
        self._commit(f"# {FAKE_TERM} title\n\nbody\n")
        rc, out = self.run_main("--range", "HEAD^..HEAD", "--json")
        self.assertEqual(rc, 0, out)
        got = json.loads(out)
        self.assertEqual([f["where"] for f in got["findings"]],
                         [_git(self.root, "rev-parse", "--short=12", "HEAD").stdout.strip()])


class RefShapesTest(Base):
    """160/1410 NS1: the spellings a name takes in a ref or a slugged title."""

    def setUp(self):
        super().setUp()
        self.terms.write_text(f"{FAKE_TERM}\nquill harbour\n", encoding="utf-8")
        self.loaded, _ = n.leakscan.load_local_terms(self.terms)

    def hits(self, text):
        return [f.rule for f in n._scan_line(text, "branch", self.loaded)]

    def test_glued_spellings_of_a_term_are_found(self):
        for ref in (f"fix_{FAKE_TERM}_thing", f"fix{FAKE_TERM.capitalize()}Thing",
                    f"{FAKE_TERM}2", f"report/{FAKE_TERM}_1", "quill-harbour-fix",
                    "quill_harbour", "quillHarbour", "report-quill-harbour-1"):
            with self.subTest(ref=ref):
                self.assertEqual(self.hits(ref), ["local-term"])

    def test_a_spelling_already_found_is_counted_once(self):
        self.assertEqual(self.hits(f"report-{FAKE_TERM}-1"), ["local-term"])

    def test_a_word_that_only_contains_the_term_is_not_a_hit(self):
        self.assertEqual(self.hits(f"un{FAKE_TERM}ed-thing"), [])
        self.assertEqual(self.hits("feature/add-a-check"), [])

    def test_the_branch_through_main_finds_a_snake_cased_term(self):
        _git(self.root, "checkout", "-q", "-b", f"fix_{FAKE_TERM}_thing")
        rc, out = self.run_main("--message-file", self._msg("tools: a fix\n"), "--json")
        got = json.loads(out)
        self.assertEqual([f["where"] for f in got["findings"]], ["branch"])


class HashTitleThroughTheHookTest(Base):
    """160/1390 MP1: a real `git commit -m "# ..."` runs the hook with
    `GIT_EDITOR=:`, git keeps the `#` line, and the check must read it."""

    def _hook_commit(self, *commit_args, editor=None):
        out_file = self.root / "hook-out.json"
        tool = Path(n.__file__).resolve()
        hook = self.root / ".git" / "hooks" / "commit-msg"
        hook.write_text(
            "#!/bin/sh\n"
            f'"{sys.executable}" "{tool}" --message-file "$1" --root . '
            f'--terms "{self.terms}" --json > "{out_file}"\n', encoding="utf-8")
        hook.chmod(0o755)
        (self.root / "f").write_text("x", encoding="utf-8")
        _git(self.root, "add", "f")
        run_env = {k: v for k, v in os.environ.items() if k != "GIT_EDITOR"}
        if editor:
            run_env["GIT_EDITOR"] = editor
        r = _git(self.root, "commit", "-q", *commit_args, env=run_env)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(out_file.read_text(encoding="utf-8"))

    def test_a_hash_title_given_with_m_is_read_and_lands(self):
        got = self._hook_commit("-m", f"# {FAKE_TERM} title", "-m", "body")
        self.assertEqual([f["where"] for f in got["findings"]], ["subject"])
        landed = _git(self.root, "log", "-1", "--format=%s").stdout.strip()
        self.assertEqual(landed, f"# {FAKE_TERM} title")

    def test_a_hash_line_git_strips_after_an_editor_is_not_read(self):
        got = self._hook_commit("-e", "-m", f"# {FAKE_TERM} title", "-m", "body",
                                editor="true")
        self.assertEqual(got["findings"], [])
        landed = _git(self.root, "log", "-1", "--format=%s").stdout.strip()
        self.assertEqual(landed, "body")


if __name__ == "__main__":
    unittest.main()
