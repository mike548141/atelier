"""Tests for tools/harvestscan.py — the roadmap-deletion guard (roadmap B4).

The failure this guards is the only one in its family that LOSES work: an item
removed from ROADMAP.md that arrives nowhere. `sizescan` catches the two
adjacent states, and both are visible in a single file; this one exists only as
a difference between two versions, which is why no existing check can see it.

The tests are shaped around the reason the obvious implementation was rejected.
Title-matching was measured at a near-total false-positive rate because a
healthy roadmap rewrites titles and re-homes items constantly — so the cases
that matter most here are the ones that must NOT fire: a retitle, a rewrite, an
absorption into a larger item, and a review pointer closing out.

Zero third-party deps, same as the rest of the suite.
"""

import random
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))

import harvestscan  # noqa: E402

ITEM = ("**Schedule the conformance check.** floorfleet is the instrument that "
        "turns hoping the policy propagated into knowing it did, and nothing "
        "runs it automatically today. Four options were costed.")


def item(body: str, marker: str = "[ ]") -> str:
    return f"- {marker} {body}\n"


class MustNotFireTest(unittest.TestCase):
    """False positives are the whole risk. Every one of these is a HEALTHY edit
    that a naive implementation reports as a deletion."""

    def test_a_verbatim_harvest_survives(self):
        self.assertEqual(
            harvestscan.vanished(item(ITEM), [harvestscan.normalise(ITEM)]), [])

    def test_a_retitle_survives(self):
        """The case that makes title-matching useless: same work, new heading."""
        retitled = ITEM.replace("**Schedule the conformance check.**",
                                "**Put the conformance check on a schedule.**")
        self.assertEqual(
            harvestscan.vanished(item(ITEM),
                                 [harvestscan.normalise(retitled)]), [])

    def test_an_item_absorbed_into_a_larger_one_survives(self):
        """Why containment, not Jaccard. Items get merged and grown; Jaccard
        punishes that by the size of what was ADDED, so a healthy expansion
        reads as a deletion."""
        grown = (ITEM + " Additionally, here are four hundred further words of "
                 "new reasoning about tokens, runners, schedules, permissions, "
                 "credentials, rotation, blast radius and secret stores that "
                 "did not exist in the original item at all.")
        self.assertEqual(
            harvestscan.vanished(item(ITEM), [harvestscan.normalise(grown)]), [])

    def test_bookkeeping_churn_alone_does_not_read_as_deletion(self):
        """An item moving from queued to reviewed changes most of its words and
        none of its work. Measured: this drove 42% -> 31% of the firing rate."""
        before = ("**C1 — advisory takes a reason and an expiry.** "
                  "(claimed 2026-07-28-1233, wt: c1-advisory) An advisory "
                  "declaration can sit indefinitely, which is the honour it "
                  "manually decay in a new costume.")
        after = ("**C1 — advisory takes a reason and an expiry.** REVIEWED "
                 "2026-07-28, rule-4 cold pass, verdict 0 MAJOR, cycle closed. "
                 "An advisory declaration can sit indefinitely, the honour it "
                 "manually decay in a new costume.")
        self.assertEqual(
            harvestscan.vanished(item(before), [harvestscan.normalise(after)]),
            [])

    def test_a_review_pointer_closing_out_is_not_a_loss(self):
        """A pointer is refs-only by the ROADMAP's own definition, so it holds
        no work-content to lose, and it is SUPPOSED to disappear when its cycle
        closes. Reporting it is reporting the mechanism working."""
        pointer = ("**Review queued — the estate-root naming rule, widened.** "
                   "Self-authored doctrine so a rule-4 pass is owed; delta is "
                   "PROPAGATION.md and the intent record is the session entry.")
        self.assertEqual(harvestscan.vanished(item(pointer, "⏳"), []), [])
        # ...and the same body under an ordinary checkbox is still a pointer,
        # because the lead words say so.
        self.assertEqual(harvestscan.vanished(item(pointer), []), [])

    def test_an_item_too_short_to_fingerprint_is_skipped_not_guessed(self):
        self.assertEqual(harvestscan.vanished(item("fix the thing"), []), [])


