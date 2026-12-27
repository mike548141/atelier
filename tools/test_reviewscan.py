"""Tests for reviewscan — the decision-record review-line lint.

The tool's job: a post-boundary decision record without a review line is a
finding; frozen (pre-boundary) and retired-scheme records are never touched.
The tests bite-prove both legs and the boundary edges.
"""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import reviewscan
import memprobe
from test_support_verdict import ThreeStateVerdict

TOOLS = Path(__file__).resolve().parent


def make_tree(td: Path) -> Path:
    d = td / "docs" / "decisions"
    d.mkdir(parents=True)
    return d


class ScopeTest(unittest.TestCase):
    def test_post_boundary_dated_records_are_in_scope(self):
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / "2026-07-22-1200-a.md").write_text("x")
            (d / "2026-08-01-b.md").write_text("x")  # no HHMM — still a record
            names = [r.name for r in reviewscan.find_records([Path(s)])]
            self.assertEqual(names, ["2026-07-22-1200-a.md", "2026-08-01-b.md"])

    def test_pre_boundary_and_retired_scheme_and_readme_are_skipped(self):
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / "2026-07-20-2359-frozen.md").write_text("x")
            (d / "0007-ssh-commit-signing.md").write_text("x")
            (d / "README.md").write_text("x")
            (d / "template.md").write_text("x")
            self.assertEqual(reviewscan.find_records([Path(s)]), [])

    def test_boundary_day_itself_is_in_scope(self):
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / f"{reviewscan.BOUNDARY}-0001-first.md").write_text("x")
            self.assertEqual(len(reviewscan.find_records([Path(s)])), 1)

    def test_templates_tree_is_skipped(self):
        with tempfile.TemporaryDirectory() as s:
            t = Path(s) / "build" / "templates" / "docs" / "decisions"
            t.mkdir(parents=True)
            (t / "2026-07-22-1200-example.md").write_text("x")
            self.assertEqual(reviewscan.find_records([Path(s)]), [])

    def test_a_nested_linked_worktree_is_not_read(self):
        """LW1 (160/410): another session's checkout, its uncommitted draft
        included, is not this tree's content and cannot block its commit."""
        with tempfile.TemporaryDirectory() as s:
            root = Path(s)
            wt = root / ".claude" / "worktrees" / "wt"
            for base in (root, wt):
                (base / "docs" / "reviews").mkdir(parents=True)
                (base / "docs" / "reviews" / "brief.md").write_text("x")
                (make_tree(base) / "2026-07-22-1200-a.md").write_text("x")
                (base / "docs" / "decisions" / "0007-x.md").write_text("x")
            self.assertEqual(4, len(reviewscan.find_briefs([root])
                                    + reviewscan.find_records([root])))
            (wt / ".git").write_text("gitdir: /elsewhere/.git/worktrees/wt\n")
            self.assertEqual([root / "docs/reviews/brief.md"],
                             reviewscan.find_briefs([root]))
            self.assertEqual([root / "docs/decisions/2026-07-22-1200-a.md"],
                             reviewscan.find_records([root]))
            self.assertEqual(1, reviewscan.count_unread_numbered([root]))

    def test_decisions_dir_passed_directly_is_scanned(self):
        # RS1: the natural hand-run — the decisions dir itself as the path
        # arg must scan its records, never silently match nothing and green.
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / "2026-07-22-1200-a.md").write_text("x")
            self.assertEqual(len(reviewscan.find_records([d])), 1)

    def test_record_file_passed_directly_is_scanned(self):
        # RS1, second leg: a single record file as the path arg.
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            f = d / "2026-07-22-1200-a.md"
            f.write_text("x")
            self.assertEqual(reviewscan.find_records([f]), [f])
            # A pre-boundary file named directly stays out of scope (frozen).
            g = d / "2026-07-19-1200-frozen.md"
            g.write_text("x")
            self.assertEqual(reviewscan.find_records([g]), [])

    def test_overlapping_bases_do_not_duplicate(self):
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / "2026-07-22-1200-a.md").write_text("x")
            self.assertEqual(len(reviewscan.find_records([Path(s), d])), 1)


class LineTest(unittest.TestCase):
    def check(self, body: str) -> bool:
        with tempfile.TemporaryDirectory() as s:
            f = Path(s) / "r.md"
            f.write_text(body)
            return reviewscan.scan_record(f)

    def test_typographies_that_count(self):
        for line in ("**Review**: queued — docs/reviews/x.md",
                     "review: not warranted — records-only edit",
                     "- Review: queued",
                     "> **review**: not warranted — trivial",
                     "REVIEW: queued — docs/reviews/x.md"):  # RS4: caps count
            self.assertTrue(self.check(f"# t\n{line}\n"), line)

    def test_absence_and_lookalikes_fail(self):
        for body in ("# t\nno field at all\n",
                     "# t\nthe review of this work was thorough\n",
                     "# t\nPreview: something\n"):
            self.assertFalse(self.check(body), body)

    def test_empty_value_fails(self):
        # RS3: the field with nothing after the colon is a blank in the
        # field's clothes — presence means presence of a JUDGEMENT.
        for body in ("# t\n**Review**:\n", "# t\nreview:   \n"):
            self.assertFalse(self.check(body), body)

    def test_fenced_review_does_not_count(self):
        # RS2: a record QUOTING the convention in a code fence has not
        # stated its own judgement.
        self.assertFalse(self.check(
            "# t\n```\nreview: not warranted — a quoted example\n```\n"))
        # …but a real field outside the fence still counts.
        self.assertTrue(self.check(
            "# t\n```\nreview: quoted\n```\n**Review**: not warranted — t\n"))

    def test_allow_marker_exempts(self):
        self.assertTrue(self.check(
            "# t\n<!-- reviewscan:allow: a stated exception -->\n"))


