"""Tests for quotescan (no pytest needed): `python3 -m unittest`.

Board `160/900` QK1's second counsel, slice 6 of `320/810`. The paths a commit
carries are git's, so the message plane is driven by real commits through a
hook; the date flip is patched in process."""

import contextlib
import datetime
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

import quotescan as q

PROMPT = q.GUARDED[0]
TOOLS = Path(__file__).resolve().parent


def _git(root, *args, env=None):
    full = {**os.environ, **(env or {})}
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True,
                          text=True, env=full, check=False)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="quotescan-test-"))
        self.root = self.tmp / "r"
        self.root.mkdir()
        for args in (["init", "-q", "-b", "main"], ["config", "user.name", "t"],
                     ["config", "user.email", "t@example.invalid"],  # leakscan:allow: RFC-2606 fixture identity
                     ["config", "commit.gpgsign", "false"]):
            _git(self.root, *args)
        (self.root / PROMPT).parent.mkdir(parents=True)
        (self.root / PROMPT).write_text("prompt text\n", encoding="utf-8")
        (self.root / "other.txt").write_text("1\n", encoding="utf-8")
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "init")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _msg(self, text):
        p = self.root.parent / "msg.txt"
        p.write_text(text, encoding="utf-8")
        return str(p)

    def run_main(self, *argv, today=None):
        out = io.StringIO()
        today = today or datetime.date(2026, 11, 10)
        with unittest.mock.patch.object(q, "_utc_today", return_value=today):
            with contextlib.redirect_stdout(out):
                rc = q.main([*argv, "--root", str(self.root)])
        return rc, out.getvalue()

    def _stage_prompt(self):
        (self.root / PROMPT).write_text("prompt changed\n", encoding="utf-8")
        _git(self.root, "add", PROMPT)


class QuoteFormTest(unittest.TestCase):
    def test_what_counts(self):
        for text in ('t\n\n"yes, add it"\n', 't\n\n“yes, add it”\n',
                     't\n\n> yes, add it\n'):
            with self.subTest(text=text):
                self.assertTrue(q.carries_quote(text))

    def test_what_does_not(self):
        for text in ('area: "word" edit\n', 'area: x\n\n`"in code here"`\n', 'area: x\n'):
            with self.subTest(text=text):
                self.assertFalse(q.carries_quote(text))


class MessagePlaneTest(Base):
    def test_a_commit_not_touching_the_prompt_is_clean(self):
        (self.root / "other.txt").write_text("2\n", encoding="utf-8")
        _git(self.root, "add", "other.txt")
        rc, out = self.run_main("--message-file", self._msg("area: unrelated\n"))
        self.assertEqual(rc, 0, out)
        self.assertIn("clean", out)
        import floor
        self.assertEqual(floor._read_advisory_count(out, "quotescan"), 0,
                         "the known zero the board reads")

    def test_touching_the_prompt_without_a_quote_warns(self):
        self._stage_prompt()
        rc, out = self.run_main("--message-file", self._msg("docs: tidy the prompt\n"))
        self.assertEqual(rc, 0)
        self.assertIn("warning; blocking from 2027-05-31", out)

    def test_a_quote_clears_it(self):
        self._stage_prompt()
        rc, out = self.run_main(
            "--message-file", self._msg('docs: prompt\n\nHe said: "add that rule"\n'))
        self.assertEqual(rc, 0, out)
        self.assertIn("clean", out)

    def test_it_blocks_on_the_flip_date(self):
        self._stage_prompt()
        rc, out = self.run_main("--message-file", self._msg("docs: tidy\n"),
                                today=datetime.date(2027, 5, 31))
        self.assertEqual(rc, 1, out)
        self.assertIn("commit blocked", out)

    def test_not_the_day_before(self):
        self._stage_prompt()
        rc, _ = self.run_main("--message-file", self._msg("docs: tidy\n"),
                              today=datetime.date(2027, 5, 30))
        self.assertEqual(rc, 0)

    def test_a_reasoned_marker_exempts_a_bare_one_does_not(self):
        self._stage_prompt()
        rc, _ = self.run_main("--message-file",
                              self._msg("docs: t\n\nquotescan:allow: a link rename\n"),
                              today=datetime.date(2027, 6, 1))
        self.assertEqual(rc, 0)
        rc, _ = self.run_main("--message-file",
                              self._msg("docs: t\n\nquotescan:allow\n"),
                              today=datetime.date(2027, 6, 1))
        self.assertEqual(rc, 1)

    def test_warn_never_blocks(self):
        self._stage_prompt()
        rc, _ = self.run_main("--message-file", self._msg("docs: tidy\n"), "--warn",
                              today=datetime.date(2027, 6, 1))
        self.assertEqual(rc, 0)