class MustFireTest(unittest.TestCase):
    def test_an_item_with_no_surviving_relative_is_reported(self):
        unrelated = ("licence classifiers and SPDX headers in vendored source "
                     "files, trove metadata, proprietary LicenseRef modes")
        gone = harvestscan.vanished(item(ITEM),
                                    [harvestscan.normalise(unrelated)])
        self.assertEqual(len(gone), 1)
        self.assertIn("conformance", gone[0][1])

    def test_an_item_removed_with_nothing_else_present_is_reported(self):
        self.assertEqual(len(harvestscan.vanished(item(ITEM), [])), 1)


class ParseTest(unittest.TestCase):
    def test_all_four_state_markers_parse(self):
        text = "- [ ] one\n- [x] two\n- [~] three\n- ⏳ four\n"
        self.assertEqual(len(harvestscan.parse_items(text)), 4)

    def test_continuation_lines_belong_to_their_item(self):
        text = ("- [ ] the title\n"
                "      an indented continuation carrying the real content\n"
                "      and another line of it\n")
        items = harvestscan.parse_items(text)
        self.assertEqual(len(items), 1)
        self.assertIn("real content", items[0][2])

    def test_the_marker_is_carried_so_pointers_can_be_told_apart(self):
        self.assertEqual(harvestscan.parse_items("- ⏳ x\n")[0][1], "⏳")
        self.assertEqual(harvestscan.parse_items("- [x] y\n")[0][1], "[x]")


class SimilarityTest(unittest.TestCase):
    def test_containment_is_asymmetric_and_that_is_the_point(self):
        small, large = ["a", "b"], ["a", "b", "c", "d", "e", "f"]
        self.assertEqual(harvestscan.similarity(small, large), 1.0)
        self.assertLess(harvestscan.similarity(large, small), 1.0)

    def test_empty_never_matches(self):
        self.assertEqual(harvestscan.similarity([], ["a"]), 0.0)
        self.assertEqual(harvestscan.similarity(["a"], []), 0.0)


class OneFormulaTest(unittest.TestCase):
    """HP8 (160/400): `similarity()` and `vanished()`'s fast path share one
    containment formula, so they cannot drift apart by hand."""

    def test_similarity_is_containment_over_sets(self):
        rnd = random.Random(7)
        vocab = [f"w{i}" for i in range(40)]
        for _ in range(500):
            a = rnd.sample(vocab, rnd.randint(0, 20))
            b = rnd.sample(vocab, rnd.randint(0, 20))
            self.assertEqual(harvestscan.similarity(a, b),
                             harvestscan.containment(set(a), set(b)))

    def test_vanished_decides_with_the_same_formula(self):
        calls = []
        real = harvestscan.containment
        with mock.patch.object(harvestscan, "containment",
                               lambda a, b: calls.append(1) or real(a, b)):
            harvestscan.vanished(item(ITEM), [harvestscan.normalise(ITEM)])
        self.assertTrue(calls, "vanished() must call containment()")


class PrefixLengthTest(unittest.TestCase):
    """HP4 (160/400): the prefix filter is exact only if `k` is the smallest
    shared-word count the check itself accepts. `ceil(t * n)` is that only at
    some constants: at 0.55 and n = 100 it gives 56, so the prefix is one word
    short and a survivor sharing exactly 55 words is skipped."""

    def test_min_shared_matches_the_check_at_another_constant(self):
        with mock.patch.object(harvestscan, "SURVIVAL_SIMILARITY", 0.55):
            self.assertEqual(harvestscan.min_shared(100), 55)

    def test_a_true_match_at_the_boundary_is_found(self):
        words = [f"zq{i:03d}x" for i in range(100)]
        # 45 words appear in no survivor (the rarest); the survivor holds the
        # other 55, so containment is exactly 0.55.
        survivor = words[45:]
        old = item(" ".join(words))
        with mock.patch.object(harvestscan, "SURVIVAL_SIMILARITY", 0.55):
            gone = harvestscan.vanished(old, [survivor])
        self.assertEqual(gone, [], "a survivor at the threshold was skipped")