class ExitCodeTest(unittest.TestCase):
    def run_tool(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(TOOLS / "reviewscan.py"), *args],
            capture_output=True, text=True)

    def test_red_green_and_usage(self):
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            bad = d / "2026-07-22-1200-bad.md"
            bad.write_text("# no line\n")
            r = self.run_tool("--root", s, s)
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn("2026-07-22-1200-bad.md", r.stdout)
            bad.write_text("# ok\n**Review**: not warranted — test\n")
            r = self.run_tool("--root", s, s)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        r = self.run_tool("--root", "/nonexistent-reviewscan-test")
        self.assertEqual(r.returncode, 2)

    def test_selftest_passes(self):
        r = self.run_tool("--selftest")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_misplaced_deferral_reds_the_exit_code(self):
        """The check has to BLOCK, not just print — it is a floor scanner."""
        with tempfile.TemporaryDirectory() as s:
            r = make_reviews(Path(s))
            (r / "2026-07-29-1200-leaky.md").write_text(
                "# Brief\n\n## Deferred — seeded questions\n\nQ1\n")
            res = self.run_tool("--root", s, s)
            self.assertEqual(res.returncode, 1, res.stdout + res.stderr)
            self.assertIn("2026-07-29-1200-leaky.md", res.stdout)
            self.assertIn(".deferred.md", res.stdout)


def make_reviews(td: Path) -> Path:
    d = td / "docs" / "reviews"
    d.mkdir(parents=True)
    return d


class DeferralScopeTest(unittest.TestCase):
    """Check 2's scope: which files are briefs at all."""

    def test_readme_and_deferred_siblings_are_not_briefs(self):
        """The sibling file is the REMEDY — linting it would forbid the fix."""
        with tempfile.TemporaryDirectory() as s:
            d = make_reviews(Path(s))
            (d / "2026-07-29-1200-a.md").write_text("# Brief\n")
            (d / "2026-07-29-1200-a.deferred.md").write_text(
                "## Deferred — seeded questions\n\nQ1\n")
            (d / "README.md").write_text("## Deferred — index\n")
            names = [b.name for b in reviewscan.find_briefs([Path(s)])]
            self.assertEqual(names, ["2026-07-29-1200-a.md"])

    def test_templates_tree_is_skipped(self):
        with tempfile.TemporaryDirectory() as s:
            d = Path(s) / "docs" / "build" / "templates" / "docs" / "reviews"
            d.mkdir(parents=True)
            (d / "2026-07-29-1200-example.md").write_text(
                "## Deferred — a shipped EXAMPLE, not a live brief\n")
            self.assertEqual(reviewscan.find_briefs([Path(s)]), [])

    def test_brief_and_dir_passed_directly_are_scanned(self):
        with tempfile.TemporaryDirectory() as s:
            d = make_reviews(Path(s))
            b = d / "2026-07-29-1200-a.md"
            b.write_text("# Brief\n")
            self.assertEqual(reviewscan.find_briefs([b]), [b])
            self.assertEqual(reviewscan.find_briefs([d]), [b])