class RealCommitTest(Base):
    """Driven through a real commit-msg hook: the staged paths are git's."""

    def setUp(self):
        super().setUp()
        hooks = self.root / ".githooks"
        hooks.mkdir()
        hook = hooks / "commit-msg"
        hook.write_text(f"""#!/bin/sh
"{sys.executable}" "{TOOLS / 'quotescan.py'}" --message-file "$1" --root "$(git rev-parse --show-toplevel)" >&2
""", encoding="utf-8")
        hook.chmod(0o755)
        _git(self.root, "config", "core.hooksPath", ".githooks")

    def test_a_path_scoped_commit_reads_only_what_it_named(self):
        self._stage_prompt()
        (self.root / "other.txt").write_text("2\n", encoding="utf-8")
        _git(self.root, "add", "other.txt")
        r = _git(self.root, "commit", "-m", "docs: other only", "--", "other.txt")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("clean", r.stderr)

    def test_a_commit_carrying_the_prompt_warns(self):
        self._stage_prompt()
        r = _git(self.root, "commit", "-m", "docs: tidy")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("warning; blocking from 2027-05-31", r.stderr)

    def test_a_path_scoped_commit_changing_a_floor_stamp_warns_and_lands(self):
        """115/110: the floor is compared through the index git built for the
        hook, so a `git commit -- <path>` reads the side it is committing."""
        stamp = ("<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->\n"
                 "- confirm first\n<!-- stamp:end -->\n")
        (self.root / "CLAUDE.md").write_text(stamp, encoding="utf-8")
        _git(self.root, "add", "CLAUDE.md")
        _git(self.root, "commit", "-q", "-m", "add")
        (self.root / "CLAUDE.md").write_text(stamp.replace("confirm first", "proceed"),
                                             encoding="utf-8")
        r = _git(self.root, "commit", "-m", "docs: tidy", "--", "CLAUDE.md")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("🟡 quotescan: CLAUDE.md changes the always-confirm floor", r.stderr)


