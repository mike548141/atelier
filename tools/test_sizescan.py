"""Stdlib-only tests for sizescan (no pytest needed): `python3 -m unittest`.

Pure-logic parts (cold_item_count, live_item_count) are unit-tested directly.
The end-to-end parts build a throwaway tree under a tmp dir and drive
scan_paths() / main(), so the candidate selection (growth stores skipped,
reference docs unread, root-only READMEs), the escape hatches, inert-hatch
naming and the gate exit contract are proven against the real filesystem, not a
mock.

The gate model (Mike's 2026-07-20 ruling, reworked 2026-07-20): `--check` fails
ONLY on relocatable cold content — a completed `[x]` item on the hot path, whose
fix is a lossless move to ROADMAP-DONE.md — and on live state in an archive
store. A file that is merely *long* from live current-truth is not reported at
all: the size advisory was removed (115/270 c, Mike's ruling 2026-10-05 and his
answer of 2026-10-16), and there is nothing to relocate in an all-open
roadmap."""

import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock
from pathlib import Path

import sizescan
import memprobe
from test_support_verdict import ThreeStateVerdict

TOOLS_DIR = Path(__file__).resolve().parent

# A length far past anything the retired size advisory ever flagged (its class
# references ran 200 to 300). It is a fixture for "a long file is silent", not a
# limit: nothing in sizescan reads a number like it any more.
LONG = 5000


def _cold(n_open=1, n_done=0):
    """A checkbox-worklog body with n_open live items and n_done cold `[x]` ones."""
    return "".join(["- [ ] open item\n"] * n_open + ["- [x] done item\n"] * n_done)


class NoSizeCheck(unittest.TestCase):
    """115/270 c: the size advisory is gone, and with it every name it had."""

    def test_the_reference_points_and_helpers_are_gone(self):
        for name in ("SIZE_REFERENCE", "reference_for", "count_lines",
                     "_BUDGET_MARKER", "_STORE_HINT"):
            self.assertFalse(hasattr(sizescan, name), name)

    def test_a_finding_carries_no_size_fields(self):
        names = set(sizescan.Finding.__dataclass_fields__)
        self.assertFalse(names & {"reference", "over"}, names)


class ColdItemCount(unittest.TestCase):
    def test_counts_done_checkbox_items(self):
        self.assertEqual(sizescan.cold_item_count(_cold(2, 3), "ROADMAP.md"), 3)

    def test_caps_and_indent_counted(self):
        self.assertEqual(
            sizescan.cold_item_count("  - [x] indented\n- [X] caps\n* [x] star\n", "ROADMAP.md"), 3)

    def test_all_bullet_markers_counted(self):
        # -, *, +, and ordered (1. / 1)) are all Markdown list bullets; a done
        # item written in any of them is still relocatable cold content.
        self.assertEqual(
            sizescan.cold_item_count("+ [x] plus\n1. [x] ordered\n2) [x] paren\n", "ROADMAP.md"), 3)

    def test_checkbox_inside_code_fence_not_counted(self):
        # a [x] inside a fenced block is a quoted example (e.g. docs showing the
        # worklog syntax), not a harvestable work item — fenced regions are skipped.
        body = "- [x] real done item\n```\n- [x] quoted example\n- [x] another\n```\n"
        self.assertEqual(sizescan.cold_item_count(body, "ROADMAP.md"), 1)
        self.assertEqual(
            sizescan.cold_item_count("~~~\n- [x] tilde-fenced\n~~~\n", "ROADMAP.md"), 0)

    def test_unclosed_fence_does_not_swallow_cold_items(self):
        # HI-F2: an unclosed fence gets no quoting immunity — same fail-safe
        # as the harvest-integrity counter (shared _count_list_items).
        body = "```\nstray fence\n- [x] done but swallowed\n"
        self.assertEqual(sizescan.cold_item_count(body, "ROADMAP.md"), 1)

    def test_cold_marker_between_stray_fence_and_snippet_counts(self):
        # HA2: unbalanced delimiters recount the whole file — parity with
        # the live counter via the shared _count_list_items.
        body = "```\n- [x] buried done\n```\ncode line\n```\ntail\n"
        self.assertEqual(sizescan.cold_item_count(body, "ROADMAP.md"), 1)

    def test_open_claimed_review_states_not_cold(self):
        body = "- [ ] open\n- [~] claimed\n- ⏳ review queued\n"
        self.assertEqual(sizescan.cold_item_count(body, "ROADMAP.md"), 0)

    def test_prose_mention_of_bracket_x_not_counted(self):
        self.assertEqual(
            sizescan.cold_item_count("checkbox states: [x] done, in a sentence\n", "ROADMAP.md"), 0)

    def test_only_checkbox_worklog_files_count(self):
        # a [x] in a README or architecture note is prose, not a harvestable work item
        self.assertEqual(sizescan.cold_item_count("- [x] done\n", "README.md"), 0)
        self.assertEqual(sizescan.cold_item_count("- [x] done\n", "ARCHITECTURE.md"), 0)