class DeferralPlacementTest(unittest.TestCase):
    """Check 2's judgement: a deferred SECTION with no verdict beneath it."""

    def brief(self, body: str) -> bool:
        with tempfile.TemporaryDirectory() as s:
            d = make_reviews(Path(s))
            p = d / "2026-07-29-1200-x.md"
            p.write_text(body)
            return reviewscan.scan_brief(p)

    def test_deferred_section_with_no_verdict_fails(self):
        self.assertFalse(self.brief("# B\n\n## Deferred — seeded\n\nQ1\n"))

    def test_synonym_headings_also_red(self):
        """DF1 (2026-08-02 cold pass): the first cut was prefix-anchored, so
        the authors this net exists to catch — the ones not on the canonical
        vocabulary — escaped it."""
        for heading in ("## Seeded questions — open after findings",
                        "## Author's deferred questions",
                        "### Questions seeded by the author"):
            with self.subTest(heading=heading):
                self.assertFalse(self.brief(f"# B\n\n{heading}\n\nQ1\n"))

    def test_deferred_section_below_a_verdict_passes(self):
        """A finished record whose deferral was folded back in (rule 1) —
        the at-rest shape: verdict first, folded deferral beneath it."""
        self.assertTrue(
            self.brief("# B\n\n## Verdict — PASS\n\n## Deferred\n"))

    def test_order_blindness_is_deliberate(self):
        """Deferred above the verdict also passes: once ANY verdict exists,
        the exposure window is over, so order carries no signal (DF2)."""
        self.assertTrue(
            self.brief("# B\n\n## Deferred\n\n## Verdict — PASS\n"))

    def test_dual_word_heading_counts_as_verdict(self):
        """'## Verdict — deferred folded in' is a verdict heading."""
        self.assertTrue(
            self.brief("# B\n\n## Verdict — deferred folded in\n\nx\n"))

    def test_verdict_spellings_the_corpus_actually_uses(self):
        for heading in ("## Verdict", "# Verdict — PASS-WITH-FINDINGS",
                        "## Cold verdict (Fable, 2026-07-26)"):
            with self.subTest(heading=heading):
                self.assertTrue(
                    self.brief(f"# B\n\n## Deferred\n\n{heading}\n\nx\n"))

    def test_prose_about_deferral_is_not_a_section(self):
        """A brief DECLARING what it saw early must not be punished for it."""
        self.assertTrue(self.brief(
            "# B\n\n- **Deferral exposure** — named, not denied: the taker\n"
            "  opened the shared intent record before this brief.\n"))

    def test_fenced_heading_is_an_example_not_a_section(self):
        self.assertTrue(self.brief(
            "# B\n\nThe shape to avoid:\n\n```\n## Deferred — seeded\n```\n"))

    def test_scoped_allow_marker_exempts(self):
        self.assertTrue(self.brief(
            "# B\n\n<!-- reviewscan:allow:deferral: historic record -->\n"
            "## Deferred — seeded\n"))

    def test_unscoped_marker_does_not_waive_the_deferral_check(self):
        """DF3: a marker placed for a review-line reason must not silently
        waive this check too — the waivers stay separable."""
        self.assertFalse(self.brief(
            "# B\n\n<!-- reviewscan:allow: review-line reason -->\n"
            "## Deferred — seeded\n"))

    # 160/480 AM1: check 2 reads its marker through the shared grammar, like
    # every other site. It used to test a raw substring, so none of these
    # exempted for the right reason: a marker with no reason, a mention in a
    # code span, and a marker whose reason is missing all passed the brief.
    def test_a_deferral_marker_with_no_reason_does_not_exempt(self):
        for marker in ("<!-- reviewscan:allow:deferral: -->",
                       "<!-- reviewscan:allow:deferral:-->",
                       "reviewscan:allow:deferral:"):
            with self.subTest(marker=marker):
                self.assertFalse(self.brief(f"# B\n\n{marker}\n## Deferred — seeded\n"))

    def test_a_deferral_marker_in_a_code_span_is_a_mention(self):
        self.assertFalse(self.brief(
            "# B\n\nThe escape is `reviewscan:allow:deferral: <reason>`.\n"
            "## Deferred — seeded\n"))

    def test_a_deferral_marker_with_a_reason_still_exempts(self):
        self.assertTrue(self.brief(
            "# B\n\n<!-- reviewscan:allow:deferral: historic record -->\n"
            "## Deferred — seeded\n"))
        self.assertTrue(self.brief(
            '# B\n\n<!-- reviewscan:allow:deferral: "seeded" is a quote -->\n'
            "## Deferred — seeded\n"))

    def test_a_deferral_scoped_marker_does_not_waive_check_one(self):
        # AM4: the single-kind guard now says what its scope means. A marker
        # written for the deferral check must not also excuse a record that
        # states no review judgement.
        with tempfile.TemporaryDirectory() as s:
            f = Path(s) / "r.md"
            f.write_text("# t\n<!-- reviewscan:allow:deferral: other check -->\n")
            self.assertFalse(reviewscan.scan_record(f))
            f.write_text("# t\n<!-- reviewscan:allow: whole record -->\n")
            self.assertTrue(reviewscan.scan_record(f))
            f.write_text("# t\n<!-- reviewscan:allow:review-line: named -->\n")
            self.assertTrue(reviewscan.scan_record(f))

    def test_brief_with_no_deferred_material_passes(self):
        self.assertTrue(self.brief("# B\n\n## Scope\n\nfour lenses\n"))


class Allowances(unittest.TestCase):
    """GUARDS.md rule (c) — a marker with no reason is a mention."""

    def test_bare_marker_without_reason_is_not_an_allowance(self):
        self.assertIsNone(reviewscan.parse_allow("x reviewscan:allow"))
        self.assertIsNone(reviewscan.parse_allow("x reviewscan:allow:"))

    def test_marker_with_reason_allows(self):
        self.assertEqual("", reviewscan.parse_allow("x reviewscan:allow: a reason"))

    def test_deferral_scope_is_parsed_as_its_own_kind(self):
        self.assertEqual("deferral",
                         reviewscan.parse_allow("x reviewscan:allow:deferral: grounds"))


