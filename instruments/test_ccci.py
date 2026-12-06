"""Unit tests for instruments/ccci.

Run:  python3 -m unittest discover -s instruments -p 'test_ccci.py' -v

Everything is synthetic and offline. `gh` is a stub script named by $CCCI_GH
that answers from a file of canned replies, one per call, and logs each call's
arguments; the clock and sleep of the wait loop are injected, so no test waits.
A few end-to-end tests run the real command against a throwaway git repo.

What the tests are for: the commit handed to `gh` is always the FULL SHA, even
when the caller gives a short one or `HEAD` (the 320/1030 failure: a short SHA
returns `[]`, which reads as "not started"); an empty list is "no run exists"
once the grace has passed, never a pass and never "pending forever"; a
cancelled run is not a pass; a re-run supersedes the run it redid; a second
workflow appearing a moment after the first is waited for; every wait ends
(grace, timeout, a failing gh) and none shells out to `timeout`, which macOS
lacks; each exit code means one thing; and the `--help` digest is a subset of
the man page.
"""

import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "ccci")
MANPAGE = os.path.join(HERE, "man", "ccci.1")


def _load():
    sys.dont_write_bytecode = True
    loader = importlib.machinery.SourceFileLoader("ccci", SCRIPT)
    spec = importlib.util.spec_from_loader("ccci", loader)
    module = importlib.util.module_from_spec(spec)
    sys.modules["ccci"] = module
    loader.exec_module(module)
    return module


ci = _load()

# A stub gh: logs argv, answers with the next canned reply (the last one repeats).
STUB = """#!%s
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "calls.jsonl"), "a") as f:
    f.write(json.dumps(sys.argv[1:]) + "\\n")
with open(os.path.join(here, "replies.json")) as f:
    replies = json.load(f)
n = sum(1 for _ in open(os.path.join(here, "calls.jsonl"))) - 1
reply = replies[min(n, len(replies) - 1)]
sys.stdout.write(reply.get("out", ""))
sys.stderr.write(reply.get("err", ""))
sys.exit(reply.get("code", 0))
"""

FULL = "a" * 40


def run_(wid, workflow, status="completed", conclusion="success"):
    return {"databaseId": wid, "name": workflow, "workflowName": workflow,
            "status": status, "conclusion": conclusion,
            "url": "https://example.test/runs/%d" % wid}


def ok(*runs):
    return {"out": json.dumps(list(runs))}


class Clock:
    """A fake clock: sleep advances it, so a wait costs no real time."""

    def __init__(self):
        self.t = 0.0
        self.sleeps = []

    def now(self):
        return self.t

    def sleep(self, s):
        self.sleeps.append(s)
        self.t += s


def drive(replies, timeout=900, grace=90, interval=15):
    """Run wait() against canned replies (the last repeats); return the result."""
    clock = Clock()
    seq = iter(replies)
    last = [None]

    def fetch():
        try:
            last[0] = next(seq)
        except StopIteration:
            pass
        if isinstance(last[0], Exception):
            raise last[0]
        return last[0]

    res = ci.wait(FULL, fetch, timeout, grace, interval, clock=clock.now, sleep=clock.sleep)
    res["clock"] = clock
    return res


class Verdicts(unittest.TestCase):
    def test_every_run_passed_is_exit_0(self):
        r = drive([[run_(1, "CI"), run_(2, "Docs")]])
        self.assertEqual(r["code"], 0)

    def test_skipped_and_neutral_count_as_a_pass(self):
        r = drive([[run_(1, "CI", conclusion="skipped"), run_(2, "Docs", conclusion="neutral")]])
        self.assertEqual(r["code"], 0)

    def test_a_failed_run_is_exit_1_and_named(self):
        r = drive([[run_(1, "CI", conclusion="failure"), run_(2, "Docs")]])
        self.assertEqual(r["code"], 1)
        self.assertIn("CI (failure)", r["verdict"])

    def test_a_cancelled_run_is_not_a_pass(self):
        r = drive([[run_(1, "CI", conclusion="cancelled")]])
        self.assertEqual(r["code"], 1)

    def test_timed_out_and_unknown_conclusions_are_not_a_pass(self):
        for c in ("timed_out", "action_required", "startup_failure", "stale", None):
            r = drive([[run_(1, "CI", conclusion=c)]])
            self.assertEqual(r["code"], 1, c)

    def test_a_rerun_supersedes_the_run_it_redid(self):
        r = drive([[run_(1, "CI", conclusion="failure"), run_(7, "CI")]])
        self.assertEqual(r["code"], 0)
        self.assertEqual(len(r["runs"]), 1)

    def test_a_newer_failure_beats_an_older_pass(self):
        r = drive([[run_(1, "CI"), run_(7, "CI", conclusion="failure")]])
        self.assertEqual(r["code"], 1)