class PointerExclusionTest(unittest.TestCase):
    """HV2 — the exclusion is `pointerscan`'s test now, not a second copy.

    The copy that lived here read the marker or the item's first six words. The
    recorded corpus has four pointer shapes and that saw two, so the exclusion
    was forgiving items nothing then policed — a fail-open, and the reason the
    cold pass made these two build together."""

    def test_the_two_tools_cannot_disagree(self):
        """Delegation, proved by changing the answer at the source: narrow
        pointerscan's test and this file's exclusion narrows with it. A second
        copy here would pass every other test in this class and still drift."""
        import pointerscan
        original = pointerscan.is_pointer
        try:
            pointerscan.is_pointer = lambda marker, body: False
            self.assertFalse(harvestscan.is_pointer("⏳", "anything"))
        finally:
            pointerscan.is_pointer = original
        self.assertTrue(harvestscan.is_pointer("⏳", "anything"))

    def test_a_shape_the_old_copy_missed_is_now_excluded(self):
        """Shape (c): the obligation stated mid-body, in an emphasis run, with
        no marker glyph anywhere. Six-lead-words never saw it."""
        body = ("REVIEWED 2026-07-26: PASS-WITH-FINDINGS. **ADR 0008 review "
                "owed** — self-authored, so this session may not review it, "
                "and the delta is the enforcement propagation rollout.")
        self.assertEqual(harvestscan.vanished(item(body), []), [])

    def test_an_ordinary_work_item_is_still_reported(self):
        """The exclusion widened; it must not have swallowed the guard."""
        self.assertEqual(len(harvestscan.vanished(item(ITEM), [])), 1)


