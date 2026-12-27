"""Stdlib-only tests for stampscan (no pytest needed): `python3 -m unittest`."""

import os
import shutil
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

try:
    from . import memprobe
except ImportError:
    import memprobe

try:
    # `python3 -m unittest tools.test_stampscan` from the repo root — tools/
    # is a namespace package (no __init__.py needed), so this is a proper
    # package-relative import (matches datescan's DSR7 wart).
    from . import stampscan as ss
except ImportError:
    # `cd tools && python3 -m unittest test_stampscan` (or `discover -s
    # tools`, what CI uses) — no parent package in scope, so fall back to
    # the plain top-level import.
    import stampscan as ss

from test_support_verdict import ThreeStateVerdict


def _parent_text(region_lines, region="floor"):
    return ("# Parent\n\nSome prose above.\n\n"
            f"<!-- {region}:begin -->\n"
            + "\n".join(region_lines) + "\n"
            f"<!-- {region}:end -->\n\nSome prose below.\n")


def _child_text(payload_lines, source="docs/PARENT.md", region="floor",
                 narrow=None):
    attrs = f"source={source} region={region}"
    if narrow is not None:
        attrs += f" narrow={narrow}"
    return (f"<!-- stamp:begin {attrs} -->\n"
            + "\n".join(payload_lines) + "\n"
            "<!-- stamp:end -->\n")


def _write(tmp, rel, text):
    p = tmp / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


class ExtractRegion(unittest.TestCase):
    def test_extracts_lines_between_markers(self):
        text = _parent_text(["a", "b", "c"])
        self.assertEqual(["a", "b", "c"], ss.extract_region(text, "floor"))

    def test_missing_region_returns_none(self):
        text = _parent_text(["a", "b"], region="floor")
        self.assertIsNone(ss.extract_region(text, "other"))

    def test_missing_end_returns_none(self):
        text = "<!-- floor:begin -->\na\nb\n"
        self.assertIsNone(ss.extract_region(text, "floor"))

    def test_fenced_presentation_is_stripped(self):
        text = ("<!-- floor:begin -->\n"
                "```markdown\n"
                "a\nb\nc\n"
                "```\n"
                "<!-- floor:end -->\n")
        self.assertEqual(["a", "b", "c"], ss.extract_region(text, "floor"))

    def test_tilde_fence_is_stripped(self):
        text = ("<!-- floor:begin -->\n"
                "~~~\na\nb\n~~~\n"
                "<!-- floor:end -->\n")
        self.assertEqual(["a", "b"], ss.extract_region(text, "floor"))

    def test_no_fence_left_untouched(self):
        text = _parent_text(["a", "b"])
        self.assertEqual(["a", "b"], ss.extract_region(text, "floor"))


class FindStampBlocks(unittest.TestCase):
    def test_single_block(self):
        text = _child_text(["a", "b"])
        blocks, malformed = ss.find_stamp_blocks("t.md", text)
        self.assertEqual([], malformed)
        self.assertEqual(1, len(blocks))
        self.assertEqual("docs/PARENT.md", blocks[0].source)
        self.assertEqual("floor", blocks[0].region)
        self.assertIsNone(blocks[0].narrow)
        self.assertEqual(["a", "b"], blocks[0].payload)

    def test_narrow_attribute_captured(self):
        text = _child_text(["a"], narrow="repo-specific-reason")
        blocks, _ = ss.find_stamp_blocks("t.md", text)
        self.assertEqual("repo-specific-reason", blocks[0].narrow)

    def test_unterminated_stamp_is_malformed(self):
        text = "<!-- stamp:begin source=x.md region=floor -->\na\nb\n"
        blocks, malformed = ss.find_stamp_blocks("t.md", text)
        self.assertEqual([], blocks)
        self.assertEqual(1, len(malformed))
        self.assertEqual("malformed", malformed[0].kind)

    def test_nested_begin_is_malformed(self):
        text = ("<!-- stamp:begin source=x.md region=floor -->\n"
                "a\n"
                "<!-- stamp:begin source=y.md region=other -->\n"
                "b\n"
                "<!-- stamp:end -->\n")
        blocks, malformed = ss.find_stamp_blocks("t.md", text)
        self.assertEqual(1, len(malformed))
        self.assertEqual(1, len(blocks))  # the second (innermost) closes cleanly

    def test_stray_end_is_malformed(self):
        text = "prose\n<!-- stamp:end -->\nmore prose\n"
        blocks, malformed = ss.find_stamp_blocks("t.md", text)
        self.assertEqual([], blocks)
        self.assertEqual(1, len(malformed))

    def test_no_stamps_no_blocks_no_malformed(self):
        blocks, malformed = ss.find_stamp_blocks("t.md", "just prose\nnothing here\n")
        self.assertEqual([], blocks)
        self.assertEqual([], malformed)

    def test_allow_marker_on_begin_line(self):
        text = ("<!-- stamp:begin source=x.md region=floor -->"
                "  <!-- stampscan:allow: migrating -->\n"
                "a\n<!-- stamp:end -->\n")
        blocks, _ = ss.find_stamp_blocks("t.md", text)
        self.assertTrue(blocks[0].allow)

    def test_allow_marker_in_payload(self):
        text = ("<!-- stamp:begin source=x.md region=floor -->\n"
                "a  <!-- stampscan:allow: migrating -->\nb\n"
                "<!-- stamp:end -->\n")
        blocks, _ = ss.find_stamp_blocks("t.md", text)
        self.assertTrue(blocks[0].allow)

    def test_no_allow_marker_false(self):
        text = _child_text(["a", "b"])
        blocks, _ = ss.find_stamp_blocks("t.md", text)
        self.assertFalse(blocks[0].allow)


class CodeContextBlindness(unittest.TestCase):
    """2026-07-26 cold pass ST1/ST7 — the wiring blocker. A document that
    merely DOCUMENTS the marker syntax is not a stamp. Markers are recognised
    only outside fenced code blocks and outside inline `code spans`, and both
    markers are anchored at line start."""

    def test_fenced_marker_pair_is_not_a_stamp(self):
        text = ("# How stamps work\n\n"
                "```markdown\n"
                "<!-- stamp:begin source=docs/PARENT.md region=floor -->\n"
                "...the inlined block...\n"
                "<!-- stamp:end -->\n"
                "```\n")
        blocks, malformed = ss.find_stamp_blocks("t.md", text)
        self.assertEqual([], blocks)
        self.assertEqual([], malformed)

    def test_tilde_fenced_marker_pair_is_not_a_stamp(self):
        text = ("~~~\n"
                "<!-- stamp:begin source=x.md region=floor -->\n"
                "<!-- stamp:end -->\n"
                "~~~\n")
        blocks, malformed = ss.find_stamp_blocks("t.md", text)
        self.assertEqual([], blocks)
        self.assertEqual([], malformed)

    def test_inline_code_mention_of_end_marker_is_not_a_stray_end(self):
        """The exact shape that reddened the floor: a brief writing
        `` `<!-- stamp:end -->` `` in prose used to read as a stray end."""
        text = "The closer is `<!-- stamp:end -->`, written on its own line.\n"
        blocks, malformed = ss.find_stamp_blocks("t.md", text)
        self.assertEqual([], blocks)
        self.assertEqual([], malformed)

    def test_inline_code_mention_of_begin_marker_is_not_a_stamp(self):
        text = "Open with `<!-- stamp:begin source=x region=y -->` at line start.\n"
        blocks, malformed = ss.find_stamp_blocks("t.md", text)
        self.assertEqual([], blocks)
        self.assertEqual([], malformed)

    def test_end_marker_is_anchored_at_line_start(self):
        """ST7: an end marker trailing other content no longer closes a
        stamp — the compromise that forced the unanchored regex is gone."""
        text = ("<!-- stamp:begin source=x.md region=floor -->\n"
                "a\n"
                "---<!-- stamp:end -->\n")
        blocks, malformed = ss.find_stamp_blocks("t.md", text)
        self.assertEqual([], blocks)
        self.assertEqual(1, len(malformed))
        self.assertIn("never closed", malformed[0].detail)

    def test_stripped_lines_still_enter_the_payload_verbatim(self):
        """Recognition-only: a payload line carrying a code span or a whole
        fenced example is compared character for character, unchanged."""
        text = ("<!-- stamp:begin source=x.md region=floor -->\n"
                "run `python3 tools/floor.py --plane ci`\n"
                "```sh\n"
                "echo hi\n"
                "```\n"
                "<!-- stamp:end -->\n")
        blocks, malformed = ss.find_stamp_blocks("t.md", text)
        self.assertEqual([], malformed)
        self.assertEqual(
            ["run `python3 tools/floor.py --plane ci`",
             "```sh", "echo hi", "```"],
            blocks[0].payload)

    def test_documented_syntax_in_a_real_scan_is_clean(self):
        import shutil
        import tempfile
        tmp = ss.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        _write(tmp, "docs/about.md",
               "Wrap the block in `<!-- stamp:begin ... -->` and "
               "`<!-- stamp:end -->`.\n\n"
               "```markdown\n"
               "<!-- stamp:begin source=docs/GONE.md region=floor -->\n"
               "<!-- stamp:end -->\n"
               "```\n")
        self.assertEqual([], ss.scan_paths([tmp / "docs"], tmp))