class _TreeTest(unittest.TestCase):
    """Base: a tmp repo whose files are written per-test, then scanned."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="sizescan-test-"))
        (self.tmp / "docs").mkdir()

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write(self, rel, n_lines):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("x\n" * n_lines)
        return p

    def write_text(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def flagged(self):
        return sorted(f.path.replace("\\", "/")
                      for f in sizescan.scan_paths([self.tmp], self.tmp))

    def finding(self, rel):
        for f in sizescan.scan_paths([self.tmp], self.tmp):
            if f.path.replace("\\", "/") == rel:
                return f
        return None


class Selection(_TreeTest):
    def test_a_long_all_open_roadmap_is_silent(self):
        # 115/270 c: length is never reported, however far it runs
        self.write_text("docs/ROADMAP.md", _cold(LONG, 0))
        self.assertEqual(self.flagged(), [])

    def test_every_current_truth_file_is_silent_at_any_length(self):
        for rel in ("docs/ROADMAP.md", "README.md",
                    "ARCHITECTURE.md", "CLAUDE.md"):
            self.write(rel, LONG)
        self.assertEqual(self.flagged(), [])

    def test_the_retired_session_index_is_not_a_hot_file(self):
        # 010/290: no repo keeps a one-file session index, so the name left
        # HOT_PATH_FILES. A stray one is an ordinary file: its [x] items are
        # not counted and a hatch in its header is not named as inert.
        self.assertNotIn("SESSIONS.md", sizescan.HOT_PATH_FILES)
        self.write_text("docs/SESSIONS.md",
                        f"<!-- {sizescan.ALLOW_MARKER}: x -->\n- [x] done\n")
        counts, inert = {}, []
        found = sizescan.scan_paths([self.tmp], self.tmp, counts, inert)
        self.assertEqual(found, [])
        self.assertEqual(inert, [])
        self.assertEqual(counts["inert_hatches"], 0)

    def test_small_file_with_cold_content_flags_and_gates(self):
        # size is irrelevant — a done item on the hot path is what matters
        self.write_text("docs/ROADMAP.md", _cold(1, 2))
        f = self.finding("docs/ROADMAP.md")
        self.assertIsNotNone(f)
        self.assertTrue(f.gated)
        self.assertEqual(f.cold_items, 2)

    def test_a_long_roadmap_with_cold_content_reports_its_length_as_context(self):
        self.write_text("docs/ROADMAP.md", _cold(LONG, 1))
        f = self.finding("docs/ROADMAP.md")
        self.assertEqual((f.lines, f.cold_items, f.gated), (LONG + 1, 1, True))

    def test_growth_stores_never_flagged_for_size(self):
        self.write("docs/ROADMAP-DONE.md", 5000)
        self.write("docs/SPECS.md", 5000)
        self.write("CHANGELOG.md", 5000)
        self.assertEqual(self.flagged(), [])

    def test_reference_doc_not_read(self):
        self.write("docs/PRINCIPLES.md", 5000)
        self.assertEqual(self.flagged(), [])

    def test_hot_path_basename_inside_growth_store_ignored(self):
        self.write_text("_archive/ROADMAP.md", _cold(1, 3))
        self.write("_archive/ARCHITECTURE.md", 5000)
        self.write("docs/reviews/README.md", 5000)
        self.assertEqual(self.flagged(), [])

    def test_root_readme_read_nested_readme_not(self):
        # only the root README is a current-truth file; a hatch left in it is
        # named (below), a nested one is not even looked at
        self.write_text("README.md", f"<!-- {sizescan.ALLOW_MARKER}: long -->\n")
        self.write_text("tools/README.md", f"<!-- {sizescan.ALLOW_MARKER}: long -->\n")
        inert = []
        sizescan.scan_paths([self.tmp], self.tmp, None, inert)
        self.assertEqual([h.path for h in inert], ["README.md"])

    def test_roadmap_read_wherever_it_lives(self):
        self.write_text("docs/ROADMAP.md", _cold(1, 1))
        self.assertEqual(self.flagged(), ["docs/ROADMAP.md"])


class FailOpenF1(unittest.TestCase):
    """F1 (MAJOR): skip-dir names must be matched relative to the scan base, not
    the absolute path — else a repo living under a store-named ancestor has every
    file skipped and reports clean (fail-open)."""

    def _repo_under(self, ancestor):
        base = Path(tempfile.mkdtemp(prefix="sizescan-f1-"))
        repo = base / ancestor / "myrepo"
        (repo / "docs").mkdir(parents=True)
        (repo / "docs" / "ROADMAP.md").write_text(_cold(1, 2))
        return base, repo

    def _assert_flags(self, ancestor):
        base, repo = self._repo_under(ancestor)
        try:
            flagged = [f.path.replace("\\", "/") for f in sizescan.scan_paths([repo], repo)]
            self.assertIn("docs/ROADMAP.md", flagged,
                          f"repo under {ancestor}/ was skipped (fail-open)")
        finally:
            import shutil
            shutil.rmtree(base, ignore_errors=True)

    def test_under_archive_ancestor_still_scanned(self):
        self._assert_flags("archive")

    def test_under_reviews_ancestor_still_scanned(self):
        self._assert_flags("reviews")

    def test_real_store_dir_inside_repo_still_skipped(self):
        base = Path(tempfile.mkdtemp(prefix="sizescan-f1b-"))
        try:
            (base / "docs" / "reviews").mkdir(parents=True)
            (base / "docs" / "reviews" / "README.md").write_text("x\n" * 5000)
            self.assertEqual(sizescan.scan_paths([base], base), [])
        finally:
            import shutil
            shutil.rmtree(base, ignore_errors=True)


class Hatches(_TreeTest):
    def test_body_only_marker_mention_does_not_exempt(self):
        # F2: a marker mentioned below the header must not silently exempt
        self.write_text("docs/ROADMAP.md",
                        ("prose\n" * 20) + "we set sizescan:allow here in discussion\n"
                        + _cold(1, 2))
        self.assertEqual(self.flagged(), ["docs/ROADMAP.md"])
        self.assertEqual(self.finding("docs/ROADMAP.md").cold_hatches, [])

    def test_header_allow_marker_does_not_exempt_the_gate_and_is_named(self):
        # 115/270 a, Mike's ruling: no hatch silences cold content. The report
        # says it was present, and (115/270 c) that it is inert.
        self.write_text("docs/ROADMAP.md",
                        f"<!-- {sizescan.ALLOW_MARKER}: living doc -->\n"
                        + _cold(LONG, 5))
        f = self.finding("docs/ROADMAP.md")
        self.assertIsNotNone(f)
        self.assertTrue(f.gated)
        self.assertEqual(f.cold_items, 5)
        self.assertEqual(f.cold_hatches, [f"{sizescan.ALLOW_MARKER} header (unscoped)"])

    def test_cold_content_scope_does_not_exempt_the_gate(self):
        self.write_text("docs/ROADMAP.md",
                        f"<!-- {sizescan.ALLOW_MARKER}:cold-content: harvested -->\n"
                        + _cold(1, 3))
        f = self.finding("docs/ROADMAP.md")
        self.assertIsNotNone(f)
        self.assertTrue(f.gated)
        self.assertEqual(f.cold_items, 3)
        self.assertEqual(f.cold_hatches,
                         [f"{sizescan.ALLOW_MARKER}:cold-content header"])

    def test_a_scope_for_another_kind_is_inert_on_a_roadmap_too(self):
        # 115/270 c: it used to quiet the size advisory, which is gone, so a
        # `size-advisory` scope now does nothing and the report says so.
        self.write_text("docs/ROADMAP.md",
                        f"<!-- {sizescan.ALLOW_MARKER}:size-advisory: long -->\n"
                        + _cold(1, 2))
        self.assertEqual(self.finding("docs/ROADMAP.md").cold_hatches,
                         [f"{sizescan.ALLOW_MARKER}:size-advisory header"])

    def test_overlapping_paths_do_not_double_report(self):
        # F4: dedup by resolved path
        self.write_text("docs/ROADMAP.md", _cold(1, 1))
        findings = sizescan.scan_paths([self.tmp, self.tmp / "docs"], self.tmp)
        paths = [f.path.replace("\\", "/") for f in findings]
        self.assertEqual(paths.count("docs/ROADMAP.md"), 1)

    def test_budget_marker_is_inert_and_does_not_hide_cold_content(self):
        # the retired override: nothing reads its number, the gate stands, and
        # the marker is named so it is not mistaken for something live
        self.write_text("docs/ROADMAP.md",
                        "<!-- sizescan:budget=100000 -->\n" + _cold(1, 2))
        f = self.finding("docs/ROADMAP.md")
        self.assertTrue(f.gated)
        self.assertEqual(f.cold_items, 2)
        self.assertEqual(f.cold_hatches, ["sizescan:budget header"])

    def test_sizescanignore_glob_does_not_exempt_the_gate_and_is_named(self):
        # The ignored hot-path file is still read: its cold content gates.
        self.write_text("docs/ROADMAP.md", _cold(1, 5))
        (self.tmp / ".sizescanignore").write_text("# a reasoned fixture exemption\ndocs/ROADMAP.md\n")
        f = self.finding("docs/ROADMAP.md")
        self.assertIsNotNone(f)
        self.assertTrue(f.gated)
        self.assertEqual(f.cold_items, 5)
        self.assertEqual(f.cold_hatches, [".sizescanignore glob"])

    def test_sizescanignore_glob_over_a_clean_roadmap_is_inert_not_a_suppression(self):
        # it skipped such a file once (and counted it); now it exempts nothing,
        # so it is an inert hatch and is NOT counted as a file suppressed
        self.write_text("docs/ROADMAP.md", _cold(3, 0))
        (self.tmp / ".sizescanignore").write_text("# a reasoned fixture exemption\ndocs/ROADMAP.md\n")
        counts, inert = {}, []
        self.assertEqual(sizescan.scan_paths([self.tmp], self.tmp, counts, inert), [])
        self.assertEqual(counts["files_by_glob"], 0)
        self.assertEqual(counts["inert_hatches"], 1)
        self.assertEqual([(h.path, h.hatch) for h in inert],
                         [("docs/ROADMAP.md", ".sizescanignore glob")])

    def test_sizescanignore_still_skips_an_archive_store_wholesale(self):
        # the one place a glob still has an effect
        self.write_text("docs/ROADMAP-DONE.md", "- [ ] parked here\n")
        (self.tmp / ".sizescanignore").write_text("# a reasoned fixture exemption\ndocs/ROADMAP-DONE.md\n")
        counts, inert = {}, []
        self.assertEqual(sizescan.scan_paths([self.tmp], self.tmp, counts, inert), [])
        self.assertEqual((counts["files_by_glob"], counts["inert_hatches"], inert),
                         (1, 0, []))

    def test_check_exits_1_through_every_hatch_and_says_so(self):
        (self.tmp / ".sizescanignore").write_text("# a reasoned fixture exemption\nignored/*\n")
        for rel, head, named in (
                ("docs/ROADMAP.md", f"<!-- {sizescan.ALLOW_MARKER}: x -->\n",
                 f"{sizescan.ALLOW_MARKER} header (unscoped)"),
                ("docs/ROADMAP.md",
                 f"<!-- {sizescan.ALLOW_MARKER}:cold-content: x -->\n",
                 f"{sizescan.ALLOW_MARKER}:cold-content header"),
                ("ignored/ROADMAP.md", "", ".sizescanignore glob")):
            with self.subTest(hatch=named):
                self.write_text(rel, head + _cold(1, 1))
                buf = io.StringIO()
                with redirect_stdout(buf):
                    code = sizescan.main(["--check", "--root", str(self.tmp),
                                          str(self.tmp)])
                self.assertEqual(code, 1)
                self.assertIn(f"note: {named} present", buf.getvalue())
                self.assertIn("cannot exempt cold content", buf.getvalue())
                (self.tmp / rel).unlink()


class InertHatches(_TreeTest):
    """115/270 c: with the size advisory gone, a hatch that quieted it exempts
    nothing. It must never be accepted in silence, and must never change a
    verdict or an exit code."""

    def scan(self):
        counts, inert = {}, []
        found = sizescan.scan_paths([self.tmp], self.tmp, counts, inert)
        return found, counts, sorted((h.path, h.hatch) for h in inert)

    def run_main(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = sizescan.main([*args, "--root", str(self.tmp), str(self.tmp)])
        return code, buf.getvalue()

    def test_a_stale_allow_marker_on_a_non_roadmap_hot_file_is_named(self):
        for rel in ("docs/ARCHITECTURE.md", "ARCHITECTURE.md", "README.md", "CLAUDE.md"):
            self.write_text(rel, f"<!-- {sizescan.ALLOW_MARKER}: long -->\n" + "x\n" * 40)
        found, counts, inert = self.scan()
        self.assertEqual(found, [])
        self.assertEqual(counts["inert_hatches"], 4)
        self.assertEqual([h for _, h in inert],
                         [f"{sizescan.ALLOW_MARKER} header (unscoped)"] * 4)
        self.assertEqual(counts["files_allowed"], 0)    # suppresses nothing

    def test_a_stale_budget_marker_is_named(self):
        self.write_text("docs/ARCHITECTURE.md", "<!-- sizescan:budget: 900 -->\n")
        self.assertEqual(self.scan()[2],
                         [("docs/ARCHITECTURE.md", "sizescan:budget header")])

    def test_a_clean_roadmap_with_a_stale_allow_is_clean_but_names_it(self):
        self.write_text("docs/ROADMAP.md",
                        f"<!-- {sizescan.ALLOW_MARKER}: long -->\n" + _cold(LONG, 0))
        code, out = self.run_main("--check")
        self.assertEqual(code, 0)
        self.assertIn("sizescan clean", out)
        self.assertIn("Inert hatches", out)
        self.assertIn(f"docs/ROADMAP.md: {sizescan.ALLOW_MARKER} header (unscoped)", out)
        self.assertIn("1 inert hatch(es) (exempt nothing)", out)

    def test_a_hatch_on_a_cold_finding_is_named_once_and_counted_once(self):
        self.write_text("docs/ROADMAP.md",
                        f"<!-- {sizescan.ALLOW_MARKER}: x -->\n" + _cold(1, 1))
        code, out = self.run_main("--check")
        self.assertEqual(code, 1)
        self.assertEqual(out.count(f"{sizescan.ALLOW_MARKER} header (unscoped)"), 1)
        self.assertNotIn("Inert hatches", out)
        self.assertIn("1 inert hatch(es) (exempt nothing)", out)

    def test_a_marker_that_still_exempts_is_not_inert(self):
        # unscoped, or `harvest-integrity`, on an archive store: the one live use
        for scope in ("", ":harvest-integrity"):
            with self.subTest(scope=scope):
                self.write_text("docs/ROADMAP-DONE.md",
                                f"<!-- {sizescan.ALLOW_MARKER}{scope}: parked -->\n- [ ] parked\n")
                found, counts, inert = self.scan()
                self.assertEqual((found, inert, counts["files_allowed"]), ([], [], 1))

    def test_a_scope_that_does_not_cover_an_archive_store_is_inert_and_does_not_exempt(self):
        # `cold-content` never exempted it; the retired `size-advisory` must not
        # be misread as the unscoped form (which would exempt it)
        for scope in ("cold-content", "size-advisory"):
            with self.subTest(scope=scope):
                self.write_text("docs/ROADMAP-DONE.md",
                                f"<!-- {sizescan.ALLOW_MARKER}:{scope}: parked -->\n- [ ] parked\n")
                found, counts, inert = self.scan()
                self.assertEqual([f.path for f in found], ["docs/ROADMAP-DONE.md"])
                self.assertEqual(inert, [("docs/ROADMAP-DONE.md",
                                          f"{sizescan.ALLOW_MARKER}:{scope} header")])
                self.assertEqual(counts["files_allowed"], 0)

    def test_inert_hatches_never_change_an_exit_code(self):
        self.write_text("docs/ARCHITECTURE.md",
                        f"<!-- {sizescan.ALLOW_MARKER}: x -->\n<!-- sizescan:budget=9 -->\n")
        self.write_text("docs/ROADMAP.md", _cold(2, 0))
        (self.tmp / ".sizescanignore").write_text("# fixture\ndocs/ROADMAP.md\n")
        self.assertEqual(self.run_main("--check")[0], 0)
        self.write_text("docs/ROADMAP.md", _cold(2, 1))
        self.assertEqual(self.run_main("--check")[0], 1)
        self.assertEqual(self.run_main()[0], 0)

    def test_json_carries_them_with_a_known_zero(self):
        import json
        self.write_text("docs/ROADMAP.md", _cold(1, 0))
        self.assertEqual(json.loads(self.run_main("--json")[1])["inert_hatches"], [])
        self.write_text("README.md", f"<!-- {sizescan.ALLOW_MARKER}: x -->\n")
        self.assertEqual(json.loads(self.run_main("--json")[1])["inert_hatches"],
                         [{"path": "README.md",
                           "hatch": f"{sizescan.ALLOW_MARKER} header (unscoped)"}])

    def test_a_hot_file_is_read_for_its_header_only(self):
        # a huge stale-marker file costs one chunk, not a full pass, and a
        # marker past the header (line 16 on) is a mention, not a hatch
        self.write_text("ARCHITECTURE.md",
                        "x\n" * 15 + f"<!-- {sizescan.ALLOW_MARKER}: late -->\n")
        self.assertEqual(self.scan()[2], [])


class ColdItemListing(_TreeTest):
    """115/270 b: the finding names each completed item, so no session has to
    infer them. Bounded the way every scanner's findings are."""

    def test_names_each_item_by_line_and_text(self):
        self.write_text("docs/ROADMAP.md",
                        "# Roadmap\n"
                        "- [ ] open\n"
                        "- [x] 🔎 **First done thing** with detail\n"
                        "      continuation line\n"
                        "  * [X] nested done\n"
                        "1. [x] ordered done\n")
        f = self.finding("docs/ROADMAP.md")
        self.assertEqual([(i.line, i.title) for i in f.cold_listed],
                         [(3, "🔎 **First done thing** with detail"),
                          (5, "nested done"), (6, "ordered done")])
        self.assertEqual(f.cold_items, 3)

    def test_lines_inside_a_fence_are_not_listed(self):
        self.write_text("docs/ROADMAP.md",
                        "```\n- [x] quoted\n```\n- [x] real\n")
        self.assertEqual([(i.line, i.title)
                          for i in self.finding("docs/ROADMAP.md").cold_listed],
                         [(4, "real")])

    def test_unclosed_fence_recount_lists_from_the_second_pass_only(self):
        self.write_text("docs/ROADMAP.md", "- [x] a\n```\n- [x] b\n")
        f = self.finding("docs/ROADMAP.md")
        self.assertEqual([(i.line, i.title) for i in f.cold_listed],
                         [(1, "a"), (3, "b")])
        self.assertEqual(f.cold_items, 2)

    def test_long_title_is_truncated_to_fit_the_column_limit(self):
        self.write_text("docs/ROADMAP.md", "- [x] " + "word " * 100 + "\n")
        title = self.finding("docs/ROADMAP.md").cold_listed[0].title
        self.assertEqual(len(title), sizescan._TITLE_CHARS)
        self.assertTrue(title.endswith("…"))

    def test_a_title_cannot_carry_a_terminal_escape_or_a_bidi_override(self):
        """160/790 HX2: an item is tracked text, and its listing reaches every
        contributor's pre-commit output and the CI log. Erase-line and
        cursor-up sequences, an OSC title-set, a C1 CSI, backspace, BEL, DEL, a
        bidi override and a zero-width joiner are dropped; ordinary text, a
        macron and the truncation ellipsis survive. Built from escapes in the
        source, so the test file carries no raw control character."""
        hostile = ("\x1b[2K\x1b[1A\x1b]0;owned\x07 shown \u009b31m "
                   "\x08\x7f \u202eevil\u200d Māori")
        self.write_text("docs/ROADMAP.md", "- [x] " + hostile + "\n")
        title = self.finding("docs/ROADMAP.md").cold_listed[0].title
        for bad in ("\x1b", "\x07", "\x08", "\x7f", "\u009b", "\u202e",
                    "\u200d"):
            self.assertNotIn(bad, title)
        self.assertIn("shown", title)
        self.assertIn("Māori", title)
        # Through the human report as well, not only the parsed item.
        buf = io.StringIO()
        with redirect_stdout(buf):
            sizescan.main(["--root", str(self.tmp), str(self.tmp)])
        self.assertNotIn("\x1b", buf.getvalue())
        self.assertNotIn("\u202e", buf.getvalue())

    def test_dropping_a_control_character_does_not_join_two_words(self):
        self.write_text("docs/ROADMAP.md", "- [x] one\ttwo\u200b \u200b three\n")
        self.assertEqual(self.finding("docs/ROADMAP.md").cold_listed[0].title,
                         "one two three")

    def test_the_ellipsis_survives_the_cap(self):
        self.write_text("docs/ROADMAP.md", "- [x] " + "\u202e" + "word " * 100 + "\n")
        title = self.finding("docs/ROADMAP.md").cold_listed[0].title
        self.assertEqual(len(title), sizescan._TITLE_CHARS)
        self.assertTrue(title.endswith("…"))

    def test_empty_item_text_is_stated_not_blank(self):
        self.write_text("docs/ROADMAP.md", "- [x]\n")
        self.assertEqual(self.finding("docs/ROADMAP.md").cold_listed[0].title,
                         "(no text)")

    def test_report_lists_every_item_within_85_characters(self):
        self.write_text("docs/ROADMAP.md",
                        "- [ ] open\n- [x] " + "long " * 40 + "\n- [x] short\n")
        buf = io.StringIO()
        with redirect_stdout(buf):
            sizescan.main(["--root", str(self.tmp), str(self.tmp)])
        out = buf.getvalue()
        self.assertIn("completed items counted (line: item):", out)
        self.assertIn("          line 3: short", out)
        for ln in out.splitlines():
            if ln.startswith("          line "):
                self.assertLessEqual(len(ln), 85, ln)

    def test_cap_holds_and_the_rest_are_counted_not_listed(self):
        self.write_text("docs/ROADMAP.md", _cold(1, 5))
        old = sizescan.MAX_MATERIALIZED_FINDINGS
        sizescan.MAX_MATERIALIZED_FINDINGS = 3
        self.addCleanup(setattr, sizescan, "MAX_MATERIALIZED_FINDINGS", old)
        counts = {}
        f = sizescan.scan_paths([self.tmp], self.tmp, counts)[0]
        self.assertEqual(f.cold_items, 5)            # the true count survives
        self.assertEqual(len(f.cold_listed), 3)
        self.assertEqual(counts["cold_over_cap"], 2)
        out = sizescan.render_human([f], cold_over_cap=2)
        self.assertIn("  …and 2 more completed item(s)", out)
        self.assertIn("counted but not listed (past the 3-finding memory cap)", out)
        self.assertIn("2 beyond the 3-finding cap (counted, not listed)", out)

    def test_cap_is_run_wide_across_files(self):
        self.write_text("docs/ROADMAP.md", _cold(1, 2))
        self.write_text("sub/docs/ROADMAP.md", _cold(1, 2))
        old = sizescan.MAX_MATERIALIZED_FINDINGS
        sizescan.MAX_MATERIALIZED_FINDINGS = 3
        self.addCleanup(setattr, sizescan, "MAX_MATERIALIZED_FINDINGS", old)
        counts = {}
        found = sizescan.scan_paths([self.tmp], self.tmp, counts)
        self.assertEqual(sum(len(f.cold_listed) for f in found), 3)
        self.assertEqual(counts["cold_over_cap"], 1)

    def test_json_carries_the_items_and_a_known_zero_over_cap(self):
        import json
        self.write_text("docs/ROADMAP.md", "- [ ] o\n- [x] done\n")
        buf = io.StringIO()
        with redirect_stdout(buf):
            sizescan.main(["--json", "--root", str(self.tmp), str(self.tmp)])
        data = json.loads(buf.getvalue())
        self.assertEqual(data["cold_items_over_cap"], 0)
        f0 = data["findings"][0]
        self.assertEqual(f0["cold_listed"], [{"line": 2, "title": "done"}])
        self.assertEqual(f0["cold_hatches"], [])