class NotInScopeTest(unittest.TestCase):
    """320/770: a scan that matched no decision record must not print "clean"."""

    def run_tool(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(TOOLS / "reviewscan.py"), *args],
            capture_output=True, text=True)

    def test_numbered_records_only_is_not_in_scope_and_counted(self):
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / "0001-foo.md").write_text("# no review line\n")
            (d / "0002-bar.md").write_text("# no review line\n")
            (d / "README.md").write_text("# index\n")
            r = self.run_tool("--root", s, s)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)  # unchanged
            # DE3 (160/1270): there was something to check, so this is the
            # alarm and not "not in scope".
            self.assertIn("⚠️ reviewscan read none of 2 decision record(s)", r.stdout)
            self.assertNotIn("not in scope", r.stdout)
            self.assertNotIn("clean", r.stdout)
            self.assertIn("scanned nothing", r.stdout)

    def test_empty_decisions_dir_is_not_in_scope_with_no_numbered_note(self):
        with tempfile.TemporaryDirectory() as s:
            make_tree(Path(s))
            r = self.run_tool("--root", s, s)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("not in scope", r.stdout)
            self.assertNotIn("numbered", r.stdout)

    def test_a_pre_boundary_dated_record_alone_is_still_not_in_scope(self):
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / "2026-07-20-2359-frozen.md").write_text("x")
            r = self.run_tool("--root", s, s)
            self.assertIn("not in scope", r.stdout)

    def test_one_in_scope_record_keeps_the_clean_wording(self):
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / "0001-foo.md").write_text("x")
            (d / "2026-07-22-1200-ok.md").write_text(
                "# ok\n**Review**: not warranted — test\n")
            r = self.run_tool("--root", s, s)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("clean", r.stdout)
            self.assertNotIn("not in scope", r.stdout)
            self.assertIn("not read: 1 numbered", r.stdout)

    def test_the_staged_plane_counts_numbered_records_too(self):
        # DE4 (160/1270): it reported a known zero over a staged numbered record.
        import json
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / "0001-foo.md").write_text("x")
            for a in (["init", "-q"], ["add", "-A"]):
                subprocess.run(["git", "-C", s, *a], check=True, capture_output=True)
            out = subprocess.run(
                [sys.executable, str(TOOLS / "reviewscan.py"), "--staged", "--json"],
                capture_output=True, text=True, cwd=s)
            doc = json.loads(out.stdout)
            self.assertEqual(1, doc["unread_numbered_records"], out.stderr)
            self.assertTrue(doc["coverage"]["in_scope"])

    def test_one_named_file_counts_itself_and_not_its_folder(self):
        # DE8 (160/1270).
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            for n in ("0001-a.md", "0002-b.md", "2026-07-22-1200-c.md"):
                (d / n).write_text("x")
            self.assertEqual(1, reviewscan.count_unread_numbered([d / "0001-a.md"]))
            self.assertEqual(0, reviewscan.count_unread_numbered(
                [d / "2026-07-22-1200-c.md"]))

    def test_coverage_line_counts_what_was_opened_and_warns_on_nothing(self):
        """115/130: the not-in-scope wording stays, and the run also says how
        many files it opened, and says there was nothing in scope when there
        were none (GUARDS.md; DE3 of 160/1270)."""
        with tempfile.TemporaryDirectory() as s:
            make_tree(Path(s))
            r = self.run_tool("--root", s, s)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("coverage: 0 file(s) opened \u00b7 0 check(s) run",
                          r.stdout)
            self.assertIn("not in scope here", r.stdout)
            self.assertNotIn("scanned nothing", r.stdout)
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / "2026-07-22-1200-ok.md").write_text(
                "# ok\n**Review**: not warranted — test\n")
            r = self.run_tool("--root", s, s)
            self.assertIn("coverage: 1 file(s) opened \u00b7 1 check(s) run",
                          r.stdout)
            self.assertNotIn("scanned nothing", r.stdout)

    def test_a_failure_beside_numbered_records_still_reds(self):
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / "0001-foo.md").write_text("x")
            (d / "2026-07-22-1200-bad.md").write_text("# no line\n")
            r = self.run_tool("--root", s, s)
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)

    def test_json_carries_the_unread_count(self):
        import json
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / "0001-foo.md").write_text("x")
            r = self.run_tool("--root", s, "--json", s)
            self.assertEqual(json.loads(r.stdout)["unread_numbered_records"], 1)

    def test_count_ignores_dated_records_and_templates(self):
        with tempfile.TemporaryDirectory() as s:
            d = make_tree(Path(s))
            (d / "2026-07-22-1200-a.md").write_text("x")
            (d / "0001-foo.md").write_text("x")
            t = Path(s) / "build" / "templates" / "docs" / "decisions"
            t.mkdir(parents=True)
            (t / "0009-example.md").write_text("x")
            self.assertEqual(reviewscan.count_unread_numbered([Path(s)]), 1)


class BoundedMemory(unittest.TestCase):
    """020/380 — reviewscan's share of the "every guard runs in bounded
    memory" ruling (`020/370` extended to the whole guard layer). Mike's
    ruling, verbatim: "it should not matter how much it scans it should no
    have this affect". The testable form here: peak memory for reading ONE
    record/brief does not grow with that file's size.

    Runs the real CLI as a SUBPROCESS via `memprobe.run_and_measure` and
    reads its peak RSS back from the kernel — see `tools/memprobe.py`'s
    module docstring for why that is the number that matters (it is what
    actually thrashed the principal's machine in 020/370's incident;
    `tracemalloc` only sees Python-heap allocations)."""

    REVIEWSCAN = str(TOOLS / "reviewscan.py")
    PY = sys.executable

    @staticmethod
    def _build_many_lines(target_bytes: int, path: Path) -> None:
        with open(path, "w") as f:
            f.write("# Big\n\n")
            written = 0
            i = 0
            while written < target_bytes:
                line = f"filler content line {i} of the record body, no review marker here\n"
                f.write(line)
                written += len(line)
                i += 1
            f.write("**Review**: not warranted — fixture\n")

    def _run(self, root: Path) -> int:
        result = memprobe.run_and_measure(
            [self.PY, self.REVIEWSCAN, "--root", str(root), str(root)],
            timeout=90, rss_limit_bytes=900 * 1024 * 1024)
        self.assertFalse(result.timed_out, "scan did not finish in time")
        self.assertFalse(result.killed_over_limit,
                         "scan exceeded the 900 MB safety limit")
        return result.peak_rss_bytes

    def _peak_for(self, size_bytes: int) -> int:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        dd = tmp / "docs" / "decisions"
        dd.mkdir(parents=True)
        self._build_many_lines(size_bytes, dd / "2026-07-25-1200-big.md")
        return self._run(tmp)

    # Grounded in the FIX's design, not fitted to a measurement
    # (`ground-numeric-limits`): the one piece of per-file state the
    # streaming reader ever buffers is a single window of one physical
    # line, capped at `LINE_WINDOW_BYTES + LINE_WINDOW_OVERLAP` (~260 KiB —
    # see `reviewscan._iter_file_lines`). 8 MB is generous headroom over the
    # measured noise floor (well under 1 MB across trials on this box)
    # while staying far below the ~43 MB the pre-fix whole-file-read code
    # showed for the SAME 1 MiB -> 8 MiB size delta (measured while
    # building this fix, against the pre-020/380 `reviewscan.py`).
    GROWTH_BOUND_BYTES = 8 * 1024 * 1024

    def test_peak_memory_does_not_scale_with_input_size(self):
        small_peak = self._peak_for(1 * 1024 * 1024)
        large_peak = self._peak_for(8 * 1024 * 1024)
        growth = large_peak - small_peak
        self.assertLess(
            growth, self.GROWTH_BOUND_BYTES,
            f"peak RSS grew {growth / 1e6:.1f} MB for a 7 MB larger record "
            f"(small={small_peak / 1e6:.1f} MB, large={large_peak / 1e6:.1f} MB) "
            "— memory is scaling with input size again (020/380).")