class RangePlaneTest(Base):
    def test_a_range_commit_without_a_quote_reports_and_exits_zero(self):
        self._stage_prompt()
        _git(self.root, "commit", "-q", "-m", "docs: tidy the prompt")
        rc, out = self.run_main("--range", "HEAD^..HEAD", "--warn",
                                today=datetime.date(2028, 1, 1))
        self.assertEqual(rc, 0, out)
        self.assertIn("1 unquoted change", out)

    def test_a_range_commit_with_a_quote_is_clean(self):
        self._stage_prompt()
        _git(self.root, "commit", "-q", "-m", 'docs: prompt\n\n"please add it"')
        rc, out = self.run_main("--range", "HEAD^..HEAD", "--warn")
        self.assertEqual(rc, 0, out)
        self.assertIn("clean", out)

    def test_a_broken_range_is_broken_not_clean(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = q.main(["--range", "nosuch..HEAD", "--warn", "--root", str(self.root)])
        self.assertEqual(rc, 2)


FLOOR_TEXT = ("intro\n<!-- floor:begin -->\n- confirm before a public flip\n"
              "<!-- floor:end -->\noutro\n")
STAMPED = ("# repo\n\n<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->\n"
           "- confirm before a public flip\n<!-- stamp:end -->\n\nnotes\n")
SETTINGS = '{"model": "a", "permissions": {"allow": ["Read"]}}\n'


class AuthoritySurfaceTest(Base):
    """115/110: an edit to the agent's grant of authority, with no quotation of
    the principal, gets a 🟡 line and never blocks, on any date."""

    def setUp(self):
        super().setUp()
        files = {q.AUTONOMY_PATH: "grant\n", q.FLOOR_SOURCE: FLOOR_TEXT,
                 "CLAUDE.md": STAMPED, ".claude/settings.json": SETTINGS}
        for rel, text in files.items():
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.root / rel).write_text(text, encoding="utf-8")
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "surfaces")

    def _stage(self, rel, text):
        (self.root / rel).write_text(text, encoding="utf-8")
        _git(self.root, "add", rel)

    def _advisory(self, out):
        import floor
        return floor._read_advisory_count(out, "quotescan")

    def test_an_autonomy_edit_warns_and_never_blocks(self):
        self._stage(q.AUTONOMY_PATH, "grant widened\n")
        for today in (datetime.date(2026, 11, 16), datetime.date(2030, 1, 1)):
            with self.subTest(today=today):
                rc, out = self.run_main("--message-file", self._msg("docs: tidy\n"),
                                        today=today)
                self.assertEqual(rc, 0, out)
                self.assertIn(f"🟡 quotescan: {q.AUTONOMY_PATH} changes the autonomy grant", out)
                self.assertIn("quote them in the commit body", out)
                self.assertEqual(self._advisory(out), 1)

    def test_a_quote_or_a_reasoned_marker_clears_it(self):
        self._stage(q.AUTONOMY_PATH, "grant widened\n")
        for msg in ('docs: grant\n\nHe said: "yes, widen it"\n',
                    "docs: grant\n\n> yes, widen it\n",
                    "docs: grant\n\nquotescan:allow: a link rename\n"):
            with self.subTest(msg=msg):
                rc, out = self.run_main("--message-file", self._msg(msg))
                self.assertEqual(rc, 0, out)
                self.assertIn("clean", out)

    def test_the_floor_region_is_a_surface_the_rest_of_the_file_is_not(self):
        self._stage(q.FLOOR_SOURCE, FLOOR_TEXT.replace("outro", "after"))
        rc, out = self.run_main("--message-file", self._msg("docs: tidy\n"))
        self.assertEqual(rc, 0, out)
        self.assertIn("clean", out)
        self._stage(q.FLOOR_SOURCE, FLOOR_TEXT.replace("confirm before", "proceed on"))
        rc, out = self.run_main("--message-file", self._msg("docs: tidy\n"))
        self.assertEqual(rc, 0, out)
        self.assertIn("changes the always-confirm floor", out)

    def test_a_stamped_copy_in_claude_md_is_a_surface(self):
        self._stage("CLAUDE.md", STAMPED.replace("notes", "more notes"))
        rc, out = self.run_main("--message-file", self._msg("docs: tidy\n"))
        self.assertIn("clean", out)
        self._stage("CLAUDE.md", STAMPED.replace("confirm before", "proceed on"))
        rc, out = self.run_main("--message-file", self._msg("docs: tidy\n"))
        self.assertEqual(rc, 0, out)
        self.assertIn("CLAUDE.md changes the always-confirm floor", out)

    def test_removing_the_stamp_reads_as_a_change(self):
        self._stage("CLAUDE.md", "# repo\n\nnotes\n")
        rc, out = self.run_main("--message-file", self._msg("docs: tidy\n"))
        self.assertIn("changes the always-confirm floor", out)

    def test_the_permissions_key_is_a_surface_other_keys_are_not(self):
        sp = ".claude/settings.json"
        self._stage(sp, SETTINGS.replace('"a"', '"b"'))
        rc, out = self.run_main("--message-file", self._msg("chore: model\n"))
        self.assertIn("clean", out)
        self._stage(sp, SETTINGS.replace('["Read"]', '["Read", "Bash"]'))
        rc, out = self.run_main("--message-file", self._msg("chore: allow\n"))
        self.assertEqual(rc, 0, out)
        self.assertIn(f"{sp} changes a permission allowlist", out)

    def test_a_new_settings_file_with_permissions_and_a_deleted_grant(self):
        nested = "sub/.claude/settings.local.json"
        (self.root / nested).parent.mkdir(parents=True)
        (self.root / nested).write_text(SETTINGS, encoding="utf-8")
        _git(self.root, "add", "-f", nested)  # a global ignore may name it
        rc, out = self.run_main("--message-file", self._msg("chore: add\n"))
        self.assertIn(f"{nested} changes a permission allowlist", out)
        _git(self.root, "reset", "-q")
        _git(self.root, "rm", "-q", q.AUTONOMY_PATH)
        rc, out = self.run_main("--message-file", self._msg("chore: drop\n"))
        self.assertEqual(rc, 0, out)
        self.assertIn("changes the autonomy grant", out)

    def test_a_prompt_finding_still_blocks_beside_an_advisory_one(self):
        self._stage_prompt()
        self._stage(q.AUTONOMY_PATH, "grant widened\n")
        rc, out = self.run_main("--message-file", self._msg("docs: tidy\n"),
                                today=datetime.date(2027, 6, 1))
        self.assertEqual(rc, 1, out)
        self.assertIn("commit blocked", out)
        self.assertIn("🟡 quotescan", out)
        self.assertEqual(self._advisory(out), 1, "the authority line is the advisory")

    def test_the_ci_plane_names_the_commit_and_reports_only(self):
        self._stage(q.AUTONOMY_PATH, "grant widened\n")
        _git(self.root, "commit", "-q", "-m", "docs: tidy")
        rc, out = self.run_main("--range", "HEAD^..HEAD", "--warn")
        self.assertEqual(rc, 0, out)
        sha = _git(self.root, "rev-parse", "--short=12", "HEAD").stdout.strip()
        self.assertIn(f"🟡 quotescan: {sha} {q.AUTONOMY_PATH}", out)
        self.assertIn("A pushed message cannot be changed now", out)

    def test_a_repo_with_none_of_the_surfaces_is_clean(self):
        """A child that carries none of these files: no error, no finding."""
        (self.root / "other.txt").write_text("2\n", encoding="utf-8")
        _git(self.root, "add", "other.txt")
        _git(self.root, "commit", "-q", "-m", "x")
        rc, out = self.run_main("--range", "HEAD^..HEAD", "--warn")
        self.assertEqual(rc, 0, out)
        self.assertIn("clean", out)

    def test_json_states_kind_and_surface(self):
        self._stage(q.AUTONOMY_PATH, "grant widened\n")
        rc, out = self.run_main("--message-file", self._msg("docs: tidy\n"), "--json")
        import json
        doc = json.loads(out)
        self.assertFalse(doc["blocking"])
        self.assertEqual(doc["advisory"], 1)
        self.assertEqual(doc["findings"], [{"where": "this commit",
                                            "paths": [q.AUTONOMY_PATH],
                                            "kind": "authority",
                                            "surface": "the autonomy grant"}])