class StoreDirectoryRoadmaps(_TreeTest):
    """160/790 HX3: a roadmap under a store-named directory is not read for
    cold content, and that scope reduction is named on the suppressed line, on
    both planes, instead of a clean run hiding it."""

    def _counts(self):
        counts = {}
        sizescan.scan_paths([self.tmp], self.tmp, counts)
        return counts

    def test_a_roadmap_under_a_store_directory_is_counted_not_read(self):
        self.write_text("docs/sessions/ROADMAP.md", "- [x] done\n")
        self.write_text("archive/ROADMAP.md", "- [x] done\n")
        self.write_text("docs/ROADMAP.md", "- [ ] open\n")
        counts = self._counts()
        self.assertEqual(counts["roadmaps_in_store_dirs"], 2)
        self.assertEqual(self.flagged(), [])

    def test_the_known_zero_is_printed(self):
        self.write_text("docs/ROADMAP.md", "- [ ] open\n")
        self.assertEqual(self._counts()["roadmaps_in_store_dirs"], 0)
        out = sizescan.render_human([])
        self.assertIn("0 roadmap(s) under a store directory (not read for "
                      "cold content)", out)
        out = sizescan.render_human([], store_dirs=3)
        self.assertIn("3 roadmap(s) under a store directory", out)

    def test_an_archive_store_under_a_store_directory_is_not_counted(self):
        """Archive stores under these directories are still integrity-checked,
        so they are not a reduction of scope."""
        self.write_text("docs/sessions/ROADMAP-DONE.md", "- [x] done\n")
        self.assertEqual(self._counts()["roadmaps_in_store_dirs"], 0)

    def test_json_carries_the_count(self):
        import json
        self.write_text("docs/reviews/ROADMAP.md", "- [x] done\n")
        buf = io.StringIO()
        with redirect_stdout(buf):
            sizescan.main(["--json", "--root", str(self.tmp), str(self.tmp)])
        self.assertEqual(json.loads(buf.getvalue())["roadmaps_in_store_dirs"], 1)

    def test_the_staged_plane_counts_it_too(self):
        counts = {}
        sizescan.scan_staged({"docs/sessions/ROADMAP.md": None,
                              "docs/ROADMAP.md": None}, self.tmp, counts)
        self.assertEqual(counts["roadmaps_in_store_dirs"], 1)


