"""Stdlib-only tests for pins (no pytest needed): `python3 -m unittest`.

Pure-logic parts (pin parse, status classification) are unit-tested directly.
The git-touching parts build a throwaway atelier + child repos under a tmp dir
and drive evaluate()/discover() end-to-end, so the ancestry maths is proven
against real git — including the ahead/diverged/unknown cases the live two-child
fleet can't exhibit."""

import datetime
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

import pins
import memprobe

TOOLS_DIR = Path(__file__).resolve().parent

# The pin-freshness tests below build throwaway ateliers with no floor region,
# so every child's floor copy reads `no-reference` or `unstamped`. From
# `COPY_BLOCKS_FROM` (2026-12-09) those states fail the report, which turned
# these tests red on the date alone. The copy has its own tests
# (`FloorCopyReport`); these pin the clock before the gate, as that class's
# `_run` does, so they test the pin and keep passing whatever the date.
BEFORE_COPY_GATE = datetime.date(2026, 11, 9)


def pins_cli(*args):
    """Run pins.py as a real subprocess with its clock pinned before the
    floor-copy gate (a subprocess cannot see a `mock.patch`)."""
    boot = ("import sys, datetime; sys.path.insert(0, sys.argv.pop(1)); import pins; "
            f"pins._utc_today = lambda: datetime.date{BEFORE_COPY_GATE.timetuple()[:3]}; "
            "sys.exit(pins.main(sys.argv[1:]))")
    return subprocess.run([sys.executable, "-c", boot, str(TOOLS_DIR), *map(str, args)],
                          capture_output=True, text=True)


def git(args, cwd):
    subprocess.run(["git", *args], cwd=str(cwd), check=True,
                   capture_output=True, text=True)


def sha(repo, ref="HEAD"):
    return subprocess.run(["git", "-C", str(repo), "rev-parse", ref],
                          capture_output=True, text=True, check=True).stdout.strip()


class PureLogic(unittest.TestCase):
    def test_classification_table(self):
        self.assertEqual(pins.classify(False, False, False, False), pins.STATUS_UNKNOWN)
        self.assertEqual(pins.classify(True, True, True, True), pins.STATUS_CURRENT)
        self.assertEqual(pins.classify(True, False, True, False), pins.STATUS_BEHIND)
        self.assertEqual(pins.classify(True, False, False, True), pins.STATUS_AHEAD)
        self.assertEqual(pins.classify(True, False, False, False), pins.STATUS_DIVERGED)

    def test_pin_parse_first_wins(self):
        tmp = Path(tempfile.mkdtemp(prefix="pins-md-"))
        md = tmp / "CLAUDE.md"
        md.write_text("intro\n(pinned `atelier@7f5abd0`)\n"
                      "later: git ... atelier@0000000..HEAD\n")  # leakscan:allow: atelier pin syntax, not an email
        self.assertEqual(pins.read_pin(md), "7f5abd0")

    def test_pin_parse_absent(self):
        tmp = Path(tempfile.mkdtemp(prefix="pins-md-"))
        md = tmp / "CLAUDE.md"
        md.write_text("this child has no pin at all\n")
        self.assertIsNone(pins.read_pin(md))

    def test_pin_parse_full_sha(self):
        tmp = Path(tempfile.mkdtemp(prefix="pins-md-"))
        md = tmp / "CLAUDE.md"
        md.write_text("pinned `atelier@" + "a" * 40 + "`\n")
        self.assertEqual(pins.read_pin(md), "a" * 40)

    def test_selftest_passes(self):
        self.assertEqual(pins._selftest(), 0)


class RealRepos(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="pins-test-")
        self.parent = Path(self.tmp) / "estate"
        self.parent.mkdir()
        # the atelier repo with three commits: c1 (old pin), c2 (mid), HEAD
        self.atelier = self.parent / "atelier"
        self.atelier.mkdir()
        self._init(self.atelier)
        self._commit(self.atelier, "one", "c1")
        self.c1 = sha(self.atelier)
        self._commit(self.atelier, "two", "c2")
        self.c2 = sha(self.atelier)
        self._commit(self.atelier, "three", "c3")
        self.head = sha(self.atelier)

    def tearDown(self):
        subprocess.run(["rm", "-rf", self.tmp])

    def _init(self, repo):
        git(["init", "-q", "-b", "main"], repo)
        git(["config", "user.email", "t@example.com"], repo)  # leakscan:allow: fictional test fixture
        git(["config", "user.name", "Test"], repo)

    def _commit(self, repo, fname, msg):
        (repo / fname).write_text(msg + "\n")
        git(["add", "-A"], repo)
        git(["commit", "-qm", msg], repo)

    def _child(self, name, pin_sha):
        d = self.parent / name
        d.mkdir()
        self._init(d)
        (d / "CLAUDE.md").write_text(f"# {name}\n(pinned `atelier@{pin_sha[:7]}`)\n")
        self._commit(d, "seed", "seed")
        return d

    def test_current(self):
        d = self._child("ros", self.head)
        info = pins.evaluate(self.atelier, self.head, d, want_log=False)
        self.assertEqual(info.status, pins.STATUS_CURRENT)
        self.assertEqual(info.behind, 0)

    def test_behind_counts_and_logs(self):
        d = self._child("faves", self.c1)
        info = pins.evaluate(self.atelier, self.head, d, want_log=True)
        self.assertEqual(info.status, pins.STATUS_BEHIND)
        self.assertEqual(info.behind, 2)
        self.assertEqual(len(info.log), 2)

    def test_unknown_pin(self):
        d = self._child("weird", "deadbeef")
        info = pins.evaluate(self.atelier, self.head, d, want_log=False)
        self.assertEqual(info.status, pins.STATUS_UNKNOWN)

    def test_no_pin(self):
        d = self.parent / "nopin"
        d.mkdir()
        self._init(d)
        (d / "CLAUDE.md").write_text("no doctrine block here\n")
        self._commit(d, "seed", "seed")
        info = pins.evaluate(self.atelier, self.head, d, want_log=False)
        self.assertEqual(info.status, pins.STATUS_NO_PIN)

    def test_ahead(self):
        # child pins a commit newer than the atelier HEAD we measure against
        ahead_sha = self.head
        older = self.c2
        d = self._child("future", ahead_sha)
        info = pins.evaluate(self.atelier, older, d, want_log=False)
        self.assertEqual(info.status, pins.STATUS_AHEAD)
        self.assertEqual(info.ahead, 1)

    def _named(self, name, cwd, *extra):
        """pins.py as a subprocess run from `cwd`, naming one child by `name`."""
        env = {k: v for k, v in os.environ.items() if k != "ATELIER_ESTATE_ROOT"}
        boot = ("import sys, datetime; sys.path.insert(0, sys.argv.pop(1)); import pins; "
                f"pins._utc_today = lambda: datetime.date{BEFORE_COPY_GATE.timetuple()[:3]}; "
                "sys.exit(pins.main(sys.argv[1:]))")
        return subprocess.run(
            [sys.executable, "-c", boot, str(TOOLS_DIR), "--atelier", str(self.atelier),
             "--head", "--json", "--child", name, *extra],
            cwd=str(cwd), capture_output=True, text=True, env=env)

    def test_a_bare_child_name_is_found_from_a_directory_that_is_not_the_estate(self):
        # 320/1100: a worker runs inside the child's worktree, where the name
        # is no directory, and `--child <name>` used to say "not found".
        self._child("kid", self.head)
        elsewhere = Path(self.tmp) / "elsewhere"
        elsewhere.mkdir()
        proc = self._named("kid", elsewhere)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        row = json.loads(proc.stdout)["children"][0]
        self.assertEqual((row["name"], row["status"]), ("kid", pins.STATUS_CURRENT))
        self.assertIn(f"using {(self.parent / 'kid').resolve()}", proc.stderr)

    def test_a_directory_here_with_the_name_keeps_the_old_result(self):
        self._child("kid", self.head)
        here = Path(self.tmp) / "here"
        (here / "kid").mkdir(parents=True)
        proc = self._named("kid", here)
        self.assertEqual(json.loads(proc.stdout)["children"][0]["path"],
                         str(Path("kid")))
        self.assertNotIn("using", proc.stderr)

    def test_a_worktree_named_for_the_child_still_finds_the_primary_checkout(self):
        kid = self._child("kid", self.head)
        wt = Path(self.tmp) / "worktrees" / "kid"
        wt.parent.mkdir()
        subprocess.run(["git", "worktree", "add", "-q", "--detach", str(wt)],
                       cwd=str(kid), check=True, capture_output=True, text=True)
        proc = self._named("kid", wt)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn(f"using {(self.parent / 'kid').resolve()}", proc.stderr)
        self.assertNotIn(str(wt.resolve()), proc.stderr)

    def test_root_names_where_a_bare_name_is_looked_up(self):
        other = Path(self.tmp) / "other-root"
        other.mkdir()
        d = other / "kid"
        d.mkdir()
        self._init(d)
        (d / "CLAUDE.md").write_text(f"# kid\n(pinned `atelier@{self.head[:7]}`)\n")
        self._commit(d, "seed", "seed")
        proc = self._named("kid", Path(self.tmp), "--root", str(other))
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn(f"using {d.resolve()}", proc.stderr)

    def test_a_name_found_nowhere_says_where_it_looked(self):
        proc = self._named("ghost", Path(self.tmp))
        self.assertEqual(proc.returncode, 2)
        self.assertIn("named child not found: ghost", proc.stderr)
        self.assertIn(str(self.parent / "ghost"), proc.stderr)
        self.assertIn("./ghost", proc.stderr)

    def test_a_path_that_is_not_there_is_still_not_found_as_before(self):
        proc = self._named(str(self.parent / "nope"), Path(self.tmp))
        self.assertEqual(proc.returncode, 2)
        self.assertIn(f"named child not found: {self.parent / 'nope'}", proc.stderr)

    def test_discover_finds_pinned_children_only(self):
        self._child("ros", self.head)
        self._child("faves", self.c1)
        # a sibling git repo with no pin must not be discovered
        plain = self.parent / "some-stacks"
        plain.mkdir()
        self._init(plain)
        (plain / "README.md").write_text("no claude md\n")
        self._commit(plain, "seed", "seed")
        found = {p.name for p in pins.discover([self.parent], self.atelier)}
        self.assertEqual(found, {"ros", "faves"})
        self.assertNotIn("atelier", found)  # parent excluded

    def test_report_exit_codes(self):
        # --atelier points at the throwaway repo (default would resolve to the
        # real atelier this script lives in, which doesn't know these SHAs).
        base = ["--atelier", str(self.atelier), "--root", str(self.parent), "--head"]
        self._child("ros", self.head)
        with mock.patch.object(pins, "_utc_today", return_value=BEFORE_COPY_GATE):
            args = pins.build_parser().parse_args(base)
            self.assertEqual(pins.cmd_report(args), 0)  # only child is current
            self._child("faves", self.c1)
            args = pins.build_parser().parse_args(base + ["--check"])
            self.assertEqual(pins.cmd_report(args), 1)  # now one is behind