GOOD_HEADER = ("# Cold pass\n\n**Pass type:** design\n"
               "**Status:** BRIEF ONLY, not run. Written\n"
               "2026-11-10 UTC by a brief-writer.\n"
               "**Board:** `docs/roadmap/320-x/440-y.md`\n\n## Why\n\nbody\n")
NEW_BRIEF = "2026-11-10-0900-x.md"


class BoardValuesTest(unittest.TestCase):
    """`board_values_of`: which item a review file's header says it belongs to.
    `pointerscan` reads a brief by this (BV1); the header check reads the same
    lines, so there is one reading of where the header ends."""

    def test_each_typography_gives_its_value(self):
        for line, want in (
                ("**Board:** `docs/roadmap/a/b.md`", "`docs/roadmap/a/b.md`"),
                ("**Board**: a/b.md", "a/b.md"), ("board: a/b.md", "a/b.md"),
                ("- board: `a/b.md`", "`a/b.md`"),
                ("> Board: none \u2014 a design only", "none \u2014 a design only")):
            with self.subTest(line=line):
                self.assertEqual(
                    reviewscan.board_values_of(f"# T\n{line}\n"), [want])

    def test_a_line_after_the_first_section_heading_is_not_the_header(self):
        self.assertEqual(reviewscan.board_values_of(
            "# T\n\n## Scope\n**Board:** late.md\n"), [])

    def test_a_line_past_the_header_limit_is_not_the_header(self):
        text = "# T\n" + "x\n" * reviewscan.HEADER_MAX_LINES + "**Board:** a.md\n"
        self.assertEqual(reviewscan.board_values_of(text), [])

    def test_a_file_with_no_board_line_gives_nothing(self):
        self.assertEqual(reviewscan.board_values_of("# T\n**Status:** x\n"), [])


class HeaderWarningTest(unittest.TestCase):
    """320/440 (warn only): a review file dated on or after HEADER_BOUNDARY
    carries a `board:` back-pointer and a `Status:` line with an ISO date. A
    missing one is a warning; it never changes the exit status."""

    def kinds(self, text):
        return reviewscan.header_warnings(
            (ln, True) for ln in text.split("\n"))

    def test_a_complete_header_has_nothing_to_say(self):
        self.assertEqual([], self.kinds(GOOD_HEADER))

    def test_the_typographies_that_count(self):
        for board in ("**Board:** docs/roadmap/a/b.md", "**Board**: a/b.md",
                      "board: a/b.md", "- board: `a/b.md`", "> Board: a/b.md",
                      "**Board:** none \u2014 a design only, no item",
                      "board: none - no item yet"):
            with self.subTest(board=board):
                self.assertEqual([], self.kinds(
                    f"# T\n**Status:** run 2026-11-10\n{board}\n"))

    def test_a_missing_or_empty_pointer_warns(self):
        for board in ("", "**Board:**", "board: none", "board: soon",
                      "board: none \u2014"):
            with self.subTest(board=board):
                self.assertEqual(["board"], self.kinds(
                    f"# T\n**Status:** run 2026-11-10\n{board}\n"))

    def test_a_status_without_a_date_or_without_a_line_warns(self):
        for status in ("**Status:** nothing has been built", "", "**Status:**"):
            with self.subTest(status=status):
                self.assertEqual(["status"], self.kinds(
                    f"# T\n{status}\n**Board:** a/b.md\n"))

    def test_a_wrapped_status_takes_its_date_from_the_next_line_only(self):
        self.assertEqual([], self.kinds(
            "# T\n**Status:** BRIEF ONLY.\nWritten 2026-11-10.\n**Board:** a.md\n"))
        # The date sits under the NEXT field, not the status.
        self.assertEqual(["status"], self.kinds(
            "# T\n**Status:** BRIEF ONLY.\n**Tier:** 2026-11-10\n**Board:** a.md\n"))

    def test_the_reader_is_even_about_wraps_plain_fields_and_fences(self):
        # VH4 (160/1310): (a) a wrapped board value, (b) a plain next field,
        # (c) a quoted example in a fence.
        self.assertEqual([], self.kinds(
            "# T\n**Board:**\n  docs/roadmap/a/b.md\n**Status:** 2026-11-10\n"))
        for plain in ("Tier: checked 2026-11-10", "- Tier: 2026-11-10"):
            with self.subTest(plain=plain):
                self.assertEqual(["status"], self.kinds(
                    f"# T\n**Status:** BRIEF ONLY.\n{plain}\n**Board:** a.md\n"))
        self.assertEqual(["board"], self.kinds(
            "# T\n```\n**Board:** a/b.md\n```\n**Status:** 2026-11-10\n"))
        self.assertEqual(["docs/x.md"], reviewscan.board_values_of(
            "# T\n**Board:**\ndocs/x.md\n"))

    def test_fields_below_the_first_section_heading_do_not_count(self):
        self.assertEqual(["board", "status"], self.kinds(
            "# T\n\n## Why\n**Status:** 2026-11-10\n**Board:** a.md\n"))

    def test_the_boundary_is_the_filename_day(self):
        self.assertFalse(reviewscan._header_in_scope("2026-11-09-2359-x.md"))
        self.assertTrue(reviewscan._header_in_scope("2026-11-10-0000-x.md"))
        self.assertTrue(reviewscan._header_in_scope("2026-11-10-x.md"))
        self.assertFalse(reviewscan._header_in_scope("README.md"))