class GitBackedTest(unittest.TestCase):
    """HV1 + HV3 + HV4 need a real repo: the gate, the widened survivor search
    and the staged plane are all git questions."""

    def _repo(self, td):
        root = Path(td)
        def g(*a):
            subprocess.run(["git", "-C", str(root), *a], check=True,
                           capture_output=True)
        g("init", "-q", "-b", "main")
        g("config", "user.email", "t@example.invalid")  # leakscan:allow: RFC-2606 fixture identity for a throwaway test repo
        g("config", "user.name", "T")
        g("config", "commit.gpgsign", "false")
        (root / "docs").mkdir()
        (root / "docs" / "sessions").mkdir()
        return root, g

    def test_the_index_is_what_the_hook_reads(self):
        """HV4. The old wording said "staged/working" as if interchangeable;
        survivors came from the working tree only. An item deleted from the
        roadmap and harvested in an UNSTAGED edit has not survived anything the
        commit is about to make."""
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            (root / "docs" / "ROADMAP.md").write_text(item(ITEM))
            (root / "docs" / "ROADMAP-DONE.md").write_text("# done\n")
            g("add", "-A")
            g("commit", "-qm", "start")
            # Stage the removal; write the harvest but do NOT stage it.
            (root / "docs" / "ROADMAP.md").write_text("# empty\n")
            g("add", "docs/ROADMAP.md")
            (root / "docs" / "ROADMAP-DONE.md").write_text(item(ITEM))
            staged = harvestscan.scan(root, "HEAD", source=harvestscan.INDEX)
            self.assertEqual(len(staged), 1, "the index has no survivor")
            working = harvestscan.scan(root, "HEAD",
                                       source=harvestscan.WORKTREE)
            self.assertEqual(working, [], "the working tree does")

    def test_the_survivor_search_reaches_session_records(self):
        """HV3. The docstring claimed "anywhere in the tracked records" while
        the search was two files, so an item harvested into a session record
        read as vanished."""
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            (root / "docs" / "ROADMAP.md").write_text(item(ITEM))
            g("add", "-A")
            g("commit", "-qm", "start")
            (root / "docs" / "ROADMAP.md").write_text("# empty\n")
            (root / "docs" / "sessions" / "2026-08-04-0000-x.md").write_text(
                f"## What happened\n\n{ITEM}\n")
            g("add", "-A")
            narrow = harvestscan.scan(root, "HEAD",
                                      stores=harvestscan.DEFAULT_RECORDS,
                                      source=harvestscan.INDEX)
            self.assertEqual(len(narrow), 1)
            wide = harvestscan.scan(root, "HEAD", source=harvestscan.INDEX)
            self.assertEqual(wide, [], "the session record IS the harvest")

    def test_a_harvest_written_as_PROSE_counts_as_a_survivor(self):
        """The half of HV3 that made the widening real. A harvest into a session
        record is almost never a checkbox item — it is a paragraph in a
        write-up — so widening the FILE list without widening the extractor was
        measurably inert: over the whole history it changed the firing set by
        exactly nothing."""
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            (root / "docs" / "ROADMAP.md").write_text(item(ITEM))
            g("add", "-A")
            g("commit", "-qm", "start")
            (root / "docs" / "ROADMAP.md").write_text("# empty\n")
            (root / "docs" / "sessions" / "2026-08-04-0000-x.md").write_text(
                f"## What happened\n\n{ITEM}\n")     # prose, no bullet
            g("add", "-A")
            self.assertEqual(
                harvestscan.scan(root, "HEAD", source=harvestscan.INDEX), [])

    def test_the_roadmap_itself_is_read_as_items_never_as_prose(self):
        """Deliberately asymmetric. Fingerprinting the WATCHED roadmap's own
        prose would let a removed item 'survive' in a section heading's
        narration — a false negative in the one file the guard exists for."""
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            (root / "docs" / "ROADMAP.md").write_text(item(ITEM))
            g("add", "-A")
            g("commit", "-qm", "start")
            # The item goes; a PARAGRAPH of the same words stays behind.
            (root / "docs" / "ROADMAP.md").write_text(f"## Notes\n\n{ITEM}\n")
            g("add", "-A")
            self.assertEqual(
                len(harvestscan.scan(root, "HEAD", source=harvestscan.INDEX)), 1)

    def test_only_tracked_files_count_as_survivors(self):
        """An untracked scratch file is not a record. Letting one count would
        be a guard passing on content nobody is committing."""
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            (root / "docs" / "ROADMAP.md").write_text(item(ITEM))
            g("add", "-A")
            g("commit", "-qm", "start")
            (root / "docs" / "ROADMAP.md").write_text("# empty\n")
            g("add", "docs/ROADMAP.md")
            (root / "docs" / "sessions" / "scratch.md").write_text(ITEM)
            self.assertEqual(
                len(harvestscan.scan(root, "HEAD",
                                     source=harvestscan.INDEX)), 1)

    def test_net_line_loss_counts_removals_minus_additions(self):
        """HV1's scope is NET loss, not delete-only: the incident this guard
        exists for was +48/-184, and a delete-only scope would have missed it.
        The sign convention is what that turns on."""
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            (root / "docs" / "ROADMAP.md").write_text("x\n" * 100)
            g("add", "-A")
            g("commit", "-qm", "start")
            (root / "docs" / "ROADMAP.md").write_text("y\n" * 20)
            g("add", "-A")
            loss = harvestscan.net_line_loss(
                root, harvestscan.GATE_RECORDS, "HEAD", harvestscan.INDEX)
            self.assertEqual(loss, 80)
            # ...and a commit that GROWS the roadmap has negative loss, so it
            # can never pass the gate however large it is.
            (root / "docs" / "ROADMAP.md").write_text("z\n" * 500)
            g("add", "-A")
            self.assertLess(harvestscan.net_line_loss(
                root, harvestscan.GATE_RECORDS, "HEAD", harvestscan.INDEX), 0)