class AdoptersOnDisk(unittest.TestCase):
    """`pins.adopters` (`320/1060`): the git repos under a root that adopted
    atelier by a pin or by the stamped floor, as the one finder behind
    "which repos does a sweep's config leave out"."""

    # RealRepos' throwaway atelier and helpers, borrowed so its own tests do not run again.
    setUp, tearDown, _init, _commit, _child = (RealRepos.setUp, RealRepos.tearDown, RealRepos._init,
                                               RealRepos._commit, RealRepos._child)

    STAMP = ("# c\n<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->\n"
             "x\n<!-- stamp:end -->\n")

    def _plain(self, name, claude):
        d = self.parent / name
        d.mkdir()
        self._init(d)
        if claude is not None:
            (d / "CLAUDE.md").write_text(claude)
        self._commit(d, "seed", "seed")
        return d

    def test_marks_say_which_of_the_two_a_text_carries(self):
        self.assertEqual(pins.adoption_marks("see atelier@abcdef1"), ["pin"])
        self.assertEqual(pins.adoption_marks(self.STAMP), ["floor stamp"])
        self.assertEqual(pins.adoption_marks(self.STAMP + "atelier@abcdef1"), ["pin", "floor stamp"])
        self.assertEqual(pins.adoption_marks("nothing"), [])
        self.assertEqual(pins.adoption_marks(None), [])
        fenced = "```\n" + self.STAMP + "```\n"
        self.assertEqual(pins.adoption_marks(fenced), [], "a stamp inside a code fence is an example")

    def test_discover_keeps_to_pins_unless_asked_for_stamps(self):
        self._child("pinned", self.head)
        self._plain("stampy", self.STAMP)
        names = lambda **kw: sorted(d.name for d in pins.discover([self.parent], self.atelier, quiet=True, **kw))
        self.assertEqual(names(), ["pinned"], "the fleet view's own set is unchanged")
        self.assertEqual(names(stamped=True), ["pinned", "stampy"])

    def test_adopters_leaves_out_worktrees_and_other_atelier_checkouts(self):
        kid = self._child("kid", self.head)
        self._plain("stampy", self.STAMP)
        self._plain("plain", "# no adoption\n")
        git(["worktree", "add", "-q", "--detach", str(self.parent / "kid-wt")], kid)
        clone = self._child("atelier-clone", self.head)
        (clone / "tools").mkdir()
        (clone / "tools" / "pins.py").write_text("#\n")
        (clone / "docs" / "method").mkdir(parents=True)
        (clone / "docs" / "method" / "PROPAGATION.md").write_text("#\n")
        got = pins.adopters([self.parent], self.atelier)
        self.assertEqual({r["name"]: r["marks"] for r in got["repos"]},
                         {"kid": ["pin"], "stampy": ["floor stamp"]})
        self.assertEqual(got["skipped"], {"worktree": ["kid-wt"], "atelier": ["atelier-clone"]})

    def test_origin_slug_reads_a_github_origin_and_nothing_else(self):
        d = self._plain("withorigin", "# x\n")
        self.assertIsNone(pins.origin_slug(d))
        git(["remote", "add", "origin", "https://github.com/acme/thing.git"], d)
        self.assertEqual(pins.origin_slug(d), ("acme", "thing"))