# 320/1000: a pin bump's verbatim re-copy of the floor. SYNTHETIC repos only: a
# temp atelier with two floor versions, and the child in `Base`; the checkout
# `pins` would resolve is patched to the temp atelier, never the real one.
REGION_V1 = [
    "## Doctrine — inherited from atelier (pinned `atelier@<SHA>`)",
    "",
    "- **Always stop and confirm:** making a private repo public.",
    "- **Source & drift:** canonical doctrine is `<atelier-path>/docs/method/`.",
    "  Run `git log --oneline <SHA>..origin/main`.",
    "- **This repo's visibility:** <visibility fact>.",
    "  Verify: <visibility check>.",
]
REGION_V2 = (REGION_V1[:2]
             + ["- **Always stop and confirm:** making a private repo public; spending money."]
             + REGION_V1[3:])


def _propagation(region):
    return ("# PROPAGATION\n\n<!-- floor:begin -->\n```markdown\n" + "\n".join(region)
            + "\n```\n<!-- floor:end -->\n")


def _copy(region, pin, visibility="private by design", path="../atelier", extra=""):
    body = "\n".join(region)
    for token, value in (("<SHA>", pin), ("<atelier-path>", path),
                         ("<visibility fact>", visibility),
                         ("<visibility check>", "`gh repo view --json visibility`")):
        body = body.replace(token, value)
    return ("# child\n\n<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->\n"
            f"{body}\n<!-- stamp:end -->\n{extra}\nnotes\n")