class HeaderWarningRunTest(unittest.TestCase):
    """The warning on the disk plane: stanza, JSON, and an unchanged exit."""

    def run_tool(self, *args):
        return subprocess.run(
            [sys.executable, str(TOOLS / "reviewscan.py"), *args],
            capture_output=True, text=True)

    def test_a_bare_new_review_file_warns_and_exits_zero(self):
        with tempfile.TemporaryDirectory() as s:
            r = make_reviews(Path(s))
            (r / NEW_BRIEF).write_text("# Brief\n\nbody\n")
            res = self.run_tool("--root", s, s)
            self.assertEqual(0, res.returncode, res.stdout + res.stderr)
            self.assertIn("1 review file(s)", res.stdout)
            self.assertIn("warn only, not blocking", res.stdout)
            self.assertIn(f"docs/reviews/{NEW_BRIEF}", res.stdout)
            self.assertIn("board:", res.stdout)
            self.assertIn("Status:", res.stdout)

    def test_a_complete_one_and_a_frozen_one_print_nothing_new(self):
        with tempfile.TemporaryDirectory() as s:
            r = make_reviews(Path(s))
            (r / NEW_BRIEF).write_text(GOOD_HEADER)
            (r / "2026-11-09-2359-old.md").write_text("# Brief\n\nbody\n")
            res = self.run_tool("--root", s, s)
            self.assertEqual(0, res.returncode, res.stdout + res.stderr)
            self.assertNotIn("\u26a0", res.stdout)

    def test_the_warning_sits_beside_a_real_failure_and_does_not_soften_it(self):
        with tempfile.TemporaryDirectory() as s:
            r = make_reviews(Path(s))
            (r / NEW_BRIEF).write_text("# B\n\n## Deferred \u2014 seeded\n\nQ\n")
            res = self.run_tool("--root", s, s)
            self.assertEqual(1, res.returncode, res.stdout + res.stderr)
            self.assertIn("\u26a0", res.stdout)

    def test_json_carries_the_warnings_and_the_exit_is_unchanged(self):
        import json
        with tempfile.TemporaryDirectory() as s:
            r = make_reviews(Path(s))
            (r / NEW_BRIEF).write_text("# Brief\n")
            res = self.run_tool("--root", s, "--json", s)
            self.assertEqual(0, res.returncode, res.stdout + res.stderr)
            got = json.loads(res.stdout)["review_header_warnings"]
            self.assertEqual(
                [("docs/reviews/" + NEW_BRIEF, "board"),
                 ("docs/reviews/" + NEW_BRIEF, "status")],
                [(w["path"], w["missing"]) for w in got])

    def test_a_long_list_is_capped_in_the_stanza(self):
        with tempfile.TemporaryDirectory() as s:
            r = make_reviews(Path(s))
            for i in range(15):
                (r / f"2026-11-10-09{i:02d}-x.md").write_text("# B\n")
            res = self.run_tool("--root", s, s)
            self.assertEqual(0, res.returncode)
            self.assertIn("15 review file(s)", res.stdout)
            self.assertIn("and 10 more", res.stdout)


def _git(repo, *args):
    import os
    import subprocess
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True, text=True, check=True,
        env={**os.environ,
             "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",  # leakscan:allow: RFC-2606 fixture identity for a throwaway test repo
             "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"})  # leakscan:allow: RFC-2606 fixture identity for a throwaway test repo


class StagedPlaneBase(unittest.TestCase):
    """Shared plumbing for the 320/600 `--staged` tests: a throwaway git repo
    the test drives with real `git add`, entered by cwd as the hook does."""
    MOD = None

    def setUp(self):
        import os
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        _git(self.repo, "init", "-q")
        self._old_cwd = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, self._old_cwd)

    def _write(self, rel, text):
        p = self.repo / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _main(self, *args):
        import contextlib
        import io
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = self.MOD.main([*args])
        return rc, out.getvalue()

    def _run(self, *extra):
        return self._main("--staged", "--root", str(self.repo), *extra)

    def _add(self, *paths):
        _git(self.repo, "add", *paths)

    def _commit(self, *paths):
        _git(self.repo, "add", *paths)
        _git(self.repo, "commit", "-q", "-m", "c")