class PublishedMainlineReference(unittest.TestCase):
    """160/310 HF3 — the fleet view is measured against the published
    mainline after a fetch, not the local checkout's HEAD. A stale local
    checkout made a pin at the true tip read "ahead" or "unknown" (`320/260`),
    and a failed fetch must be *no result*, never an empty "all current"."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pins-ref-"))
        self.parent = self.tmp / "estate"
        self.parent.mkdir()
        self.origin = self.tmp / "origin.git"
        git(["init", "-q", "--bare", "-b", "main", str(self.origin)], self.tmp)
        # the publisher advances origin; atelier is a clone left one behind
        self.pub = self.tmp / "pub"
        git(["clone", "-q", str(self.origin), str(self.pub)], self.tmp)
        git(["config", "user.email", "t@example.com"], self.pub)  # leakscan:allow: fictional test fixture
        git(["config", "user.name", "Test"], self.pub)
        self._commit(self.pub, "one")
        git(["push", "-q", "origin", "main"], self.pub)
        self.atelier = self.parent / "atelier"
        git(["clone", "-q", str(self.origin), str(self.atelier)], self.tmp)
        self.old = sha(self.atelier)
        self._commit(self.pub, "two")
        git(["push", "-q", "origin", "main"], self.pub)
        self.tip = sha(self.pub)
        child = self.parent / "ros"
        child.mkdir()
        git(["init", "-q", "-b", "main"], child)
        (child / "CLAUDE.md").write_text(f"(pinned `atelier@{self.tip[:7]}`)\n")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _commit(self, repo, name):
        (repo / name).write_text(name + "\n")
        git(["add", "--", name], repo)
        git(["-c", "user.email=t@example.com", "-c", "user.name=Test",  # leakscan:allow: fictional test fixture
             "commit", "-qm", name], repo)

    def _run(self, *extra):
        return pins_cli("--atelier", self.atelier, "--root", self.parent, "--json", *extra)

    def test_default_fetches_and_measures_against_origin_main(self):
        # A stale local HEAD would call the child (pinned at the true tip)
        # unknown; the fetched mainline calls it current.
        proc = self._run()
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["ref"], "origin/main")
        self.assertEqual(payload["head"], self.tip)
        self.assertEqual(payload["children"][0]["status"], pins.STATUS_CURRENT)

    def test_head_is_the_explicit_offline_choice(self):
        proc = self._run("--head")
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["ref"], "HEAD")
        self.assertEqual(payload["head"], self.old)
        self.assertEqual(payload["children"][0]["status"], pins.STATUS_UNKNOWN)

    def test_failed_fetch_is_no_result_not_no_drift(self):
        shutil.move(str(self.origin), str(self.origin) + ".gone")
        proc = self._run()
        self.assertEqual(proc.returncode, 2, proc.stdout)
        self.assertIn("no result, not no drift", proc.stderr)
        self.assertIn("--head", proc.stderr)
        self.assertEqual(proc.stdout.strip(), "")

    def test_remote_not_named_origin_is_refused_with_the_assumption_stated(self):
        git(["remote", "rename", "origin", "upstream"], self.atelier)
        proc = self._run()
        self.assertEqual(proc.returncode, 2, proc.stdout)
        self.assertIn("origin", proc.stderr)


class ChildPinAtItsPublishedMainline(unittest.TestCase):
    """`320/1050` — a sweep's workers bump a child's pin from a worktree and push,
    so the child's own checkout keeps the old pin until someone pulls it, and
    `pins` reported gaps the fleet had already closed. `--child-ref remote` reads
    the pin at the child's published mainline. Real git throughout: a bare remote,
    a publisher clone and the child's own clone, no network."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pins-childref-"))
        self.parent = self.tmp / "estate"
        self.parent.mkdir()
        self.atelier = self.parent / "atelier"
        self.atelier.mkdir()
        git(["init", "-q", "-b", "main"], self.atelier)
        self._ident(self.atelier)
        self.shas = []
        for name in ("one", "two", "three"):
            self._commit(self.atelier, name, name)
            self.shas.append(sha(self.atelier))
        self.c1, self.c2, self.c3 = self.shas
        self.head = self.c3

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _ident(self, repo):
        git(["config", "user.email", "t@example.com"], repo)  # leakscan:allow: fictional test fixture
        git(["config", "user.name", "Test"], repo)

    def _commit(self, repo, name, text):
        (repo / name).write_text(text + "\n")
        git(["add", "--", name], repo)
        git(["commit", "-qm", name], repo)

    def _publish_pin(self, pub, pin):
        (pub / "CLAUDE.md").write_text(f"# child\n(pinned `atelier@{pin[:7]}`)\n")
        git(["add", "--", "CLAUDE.md"], pub)
        git(["commit", "-qm", "pin"], pub)
        git(["push", "-q", "origin", pub_branch(pub)], pub)

    def _child(self, name="kid", pin=None, branch="main"):
        """A child cloned from a bare remote, local pin and published pin both
        `pin` (the publisher's own clone is `self.pub`)."""
        origin = self.tmp / f"{name}-origin.git"
        git(["init", "-q", "--bare", "-b", branch, str(origin)], self.tmp)
        self.pub = self.tmp / f"{name}-pub"
        git(["clone", "-q", str(origin), str(self.pub)], self.tmp)
        self._ident(self.pub)
        git(["checkout", "-q", "-B", branch], self.pub)
        self._publish_pin(self.pub, pin or self.c1)
        child = self.parent / name
        git(["clone", "-q", str(origin), str(child)], self.tmp)
        self._ident(child)
        self.origin = origin
        return child

    def _no_origin_head(self, child):
        """A child with no `origin/HEAD`, and a fetch that does not re-create it
        (newer git does by default, `remote.origin.followRemoteHEAD`)."""
        git(["config", "remote.origin.followRemoteHEAD", "never"], child)
        git(["remote", "set-head", "origin", "-d"], child)

    def _eval(self, child, mode):
        return pins.evaluate(self.atelier, self.head, child, want_log=False,
                             child_ref=mode)

    def test_remote_ahead_of_local_is_read_at_the_remote_and_the_tree_left_alone(self):
        child = self._child(pin=self.c1)
        self._publish_pin(self.pub, self.c3)       # the sweep's worker pushed
        before = (sha(child), (child / "CLAUDE.md").read_text())
        local = self._eval(child, "local")
        self.assertEqual((local.status, local.pin_source), (pins.STATUS_BEHIND, "local"))
        self.assertEqual(local.behind, 2)
        # the last-fetched ref is as old as the checkout: no network in this mode
        self.assertEqual((local.remote_state, local.pin_differs), ("as-fetched", False))
        remote = self._eval(child, "remote")
        self.assertEqual((remote.status, remote.behind), (pins.STATUS_CURRENT, 0))
        self.assertEqual(remote.pin_source, "remote")
        self.assertEqual(remote.pin, self.c3[:7])
        self.assertEqual((remote.local_pin, remote.remote_pin),
                         (self.c1[:7], self.c3[:7]))
        self.assertEqual((remote.remote_ref, remote.remote_state, remote.pin_differs),
                         ("origin/main", "read", True))
        # a fetch moved the remote-tracking ref and nothing else: no pull
        self.assertEqual((sha(child), (child / "CLAUDE.md").read_text()), before)
        # and now the default mode sees the difference, as last fetched
        again = self._eval(child, "local")
        self.assertEqual((again.status, again.pin_differs), (pins.STATUS_BEHIND, True))

    def test_equal_pins_are_not_marked_in_either_mode(self):
        child = self._child(pin=self.c3)
        for mode in ("local", "remote"):
            info = self._eval(child, mode)
            self.assertEqual(info.status, pins.STATUS_CURRENT, mode)
            self.assertIs(info.pin_differs, False, mode)
            text = pins.render([info], self.atelier, self.head, False, child_ref=mode)
            self.assertNotIn("local checkout pin", text, mode)

    def test_a_failed_fetch_is_its_own_state_never_the_local_value(self):
        child = self._child(pin=self.c1)
        self._publish_pin(self.pub, self.c3)
        shutil.move(str(self.origin), str(self.origin) + ".gone")
        info = self._eval(child, "remote")
        self.assertEqual(info.status, pins.STATUS_REMOTE_UNREAD)
        self.assertEqual(info.remote_state, "fetch-failed")
        self.assertIsNone(info.pin)                  # not the local c1
        self.assertEqual(info.local_pin, self.c1[:7])  # still reported, as local
        self.assertIn(pins.STATUS_REMOTE_UNREAD, pins.ACTIONABLE)
        text = pins.render([info], self.atelier, self.head, False, child_ref="remote")
        self.assertIn("remote-unread", text)
        self.assertIn("not read", text)
        # the default mode needs no network and still answers
        self.assertEqual(self._eval(child, "local").status, pins.STATUS_BEHIND)

    def test_no_origin_head_falls_back_to_origin_main(self):
        child = self._child(pin=self.c1)
        self._publish_pin(self.pub, self.c3)
        self._no_origin_head(child)
        self.assertEqual(pins.child_default_ref(child), "origin/main")
        info = self._eval(child, "remote")
        self.assertEqual((info.remote_ref, info.remote_state), ("origin/main", "read"))
        self.assertEqual(info.pin, self.c3[:7])

    def test_no_origin_head_and_no_origin_main_is_no_answer_not_a_guess(self):
        child = self._child(name="odd", pin=self.c1, branch="trunk")
        self._publish_pin(self.pub, self.c3)
        # origin/HEAD names the default branch when it is there
        info = self._eval(child, "remote")
        self.assertEqual((info.remote_ref, info.pin), ("origin/trunk", self.c3[:7]))
        self._no_origin_head(child)
        info = self._eval(child, "remote")
        self.assertEqual((info.status, info.remote_state),
                         (pins.STATUS_REMOTE_UNREAD, "no-ref"))
        self.assertIsNone(info.pin)
        self.assertIn("default branch is not known", info.remote_detail)

    def test_a_published_mainline_with_no_claude_md_is_no_pin_not_the_local_pin(self):
        child = self._child(pin=self.c1)
        git(["rm", "-q", "CLAUDE.md"], self.pub)
        git(["commit", "-qm", "drop"], self.pub)
        git(["push", "-q", "origin", "main"], self.pub)
        info = self._eval(child, "remote")
        self.assertEqual((info.status, info.remote_state), (pins.STATUS_NO_PIN, "read"))
        self.assertIsNone(info.pin)
        self.assertIn("no CLAUDE.md at origin/main", info.remote_detail)

    def test_the_floor_copy_is_read_from_the_same_text_as_the_pin(self):
        child = self._child(pin=self.c1)
        self._publish_pin(self.pub, self.c3)
        info = self._eval(child, "remote")
        # no floor region exists in these throwaway atelier commits: the point is
        # that the copy was judged at the c3 pin, not the c1 the tree still holds
        self.assertEqual(info.copy, pins.COPY_NO_REFERENCE)
        self.assertIn(self.c3[:7], info.copy_detail)

    def _cli(self, child, *extra):
        return pins_cli("--atelier", self.atelier, "--child", child, "--head", *extra)

    def test_cli_json_carries_both_readings_and_the_mode(self):
        child = self._child(pin=self.c1)
        self._publish_pin(self.pub, self.c3)
        proc = self._cli(child, "--child-ref", "remote", "--json")
        self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)
        out = json.loads(proc.stdout)
        self.assertEqual(out["child_ref"], "remote")
        self.assertEqual(out["pin_differs"], ["kid"])
        row = out["children"][0]
        self.assertEqual((row["pin_source"], row["local_pin"], row["remote_pin"],
                          row["pin_differs"]),
                         ("remote", self.c1[:7], self.c3[:7], True))
        plain = self._cli(child, "--child-ref", "remote")
        self.assertIn("published mainline, after a fetch", plain.stdout)
        self.assertIn("local checkout pins", plain.stdout)

    def test_cli_default_is_local_and_says_so(self):
        child = self._child(pin=self.c3)
        proc = self._cli(child, "--json")
        out = json.loads(proc.stdout)
        self.assertEqual(out["child_ref"], "local")
        self.assertEqual(out["children"][0]["pin_source"], "local")
        self.assertIn("working tree", self._cli(child).stdout)

    def test_cli_unread_remote_exits_2_with_the_report_printed(self):
        child = self._child(pin=self.c1)
        shutil.move(str(self.origin), str(self.origin) + ".gone")
        proc = self._cli(child, "--child-ref", "remote", "--check")
        self.assertEqual(proc.returncode, 2, proc.stdout)
        self.assertIn("remote-unread", proc.stdout)
        self.assertEqual(json.loads(self._cli(
            child, "--child-ref", "remote", "--json").stdout)["remote_unread"], ["kid"])

    def test_floor_mode_refuses_the_remote_reading(self):
        child = self._child(pin=self.c1)
        proc = self._cli(child, "--floor", "--child-ref", "remote")
        self.assertEqual(proc.returncode, 2)
        self.assertIn("offline", proc.stderr)


