"""Tests for tools/floorfleet.py — the estate conformance board.

This tool is the answer to "how do we know the policy actually landed, for
current and future repos". Its whole value is that it reports absences, so the
failure that matters is not a crash — it is a **false green**: a repo reported as
wired when it is not, or reported at all when it should have been flagged.

The classification tests below are all shaped around that. In particular:

  - A correctly-wired child's floor.yml has a HEADER that talks about scanners
    (it explains why it names none). If prose counted, every correctly-wired
    repo would report as a stale vendored copy — the tool would be exactly wrong,
    everywhere, and loudly enough that someone would switch it off.
  - An adopter pointing at their own atelier fork is still wired. The doctrine
    travels; the GitHub account is this estate's instance of it.

Zero third-party deps, same as the rest of the suite.
"""

import base64
import contextlib
import inspect
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

# 210/390: fail loudly and say why, rather than error on 3.10 syntax or
# `contextlib.chdir` further down. The tools run on 3.9; this suite does not.
if sys.version_info < (3, 11):
    raise ImportError(
        f"{__file__}: this suite needs Python 3.11 or later, found "
        f"{sys.version_info.major}.{sys.version_info.minor}. Run it with "
        "python3.12 (CI pins 3.12); see tools/README.md.")

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))

import floorfleet  # noqa: E402
import leakscan  # noqa: E402  — to pin that the board reuses its term lookup
import floor  # noqa: E402  — to pin that the board reuses its C1F3 strip
import memprobe  # noqa: E402

THIN_CALLER = """\
name: floor

# THIS FILE NAMES NO SCANNER, AND THAT IS THE POINT. It used to be a 247-line
# copy listing secretscan.py, leakscan.py, sizescan.py and the rest.
jobs:
  floor:
    uses: mike548141/atelier/.github/workflows/floor.yml@main
    with:
      sign-boundary: ""
"""

VENDORED = """\
name: floor
jobs:
  floor:
    steps:
      - name: secretscan
        run: python3 atelier/tools/secretscan.py --root repo repo
      - name: leakscan
        run: python3 atelier/tools/leakscan.py --root repo repo
"""


class ClassifyTest(unittest.TestCase):
    def test_thin_caller_is_wired(self):
        self.assertEqual(floorfleet.classify(THIN_CALLER)[0], "wired")

    def test_header_prose_naming_scanners_does_not_read_as_vendored(self):
        """The single most dangerous false positive: the shipped template's own
        header explains that it names no scanner, by naming several. If comments
        counted, every correctly-wired repo in the estate would report red."""
        self.assertIn("secretscan.py", THIN_CALLER, "fixture must exercise this")
        self.assertEqual(floorfleet.classify(THIN_CALLER)[0], "wired")

    def test_vendored_copy_is_flagged(self):
        state, detail = floorfleet.classify(VENDORED)
        self.assertEqual(state, "vendored")
        self.assertIn("stale", detail)

    def test_pinned_caller_is_distinguished_from_floating(self):
        """A pin is a legitimate, deliberate choice and must not be reported
        identically to a floating caller.

        What it must NOT say is "propagation frozen here", which is what this
        line said until the cold pass drove it (ADR 0008, EP4): the reusable
        workflow checks atelier out at its `atelier-ref` input, default `main`,
        so a `uses:` pin freezes the transport while the registry and every
        scanner still arrive from the tip. The board reads the `uses:` line and
        not the `with:` block, so it cannot tell a half-pin from a real one —
        and the honest detail is the one that says so."""
        state, detail = floorfleet.classify(THIN_CALLER.replace("@main", "@abc1234"))
        self.assertEqual(state, "pinned")
        self.assertIn("workflow pinned", detail)
        self.assertIn("atelier-ref", detail)
        self.assertNotIn("propagation frozen", detail)

    def test_a_hostile_pinned_ref_cannot_repaint_the_board(self):
        """The `060` follow-up to C1F3: the JSON config path got `strip_controls`
        (be0667e) and the floor.yml path did not. `CALLER_RE`'s `@(?P<ref>\\S+)`
        stops only at whitespace, so a control character sitting IN the ref
        token — no whitespace needed — rides straight through `ref` into the
        board's detail line. A child's floor.yml is exactly the off-default-
        branch, operator-does-not-control text C1F3 was ruled against; this is
        the same class on the other config file."""
        hostile = THIN_CALLER.replace("@main", "@a1b2\x1b[31mFAKE\x1b[0m")
        state, detail = floorfleet.classify(hostile)
        self.assertEqual(state, "pinned")
        self.assertNotIn("\x1b", detail)
        # Neutralised, not dropped: the ref still reads, minus the escapes.
        self.assertIn("a1b2", detail)
        self.assertIn("FAKE", detail)

    def test_adopter_fork_is_still_wired(self):
        forked = THIN_CALLER.replace("mike548141", "another-owner")
        self.assertEqual(floorfleet.classify(forked)[0], "wired")

    def test_absent_floor_is_flagged(self):
        state, detail = floorfleet.classify(None)
        self.assertEqual(state, "absent")
        self.assertIn("enforces nothing", detail)

    def test_unrecognised_floor_is_not_silently_green(self):
        """Neither a caller nor a copy. Reporting this as wired would be the
        false green the whole tool exists to prevent."""
        state, _ = floorfleet.classify("name: floor\njobs:\n  x:\n    steps: []\n")
        self.assertEqual(state, "unknown")
        self.assertNotIn(state, ("wired", "pinned"))

    def test_only_wired_and_pinned_count_as_ok(self):
        for state in ("vendored", "absent", "unknown"):
            info = floorfleet.ChildFloor("r", "/r", state, "")
            self.assertFalse(info.ok, f"{state} must not count as conforming")
        for state in ("wired", "pinned"):
            info = floorfleet.ChildFloor("r", "/r", state, "")
            self.assertTrue(info.ok)


class EvaluateTest(unittest.TestCase):
    """Reading a real repo directory, including its declarations."""

    def _repo(self, tmp: str, floor: str | None, config: dict | None = None) -> Path:
        repo = Path(tmp) / "child"
        (repo / ".github" / "workflows").mkdir(parents=True)
        if floor is not None:
            (repo / ".github" / "workflows" / "floor.yml").write_text(floor)
        if config is not None:
            (repo / floorfleet.CONFIG_PATH).write_text(json.dumps(config))
        return repo

    def test_reports_declared_opt_outs(self):
        """The declarations are the point of making non-enforcement visible —
        if the board didn't surface them, declaring would be no better than
        deleting a line."""
        with tempfile.TemporaryDirectory() as td:
            repo = self._repo(td, THIN_CALLER, {
                "advisory": ["wrapscan"],
                "disabled": {"spellscan": "no prose in this repo"},
            })
            info = floorfleet.evaluate(repo, remote=False)
        self.assertEqual(info.state, "wired")
        # Pre-C1 bare-list spelling: empty why and empty review-by, which is
        # exactly what marks it unmigrated on the board.
        self.assertEqual(info.advisory, {"wrapscan": ("", "")})
        self.assertEqual(info.disabled, {"spellscan": "no prose in this repo"})

    def test_reports_a_repos_own_declared_checks(self):
        """A local check is the one class of check no OTHER repo's board will
        ever mention — its code is repo-specific by construction. If the board
        skipped it, the estate's only view of that rule would be the repo
        itself, which is the pre-ADR-0008 position in miniature."""
        with tempfile.TemporaryDirectory() as td:
            repo = self._repo(td, THIN_CALLER, {
                "local": {"tripwire": {"run": "tools/tripwire.py",
                                       "why": "estate tokens never enter a commit"}},
            })
            info = floorfleet.evaluate(repo, remote=False)
        self.assertEqual(info.local, {"tripwire": "estate tokens never enter a commit"})
        self.assertIn("➕ tripwire local", floorfleet.render([info], remote=False))

    def test_reports_cover_reductions_not_only_removals(self):
        """ADR 0008 cold pass, EP1/EP2: `scope` and `flags` narrow a check
        without removing it, and were the one softening no board read — so a
        boundary check could be reduced to a subtree, or to nothing, and read
        green estate-wide. floor.py's own docstring claimed otherwise."""
        with tempfile.TemporaryDirectory() as td:
            repo = self._repo(td, THIN_CALLER, {
                "scope": {"leakscan": ["subtree/"]},
                "flags": {"leakscan": ["--disable", "ipv4"]},
            })
            info = floorfleet.evaluate(repo, remote=False)
        self.assertEqual(info.scope, {"leakscan": ["subtree/"]})
        self.assertEqual(info.flags, {"leakscan": ["--disable", "ipv4"]})
        board = floorfleet.render([info], remote=False)
        self.assertIn("🔎 leakscan scoped to subtree/", board)
        self.assertIn("🔧 leakscan flags --disable ipv4", board)

    def test_a_moved_records_tree_is_reported_but_the_default_is_not(self):
        """A non-default `docs` silently re-points every docs-scoped check. The
        default is the other half: printing it for all 13 children would be
        noise that buries the one child that moved."""
        with tempfile.TemporaryDirectory() as td:
            moved = floorfleet.evaluate(
                self._repo(td, THIN_CALLER, {"docs": "records"}), remote=False)
        with tempfile.TemporaryDirectory() as td:
            plain = floorfleet.evaluate(
                self._repo(td, THIN_CALLER, {"docs": floorfleet.DEFAULT_DOCS}),
                remote=False)
        self.assertIn("📁 records tree is records", floorfleet.render([moved], False))
        self.assertNotIn("📁", floorfleet.render([plain], False))

    def test_a_malformed_scope_block_does_not_crash_the_board(self):
        """Same contract as the local block below: report what the config SAYS,
        stay readable against a malformed one, and let floor.py do the blocking
        where the repo actually is."""
        with tempfile.TemporaryDirectory() as td:
            repo = self._repo(td, THIN_CALLER,
                              {"scope": {"a": 7, "b": "bare-string"}, "flags": []})
            info = floorfleet.evaluate(repo, remote=False)
        self.assertEqual(info.scope, {"b": ["bare-string"]})
        self.assertEqual(info.flags, {})

    def test_a_malformed_local_block_does_not_crash_the_board(self):
        """floor.py blocks on a bad config, where the repo is. This tool reads
        text off a default branch and must still render the other 12 children —
        a board that dies on one repo's typo reports nothing about any of them."""
        with tempfile.TemporaryDirectory() as td:
            repo = self._repo(td, THIN_CALLER, {"local": {"t": "not-an-object"}})
            info = floorfleet.evaluate(repo, remote=False)
        self.assertEqual(info.local, {"t": ""})
        self.assertIn("no reason declared", floorfleet.render([info], remote=False))

    def test_unreadable_config_is_surfaced_not_swallowed(self):
        with tempfile.TemporaryDirectory() as td:
            repo = self._repo(td, THIN_CALLER)
            (repo / floorfleet.CONFIG_PATH).write_text("{ broken")
            info = floorfleet.evaluate(repo, remote=False)
        self.assertIn("unreadable", info.detail)

    def test_a_repo_with_no_declarations_file_still_renders(self):
        """Found while applying FS1. `advisory` was initialised as a bare list
        and only became the C1 dict when a config was read, so a child carrying
        no `.atelier-floor.json` crashed `render` with an AttributeError — the
        board taken down by the very absence it exists to report. Every child on
        this estate happens to carry the file, so nothing walked the path."""
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "bare"
            repo.mkdir()
            info = floorfleet.evaluate(repo, remote=False)
        self.assertEqual(info.advisory, {})
        self.assertIn("bare", floorfleet.render([info], remote=False))

    def test_missing_floor_reports_absent(self):
        with tempfile.TemporaryDirectory() as td:
            info = floorfleet.evaluate(self._repo(td, None), remote=False)
        self.assertEqual(info.state, "absent")