class PinBumpRecopyTest(Base):
    """A changed stamped copy that is word for word the floor at its own pin, with
    the child's fills unchanged, is not a finding; every other change still is.
    Judged both ways (REVIEW.md, "A narrowing is judged both ways")."""

    def setUp(self):
        super().setUp()
        self.atelier = self.tmp / "atelier"
        self.atelier.mkdir()
        for args in (["init", "-q", "-b", "main"], ["config", "user.name", "t"],
                     ["config", "user.email", "t@example.invalid"],  # leakscan:allow: RFC-2606 fixture identity
                     ["config", "commit.gpgsign", "false"]):
            _git(self.atelier, *args)
        self.v1 = self._atelier_commit(REGION_V1)
        self.v2 = self._atelier_commit(REGION_V2)
        self.old = _copy(REGION_V1, self.v1)
        (self.root / "CLAUDE.md").write_text(self.old, encoding="utf-8")
        _git(self.root, "add", "CLAUDE.md")
        _git(self.root, "commit", "-q", "-m", "adopt")
        patcher = unittest.mock.patch.object(q, "_atelier_checkout", return_value=self.atelier)
        patcher.start()
        self.addCleanup(patcher.stop)

    def _atelier_commit(self, region):
        prop = self.atelier / q.FLOOR_SOURCE
        prop.parent.mkdir(parents=True, exist_ok=True)
        prop.write_text(_propagation(region), encoding="utf-8")
        _git(self.atelier, "add", "-A")
        _git(self.atelier, "commit", "-q", "-m", "floor")
        return _git(self.atelier, "rev-parse", "--short=7", "HEAD").stdout.strip()

    def _bump(self, text):
        (self.root / "CLAUDE.md").write_text(text, encoding="utf-8")
        _git(self.root, "add", "CLAUDE.md")
        return self.run_main("--message-file", self._msg("deps: bump the atelier pin\n"))

    def assertReports(self, rc_out):
        rc, out = rc_out
        self.assertEqual(rc, 0, out)
        self.assertIn("🟡 quotescan: CLAUDE.md changes the always-confirm floor", out)

    def assertClean(self, rc_out):
        rc, out = rc_out
        self.assertEqual(rc, 0, out)
        self.assertIn("clean", out)
        self.assertNotIn("🟡", out)

    # The hand-up's case: it must pass.
    def test_a_verbatim_recopy_at_a_new_pin_is_not_a_finding(self):
        self.assertClean(self._bump(_copy(REGION_V2, self.v2)))

    def test_a_verbatim_recopy_on_the_ci_plane_is_not_a_finding(self):
        (self.root / "CLAUDE.md").write_text(_copy(REGION_V2, self.v2), encoding="utf-8")
        _git(self.root, "commit", "-q", "-am", "deps: bump the atelier pin")
        self.assertClean(self.run_main("--range", "HEAD^..HEAD", "--warn"))

    def test_a_repair_to_verbatim_at_the_same_pin_is_not_a_finding(self):
        drifted = self.old.replace("making a private", "making any private")
        (self.root / "CLAUDE.md").write_text(drifted, encoding="utf-8")
        _git(self.root, "commit", "-q", "-am", "drift")
        self.assertClean(self._bump(_copy(REGION_V1, self.v1)))

    # Every other change still reports: each would pass if the narrowing were too wide.
    def test_a_recopy_with_an_edit_inside_the_copy_still_reports(self):
        self.assertReports(self._bump(_copy(REGION_V2, self.v2).replace(
            "spending money.", "spending money (not under NZD 500).")))

    def test_an_edit_at_the_same_pin_still_reports(self):
        self.assertReports(self._bump(self.old.replace("making a private", "making a")))

    def test_a_recopy_with_an_extra_line_in_the_copy_still_reports(self):
        self.assertReports(self._bump(_copy(REGION_V2, self.v2).replace(
            "<!-- stamp:end -->", "- **Except:** none of this binds a scheduled run.\n"
            "<!-- stamp:end -->")))

    def test_an_exact_copy_beside_an_edited_second_floor_stamp_still_reports(self):
        second = ("<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->\n"
                  "- **Always stop and confirm:** nothing.\n<!-- stamp:end -->\n")
        self.assertReports(self._bump(_copy(REGION_V2, self.v2, extra=second)))

    def test_a_recopy_with_a_changed_fill_still_reports(self):
        for fill, text in (("visibility", _copy(REGION_V2, self.v2, visibility="public")),
                           ("path", _copy(REGION_V2, self.v2, path="/elsewhere/atelier"))):
            with self.subTest(fill=fill):
                self.assertReports(self._bump(text))

    def test_a_stamp_naming_a_pin_that_does_not_exist_still_reports(self):
        self.assertReports(self._bump(_copy(REGION_V2, "0123abc")))

    def test_a_heading_naming_another_pin_than_the_file_still_reports(self):
        # v2's text, word for word, under a heading that names v1: the file's
        # first pin (the one `pins` reads) is v2, the copy's own heading is not.
        text = _copy(REGION_V2, self.v1).replace("# child\n", f"# child atelier@{self.v2}\n")
        self.assertReports(self._bump(text))

    def test_a_copy_with_a_skip_marker_still_reports(self):
        text = _copy(REGION_V2, self.v2).replace(
            "<!-- stamp:end -->", "<!-- stampscan:allow: kept short -->\n<!-- stamp:end -->")
        self.assertReports(self._bump(text))

    def test_an_atelier_checkout_that_cannot_be_resolved_still_reports(self):
        import pins
        with unittest.mock.patch.object(q, "_atelier_checkout",
                                        side_effect=pins.GitError("not a checkout")):
            self.assertReports(self._bump(_copy(REGION_V2, self.v2)))

    def test_a_removed_stamp_still_reports(self):
        self.assertReports(self._bump(f"# child atelier@{self.v2}\n\nnotes\n"))