class InvocationTest(unittest.TestCase):
    def _run(self, *args):
        return subprocess.run(
            [sys.executable, str(TOOLS_DIR / "harvestscan.py"), *args],
            capture_output=True, text=True)

    def test_selftest_passes(self):
        self.assertEqual(self._run("--selftest").returncode, 0)

    def test_it_never_fails_a_build(self):
        """Advisory by construction, and now that it is IN the registry this is
        the contract it went in under (HV1: warn-only, never blocking)."""
        with tempfile.TemporaryDirectory() as td:
            r = self._run("--root", td, ".")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_the_bulk_gate_says_when_it_is_out_of_scope(self):
        """A guard that silently does nothing is indistinguishable from one
        that ran and found nothing. It says which."""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            subprocess.run(["git", "-C", str(root), "init", "-q", "-b", "main"],
                           check=True, capture_output=True)
            r = self._run("--root", str(root), "--staged",
                          "--only-bulk-deletes")
            self.assertEqual(r.returncode, 0)
            self.assertIn("not in scope", r.stdout)

    def test_a_missing_root_is_an_error_not_a_silent_pass(self):
        self.assertEqual(self._run("--root", "/no/such/dir").returncode, 2)

    def test_a_dash_led_revision_is_refused_not_passed_to_git(self):
        """HP5 (160/400, CWE-88): `--against=--output=<path>` used to reach
        `git diff` as an option, write the file and read as out of scope."""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            subprocess.run(["git", "-C", str(root), "init", "-q", "-b", "main"],
                           check=True, capture_output=True)
            out = root / "written"
            r = self._run("--root", str(root), "--staged",
                          "--only-bulk-deletes", f"--against=--output={out}")
            self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
            self.assertFalse(out.exists())


class CoverageLineTest(GitBackedTest):
    """115/130 - the clean line is followed by what the scan read, and a run
    over no record files says so while still exiting 0."""

    def _run(self, *args):
        return subprocess.run(
            [sys.executable, str(TOOLS_DIR / "harvestscan.py"), *args],
            capture_output=True, text=True)

    def test_clean_run_counts_record_files_and_items(self):
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            (root / "docs" / "ROADMAP.md").write_text(item(ITEM))
            (root / "docs" / "ROADMAP-DONE.md").write_text("# done\n")
            g("add", "-A")
            g("commit", "-qm", "start")
            r = self._run("--root", str(root))
            self.assertEqual(0, r.returncode, r.stdout + r.stderr)
            self.assertIn("harvestscan clean", r.stdout)
            self.assertIn("coverage: 2 file(s) opened \u00b7 1 item(s) checked",
                          r.stdout)
            self.assertNotIn("scanned nothing", r.stdout)

    def test_the_findings_path_prints_it_too_and_still_exits_0(self):
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            sec = root / "docs" / "roadmap" / "10-track-a"
            sec.mkdir(parents=True)
            (sec / "10-item.md").write_text(item(ITEM))
            g("add", "-A")
            g("commit", "-qm", "start")
            (sec / "10-item.md").unlink()
            r = self._run("--root", str(root))
            self.assertEqual(0, r.returncode, r.stdout + r.stderr)
            self.assertIn("1 removed item(s) with no surviving copy", r.stdout)
            self.assertIn("ADVISORY ONLY", r.stdout)
            self.assertRegex(
                r.stdout,
                r"  coverage: \d+ file\(s\) opened \u00b7 \d+ item\(s\) checked")

    def test_run_over_no_records_says_scanned_nothing_and_still_exits_0(self):
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            (root / "docs" / "other.md").write_text("# not a record\n")
            g("add", "-A")
            g("commit", "-qm", "start")
            r = self._run("--root", str(root))
            self.assertEqual(0, r.returncode, r.stdout + r.stderr)
            self.assertIn("coverage: 0 file(s) opened \u00b7 0 item(s) checked",
                          r.stdout)
            self.assertIn("scanned nothing", r.stdout)