class OrderedSubsequence(unittest.TestCase):
    def test_equal_is_subsequence(self):
        self.assertTrue(ss._is_ordered_subsequence(["a", "b"], ["a", "b"]))

    def test_proper_subset_in_order(self):
        self.assertTrue(ss._is_ordered_subsequence(["a", "c"], ["a", "b", "c"]))

    def test_reordered_not_subsequence(self):
        self.assertFalse(ss._is_ordered_subsequence(["c", "a"], ["a", "b", "c"]))

    def test_extra_line_not_subsequence(self):
        self.assertFalse(ss._is_ordered_subsequence(["a", "x", "b"], ["a", "b"]))

    def test_empty_is_subsequence_of_anything(self):
        self.assertTrue(ss._is_ordered_subsequence([], ["a", "b"]))


class EvaluateBlock(unittest.TestCase):
    """The core disposition matrix: identical / legitimate-narrow /
    silent-drop / contradiction / allow-skip."""

    def _block(self, payload, narrow=None, allow=False):
        return ss.StampBlock(path="t.md", line=1, source="p.md",
                              region="floor", narrow=narrow,
                              payload=payload, allow=allow)

    def test_identical_is_clean(self):
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(self._block(["a", "b", "c"]), canonical)
        self.assertEqual("identical", f.kind)

    def test_trailing_whitespace_ignored_for_identical(self):
        canonical = ["a  ", "b"]
        f = ss.evaluate_block(self._block(["a", "b   "]), canonical)
        self.assertEqual("identical", f.kind)

    def test_legitimate_narrow_declared_subset(self):
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(
            self._block(["a", "c"], narrow="dropping-b-deliberately"),
            canonical)
        self.assertEqual("narrow", f.kind)

    def test_silent_drop_without_narrow_is_drift(self):
        # The exact same subset shape as the legitimate-narrow case above,
        # but with no narrow= declared — this is the load-bearing
        # distinction this scanner makes (see module header).
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(self._block(["a", "c"]), canonical)
        self.assertEqual("drift", f.kind)

    def test_contradiction_reworded_line_is_drift(self):
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(self._block(["a", "B REWORDED", "c"]), canonical)
        self.assertEqual("drift", f.kind)

    def test_contradiction_with_narrow_declared_still_drift(self):
        # Declaring narrow= does not excuse an actual addition/reword — only
        # a genuine ordered subset counts as "legitimate".
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(
            self._block(["a", "B REWORDED", "c"], narrow="anything"),
            canonical)
        self.assertEqual("drift", f.kind)

    def test_added_line_is_drift(self):
        canonical = ["a", "b"]
        f = ss.evaluate_block(self._block(["a", "b", "c"]), canonical)
        self.assertEqual("drift", f.kind)

    def test_reordered_lines_is_drift(self):
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(self._block(["c", "a", "b"]), canonical)
        self.assertEqual("drift", f.kind)

    def test_empty_payload_with_narrow_is_drift(self):
        """ST2, ruled 2026-08-04: narrowing to NOTHING is not a narrowing —
        one token must not vacate a whole inlined floor and report clean."""
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(
            self._block([], narrow="we-dropped-everything"), canonical)
        self.assertEqual("drift", f.kind)
        self.assertIn("0 of 3", f.detail)

    def test_empty_payload_without_narrow_is_drift(self):
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(self._block([]), canonical)
        self.assertEqual("drift", f.kind)

    def test_blank_only_payload_with_narrow_is_drift(self):
        """The boundary is what SURVIVES normalisation — a payload of blank
        lines trims to empty and must not slip past as a narrow."""
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(self._block(["", "   ", ""], narrow="x"),
                              canonical)
        self.assertEqual("drift", f.kind)

    def test_genuine_partial_narrow_still_passes(self):
        """The other direction of ST2: keeping ONE canonical line, in order,
        with a declared reason, is still a legitimate narrow."""
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(self._block(["b"], narrow="only-b-applies-here"),
                              canonical)
        self.assertEqual("narrow", f.kind)
        self.assertIn("1 of 3", f.detail)

    def test_empty_child_against_empty_canonical_is_identical(self):
        """An empty canonical region genuinely has nothing to keep — that is
        equality, not a vacated floor."""
        f = ss.evaluate_block(self._block([], narrow="x"), [])
        self.assertEqual("identical", f.kind)

    def test_allow_marker_skips_regardless_of_content(self):
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(
            self._block(["x", "y", "z"], allow=True), canonical)
        self.assertEqual("skipped", f.kind)


class FloorIsVerbatim(unittest.TestCase):
    """Board 115/030, ruled 2026-09-19: "Floor copy verbatim." The one
    canonical (source, region) pair — docs/method/PROPAGATION.md's `floor`
    region — carries no legitimate narrowing at all: `narrow=` on a genuine
    ordered subset reds there exactly like an undeclared silent drop.
    Non-floor regions (including ones merely NAMED "floor", as the rest of
    this test suite's fixtures are) are unaffected."""

    def _floor_block(self, payload, narrow=None):
        return ss.StampBlock(path="t.md", line=1, source=ss.FLOOR_SOURCE,
                              region=ss.FLOOR_REGION, narrow=narrow,
                              payload=payload, allow=False)

    def test_floor_narrow_declared_subset_is_drift(self):
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(
            self._floor_block(["a", "c"], narrow="dropping-b-deliberately"),
            canonical)
        self.assertEqual("drift", f.kind)
        self.assertIn("narrow=", f.detail)
        self.assertIn("verbatim", f.detail)

    def test_floor_verbatim_copy_is_identical(self):
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(self._floor_block(["a", "b", "c"]), canonical)
        self.assertEqual("identical", f.kind)

    def test_floor_compressed_without_narrow_is_drift(self):
        """A silent drop on the floor was already red before this change —
        confirm it still is."""
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(self._floor_block(["a", "c"]), canonical)
        self.assertEqual("drift", f.kind)

    def test_floor_reworded_line_is_drift_regardless_of_narrow(self):
        """A genuine reword/compression (not an ordered subsequence) was
        already red before this change — confirm it still is, narrow= or
        not."""
        canonical = ["a", "b", "c"]
        f = ss.evaluate_block(
            self._floor_block(["a", "b, compressed", "c"], narrow="x"),
            canonical)
        self.assertEqual("drift", f.kind)

    def test_floor_identified_by_pair_not_region_name_alone(self):
        """A block merely NAMED region="floor" but pointing at an unrelated
        source is not the atelier safety floor — today's narrow= pass
        behaviour is unaffected. (This is what every other fixture in this
        file already relies on: they default to region="floor" as a generic
        example name, unconnected to PROPAGATION.md.)"""
        canonical = ["a", "b", "c"]
        block = ss.StampBlock(path="t.md", line=1, source="docs/PARENT.md",
                              region="floor", narrow="dropping-b-deliberately",
                              payload=["a", "c"], allow=False)
        self.assertFalse(ss._is_floor_block(block))
        f = ss.evaluate_block(block, canonical)
        self.assertEqual("narrow", f.kind)

    def test_floor_identified_by_pair_not_source_alone(self):
        """Conversely, the right source with a DIFFERENT region name is not
        the floor either — the pair, not either half alone, is the key."""
        block = ss.StampBlock(path="t.md", line=1, source=ss.FLOOR_SOURCE,
                              region="other-region", narrow="x",
                              payload=["a", "c"], allow=False)
        self.assertFalse(ss._is_floor_block(block))
        f = ss.evaluate_block(block, ["a", "b", "c"])
        self.assertEqual("narrow", f.kind)