class Waiting(unittest.TestCase):
    def test_waits_while_a_run_is_going_then_ends_on_its_result(self):
        going = [run_(1, "CI", status="in_progress", conclusion=None)]
        r = drive([going, going, [run_(1, "CI")]])
        self.assertEqual(r["code"], 0)

    def test_a_run_still_queued_is_waited_for(self):
        r = drive([[run_(1, "CI", status="queued", conclusion=None)], [run_(1, "CI")]])
        self.assertEqual(r["code"], 0)

    def test_a_second_workflow_appearing_after_the_first_is_waited_for(self):
        first = [run_(1, "CI")]
        both = [run_(1, "CI"), run_(2, "Docs", status="in_progress", conclusion=None)]
        done = [run_(1, "CI"), run_(2, "Docs", conclusion="failure")]
        r = drive([first, both, done])
        self.assertEqual(r["code"], 1)
        self.assertEqual(len(r["runs"]), 2)

    def test_completed_runs_need_a_confirming_poll(self):
        calls = []
        done = [run_(1, "CI")]

        def fetch():
            calls.append(1)
            return done

        clock = Clock()
        ci.wait(FULL, fetch, 900, 90, 15, clock=clock.now, sleep=clock.sleep)
        self.assertEqual(len(calls), 2)

    def test_no_run_within_grace_is_exit_2_and_says_so_plainly(self):
        r = drive([[]], grace=90, interval=15)
        self.assertEqual(r["code"], 2)
        self.assertIn("no CI run exists for " + FULL, r["verdict"])
        self.assertLessEqual(r["clock"].t, 90 + 15)

    def test_a_run_appearing_inside_the_grace_is_waited_for(self):
        r = drive([[], [], [run_(1, "CI")]], grace=90)
        self.assertEqual(r["code"], 0)

    def test_the_overall_timeout_is_124_and_names_what_is_still_going(self):
        going = [run_(1, "CI", status="in_progress", conclusion=None), run_(2, "Docs")]
        r = drive([going], timeout=100, interval=15)
        self.assertEqual(r["code"], 124)
        self.assertIn("still going: CI", r["verdict"])
        self.assertLessEqual(r["clock"].t, 100)

    def test_timeout_also_reports_a_failure_already_seen(self):
        going = [run_(1, "CI", status="in_progress", conclusion=None),
                 run_(2, "Docs", conclusion="failure")]
        r = drive([going], timeout=40, interval=15)
        self.assertEqual(r["code"], 124)
        self.assertIn("already not green: Docs", r["verdict"])

    def test_a_timeout_shorter_than_the_grace_is_still_a_timeout(self):
        r = drive([[]], timeout=30, grace=90, interval=15)
        self.assertEqual(r["code"], 124)
        self.assertLessEqual(r["clock"].t, 30)

    def test_a_blip_from_gh_is_retried(self):
        r = drive([ci.CiError("network"), [run_(1, "CI")]])
        self.assertEqual(r["code"], 0)

    def test_gh_failing_every_time_ends_in_exit_3(self):
        r = drive([ci.CiError("gh: not logged in")])
        self.assertEqual(r["code"], 3)
        self.assertIn("not logged in", r["verdict"])

    def test_every_wait_ends_on_its_own_clock(self):
        # No reply sequence can keep it going past the timeout.
        going = [run_(1, "CI", status="in_progress", conclusion=None)]
        for timeout in (1, 29, 901):
            r = drive([going], timeout=timeout, interval=15)
            self.assertEqual(r["code"], 124)
            self.assertLessEqual(r["clock"].t, timeout)