class SplitBoardTest(GitBackedTest):
    """ADR 2026-08-15: the board is one file per item under docs/roadmap/.
    The removal the guard exists for is now a FILE deletion, and a watched
    directory must expand to its files at the OLD revision — enumerating the
    new side would silently skip exactly the deleted file."""

    def test_a_deleted_item_file_with_no_survivor_is_reported(self):
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            sec = root / "docs" / "roadmap" / "10-track-a"
            sec.mkdir(parents=True)
            (sec / "10-item.md").write_text(item(ITEM))
            g("add", "-A")
            g("commit", "-qm", "start")
            (sec / "10-item.md").unlink()
            findings = harvestscan.scan(root, "HEAD")
            self.assertEqual(len(findings), 1, findings)
            self.assertEqual(findings[0]["file"],
                             "docs/roadmap/10-track-a/10-item.md")

    def test_an_item_moved_between_item_files_survives(self):
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            sec = root / "docs" / "roadmap" / "10-track-a"
            sec.mkdir(parents=True)
            (sec / "10-item.md").write_text(item(ITEM))
            g("add", "-A")
            g("commit", "-qm", "start")
            (sec / "10-item.md").unlink()
            (sec / "20-rehomed.md").write_text(item(ITEM))
            g("add", str(sec / "20-rehomed.md"))  # tracked-only survivor rule
            self.assertEqual(harvestscan.scan(root, "HEAD"), [])

    def test_section_readme_prose_is_not_a_survivor_for_board_items(self):
        """The watched-store paragraph exclusion must reach the directory's
        files: an item 'surviving' in narrative prose beside it is the false
        negative the paragraphs() docstring warns about."""
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            sec = root / "docs" / "roadmap" / "10-track-a"
            sec.mkdir(parents=True)
            (sec / "10-item.md").write_text(item(ITEM))
            g("add", "-A")
            g("commit", "-qm", "start")
            (sec / "10-item.md").unlink()
            (sec / "README.md").write_text(f"# Track A\n\n{ITEM}\n")
            findings = harvestscan.scan(root, "HEAD")
            self.assertEqual(len(findings), 1,
                             "prose narration must not count as survival")

    def test_the_survivor_index_is_built_once_per_scan_not_per_file(self):
        """HP1 (160/400): `scan()` calls `vanished()` once per watched file,
        and on the split board that is one call per item file. The index was
        built inside each call, so a board of a few hundred item files rebuilt
        it a few hundred times and the bounded pass ran slower than the
        quadratic one it replaced. Counted, not timed, so the test reads the
        same on any machine."""
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            sec = root / "docs" / "roadmap" / "10-track-a"
            sec.mkdir(parents=True)
            files = 120
            for i in range(files):
                (sec / f"{i:03d}-item.md").write_text(
                    item(f"{ITEM} Variant number {i} of the item."))
            g("add", "-A")
            g("commit", "-qm", "start")
            for i in range(0, files, 2):
                (sec / f"{i:03d}-item.md").unlink()
            real = harvestscan._build_survivor_index
            builds = []
            harvestscan._build_survivor_index = (
                lambda alive: builds.append(1) or real(alive))
            try:
                cov: dict = {}
                harvestscan.scan(root, "HEAD", cov=cov)
            finally:
                harvestscan._build_survivor_index = real
            self.assertGreaterEqual(cov.get("files", 0), files,
                                    "every item file was read")
            self.assertEqual(1, len(builds), "one index build per scan")


class RemovedSectionsIncident(GitBackedTest):
    """The 2026-07-25 incident (commit dd7fcb74, HV1's motivating case,
    `docs/reviews/2026-07-29-1306-b4-harvestscan-cold.md`), replayed with
    synthetic items: a session removed a large block of roadmap sections it
    had called duplicates without diffing a body, added a smaller block in the
    same commit, and one removed item was a genuine loss. Net line loss, not
    delete-only, is what puts it in scope, so the replay keeps the shape: the
    removals outnumber the additions by far, and the additions are not
    survivors. Fails if the guard stops reporting the one lost item, or stops
    counting the commit as in scope."""

    @staticmethod
    def _block(seed: int, title: str, lines: int = 20) -> str:
        rng = random.Random(seed)
        def words(n):
            return " ".join(
                "".join(rng.choice("bdfgklmprstvz") + rng.choice("aeiou")
                        for _ in range(3)) for _ in range(n))
        out = [f"- [x] **{title}.** {words(10)}"]
        out += [f"      {words(8)}" for _ in range(lines - 1)]
        return "\n".join(out) + "\n"

    def test_the_one_lost_item_is_reported_and_the_commit_is_in_scope(self):
        kept = [self._block(i, f"Kept {i}") for i in range(8)]
        lost = self._block(99, "Lost for good")
        old = ("# Roadmap\n\n## Alpha\n\n" + "".join(kept)
               + "\n## Alpha again\n\n" + "".join(kept) + lost)
        new = ("# Roadmap\n\n## Alpha\n\n" + "".join(kept) + "\n## New\n\n"
               + "".join(self._block(200 + i, f"New {i}", 12)
                         for i in range(4)))
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            (root / "docs" / "ROADMAP.md").write_text(old)
            g("add", "-A")
            g("commit", "-qm", "start")
            (root / "docs" / "ROADMAP.md").write_text(new)
            g("add", "docs/ROADMAP.md")
            loss = harvestscan.net_line_loss(
                root, harvestscan.GATE_RECORDS, "HEAD", harvestscan.INDEX)
            self.assertGreaterEqual(loss, harvestscan.NET_BULK_DELETE_LINES)
            findings = harvestscan.scan(
                root, "HEAD", source=harvestscan.INDEX)
            self.assertEqual(1, len(findings), findings)
            self.assertIn("Lost for good", findings[0]["excerpt"])