class StagedPlane(StagedPlaneBase):
    """320/600, slice 2: `--staged` judges the INDEX copy of each decision
    record and review brief the commit touches, whole. Both directions pinned,
    plus the case a line filter would get wrong: a deletion-only edit."""
    MOD = reviewscan
    REC = "docs/decisions/2026-08-01-1200-x.md"
    WITH = "# D\n\n**Review**: not warranted — records-only\n"
    WITHOUT = "# D\n\n**Status**: draft\n"

    def test_false_block_an_unstaged_bad_record_does_not_block(self):
        self._write("docs/a.md", "fine\n")
        self._commit("docs/a.md")
        self._write("docs/a.md", "fine, edited\n")
        self._add("docs/a.md")
        self._write(self.REC, self.WITHOUT)             # never staged
        rc, out = self._run("docs")
        self.assertEqual(0, rc, out)
        # ...and the working-tree plane still sees it, so the test is not vacuous.
        self.assertEqual(1, self._main("--root", str(self.repo))[0])

    def test_false_pass_a_staged_defect_fixed_on_disk_still_blocks(self):
        self._write(self.REC, self.WITHOUT)
        self._add(self.REC)
        self._write(self.REC, self.WITH)                # fixed after `git add`
        rc, out = self._run("docs")
        self.assertEqual(1, rc, out)
        self.assertIn(self.REC, out)

    def test_a_staged_record_with_its_review_line_passes(self):
        self._write(self.REC, self.WITH)
        self._add(self.REC)
        self.assertEqual(0, self._run("docs")[0])

    def test_a_deletion_only_edit_that_drops_the_review_line_is_judged(self):
        # Adds no line at all, yet leaves the record wrong. A line filter would
        # never see it.
        self._write(self.REC, self.WITH)
        self._commit(self.REC)
        self._write(self.REC, "# D\n")
        self._add(self.REC)
        rc, out = self._run("docs")
        self.assertEqual(1, rc, out)
        self.assertIn(self.REC, out)

    def test_a_staged_brief_with_a_deferred_section_and_no_verdict_blocks(self):
        brief = "docs/reviews/2026-08-01-1200-b.md"
        self._write(brief, "# B\n\n## Deferred — seeded questions\n\nQ1\n")
        self._add(brief)
        self._write(brief, "# B\n\n## Verdict\n\nPASS\n")   # fixed on disk
        rc, out = self._run("docs")
        self.assertEqual(1, rc, out)
        self.assertIn(brief, out)

    def test_a_staged_new_review_file_warns_and_does_not_block(self):
        brief = "docs/reviews/" + NEW_BRIEF
        self._write(brief, "# B\n\nbody\n")
        self._add(brief)
        rc, out = self._run("docs")
        self.assertEqual(0, rc, out)
        self.assertIn("warn only, not blocking", out)
        self._write(brief, GOOD_HEADER)
        self._add(brief)
        rc, out = self._run("docs")
        self.assertEqual(0, rc, out)
        self.assertNotIn("\u26a0", out)

    def test_a_deferred_sibling_and_a_readme_are_not_briefs(self):
        self._write("docs/reviews/README.md", "## Deferred — index\n")
        self._write("docs/reviews/2026-08-01-1200-b.deferred.md",
                    "## Deferred — seeded questions\n")
        self._add("docs/reviews")
        self.assertEqual(0, self._run("docs")[0])

    def test_pre_boundary_and_templates_are_skipped(self):
        self._write("docs/decisions/2026-07-15-0900-frozen.md", "# old\n")
        self._write("docs/build/templates/docs/decisions/2026-08-01-1200-t.md",
                    "# template\n")
        self._add("docs")
        self.assertEqual(0, self._run("docs")[0])

    def test_the_allow_marker_is_read_from_the_index(self):
        self._write(self.REC,
                    "# D\n<!-- reviewscan:allow: staged fixture -->\n")
        self._add(self.REC)
        self.assertEqual(0, self._run("docs")[0])

    def test_a_large_staged_record_is_not_a_broken_pipe(self):
        # The review line is found on line 3 and the scan returns early; git is
        # still writing a blob far larger than a pipe buffer. That must read as
        # a pass, not as a failed `git cat-file` (exit 2).
        self._write(self.REC, self.WITH + ("filler line\n" * 100000))
        self._add(self.REC)
        rc, out = self._run("docs")
        self.assertEqual(0, rc, out)

    def test_scope_narrows_the_staged_set(self):
        self._write(self.REC, self.WITHOUT)
        self._add(self.REC)
        # A scope must name a path git knows (160/950): `elsewhere` is tracked,
        # with no review record staged under it, so it narrows to a clean pass.
        self._write("elsewhere/ok.md", "Fine.\n")
        self._add("elsewhere/ok.md")
        self.assertEqual(0, self._run("elsewhere")[0])
        self.assertEqual(1, self._run("docs")[0])
        self.assertEqual(1, self._run()[0])
        self.assertEqual(2, self._run("nowhere")[0])   # names nothing git knows

    def test_an_absolute_scope_is_refused_not_passed(self):
        self._write(self.REC, self.WITHOUT)
        self._add(self.REC)
        self.assertEqual(2, self._run(str(self.repo / "docs"))[0])

    def test_json_mode_reports_the_staged_failure(self):
        import json
        self._write(self.REC, self.WITHOUT)
        self._add(self.REC)
        rc, out = self._run("docs", "--json")
        self.assertEqual(1, rc)
        self.assertEqual([self.REC], json.loads(out)["failures"])