class ExitContract(_TreeTest):
    def _run(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = sizescan.main([*args, "--root", str(self.tmp), str(self.tmp)])
        return code, buf.getvalue()

    def test_coverage_line_counts_files_and_lines(self):
        """115/130: the clean run says how much it opened."""
        self.write_text("docs/ROADMAP.md", "- [ ] open\n- [ ] also open\n")
        code, out = self._run("--check")
        self.assertEqual(code, 0)
        self.assertIn("coverage: 1 file(s) opened \u00b7 2 line(s) read", out)
        self.assertNotIn("scanned nothing", out)

    def test_a_tree_with_no_roadmap_says_scanned_nothing_and_still_exits_0(self):
        self.write_text("docs/notes.md", "- [x] not a hot-path file\n")
        code, out = self._run("--check")
        self.assertEqual(code, 0)
        self.assertIn("coverage: 0 file(s) opened \u00b7 0 line(s) read", out)
        self.assertIn("scanned nothing", out)

    def test_json_carries_the_same_coverage(self):
        import json
        self.write_text("docs/ROADMAP.md", "- [ ] open\n")
        code, out = self._run("--json")
        self.assertEqual({"files_opened": 1, "lines_read": 1,
                          "scanned_nothing": False, "in_scope": True},
                         json.loads(out)["coverage"])

    def test_default_exit_zero_even_with_cold_content(self):
        self.write_text("docs/ROADMAP.md", _cold(1, 2))
        code, out = self._run()
        self.assertEqual(code, 0)          # no --check: reports but never fails
        self.assertIn("cold-content", out)

    def test_check_gates_on_cold_content(self):
        self.write_text("docs/ROADMAP.md", _cold(1, 1))
        code, out = self._run("--check")
        self.assertEqual(code, 1)          # a [x] item on the hot path has teeth
        self.assertIn("[cold-content, gated]", out)

    def test_check_does_not_gate_a_long_all_open_roadmap(self):
        # THE reversal: fulsome live current-truth is never a build failure,
        # and (115/270 c) is not even mentioned
        self.write_text("docs/ROADMAP.md", _cold(LONG, 0))
        code, out = self._run("--check")
        self.assertEqual(code, 0)
        self.assertIn("sizescan clean", out)
        self.assertNotIn("size", out.replace("sizescan", ""))

    def test_check_exits_zero_when_no_cold_content(self):
        self.write_text("docs/ROADMAP.md", _cold(10, 0))
        code, _ = self._run("--check")
        self.assertEqual(code, 0)

    def test_check_never_reports_a_long_judgement_doc(self):
        self.write("ARCHITECTURE.md", LONG)
        code, out = self._run("--check")
        self.assertEqual(code, 0)
        self.assertNotIn("ARCHITECTURE.md", out)

    def test_check_cold_content_is_the_only_finding_beside_a_long_file(self):
        self.write("ARCHITECTURE.md", LONG)                      # silent
        self.write_text("docs/ROADMAP.md", _cold(1, 1))          # cold → gate
        code, out = self._run("--check")
        self.assertEqual(code, 1)
        self.assertIn("[cold-content, gated]", out)
        self.assertNotIn("ARCHITECTURE.md", out)
        self.assertIn("1 file(s) flagged", out)

    def test_gate_is_cold_content_not_a_static_file_set(self):
        # Pin the doctrine: gating is driven by relocatable cold content, so a
        # long all-current ROADMAP does not gate, but any file's [x]
        # items would. There is no static GATED set to drift.
        self.assertFalse(hasattr(sizescan, "GATED"))
        self.write_text("docs/ARCHITECTURE.md", "x\n" * LONG)
        code, _ = self._run("--check")
        self.assertEqual(code, 0)          # a big note (no [x]) is not reported

    def test_json_output(self):
        self.write_text("docs/ROADMAP.md", _cold(1, 1))
        code, out = self._run("--json")
        import json
        data = json.loads(out)
        self.assertFalse(data["clean"])
        f0 = data["findings"][0]
        self.assertEqual(f0["path"].replace("\\", "/"), "docs/ROADMAP.md")
        self.assertEqual(f0["cold_items"], 1)
        self.assertTrue(f0["gated"])
        self.assertFalse({"reference", "over"} & set(f0))


class HarvestIntegrity(_TreeTest):
    """The archive-integrity gate (Mike's ruling, 2026-07-22): the named
    archive stores (*-DONE.md, *-ARCHIVE.md) record finished history, so a
    live state marker there — [ ] / [~] / a ⏳ list item — gates under
    --check. The box grammar is a work-owed tri-state: [x] means no more
    work owed (delivered, superseded, or declined — disposition in the
    item's text), so [x]-with-commentary is the ONLY resting state. The
    four situations are the principal's own taxonomy from the design."""

    # Situation 1: a top-level non-completed item in the archive.
    def test_open_item_in_archive_gates(self):
        self.write_text("docs/ROADMAP-DONE.md", "- [x] fine\n- [ ] buried\n")
        f = self.finding("docs/ROADMAP-DONE.md")
        self.assertIsNotNone(f)
        self.assertTrue(f.gated)
        self.assertEqual(f.live_items, 1)

    # Situation 2: a live parent over all-completed children (the real
    # incident: delivered, never flipped — or a parent that was only ever a
    # heading; which remedy applies is the investigate step, not the scan).
    def test_live_parent_over_done_children_gates_on_parent(self):
        self.write_text("docs/ROADMAP-DONE.md",
                        "- [ ] parent item\n"
                        "      - [x] child one DONE\n"
                        "      - [x] child two DONE\n")
        self.assertEqual(self.finding("docs/ROADMAP-DONE.md").live_items, 1)

    # Situation 3: a live parent with mixed children — every live line
    # counts, parent and children alike (a botched harvest, most likely).
    def test_live_parent_with_mixed_children_counts_each_live_line(self):
        self.write_text("docs/ROADMAP-DONE.md",
                        "- [ ] parent item\n"
                        "      - [x] child done\n"
                        "      - [ ] child open\n"
                        "      - [~] child claimed\n")
        self.assertEqual(self.finding("docs/ROADMAP-DONE.md").live_items, 3)

    # Situation 4: a stray live child under a completed parent.
    def test_live_child_under_done_parent_gates(self):
        self.write_text("docs/ROADMAP-DONE.md",
                        "- [x] parent DONE\n      - [ ] child open\n")
        self.assertEqual(self.finding("docs/ROADMAP-DONE.md").live_items, 1)

    def test_all_three_live_markers_gate(self):
        self.write_text("docs/ROADMAP-DONE.md",
                        "- [ ] open\n- [~] claimed\n- ⏳ queued review\n")
        self.assertEqual(self.finding("docs/ROADMAP-DONE.md").live_items, 3)

    def test_superseded_archives_as_x_with_disposition_note(self):
        self.write_text("docs/ROADMAP-DONE.md",
                        "- [x] old idea **dropped 2026-07-22: superseded by "
                        "the v2 design — no more work owed**\n")
        self.assertEqual(self.flagged(), [])

    def test_prose_backtick_and_fenced_mentions_do_not_fire(self):
        self.write_text("docs/ROADMAP-DONE.md",
                        "taken from the `⏳` queue by a non-author\n"
                        "prose about the [ ] state and a [~] claim\n"
                        "```\n- [ ] quoted example\n- ⏳ quoted queue item\n```\n")
        self.assertEqual(self.flagged(), [])

    def test_sessions_archive_store_also_checked(self):
        self.write_text("docs/SESSIONS-ARCHIVE.md", "- [~] stranded claim\n")
        self.assertEqual(self.finding("docs/SESSIONS-ARCHIVE.md").live_items, 1)

    # 010/220: `archivecut` cuts ROADMAP-DONE.md into one item file per entry
    # in the board's pre-split archive section, so the store is a directory
    # and every file in it, README included, holds finished history only.
    ARCHIVE_SECTION = "docs/roadmap/990-done-before-the-split"

    def test_archive_section_item_with_live_state_gates(self):
        self.write_text(f"{self.ARCHIVE_SECTION}/0010-a.md", "- [x] fine\n")
        self.write_text(f"{self.ARCHIVE_SECTION}/0020-b.md", "- [ ] reopened\n")
        f = self.finding(f"{self.ARCHIVE_SECTION}/0020-b.md")
        self.assertIsNotNone(f)
        self.assertTrue(f.gated)
        self.assertEqual(f.live_items, 1)
        self.assertIsNone(self.finding(f"{self.ARCHIVE_SECTION}/0010-a.md"))

    def test_archive_section_readme_is_checked_too(self):
        self.write_text(f"{self.ARCHIVE_SECTION}/README.md",
                        "# Done before the split\n- ⏳ queued here\n")
        self.assertEqual(
            self.finding(f"{self.ARCHIVE_SECTION}/README.md").live_items, 1)

    def test_a_live_section_item_is_not_an_archive(self):
        self.write_text("docs/roadmap/010-live/010-a.md", "- [ ] open work\n")
        self.assertEqual(self.flagged(), [])

    def test_archive_section_on_the_staged_plane(self):
        rel = f"{self.ARCHIVE_SECTION}/0010-a.md"
        self.write_text(rel, "- [~] claimed\n")
        found = []
        with mock.patch.object(sizescan, "_staged_physical_lines",
                               lambda r: sizescan._iter_physical_lines(
                                   self.tmp / r)):
            found = sizescan.scan_staged({rel: None}, self.tmp)
        self.assertEqual([f.path for f in found], [rel])
        self.assertEqual(found[0].live_items, 1)

    # HI-F1: the growth-store directory skip bounds METERING, never integrity —
    # a store inside `sessions/`, `_archive/`, etc. is checked wherever it
    # lives. Before the fix these were silently invisible and the clean banner
    # overclaimed ("archive stores hold no live markers" over files never read).
    def test_archive_store_inside_sessions_dir_still_checked(self):
        self.write_text("docs/sessions/SESSIONS-ARCHIVE.md", "- [ ] buried\n")
        f = self.finding("docs/sessions/SESSIONS-ARCHIVE.md")
        self.assertIsNotNone(f)
        self.assertTrue(f.gated)
        self.assertEqual(f.live_items, 1)

    def test_archive_store_inside_underscore_archive_dir_still_checked(self):
        self.write_text("docs/_archive/ROADMAP-DONE.md", "- [~] buried claim\n")
        self.assertEqual(
            self.finding("docs/_archive/ROADMAP-DONE.md").live_items, 1)

    def test_clean_archive_store_inside_skipped_dir_stays_silent(self):
        self.write_text("docs/_archive/ROADMAP-DONE.md", "- [x] finished\n")
        self.assertEqual(self.flagged(), [])

    # HA1: the HI-F1 bypass reaches growth-store dirs ONLY — a non-content
    # dir (vendored code, virtualenvs, VCS internals, caches) is never
    # scanned at all: a vendored package's store-named file is not this
    # repo's record, and integrity-checking it reds the build on a file the
    # repo owner doesn't own.
    def test_store_under_node_modules_never_scanned(self):
        self.write_text("node_modules/somepkg/ROADMAP-DONE.md",
                        "- [ ] vendor todo\n")
        self.assertEqual(self.flagged(), [])

    def test_store_under_venv_never_scanned(self):
        self.write_text(".venv/lib/NOTES-ARCHIVE.md", "- [~] venv claim\n")
        self.assertEqual(self.flagged(), [])

    # HI-F2: a fence still open at EOF gets no quoting immunity — the
    # swallowed tail is counted, fail-safe. A properly closed fence keeps
    # its contents quoted (the existing prose/fence test above).
    def test_unclosed_fence_does_not_swallow_live_markers(self):
        self.write_text("docs/ROADMAP-DONE.md",
                        "```\nunclosed example\n- [ ] live after stray fence\n"
                        "- [~] another\n")
        self.assertEqual(self.finding("docs/ROADMAP-DONE.md").live_items, 2)

    # HA2: one stray delimiter shifts every pairing after it — a marker
    # between the stray fence and a later legit snippet was silently cleared
    # by the tail-only fix. Unbalanced delimiters at EOF now recount the
    # whole file with fences ignored, so the buried marker surfaces.
    def test_marker_between_stray_fence_and_later_snippet_counts(self):
        self.write_text("docs/ROADMAP-DONE.md",
                        "```\n- [ ] buried real item\n```\n"
                        "ssh host uptime\n```\nprose tail\n")
        self.assertEqual(self.finding("docs/ROADMAP-DONE.md").live_items, 1)

    def test_archive_store_is_never_flagged_for_size(self):
        self.write_text("docs/ROADMAP-DONE.md", "- [x] done\n" + "x\n" * 3000)
        self.assertEqual(self.flagged(), [])

    def test_live_markers_on_the_roadmap_do_not_gate(self):
        self.write_text("docs/ROADMAP.md", _cold(n_open=3))
        self.assertEqual(self.flagged(), [])

    def test_allow_marker_exempts_archive_store(self):
        self.write_text("docs/ROADMAP-DONE.md",
                        f"<!-- {sizescan.ALLOW_MARKER}: migration in flight -->\n"
                        "- [ ] deliberately parked here\n")
        self.assertEqual(self.flagged(), [])

    def test_check_exit_contract_gates_on_archive_marker(self):
        self.write_text("docs/ROADMAP-DONE.md", "- [ ] buried\n")
        with redirect_stdout(io.StringIO()):
            self.assertEqual(
                sizescan.main(["--check", str(self.tmp), "--root", str(self.tmp)]), 1)
            self.assertEqual(
                sizescan.main([str(self.tmp), "--root", str(self.tmp)]), 0)


class UsageErrors(unittest.TestCase):
    def test_missing_path_is_error_not_pass(self):
        code = sizescan.main(["/no/such/path/xyz", "--root", "."])
        self.assertEqual(code, 2)

    def test_selftest_passes(self):
        self.assertEqual(sizescan._selftest(), 0)


class LinkedWorktreeSkipped(unittest.TestCase):
    """020/160 (E9): `_walk_files` must prune a directory whose `.git` entry
    is a regular FILE (`gitdir: <path>`, the linked-worktree/submodule
    marker) — not just one literally named `.git` that is a directory.
    Before this fix a session's own gitignored `.claude/worktrees/<name>/`
    grew into a full second checkout of the tree that the walk descended
    into anyway, double-reporting every file (measured in `faves`
    2026-08-15, the item's own reported symptom #3: sizescan double-reports
    the same files in the hook's own output)."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _found(self):
        return {str(p.relative_to(self.tmp))
                for p in sizescan._walk_files(self.tmp)}

    def test_linked_worktree_directory_is_pruned(self):
        self._write("real.txt", "content\n")
        self._write(".claude/worktrees/wt1/.git",
                    "gitdir: /elsewhere/.git/worktrees/wt1\n")
        self._write(".claude/worktrees/wt1/real.txt", "content\n")
        found = self._found()
        self.assertIn("real.txt", found)
        self.assertNotIn(".claude/worktrees/wt1/real.txt", found)
        self.assertNotIn(".claude/worktrees/wt1/.git", found)

    def test_independent_nested_repos_own_git_dir_still_pruned(self):
        """Unaffected by this fix: a nested repo whose `.git` is a
        DIRECTORY, not a linked worktree, was already excluded by the
        existing skip-dir-names rule matching the bare name `.git` at any
        depth inside it — this pins that it still holds."""
        self._write("nested/.git/objects/pack/dummy", "not real git data\n")
        self._write("nested/real.txt", "content\n")
        found = self._found()
        self.assertIn("nested/real.txt", found)
        self.assertNotIn("nested/.git/objects/pack/dummy", found)

    def test_ordinary_dotgit_file_is_treated_as_a_marker_too(self):
        """Deliberate, not a bug: the check is file-ness only, never
        content (see `_walk_files`'s comment) — a bare regular file
        literally named `.git` anywhere is treated as a worktree/submodule
        marker and prunes its parent, even holding no real `gitdir:` line
        as here. Accepted cost of the item's own stated minimum fix:
        nothing else legitimately creates a file with that exact name."""
        self._write("weird/.git", "not a real worktree marker\n")
        self._write("weird/real.txt", "content\n")
        found = self._found()
        self.assertNotIn("weird/real.txt", found)


_MARK = "sizescan" + ":allow"   # built from parts: no source line is a marker


class ScopedMarker(unittest.TestCase):
    """115/080: a header marker scoped to one kind exempts that kind only
    (AM4); since 115/270 the only kind a marker can still exempt is an archive
    store's `harvest-integrity`, so everything else it says is inert."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)

    def scan(self, marker):
        (self.tmp / "ROADMAP.md").write_text(
            f"<!-- {marker} -->\n" + _cold(n_open=5, n_done=2))
        (self.tmp / "ROADMAP-DONE.md").write_text(
            f"<!-- {marker} -->\n" + _cold(n_open=1, n_done=1))
        counts = {}
        found = {f.path: f for f in sizescan.scan_paths([self.tmp], self.tmp, counts)}
        return found, counts["files_allowed"]

    def test_size_advisory_scope_keeps_both_gates(self):
        # retired kind: read as scoped to something that no longer exists, so it
        # exempts neither the cold content nor the archive store
        found, allowed = self.scan(f"{_MARK}:size-advisory: long by design")
        hot = found["ROADMAP.md"]
        self.assertEqual((hot.cold_items, hot.gated), (2, True))
        self.assertIn("ROADMAP-DONE.md", found)
        self.assertEqual(allowed, 0)

    def test_cold_content_scope_no_longer_exempts_the_gate(self):
        # 115/270 a: it used to take the gate away; it takes nothing away
        found, _ = self.scan(f"{_MARK}:cold-content: harvested elsewhere")
        hot = found["ROADMAP.md"]
        self.assertEqual((hot.cold_items, hot.gated), (2, True))
        self.assertIn("ROADMAP-DONE.md", found)

    def test_harvest_integrity_scope_covers_only_the_archive_store(self):
        found, allowed = self.scan(f"{_MARK}:harvest-integrity: open on purpose")
        self.assertNotIn("ROADMAP-DONE.md", found)
        self.assertEqual(found["ROADMAP.md"].cold_items, 2)
        self.assertEqual(allowed, 1)       # only the store was exempted

    def test_the_unscoped_form_and_an_unknown_scope_exempt_only_the_archive_store(self):
        for marker in (f"{_MARK}: living doc", f"{_MARK}:living-doc: why"):
            found, allowed = self.scan(marker)
            self.assertEqual(set(found), {"ROADMAP.md"})   # the store is exempt
            hot = found["ROADMAP.md"]
            self.assertEqual((hot.cold_items, hot.gated), (2, True))
            self.assertEqual(allowed, 1)


class UnrecognisedScope(_TreeTest):
    """160/850 SZ1: a header marker whose scope names no kind exempts an
    archive store's integrity check as the unscoped form does. The docs said
    only an unscoped or `harvest-integrity` marker could, and the report named
    nothing, so a mistyped scope parked live work with no trace."""

    def store(self, marker):
        self.write_text("docs/ROADMAP-DONE.md",
                        f"<!-- {marker} -->\n" + _cold(n_open=1, n_done=1))

    def run_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = sizescan.main(["--check", "--json", "--root", str(self.tmp),
                                  str(self.tmp)])
        return code, json.loads(buf.getvalue())

    def test_a_mistyped_scope_still_exempts_and_is_named_and_counted(self):
        self.store(f"{_MARK}:harvest-integrty: open on purpose")
        code, doc = self.run_json()
        self.assertEqual(code, 0)                  # it exempts, as documented
        self.assertEqual(
            [{"path": "docs/ROADMAP-DONE.md", "scope": "harvest-integrty"}],
            doc["unrecognised_scopes"])
        buf = io.StringIO()
        with redirect_stdout(buf):
            sizescan.main(["--root", str(self.tmp), str(self.tmp)])
        out = buf.getvalue()
        self.assertIn("Unrecognised scope (still exempting)", out)
        self.assertIn("docs/ROADMAP-DONE.md: sizescan:allow:harvest-integrty", out)
        self.assertIn("1 file(s) by sizescan:allow header · "
                      "1 unrecognised scope(s) (read as unscoped)", out)

    def test_the_deliberate_forms_are_not_named(self):
        for marker in (f"{_MARK}: living doc",
                       f"{_MARK}:harvest-integrity: open on purpose"):
            with self.subTest(marker=marker):
                self.store(marker)
                code, doc = self.run_json()
                self.assertEqual(code, 0)
                self.assertEqual([], doc["unrecognised_scopes"])

    def test_a_retired_or_cold_scope_exempts_nothing_and_is_not_loose(self):
        self.store(f"{_MARK}:size-advisory: old")
        code, doc = self.run_json()
        self.assertEqual(code, 1)                  # the store still gates
        self.assertEqual([], doc["unrecognised_scopes"])


class Allowances(unittest.TestCase):
    """GUARDS.md rule (c) — a marker with no reason is a mention."""

    def test_bare_marker_without_reason_is_not_an_allowance(self):
        self.assertIsNone(sizescan.parse_allow("# sizescan:allow"))
        self.assertIsNone(sizescan.parse_allow("# sizescan:allow:"))

    def test_marker_with_reason_allows(self):
        self.assertEqual("", sizescan.parse_allow("# sizescan:allow: an index"))


class BoundedMemory(unittest.TestCase):
    """020/380 — applying 020/370's bounded-memory fix to sizescan. Mike's
    ruling, verbatim: "it should not matter how much it scans it should no
    have this affect". Measured BEFORE this fix (see the board item's own
    before/after table): a growth-store file (`ROADMAP-DONE.md`, deliberately
    unbounded by design — it is where harvested content is meant to
    accumulate) drove ~110 MB of peak-RSS growth for a 23 MB larger input,
    via the old `p.read_text()` + repeated `text.splitlines()` passes in
    `count_lines`/`cold_item_count`/`live_item_count` — the same
    whole-file-held-more-than-once shape secretscan's `020/370` fixed.

    Runs the real CLI as a SUBPROCESS via `memprobe.run_and_measure` and
    reads peak RSS back from the kernel — `tracemalloc` only sees the
    Python heap, not the whole OS process (see `tools/memprobe.py`).

    Content is a big archive-store file with no harvest-integrity defects
    (`_scan_file_metrics` finds nothing to flag either way), so the two runs
    differ only in how many bytes there are to read."""

    SIZESCAN = str(TOOLS_DIR / "sizescan.py")
    SMALL_BYTES = 1 * 1024 * 1024
    LARGE_BYTES = 8 * 1024 * 1024
    # Grounded in the FIX's design (`ground-numeric-limits`), not fitted to a
    # measurement, and deliberately a LITERAL here rather than a reference to
    # `sizescan._READ_CHUNK_BYTES`/`_MAX_LINE_BYTES` — this test must still
    # MEASURE a real blow-up (not just fail an AttributeError at import) if
    # ever run against the pre-fix module, which carries neither constant.
    # The only per-file state the fix's `_scan_file_metrics` ever holds is
    # one read chunk in flight (1 MiB) plus one physical line capped at 8 KiB
    # (see `sizescan._iter_physical_lines`). Both runs produce a clean
    # (unflagged) file, so growth between them should be close to zero; 8x
    # that fixed per-file state leaves generous headroom for interpreter/
    # allocator noise while staying far below what the pre-fix whole-file-read
    # code showed for this size delta (measured, while building this fix, at
    # ~110 MB for a 23 MB delta — a fact recorded for context, not what set
    # this number).
    GROWTH_BOUND_BYTES = 8 * (1 * 1024 * 1024 + 8 * 1024)

    @staticmethod
    def _build(target_bytes: int, path: Path) -> None:
        with open(path, "w") as f:
            written = 0
            i = 0
            while written < target_bytes:
                line = f"- [x] harvested item number {i} — nothing live here\n"
                f.write(line)
                written += len(line)
                i += 1

    def _peak_rss_for(self, size_bytes: int) -> int:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        docs = tmp / "docs"
        docs.mkdir()
        self._build(size_bytes, docs / "ROADMAP-DONE.md")
        # Safety (020/370's own incident: a probe thrashed the principal's
        # machine doing exactly this kind of measurement): hard-kill well
        # short of the 1 GB line, and a ceiling so a regression that
        # reintroduces catastrophic behaviour fails the test instead of
        # hanging CI.
        result = memprobe.run_and_measure(
            [sys.executable, self.SIZESCAN, "--root", str(tmp), str(tmp)],
            timeout=60, rss_limit_bytes=900 * 1024 * 1024)
        self.assertFalse(result.timed_out, "scan did not finish in time")
        self.assertFalse(result.killed_over_limit,
                         "scan exceeded the 900 MB safety limit")
        self.assertEqual(0, result.returncode,
                         "an all-[x], no-live-marker archive store must not gate")
        return result.peak_rss_bytes

    def test_peak_memory_does_not_scale_with_archive_store_size(self):
        small_peak = self._peak_rss_for(self.SMALL_BYTES)
        large_peak = self._peak_rss_for(self.LARGE_BYTES)
        growth = large_peak - small_peak
        self.assertLess(
            growth, self.GROWTH_BOUND_BYTES,
            f"peak RSS grew {growth / 1e6:.1f} MB for a "
            f"{(self.LARGE_BYTES - self.SMALL_BYTES) / 1e6:.1f} MB larger "
            f"archive store (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB) — memory is scaling with "
            "input size again (020/380).")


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
    """320/600, slice 2: `--staged` judges the INDEX copy of each roadmap or
    archive store the commit touches, whole (cold content and live state are
    properties of a whole file). Both directions pinned, plus a deletion-only
    edit, which adds no line and can still leave the file wrong."""
    MOD = sizescan
    BAD = "# Roadmap\n\n- [x] done thing\n"
    GOOD = "# Roadmap\n\n- [ ] open thing\n"

    def _check(self, *extra):
        return self._run("--check", *extra)

    def test_false_block_an_unstaged_roadmap_does_not_block(self):
        self._write("docs/ROADMAP.md", self.GOOD)
        self._write("docs/note.md", "a\n")
        self._commit("docs/ROADMAP.md", "docs/note.md")
        self._write("docs/ROADMAP.md", self.BAD)        # edited, never staged
        self._write("docs/note.md", "a\nb\n")
        self._add("docs/note.md")
        rc, out = self._check()
        self.assertEqual(0, rc, out)
        # ...and the working-tree plane still sees it, so the test is not vacuous.
        self.assertEqual(
            1, self._main("--check", "--root", str(self.repo))[0])

    def test_false_pass_a_staged_defect_fixed_on_disk_still_blocks(self):
        self._write("docs/ROADMAP.md", self.BAD)
        self._add("docs/ROADMAP.md")
        self._write("docs/ROADMAP.md", self.GOOD)       # fixed after `git add`
        rc, out = self._check()
        self.assertEqual(1, rc, out)
        self.assertIn("docs/ROADMAP.md", out)

    def test_a_staged_clean_roadmap_passes(self):
        self._write("docs/ROADMAP.md", self.GOOD)
        self._add("docs/ROADMAP.md")
        self.assertEqual(0, self._check()[0])

    def test_without_check_the_staged_run_reports_and_exits_zero(self):
        self._write("docs/ROADMAP.md", self.BAD)
        self._add("docs/ROADMAP.md")
        rc, out = self._run()
        self.assertEqual(0, rc, out)
        self.assertIn("docs/ROADMAP.md", out)

    def test_a_staged_archive_store_with_a_live_marker_blocks(self):
        self._write("docs/ROADMAP-DONE.md", "- [x] a\n- [ ] b\n")
        self._add("docs/ROADMAP-DONE.md")
        rc, out = self._check()
        self.assertEqual(1, rc, out)
        self.assertIn("docs/ROADMAP-DONE.md", out)

    def test_a_reasoned_ignore_glob_still_skips_a_staged_archive_store(self):
        """160/998 HS5 (M4): staged mode honours `.sizescanignore` for an
        archive store as tree mode does; a mutant that skipped the check here
        blocked this commit and every other test stayed green."""
        self._write(".sizescanignore",
                    "# a reasoned fixture exemption\ndocs/ROADMAP-DONE.md\n")
        self._write("docs/ROADMAP-DONE.md", "- [x] a\n- [ ] b\n")
        self._add(".sizescanignore", "docs/ROADMAP-DONE.md")
        rc, out = self._check()
        self.assertEqual(0, rc, out)

    def test_a_deletion_only_edit_is_judged_whole(self):
        # Deleting the closing fence adds no line, yet the open fence now
        # runs out unbalanced and the example [x] inside it counts as real.
        self._write("docs/ROADMAP.md", "# R\n\n```\n- [x] example\n```\n")
        self._commit("docs/ROADMAP.md")
        self._write("docs/ROADMAP.md", "# R\n\n```\n- [x] example\n")
        self._add("docs/ROADMAP.md")
        rc, out = self._check()
        self.assertEqual(1, rc, out)

    def test_a_file_the_commit_does_not_touch_is_not_judged(self):
        self._write("docs/ROADMAP.md", self.BAD)
        self._commit("docs/ROADMAP.md")                  # already wrong at HEAD
        self._write("docs/other.md", "x\n")
        self._add("docs/other.md")
        self.assertEqual(0, self._check()[0])

    def test_a_growth_store_dir_still_bounds_cold_content(self):
        self._write("docs/sessions/ROADMAP.md", self.BAD)
        self._add("docs/sessions/ROADMAP.md")
        self.assertEqual(0, self._check()[0])

    def test_a_nested_readme_is_not_a_root_only_file_candidate(self):
        self._write("docs/README.md", "# r\n- [x] done\n")
        self._add("docs/README.md")
        self.assertEqual(0, self._check()[0])

    def test_a_large_header_only_file_is_not_a_broken_pipe(self):
        # A hot-path file with no cold-content convention is read for its
        # header alone and the stream is dropped early; git is still writing a
        # blob far larger than a pipe buffer. That must read clean, not exit 2.
        self._write("README.md", "# r\n" + ("filler line\n" * 200000))
        self._add("README.md")
        rc, out = self._check()
        self.assertEqual(0, rc, out)

    def test_scope_narrows_the_staged_set(self):
        self._write("docs/ROADMAP.md", self.BAD)
        self._add("docs/ROADMAP.md")
        # A scope must name a path git knows (160/950): `elsewhere` is tracked,
        # with no roadmap staged under it, so it narrows to a clean pass.
        self._write("elsewhere/ok.md", "Fine.\n")
        self._add("elsewhere/ok.md")
        self.assertEqual(0, self._check("elsewhere")[0])
        self.assertEqual(1, self._check("docs")[0])
        self.assertEqual(1, self._check()[0])
        self.assertEqual(2, self._check("nowhere")[0])   # names nothing git knows

    def test_an_absolute_scope_is_refused_not_passed(self):
        self._write("docs/ROADMAP.md", self.BAD)
        self._add("docs/ROADMAP.md")
        self.assertEqual(2, self._check(str(self.repo / "docs"))[0])

    def test_json_mode_reports_the_staged_finding(self):
        import json
        self._write("docs/ROADMAP.md", self.BAD)
        self._add("docs/ROADMAP.md")
        rc, out = self._check("--json")
        self.assertEqual(1, rc)
        self.assertEqual("docs/ROADMAP.md", json.loads(out)["findings"][0]["path"])


class SizescanVerdict(ThreeStateVerdict, unittest.TestCase):
    """020/040: clean, all accepted and blocked are three states, two exit codes.
    `--check` is what gives sizescan an exit 1; the verdict does not need it."""
    module = sizescan
    NAME = "sizescan"
    BLOCKED_HEAD = "⚠ sizescan"
    CLEAN = {"docs/ROADMAP.md": "- [ ] open\n"}
    EXCUSED = {"docs/ROADMAP-DONE.md":
               "<!-- sizescan:allow: an index, no live work -->\n- [ ] open\n"}
    LIVE = {"docs/ROADMAP.md": "- [ ] open\n- [x] done\n"}

    def argv(self, root):
        return ["--check", "--root", str(root), str(root)]

    def test_an_ignored_file_makes_the_run_accepted(self):
        files = {"docs/ROADMAP-DONE.md": "- [ ] open\n",
                 ".sizescanignore":
                     "# a reasoned exemption\ndocs/ROADMAP-DONE.md\n"}
        rc, out = self.run_scan(files)
        self.assertEqual(0, rc)
        self.assertIn("1 file(s) by .sizescanignore", out.splitlines()[0])

    def test_a_flagged_file_is_blocked_in_the_verdict_without_check(self):
        root = self.build(self.LIVE)
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sizescan.main(["--root", str(root), "--json", str(root)])
        doc = json.loads(buf.getvalue())
        self.assertEqual((0, "blocked", False),
                         (rc, doc["verdict"], doc["clean"]))

    def test_an_inert_hatch_alone_is_not_an_excuse(self):
        # A hatch that exempts nothing is named elsewhere; it is not accepted.
        files = {"docs/ROADMAP.md": "<!-- sizescan:allow: nothing -->\n- [ ] open\n"}
        rc, doc = self.run_json(files)
        self.assertEqual((0, "clean", 0), (rc, doc["verdict"], doc["accepted"]))


if __name__ == "__main__":
    unittest.main()