class FloorAllowAndIdentity(unittest.TestCase):
    """160/340 FV1 and FV2 (the principal, 2026-11-09: an allow-marker may not
    switch off the exact-copy check inside the stamped floor region).

    FV1: the floor is identified by the FILE its `source=` resolves to, so a
    respelling of the path cannot turn the floor's rule into a generic
    `narrow=` pass. FV2: a `stampscan:allow` marker inside a floor stamp is
    ignored, and the footer never offers `narrow=` or the marker as a way out
    of a floor red."""

    FLOOR = ss.FLOOR_SOURCE

    def setUp(self):
        self.tmp = ss.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        _write(self.tmp, self.FLOOR, _parent_text(["a", "b", "c"]))

    def _child(self, payload, source=None, narrow=None, allow=False):
        attrs = f"source={source or self.FLOOR} region=floor"
        if narrow is not None:
            attrs += f" narrow={narrow}"
        begin = f"<!-- stamp:begin {attrs} -->"
        if allow:
            begin += " <!-- stampscan:allow: a reason -->"
        _write(self.tmp, "docs/child.md",
               begin + "\n" + "\n".join(payload) + "\n<!-- stamp:end -->\n")
        return ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)

    # --- FV2 ---------------------------------------------------------------

    def test_an_allow_marker_does_not_skip_a_narrowed_floor(self):
        found = self._child(["a", "c"], allow=True)
        self.assertEqual(["drift"], [f.kind for f in found])
        self.assertTrue(found[0].floor)
        self.assertIn("allow", found[0].detail)
        self.assertIn("ignored", found[0].detail)

    def test_an_allow_marker_does_not_skip_a_reworded_floor(self):
        found = self._child(["a", "b, tweaked", "c"], allow=True)
        self.assertEqual(["drift"], [f.kind for f in found])

    def test_an_allow_marker_on_an_exact_copy_is_compared_not_skipped(self):
        found = self._child(["a", "b", "c"], allow=True)
        self.assertEqual(["identical"], [f.kind for f in found])
        self.assertIn("ignored", found[0].detail)

    def test_an_allow_marker_still_skips_a_non_floor_stamp(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md",
               "<!-- stamp:begin source=docs/PARENT.md region=floor -->"
               " <!-- stampscan:allow: a reason -->\nz\n<!-- stamp:end -->\n")
        found = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["skipped"], [f.kind for f in found])
        self.assertFalse(found[0].floor)

    def test_a_floor_red_never_recommends_the_excuse_it_refused(self):
        for payload, narrow in ((["a", "c"], None), (["a", "c"], "why"),
                                (["a", "b, tweaked", "c"], None)):
            with self.subTest(payload=payload, narrow=narrow):
                found = self._child(payload, narrow=narrow)
                out = ss.render_human(found)
                self.assertIn("✗ stampscan", out)
                self.assertNotIn("add `narrow=", out)
                self.assertNotIn("A deliberate exemption", out)
                self.assertNotIn("append '<!--", out)
                self.assertIn("word for word", out)

    def test_a_non_floor_red_keeps_its_footer(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md", _child_text(["a"]))
        out = ss.render_human(ss.scan_paths([self.tmp / "docs" / "child.md"],
                                            self.tmp))
        self.assertIn("add `narrow=<reason>`", out)
        self.assertIn("A deliberate exemption", out)
        self.assertNotIn("floor drift", out)

    def test_a_mixed_run_prints_both_footers(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/other.md", _child_text(["a"]))
        self._child(["a", "c"])
        out = ss.render_human(ss.scan_paths([self.tmp / "docs"], self.tmp))
        self.assertIn("A deliberate exemption", out)
        self.assertIn("A floor drift", out)

    def test_the_cover_switch_counts_a_floor_stamp_with_an_allow_marker(self):
        """It is compared now, so it is cover; before FV2 it was skipped and
        did not count."""
        found = self._child(["a", "b", "c"], allow=True)
        self.assertTrue(ss._is_floor_block_finding(found[0]))
        self.assertEqual("identical", found[0].kind)

    # --- FV1 ---------------------------------------------------------------

    SPELLINGS = ("./docs/method/PROPAGATION.md",
                 "docs//method/PROPAGATION.md",
                 "docs/./method/PROPAGATION.md",
                 "docs/method/../method/PROPAGATION.md",
                 "docs/method/sub/../PROPAGATION.md")

    def test_a_respelled_floor_source_is_still_the_floor(self):
        (self.tmp / "docs/method/sub").mkdir()
        for source in self.SPELLINGS:
            with self.subTest(source=source):
                found = self._child(["a", "c"], source=source, narrow="why")
                self.assertEqual(["drift"], [f.kind for f in found])
                self.assertTrue(found[0].floor)

    def test_a_respelled_floor_source_with_an_allow_marker_is_still_compared(self):
        found = self._child(["a", "c"], source="./docs/method/PROPAGATION.md",
                            allow=True)
        self.assertEqual(["drift"], [f.kind for f in found])

    def test_a_case_folded_spelling_is_the_floor_where_the_filesystem_agrees(self):
        folded = "docs/METHOD/propagation.md"
        if not (self.tmp / folded).exists():
            self.skipTest("a case-sensitive filesystem: the spelling does not "
                          "resolve, so it is a missing-source error instead")
        found = self._child(["a", "c"], source=folded, narrow="why")
        self.assertEqual(["drift"], [f.kind for f in found])

    def test_a_copy_that_is_not_the_floor_file_keeps_the_generic_rule(self):
        """The pair is the file, not the region name: `region=floor` against
        the child's own copy elsewhere is an ordinary stamp (FV5 / v12)."""
        _write(self.tmp, "docs/OWN.md", _parent_text(["a", "b", "c"]))
        found = self._child(["a", "c"], source="docs/OWN.md", narrow="why")
        self.assertEqual(["narrow"], [f.kind for f in found])
        self.assertFalse(found[0].floor)

    def test_the_floor_file_with_another_region_name_is_not_the_floor(self):
        _write(self.tmp, self.FLOOR,
               _parent_text(["a", "b", "c"]) +
               "<!-- other:begin -->\nx\ny\n<!-- other:end -->\n")
        _write(self.tmp, "docs/child.md",
               "<!-- stamp:begin source=" + self.FLOOR + " region=other "
               "narrow=why -->\nx\n<!-- stamp:end -->\n")
        found = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["narrow"], [f.kind for f in found])

    def test_a_tree_with_no_floor_file_has_no_floor_stamp(self):
        (self.tmp / self.FLOOR).unlink()
        _write(self.tmp, "docs/OWN.md", _parent_text(["a", "b", "c"]))
        found = self._child(["a", "c"], source="docs/OWN.md", narrow="why")
        self.assertEqual(["narrow"], [f.kind for f in found])


class ScanPaths(unittest.TestCase):
    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ss.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def test_identical_pair_is_clean(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md", _child_text(["a", "b"]))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["identical"], [f.kind for f in findings])

    def test_missing_source_is_config_error(self):
        _write(self.tmp, "docs/child.md",
               _child_text(["a"], source="docs/NOPE.md"))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["missing-source"], [f.kind for f in findings])

    def test_a_nul_in_the_source_is_a_config_error_not_a_traceback(self):
        """FV9 (160/340)."""
        _write(self.tmp, "docs/child.md",
               _child_text(["a"], source="docs/NO\0PE.md"))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["missing-source"], [f.kind for f in findings])

    def test_missing_region_is_config_error(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a"], region="floor"))
        _write(self.tmp, "docs/child.md",
               _child_text(["a"], region="nonexistent"))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["missing-region"], [f.kind for f in findings])

    def test_ignorefile_exempts_path(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md", _child_text(["a"]))  # silent drop
        findings = ss.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual(["drift"], [f.kind for f in findings])
        _write(self.tmp, ".stampscanignore", "# a reasoned fixture exemption\ndocs/child.md\n")
        findings = ss.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual([], findings)

    def test_non_markdown_files_skipped(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a"]))
        _write(self.tmp, "docs/child.txt", _child_text(["a", "b"]))
        findings = ss.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual([], findings)

    def test_traversal_source_is_a_config_error(self):
        """ST4: `root / source` accepts `../`. A stamp may only point at a
        file inside the scanned tree."""
        outside = self.tmp.parent / f"{self.tmp.name}-outside"
        outside.mkdir()
        self.addCleanup(lambda: __import__("shutil").rmtree(
            outside, ignore_errors=True))
        (outside / "SECRET.md").write_text(_parent_text(["TOP-SECRET-LINE"]))
        _write(self.tmp, "docs/child.md",
               _child_text(["x"], source=f"../{outside.name}/SECRET.md"))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["unconfined-source"], [f.kind for f in findings])
        # And nothing from the out-of-root file is echoed back.
        self.assertNotIn("TOP-SECRET-LINE", findings[0].detail)

    def test_absolute_source_is_a_config_error(self):
        """pathlib silently DISCARDS the root for an absolute right-hand
        side, so this escaped without ever looking like traversal."""
        outside = self.tmp.parent / f"{self.tmp.name}-abs"
        outside.mkdir()
        self.addCleanup(lambda: __import__("shutil").rmtree(
            outside, ignore_errors=True))
        (outside / "SECRET.md").write_text(_parent_text(["a"]))
        _write(self.tmp, "docs/child.md",
               _child_text(["a"], source=str(outside / "SECRET.md")))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["unconfined-source"], [f.kind for f in findings])

    def test_in_root_source_still_resolves(self):
        """The confinement check must not break the ordinary case, including
        a source reached by a path with a `..` segment that stays inside."""
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md",
               _child_text(["a", "b"], source="docs/sub/../PARENT.md"))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["identical"], [f.kind for f in findings])

    def test_multiple_stamps_same_source_cached_and_evaluated(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child1.md", _child_text(["a", "b"]))
        _write(self.tmp, "docs/child2.md", _child_text(["a"]))  # silent drop
        findings = ss.scan_paths([self.tmp / "docs"], self.tmp)
        kinds = sorted(f.kind for f in findings)
        self.assertEqual(["drift", "identical"], kinds)

    def test_real_floor_pair_with_narrow_reds_end_to_end(self):
        """The full scan_paths path (source resolution + region extraction),
        not just evaluate_block in isolation, against the real
        docs/method/PROPAGATION.md path stampscan resolves in production."""
        _write(self.tmp, "docs/method/PROPAGATION.md", _parent_text(["a", "b", "c"]))
        _write(self.tmp, "docs/child.md",
               _child_text(["a", "c"], source="docs/method/PROPAGATION.md",
                           narrow="dropping-b"))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["drift"], [f.kind for f in findings])

    def test_real_floor_pair_verbatim_is_clean_end_to_end(self):
        _write(self.tmp, "docs/method/PROPAGATION.md", _parent_text(["a", "b", "c"]))
        _write(self.tmp, "docs/child.md",
               _child_text(["a", "b", "c"], source="docs/method/PROPAGATION.md"))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["identical"], [f.kind for f in findings])