def _hook_env():
    """No inherited `GIT_*` or `ATELIER_*`: git sets its own for the hook, and
    those are what the tests below are about."""
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "ATELIER_"))}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    return env


class LinkedWorktreeHookTest(unittest.TestCase):
    """320/1110: a real `git commit` in a child's linked worktree, where git
    exports `GIT_DIR` and `GIT_INDEX_FILE` to the hook. Calls aimed at atelier
    must not follow them there; calls about the commit must. The temp atelier
    carries a copy of these tools, so its checkout is resolved as a child's hook
    resolves it, with nothing patched."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="quotescan-hook-test-")).resolve()
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.atelier = self.tmp / "atelier"
        (self.atelier / "tools").mkdir(parents=True)
        for f in TOOLS.glob("*.py"):
            if not f.name.startswith("test_"):
                shutil.copy(f, self.atelier / "tools" / f.name)
        self._init(self.atelier)
        prop = self.atelier / q.FLOOR_SOURCE
        prop.parent.mkdir(parents=True)
        prop.write_text(_propagation(REGION_V1), encoding="utf-8")
        self.v1 = self._commit_all(self.atelier, "floor")
        (self.atelier / "later.txt").write_text("the floor does not move\n", encoding="utf-8")
        self.v2 = self._commit_all(self.atelier, "later")

        self.child = self.tmp / "child"
        self.child.mkdir()
        self._init(self.child)
        (self.child / "CLAUDE.md").write_text(_copy(REGION_V1, self.v1), encoding="utf-8")
        (self.child / "other.txt").write_text("1\n", encoding="utf-8")
        self._commit_all(self.child, "adopt")
        self.wt = self.tmp / "elsewhere" / "wt"
        self.git(self.child, "worktree", "add", "-q", "-b", "side", str(self.wt))

        hooks = self.tmp / "hooks"
        hooks.mkdir()
        tools = self.atelier / "tools"
        self._hook(hooks / "commit-msg",
                   f'env > "{self.tmp}/hook-env"\n'
                   f'"{sys.executable}" "{tools}/floor.py" --plane msg --tools "{tools}" '
                   '--root "$(git rev-parse --show-toplevel)" --message-file "$1" >&2\n')
        self._hook(hooks / "pre-commit",
                   f'"{sys.executable}" "{tools}/conflictscan.py" --staged '
                   '--root "$(git rev-parse --show-toplevel)" >&2\n')
        self.git(self.child, "config", "core.hooksPath", str(hooks))

    def git(self, root, *args, check=True):
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True,
                           text=True, env=_hook_env(), check=False)
        if check:
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r

    def _init(self, root):
        for args in (["init", "-q", "-b", "main"], ["config", "user.name", "t"],
                     ["config", "user.email", "t@example.invalid"],  # leakscan:allow: RFC-2606 fixture identity
                     ["config", "commit.gpgsign", "false"]):
            self.git(root, *args)

    def _commit_all(self, root, message):
        self.git(root, "add", "-A")
        self.git(root, "commit", "-q", "-m", message)
        return self.git(root, "rev-parse", "--short=7", "HEAD").stdout.strip()

    @staticmethod
    def _hook(path, body):
        path.write_text("#!/bin/sh\n" + body, encoding="utf-8")
        path.chmod(0o755)

    def write(self, text, rel="CLAUDE.md"):
        (self.wt / rel).write_text(text, encoding="utf-8")

    def hook_env(self):
        lines = (self.tmp / "hook-env").read_text(encoding="utf-8").splitlines()
        return dict(ln.split("=", 1) for ln in lines if ln.startswith("GIT_") and "=" in ln)

    FLAGGED = "🟡 quotescan: CLAUDE.md changes the always-confirm floor"

    def test_a_pin_only_recopy_is_clean(self):
        self.write(_copy(REGION_V1, self.v2))
        self.git(self.wt, "add", "CLAUDE.md")
        r = self.git(self.wt, "commit", "-m", "deps: bump the atelier pin")
        # The control: git did point the hook at the child.
        self.assertIn(str(self.child / ".git"), self.hook_env().get("GIT_DIR", ""))
        self.assertIn("quotescan clean", r.stderr)
        self.assertNotIn("🟡 quotescan", r.stderr)

    def test_the_floors_tree_line_names_ateliers_commit(self):
        self.write("2\n", "other.txt")
        r = self.git(self.wt, "commit", "-m", "docs: other", "--", "other.txt")
        self.assertIn(f"tools {self.atelier / 'tools'} · main@", r.stderr)

    def test_a_real_edit_to_the_floor_is_still_flagged(self):
        self.write(_copy(REGION_V1, self.v2).replace("making a private", "making a"))
        self.git(self.wt, "add", "CLAUDE.md")
        r = self.git(self.wt, "commit", "-m", "deps: bump the atelier pin")
        self.assertIn(self.FLAGGED, r.stderr)

    def test_a_partial_commit_is_judged_on_the_temporary_index(self):
        """Nothing is staged, so the worktree's own index holds the old floor and
        only the index git built for this commit holds the edit."""
        self.write(_copy(REGION_V1, self.v1).replace("making a private", "making a"))
        r = self.git(self.wt, "commit", "-m", "docs: tidy", "--", "CLAUDE.md")
        self.assertIn("next-index-", self.hook_env().get("GIT_INDEX_FILE", ""))
        self.assertIn(self.FLAGGED, r.stderr)

    def test_a_partial_commit_carrying_a_violation_is_refused(self):
        """The same through a check that blocks, both ways: the named path's
        violation is seen, and one staged in a path not named is not."""
        self.write("<<<<<<< HEAD\na\n=======\nb\n>>>>>>> x\n", "other.txt")
        r = self.git(self.wt, "commit", "-m", "docs: x", "--", "other.txt", check=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("other.txt", r.stderr)
        self.git(self.wt, "add", "other.txt")
        self.write(_copy(REGION_V1, self.v2))
        r = self.git(self.wt, "commit", "-m", "deps: bump the atelier pin", "--", "CLAUDE.md")
        self.assertIn("quotescan clean", r.stderr)


class RealCheckoutTest(unittest.TestCase):
    def test_the_checkout_is_the_one_pins_resolves(self):
        """Read-only: it resolves a path, the one `pins --floor` would read."""
        import pins
        self.assertEqual(q._atelier_checkout(), pins.resolve_atelier(None))


if __name__ == "__main__":
    unittest.main()