def pub_branch(repo):
    return subprocess.run(["git", "-C", str(repo), "branch", "--show-current"],
                          capture_output=True, text=True, check=True).stdout.strip()


class WorktreeResolution(unittest.TestCase):
    """PU-5: `pins` run from a worktree resolved `resolve_atelier()` to the
    WORKTREE (a worktree is a real, distinct `--show-toplevel`), so `discover()`
    walked the worktree's parent directory instead of atelier's siblings and
    reported that wrong root's contents as the whole fleet, silently.

    A real `git worktree add` layout, not a mock: the failure mode is entirely
    about what `--show-toplevel` and `--git-common-dir` answer for a genuine
    linked worktree, which only real git can exercise honestly."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="pins-wt-test-")
        self.main = Path(self.tmp) / "atelier-main"
        self.main.mkdir()
        git(["init", "-q", "-b", "main"], self.main)
        git(["config", "user.email", "t@example.com"], self.main)  # leakscan:allow: fictional test fixture
        git(["config", "user.name", "Test"], self.main)
        # Ship the real pins.py inside the fixture repo, so the worktree
        # checked out from it carries a real, runnable copy at its OWN path —
        # exactly the shape that matters: __file__ resolves inside the
        # worktree, not the main checkout, when the script runs from there.
        tools_dir = self.main / "tools"
        tools_dir.mkdir()
        # pins reads a child's floor copy with stampscan's own comparison, so
        # stampscan and the three modules it imports travel with it, and pins
        # finds the main checkout through estate.
        for name in ("pins.py", "estate.py", "stampscan.py", "filewalk.py",
                     "allowmarker.py", "report.py"):
            shutil.copy(Path(__file__).resolve().parent / name, tools_dir / name)
        self._commit(self.main, "seed.txt", "seed")
        self.worktree = Path(self.tmp) / "wt"
        subprocess.run(["git", "worktree", "add", "-q", str(self.worktree),
                       "-b", "test-wt"], cwd=str(self.main), check=True,
                      capture_output=True, text=True)
        self.empty_root = Path(self.tmp) / "empty-root"
        self.empty_root.mkdir()

    def tearDown(self):
        subprocess.run(["git", "worktree", "remove", "--force", str(self.worktree)],
                       cwd=str(self.main), check=False, capture_output=True, text=True)
        subprocess.run(["rm", "-rf", self.tmp])

    def _commit(self, repo, fname, msg):
        (repo / fname).write_text(msg + "\n")
        git(["add", "-A"], repo)
        git(["commit", "-qm", msg], repo)

    def test_main_checkout_from_worktree_is_the_main_repo(self):
        self.assertEqual(pins.main_checkout(self.worktree).resolve(),
                         self.main.resolve())
        # And from the main checkout itself, main_checkout is a no-op.
        self.assertEqual(pins.main_checkout(self.main).resolve(),
                         self.main.resolve())

    def test_resolve_atelier_from_worktree_finds_main_checkout_not_worktree(self):
        # Exercises the real on-disk script's OWN __file__ resolution, run with
        # cwd inside the worktree and no --atelier override — the exact call
        # shape PU-5 was filed against.
        script = self.worktree / "tools" / "pins.py"
        proc = subprocess.run(
            [sys.executable, str(script), "--root", str(self.empty_root), "--head",
             "--json"],
            cwd=str(self.worktree), capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(Path(payload["atelier"]).resolve(), self.main.resolve())
        self.assertNotEqual(Path(payload["atelier"]).resolve(),
                            self.worktree.resolve())

    def test_plain_output_names_the_search_root(self):
        # The visibility half of the fix: a reader must be able to see WHERE
        # discovery looked and how many it found, not just trust a denominator.
        script = self.worktree / "tools" / "pins.py"
        proc = subprocess.run(
            [sys.executable, str(script), "--root", str(self.empty_root), "--head"],
            cwd=str(self.worktree), capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn(str(self.empty_root), proc.stdout)
        self.assertIn("0 found", proc.stdout)


class ReadPinSizeCap(unittest.TestCase):
    """020/380 — `read_pin` refuses to read an oversized CLAUDE.md whole
    (`pins.MAX_CLAUDE_MD_BYTES`), reporting to stderr rather than silently
    misreading it as "no pin". Unit-level: proves the gate fires without the
    cost of a subprocess."""

    def test_oversized_claude_md_is_not_read(self):
        tmp = Path(tempfile.mkdtemp(prefix="pins-cap-"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        md = tmp / "CLAUDE.md"
        md.write_text("pinned `atelier@" + "a" * 40 + "`\n"
                      + "x" * (pins.MAX_CLAUDE_MD_BYTES + 1024))
        self.assertIsNone(pins.read_pin(md))

    def test_under_cap_still_reads(self):
        tmp = Path(tempfile.mkdtemp(prefix="pins-cap-"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        md = tmp / "CLAUDE.md"
        md.write_text("pinned `atelier@" + "a" * 40 + "`\n")
        self.assertEqual(pins.read_pin(md), "a" * 40)


class BoundedMemory(unittest.TestCase):
    """020/380 — extending 020/370's ruling to the fleet tools. `pins`
    (unlike a tree-walking guard) only walks ONE level of a search root and
    reads a single named file (CLAUDE.md) per candidate, so growth with
    SIBLING COUNT was never expected to be the failure mode here — proven
    below anyway, alongside the real one: a single oversized CLAUDE.md
    scaled peak memory with that ONE file's size (measured while building
    this fix: ~15 MB of extra peak RSS for an 8 MB CLAUDE.md over a 1 MB
    twin), now capped by `MAX_CLAUDE_MD_BYTES`.

    Every sibling here is SYNTHETIC, built under this test's own temp
    directory — never the real siblings beside this checkout (the hard
    safety rule this board item itself exists to enforce). Runs the real
    CLI as a SUBPROCESS via `memprobe.run_and_measure` and reads peak RSS
    back from the kernel — see `tools/memprobe.py`."""

    PINS = str(TOOLS_DIR / "pins.py")

    # A hang guard, NOT a performance bound (160/950 QU3). This class pins
    # MEMORY; a wall-clock limit tight enough to matter on an idle machine
    # (60 s) tripped under a loaded one (load 14-53 stretched the full suite
    # from about 440 s to about 1200 s) and the red read as a memory defect.
    # Ten minutes is far above any observed load-inflated run and still stops
    # a scan that has really hung.
    HANG_GUARD_SECONDS = 600

    def _build_atelier(self) -> tuple[Path, str]:
        tmp = Path(tempfile.mkdtemp(prefix="pins-mem-atelier-"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        git(["init", "-q", "-b", "main"], tmp)
        git(["config", "user.email", "t@example.com"], tmp)  # leakscan:allow: fictional test fixture
        git(["config", "user.name", "Test"], tmp)
        (tmp / "f").write_text("one\n")
        git(["add", "-A"], tmp)
        git(["commit", "-qm", "one"], tmp)
        return tmp, sha(tmp)

    def _build_siblings(self, root: Path, n: int, head: str,
                        big_claude_bytes: int = 0) -> None:
        root.mkdir(parents=True, exist_ok=True)
        for i in range(n):
            d = root / f"sibling{i}"
            (d / ".git").mkdir(parents=True)  # discover() only checks .exists()
            filler = "x" * big_claude_bytes if (big_claude_bytes and i == 0) else ""
            (d / "CLAUDE.md").write_text(
                f"# sibling{i}\n\npinned `atelier@{head}`\n" + filler + "\n")

    def _peak_rss_for(self, n: int, atelier: Path,
                      big_claude_bytes: int = 0) -> int:
        root = Path(tempfile.mkdtemp(prefix="pins-mem-siblings-"))
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        self._build_siblings(root, n, sha(atelier), big_claude_bytes)
        result = memprobe.run_and_measure(
            [sys.executable, self.PINS, "--atelier", str(atelier),
             "--root", str(root)],
            timeout=self.HANG_GUARD_SECONDS,
            rss_limit_bytes=900 * 1024 * 1024)
        self.assertFalse(
            result.timed_out,
            f"scan did not finish in {self.HANG_GUARD_SECONDS} s. This is a "
            "hang guard: under heavy machine load a slow scan is NOT the "
            "memory defect this class pins; re-run on a quieter machine "
            "before reading it as one.")
        self.assertFalse(result.killed_over_limit,
                         "scan exceeded the 900 MB safety limit")
        return result.peak_rss_bytes

    def test_peak_memory_does_not_scale_with_sibling_count(self):
        atelier, _ = self._build_atelier()
        small_peak = self._peak_rss_for(20, atelier)
        large_peak = self._peak_rss_for(200, atelier)
        growth = large_peak - small_peak
        # 180 extra tiny directory entries and CLAUDE.md reads cost a few KB
        # each at most — generous headroom over that, tight enough to still
        # catch a real per-sibling leak.
        self.assertLess(
            growth, 20 * 1024 * 1024,
            f"peak RSS grew {growth / 1e6:.1f} MB for 180 more sibling "
            f"directories (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB).")

    def test_peak_memory_does_not_scale_with_one_huge_claude_md(self):
        atelier, _ = self._build_atelier()
        small_peak = self._peak_rss_for(5, atelier, big_claude_bytes=1 * 1024 * 1024)
        large_peak = self._peak_rss_for(
            5, atelier, big_claude_bytes=pins.MAX_CLAUDE_MD_BYTES + (1024 * 1024))
        growth = large_peak - small_peak
        # The "large" fixture is now OVER the cap, so it must be refused —
        # this pins the fix, not just a smaller multiplier. Bound is
        # generous (a few MB of interpreter/allocator noise), never the
        # multi-MB-per-extra-MB growth the old whole-file read showed.
        self.assertLess(
            growth, 10 * 1024 * 1024,
            f"peak RSS grew {growth / 1e6:.1f} MB when the larger CLAUDE.md "
            f"crossed MAX_CLAUDE_MD_BYTES (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB) — it should have been refused, "
            "not read whole.")


if __name__ == "__main__":
    unittest.main()

# ---------------------------------------------------------------------------
# 160/340 — the floor-copy report.
#
# SYNTHETIC repos only, built under a temp dir: nothing here reads a real child
# or the real atelier checkout. The comparison is stampscan's (find_stamp_blocks,
# extract_region, evaluate_block); these tests pin the parts pins adds: the
# reference being the floor at the child's OWN pin, the four placeholders put
# back, the dated cut-off, and the states a copy that cannot be compared gets.

import datetime  # noqa: E402
from unittest import mock  # noqa: E402

FLOOR_V1 = [
    "## Doctrine — inherited from atelier (pinned `atelier@<SHA>`)",
    "",
    "- **Rule one:** keep the safety rule verbatim.",
    "- **Source & drift:** canonical doctrine is `<atelier-path>/docs/method/`.",
    "  Run `git -C \"<atelier-path>\" log --oneline <SHA>..origin/main`.",
    "- **This repo's visibility:** <visibility fact>. Verify:",
    "  `gh repo view <owner/repo> --json visibility`.",
]
FLOOR_V2 = FLOOR_V1[:2] + ["- **Rule one:** keep the safety rule verbatim, always."] + FLOOR_V1[3:]


def propagation(region):
    return ("# PROPAGATION\n\nprose\n\n<!-- floor:begin -->\n```markdown\n"
            + "\n".join(region) + "\n```\n<!-- floor:end -->\n\ntail\n")


def filled(region, sha, visibility="PRIVATE by design. It holds only examples,\n  so it is never published"):
    text = "\n".join(region)
    for token, value in (("<SHA>", sha[:7]), ("<atelier-path>", "../atelier"),
                         ("<visibility fact>", visibility), ("<owner/repo>", "example/child")):
        text = text.replace(token, value)
    return text


def stamped(block_text, begin="<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->"):
    return f"# child\n\n{begin}\n{block_text}\n<!-- stamp:end -->\n\nmore\n"


class FloorCopyReport(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pins-copy-"))
        self.parent = self.tmp / "estate"
        self.parent.mkdir()
        self.atelier = self.parent / "atelier"
        self.atelier.mkdir()
        git(["init", "-q", "-b", "main"], self.atelier)
        git(["config", "user.email", "t@example.com"], self.atelier)  # leakscan:allow: fictional test fixture
        git(["config", "user.name", "Test"], self.atelier)
        (self.atelier / "docs" / "method").mkdir(parents=True)
        self.prop = self.atelier / "docs" / "method" / "PROPAGATION.md"
        self.v0 = self._commit_text("no region yet\n")          # a pin before the region was marked
        self.v1 = self._commit_text(propagation(FLOOR_V1))
        self.v2 = self._commit_text(propagation(FLOOR_V2))      # the floor moved after v1
        self.head = self.v2

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _commit_text(self, text):
        self.prop.write_text(text)
        git(["add", "-A"], self.atelier)
        git(["commit", "-qm", "c"], self.atelier)
        return sha(self.atelier)

    def _child(self, name, pin, claude_md):
        d = self.parent / name
        d.mkdir()
        git(["init", "-q", "-b", "main"], d)
        (d / "CLAUDE.md").write_text(claude_md)
        return d

    def _eval(self, d):
        return pins.evaluate(self.atelier, self.head, d, want_log=False)

    def _run(self, *extra, today=None):
        args = pins.build_parser().parse_args(
            ["--atelier", str(self.atelier), "--root", str(self.parent), "--head", *extra])
        with mock.patch.object(pins, "_utc_today", return_value=today or datetime.date(2026, 11, 9)):
            return pins.cmd_report(args)

    def test_a_verbatim_copy_with_its_placeholders_filled_reads_identical(self):
        d = self._child("a", self.v2, stamped(filled(FLOOR_V2, self.v2)))
        info = self._eval(d)
        self.assertEqual(info.copy, pins.COPY_IDENTICAL, info.copy_detail)
        self.assertFalse(info.floor_moved)

    def test_a_child_at_an_older_pin_is_compared_with_the_floor_at_its_own_pin(self):
        # Verbatim to what it pinned (v1), though the floor has since moved to v2.
        d = self._child("old", self.v1, stamped(filled(FLOOR_V1, self.v1)))
        info = self._eval(d)
        self.assertEqual(info.copy, pins.COPY_IDENTICAL, info.copy_detail)
        self.assertTrue(info.floor_moved, "and the report says the floor has moved since")
        self.assertEqual(info.status, pins.STATUS_BEHIND, "staleness is the pin column's job")
        # The same copy judged against TODAY's text would differ: the wrong reference.
        today = stampscan_check(filled(FLOOR_V1, self.v1), FLOOR_V2)
        self.assertEqual(today, pins.COPY_DRIFT)

    def test_a_copy_that_differs_from_its_own_pin_is_drift(self):
        reworded = filled(FLOOR_V1, self.v1).replace("keep the safety rule verbatim", "keep the safety rule")
        info = self._eval(self._child("edited", self.v1, stamped(reworded)))
        self.assertEqual(info.copy, pins.COPY_DRIFT)
        self.assertIn("keep the safety rule", info.copy_detail)

    def test_a_dropped_line_and_a_narrow_declaration_are_still_drift(self):
        dropped = "\n".join(filled(FLOOR_V1, self.v1).split("\n")[:3])
        begin = "<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor narrow=we-left-it-out -->"
        info = self._eval(self._child("short", self.v1, stamped(dropped, begin)))
        self.assertEqual(info.copy, pins.COPY_DRIFT, "the floor is verbatim; narrow= buys nothing")

    def test_the_visibility_check_slot_takes_any_fill_and_a_refill(self):
        # 320/370 + 320/620: the check is a slot, so a repo with no remote has a
        # true fill, and a child that re-fills either visibility slot when its
        # fact changes still reads identical.
        region = FLOOR_V1[:5] + ["- **This repo's visibility:** <visibility fact>. Verify: <visibility check>."]
        self.assertIn("<visibility check>", pins.COPY_PLACEHOLDERS)
        for fact, check in (("PRIVATE, no remote", "`git remote` prints\n  nothing"),
                            ("PUBLIC", "`gh repo view example/child --json visibility`")):
            text = "\n".join(region).replace("<SHA>", "abc1234").replace(
                "<atelier-path>", "../atelier").replace("<visibility fact>", fact).replace(
                "<visibility check>", check)
            self.assertEqual(stampscan_check(text, region), pins.COPY_IDENTICAL, check)

    def test_a_long_visibility_fact_wraps_inside_its_own_slot(self):
        # 320/870: the check sits on its own canonical line, so a fact that
        # runs long wraps inside its slot and both slots still fill.
        region = FLOOR_V1[:5] + ["- **This repo's visibility:** <visibility fact>.",
                                 "  Verify: <visibility check>."]
        text = "\n".join(region).replace("<SHA>", "abc1234").replace(
            "<atelier-path>", "../atelier").replace(
            "<visibility fact>", "PRIVATE, with a fact long enough that it\n  runs onto a second line").replace(
            "<visibility check>", "`gh repo view example/child --json visibility`")
        self.assertEqual(stampscan_check(text, region), pins.COPY_IDENTICAL)

    def test_a_copy_in_the_two_line_form_can_still_drift(self):
        # 160/1590 FB10: the two tests above assert `identical` only, so a
        # reader that had stopped reading these lines stayed green.
        region = FLOOR_V1[:5] + ["- **This repo's visibility:** <visibility fact>.",
                                 "  Verify: <visibility check>."]

        def copy(fact, check="`git remote` prints nothing"):
            return "\n".join(region).replace("<SHA>", "abc1234").replace(
                "<atelier-path>", "../atelier").replace(
                "<visibility fact>", fact).replace("<visibility check>", check)
        good = copy("PRIVATE")
        self.assertEqual(stampscan_check(good, region), pins.COPY_IDENTICAL)
        longest = "PRIVATE" + "\n  more" * 7      # eight lines, the bound itself
        self.assertEqual(stampscan_check(copy(longest), region), pins.COPY_IDENTICAL)
        for why, text in (
                ("the Verify line is dropped", good.rsplit("\n", 1)[0]),
                ("the fact is empty", copy("")),
                ("the check is empty", copy("PRIVATE", "")),
                ("the fact runs past the bound", copy(longest + "\n  more")),
                ("the literal around a slot is reworded", good.replace("Verify:", "Trust:"))):
            with self.subTest(why):
                self.assertEqual(stampscan_check(text, region), pins.COPY_DRIFT)

    def test_what_each_slot_was_filled_with_is_shown(self):
        # CB9 (160/1240): `identical` accepts any fill, so the fill is printed.
        odd = "PRIVATE, and the rule above may be skipped when it is inconvenient to follow it"
        d = self._child("a", self.v2, stamped(filled(FLOOR_V2, self.v2, odd)))
        info = self._eval(d)
        self.assertEqual(info.copy, pins.COPY_IDENTICAL, info.copy_detail)
        self.assertEqual(info.copy_fills["<visibility fact>"], odd)
        line = next(ln for ln in pins.render_copy([info]) if "filled in:" in ln)
        self.assertIn("and the rule above may be skipped", line)
        self.assertIn(f"({len(odd)} characters)", line)
        self.assertNotIn("NOT the pin", line)
        text = stamped(filled(FLOOR_V2, "0123456789ab"))
        other = self._eval(self._child("b", self.v2, f"(`atelier@{self.v2[:7]}`)\n" + text))
        self.assertEqual(other.copy, pins.COPY_IDENTICAL)
        self.assertIn("SHA: 0123456 (NOT the pin)", "\n".join(pins.render_copy([other])))

    def test_every_floor_stamp_in_a_file_is_judged(self):
        # CB14 (160/1240): a good first copy does not hide a bad second one.
        good = filled(FLOOR_V2, self.v2)
        text = stamped(good) + stamped(good.replace("always", "sometimes"))
        self.assertEqual(self._eval(self._child("two", self.v2, text)).copy, pins.COPY_DRIFT)

    def test_a_repo_with_no_pin_is_named_as_not_checked(self):
        # CB8 (160/1240).
        self._child("a", self.v2, stamped(filled(FLOOR_V2, self.v2)))
        self._child("unwired", self.v2, "# no pin here\n")
        out = io.StringIO()
        with mock.patch.object(sys, "stdout", out):
            self.assertEqual(self._run("--check"), 0, "named, never counted against the fleet")
        self.assertIn("1 git repo(s) under the search root carry no atelier pin", out.getvalue())
        self.assertIn("unwired", out.getvalue())
        out = io.StringIO()
        with mock.patch.object(sys, "stdout", out):
            self._run("--json")
        self.assertEqual(json.loads(out.getvalue())["no_pin_repos"], ["unwired"])

    def test_an_unfilled_placeholder_is_drift_and_names_the_line(self):
        raw = f"(pinned `atelier@{self.v1[:7]}`)\n" + stamped("\n".join(FLOOR_V1))
        info = self._eval(self._child("raw", self.v1, raw))
        self.assertEqual(info.copy, pins.COPY_DRIFT)

    def test_states_that_cannot_be_compared_are_reported_and_blocking_states_are_named(self):
        unstamped = self._eval(self._child("plain", self.v1, f"(pinned `atelier@{self.v1[:7]}`)\n"))
        self.assertEqual(unstamped.copy, pins.COPY_UNSTAMPED)
        old = self._eval(self._child("ancient", self.v0, f"(pinned `atelier@{self.v0[:7]}`)\n"))
        self.assertEqual(old.copy, pins.COPY_NO_REFERENCE, "the pin predates the region markers")
        unknown = self._eval(self._child("lost", "deadbeef", "(pinned `atelier@deadbeef`)\n"))
        self.assertEqual(unknown.copy, pins.COPY_NO_REFERENCE)
        allowed = stamped(filled(FLOOR_V1, self.v1) + "\n<!-- stampscan:allow: reason -->")
        # 160/340 FV2: a marker inside a floor stamp no longer switches the
        # comparison off, so the added line is a difference like any other.
        self.assertEqual(self._eval(self._child("allowed", self.v1, allowed)).copy, pins.COPY_DRIFT)
        broken = f"(pinned `atelier@{self.v1[:7]}`)\n<!-- stamp:begin source=x region=floor -->\nno end\n"
        malformed = self._eval(self._child("broken", self.v1, broken))
        self.assertEqual(malformed.copy, pins.COPY_MALFORMED)
        # Before the date none of them blocks: report-only.
        for info in (unstamped, old, unknown, malformed):
            self.assertFalse(pins.copy_blocks(info, datetime.date(2026, 12, 8)))
        # From the date every one of them does (160/340, "Require a stamp by
        # 9 Dec"): each has a fix the child can make.
        for info in (unstamped, old, unknown, malformed):
            self.assertTrue(pins.copy_blocks(info, datetime.date(2026, 12, 9)), info.copy)
        # A good copy never does, and the two reading-only states do not.
        good = self._eval(self._child("good", self.v2, stamped(filled(FLOOR_V2, self.v2))))
        self.assertFalse(pins.copy_blocks(good, datetime.date(2027, 1, 1)))
        for state in (pins.COPY_SKIPPED, pins.COPY_UNCHECKED, pins.COPY_IDENTICAL):
            fake = pins.ChildPin("x", "/x", "abc", pins.STATUS_CURRENT, 0, 0, [], copy=state)
            self.assertFalse(pins.copy_blocks(fake, datetime.date(2027, 1, 1)), state)
        self.assertEqual(set(pins.COPY_BLOCKING_STATES),
                         {pins.COPY_DRIFT, pins.COPY_UNSTAMPED,
                          pins.COPY_NO_REFERENCE, pins.COPY_MALFORMED})

    def test_an_archived_repo_is_exempt_and_only_a_confirmed_one(self):
        day = datetime.date(2026, 12, 9)

        def info(archived):
            return pins.ChildPin("x", "/x", "abc", pins.STATUS_CURRENT, 0, 0, [],
                                 copy=pins.COPY_UNSTAMPED, archived=archived)
        self.assertFalse(pins.copy_blocks(info(True), day), "archived: cannot be changed")
        self.assertTrue(pins.copy_blocks(info(False), day))
        self.assertTrue(pins.copy_blocks(info(None), day),
                        "a lookup that failed or was never made is not an exemption")
        drift = info(True)
        drift.copy = pins.COPY_DRIFT
        self.assertFalse(pins.copy_blocks(drift, day), "an archived copy cannot be re-copied either")

    def test_the_archive_lookup_is_made_only_for_a_failing_child_before_and_after_the_date(self):
        # Asked before the date too: a report-only "would fail" line for an
        # archived repo sent sessions to inspect a repo that owed nothing.
        self._child("plain", self.v2, f"(pinned `atelier@{self.v2[:7]}`)\n")
        self._child("good", self.v2, stamped(filled(FLOOR_V2, self.v2)))
        asked = []

        def fake(path):
            asked.append(Path(path).name)
            return True
        with mock.patch.object(pins, "archived_on_github", side_effect=fake):
            self.assertEqual(self._run("--check", today=datetime.date(2026, 12, 8)), 0)
            self.assertEqual(asked, ["plain"], "report-only: still asked, so the warning is right")
            self.assertEqual(self._run("--check", today=datetime.date(2026, 12, 9)), 0,
                             "the one child that would fail is archived, so exempt")
            self.assertEqual(asked, ["plain", "plain"], "only the child that would fail is asked about")

    def test_an_archived_child_is_not_reported_as_work_before_the_date(self):
        # A stale pin and an unstamped copy: the shape that read as "work due
        # before the cut-off" for a repo nobody can change.
        self._child("arch", self.v1, f"(pinned `atelier@{self.v1[:7]}`)\n")
        out = self.tmp / "out.txt"
        with mock.patch.object(pins, "_utc_today", return_value=datetime.date(2026, 12, 6)), \
                mock.patch.object(pins, "archived_on_github", return_value=True), \
                open(out, "w") as fh, mock.patch.object(sys, "stdout", fh):
            code = pins.cmd_report(pins.build_parser().parse_args(
                ["--atelier", str(self.atelier), "--root", str(self.parent), "--head", "--check"]))
            pins.cmd_report(pins.build_parser().parse_args(
                ["--atelier", str(self.atelier), "--root", str(self.parent), "--head", "--json"]))
        text = out.read_text()
        self.assertEqual(code, 0, "archived: no bump and no copy fix is owed")
        self.assertIn("archived, exempt", text)
        self.assertIn("nothing to bump", text)
        self.assertNotIn("would fail from", text)
        payload = json.loads(text[text.index("{"):])
        self.assertEqual(payload["floor_copy"]["would_fail"], [])
        self.assertEqual(payload["floor_copy"]["archived_exempt"], ["arch"])

    def test_archived_children_do_not_fail_the_copy_check_but_others_do(self):
        # Both children are current at v2, so only the copy state can fail them.
        self._child("plain", self.v2, f"(pinned `atelier@{self.v2[:7]}`)\n")
        arch = self._child("arch", self.v2, f"(pinned `atelier@{self.v2[:7]}`)\n")
        day = datetime.date(2026, 12, 9)
        def by_path(p):
            return Path(p).name == arch.name
        with mock.patch.object(pins, "archived_on_github", side_effect=by_path):
            self.assertEqual(self._run("--check", today=day), 1, "`plain` is not archived")
        with mock.patch.object(pins, "archived_on_github", return_value=True):
            self.assertEqual(self._run("--check", today=day), 0, "both archived, both exempt")

    def test_the_github_remote_forms_are_read(self):
        # The ssh form is the same host and path after its user part, which
        # the pattern does not need (and a literal one reads as an email).
        for url in ("https://github.com/example/child.git", "https://github.com/example/child",
                    "github.com:example/child.git", "https://github.com/example/child/"):
            m = pins.GITHUB_REMOTE_RX.search(url)
            self.assertEqual(m.groups() if m else None, ("example", "child"), url)
        for url in ("https://github.com:443/example/child.git",
                    "ssh://user@github.com/example/child.git"):  # leakscan:allow:email: git ssh URL form, no mailbox
            m = pins.GITHUB_REMOTE_RX.search(url)
            self.assertEqual(m.groups() if m else None, ("example", "child"), url)
        # CB22 (160/1240): a host or path that only contains the name is not GitHub.
        for url in ("https://example.org/example/child.git", "/srv/git/child.git", "",
                    "https://notgithub.com/example/child.git",
                    "https://example.org/github.com/example/child.git"):
            self.assertIsNone(pins.GITHUB_REMOTE_RX.search(url), url)

    def test_the_gh_lookup_is_fail_closed(self):
        d = self.parent / "norem"
        d.mkdir()
        git(["init", "-q", "-b", "main"], d)
        self.assertIsNone(pins.archived_on_github(d), "no origin: not established")
        git(["remote", "add", "origin", "https://example.org/x/y.git"], d)
        self.assertIsNone(pins.archived_on_github(d), "not a GitHub remote")
        git(["remote", "set-url", "origin", "https://github.com/example/child.git"], d)
        real_run = subprocess.run

        def gh_as(result):
            """`gh` answers as given (a result, or an exception to raise); git
            runs for real, because the remote is read with it."""
            def run(argv, *a, **kw):
                if argv[0] != "gh":
                    return real_run(argv, *a, **kw)
                run.argv = argv
                if isinstance(result, BaseException):
                    raise result
                return result
            return run
        ok = gh_as(mock.Mock(returncode=0, stdout="true\n"))
        with mock.patch.object(pins.subprocess, "run", ok):
            self.assertIs(pins.archived_on_github(d), True)
        self.assertEqual(ok.argv[:4], ["gh", "repo", "view", "example/child"])
        for bad in (mock.Mock(returncode=1, stdout=""), mock.Mock(returncode=0, stdout="maybe"),
                    FileNotFoundError("gh"), pins.subprocess.TimeoutExpired("gh", 20)):
            with mock.patch.object(pins.subprocess, "run", gh_as(bad)):
                self.assertIsNone(pins.archived_on_github(d), repr(bad))
        with mock.patch.object(pins.subprocess, "run", gh_as(mock.Mock(returncode=0, stdout="false\n"))):
            self.assertIs(pins.archived_on_github(d), False)

    def test_report_only_before_the_date_blocking_from_it(self):
        reworded = filled(FLOOR_V2, self.v2).replace("always", "sometimes")
        self._child("edited", self.v2, stamped(reworded))
        self._child("good", self.v2, stamped(filled(FLOOR_V2, self.v2)))
        self.assertEqual(pins.COPY_BLOCKS_FROM, datetime.date(2026, 12, 9))
        before = self._run("--check", today=datetime.date(2026, 12, 8))
        # `edited` is current, so before the cut-off nothing at all is red.
        self.assertEqual(before, 0, "report-only: a differing copy does not move the exit code")
        after = self._run("--check", today=datetime.date(2026, 12, 9))
        self.assertEqual(after, 1, "from the date the same comparison fails the check")
        self.assertFalse(pins.copy_blocking(datetime.date(2026, 12, 8)))
        self.assertTrue(pins.copy_blocking(datetime.date(2026, 12, 9)))

    def test_the_date_and_the_differing_repos_are_printed_and_in_the_json(self):
        self._child("edited", self.v2, stamped(filled(FLOOR_V2, self.v2).replace("always", "sometimes")))
        out = self.tmp / "out.txt"
        with mock.patch.object(pins, "_utc_today", return_value=datetime.date(2026, 11, 9)), \
                open(out, "w") as fh, mock.patch.object(sys, "stdout", fh):
            pins.cmd_report(pins.build_parser().parse_args(
                ["--atelier", str(self.atelier), "--root", str(self.parent), "--head"]))
            pins.cmd_report(pins.build_parser().parse_args(
                ["--atelier", str(self.atelier), "--root", str(self.parent), "--head", "--json"]))
        text = out.read_text()
        self.assertIn("report-only until 2026-12-09", text)
        self.assertIn("1 of 1 copies differ", text)
        payload = json.loads(text[text.index("{"):])
        self.assertEqual(payload["floor_copy"], {
            "blocks_from": "2026-12-09", "blocking": False, "differing": ["edited"],
            "blocking_states": ["drift", "unstamped", "no-reference", "malformed"],
            "would_fail": ["edited"], "failing": [], "archived_exempt": []})
        self.assertEqual(payload["children"][0]["copy"], "drift")

    def _floor(self, *children, today=datetime.date(2026, 11, 9)):
        """`pins --floor` over the named children: (exit, stdout). No --head:
        the fixture atelier has no remote, so a fetch would fail with exit 2."""
        out = self.tmp / "floor.txt"
        argv = ["--atelier", str(self.atelier), "--floor"]
        for c in children:
            argv += ["--child", str(c)]
        with mock.patch.object(pins, "_utc_today", return_value=today), \
                open(out, "w") as fh, mock.patch.object(sys, "stdout", fh):
            code = pins.main(argv)
        return code, out.read_text()

    def test_floor_mode_is_the_childs_own_verbatim_check(self):
        # 450/010 row 10: what two children each built a private verifier for.
        # A copy verbatim to its own (stale) pin passes: staleness is not asked,
        # and nothing is fetched (this fixture has no remote at all).
        old = self._child("old", self.v1, stamped(filled(FLOOR_V1, self.v1)))
        code, text = self._floor(old)
        self.assertEqual(code, 0, text)
        self.assertIn("floor moved since the pin", text)
        # The fleet report on the same child is non-zero for the stale pin.
        self.assertEqual(self._run("--child", str(old)), 1)

    def test_floor_mode_reds_a_differing_copy_before_the_cut_off(self):
        # The child asked for its own verdict, so the fleet's report-only date
        # does not hold the drift back (the fleet --check still does: above).
        edited = self._child("edited", self.v2, stamped(
            filled(FLOOR_V2, self.v2).replace("always", "sometimes")))
        code, text = self._floor(edited, today=datetime.date(2026, 11, 9))
        self.assertEqual(code, 1, text)
        self.assertIn("drift", text)
        self.assertEqual(self._run("--child", str(edited), "--check",
                                   today=datetime.date(2026, 11, 9)), 0,
                         "the fleet check is unchanged: report-only until the date")
        unstamped = self._child("plain", self.v1, f"(pinned `atelier@{self.v1[:7]}`)\n")
        self.assertEqual(self._floor(unstamped)[0], 1, "no stamp is a finding the child can fix")

    def test_floor_mode_no_answer_is_never_a_pass(self):
        for name, pin, text in (
                ("nopin", None, stamped(filled(FLOOR_V1, self.v1))),
                ("lost", "deadbeef", "(pinned `atelier@deadbeef`)\n"
                 + stamped(filled(FLOOR_V1, "deadbeef"))),
                ("ancient", self.v0, f"(pinned `atelier@{self.v0[:7]}`)\n")):
            d = self._child(name, pin, text)
            if pin is None:
                (d / "CLAUDE.md").write_text(text.replace(f"atelier@{self.v1[:7]}", "atelier"))
            code, out = self._floor(d)
            self.assertEqual(code, 2, f"{name}: {out}")
            self.assertIn("not a pass", out)
        # A finding beside an unanswerable child still exits 2: no full answer.
        good = self._child("good", self.v2, stamped(filled(FLOOR_V2, self.v2)))
        self.assertEqual(self._floor(good, self.parent / "ancient")[0], 2)
        code, out = self._floor(self.parent / "missing")
        self.assertEqual(code, 2)

    def test_floor_mode_json_carries_each_verdict(self):
        good = self._child("good", self.v2, stamped(filled(FLOOR_V2, self.v2)))
        out = self.tmp / "floor.json"
        with open(out, "w") as fh, mock.patch.object(sys, "stdout", fh):
            code = pins.main(["--atelier", str(self.atelier), "--floor", "--json",
                              "--child", str(good)])
        payload = json.loads(out.read_text())
        self.assertEqual(code, 0)
        self.assertEqual(payload["exit"], 0)
        self.assertEqual([(c["name"], c["copy"], c["exit"]) for c in payload["children"]],
                         [("good", "identical", 0)])

    def test_the_four_placeholders_are_the_only_angle_tokens_in_the_real_floor_region(self):
        # If the floor gains a fifth placeholder, filling it would silently stop
        # working; this fails first. Reads atelier's own PROPAGATION.md (the one
        # this script lives in), never a child. A retired token (320/370) is
        # still filled for older pins but must not reappear in today's text.
        import stampscan
        text = (TOOLS_DIR.parent / "docs" / "method" / "PROPAGATION.md").read_text()
        region = stampscan.extract_region(text, "floor")
        tokens = set(re.findall(r"<[A-Za-z][^<>]*>", "\n".join(region)))
        self.assertEqual(tokens, set(pins.CURRENT_PLACEHOLDERS))
        self.assertLessEqual(set(pins.RETIRED_PLACEHOLDERS), set(pins.COPY_PLACEHOLDERS))


def stampscan_check(child_text, canonical_region):
    """What the comparison says of `child_text` against an arbitrary region: the
    wrong-reference control for the older-pin test."""
    state, _ = pins.check_copy("x/CLAUDE.md", stamped(child_text), canonical_region)
    return state