class MainCli(unittest.TestCase):
    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ss.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _main(self, argv):
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            return ss.main(argv)

    def test_clean_scan_exits_zero(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md", _child_text(["a", "b"]))
        self.assertEqual(
            0, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_drift_without_warn_exits_one(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md", _child_text(["a"]))  # silent drop
        self.assertEqual(
            1, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_drift_with_warn_exits_zero(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md", _child_text(["a"]))  # silent drop
        self.assertEqual(
            0, self._main(["--warn", "--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_config_error_exits_two_without_warn(self):
        _write(self.tmp, "docs/child.md",
               _child_text(["a"], source="docs/NOPE.md"))
        self.assertEqual(
            2, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_config_error_exits_two_even_with_warn(self):
        # The fail-safe property under test: --warn must NEVER downgrade a
        # config error (a broken scan is not a pass).
        _write(self.tmp, "docs/child.md",
               _child_text(["a"], source="docs/NOPE.md"))
        self.assertEqual(
            2, self._main(["--warn", "--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_unconfined_source_exits_two_even_with_warn(self):
        outside = self.tmp.parent / f"{self.tmp.name}-cli"
        outside.mkdir()
        self.addCleanup(lambda: __import__("shutil").rmtree(
            outside, ignore_errors=True))
        (outside / "SECRET.md").write_text(_parent_text(["a"]))
        _write(self.tmp, "docs/child.md",
               _child_text(["a"], source=f"../{outside.name}/SECRET.md"))
        self.assertEqual(
            2, self._main(["--warn", "--root", str(self.tmp),
                           str(self.tmp / "docs")]))

    def test_empty_narrow_drift_exits_one_without_warn(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md",
               _child_text([], narrow="dropped-the-lot"))
        self.assertEqual(
            1, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_nonexistent_scan_path_is_config_error(self):
        self.assertEqual(
            2, self._main(["--root", str(self.tmp), str(self.tmp / "gone")]))

    def test_nonexistent_root_is_config_error(self):
        self.assertEqual(
            2, self._main(["--root", str(self.tmp / "gone-root")]))

    def test_no_stamps_found_is_clean(self):
        _write(self.tmp, "docs/note.md", "just ordinary prose\n")
        self.assertEqual(
            0, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_json_output_is_valid(self):
        import contextlib
        import io
        import json as json_mod
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md", _child_text(["a", "b"]))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ss.main(["--json", "--root", str(self.tmp), str(self.tmp / "docs")])
        self.assertEqual(0, code)
        data = json_mod.loads(buf.getvalue())
        self.assertTrue(data["clean"])
        self.assertEqual(1, len(data["findings"]))

    def test_defaults_to_docs_subdir(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md", _child_text(["a"]))  # silent drop, inside docs
        _write(self.tmp, "README.md",
               _child_text(["x"], source="docs/PARENT.md"))  # outside docs, must be ignored by default scope
        self.assertEqual(1, self._main(["--root", str(self.tmp)]))


class RenderHuman(unittest.TestCase):
    def _note(self, path, kind="identical"):
        return ss.Finding(path, 1, kind, "p.md", "floor", "detail")

    def test_note_kinds_are_de_duplicated(self):
        """ST6c: the summary names WHICH dispositions occurred, not one
        repeat per block — 'identical, identical, identical' was noise."""
        out = ss.render_human([self._note("a.md"), self._note("b.md"),
                               self._note("c.md")])
        self.assertIn("(3 note(s): identical)", out)

    def test_distinct_note_kinds_all_named(self):
        out = ss.render_human([self._note("a.md", "identical"),
                               self._note("b.md", "narrow"),
                               self._note("c.md", "narrow")])
        self.assertIn("(3 note(s): identical, narrow)", out)


class CanonicalSideCodeContext(unittest.TestCase):
    """SD1 (ruled 2026-08-06): region extraction reads the same code-stripped
    view the stamp-marker hunt does. A fenced EXAMPLE of the region markers
    above the real region used to bind first — an identical copy then read
    as drift against the example's text."""

    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ss.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def test_fenced_example_above_real_region_does_not_bind(self):
        _write(self.tmp, "docs/PARENT.md",
               "# Parent\n\nHow to mark a region:\n\n"
               "```markdown\n"
               "<!-- floor:begin -->\nEXAMPLE TEXT ONLY\n<!-- floor:end -->\n"
               "```\n\nThe real region:\n\n"
               "<!-- floor:begin -->\n- real one\n- real two\n<!-- floor:end -->\n")
        _write(self.tmp, "docs/child.md", _child_text(["- real one", "- real two"]))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["identical"], [f.kind for f in findings])

    def test_inline_code_mention_of_region_marker_does_not_bind(self):
        _write(self.tmp, "docs/PARENT.md",
               "The pair is `<!-- floor:begin -->` and `<!-- floor:end -->`.\n\n"
               "<!-- floor:begin -->\n- real one\n<!-- floor:end -->\n")
        _write(self.tmp, "docs/child.md", _child_text(["- real one"]))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["identical"], [f.kind for f in findings])

    def test_region_only_inside_a_fence_is_missing(self):
        # The must-fail direction: markers that exist ONLY as a fenced
        # example resolve nothing — fail-safe config error, not a match
        # against example text.
        _write(self.tmp, "docs/PARENT.md",
               "```markdown\n"
               "<!-- floor:begin -->\nEXAMPLE\n<!-- floor:end -->\n"
               "```\n")
        _write(self.tmp, "docs/child.md", _child_text(["EXAMPLE"]))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["missing-region"], [f.kind for f in findings])

    def test_fenced_presentation_of_region_content_still_extracts(self):
        # The live PROPAGATION.md shape must keep working: markers outside a
        # fence, content inside it — the fence is presentational and
        # stripped, the content extracts verbatim.
        _write(self.tmp, "docs/PARENT.md",
               "<!-- floor:begin -->\n```\n- real one\n- real two\n```\n"
               "<!-- floor:end -->\n")
        _write(self.tmp, "docs/child.md", _child_text(["- real one", "- real two"]))
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["identical"], [f.kind for f in findings])


class NarrowReason(unittest.TestCase):
    """SD4 (ruled 2026-08-06): a whitespace-only `narrow=` is not a
    declaration."""

    def test_whitespace_only_narrow_is_not_a_declaration(self):
        m = ss._STAMP_BEGIN_RX.match(
            "<!-- stamp:begin source=docs/P.md region=floor narrow= -->")
        self.assertIsNotNone(m)          # the marker still parses…
        self.assertIsNone(ss._narrow_of(m))  # …the declaration is void

    def test_real_narrow_reason_still_parses(self):
        m = ss._STAMP_BEGIN_RX.match(
            "<!-- stamp:begin source=docs/P.md region=floor narrow=repo-x omits it -->")
        self.assertEqual("repo-x omits it", ss._narrow_of(m))

    def test_a_long_run_of_spaces_in_the_reason_is_linear(self):
        """FK4 (160/997): the run was rescanned from each of its own spaces.
        40,000 of them took seven seconds in every child's hook."""
        import time
        head = "<!-- stamp:begin source=docs/P.md region=floor narrow="
        gap = " " * 200_000
        start = time.perf_counter()
        self.assertIsNone(ss._STAMP_BEGIN_RX.match(head + "a" + gap + "b"))
        m = ss._STAMP_BEGIN_RX.match(head + "a" + gap + "b" + gap + "-->")
        self.assertLess(time.perf_counter() - start, 5)
        self.assertEqual("a" + gap + "b", ss._narrow_of(m))

    def test_the_reason_is_captured_as_the_old_pattern_captured_it(self):
        import itertools
        import re
        old = re.compile(ss._STAMP_BEGIN_RX.pattern.replace(
            r".(?:.*?\S)??", ".+?"))
        self.assertNotEqual(old.pattern, ss._STAMP_BEGIN_RX.pattern)
        head = "<!-- stamp:begin source=s region=r narrow="
        for parts in itertools.product(("", " ", "a", "-->", "-", "  "), repeat=5):
            line = head + "".join(parts)
            a, b = old.match(line), ss._STAMP_BEGIN_RX.match(line)
            self.assertEqual(a and (a.span(), a.groups()),
                             b and (b.span(), b.groups()), repr(line))

    def test_whitespace_narrow_subset_reds_as_silent_drop(self):
        import shutil
        import tempfile
        tmp = ss.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        _write(tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(tmp, "docs/child.md",
               "<!-- stamp:begin source=docs/PARENT.md region=floor narrow= -->\n"
               "a\n<!-- stamp:end -->\n")
        findings = ss.scan_paths([tmp / "docs" / "child.md"], tmp)
        self.assertEqual(["drift"], [f.kind for f in findings])


class SuppressionTally(unittest.TestCase):
    """SD3 (ruled 2026-08-06): rule (b) — known zeros printed, and files
    skipped wholesale by `.stampscanignore` are counted, not silent."""

    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ss.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def test_clean_output_prints_known_zeros(self):
        out = ss.render_human([])
        self.assertIn("suppressed: 0 block(s) by allow-marker", out)
        self.assertIn("0 file(s) by .stampscanignore", out)

    def test_ignore_glob_skips_are_counted(self):
        (self.tmp / ".stampscanignore").write_text(
            "# probe store, quotes markers raw\ndocs/reviews/\n")
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a"]))
        _write(self.tmp, "docs/reviews/raw.md", _child_text(["ghost"]))
        _write(self.tmp, "docs/child.md", _child_text(["a"]))
        skipped: list[int] = []
        findings = ss.scan_paths([self.tmp / "docs"], self.tmp, skipped)
        self.assertEqual(["identical"], [f.kind for f in findings])
        self.assertEqual(1, len(skipped))
        out = ss.render_human(findings, len(skipped))
        self.assertIn("1 file(s) by .stampscanignore", out)

    def test_allow_skipped_blocks_are_counted(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a"]))
        _write(self.tmp, "docs/child.md",
               "<!-- stamp:begin source=docs/PARENT.md region=floor -->\n"
               "ghost\n<!-- stampscan:allow: probe fixture -->\n"
               "<!-- stamp:end -->\n")
        findings = ss.scan_paths([self.tmp / "docs" / "child.md"], self.tmp)
        self.assertEqual(["skipped"], [f.kind for f in findings])
        self.assertIn("suppressed: 1 block(s) by allow-marker",
                      ss.render_human(findings))


class CoverageLine(unittest.TestCase):
    """115/130: the run says how many Markdown files it opened and how many
    lines it read, on the findings path as on the clean one."""

    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ss.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _main(self, *argv):
        import contextlib
        import io
        out = io.StringIO()
        with contextlib.redirect_stdout(out), \
                contextlib.redirect_stderr(io.StringIO()):
            rc = ss.main(list(argv))
        return rc, out.getvalue()

    def test_a_clean_run_counts_files_and_lines(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md", _child_text(["a", "b"]))
        rc, out = self._main("--root", str(self.tmp), str(self.tmp / "docs"))
        self.assertEqual(0, rc)
        n = sum(len((self.tmp / "docs" / f).read_text().splitlines())
                for f in ("PARENT.md", "child.md"))
        self.assertIn(f"  coverage: 2 file(s) opened \u00b7 {n} line(s) read", out)
        self.assertNotIn("scanned nothing", out)

    def test_the_drift_path_prints_it_and_still_exits_1(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md", _child_text(["a"]))
        rc, out = self._main("--root", str(self.tmp), str(self.tmp / "docs"))
        self.assertEqual(1, rc)
        self.assertIn("drift finding", out)
        self.assertIn("coverage: 2 file(s) opened", out)

    def test_a_run_over_no_markdown_says_scanned_nothing_and_exits_0(self):
        _write(self.tmp, "docs/notes.txt", "not markdown\n")
        rc, out = self._main("--root", str(self.tmp), str(self.tmp / "docs"))
        self.assertEqual(0, rc)
        self.assertIn("coverage: 0 file(s) opened \u00b7 0 line(s) read", out)
        self.assertIn("scanned nothing", out)

    def test_json_carries_the_same_coverage(self):
        import json
        _write(self.tmp, "docs/child.md", "# only\n")
        rc, out = self._main("--json", "--root", str(self.tmp),
                             str(self.tmp / "docs"))
        self.assertEqual({"files_opened": 1, "lines_read": 1,
                          "scanned_nothing": False},
                         json.loads(out)["coverage"])


class BoundedMemory(unittest.TestCase):
    """020/380 — extending 020/370's ruling to stampscan. Mike's ruling,
    verbatim: "it should not matter how much it scans it should no have this
    affect". Measured BEFORE this fix (see the board item's own before/after
    table): a whole `md.read_text()` per candidate file, immediately re-split
    via `text.splitlines()` inside `_content_lines`, drove ~29 MB of peak-RSS
    growth for a 7 MB larger many-line docs file, and a SINGLE 8 MB line grew
    peak RSS 3.6x over its 1 MB twin (112 MB vs 31 MB) — the same
    double-materialization shape secretscan's/spellscan's `020/370`/`020/380`
    fixes removed. The file walk itself was also the old `rglob("*")` funnelled
    through a list comprehension (`iter_markdown`), forcing the ENTIRE subtree
    to be enumerated and held before a single file was scanned.

    Runs the real CLI as a SUBPROCESS via `memprobe.run_and_measure` and reads
    peak RSS back from the kernel — see `tools/memprobe.py`. Content is plain
    filler prose (or ordinary stamped-block drift, for the many-findings case)
    with no config errors, so growth is attributable to input size alone."""

    STAMPSCAN = str(Path(ss.__file__).resolve())
    SMALL_BYTES = 1 * 1024 * 1024
    LARGE_BYTES = 8 * 1024 * 1024
    # Grounded in the fix's design (`stampscan._MAX_LINE_BYTES` plus one read
    # chunk in flight), not fitted to a measurement — matching every sibling
    # scanner's identical-shape bound (spellscan/sizescan's own
    # `8 * (1 MiB + 8 KiB)`).
    GROWTH_BOUND_BYTES = 8 * (1 * 1024 * 1024 + 8 * 1024)

    def _run(self, root: Path, *extra: str) -> "memprobe.ProbeResult":
        return memprobe.run_and_measure(
            [sys.executable, self.STAMPSCAN, "--root", str(root),
             str(root / "docs"), *extra],
            timeout=90, rss_limit_bytes=900 * 1024 * 1024)

    def _tmp_docs(self) -> Path:
        tmp = Path(tempfile.mkdtemp(prefix="stampscan-mem-"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "docs").mkdir()
        return tmp

    def _peak_for_many_line(self, size_bytes: int) -> int:
        tmp = self._tmp_docs()
        with open(tmp / "docs" / "note.md", "w") as f:
            written = 0
            i = 0
            while written < size_bytes:
                line = f"this is filler prose line number {i} nothing here\n"
                f.write(line)
                written += len(line)
                i += 1
        r = self._run(tmp)
        self.assertFalse(r.timed_out, "scan did not finish in time")
        self.assertFalse(r.killed_over_limit, "scan exceeded the safety limit")
        self.assertEqual(0, r.returncode, "filler content must not flag anything")
        return r.peak_rss_bytes

    def test_peak_memory_does_not_scale_with_many_line_file_size(self):
        small_peak = self._peak_for_many_line(self.SMALL_BYTES)
        large_peak = self._peak_for_many_line(self.LARGE_BYTES)
        growth = large_peak - small_peak
        self.assertLess(
            growth, self.GROWTH_BOUND_BYTES,
            f"peak RSS grew {growth / 1e6:.1f} MB for a "
            f"{(self.LARGE_BYTES - self.SMALL_BYTES) / 1e6:.1f} MB larger "
            f"many-line file (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB) — memory is scaling with "
            "input size again (020/370's class).")

    def _peak_for_one_huge_line(self, size_bytes: int) -> int:
        tmp = self._tmp_docs()
        (tmp / "docs" / "note.md").write_text("x" * size_bytes + "\n")
        r = self._run(tmp)
        self.assertFalse(r.timed_out, "scan did not finish in time")
        self.assertFalse(r.killed_over_limit, "scan exceeded the safety limit")
        self.assertEqual(0, r.returncode)
        return r.peak_rss_bytes

    def test_peak_memory_does_not_scale_with_one_huge_line(self):
        small_peak = self._peak_for_one_huge_line(self.SMALL_BYTES)
        large_peak = self._peak_for_one_huge_line(self.LARGE_BYTES)
        growth = large_peak - small_peak
        self.assertLess(
            growth, self.GROWTH_BOUND_BYTES,
            f"peak RSS grew {growth / 1e6:.1f} MB for a single physical "
            f"line growing from {self.SMALL_BYTES / 1e6:.1f} MB to "
            f"{self.LARGE_BYTES / 1e6:.1f} MB (small={small_peak / 1e6:.1f} "
            f"MB, large={large_peak / 1e6:.1f} MB) — a pathological one-line "
            "file must be bounded by `_MAX_LINE_BYTES`, not scale with the "
            "line's own length.")

    def test_peak_memory_does_not_scale_with_file_count(self):
        """The old `rglob("*")` list comprehension enumerated (and held) the
        ENTIRE subtree before scanning a single file — this proves the
        `_walk_files` fix streams the walk instead."""
        def peak_for(n: int) -> int:
            tmp = self._tmp_docs()
            for i in range(n):
                (tmp / "docs" / f"f{i}.md").write_text(
                    f"# doc {i}\n\nsome prose here.\n")
            r = self._run(tmp)
            self.assertFalse(r.timed_out)
            self.assertFalse(r.killed_over_limit)
            self.assertEqual(0, r.returncode)
            return r.peak_rss_bytes

        small_peak = peak_for(200)
        large_peak = peak_for(2000)
        growth = large_peak - small_peak
        # 1800 extra `Path` objects and tiny file reads cost a few KB each at
        # most — generous headroom over what even an un-pruned walk's list of
        # Path objects would cost, while still catching a real per-file leak.
        self.assertLess(
            growth, 20 * 1024 * 1024,
            f"peak RSS grew {growth / 1e6:.1f} MB for 1800 more small files "
            f"(small={small_peak / 1e6:.1f} MB, large={large_peak / 1e6:.1f} "
            "MB) — the file count is scaling memory, not just I/O.")

    def test_peak_memory_does_not_scale_with_finding_count(self):
        """A tree of many drifting stamped blocks — many findings held at
        once, none of them individually large."""
        def peak_for(n: int) -> int:
            tmp = self._tmp_docs()
            (tmp / "docs" / "PARENT.md").write_text(
                "# Parent\n\n<!-- floor:begin -->\n- item one\n- item two\n"
                "- item three\n<!-- floor:end -->\n")
            for i in range(n):
                (tmp / "docs" / f"child{i}.md").write_text(
                    "<!-- stamp:begin source=docs/PARENT.md region=floor -->\n"
                    "- item one\n- item DIFFERENT\n- item three\n"
                    "<!-- stamp:end -->\n")
            r = self._run(tmp, "--warn")
            self.assertFalse(r.timed_out)
            self.assertFalse(r.killed_over_limit)
            self.assertEqual(0, r.returncode)
            return r.peak_rss_bytes

        small_peak = peak_for(200)
        large_peak = peak_for(2000)
        growth = large_peak - small_peak
        self.assertLess(
            growth, 20 * 1024 * 1024,
            f"peak RSS grew {growth / 1e6:.1f} MB for 1800 more drift "
            f"findings (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB).")


class RequireStamps(unittest.TestCase):
    """`--require-stamps` (roadmap 320/130): a run that verified nothing must
    not print a clean pass when the caller said it expected cover."""

    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ss.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _run(self, *argv):
        import contextlib
        import io
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ss._main(["--root", str(self.tmp), *argv, "docs"])
        return rc, out.getvalue(), err.getvalue()

    def _unstamped(self):
        _write(self.tmp, "docs/child.md", "# Child\n\na\nb\n")

    def _stamped(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md", _child_text(["a", "b"]))

    def test_unstamped_tree_fails_with_switch(self):
        self._unstamped()
        rc, out, err = self._run("--require-stamps")
        self.assertEqual(2, rc)
        self.assertIn("--require-stamps", err)
        self.assertIn("no stamped block was verified", err)
        self.assertNotIn("clean", out)

    def test_unstamped_tree_fails_with_switch_under_json_and_warn(self):
        self._unstamped()
        for extra in ("--json", "--warn"):
            rc, _out, _err = self._run("--require-stamps", extra)
            self.assertEqual(2, rc, extra)

    def test_stamped_tree_passes_with_switch(self):
        self._stamped()
        rc, out, err = self._run("--require-stamps")
        self.assertEqual(0, rc)
        self.assertIn("1 stamped block(s) verified", out)
        self.assertEqual("", err)

    def test_drift_still_reports_drift_with_switch(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md", _child_text(["a"]))
        rc, _out, _err = self._run("--require-stamps")
        self.assertEqual(1, rc)

    def test_allow_skipped_block_is_not_cover(self):
        _write(self.tmp, "docs/PARENT.md", _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md",
               _child_text(["a", f"<!-- {ss.ALLOW_MARKER}: reason -->"]))
        rc, _out, err = self._run("--require-stamps")
        self.assertEqual(2, rc)
        self.assertIn("1 skipped by allow-marker", err)

    def test_switch_off_is_unchanged_over_unstamped_tree(self):
        self._unstamped()
        rc, out, err = self._run()
        self.assertEqual(0, rc)
        self.assertIn("✓ stampscan clean — no stamped blocks found.", out)
        self.assertEqual("", err)

    def test_switch_certifies_any_stamp_not_the_floor_probe_e(self):
        """CU1 (160/430), probe E, pinned as the switch's documented limit:
        the floor copy is unstamped, one unrelated stamp is present, and
        `--require-stamps` still passes. That is why the sibling exists."""
        self._stamped()
        _write(self.tmp, "docs/floor-copy.md", "# Floor copy\n\na\nb\n")
        rc, out, _err = self._run("--require-stamps")
        self.assertEqual(0, rc)
        self.assertIn("1 stamped block(s) verified", out)

    def _floor_stamped(self, payload):
        _write(self.tmp, ss.FLOOR_SOURCE, _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md",
               _child_text(payload, source=ss.FLOOR_SOURCE))

    def test_floor_switch_fails_when_only_an_unrelated_stamp_is_present(self):
        self._stamped()
        _write(self.tmp, "docs/floor-copy.md", "# Floor copy\n\na\nb\n")
        rc, out, err = self._run("--require-floor-stamp")
        self.assertEqual(2, rc)
        self.assertIn("--require-floor-stamp", err)
        self.assertIn("pointing at the floor", err)
        self.assertNotIn("clean", out)

    def test_floor_switch_fails_over_an_unstamped_tree(self):
        self._unstamped()
        rc, _out, err = self._run("--require-floor-stamp")
        self.assertEqual(2, rc)
        self.assertIn("no stamped block was verified", err)

    def test_floor_switch_passes_with_a_floor_stamp(self):
        self._floor_stamped(["a", "b"])
        rc, out, err = self._run("--require-floor-stamp")
        self.assertEqual(0, rc)
        self.assertIn("1 stamped block(s) verified", out)
        self.assertEqual("", err)

    def test_floor_switch_counts_a_drifting_floor_stamp_as_compared(self):
        self._floor_stamped(["a"])
        rc, _out, _err = self._run("--require-floor-stamp")
        self.assertEqual(1, rc)

    def test_an_allow_marker_cannot_skip_a_floor_block_so_it_is_compared(self):
        """160/340 FV2: this was `exit 2, 1 skipped by allow-marker` while an
        allow marker could switch the floor's exact-copy check off. It cannot
        now: the block is compared, differs, and is the floor's red (exit 1)."""
        self._floor_stamped(["a", f"<!-- {ss.ALLOW_MARKER}: reason -->"])
        rc, out, err = self._run("--require-floor-stamp")
        self.assertEqual(1, rc)
        self.assertIn("drift finding", out)
        self.assertNotIn("skipped by allow-marker", err)

    def test_an_exact_floor_copy_with_a_begin_line_marker_counts_as_cover(self):
        _write(self.tmp, ss.FLOOR_SOURCE, _parent_text(["a", "b"]))
        _write(self.tmp, "docs/child.md",
               f"<!-- stamp:begin source={ss.FLOOR_SOURCE} region=floor -->"
               f" <!-- {ss.ALLOW_MARKER}: reason -->\na\nb\n"
               "<!-- stamp:end -->\n")
        rc, _out, _err = self._run("--require-floor-stamp")
        self.assertEqual(0, rc)

    def test_json_over_nothing_emits_the_document_with_clean_false(self):
        """CU2: every other exit-2 path under --json prints the document;
        this one printed nothing."""
        import json
        self._unstamped()
        rc, out, err = self._run("--require-stamps", "--json")
        self.assertEqual(2, rc)
        doc = json.loads(out)
        self.assertFalse(doc["clean"])
        self.assertEqual("no-stamped-block", doc["require_stamps_unmet"])
        self.assertIn("no stamped block was verified", err)

    def test_json_floor_switch_names_its_own_marker(self):
        import json
        self._stamped()
        rc, out, _err = self._run("--require-floor-stamp", "--json")
        self.assertEqual(2, rc)
        doc = json.loads(out)
        self.assertFalse(doc["clean"])
        self.assertEqual("no-floor-stamp", doc["require_stamps_unmet"])

    def test_json_marker_is_null_when_the_demand_is_met_or_absent(self):
        import json
        self._stamped()
        for argv in (("--json",), ("--require-stamps", "--json")):
            rc, out, _err = self._run(*argv)
            self.assertEqual(0, rc, argv)
            self.assertIsNone(json.loads(out)["require_stamps_unmet"], argv)

    def test_help_states_what_the_switch_certifies(self):
        import contextlib
        import io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), self.assertRaises(SystemExit):
            ss._main(["--help"])
        text = " ".join(buf.getvalue().split())
        self.assertIn("NOT that the inlined floor is stamped", text)
        self.assertIn("--require-floor-stamp", text)


class SelfTest(unittest.TestCase):
    def test_selftest_passes(self):
        self.assertEqual(0, ss._selftest())


class LinkedWorktreeSkipped(unittest.TestCase):
    """020/160 (E9): `_walk_files` must prune a directory whose `.git` entry
    is a regular FILE (`gitdir: <path>`, the linked-worktree/submodule
    marker) — not just one literally named `.git` that is a directory.
    Before this fix a session's own gitignored `.claude/worktrees/<name>/`
    grew into a full second checkout of the tree that the walk descended
    into anyway, double-counting every finding (measured in `faves`
    2026-08-15)."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _found(self):
        return {str(p.relative_to(self.tmp))
                for p in ss._walk_files(self.tmp)}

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


def _git(cwd, *args):
    import subprocess
    return subprocess.run(
        ["git", "-c", "user.email=t@example.com", "-c", "user.name=Test",  # leakscan:allow: fictional test fixture
         "-c", "commit.gpgsign=false", *args],
        cwd=str(cwd), check=True, capture_output=True, text=True).stdout.strip()


class ChildPinResolution(unittest.TestCase):
    """020/110 (ST3): a CHILD's stamp names a source that exists only in
    atelier. The scanner reads it from the atelier checkout at the child's own
    pin, fills the child's placeholders back in, and compares. Every fixture
    here is synthetic: a two-commit fake atelier and a fake child, both real
    git repositories, so the pin really is a commit and HEAD really moved."""

    FLOOR_V1 = ["## Doctrine (pinned `atelier@<SHA>`)", "- one", "- two"]
    FLOOR_V2 = ["## Doctrine (pinned `atelier@<SHA>`)", "- one", "- two",
                "- three, added after the pin"]

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.atelier = self.tmp / "atelier"
        self.atelier.mkdir()
        _git(self.atelier, "init", "-q")
        _write(self.atelier, ss.FLOOR_SOURCE, _parent_text(self.FLOOR_V1))
        _git(self.atelier, "add", "-A")
        _git(self.atelier, "commit", "-q", "-m", "v1")
        self.old = _git(self.atelier, "rev-parse", "--short", "HEAD")
        _write(self.atelier, ss.FLOOR_SOURCE, _parent_text(self.FLOOR_V2))
        _git(self.atelier, "commit", "-q", "-am", "v2")
        self.head = _git(self.atelier, "rev-parse", "--short", "HEAD")
        self.child = self.tmp / "child"
        self.child.mkdir()
        _git(self.child, "init", "-q")

    def _claude(self, floor_lines, pin, source=ss.FLOOR_SOURCE):
        filled = [ln.replace("<SHA>", pin) for ln in floor_lines]
        _write(self.child, "CLAUDE.md",
               f"# Child, pinned atelier@{pin}\n\n"
               + _child_text(filled, source=source) + "\nLocal.\n")

    def _run(self, *argv):
        import contextlib
        import io
        import json
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ss._main(["--root", str(self.child), "--atelier",
                           str(self.atelier), "--json", *argv, str(self.child)])
        return rc, json.loads(out.getvalue())

    def _kinds(self, doc):
        return [f["kind"] for f in doc["findings"]]

    def test_current_pin_and_faithful_copy_is_identical(self):
        self._claude(self.FLOOR_V2, self.head)
        rc, doc = self._run()
        self.assertEqual((0, ["identical"]), (rc, self._kinds(doc)))
        self.assertTrue(doc["findings"][0]["floor"])
        self.assertIn(f"at the pin {self.head}", doc["findings"][0]["detail"])

    def test_stale_pin_compares_against_the_pin_not_head(self):
        """The case the review sharpened ST3 with: a child pinned in the past
        is lawfully verbatim to what it pinned. Against HEAD it would read as
        drift; against its own pin it is clean."""
        self._claude(self.FLOOR_V1, self.old)
        rc, doc = self._run()
        self.assertEqual((0, ["identical"]), (rc, self._kinds(doc)))

    def test_a_hooks_git_dir_does_not_redirect_the_atelier_reads(self):
        """320/1110: with the child's GIT_DIR exported, atelier read as the
        child itself, and the stamp became a source that does not exist."""
        self._claude(self.FLOOR_V1, self.old)
        with unittest.mock.patch.dict(os.environ, {"GIT_DIR": str(self.child / ".git")}):
            rc, doc = self._run()
        self.assertEqual((0, ["identical"]), (rc, self._kinds(doc)))

    def test_stale_pin_with_heads_text_is_drift(self):
        """The converse: a copy of HEAD's text under an old pin differs from
        the floor at the pin it names, so the pin, not HEAD, is the reference."""
        self._claude(self.FLOOR_V2, self.old)
        rc, doc = self._run()
        self.assertEqual((1, ["drift"]), (rc, self._kinds(doc)))

    def test_unfilled_placeholder_is_drift(self):
        _write(self.child, "CLAUDE.md",
               f"pin atelier@{self.head}\n\n"
               + _child_text(self.FLOOR_V2, source=ss.FLOOR_SOURCE))
        rc, doc = self._run()
        self.assertEqual((1, ["drift"]), (rc, self._kinds(doc)))

    def test_child_with_no_pin_is_unverified_not_clean(self):
        _write(self.child, "CLAUDE.md",
               _child_text([ln.replace("<SHA>", "x") for ln in self.FLOOR_V2],
                           source=ss.FLOOR_SOURCE))
        rc, doc = self._run()
        self.assertEqual((2, ["unverified"]), (rc, self._kinds(doc)))
        self.assertIn("no `atelier@<sha>` pin", doc["findings"][0]["detail"])
        self.assertFalse(doc["clean"])
        self.assertEqual(1, doc["unverified"])

    def test_unverified_is_reported_not_blocking_under_warn(self):
        _write(self.child, "CLAUDE.md", _child_text(["x"], source=ss.FLOOR_SOURCE))
        rc, doc = self._run("--warn")
        self.assertEqual((0, ["unverified"]), (rc, self._kinds(doc)))
        self.assertFalse(doc["clean"])

    def test_unverified_never_satisfies_the_cover_switch(self):
        _write(self.child, "CLAUDE.md", _child_text(["x"], source=ss.FLOOR_SOURCE))
        rc, doc = self._run("--warn", "--require-floor-stamp")
        self.assertEqual(2, rc)
        self.assertEqual("no-stamped-block", doc["require_stamps_unmet"])

    def test_pin_the_checkout_does_not_hold_is_unverified(self):
        self._claude(self.FLOOR_V2, "deadbeefdeadbeef")
        rc, doc = self._run()
        self.assertEqual((2, ["unverified"]), (rc, self._kinds(doc)))
        self.assertIn("is not in the atelier checkout", doc["findings"][0]["detail"])

    def test_pin_from_before_the_region_is_unverified(self):
        _write(self.atelier, "docs/OTHER.md", "no region here\n")
        _git(self.atelier, "add", "-A")
        _git(self.atelier, "commit", "-q", "-m", "other")
        pin = _git(self.atelier, "rev-parse", "--short", "HEAD")
        self._claude(["a"], pin, source="docs/OTHER.md")
        rc, doc = self._run("--warn")
        self.assertEqual((0, ["unverified"]), (rc, self._kinds(doc)))
        self.assertIn("bump the pin", doc["findings"][0]["detail"])

    def test_source_absent_at_a_held_pin_stays_a_config_error(self):
        """A stamp pointing nowhere, in either repository, is the config error
        it always was, and `--warn` does not downgrade it."""
        self._claude(["a"], self.head, source="docs/NOPE.md")
        rc, doc = self._run("--warn")
        self.assertEqual((2, ["missing-source"]), (rc, self._kinds(doc)))

    def test_escaping_source_is_still_refused(self):
        self._claude(["a"], self.head, source="../atelier/" + ss.FLOOR_SOURCE)
        rc, doc = self._run("--warn")
        self.assertEqual((2, ["unconfined-source"]), (rc, self._kinds(doc)))

    def test_inside_atelier_a_missing_source_is_not_looked_up_at_a_pin(self):
        """Atelier's own tree (or a worktree of it) has no pin to read: a
        source missing there is a typo, and stays a config error."""
        _write(self.atelier, "CLAUDE.md", f"atelier@{self.head}\n\n"
               + _child_text(["a"], source="docs/NOPE.md"))
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            rc = ss._main(["--warn", "--root", str(self.atelier), "--atelier",
                           str(self.atelier), str(self.atelier)])
        self.assertEqual(2, rc)

    def test_a_plain_directory_keeps_the_old_reading(self):
        plain = self.tmp / "plain"
        _write(plain, "CLAUDE.md", f"atelier@{self.head}\n\n"
               + _child_text(self.FLOOR_V2))
        found = ss.scan_paths([plain], plain, atelier=self.atelier)
        self.assertEqual(["missing-source"], [f.kind for f in found])

    def test_human_output_never_says_clean_over_an_unverified_stamp(self):
        _write(self.child, "CLAUDE.md", _child_text(["x"], source=ss.FLOOR_SOURCE))
        found = ss.scan_paths([self.child], self.child, atelier=self.atelier)
        text = ss.render_human(found)
        self.assertIn("could not be verified", text)
        self.assertNotIn("stampscan clean", text)


class StampscanVerdict(ThreeStateVerdict, unittest.TestCase):
    """020/040: clean, all accepted and blocked are three states, two exit codes.
    Anything that is not a pass (drift, config error, unverified) is `blocked`."""
    module = ss
    NAME = "stampscan"
    PARENT = {"docs/PARENT.md": _parent_text(["a", "b", "c"], region="part")}
    CLEAN = {**PARENT, "docs/ok.md": _child_text(["a", "b", "c"], region="part")}
    EXCUSED = {**PARENT, "docs/skip.md": _child_text(["x", "y"], region="part")
               .replace(" -->\n", " --> <!-- stampscan:allow: migrating -->\n", 1)}
    LIVE = {**PARENT, "docs/drift.md": _child_text(["x", "y"], region="part")}

    def test_an_ignored_file_makes_the_run_accepted(self):
        files = {**self.LIVE,
                 ".stampscanignore": "# a reasoned exemption\ndocs/drift.md\n"}
        rc, out = self.run_scan(files)
        self.assertEqual(0, rc)
        self.assertIn("1 file(s) by .stampscanignore", out.splitlines()[0])

    def test_a_config_error_is_blocked_whatever_the_exit(self):
        files = {**self.PARENT, "docs/bad.md": _child_text(
            ["a"], source="docs/NOPE.md", region="part")}
        rc, doc = self.run_json(files)
        self.assertEqual((2, "blocked", False),
                         (rc, doc["verdict"], doc["clean"]))


class TruncationCountsDistinctLines(unittest.TestCase):
    """160/370 BL6: a source region is read once per stamp block naming it,
    and each read appended to the truncation count, so one over-long line read
    three times was reported as three. The count is of distinct lines now."""

    def test_one_over_long_line_read_three_times_counts_once(self):
        d = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d, ignore_errors=True)
        p = d / "src.md"
        p.write_text("short\n" + "x" * (ss._MAX_LINE_BYTES + 10) + "\nend\n")
        seen: list = []
        for _ in range(3):
            list(ss._iter_physical_lines(p, seen))
        self.assertEqual(3, len(seen))
        self.assertEqual(1, len(set(seen)))


if __name__ == "__main__":
    unittest.main()