class TrackedShimTest(unittest.TestCase):
    """The tracked shim is a file in the REPO, so unlike the installed hook it
    is answerable on the remote plane. This is the half of the hook question
    git actually transports; only core.hooksPath stays machine-local."""

    def _repo(self, tmp: str, shim: str | None) -> Path:
        repo = Path(tmp) / "child"
        (repo / ".github" / "workflows").mkdir(parents=True)
        (repo / ".github" / "workflows" / "floor.yml").write_text(THIN_CALLER)
        if shim is not None:
            p = repo / floorfleet.SHIM_PATH
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(shim)
        return repo

    # The sample the tool itself compares with: the main checkout's HEAD. Read from
    # disk, a worktree that changes the sample was red until that checkout moved.
    SAMPLE = floorfleet._sample_at(None)

    def _shim(self, text: str, claude: str | None = None) -> str:
        with tempfile.TemporaryDirectory() as td:
            repo = self._repo(td, text)
            if claude is not None:
                (repo / "CLAUDE.md").write_text(claude)
            return floorfleet.evaluate(repo, remote=False).shim

    def test_the_sample_itself_is_current(self):
        self.assertEqual(self._shim(self.SAMPLE), "current")

    def test_line_endings_and_trailing_space_are_not_drift(self):
        # The only fill-ins a child may make: the sample has no placeholder.
        crlf = self.SAMPLE.replace("\n", "  \r\n") + "\n\n"
        self.assertEqual(self._shim(crlf), "current")

    def test_naming_floor_py_is_no_longer_enough(self):
        # 320/1120: the old check passed any file with `floor.py` in it.
        self.assertEqual(self._shim("#!/bin/sh\nexec python3 tools/floor.py --plane hook\n"), "drifted")

    def test_a_missing_line_of_code_is_drift_not_comments(self):
        # The wrapper a sweep found: older than the sample, no "python3 missing"
        # message, and nothing flagged it.
        start = self.SAMPLE.index("if ! command -v python3")
        end = self.SAMPLE.index("python3 \"$tools_dir/floor.py\"")
        self.assertEqual(self._shim(self.SAMPLE[:start] + self.SAMPLE[end:]), "drifted")

    def test_a_changed_word_in_a_message_is_code_drift(self):
        self.assertEqual(self._shim(self.SAMPLE.replace("BLOCKING (fail closed)", "blocking", 1)), "drifted")

    def test_comments_and_blank_lines_alone_are_reworded(self):
        self.assertEqual(self._shim(self.SAMPLE.replace("# FAIL CLOSED.", "# Fail closed, in other words.", 1)),
                         "reworded")
        self.assertEqual(self._shim("\n" + self.SAMPLE + "\n# a note of the child's own\n"), "reworded")

    def test_a_hook_is_compared_with_the_sample_at_the_childs_pin(self):
        """A child pinned before the sample moved is not blamed for the move: its
        hook is the sample at its pin. With no pin it is read against HEAD, so
        the same file reads drifted."""
        old = self.SAMPLE.replace("python3 not found on PATH", "no python3", 1)
        samples = {None: self.SAMPLE, "abc1234": old}
        with mock.patch.object(floorfleet, "_sample_at", side_effect=lambda ref, sample=None: samples.get(ref)):
            self.assertEqual(self._shim(old, "pinned atelier@abc1234\n"), "current")
            self.assertEqual(self._shim(old), "drifted")
            self.assertEqual(self._shim(old, "pinned atelier@ffffff0\n"), "drifted", "a pin atelier lacks")
            self.assertEqual(self._shim(self.SAMPLE, "pinned atelier@abc1234\n"), "current",
                             "ahead of its pin: the sample at HEAD")
            self.assertEqual(self._shim(old.replace("echo >&2", "echo", 1), "pinned atelier@abc1234\n"),
                             "drifted")

    def test_a_drifted_or_reworded_shim_never_changes_the_exit_code(self):
        for text in (self.SAMPLE, "#!/bin/sh\nexec python3 tools/floor.py --plane hook\n",
                     "# x\n" + self.SAMPLE):
            with tempfile.TemporaryDirectory() as td:
                r = subprocess.run([sys.executable, str(TOOLS_DIR / "floorfleet.py"), "--child",
                                    str(self._repo(td, text)), "--check", "--atelier", str(TOOLS_DIR.parent)],
                                   capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_drift_is_listed_beside_the_gaps_in_two_separate_lines(self):
        infos = [floorfleet.ChildFloor("a", "/a", "wired", "ok", hook="drifted", shim="drifted"),
                 floorfleet.ChildFloor("b", "/b", "wired", "ok", hook="reworded", shim="reworded"),
                 floorfleet.ChildFloor("c", "/c", "wired", "ok", hook="installed", shim="current")]
        out = floorfleet.render(infos, remote=False)
        self.assertIn("Tracked shim drifted (a line of code differs", out)
        self.assertIn("Tracked shim reworded (the code is the sample's", out)
        self.assertIn("Local hook drifted", out)
        self.assertIn("Local hook reworded", out)
        self.assertNotIn("Tracked shim missing", out)
        self.assertNotIn("Local hook gaps", out)
        self.assertTrue(all(i.ok and i.green for i in infos))

    def test_an_installed_hook_is_compared_the_same_way(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "child"
            (repo / ".git" / "hooks").mkdir(parents=True)
            hook = repo / ".git" / "hooks" / "pre-commit"
            for text, want in ((self.SAMPLE, "installed"),
                               (self.SAMPLE.replace("# FAIL CLOSED.", "# changed", 1), "reworded"),
                               ("#!/bin/sh\nexec python3 tools/floor.py\n", "drifted"),
                               ("#!/bin/sh\npython3 tools/secretscan.py\n", "legacy")):
                hook.write_text(text)
                self.assertEqual(floorfleet.hook_state(repo), want)

    def test_shim_naming_scanners_itself_is_legacy(self):
        # The same distinction classify() draws for the workflow: a copy that
        # will go stale is not the same as calling the one registry.
        with tempfile.TemporaryDirectory() as td:
            repo = self._repo(td, "#!/bin/sh\npython3 tools/secretscan.py --staged\n")
            self.assertEqual(floorfleet.evaluate(repo, remote=False).shim, "legacy")

    def test_no_tracked_shim_is_absent(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(floorfleet.evaluate(self._repo(td, None), remote=False).shim,
                             "absent")

    def test_shim_gap_is_named_and_kept_distinct_from_the_local_hook(self):
        # The two must not blur: one travels with a clone, the other never does,
        # and a reader who conflates them will over-claim on the remote plane.
        infos = [floorfleet.ChildFloor("a", "/a", "wired", "ok",
                                       hook="none", shim="absent")]
        out = floorfleet.render(infos, remote=True)
        self.assertIn("Tracked shim missing or stale", out)
        self.assertIn("Local hook gaps", out)
        self.assertIn("core.hooksPath never", out)

    def test_a_current_shim_reports_no_gap(self):
        infos = [floorfleet.ChildFloor("a", "/a", "wired", "ok",
                                       hook="tracked", shim="current")]
        out = floorfleet.render(infos, remote=True)
        self.assertNotIn("Tracked shim missing", out)


class CommitMsgHookTest(unittest.TestCase):
    """320/810: the commit-message hook is read by the SAME functions as the
    pre-commit one, handed its own path and sample, and it is reported, never
    red. A child without it fails nothing."""

    # As the tool reads them (see TrackedShimTest.SAMPLE).
    MSG_SAMPLE = floorfleet._sample_at(None, floorfleet.MSG_HOOK_SAMPLE)
    PRE_SAMPLE = floorfleet._sample_at(None)

    def _repo(self, tmp: str, msg: str | None, pre: str | None = None) -> Path:
        repo = Path(tmp) / "child"
        (repo / ".github" / "workflows").mkdir(parents=True)
        (repo / ".github" / "workflows" / "floor.yml").write_text(THIN_CALLER)
        for rel, text in ((floorfleet.MSG_SHIM_PATH, msg), (floorfleet.SHIM_PATH, pre)):
            if text is not None:
                p = repo / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text)
        return repo

    def _msg(self, text: str | None, pre: str | None = None) -> str:
        with tempfile.TemporaryDirectory() as td:
            return floorfleet.evaluate(self._repo(td, text, pre), remote=False).msg_shim

    def test_the_sample_is_current_and_no_file_is_absent(self):
        self.assertEqual(self._msg(self.MSG_SAMPLE), "current")
        self.assertEqual(self._msg(None), "absent")

    def test_a_hook_naming_scanners_itself_is_legacy(self):
        self.assertEqual(self._msg("#!/bin/sh\npython3 tools/namescan.py\n"), "legacy")

    def test_it_is_compared_with_its_own_sample_not_the_pre_commit_one(self):
        # The pre-commit sample routes through floor.py, so a function that
        # compared the wrong pair would read it as current here.
        self.assertEqual(self._msg(self.PRE_SAMPLE), "drifted")
        self.assertEqual(self._msg(self.MSG_SAMPLE.replace("# WHY THIS FILE EXISTS", "# Why", 1)),
                         "reworded")
        self.assertEqual(self._msg(self.MSG_SAMPLE.replace("BLOCKING (fail closed)", "blocking", 1)),
                         "drifted")

    def test_the_two_hooks_are_read_independently(self):
        with tempfile.TemporaryDirectory() as td:
            info = floorfleet.evaluate(self._repo(td, None, self.PRE_SAMPLE), remote=False)
        self.assertEqual((info.shim, info.msg_shim), ("current", "absent"))
        with tempfile.TemporaryDirectory() as td:
            info = floorfleet.evaluate(self._repo(td, self.MSG_SAMPLE, None), remote=False)
        self.assertEqual((info.shim, info.msg_shim), ("absent", "current"))

    def test_the_sample_is_read_at_the_childs_pin_then_head(self):
        old = self.MSG_SAMPLE.replace("python3 not found on PATH", "no python3", 1)
        seen = []

        def at(ref, sample=floorfleet.HOOK_SAMPLE):
            seen.append(sample)
            return {None: self.MSG_SAMPLE, "abc1234": old}.get(ref)
        with tempfile.TemporaryDirectory() as td:
            repo = self._repo(td, old)
            (repo / "CLAUDE.md").write_text("pinned atelier@abc1234\n")
            with mock.patch.object(floorfleet, "_sample_at", side_effect=at):
                self.assertEqual(floorfleet.evaluate(repo, remote=False).msg_shim, "current")
        self.assertEqual(set(seen), {floorfleet.MSG_HOOK_SAMPLE})

    def test_an_installed_hook_is_compared_the_same_way(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "child"
            (repo / ".git" / "hooks").mkdir(parents=True)
            hook = repo / ".git" / "hooks" / "commit-msg"
            (repo / ".git" / "hooks" / "pre-commit").write_text(self.PRE_SAMPLE)
            for text, want in ((self.MSG_SAMPLE, "installed"),
                               (self.MSG_SAMPLE.replace("# WHY THIS FILE EXISTS", "# Why", 1), "reworded"),
                               ("#!/bin/sh\nexec python3 tools/floor.py\n", "drifted"),
                               ("#!/bin/sh\npython3 tools/namescan.py\n", "legacy")):
                hook.write_text(text)
                self.assertEqual(floorfleet.hook_state(repo, "commit-msg", floorfleet.MSG_HOOK_SAMPLE), want)
            hook.unlink()
            # Only the pre-commit hook is there: the pre-commit column does not
            # leak into the commit-msg one.
            self.assertEqual(floorfleet.hook_state(repo, "commit-msg", floorfleet.MSG_HOOK_SAMPLE), "none")
            self.assertEqual(floorfleet.hook_state(repo), "installed")

    def test_a_child_without_it_is_reported_and_never_red(self):
        for msg in (None, "#!/bin/sh\npython3 tools/namescan.py\n", self.PRE_SAMPLE):
            with tempfile.TemporaryDirectory() as td:
                repo = self._repo(td, msg, self.PRE_SAMPLE)
                r = subprocess.run([sys.executable, str(TOOLS_DIR / "floorfleet.py"), "--child",
                                    str(repo), "--check", "--atelier", str(TOOLS_DIR.parent)],
                                   capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                info = floorfleet.evaluate(repo, remote=False)
                self.assertTrue(info.ok and info.green and info.holds(False))

    def test_render_prints_the_columns_and_a_count_line_even_at_zero(self):
        infos = [floorfleet.ChildFloor("a", "/a", "wired", "ok", msg_hook="none", msg_shim="absent"),
                 floorfleet.ChildFloor("b", "/b", "wired", "ok", msg_hook="installed", msg_shim="current"),
                 floorfleet.ChildFloor("c", "/c", "wired", "ok", msg_hook="n/a", msg_shim="drifted")]
        out = floorfleet.render(infos, remote=False)
        self.assertIn("msg-shim:absent", out)
        self.assertIn("msg-hook:n/a", out)
        self.assertIn("tracked file present 2 of 3 (1 the sample); local hook installed 1 of 2 read "
                      "(1 not read)", out)
        self.assertIn("Commit-message shim missing or stale", out)
        self.assertIn("Commit-message local hook gaps", out)
        self.assertIn("Commit-message shim drifted", out)
        # The pre-commit gap lines are not about this hook and must not mention it.
        self.assertNotIn("Tracked shim missing", out)
        self.assertNotIn("Local hook gaps", out)
        zero = floorfleet.render([floorfleet.ChildFloor("a", "/a", "wired", "ok")], remote=False)
        self.assertIn("tracked file present 0 of 1 (0 the sample); local hook installed 0 of 1 read", zero)

    def test_json_carries_both_fields_for_every_row(self):
        with tempfile.TemporaryDirectory() as td:
            repo = self._repo(td, None, self.PRE_SAMPLE)
            r = subprocess.run([sys.executable, str(TOOLS_DIR / "floorfleet.py"), "--child", str(repo),
                                "--json", "--atelier", str(TOOLS_DIR.parent)],
                               capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        rows = json.loads(r.stdout)["children"]
        self.assertTrue(rows)
        for row in rows:
            self.assertIn("msg_shim", row)
            self.assertIn("msg_hook", row)
            self.assertIn("shim", row)
            self.assertIn("hook", row)
        child = [x for x in rows if not x["is_parent"]][0]
        self.assertEqual((child["shim"], child["msg_shim"]), ("current", "absent"))

    def test_the_remote_modes_handle_it_as_the_pre_commit_columns_are(self):
        # The tracked file is read from the default branch; the local hook is not
        # read at all in --from-github, and is "n/a", not "none".
        row = floorfleet.unreadable_row("o/x")
        self.assertEqual((row.hook, row.shim, row.msg_hook, row.msg_shim),
                         ("n/a", "unknown", "n/a", "unknown"))
        text = self.MSG_SAMPLE
        self.assertEqual(floorfleet.shim_state(lambda c, p: text if p == floorfleet.MSG_SHIM_PATH else None,
                                               Path("/x"), floorfleet.MSG_SHIM_PATH, floorfleet.MSG_HOOK_SAMPLE),
                         "current")
        out = floorfleet.render([floorfleet.ChildFloor("a", "/a", "wired", "ok", hook="n/a", shim="current",
                                                       msg_hook="n/a", msg_shim="current")], remote=True)
        self.assertIn("msg-hook:n/a", out)
        self.assertNotIn("Commit-message local hook gaps", out)

    def test_the_parent_row_reads_it(self):
        info = floorfleet.evaluate_parent(TOOLS_DIR.parent)
        self.assertIn(info.msg_shim, ("current", "reworded", "drifted"))
        self.assertNotEqual(info.msg_hook, "unknown")


class ParentRowTest(unittest.TestCase):
    """atelier's own conformance — roadmap A5b.

    Discovery walks CHILDREN, so the repo that defines the floor was the one
    repo the board never checked. A parent that quietly dropped its own floor
    is exactly what ADR 0008 says enumeration must catch, and nothing would
    have. A5a was the other half of the same defect, where the parent genuinely
    was not running the floor it ships."""

    def _atelier(self, ci_body: str) -> Path:
        td = tempfile.mkdtemp()
        root = Path(td) / "atelier"
        (root / ".github" / "workflows").mkdir(parents=True)
        # The reusable workflow the children call. It proves nothing about
        # whether the parent runs the floor over ITSELF, which is the point.
        (root / ".github" / "workflows" / "floor.yml").write_text(
            "jobs:\n  floor:\n    steps:\n"
            "      - run: python3 atelier/tools/floor.py --plane ci --root repo\n")
        (root / ".github" / "workflows" / "ci.yml").write_text(ci_body)
        return root

    def test_a_parent_that_runs_its_own_floor_is_wired(self):
        root = self._atelier("jobs:\n  t:\n    steps:\n"
                             "      - run: python3 tools/floor.py --plane ci --root .\n")
        info = floorfleet.evaluate_parent(root)
        self.assertEqual(info.state, "wired")
        self.assertTrue(info.ok)
        self.assertTrue(info.is_parent)

    def test_a_parent_that_ships_the_floor_and_drops_it_is_caught(self):
        root = self._atelier("jobs:\n  t:\n    steps:\n      - run: echo nothing\n")
        info = floorfleet.evaluate_parent(root)
        self.assertEqual(info.state, "absent")
        self.assertFalse(info.ok, "--check must red on this")
        self.assertIn("does not run it", info.detail)

    def test_the_reusable_workflow_alone_does_not_count_as_conformance(self):
        """floor.yml runs the floor over the CALLER's tree, never the parent's.
        Reading it as proof would be the exact self-exemption A5a was."""
        root = self._atelier("jobs:\n  t:\n    steps:\n      - run: echo nothing\n")
        self.assertEqual(floorfleet.evaluate_parent(root).state, "absent")

    def test_the_parent_is_not_counted_among_the_children(self):
        parent = floorfleet.ChildFloor(name="atelier (parent)", path="/a",
                                       state="wired", detail="d", is_parent=True)
        child = floorfleet.ChildFloor(name="kid", path="/k",
                                      state="wired", detail="d")
        board = floorfleet.render([parent, child], remote=False)
        self.assertIn("all 1 children", board)
        # ...and it leads the board: a reader wants the parent and the failures
        # before the rows that are fine.
        rows = [ln for ln in board.splitlines() if "wired" in ln]
        self.assertIn("(parent)", rows[0])

    def test_the_parents_remedy_is_stated_separately(self):
        """The "wire a thin caller" advice does not fit the parent — it holds
        the reusable workflow rather than calling one."""
        parent = floorfleet.ChildFloor(name="atelier (parent)", path="/a",
                                       state="absent", detail="d", is_parent=True)
        board = floorfleet.render([parent], remote=False)
        self.assertIn("PARENT's remedy is different", board)
        self.assertIn("--plane ci --root .", board)

    def test_the_row_is_named_for_the_repo_not_the_worktree(self):
        """This repo's own doctrine says take a worktree for write-heavy work,
        so the naive basename would mislabel the parent row on exactly the
        sessions most likely to be changing the floor."""
        with tempfile.TemporaryDirectory() as td:
            main = Path(td) / "atelier"
            main.mkdir()
            subprocess.run(["git", "-C", str(main), "init", "-q"], check=True)
            (main / "f").write_text("x")
            for args in (["add", "f"],
                         ["-c", "user.email=t@example.invalid",  # leakscan:allow: RFC-2606 fixture identity for a throwaway test repo
                          "-c", "user.name=t", "commit", "-qm", "x"]):
                subprocess.run(["git", "-C", str(main), *args], check=True)
            wt = Path(td) / "wt-scratch-name"
            subprocess.run(["git", "-C", str(main), "worktree", "add", "-q",
                            str(wt), "-b", "scratch"], check=True)
            self.assertEqual(floorfleet._repo_name(wt), "atelier")


class TermsStateTest(unittest.TestCase):
    """The personal-data half of leakscan, reported as a MACHINE fact.

    A per-child column would have been the wrong shape: the term list lives in
    ~/.claude/, outside every repo, so it is identical for all of them. It goes
    on the board once, and it is what turns "the hook has full cover" from an
    inference off the block into something an operator can see first."""

    def _render_with(self, terms: str | None) -> str:
        env = dict(os.environ)
        env.pop("ATELIER_LEAKSCAN_TERMS", None)
        if terms is not None:
            env["ATELIER_LEAKSCAN_TERMS"] = terms
        else:
            env["HOME"] = tempfile.mkdtemp()
        with mock.patch.dict(os.environ, env, clear=True):
            return floorfleet.render([], remote=False)

    def test_a_present_list_is_reported_as_full_cover(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "terms.txt"
            p.write_text("zzz-nonsense-term\n", encoding="utf-8")
            board = self._render_with(str(p))
        self.assertIn("✅ personal-data term list", board)
        self.assertIn("full cover on this machine", board)

    def test_an_empty_list_is_not_reported_as_full_cover(self):
        """AR3: a zero-byte or comments-only list loads no terms, the hook plane
        refuses it, and the board must say so rather than claim cover."""
        with tempfile.TemporaryDirectory() as td:
            for body in ("", "# only a comment\n\n"):
                p = Path(td) / "terms.txt"
                p.write_text(body, encoding="utf-8")
                board = self._render_with(str(p))
                self.assertIn("❌ personal-data term list", board, repr(body))
                self.assertIn("holds no terms", board)
                self.assertNotIn("full cover on this machine", board)

    def test_a_set_but_empty_value_is_not_reported_as_full_cover(self):
        """TL1 (160/1220): the hook plane refuses it, whatever the default list
        holds, so the board must not fall through to that list."""
        with mock.patch.dict(os.environ, {"ATELIER_LEAKSCAN_TERMS": ""}):
            present, detail = floorfleet.terms_state()
        self.assertFalse(present)
        self.assertIn("set but empty", detail)
        with mock.patch.dict(os.environ, {"ATELIER_LEAKSCAN_TERMS": "/no/such/list"}):
            present, detail = floorfleet.terms_state()
        self.assertFalse(present)
        self.assertIn("does not exist", detail)

    def test_an_absent_list_is_reported_with_the_remedy(self):
        board = self._render_with(None)
        self.assertIn("❌ personal-data term list", board)
        # Naming the consequence matters as much as the state: an operator who
        # reads only "absent" does not know their next commit will block.
        self.assertIn("BLOCKS", board)
        self.assertIn("leakscan-terms.example.txt", board)

    def test_the_board_asks_leakscan_rather_than_reimplementing_the_lookup(self):
        """Two lookups that can disagree is the two-lists bug this whole design
        exists to avoid — the board would report cover the scanner does not have."""
        self.assertIs(floorfleet.leakscan.resolve_terms_path,
                      leakscan.resolve_terms_path)


class RenderTest(unittest.TestCase):
    def test_unguarded_repos_are_named_not_just_counted(self):
        infos = [
            floorfleet.ChildFloor("good", "/good", "wired", "ok"),
            floorfleet.ChildFloor("bad", "/bad", "vendored", "will go stale"),
        ]
        out = floorfleet.render(infos, remote=False)
        self.assertIn("bad", out)
        self.assertIn("1 of 2", out)

    def test_all_clear_states_the_count(self):
        infos = [floorfleet.ChildFloor("a", "/a", "wired", "ok")]
        self.assertIn("all 1 children", floorfleet.render(infos, remote=False))


class InvocationTest(unittest.TestCase):
    def _run(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(TOOLS_DIR / "floorfleet.py"), *args],
            capture_output=True, text=True,
        )

    def test_selftest_passes(self):
        self.assertEqual(self._run("--selftest").returncode, 0)

    def test_check_exits_nonzero_on_an_unguarded_child(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "child"
            (repo / ".github" / "workflows").mkdir(parents=True)
            (repo / ".github" / "workflows" / "floor.yml").write_text(VENDORED)
            r = self._run("--child", str(repo), "--check",
                          "--atelier", str(TOOLS_DIR.parent))
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)

    def test_nothing_discovered_is_an_error_not_a_green(self):
        """Fail-safe: an estate we could not enumerate must never read as
        'everything is fine'."""
        with tempfile.TemporaryDirectory() as td:
            r = self._run("--root", td, "--atelier", str(TOOLS_DIR.parent))
            self.assertEqual(r.returncode, 2)


class AdvisoryAgeingTest(unittest.TestCase):
    """C1 — the board is the whole forcing function for an expired advisory,
    because nothing blocks on a review date (ruled 2026-07-28). If it does not
    distinguish live from expired from unmigrated, the ruling has no teeth
    anywhere."""

    def test_both_spellings_are_read(self):
        self.assertEqual(floorfleet._advisories(["wrapscan"]),
                         {"wrapscan": ("", "")})
        self.assertEqual(
            floorfleet._advisories({"wrapscan": {"why": "adopting",
                                                 "review-by": "2026-12-01"}}),
            {"wrapscan": ("adopting", "2026-12-01")})

    def test_a_malformed_declaration_stays_readable(self):
        """Same contract as everything else the board reads: report what the
        config says, never crash on one. floor.py is what blocks on a bad
        config, and it runs where the repo is."""
        self.assertEqual(floorfleet._advisories("wrapscan"), {})
        self.assertEqual(floorfleet._advisories({"wrapscan": 7}),
                         {"wrapscan": ("", "")})

    def test_days_over_counts_rather_than_just_saying_expired(self):
        """'Expired' reads identically on day one and day two hundred, and it
        is the second that means the declaration was abandoned."""
        self.assertEqual(floorfleet._days_over("2026-07-01", "2026-07-01"), "today")
        self.assertEqual(floorfleet._days_over("2026-07-01", "2026-07-02"), "1 day over")
        self.assertEqual(floorfleet._days_over("2026-07-01", "2026-07-31"), "30 days over")
        self.assertEqual(floorfleet._days_over("nonsense", "2026-07-31"),
                         "date unreadable")

    def test_scope_paths_read_from_either_spelling(self):
        """A1(b)'s object form must not blind the 🔎 cover-reduction line — a
        board that stopped showing a narrowed boundary scope because the config
        gained a key would be the EP1/EP2 defect returning by the back door."""
        self.assertEqual(floorfleet._scope_paths({"leakscan": ["tiki/"]}),
                         {"leakscan": ["tiki/"]})
        self.assertEqual(
            floorfleet._scope_paths({"leakscan": {"paths": ["tiki/"],
                                                  "why": "vendor tree"}}),
            {"leakscan": ["tiki/"]})
        self.assertEqual(floorfleet._scope_paths({"leakscan": "tiki/"}),
                         {"leakscan": ["tiki/"]})

    def test_flag_args_read_from_either_spelling(self):
        """The same guard on the 🔧 line, for EP1(b)'s object form (ruled
        2026-08-04). This one matters more than its twin: EP1(b) actively pushes
        children off the bare list onto the reasoned spelling, so a board that
        only understood the old one would go quiet exactly as the estate
        adopted the new one."""
        self.assertEqual(floorfleet._flag_args({"leakscan": ["--disable", "ipv4"]}),
                         {"leakscan": ["--disable", "ipv4"]})
        self.assertEqual(
            floorfleet._flag_args({"leakscan": {"args": ["--disable", "ipv4"],
                                                "why": "IPs are content here"}}),
            {"leakscan": ["--disable", "ipv4"]})
        self.assertEqual(floorfleet._flag_args({"leakscan": "--disable"}),
                         {"leakscan": ["--disable"]})

    def _render_one(self, advisory):
        info = floorfleet.ChildFloor(name="child", path="/x", state="wired",
                                     detail="calls atelier's floor @main",
                                     advisory=advisory)
        return floorfleet.render([info], remote=False)

    def test_the_three_states_render_differently(self):
        live = self._render_one({"wrapscan": ("adopting", "2999-01-01")})
        self.assertIn("advisory until 2999-01-01", live)
        self.assertNotIn("🔴", live)

        expired = self._render_one({"wrapscan": ("adopting", "2020-01-01")})
        self.assertIn("🔴", expired)
        self.assertIn("EXPIRED 2020-01-01", expired)
        self.assertIn("days over", expired)

        legacy = self._render_one({"wrapscan": ("", "")})
        self.assertIn("🟡", legacy)
        self.assertIn("migrate it", legacy)

    def _render_disabled(self, disabled, dates):
        info = floorfleet.ChildFloor(name="child", path="/x", state="wired",
                                     detail="calls atelier's floor @main",
                                     disabled=disabled,
                                     disabled_review_by=dates)
        return floorfleet.render([info], remote=False)

    def test_a_disabled_entry_shows_its_end_date_in_the_advisory_style(self):
        """320/800: undated is 🟡 (warn), live shows the date, passed is 🔴 with
        its age. The board reports; nothing here changes an exit status."""
        undated = self._render_disabled({"spellscan": "no prose"}, {})
        self.assertIn("🟡", undated)
        self.assertIn("no end date", undated)
        live = self._render_disabled({"spellscan": "no prose"},
                                     {"spellscan": "2999-01-01"})
        self.assertIn("disabled until 2999-01-01", live)
        self.assertNotIn("🔴", live)
        gone = self._render_disabled({"spellscan": "no prose"},
                                     {"spellscan": "2020-01-01"})
        self.assertIn("🔴", gone)
        self.assertIn("EXPIRED 2020-01-01", gone)
        self.assertIn("days over", gone)

    def test_the_disabled_bar_line_survives_the_end_date(self):
        out = self._render_disabled({"sizescan": "no roadmap"},
                                    {"sizescan": "2999-01-01"})
        self.assertIn("disabled barred from 2026-12-09", out)

    def test_disabled_is_read_in_either_spelling(self):
        why, dates = floorfleet._disabled({
            "a": "legacy", "b": {"why": "obj", "review-by": "2999-01-01"},
            "c": {"why": "bad date", "review-by": "soon"}})
        self.assertEqual(why, {"a": "legacy", "b": "obj", "c": "bad date"})
        # DE6 (160/1270): kept as written, so the board can say it is unreadable.
        self.assertEqual(dates, {"b": "2999-01-01", "c": "soon"})

    def test_a_malformed_end_date_is_called_unreadable_not_missing(self):
        for bad in ("soon", "2026-02-31", "7"):
            with self.subTest(bad=bad):
                out = self._render_disabled({"spellscan": "no prose"}, {"spellscan": bad})
                self.assertIn(f"review-by unreadable: {bad!r}", out)
                self.assertNotIn("no end date", out)
        self.assertIn("no reason stated", self._render_disabled(
            {"spellscan": ""}, {"spellscan": "2999-01-01"}))

    def test_a_barred_advisory_names_the_date_on_the_board(self):
        """160/790 HX1: the check whose report-only form is closing says so on
        the board beside the declaration, so a child is told before it turns
        red and the other advisories carry no such line."""
        barred = self._render_one({"sizescan": ("keeping items", "2999-01-01")})
        self.assertIn("advisory barred from 2026-12-09", barred)
        other = self._render_one({"wrapscan": ("adopting", "2999-01-01")})
        self.assertNotIn("barred", other)
        # A bare pre-C1 declaration is just as barred, and just as told.
        bare = self._render_one({"sizescan": ("", "")})
        self.assertIn("advisory barred from 2026-12-09", bare)

    def test_a_barred_disable_names_the_date_on_the_board(self):
        """160/340, "Bar both": the full-off lane carries the same notice."""
        info = floorfleet.ChildFloor(
            name="child", path="/x", state="wired",
            detail="calls atelier's floor @main",
            disabled={"sizescan": "no roadmap yet", "wrapscan": "no prose"})
        text = floorfleet.render([info], remote=False)
        self.assertIn("sizescan disabled barred from 2026-12-09", text)
        self.assertEqual(text.count("disabled barred from"), 1)

    def test_the_date_kind_is_read_and_shown_and_unlabelled_is_said_aloud(self):
        """160/450: the label is a key the board reads. A value outside the two
        kinds is dropped (floor.py refuses it where the repo is); a dated
        advisory with no label says so, because blank would read as "nobody
        asked" and the rule is that it reads as a mandate until asked."""
        self.assertEqual(
            floorfleet._advisory_kinds({
                "a": {"why": "x", "review-by": "2999-01-01", "kind": "mandate"},
                "b": {"why": "x", "review-by": "2999-01-01", "kind": "default"},
                "c": {"why": "x", "review-by": "2999-01-01", "kind": "soft"},
                "d": {"why": "x", "review-by": "2999-01-01"}, "e": 7}),
            {"a": "mandate", "b": "default"})
        self.assertEqual(floorfleet._advisory_kinds(["wrapscan"]), {})
        info = floorfleet.ChildFloor(
            name="child", path="/x", state="wired", detail="calls atelier's floor @main",
            advisory={"wrapscan": ("adopting", "2999-01-01"),
                      "spellscan": ("adopting", "2999-01-01")},
            advisory_kind={"wrapscan": "mandate"})
        out = floorfleet.render([info], remote=False)
        self.assertIn("mandate date", out)
        self.assertIn("date kind not recorded", out)
        self.assertEqual(out.count("date kind not recorded"), 1)


class VisibilityIsOnTheBoard(unittest.TestCase):
    """160/1180 RNV3: twelve of 22 repos declared nothing and no board said so."""

    def _row(self, config):
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            if config is not None:
                (Path(td) / floorfleet.CONFIG_PATH).write_text(
                    json.dumps(config), encoding="utf-8")
            return floorfleet._read_declarations(
                Path(td), floorfleet._read_local, "wired", "d")

    def test_each_answer_is_said_aloud_and_none_is_red(self):
        for config, value, said in (
                ({"visibility": "public"}, "public", "declares itself public"),
                ({"visibility": "private"}, "private", "declares itself private"),
                ({"visibility": ["x"]}, "invalid", "something other than public or"),
                ({}, "", "visibility not declared"),
                (None, "", "visibility not declared")):
            with self.subTest(config=config):
                row = self._row(config)
                self.assertEqual(value, row.visibility)
                self.assertTrue(row.ok)
                self.assertIn(said, floorfleet.render([row], remote=False))


class ParentWiringTest(unittest.TestCase):
    """TA5 — the parent classifier must read live YAML, not commented-out YAML.

    The board exists to catch a parent quietly dropping the floor it ships
    (A5b). Commenting a step out is the ordinary way anyone disables one, so a
    classifier that matches inside comments is green at the exact moment it is
    supposed to be red."""

    def test_a_commented_out_invocation_is_not_wired(self):
        yml = ("jobs:\n  floor:\n    steps:\n"
               "      # - run: python3 tools/floor.py --plane ci --root .\n")
        self.assertIsNone(
            floorfleet.PARENT_RUN_RE.search(floorfleet._live_yaml(yml)))

    def test_a_live_invocation_is_still_wired(self):
        yml = ("jobs:\n  floor:\n    steps:\n"
               "      - run: python3 tools/floor.py --plane ci --root .\n")
        self.assertIsNotNone(
            floorfleet.PARENT_RUN_RE.search(floorfleet._live_yaml(yml)))

    def test_a_trailing_comment_cannot_manufacture_a_match(self):
        """The half a line-start check would miss: a live step whose trailing
        comment mentions the invocation it replaced."""
        yml = "      - run: echo hi  # was: floor.py --plane ci --root .\n"
        self.assertIsNone(
            floorfleet.PARENT_RUN_RE.search(floorfleet._live_yaml(yml)))

    def test_a_hash_inside_quotes_is_not_a_comment(self):
        """And the over-correction: stripping every `#` would blind the
        classifier to a real step that happens to echo one."""
        yml = ('      - run: echo "#" && python3 tools/floor.py --plane ci\n')
        self.assertIsNotNone(
            floorfleet.PARENT_RUN_RE.search(floorfleet._live_yaml(yml)))

    def test_a_unicode_line_separator_cannot_walk_past_a_comment(self):
        """160/320 RC5: `splitlines()` split on NEL, U+2028 and U+2029, which
        YAML and GitHub read as ordinary characters, so the text after one on
        a comment line read as live. Both lexers split on YAML's breaks only;
        CR and CRLF still end a line."""
        for sep in ("\u2028", "\u2029", "\x85"):
            yml = ("jobs:\n  floor:\n    steps:\n      # x" + sep
                   + "- run: python3 tools/floor.py --plane ci --root .\n")
            self.assertIsNone(floorfleet.PARENT_RUN_RE.search(
                floorfleet._live_yaml(yml)), repr(sep))
            caller = ("jobs:\n  floor:\n    # x" + sep + "uses: o/atelier/"
                      ".github/workflows/floor.yml@main\n")
            self.assertNotEqual("wired", floorfleet.classify(caller)[0],
                                repr(sep))
        crlf = ("jobs:\r\n  floor:\r\n    # note\r    uses: o/atelier/"
                ".github/workflows/floor.yml@main\r\n")
        self.assertEqual("wired", floorfleet.classify(crlf)[0])


class WorktreeDiscoveryTest(unittest.TestCase):
    """TA7 — the board must work from a worktree, the mode this repo's own
    doctrine prescribes for write-heavy work. The default search root was the
    checkout's parent, which inside a worktree is `.claude/worktrees/` — so the
    board reported "no atelier children found" precisely when someone was
    changing the floor."""

    def test_main_checkout_resolves_through_a_worktree(self):
        with tempfile.TemporaryDirectory() as td:
            main = Path(td) / "estate" / "repo"
            main.mkdir(parents=True)
            # Identity without an address SHAPE: git takes any string here, and
            # a literal example address is what leakscan is built to stop —
            # including in test fixtures, where it is just as committed.
            for cmd in (["init", "-q"], ["config", "user.email", "fixture"],
                        ["config", "user.name", "fixture"]):
                subprocess.run(["git", "-C", str(main), *cmd], check=True,
                               capture_output=True)
            (main / "f").write_text("x")
            subprocess.run(["git", "-C", str(main), "add", "f"], check=True,
                           capture_output=True)
            subprocess.run(["git", "-C", str(main), "commit", "-qm", "i"],
                           check=True, capture_output=True)
            wt = main / ".claude" / "worktrees" / "scratch"
            subprocess.run(["git", "-C", str(main), "worktree", "add", "-q",
                            str(wt), "-b", "scratch"], check=True, capture_output=True)

            self.assertEqual(floorfleet.main_checkout(wt).resolve(), main.resolve())
            # The search root that follows from it: beside the main checkout,
            # where siblings actually live — not inside .claude/worktrees/.
            self.assertEqual(floorfleet.main_checkout(wt).parent.resolve(),
                             (Path(td) / "estate").resolve())
            # And it must be an identity for an ordinary checkout.
            self.assertEqual(floorfleet.main_checkout(main).resolve(), main.resolve())

    def test_a_non_repo_directory_falls_back_to_itself(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(floorfleet.main_checkout(Path(td)), Path(td))


class RunStatusTest(unittest.TestCase):
    """--status: the COMPLIANCE half (roadmap B2 + B3).

    The defect these close is one defect: a board that answers 'is the floor
    wired' while reading as though it answered 'is the floor working'. On the
    first live run of this code, 5 of 14 repos reported `wired ✅` and had been
    RED on their default branch for three days. Wiring is a fact about a FILE;
    a file cannot tell you the runner was ever switched on, or that it passed.

    `classify_run` is pure so every branch is driven offline — the selftest does
    that. What is tested here is the layer around it: that the gathering asks
    the right questions, that a missing permission degrades honestly instead of
    turning into a green, and that the exit code widens only when asked."""

    def _read(self, responses: dict):
        """Stand in for `gh api`, keyed by a substring of the endpoint.

        Longest key first: the runs endpoint contains the workflows endpoint as
        a prefix, so insertion order would silently hand the listing's payload
        to the runs call and every green case would read as `no-runs`."""
        def fake(path: str, *jq: str):
            for key in sorted(responses, key=len, reverse=True):
                if key in path:
                    return responses[key]
            return None
        return fake

    def _run_state(self, responses: dict, workflow: str = "floor.yml"):
        with mock.patch.object(floorfleet, "_slug", return_value="o/r"), \
             mock.patch.object(floorfleet, "_gh_json",
                               side_effect=self._read(responses)):
            return floorfleet.read_run(Path("/repo"), workflow)

    RUNS_KEY = "actions/workflows/floor.yml/runs"
    GREEN = {"workflow_runs": [{"status": "completed", "conclusion": "success",
                                "head_sha": "aaaa1111"}]}
    LISTING = {"workflows": [{"path": ".github/workflows/floor.yml",
                              "state": "active"}]}

    def test_a_green_run_on_the_current_head_is_passing(self):
        state, _, authority = self._run_state({
            "actions/permissions": {"enabled": True},
            "actions/workflows": self.LISTING,
            self.RUNS_KEY: self.GREEN,
            # The real payload shape. An earlier draft of this fixture returned
            # the bare sha, which is what the buggy `--jq .sha` call LOOKED like
            # it produced — so the mock agreed with the defect and the test
            # passed over it. A fixture that models the wrong contract proves
            # the wrong thing.
            "commits/main": {"sha": "aaaa1111"},
            "repos/o/r": {"default_branch": "main"},
        })
        self.assertEqual(state, "passing")
        self.assertEqual(authority, "repo-switch")

    def test_a_red_floor_is_not_reported_as_wired_and_fine(self):
        """The live finding, pinned: this is the case that was invisible."""
        state, detail, _ = self._run_state({
            "actions/permissions": {"enabled": True},
            "actions/workflows": self.LISTING,
            self.RUNS_KEY: {"workflow_runs": [
                {"status": "completed", "conclusion": "failure",
                 "head_sha": "aaaa1111"}]},
            "repos/o/r": {"default_branch": "main"},
        })
        self.assertEqual(state, "failing")
        self.assertIn("RED", detail)

    def test_actions_disabled_for_the_repo_is_read_authoritatively(self):
        state, detail, authority = self._run_state({
            "actions/permissions": {"enabled": False},
        })
        self.assertEqual(state, "actions-off")
        self.assertEqual(authority, "repo-switch")
        self.assertIn("DISABLED", detail)

    def test_a_missing_administration_permission_degrades_it_does_not_green(self):
        """B3's blind spot must stay closed on a token that CANNOT read the
        repo-level Actions switch — otherwise closing it would have cost a
        repo-settings permission across the whole private estate."""
        state, detail, authority = self._run_state({
            # No `actions/permissions` key: the read 403s and returns None.
            "actions/workflows": self.LISTING,
            self.RUNS_KEY: {"workflow_runs": []},
            "repos/o/r": {"default_branch": "main"},
        })
        self.assertEqual(state, "no-runs")
        self.assertEqual(authority, "inferred")
        self.assertNotIn(state, ("passing",))
        self.assertIn("NEVER run", detail)

    def test_a_workflow_disabled_by_hand_is_caught_without_the_switch(self):
        state, _, _ = self._run_state({
            "actions/workflows": {"workflows": [
                {"path": ".github/workflows/floor.yml",
                 "state": "disabled_manually"}]},
            self.RUNS_KEY: {"workflow_runs": []},
            "repos/o/r": {"default_branch": "main"},
        })
        self.assertEqual(state, "actions-off")

    def test_a_green_run_on_an_older_commit_is_behind_not_passing(self):
        state, detail, _ = self._run_state({
            "actions/permissions": {"enabled": True},
            "actions/workflows": self.LISTING,
            self.RUNS_KEY: self.GREEN,
            "repos/o/r": {"default_branch": "main"},
            "commits/main": {"sha": "bbbb2222"},
        })
        self.assertEqual(state, "behind")
        self.assertIn("unscanned", detail)

    def test_a_repo_with_no_remote_is_unknown_not_green(self):
        with mock.patch.object(floorfleet, "_slug", return_value=None):
            state, _, _ = floorfleet.read_run(Path("/repo"), "floor.yml")
        self.assertEqual(state, "unknown")

    def test_only_passing_counts_as_green(self):
        for state in ("failing", "actions-off", "no-runs", "unregistered",
                      "behind", "no-result", "running", "unknown"):
            info = floorfleet.ChildFloor("x", "/x", "wired", "", run=state)
            self.assertFalse(info.green, f"{state} must not count as green")
        self.assertTrue(
            floorfleet.ChildFloor("x", "/x", "wired", "", run="passing").green)

    def test_conformance_and_compliance_are_reported_separately(self):
        infos = [floorfleet.ChildFloor("a", "/a", "wired", "ok", run="failing",
                                       run_detail="RED"),
                 floorfleet.ChildFloor("b", "/b", "wired", "ok", run="passing",
                                       run_detail="green")]
        out = floorfleet.render(infos, remote=True, status=True)
        # Both claims present, and neither swallowed by the other.
        self.assertIn("all 2 children call atelier's floor", out)
        self.assertIn("NOT PROVEN GREEN", out)
        self.assertIn("1 of 2", out)

    def test_inferred_authority_is_declared_on_the_board(self):
        infos = [floorfleet.ChildFloor("a", "/a", "wired", "ok", run="passing",
                                       run_authority="inferred")]
        out = floorfleet.render(infos, remote=True, status=True)
        self.assertIn("INFERRED", out)
        self.assertIn("Administration", out)

    def test_a_read_authority_is_not_advertised_as_a_caveat(self):
        infos = [floorfleet.ChildFloor("a", "/a", "wired", "ok", run="passing",
                                       run_authority="repo-switch")]
        self.assertNotIn("INFERRED",
                         floorfleet.render(infos, remote=True, status=True))

    def test_an_unwired_repo_is_not_counted_under_wired_but_not_green(self):
        """FS2. `unproven` filtered every row, so a repo with no floor at all —
        run `unregistered` — was counted in the sentence that says 'are wired
        but NOT PROVEN GREEN'. The line built to be read first misdescribed
        exactly the worst rows."""
        infos = [floorfleet.ChildFloor("a", "/a", "wired", "ok", run="passing",
                                       run_detail="green"),
                 floorfleet.ChildFloor("b", "/b", "absent", "no floor.yml",
                                       run="unregistered",
                                       run_detail="never landed")]
        out = floorfleet.render(infos, remote=True, status=True)
        # The old line: "1 of 2 repo(s) are wired but NOT PROVEN GREEN",
        # counting the repo that is not wired at all.
        self.assertNotIn("NOT PROVEN GREEN", out)
        # The wired one is green, so the wired half is clean...
        self.assertIn("all 1 wired floor(s) are GREEN", out)
        # ...and the unwired one is still impossible to miss, in the
        # conformance block where it belongs, plus a note so the wired-only
        # denominator can never read as the whole estate.
        self.assertIn("1 of 2 repo(s) are NOT running atelier's floor", out)
        self.assertIn("not wired at all", out)

    def test_a_wired_but_red_repo_is_still_counted(self):
        infos = [floorfleet.ChildFloor("a", "/a", "wired", "ok", run="failing",
                                       run_detail="RED"),
                 floorfleet.ChildFloor("b", "/b", "absent", "no floor.yml",
                                       run="unregistered", run_detail="none")]
        out = floorfleet.render(infos, remote=True, status=True)
        self.assertIn("1 of 1 WIRED repo(s) are NOT PROVEN GREEN", out)

    def test_the_no_status_sentinel_collapses_to_conformance(self):
        """FS5's contract, as a unit test as well as a selftest leg: `run == ""`
        means --status was not asked for, NOT `unknown`, so `green` is `ok`."""
        self.assertTrue(
            floorfleet.ChildFloor("a", "/a", "wired", "", run="").green)
        self.assertFalse(
            floorfleet.ChildFloor("a", "/a", "absent", "", run="").green)
        self.assertIn("was not asked for", floorfleet.ChildFloor.green.__doc__)

    def test_read_run_is_annotated_with_what_it_returns(self):
        """FS4: annotated `tuple[str, str]`, returning three on every path."""
        hints = floorfleet.read_run.__annotations__
        self.assertEqual(str(hints["return"]).count("str"), 3)

    def test_without_status_the_board_is_unchanged(self):
        """--check's existing meaning must not move under anyone standing on
        it: conformance alone, exactly as before."""
        infos = [floorfleet.ChildFloor("a", "/a", "wired", "ok")]
        out = floorfleet.render(infos, remote=False)
        self.assertNotIn("run:", out)
        self.assertNotIn("PROVEN GREEN", out)


class RemoteDiscoveryTest(unittest.TestCase):
    """--from-github (roadmap B1): enumerate the estate from GitHub, not from
    whatever happens to be cloned beside this checkout.

    B1 assumed the scheduled conformance check was small wiring because
    `--remote` was assumed to be remote end-to-end. It was not: `--remote` read
    CONTENT remotely and still DISCOVERED children by listing directories, so on
    a GitHub runner it would have found nothing. Same shape as the defect this
    whole programme keeps finding — a check that looks like it covers something
    and does not."""

    @staticmethod
    def _reads(mapping):
        """Stand in for the CLAUDE.md read, keyed by slug.

        Values are (outcome, text) pairs — the three-outcome contract. A plain
        `None` return is exactly the conflation FS1(b) is about, so this helper
        will not let a test express one by accident."""
        def fake(slug, rel):
            return mapping.get(slug, (floorfleet.READ_MISSING, None))
        return fake

    PINNED = (floorfleet.READ_OK, "pin: atelier@abc1234")

    def test_both_listings_are_unioned_because_either_alone_under_enumerates(self):
        """The live failure: `users/{owner}/repos` returns PUBLIC repos only —
        4 of 20 on this estate. A tool whose claim is enumeration must never
        quietly enumerate a quarter of the estate."""
        public = [{"full_name": "o/pub", "archived": False}]
        private = [{"full_name": "o/priv", "archived": False}]

        def listings(path):
            return public if path.startswith("users/") else private

        with mock.patch.object(floorfleet, "_gh_list", side_effect=listings), \
             mock.patch.object(floorfleet, "_read_remote_slug_result",
                               return_value=self.PINNED):
            found = floorfleet.discover_github("o")
        self.assertEqual(sorted(s for s, _ in found.children),
                         ["o/priv", "o/pub"])
        self.assertEqual(found.outsiders, [])

    def test_repos_from_another_account_are_not_counted_as_this_estate(self):
        with mock.patch.object(floorfleet, "_gh_list",
                               return_value=[{"full_name": "someone/else"}]), \
             mock.patch.object(floorfleet, "_read_remote_slug_result",
                               return_value=self.PINNED):
            found = floorfleet.discover_github("o")
        self.assertEqual(found.children, [])
        self.assertEqual(found.outsiders, [])

    def test_a_repo_without_a_pin_is_an_outsider_not_a_child(self):
        """An outsider is a repo we READ and found no pin in — nothing weaker.
        This test used to assert `None ⇒ outsider`, which baked the FS1(b)
        conflation into the suite: it agreed that a refused read was a scope
        decision."""
        repos = [{"full_name": "o/child"}, {"full_name": "o/stranger"}]

        with mock.patch.object(floorfleet, "_gh_list", return_value=repos), \
             mock.patch.object(
                 floorfleet, "_read_remote_slug_result",
                 side_effect=self._reads({
                     "o/child": (floorfleet.READ_OK, "atelier@abc1234"),
                     "o/stranger": (floorfleet.READ_OK, "no pin here"),
                 })):
            found = floorfleet.discover_github("o")
        self.assertEqual([s for s, _ in found.children], ["o/child"])
        self.assertEqual(found.outsiders, ["o/stranger"])
        self.assertEqual(found.unreadable, [])

    def test_a_repo_with_no_claude_md_at_all_is_still_an_outsider(self):
        """404 IS an answer: the repo was readable and the file is not there.
        Separating unreadable from unpinned must not turn every unenrolled repo
        into an `unknown` row — that would be the same defect mirrored."""
        with mock.patch.object(floorfleet, "_gh_list",
                               return_value=[{"full_name": "o/stranger"}]), \
             mock.patch.object(
                 floorfleet, "_read_remote_slug_result",
                 return_value=(floorfleet.READ_MISSING, None)):
            found = floorfleet.discover_github("o")
        self.assertEqual(found.outsiders, ["o/stranger"])
        self.assertEqual(found.unreadable, [])

    def test_an_unreadable_claude_md_is_unknown_not_unenrolled(self):
        """FS1(b). A 403, a rate limit or a transient error is a read we could
        not make. Listing it as 'carries no atelier pin' is a confident wrong
        claim about a repo nobody could see — and it is this tool's own posture
        (`a read we could not make must never become a pass`) inverted."""
        repos = [{"full_name": "o/child"}, {"full_name": "o/refused"}]

        with mock.patch.object(floorfleet, "_gh_list", return_value=repos), \
             mock.patch.object(
                 floorfleet, "_read_remote_slug_result",
                 side_effect=self._reads({
                     "o/child": (floorfleet.READ_OK, "atelier@abc1234"),
                     "o/refused": (floorfleet.READ_FAILED, None),
                 })):
            found = floorfleet.discover_github("o")
        self.assertEqual([s for s, _ in found.children], ["o/child"])
        self.assertEqual(found.unreadable, ["o/refused"])
        self.assertNotIn("o/refused", found.outsiders)

    def test_an_unreadable_repo_is_a_red_row_not_a_silence(self):
        row = floorfleet.unreadable_row("o/refused", status=True)
        self.assertEqual(row.state, "unknown")
        self.assertFalse(row.ok)      # so --check exits 1 on it
        self.assertFalse(row.green)
        out = floorfleet.render([row], remote=True, status=True)
        self.assertIn("o/refused", out)
        self.assertIn("NOT running atelier's floor", out)

    def test_archived_repos_are_skipped_and_counted(self):
        """Skipping is deliberate; skipping SILENTLY is FS3. A
        decommissioned-but-still-pinned child otherwise leaves no line at all,
        on the board whose doctrine is that absences raise their hands."""
        with mock.patch.object(floorfleet, "_gh_list", return_value=[
                {"full_name": "o/old", "archived": True}]), \
             mock.patch.object(floorfleet, "_read_remote_slug_result",
                               return_value=self.PINNED):
            found = floorfleet.discover_github("o")
        self.assertEqual((found.children, found.outsiders), ([], []))
        self.assertEqual(found.archived, 1)

    def test_the_archived_skip_gets_a_footer_line(self):
        found = floorfleet.Discovery(archived=2, listings=[
            floorfleet.Listing("users/o/repos", "public repos only", 4, False),
            floorfleet.Listing("user/repos", "public + private", 20, True)])
        out = floorfleet.render([floorfleet.ChildFloor("a", "/a", "wired", "ok")],
                                remote=True, discovery=found)
        self.assertIn("2 archived repo(s) skipped", out)


class ForgeUnlistedTest(unittest.TestCase):
    """`forge_unlisted` (`320/1060`): the account's repos a sweep's config leaves
    out. One listing; a CLAUDE.md read only for a repo that is unknown, unarchived
    and not a fork; an answer it could not read is unknown, never none."""

    def run_it(self, repos, reads, known=()):
        asked = []

        def fake(slug, rel):
            asked.append(slug)
            return reads.get(slug, (floorfleet.READ_MISSING, None))

        with mock.patch.object(floorfleet, "_gh_list", return_value=repos), \
             mock.patch.object(floorfleet, "_read_remote_slug_result", side_effect=fake):
            return floorfleet.forge_unlisted("o", set(known)), asked

    def test_only_an_unknown_live_repo_costs_a_read(self):
        repos = [{"full_name": "o/mine"}, {"full_name": "o/gone", "archived": True},
                 {"full_name": "o/copy", "fork": True}, {"full_name": "o/new"}, {"full_name": "o/atelier"}]
        reads = {"o/new": (floorfleet.READ_OK, "atelier@abcdef1")}
        got, asked = self.run_it(repos, reads, known={"o/mine"})
        self.assertEqual(asked, ["o/new"])
        self.assertEqual(got["repos"], [{"slug": "o/new", "marks": ["pin"]}])
        self.assertEqual(got["flags"]["o/gone"], {"archived": True, "fork": False})
        self.assertEqual(got["flags"]["o/copy"], {"archived": False, "fork": True})

    def test_a_stamp_only_repo_counts_and_a_missing_file_does_not(self):
        stamp = ("<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->\nx\n"
                 "<!-- stamp:end -->\n")
        reads = {"o/a": (floorfleet.READ_OK, stamp), "o/b": (floorfleet.READ_MISSING, None),
                 "o/c": (floorfleet.READ_OK, "# plain\n")}
        got, _ = self.run_it([{"full_name": f"o/{n}"} for n in "abc"], reads)
        self.assertEqual(got["repos"], [{"slug": "o/a", "marks": ["floor stamp"]}])
        self.assertEqual(got["unread"], [])

    def test_a_read_that_failed_is_unread_not_clean(self):
        got, _ = self.run_it([{"full_name": "o/a"}], {"o/a": (floorfleet.READ_FAILED, None)})
        self.assertEqual((got["repos"], got["unread"], got["state"]), ([], ["o/a"], "checked"))

    def test_an_empty_listing_is_unknown(self):
        got, _ = self.run_it([], {})
        self.assertEqual(got["state"], "unknown")
        self.assertEqual(got["repos"], [])
        self.assertTrue(got["why"])


class DiscoveryAuthorityTest(unittest.TestCase):
    """FS1(a): discovery declares WHICH listings answered and with how many.

    The run column has declared its authority since B3 (`repo-switch` vs
    `inferred`); discovery declared nothing, and the empty-estate guard fires
    only at ZERO children — so a token seeing some-but-not-all repos rendered a
    smaller, cleaner board with fewer reds and said nothing about it."""

    LISTINGS = [floorfleet.Listing("users/o/repos", "public repos only", 4,
                                   False),
                floorfleet.Listing("user/repos", "public + private", 20, True)]

    def _render(self, discovery):
        return floorfleet.render(
            [floorfleet.ChildFloor("a", "/a", "wired", "ok")],
            remote=True, discovery=discovery)

    def test_each_listing_is_named_with_its_count(self):
        out = self._render(floorfleet.Discovery(listings=self.LISTINGS))
        self.assertIn("Discovery authority", out)
        self.assertIn("users/o/repos", out)
        self.assertIn("4 repo(s)", out)
        self.assertIn("user/repos", out)
        self.assertIn("20 repo(s)", out)

    def test_an_empty_private_capable_listing_is_a_loud_warning(self):
        """The partial-sight case that used to render clean: the guard only
        fires at zero children, and four public repos are not zero."""
        blind = floorfleet.Discovery(listings=[
            floorfleet.Listing("users/o/repos", "public repos only", 4, False),
            floorfleet.Listing("user/repos", "public + private", 0, True)])
        self.assertTrue(blind.private_blind)
        out = self._render(blind)
        self.assertIn("PRIVATE-CAPABLE listing returned NOTHING", out)
        # And the remedy names the grant, not just the permissions (FS1).
        self.assertIn("ALL", out)
        self.assertIn("repositories owned by the account", out)

    def test_a_listing_that_answered_raises_no_caveat(self):
        out = self._render(floorfleet.Discovery(listings=self.LISTINGS))
        self.assertNotIn("returned NOTHING", out)

    def test_local_discovery_prints_no_github_authority_block(self):
        out = floorfleet.render(
            [floorfleet.ChildFloor("a", "/a", "wired", "ok")], remote=False)
        self.assertNotIn("Discovery authority", out)

    def test_unreadable_repos_are_declared_in_the_footer(self):
        out = self._render(floorfleet.Discovery(listings=self.LISTINGS,
                                                unreadable=["o/refused"]))
        self.assertIn("1 repo(s) unreadable", out)

    def test_the_counts_print_even_at_zero(self):
        """A known zero is a fact. A line that appears only when it is non-zero
        has to be noticed to be read, and two runs stop being comparable."""
        out = self._render(floorfleet.Discovery(listings=self.LISTINGS))
        self.assertIn("0 archived repo(s) skipped", out)
        self.assertIn("0 repo(s) unreadable", out)

    def test_from_github_end_to_end_puts_an_unreadable_repo_on_the_board(self):
        """The wiring, not just the pieces: a repo discovery could not read
        must reach the printed board as a row and must red `--check`. Before
        FS1 it reached the board as a line in the *unenrolled* list — a
        confident claim that it had chosen not to adopt the floor."""
        found = floorfleet.Discovery(
            children=[("o/child", "atelier@abc1234")],
            outsiders=["o/stranger"], unreadable=["o/refused"],
            listings=self.LISTINGS, archived=1)

        def content(child, rel):
            return THIN_CALLER if rel == floorfleet.FLOOR_PATH else None

        buf = io.StringIO()
        with mock.patch.object(floorfleet, "discover_github",
                               return_value=found), \
             mock.patch.object(floorfleet, "_read_remote", side_effect=content), \
             contextlib.redirect_stdout(buf):
            code = floorfleet.main(["--atelier", str(TOOLS_DIR.parent),
                                    "--from-github", "o", "--check"])
        out = buf.getvalue()
        self.assertIn("o/refused", out)
        self.assertIn("NOT running atelier's floor", out)
        self.assertIn("Discovery authority", out)
        self.assertIn("1 archived repo(s) skipped", out)
        # ...and it is NOT in the unenrolled list, which is the claim we cannot
        # make about a repo we could not read.
        unenrolled = out.split("carry no atelier pin")[-1]
        self.assertIn("o/stranger", unenrolled)
        self.assertNotIn("o/refused", unenrolled)
        self.assertEqual(code, 1)

    def test_the_grant_requirement_is_stated_where_a_consumer_reads_it(self):
        """The token spec leg of FS1: a consumer wiring a scheduled run must be
        told the grant scope, not only the permissions — a named-list grant
        cannot see repo 14, so a new child reads as nothing rather than red."""
        def flat(text):
            return " ".join(text.split())  # both are wrapped for reading

        self.assertIn("ALL repositories owned by the account",
                      flat(floorfleet.build_parser().format_help()))
        self.assertIn("ALL repositories owned by the account",
                      flat(floorfleet.__doc__))

    def test_a_stub_checkout_answers_the_slug_lookup(self):
        """Everything downstream asks a directory for its origin remote, so the
        stub has to satisfy exactly that and nothing more."""
        with tempfile.TemporaryDirectory() as td:
            d = floorfleet.stub_checkout(Path(td), "o/thing", "atelier@abc1234")
            self.assertEqual(floorfleet._slug(d), "o/thing")
            self.assertIn("atelier@abc1234",
                          (d / "CLAUDE.md").read_text(encoding="utf-8"))

    def test_a_hooks_git_dir_is_not_written_to_by_the_stub(self):
        """320/1110: `git -C <stub> remote add` under an exported GIT_DIR gives
        the remote to the repo being committed."""
        with tempfile.TemporaryDirectory() as td:
            committing = Path(td) / "committing"
            subprocess.run(["git", "init", "-q", str(committing)], check=True)
            with mock.patch.dict(os.environ, {"GIT_DIR": str(committing / ".git")}):
                d = floorfleet.stub_checkout(Path(td), "o/thing", "atelier@abc1234")
                self.assertEqual(floorfleet._slug(d), "o/thing")
            self.assertNotIn("o/thing", (committing / ".git" / "config").read_text())

    def test_the_local_hook_column_is_unavailable_not_absent(self):
        info = floorfleet.ChildFloor("a", "/a", "wired", "ok", hook="n/a")
        out = floorfleet.render([info], remote=True)
        self.assertIn("hook:n/a", out)
        # ...and must not be swept into the gap list, which would be a false red
        # on every row in this mode.
        self.assertNotIn("Local hook gaps", out)


class GhReadTest(unittest.TestCase):
    def test_a_scalar_jq_projection_is_not_parseable_as_json(self):
        """Regression. `_gh_json(path, '.sha')` printed a BARE sha — not valid
        JSON — so the parse failed, the caller read None as 'head unknown', and
        the `behind` check was inert on its first live run without ever
        erroring. The helper takes no --jq at all now; this pins why."""
        self.assertEqual(
            len(inspect.signature(floorfleet._gh_json).parameters), 1)
        with self.assertRaises(ValueError):
            json.loads("a8f667e26e29e765e0be276a2edefaeb5ac9047c")

    def test_a_failed_read_is_none_not_a_guess(self):
        fail = subprocess.CompletedProcess([], 1, stdout="", stderr="boom")
        with mock.patch.object(subprocess, "run", return_value=fail):
            self.assertIsNone(floorfleet._gh_json("repos/o/r"))
            self.assertEqual(floorfleet._gh_list("user/repos"), [])

    def test_a_missing_gh_binary_is_a_failed_read_not_a_traceback(self):
        """FF1. A missing `gh` raises FileNotFoundError out of subprocess.run,
        before any outcome exists; the three call sites map it to the
        documented failure values, so `--remote` degrades to unknown rows
        (which red `--check`) instead of dying in a traceback."""
        with mock.patch.object(subprocess, "run",
                               side_effect=FileNotFoundError("gh")):
            self.assertIsNone(floorfleet._gh_json("repos/o/r"))
            self.assertEqual(floorfleet._gh_list("user/repos"), [])
            self.assertEqual(
                floorfleet._read_remote_slug_result("o/r", "CLAUDE.md"),
                (floorfleet.READ_FAILED, None))

    def _content(self, code, stdout="", stderr=""):
        done = subprocess.CompletedProcess([], code, stdout=stdout,
                                           stderr=stderr)
        with mock.patch.object(subprocess, "run", return_value=done):
            return floorfleet._read_remote_slug_result("o/r", "CLAUDE.md")

    def test_a_404_is_an_answer_and_says_the_file_is_missing(self):
        self.assertEqual(self._content(1, stderr="gh: Not Found (HTTP 404)"),
                         (floorfleet.READ_MISSING, None))

    def test_a_403_is_not_an_answer(self):
        """The FS1(b) split at its source. 403, rate limit, 5xx and a failure
        with no HTTP status at all (no gh, no network, not authenticated) are
        all reads we could not make — and this tool never lets one of those
        become a claim."""
        for stderr in ("gh: Resource not accessible (HTTP 403)",
                       "gh: API rate limit exceeded (HTTP 403)",
                       "gh: Server Error (HTTP 502)",
                       "dial tcp: lookup api.github.com: no such host"):
            self.assertEqual(self._content(1, stderr=stderr)[0],
                             floorfleet.READ_FAILED, stderr)

    def test_a_successful_read_is_decoded(self):
        payload = base64.b64encode(b"atelier@abc1234").decode()
        self.assertEqual(self._content(0, stdout=payload + "\n"),
                         (floorfleet.READ_OK, "atelier@abc1234"))

    def test_undecodable_content_is_a_failed_read_not_an_empty_one(self):
        self.assertEqual(self._content(0, stdout="!!!not base64!!!")[0],
                         floorfleet.READ_FAILED)

    def test_the_thin_wrapper_still_collapses_to_text_or_none(self):
        """The content reads keep the two-outcome shape on purpose: an absent
        floor.yml and an unreadable one both classify as not-wired."""
        with mock.patch.object(floorfleet, "_read_remote_slug_result",
                               return_value=(floorfleet.READ_FAILED, None)):
            self.assertIsNone(floorfleet._read_remote_slug("o/r", "x"))


class ControlCharacterTest(unittest.TestCase):
    """C1F3's third surface — the board (residue found at the 2026-08-03
    application, closed here).

    The strip landed at the two ruled parse seams: floor.py's whole-document
    config ingest and publishscan's ignore-file and output surfaces. This tool
    was missed, and it is the one that reads OTHER repos' configs — text this
    operator did not write, off default branches they may not control, printed
    straight to their terminal. An advisory `why` carrying `\\x1b[2J` can clear
    the screen; `\\x1b[1A` can overwrite the row above it. The board's entire
    job is to be believed about which repos are guarded, and repainting the
    rows around yours is a cheap way to be believed wrongly. The finding's own
    text said the class reaches "both floor and board".

    Same treatment as floor.py's, and literally the same function
    (`floor.strip_controls`): one seam over the parsed document, before any
    reader below it. A second copy here is the per-surface list the shared
    function exists instead of — one would gain a case and the other would not,
    and nothing would say which.
    """

    def _board(self, config: dict) -> str:
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "child"
            (repo / ".github" / "workflows").mkdir(parents=True)
            (repo / ".github" / "workflows" / "floor.yml").write_text(THIN_CALLER)
            (repo / floorfleet.CONFIG_PATH).write_text(json.dumps(config))
            info = floorfleet.evaluate(repo, remote=False)
        return floorfleet.render([info], remote=False)

    def test_a_hostile_advisory_reason_cannot_repaint_the_board(self):
        out = self._board({"advisory": {"wrapscan": {
            "why": "adopting\x1b[2J\x1b[1A the check", "review-by": "2999-01-01"}}})
        self.assertNotIn("\x1b", out)
        self.assertNotIn("\x07", out)
        # Neutralised, not dropped: the declaration still reports.
        self.assertIn("wrapscan", out)
        self.assertIn("adopting", out)

    def test_a_hostile_disabled_reason_is_neutralised(self):
        out = self._board({"disabled": {"spellscan": "no prose\x07\x1b[31m here"}})
        self.assertNotIn("\x1b", out)
        self.assertNotIn("\x07", out)
        self.assertIn("spellscan", out)

    def test_a_hostile_local_check_description_is_neutralised(self):
        """The newest of the three surfaces, and the one a per-field strip
        would most likely have missed — the local seam post-dates C1F3."""
        out = self._board({"local": {"tripwire": {
            "run": "tools/tripwire.py",
            "why": "estate tokens\x1b[2K never enter a commit"}}})
        self.assertNotIn("\x1b", out)
        self.assertIn("tripwire", out)

    def test_an_ordinary_reason_renders_unchanged(self):
        """The other direction, and the one that stops the fix from being a
        blunt instrument: normal text — punctuation, macrons, em dashes — must
        survive byte for byte, or the board starts misquoting the declarations
        it exists to report."""
        why = "adopting the check — 60 findings to clear (Māori place names)"
        out = self._board({"advisory": {"wrapscan": {
            "why": why, "review-by": "2999-01-01"}}})
        self.assertIn(why, out)

    def test_a_hostile_pinned_ref_is_neutralised_on_the_full_board(self):
        """End to end, not just `classify()` in isolation: a real floor.yml on
        disk, read through `evaluate()`, rendered through `render()` — the
        `060` follow-up to this class's original findings, on the sibling
        config file `.atelier-floor.json`'s strip did not reach."""
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "child"
            (repo / ".github" / "workflows").mkdir(parents=True)
            hostile = THIN_CALLER.replace("@main", "@a1b2\x1b[31mFAKE\x1b[0m")
            (repo / ".github" / "workflows" / "floor.yml").write_text(hostile)
            info = floorfleet.evaluate(repo, remote=False)
            out = floorfleet.render([info], remote=False)
        self.assertEqual(info.state, "pinned")
        self.assertNotIn("\x1b", out)
        self.assertIn("a1b2", out)

    def test_live_yaml_strips_control_characters(self):
        """`_live_yaml` is the other function named in the `060` finding
        alongside `classify`'s `ref` — a workflow-text lexer with only one
        caller today (`evaluate_parent`, over atelier's own files), but the
        strip belongs on the function, not on today's one trusted call site."""
        hostile = "run: \x1b[31mfoo\x1b[0m  # a comment\n"
        out = floorfleet._live_yaml(hostile)
        self.assertNotIn("\x1b", out)
        self.assertIn("foo", out)
        # The comment-stripping behaviour itself must survive the strip.
        self.assertNotIn("a comment", out)

    def test_the_strip_is_floors_own(self):
        """Pinned rather than intended: two sanitisers for one class is how the
        class reopens on whichever surface stops being updated."""
        self.assertIs(floorfleet.floor.strip_controls, floor.strip_controls)

    def test_a_non_object_config_stays_a_row_rather_than_a_crash(self):
        """Caught while wiring the strip above. `json.loads` on a top-level
        ARRAY returned a list, and the next line called `.get` on it — an
        AttributeError outside the `except ValueError`, which took the whole
        board down rather than marking one repo unreadable. Same landing as
        unparseable JSON now: this tool reports, floor.py blocks."""
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "child"
            (repo / ".github" / "workflows").mkdir(parents=True)
            (repo / ".github" / "workflows" / "floor.yml").write_text(THIN_CALLER)
            (repo / floorfleet.CONFIG_PATH).write_text('["wrapscan"]')
            info = floorfleet.evaluate(repo, remote=False)
        self.assertIn("unreadable", info.detail)
        self.assertEqual(info.advisory, {})


class BoundaryTest(unittest.TestCase):
    """The parent-row boundary check (115/180, AP1): does atelier's OWN
    `main` still carry the ruled control (force-push + deletion blocking)?

    `classify_boundary` is pure, driven here with canned JSON, never a live
    `gh api` call — the same split as `classify_run`/`read_run`, so the
    network stays out of every test in this class."""

    ALL_PRESENT = [{"type": "deletion"}, {"type": "non_fast_forward"},
                   {"type": "required_signatures"}]

    def test_all_present_is_green(self):
        state, detail = floorfleet.classify_boundary(self.ALL_PRESENT)
        self.assertEqual(state, "green")
        self.assertIn("required-signatures: present", detail)

    def test_deletion_missing_is_red(self):
        state, detail = floorfleet.classify_boundary(
            [{"type": "non_fast_forward"}])
        self.assertEqual(state, "red")
        self.assertIn("deletion", detail)

    def test_non_fast_forward_missing_is_red(self):
        state, detail = floorfleet.classify_boundary([{"type": "deletion"}])
        self.assertEqual(state, "red")
        self.assertIn("non_fast_forward", detail)

    def test_api_error_is_unknown_never_green(self):
        state, detail = floorfleet.classify_boundary(None)
        self.assertEqual(state, "unknown")
        self.assertNotEqual(state, "green")
        self.assertIn("could not read", detail)

    def test_a_malformed_non_list_response_is_unknown_not_a_crash(self):
        state, _ = floorfleet.classify_boundary({"type": "deletion"})
        self.assertEqual(state, "unknown")

    def test_required_signatures_absence_is_informational_only(self):
        """The ruled control is force-push and deletion blocking (140/020;
        ADR 0008's 2026-10-16 amendment), not required signatures, and full
        required-PR protection was considered and declined informed. Its
        absence alone must not red the row — only the declared force-push/
        deletion control does (160/820 BY2)."""
        state, detail = floorfleet.classify_boundary(
            [{"type": "deletion"}, {"type": "non_fast_forward"}])
        self.assertEqual(state, "green")
        self.assertIn("required-signatures: absent", detail)
        self.assertIn("informational", detail)

    def test_read_boundary_asks_this_repos_own_origin(self):
        """Owner/repo comes from the repo's OWN `origin` remote via `_slug` —
        the same building block every other GitHub read in this module uses —
        never a hard-coded slug beyond the no-remote fallback."""
        with mock.patch.object(floorfleet, "_slug", return_value="o/r"), \
             mock.patch.object(floorfleet, "_gh_json",
                               return_value=self.ALL_PRESENT) as gh:
            state, _ = floorfleet.read_boundary(Path("/repo"))
        self.assertEqual(state, "green")
        gh.assert_called_once_with("repos/o/r/rules/branches/main")

    def test_read_boundary_with_no_remote_is_unknown(self):
        with mock.patch.object(floorfleet, "_slug", return_value=None):
            state, detail = floorfleet.read_boundary(Path("/repo"))
        self.assertEqual(state, "unknown")
        self.assertIn("no origin remote", detail)

    def test_boundary_is_never_set_on_a_child_row(self):
        """Don't change children's rows: this tool answers for atelier's OWN
        `main`, never a child's, so `evaluate()` must never touch the field."""
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "child"
            (repo / ".github" / "workflows").mkdir(parents=True)
            (repo / ".github" / "workflows" / "floor.yml").write_text(THIN_CALLER)
            info = floorfleet.evaluate(repo, remote=False)
        self.assertEqual(info.boundary, "")

    def test_evaluate_parent_does_not_touch_boundary_either(self):
        """The network call is wired at `main()` alone, gated on a plane that
        already talks to GitHub — not inside `evaluate_parent`, which stays
        local-only exactly as its own docstring already promises for hook and
        shim. Keeps every existing ParentRowTest (none of which set up a git
        remote) from silently growing a live network dependency."""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "atelier"
            (root / ".github" / "workflows").mkdir(parents=True)
            (root / ".github" / "workflows" / "floor.yml").write_text(
                "jobs:\n  floor:\n    steps:\n      - run: echo\n")
            (root / ".github" / "workflows" / "ci.yml").write_text(
                "jobs:\n  t:\n    steps:\n"
                "      - run: python3 tools/floor.py --plane ci --root .\n")
            info = floorfleet.evaluate_parent(root)
        self.assertEqual(info.boundary, "")

    def test_a_red_boundary_line_appears_on_the_parent_row_only(self):
        parent = floorfleet.ChildFloor(name="atelier (parent)", path="/a",
                                       state="wired", detail="d",
                                       is_parent=True, boundary="red",
                                       boundary_detail="RULED CONTROL ABSENT")
        child = floorfleet.ChildFloor(name="kid", path="/k", state="wired",
                                      detail="d")
        out = floorfleet.render([parent, child], remote=True)
        self.assertIn("boundary:red", out)
        self.assertIn("RULED CONTROL ABSENT", out)
        self.assertEqual(out.count("boundary:"), 1)

    def test_a_blank_boundary_prints_no_line(self):
        """"" means this run never asked (no plane reads GitHub) — distinct
        from a read that came back and found something, so it must not
        render as though a check ran and passed."""
        parent = floorfleet.ChildFloor(name="atelier (parent)", path="/a",
                                       state="wired", detail="d",
                                       is_parent=True)
        out = floorfleet.render([parent], remote=False)
        self.assertNotIn("boundary:", out)

    def _child_with_content(self, td) -> Path:
        repo = Path(td) / "child"
        (repo / ".github" / "workflows").mkdir(parents=True)
        (repo / ".github" / "workflows" / "floor.yml").write_text(THIN_CALLER)
        return repo

    @staticmethod
    def _floor_only(child, rel):
        return THIN_CALLER if rel == floorfleet.FLOOR_PATH else None

    def test_check_reds_on_a_red_boundary_even_when_the_child_is_clean(self):
        """The exit-code half, not just the rendered line: a wired, green
        estate must still fail --check when atelier's OWN boundary control is
        absent. Without this the row is decoration — AP1's whole point is
        that a deleted ruleset must be NOTICED, never merely printed."""
        with tempfile.TemporaryDirectory() as td:
            repo = self._child_with_content(td)
            with mock.patch.object(floorfleet, "read_boundary",
                                   return_value=("red", "gone")), \
                 mock.patch.object(floorfleet, "_read_remote",
                                   side_effect=self._floor_only):
                code = floorfleet.main(["--child", str(repo), "--remote",
                                       "--check", "--atelier",
                                       str(TOOLS_DIR.parent)])
        self.assertEqual(code, 1)

    def test_check_passes_when_boundary_is_green(self):
        with tempfile.TemporaryDirectory() as td:
            repo = self._child_with_content(td)
            with mock.patch.object(floorfleet, "read_boundary",
                                   return_value=("green", "ok")), \
                 mock.patch.object(floorfleet, "_read_remote",
                                   side_effect=self._floor_only):
                code = floorfleet.main(["--child", str(repo), "--remote",
                                       "--check", "--atelier",
                                       str(TOOLS_DIR.parent)])
        self.assertEqual(code, 0)

    def test_boundary_is_not_asked_for_on_a_bare_local_run(self):
        """No plane reads GitHub on a bare local invocation, so nothing must
        be asked of it, and --check must not fail on a check that never
        ran."""
        with tempfile.TemporaryDirectory() as td:
            repo = self._child_with_content(td)
            with mock.patch.object(floorfleet, "read_boundary") as rb:
                code = floorfleet.main(["--child", str(repo), "--check",
                                       "--atelier", str(TOOLS_DIR.parent)])
        rb.assert_not_called()
        self.assertEqual(code, 0)


class BoundedMemory(unittest.TestCase):
    """020/380 — extending 020/370's ruling to the fleet tools. floorfleet's
    LOCAL discovery only walks ONE level of a search root (`pins.discover()`)
    and reads a small, fixed set of named files per child (CLAUDE.md,
    `.github/workflows/*.yml`, a hook file) — never a recursive tree walk of
    a sibling's whole content, so it was never `secretscan`'s incident
    shape. It still read every one of those files WHOLE, though, so a
    single oversized file scaled peak memory with that ONE file's size.
    Measured while building this fix (real numbers, not fitted): a 7 MB
    larger CLAUDE.md drove ~8 MB of extra peak RSS, and a 7 MB larger
    floor.yml ~14 MB, both now capped by `MAX_LOCAL_FILE_BYTES`.

    Every sibling here is SYNTHETIC, built under this test's own temp
    directory and passed via `--root` — never the real siblings beside this
    checkout (the hard safety rule this board item itself exists to
    enforce). `--atelier` points at THIS worktree, a real git repo, so the
    parent-row half of a run has something real to read. Runs the CLI as a
    SUBPROCESS via `memprobe.run_and_measure` and reads peak RSS back from
    the kernel — see `tools/memprobe.py`."""

    FLOORFLEET = str(TOOLS_DIR / "floorfleet.py")
    ATELIER = str(TOOLS_DIR.parent)

    def _build_siblings(self, root: Path, n: int, big_claude_bytes: int = 0,
                        big_yml_bytes: int = 0) -> None:
        root.mkdir(parents=True, exist_ok=True)
        for i in range(n):
            d = root / f"sibling{i}"
            (d / ".git").mkdir(parents=True)
            (d / ".github" / "workflows").mkdir(parents=True)
            claude_filler = "x" * big_claude_bytes if (big_claude_bytes and i == 0) else ""
            (d / "CLAUDE.md").write_text(
                f"# sibling{i}\n\npinned `atelier@" + "a" * 40 + "`\n"
                + claude_filler + "\n")
            yml_filler = (("# " + "y" * big_yml_bytes + "\n")
                         if (big_yml_bytes and i == 0) else "")
            (d / ".github" / "workflows" / "floor.yml").write_text(
                "env:\n  SIGN_BOUNDARY: \"\"\n" + yml_filler)

    def _peak_rss_for(self, n: int, big_claude_bytes: int = 0,
                      big_yml_bytes: int = 0) -> int:
        root = Path(tempfile.mkdtemp(prefix="floorfleet-mem-"))
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        self._build_siblings(root, n, big_claude_bytes, big_yml_bytes)
        result = memprobe.run_and_measure(
            [sys.executable, self.FLOORFLEET, "--atelier", self.ATELIER,
             "--root", str(root)],
            timeout=120, rss_limit_bytes=900 * 1024 * 1024)
        self.assertFalse(result.timed_out, "scan did not finish in time")
        self.assertFalse(result.killed_over_limit,
                         "scan exceeded the 900 MB safety limit")
        return result.peak_rss_bytes

    def test_peak_memory_does_not_scale_with_sibling_count(self):
        small_peak = self._peak_rss_for(10)
        large_peak = self._peak_rss_for(100)
        growth = large_peak - small_peak
        self.assertLess(
            growth, 30 * 1024 * 1024,
            f"peak RSS grew {growth / 1e6:.1f} MB for 90 more sibling "
            f"directories (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB).")

    def test_peak_memory_does_not_scale_with_one_huge_claude_md(self):
        small_peak = self._peak_rss_for(5, big_claude_bytes=1 * 1024 * 1024)
        large_peak = self._peak_rss_for(
            5, big_claude_bytes=floorfleet.MAX_LOCAL_FILE_BYTES + (1024 * 1024))
        growth = large_peak - small_peak
        self.assertLess(
            growth, 15 * 1024 * 1024,
            f"peak RSS grew {growth / 1e6:.1f} MB when the larger CLAUDE.md "
            f"crossed MAX_LOCAL_FILE_BYTES (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB) — it should have been refused, "
            "not read whole.")

    def test_peak_memory_does_not_scale_with_one_huge_workflow_yml(self):
        small_peak = self._peak_rss_for(5, big_yml_bytes=1 * 1024 * 1024)
        large_peak = self._peak_rss_for(
            5, big_yml_bytes=floorfleet.MAX_LOCAL_FILE_BYTES + (1024 * 1024))
        growth = large_peak - small_peak
        self.assertLess(
            growth, 15 * 1024 * 1024,
            f"peak RSS grew {growth / 1e6:.1f} MB when the larger floor.yml "
            f"crossed MAX_LOCAL_FILE_BYTES (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB) — it should have been refused, "
            "not read whole.")


class SizeCapTest(unittest.TestCase):
    """020/380 — unit-level: `_read_local` refuses an oversized file without
    the cost of a subprocess."""

    def test_read_local_refuses_oversized_file(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td)
            big = repo / "big.txt"
            big.write_text("x" * (floorfleet.MAX_LOCAL_FILE_BYTES + 1024))
            self.assertIsNone(floorfleet._read_local(repo, "big.txt"))

    def test_read_local_still_reads_under_cap(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td)
            (repo / "small.txt").write_text("hello\n")
            self.assertEqual("hello\n", floorfleet._read_local(repo, "small.txt"))



class DefermentBoardTest(unittest.TestCase):
    """110/060 part 2: the board shows dated deferments in a check's ignore
    file as an advisory's date is shown, 🟡 when lapsed or unreadable, and a
    repo with none renders exactly as before. Warn-only: no exit status."""

    def _child(self, ignore):
        td = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, td, True)
        if ignore is not None:
            (Path(td) / ".wrapscanignore").write_text(ignore, encoding="utf-8")
        return Path(td)

    def _info(self, ignore):
        return floorfleet._read_declarations(
            self._child(ignore), floorfleet._read_local, "wired",
            "calls atelier's floor @main")

    def _board(self, ignore):
        return floorfleet.render([self._info(ignore)], remote=False)

    def test_no_dates_adds_nothing_to_the_row_or_the_json(self):
        info = self._info(None)
        self.assertEqual(info.deferments, {})
        self.assertNotIn("deferments", floorfleet.render([info], remote=False))
        self.assertEqual(self._info("# plain reason\n*.tmp\n").deferments, {})

    def test_a_lapsed_date_is_a_yellow_line_with_its_age(self):
        out = self._board("# why. review-by: 2020-01-01\n*.tmp\n")
        self.assertIn("🟡 wrapscan deferments: 1 lapsed (longest ", out)
        self.assertIn("days over", out)
        self.assertIn("warning only", out)
        self.assertNotIn("🔴", out)

    def test_an_unreadable_date_is_a_yellow_line(self):
        out = self._board("# why. review-by: 2026-13-45\n*.tmp\n")
        self.assertIn("🟡 wrapscan deferments: 1 unreadable review-by", out)

    def test_a_live_date_shows_the_soonest_one_like_an_advisory_until(self):
        out = self._board("# why. review-by: 2999-12-31\n*.tmp\n")
        self.assertIn("⚠️  wrapscan deferments: 1 dated, "
                      "next review-by 2999-12-31", out)
        self.assertFalse([l for l in out.splitlines()
                          if "deferments" in l and "🟡" in l])

    def test_the_json_row_carries_the_summary_and_the_exit_is_unchanged(self):
        info = self._info("# why. review-by: 2020-01-01\n*.tmp\n")
        self.assertEqual(info.deferments["wrapscan"]["lapsed"], 1)
        self.assertEqual(
            set(asdict_keys(info)["deferments"]["wrapscan"]),
            {"dated", "lapsed", "malformed", "longest_days_over",
             "next_review_by"})
        # `ok` and `green` read no deferment: the row's verdict is the same as
        # for a repo with no dates at all.
        plain = self._info(None)
        self.assertEqual((info.ok, info.green), (plain.ok, plain.green))

    def test_the_board_reads_the_same_files_the_floor_line_does(self):
        import allowmarker
        self.assertEqual(
            sorted(floorfleet.allowmarker.DEFERMENT_FILES),
            sorted(allowmarker.DEFERMENT_FILES))


def asdict_keys(info):
    from dataclasses import asdict
    return asdict(info)


class DeclarationLineTest(unittest.TestCase):
    """115/120 step 0: one reported line, for the registry the fleet floats on."""

    def test_the_board_carries_the_declarations_line(self):
        board = floorfleet.render([], remote=False)
        self.assertRegex(board, r"declarations: \d+ checks, \d+ meet all five")


class RuledOffTest(unittest.TestCase):
    """320/1010: a child whose CI is off by the principal's ruling declares it
    in `.atelier-floor.json` (`ci-off`), and the board shows it as its own
    non-red state with both dates.

    A narrowing of what the job reports red, so judged both ways. The failure
    that matters is the accident that reads non-red: no declaration, a bad
    one, an expired one, or a declaration stretched over a run that ran and
    failed. Each of those must stay exactly as red as before this existed. The
    other direction, a valid declaration reading non-red, is the point of the
    item. Synthetic fixtures only: no repo, ruling or date here is real."""

    TODAY = "2026-03-01"
    DECL = {"why": "Actions off on the principal's ruling of 2026-01-15",
            "ruled": "2026-01-15", "review-by": "2026-06-30",
            "covers": ["actions-off", "no-runs"]}
    COVER_ALL = {**DECL, "covers": list(floorfleet.CI_OFF_COVERABLE)}

    def setUp(self):
        patcher = mock.patch.object(floorfleet, "_today",
                                    return_value=self.TODAY)
        patcher.start()
        self.addCleanup(patcher.stop)

    def _judge(self, raw):
        return floorfleet._ci_off(raw, self.TODAY)

    def _row(self, raw, run="actions-off", state="wired", **kw):
        st, det, ruled, rb, cov = self._judge(raw)
        return floorfleet.ChildFloor(
            "kid", "/k", state, "d", run=run, run_detail="detail",
            ci_off=st, ci_off_detail=det, ci_off_ruled=ruled,
            ci_off_review_by=rb, ci_off_covers=cov, **kw)

    # -- the parser ---------------------------------------------------------

    def test_a_complete_declaration_is_ruled_off_with_both_dates(self):
        self.assertEqual(
            self._judge(self.DECL),
            ("ruled-off", self.DECL["why"], "2026-01-15", "2026-06-30",
             ["actions-off", "no-runs"]))

    def test_no_declaration_is_nothing(self):
        self.assertEqual(self._judge(None)[0], "")

    def test_every_malformed_shape_is_invalid(self):
        cases = {
            "not an object": ["actions-off"],
            "unknown key": {**self.DECL, "reviewby": "2026-06-30"},
            "no why": {k: v for k, v in self.DECL.items() if k != "why"},
            "blank why": {**self.DECL, "why": "   "},
            "no ruled": {k: v for k, v in self.DECL.items() if k != "ruled"},
            "impossible ruled": {**self.DECL, "ruled": "2026-02-30"},
            "free-text ruled": {**self.DECL, "ruled": "last week"},
            "no review-by": {k: v for k, v in self.DECL.items()
                             if k != "review-by"},
            "bad review-by": {**self.DECL, "review-by": "2026-6-30"},
            "ruled in the future": {**self.DECL, "ruled": "2026-03-02"},
            "review before ruling": {**self.DECL, "review-by": "2026-01-14"},
            "no covers": {k: v for k, v in self.DECL.items()
                          if k != "covers"},
            "empty covers": {**self.DECL, "covers": []},
            "covers as a string": {**self.DECL, "covers": "actions-off"},
        }
        for label, raw in cases.items():
            with self.subTest(label):
                self.assertEqual(self._judge(raw)[0], "invalid")
                self.assertEqual(self._judge(raw)[4], [])

    def test_only_the_not_running_states_can_be_named(self):
        for state in ("failing", "behind", "no-result", "running", "unknown",
                      "vendored", "passing"):
            with self.subTest(state):
                st, detail, *_ = self._judge(
                    {**self.DECL, "covers": ["actions-off", state]})
                self.assertEqual(st, "invalid")
                self.assertIn(state, detail)

    def test_a_passed_review_date_is_expired(self):
        self.assertEqual(
            self._judge({**self.DECL, "review-by": "2026-02-28"})[0],
            "expired")
        # The review date itself is still in date, as for `disabled`.
        self.assertEqual(
            self._judge({**self.DECL, "review-by": self.TODAY})[0],
            "ruled-off")

    # -- the verdict, the accidental direction ------------------------------

    def test_an_undeclared_off_stays_red(self):
        for run in floorfleet.CI_OFF_COVERABLE:
            with self.subTest(run):
                row = self._row(None, run=run)
                self.assertFalse(row.ruled_off)
                self.assertFalse(row.holds(True))
        self.assertFalse(self._row(None, state="absent", run="").holds(False))

    def test_an_invalid_or_expired_declaration_stays_red(self):
        for raw in ({**self.DECL, "why": ""},
                    {**self.DECL, "review-by": "2026-02-01"}):
            with self.subTest(raw=raw):
                self.assertFalse(self._row(raw).holds(True))

    def test_a_declaration_never_covers_a_run_that_ran(self):
        for run in ("failing", "behind", "no-result", "running", "unknown"):
            with self.subTest(run):
                row = self._row(self.COVER_ALL, run=run)
                self.assertFalse(row.ruled_off)
                self.assertFalse(row.holds(True))

    def test_a_state_the_declaration_does_not_name_stays_red(self):
        row = self._row({**self.DECL, "covers": ["actions-off"]},
                        run="no-runs")
        self.assertFalse(row.holds(True))

    def test_a_vendored_copy_is_never_covered(self):
        row = self._row(self.COVER_ALL, state="vendored", run="")
        self.assertFalse(row.holds(False))

    def test_an_absent_floor_needs_both_its_states_named(self):
        only_run = {**self.DECL, "covers": ["unregistered"]}
        self.assertFalse(
            self._row(only_run, state="absent", run="unregistered").holds(True))
        both = {**self.DECL, "covers": ["absent", "unregistered"]}
        self.assertTrue(
            self._row(both, state="absent", run="unregistered").holds(True))
        # Without --status only the conformance state is read.
        self.assertTrue(self._row(both, state="absent", run="").holds(False))

    def test_the_parent_is_never_ruled_off(self):
        row = self._row(self.COVER_ALL, is_parent=True)
        self.assertFalse(row.holds(True))

    def test_nothing_to_cover_is_not_ruled_off(self):
        self.assertFalse(self._row(self.DECL, run="passing").ruled_off)

    # -- the verdict, the ruled direction -----------------------------------

    def test_a_valid_declaration_holds_but_is_never_green(self):
        for run in ("actions-off", "no-runs"):
            with self.subTest(run):
                row = self._row(self.DECL, run=run)
                self.assertTrue(row.ruled_off)
                self.assertTrue(row.holds(True))
                self.assertFalse(row.green)

    # -- the board ----------------------------------------------------------

    def _board(self, *rows):
        return floorfleet.render(list(rows), remote=True, status=True)

    def test_a_ruled_off_row_shows_its_own_state_and_both_dates(self):
        out = self._board(self._row(self.DECL))
        self.assertIn("⏸️ run:ruled-off", out)
        self.assertIn("(actions-off)", out)
        self.assertIn("ruled 2026-01-15, review by 2026-06-30", out)
        self.assertIn("DECLARED RULED OFF", out)
        self.assertIn("not checked here", out)       # CO1: the child's word
        self.assertNotIn("by the principal's dated ruling", out)
        self.assertNotIn("✅ run:", out)
        self.assertNotIn("NOT PROVEN GREEN", out)

    def test_an_expired_declaration_says_so_and_how_long(self):
        out = self._board(self._row({**self.DECL, "review-by": "2026-02-27"}))
        self.assertIn("🔴 ci-off EXPIRED 2026-02-27 (2 days over)", out)
        self.assertIn("🛑 run:actions-off", out)
        self.assertIn("NOT PROVEN GREEN", out)

    def test_an_invalid_declaration_says_why(self):
        out = self._board(self._row({**self.DECL, "ruled": "soon"}))
        self.assertIn("🔴 ci-off declaration INVALID", out)
        self.assertIn("`ruled`", out)
        self.assertIn("🛑 run:actions-off", out)

    def test_a_failing_run_under_a_declaration_is_named_red(self):
        out = self._board(self._row(self.COVER_ALL, run="failing"))
        self.assertIn("🛑 run:failing", out)
        self.assertIn("not failing", out)
        self.assertIn("NOT PROVEN GREEN", out)

    def test_an_unwired_ruled_child_is_named_not_counted_bad(self):
        both = {**self.DECL, "covers": ["absent", "unregistered"]}
        out = self._board(self._row(both, state="absent", run="unregistered"))
        self.assertNotIn("NOT running atelier's floor", out)
        self.assertIn("0 of 1 children call atelier's floor", out)
        self.assertIn("1 repo(s) DECLARED RULED OFF", out)
        self.assertIn("kid: absent, unregistered — ruled 2026-01-15", out)

    def test_a_dead_declaration_on_a_passing_row_is_not_marked_red(self):
        # CO4 (160/2050): the row is green and exits 0, so the line says so.
        for raw in ({**self.DECL, "ruled": "soon"},
                    {**self.DECL, "review-by": "2026-02-27"}):
            with self.subTest(raw=raw):
                out = self._board(self._row(raw, run="passing"))
                self.assertIn("🟡 ci-off", out)
                self.assertNotIn("🔴", out)
                self.assertNotIn("red again until", out)

    def test_a_failed_read_is_never_a_state_a_declaration_covers(self):
        # CO3 (160/2050): both read as a coverable state.
        self.assertEqual(floorfleet.classify_run(None, "active", None, None, False)[0],
                         "unknown")
        self.assertEqual(floorfleet.classify_run(None, "active", None, None, True)[0],
                         "no-runs")
        cfg = json.dumps({"ci-off": {**self.DECL, "covers": ["absent"]}})
        for unread, state in ((True, "unknown"), (False, "absent")):
            with self.subTest(unread=unread), tempfile.TemporaryDirectory() as td, \
                    mock.patch.object(floorfleet, "_read_remote",
                                      side_effect=lambda _c, rel: cfg if rel ==
                                      floorfleet.CONFIG_PATH else None), \
                    mock.patch.object(floorfleet, "_floor_unread", return_value=unread):
                row = floorfleet.evaluate(Path(td), remote=True)
                self.assertEqual(row.state, state)
                self.assertEqual(row.ruled_off, not unread)

    def test_a_long_why_is_cut_with_its_length(self):
        out = self._board(self._row({**self.DECL, "why": "z" * 5000}))
        self.assertIn("(5000 characters)", out)
        self.assertNotIn("z" * 400, out)

    def test_a_hostile_why_is_neutralised_on_the_way_in(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / floorfleet.CONFIG_PATH).write_text(json.dumps(
                {"ci-off": {**self.DECL, "why": "off\x1b[2Jby\u2028ruling"}}))
            info = floorfleet._read_declarations(
                Path(td), floorfleet._read_local, "wired", "d")
        self.assertNotIn("\x1b", info.ci_off_detail)
        self.assertNotIn("\u2028", info.ci_off_detail)
        self.assertEqual(info.ci_off, "ruled-off")

    # -- end to end: the file, the plane, the exit code ---------------------

    def _main(self, config, child_run, floor_yml=True, status=True):
        """`main --child <tmp> --remote --check [--status]`, every GitHub read
        stubbed: the child's files come through `_read_remote`, the plane
        `--from-github` uses, and its run state is `child_run`."""
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "child"
            repo.mkdir()
            files = {}
            if floor_yml:
                files[floorfleet.FLOOR_PATH] = THIN_CALLER
            if config is not None:
                files[floorfleet.CONFIG_PATH] = json.dumps(config)

            def run(child, workflow):
                if Path(child) == repo:
                    return (child_run, "detail", "repo-switch")
                return ("passing", "green", "repo-switch")

            argv = ["--child", str(repo), "--remote", "--check", "--json",
                    "--atelier", str(TOOLS_DIR.parent)]
            if status:
                argv.append("--status")
            out = io.StringIO()
            with mock.patch.object(floorfleet, "_read_remote",
                                   side_effect=lambda c, rel: files.get(rel)), \
                 mock.patch.object(floorfleet, "read_run", side_effect=run), \
                 mock.patch.object(floorfleet, "_floor_unread", return_value=False), \
                 mock.patch.object(floorfleet, "read_boundary",
                                   return_value=("green", "ok")), \
                 contextlib.redirect_stdout(out):
                code = floorfleet.main(argv)
        rows = json.loads(out.getvalue())["children"]
        return code, next(r for r in rows if not r["is_parent"])

    def test_check_passes_on_a_valid_declaration(self):
        code, row = self._main({"ci-off": self.DECL}, "no-runs")
        self.assertEqual(code, 0)
        self.assertTrue(row["ruled_off"])
        self.assertEqual(row["ci_off_ruled"], "2026-01-15")

    def test_check_reds_without_a_declaration(self):
        code, row = self._main({}, "actions-off")
        self.assertEqual(code, 1)
        self.assertFalse(row["ruled_off"])

    def test_check_reds_on_an_expired_declaration(self):
        code, row = self._main(
            {"ci-off": {**self.DECL, "review-by": "2026-02-01"}}, "no-runs")
        self.assertEqual(code, 1)
        self.assertEqual(row["ci_off"], "expired")

    def test_check_reds_on_a_failing_run_whatever_is_declared(self):
        code, _ = self._main({"ci-off": self.COVER_ALL}, "failing")
        self.assertEqual(code, 1)

    def test_a_child_with_no_workflow_is_read_and_can_be_ruled(self):
        both = {**self.DECL, "covers": ["absent", "unregistered"]}
        code, row = self._main({"ci-off": both}, "unregistered",
                               floor_yml=False)
        self.assertEqual((code, row["state"]), (0, "absent"))
        code, _ = self._main({"ci-off": both}, "unregistered",
                             floor_yml=False, status=False)
        self.assertEqual(code, 0)
        code, _ = self._main(None, "unregistered", floor_yml=False)
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