class StagedPinsAndIndex(StagedPlaneBase):
    """160/998 HS3 and HS5 (M1, M2): what the whole-file staged readers rest on,
    each pinned by a test that fails when the pin is taken out."""
    MOD = reviewscan
    REC = StagedPlane.REC
    WITH = StagedPlane.WITH
    WITHOUT = StagedPlane.WITHOUT

    def test_a_subdirectory_run_under_diff_relative_still_judges_the_record(self):
        """HS3: unpinned, git listed `decisions/x.md` relative to the cwd, no
        `docs/` parent was seen, and a record with no review line passed."""
        import os
        _git(self.repo, "config", "diff.relative", "true")
        self._write(self.REC, self.WITHOUT)
        self._add(self.REC)
        os.chdir(self.repo / "docs")
        rc, out = self._run()
        self.assertEqual(1, rc, out)
        self.assertIn(self.REC, out)

    def test_the_blob_comes_from_the_index_git_index_file_names(self):
        """M1: a hook's partial commit uses a temporary index. The real index
        holds the good record, the temporary one the bad: the scan must judge
        the temporary one, as the diff it was listed from does."""
        import os
        self._write(self.REC, self.WITH)
        self._commit(self.REC)
        tmp_index = self.repo / ".git" / "tmp-index"
        shutil.copy(self.repo / ".git" / "index", tmp_index)
        self._write(self.REC, self.WITHOUT)
        subprocess.run(["git", "-C", str(self.repo), "add", self.REC],
                       check=True, capture_output=True,
                       env={**os.environ, "GIT_INDEX_FILE": str(tmp_index)})
        self._write(self.REC, self.WITH)
        self.assertEqual(0, self._run()[0])        # the real index is clean
        old = os.environ.get("GIT_INDEX_FILE")
        os.environ["GIT_INDEX_FILE"] = str(tmp_index)
        try:
            rc, out = self._run()
        finally:
            if old is None:
                del os.environ["GIT_INDEX_FILE"]
            else:
                os.environ["GIT_INDEX_FILE"] = old
        self.assertEqual(1, rc, out)
        self.assertIn(self.REC, out)

    def test_a_record_renamed_into_scope_is_judged(self):
        """M2: a `git mv` lists as R, and a reader that dropped renames passed
        a record with no review line moved into `docs/decisions/`."""
        draft = "drafts/2026-08-01-1200-x.md"
        self._write(draft, self.WITHOUT)
        self._commit(draft)
        (self.repo / "docs" / "decisions").mkdir(parents=True)
        _git(self.repo, "mv", draft, self.REC)
        rc, out = self._run()
        self.assertEqual(1, rc, out)
        self.assertIn(self.REC, out)


class StagedOtherRepo(unittest.TestCase):
    """160/998 HS2 = 160/1070 GS1: every staged reader refuses a `--root` that
    is not the repo whose index the process would read. Before, these five read
    the cwd's empty index under the other repo's rules and printed clean."""

    def test_the_five_whole_and_line_readers_refuse_another_repo(self):
        import contextlib
        import io
        import os
        import datescan
        import sizescan
        import spellscan
        import wrapscan
        other = Path(tempfile.mkdtemp())
        here = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, other, ignore_errors=True)
        self.addCleanup(shutil.rmtree, here, ignore_errors=True)
        for r in (other, here):
            _git(r, "init", "-q")
        old = os.getcwd()
        self.addCleanup(os.chdir, old)
        os.chdir(here)
        for mod in (spellscan, wrapscan, datescan, reviewscan, sizescan):
            with self.subTest(mod=mod.__name__):
                out = io.StringIO()
                with contextlib.redirect_stdout(out), \
                        contextlib.redirect_stderr(out):
                    rc = mod.main(["--staged", "--root", str(other)])
                self.assertEqual(2, rc, out.getvalue())
                self.assertIn("not the repo --root names", out.getvalue())


class ReviewscanVerdict(ThreeStateVerdict, unittest.TestCase):
    """020/040: clean, all accepted and blocked are three states, two exit codes.
    A run that matched no decision record stays "not in scope" in words and is
    `clean` in the verdict (nothing blocks, nothing was excused)."""
    module = reviewscan
    NAME = "reviewscan"
    BLOCKED_HEAD = "✗ "
    HAS_CLEAN = False        # its --json never had a `clean` key
    CLEAN = {"docs/decisions/2026-08-01-a.md":
             "# ok\n**Review**: not warranted — test\n"}
    EXCUSED = {"docs/decisions/2026-08-02-b.md":
               f"# x\n<!-- {reviewscan.ALLOW_MARKER} a fixture record -->\n"}
    LIVE = {"docs/decisions/2026-08-03-c.md": "# no review line\n"}

    def test_a_run_that_read_no_record_is_not_in_scope_and_not_clean_in_words(self):
        files = {"README.md": "plain\n"}
        rc, out = self.run_scan(files)
        self.assertEqual(0, rc)
        self.assertIn("not in scope", out.splitlines()[0])
        self.assertNotIn("reviewscan clean", out)
        self.assertNotIn("all accepted", out)
        rc, doc = self.run_json(files)
        self.assertEqual((0, "clean", 0, []),
                         (rc, doc["verdict"], doc["accepted"], doc["checked"]))


if __name__ == "__main__":
    unittest.main()