class QuotedPathTest(GitBackedTest):
    """115/260 — `git ls-files` and `git ls-tree` C-quote a path holding a
    non-ASCII byte, tab, double quote or backslash when they write lines. The
    quoted spelling neither ends in `.md` (it ends in a quote mark) nor names
    a file `git show` can read, so an item file spelt that way was invisible
    to the guard. `-z` hands over the raw path, on all three planes."""

    NAMES = ["café.md", 'say "hi".md', "tab\tname.md", "back\\slash.md"]

    def test_every_plane_lists_the_raw_path(self):
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            sec = root / "docs" / "roadmap" / "10-track-a"
            sec.mkdir(parents=True)
            for name in self.NAMES:
                (sec / name).write_text(item(ITEM))
            g("add", "-A")
            g("commit", "-qm", "start")
            want = sorted(f"docs/roadmap/10-track-a/{n}" for n in self.NAMES)
            store = "docs/roadmap"
            for plane in (harvestscan.WORKTREE, harvestscan.INDEX, "HEAD"):
                with self.subTest(plane=plane):
                    self.assertEqual(
                        want, sorted(harvestscan.list_markdown(root, store, plane)))

    def test_a_deleted_quoted_item_file_is_reported_under_its_real_name(self):
        with tempfile.TemporaryDirectory() as td:
            root, g = self._repo(td)
            sec = root / "docs" / "roadmap" / "10-track-a"
            sec.mkdir(parents=True)
            (sec / 'café "x".md').write_text(item(ITEM))
            g("add", "-A")
            g("commit", "-qm", "start")
            (sec / 'café "x".md').unlink()
            findings = harvestscan.scan(root, "HEAD")
            self.assertEqual(len(findings), 1, findings)
            self.assertEqual(findings[0]["file"],
                             'docs/roadmap/10-track-a/café "x".md')