class Env(unittest.TestCase):
    """A throwaway git repo and a stub gh."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="ccci-test-")
        self.addCleanup(self.tmp.cleanup)
        root = self.tmp.name
        self.repo = os.path.join(root, "repo")
        self.bin = os.path.join(root, "bin")
        os.makedirs(self.repo)
        os.makedirs(self.bin)
        git_env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="",
                       GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="")
        for argv in (["init", "-q"], ["-c", "commit.gpgsign=false", "commit", "-q",
                                      "--allow-empty", "-m", "one"]):
            subprocess.run(["git", "-C", self.repo] + argv, check=True, env=git_env,
                           capture_output=True)
        self.sha = subprocess.run(["git", "-C", self.repo, "rev-parse", "HEAD"], check=True,
                                  capture_output=True, text=True).stdout.strip()
        self.gh = os.path.join(self.bin, "gh")
        with open(self.gh, "w") as f:
            f.write(STUB % sys.executable)
        os.chmod(self.gh, 0o755)
        patch = mock.patch.dict(os.environ, {"CCCI_GH": self.gh})
        patch.start()
        self.addCleanup(patch.stop)

    def replies(self, *rs):
        with open(os.path.join(self.bin, "replies.json"), "w") as f:
            json.dump(list(rs), f)

    def calls(self):
        with open(os.path.join(self.bin, "calls.jsonl")) as f:
            return [json.loads(x) for x in f if x.strip()]

    def ccci(self, *argv, cwd=None):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = ci.main(list(argv))
            except SystemExit as e:
                code = e.code
        return code, out.getvalue(), err.getvalue()


class EndToEnd(Env):
    FAST = ("--interval", "0.01", "--grace", "0.05", "--timeout", "2")

    def test_head_is_resolved_to_the_full_sha_before_gh_is_asked(self):
        self.replies(ok(run_(1, "CI")))
        code, out, _ = self.ccci("wait", "-C", self.repo, *self.FAST)
        self.assertEqual(code, 0)
        argv = self.calls()[0]
        self.assertEqual(argv[argv.index("--commit") + 1], self.sha)
        self.assertEqual(len(self.sha), 40)
        self.assertIn(self.sha, out)

    def test_a_short_sha_is_widened_never_passed_through(self):
        self.replies(ok(run_(1, "CI")))
        code, _, _ = self.ccci("wait", self.sha[:7], "-C", self.repo, *self.FAST)
        self.assertEqual(code, 0)
        argv = self.calls()[0]
        self.assertEqual(argv[argv.index("--commit") + 1], self.sha)

    def test_gh_runs_in_the_repo_dir_and_repo_flag_is_passed_only_when_given(self):
        self.replies(ok(run_(1, "CI")))
        self.ccci("wait", "-C", self.repo, *self.FAST)
        self.assertNotIn("-R", self.calls()[0])
        os.remove(os.path.join(self.bin, "calls.jsonl"))
        self.ccci("wait", "-C", self.repo, "-R", "owner/repo", *self.FAST)
        argv = self.calls()[0]
        self.assertEqual(argv[argv.index("-R") + 1], "owner/repo")

    def test_asks_for_the_fields_the_verdict_reads(self):
        self.replies(ok(run_(1, "CI")))
        self.ccci("wait", "-C", self.repo, *self.FAST)
        argv = self.calls()[0]
        fields = argv[argv.index("--json") + 1].split(",")
        for f in ("databaseId", "status", "conclusion", "workflowName", "url"):
            self.assertIn(f, fields)

    def test_no_run_is_exit_2_with_the_plain_sentence(self):
        self.replies(ok())
        code, out, _ = self.ccci("wait", "-C", self.repo, *self.FAST)
        self.assertEqual(code, 2)
        self.assertIn("no CI run exists for " + self.sha, out)

    def test_a_red_run_is_exit_1_and_its_line_and_url_are_printed(self):
        self.replies(ok(run_(5, "CI", conclusion="failure")))
        code, out, _ = self.ccci("wait", "-C", self.repo, *self.FAST)
        self.assertEqual(code, 1)
        self.assertIn("failure", out)
        self.assertIn("https://example.test/runs/5", out)

    def test_json_output_is_one_object_with_the_exit_code(self):
        self.replies(ok(run_(1, "CI")))
        code, out, _ = self.ccci("wait", "-C", self.repo, "--json", *self.FAST)
        d = json.loads(out)
        self.assertEqual((code, d["exit"], d["sha"]), (0, 0, self.sha))
        self.assertEqual(d["runs"][0]["conclusion"], "success")

    def test_still_going_at_the_timeout_is_124(self):
        self.replies(ok(run_(1, "CI", status="in_progress", conclusion=None)))
        code, out, _ = self.ccci("wait", "-C", self.repo, "--interval", "0.01",
                                 "--timeout", "0.1")
        self.assertEqual(code, 124)
        self.assertIn("TIMED OUT", out)

    def test_gh_failing_is_exit_3_and_says_why(self):
        self.replies({"code": 1, "err": "gh: To get started with GitHub CLI, run: gh auth login"})
        code, _, err = self.ccci("wait", "-C", self.repo, *self.FAST)
        self.assertEqual(code, 3)
        self.assertIn("auth login", err)

    def test_a_missing_gh_is_exit_3(self):
        with mock.patch.dict(os.environ, {"CCCI_GH": os.path.join(self.bin, "nope")}):
            code, _, err = self.ccci("wait", "-C", self.repo, *self.FAST)
        self.assertEqual(code, 3)
        self.assertIn("not installed", err)

    def test_an_unknown_revision_is_exit_3(self):
        code, _, err = self.ccci("wait", "no-such-branch", "-C", self.repo, *self.FAST)
        self.assertEqual(code, 3)
        self.assertIn("git rev-parse", err)

    def test_a_bad_directory_is_exit_3(self):
        code, _, err = self.ccci("wait", "-C", os.path.join(self.tmp.name, "absent"))
        self.assertEqual(code, 3)
        self.assertIn("not a directory", err)


class Usage(Env):
    def test_bare_ccci_prints_usage_and_is_not_a_pass(self):
        code, out, _ = self.ccci()
        self.assertEqual(code, 3)
        self.assertIn("usage: ccci", out)

    def test_help_prints_usage_and_exits_0(self):
        code, out, _ = self.ccci("--help")
        self.assertEqual(code, 0)
        self.assertIn("usage: ccci", out)

    def test_a_usage_error_is_exit_3_never_argparse_2(self):
        # 2 means "no CI run exists"; a typo must not look like that.
        for argv in (["wait", "--bogus"], ["bogus"], ["wait", "--timeout", "abc"]):
            code, _, _ = self.ccci(*argv)
            self.assertEqual(code, 3, argv)

    def test_non_positive_intervals_are_refused(self):
        for argv in (["--interval", "0"], ["--timeout", "-1"]):
            code, _, err = self.ccci("wait", *argv)
            self.assertEqual(code, 3)

    def test_defaults_match_the_documented_ones(self):
        a = ci.build_parser().parse_args(["wait"])
        self.assertEqual((a.timeout, a.grace, a.interval, a.rev), (900, 90, 15, "HEAD"))


class Source(unittest.TestCase):
    def test_it_never_shells_out_to_timeout(self):
        with open(SCRIPT, encoding="utf-8") as f:
            src = f.read()
        self.assertNotRegex(src, r"""["'](g?timeout)["']\s*[,\]]""")
        self.assertNotIn("os.system", src)
        self.assertNotIn("shell=True", src)

    def test_no_scheduler_or_pattern_kill_in_the_source(self):
        with open(SCRIPT, encoding="utf-8") as f:
            src = f.read()
        for word in ("pkill", "killall", "pgrep", "launchctl", "crontab"):
            self.assertNotIn(word, src)

    def test_stdlib_only_and_the_python_floor_is_stated(self):
        with open(SCRIPT, encoding="utf-8") as f:
            src = f.read()
        self.assertIn("from __future__ import annotations", src)
        self.assertIn("Python 3.9+", src)


class Manual(unittest.TestCase):
    """REPO-STANDARD: `--help` is the digest, the man page the superset."""

    def help_text(self, *argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            with self.assertRaises(SystemExit):
                ci.build_parser().parse_args(list(argv) + ["--help"])
        return buf.getvalue()

    def test_the_man_page_covers_every_flag_help_prints(self):
        with open(MANPAGE, encoding="utf-8") as f:
            page = f.read().replace("\\-", "-")
        top = self.help_text()
        self.assertIn("man ccci", top)
        flags = set(re.findall(r"--[a-z][a-z-]*", top + self.help_text("wait")))
        flags.discard("--help")
        missing = sorted(f for f in flags if f not in page)
        self.assertEqual(missing, [], "flags in --help but absent from man/ccci.1")

    def test_the_man_page_names_every_exit_code(self):
        with open(MANPAGE, encoding="utf-8") as f:
            page = f.read()
        for code in ("0", "1", "2", "3", "124"):
            self.assertRegex(page, r"(?m)^\.B %s$" % code)

    def test_the_man_page_stays_inside_80_bytes_a_line(self):
        with open(MANPAGE, encoding="utf-8") as f:
            for n, text in enumerate(f, 1):
                self.assertLessEqual(len(text.rstrip("\n").encode()), 80, "line %d" % n)


if __name__ == "__main__":
    unittest.main()