class BoundedTime(unittest.TestCase):
    """020/400 — `vanished()`'s share of the "every guard runs bounded"
    ruling (`020/370` extended to the whole guard layer by `020/380`), on
    TIME rather than memory: the pre-fix similarity pass compared every
    candidate against every survivor, O(items x survivors) in ITEM COUNT.
    Measured on a synthetic git repo before this fix: 500 items ~21s; 5,000
    items did not finish inside a 120s ceiling (the board item's own
    numbers). Reproduced here directly against the pure `vanished()`
    function — no git, no subprocess, same shape as
    `test_spellscan.py::PathUrlStripIsLinearTime` — because `vanished()`
    doesn't need a real repo to show the O(n^2) signature or its absence.

    Content is synthetic but shaped like real prose: a long-tail vocabulary
    (`_VOCAB` sampled with a Zipfian skew; the session-scratch bench that
    measured the real fix is not in the tree) means every candidate finds no
    survivor above `SURVIVAL_SIMILARITY` (1,200 of 1,200 and 3,000 of 3,000,
    measured), forcing the pre-fix code's full inner scan every time — the
    guard's actual hard case, since a real `vanished()` call is checking
    exactly the items a bulk edit removed with no surviving copy.

    The seconds below are fitted to one machine (HP2, 160/400), so
    `test_comparisons_are_a_small_share_of_all_pairs` pins the class itself:
    it counts the containment checks, which no machine changes.

    GROUNDING FOR THE CEILINGS: measured while building this fix, on this
    same synthetic generator, calling the OLD (pre-020/400) unbucketed
    `similarity()`-against-every-survivor loop directly: 1,200 items took
    ~13.5s, 3,000 items took ~50s (quadratic scaling, matching the board
    item's own 500-vs-5,000 measurement). The fixed `vanished()` measured on
    the SAME inputs: ~0.9s and ~3.5s. The ceilings below sit roughly 6-10x
    over the FIXED code's measured time — generous headroom for a slow CI
    box — while staying far under the OLD code's measured time, so a
    reversion back to the unbucketed scan fails these tests instead of
    passing slowly."""

    _VOCAB = [f"w{idx:04d}" for idx in range(3000)]
    _WEIGHTS = [1.0 / (i + 1) for i in range(len(_VOCAB))]

    @classmethod
    def _body(cls, rnd: random.Random, n_words: int = 30) -> str:
        return " ".join(rnd.choices(cls._VOCAB, weights=cls._WEIGHTS,
                                    k=n_words))

    @classmethod
    def _old_text(cls, n: int, seed: int) -> str:
        rnd = random.Random(seed)
        return "".join(f"- [ ] {cls._body(rnd)}\n" for _ in range(n))

    @classmethod
    def _alive(cls, n: int, seed: int) -> list[list[str]]:
        rnd = random.Random(seed)
        return [harvestscan.normalise(cls._body(rnd)) for _ in range(n)]

    def _timed_vanished(self, n: int) -> float:
        old_text = self._old_text(n, seed=1)
        alive = self._alive(n, seed=2)
        t0 = time.monotonic()
        gone = harvestscan.vanished(old_text, alive)
        dt = time.monotonic() - t0
        # Every candidate was built from the same distribution as the
        # survivors but from an independent seed, so this corpus's own
        # "genuinely vanished" rate is itself a sanity check the generator
        # is doing what its docstring claims (mostly no match, not a
        # degenerate all-match corpus that would let ANY implementation
        # exit early via short-circuiting).
        self.assertGreater(len(gone), n // 4,
                           "the synthetic corpus is matching too often to "
                           "exercise the guard's actual hard case")
        return dt

    def test_comparisons_are_a_small_share_of_all_pairs(self):
        """Machine-independent: the bucketed pass checks about 9% of the
        candidate x survivor pairs on this corpus (126,915 of 1,440,000 at
        1,200). The quadratic pass checks all of them. 25% leaves room for
        a generator change while still failing a reversion."""
        n = 1200
        old_text, alive = self._old_text(n, seed=1), self._alive(n, seed=2)
        calls = []
        real = harvestscan.containment
        with mock.patch.object(harvestscan, "containment",
                               lambda a, b: calls.append(1) or real(a, b)):
            harvestscan.vanished(old_text, alive)
        self.assertLess(len(calls), 0.25 * n * n,
                        f"{len(calls)} comparisons for {n} x {n} pairs")

    def test_1200_items_finishes_well_under_the_old_algorithms_time(self):
        dt = self._timed_vanished(1200)
        self.assertLess(
            dt, 6.0,
            f"vanished() took {dt:.2f}s for 1,200 items — the pre-020/400 "
            "unbucketed similarity pass measured ~13.5s on this same input; "
            "6s is generous headroom over the fix's own ~0.9s but still far "
            "under that, so this fails if the quadratic scan is back.")

    def test_3000_items_finishes_well_under_the_old_algorithms_time(self):
        dt = self._timed_vanished(3000)
        self.assertLess(
            dt, 15.0,
            f"vanished() took {dt:.2f}s for 3,000 items — the pre-020/400 "
            "unbucketed similarity pass measured ~50s on this same input; "
            "15s is generous headroom over the fix's own ~3.5s but still "
            "far under that, so this fails if the quadratic scan is back.")


if __name__ == "__main__":
    unittest.main()
