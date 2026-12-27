"""Stdlib-only tests for blockscan (no pytest needed): `python3 -m unittest`.

Builds a tiny real git repo per test (blockscan's --staged mode reads
`git show HEAD:` and `git show :`, so a fixture must be an actual repo, not
just files on disk) with a stripped-down map: one bullet ("apex"), one
source doc with a mapped heading, a region file, and a template file — the
same four-file shape as `blockscan.py`'s own `--selftest`, factored here so
each case is a separate, named test rather than one long script."""

import contextlib
import datetime
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

import blockscan as bs
import memprobe

TOOLS_DIR = Path(__file__).resolve().parent


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), *args], check=True,
                   capture_output=True, text=True)


class BlockscanFixture(unittest.TestCase):
    """One repo per test: an APEX.md with a mapped heading, a PROPAGATION.md
    floor region, and a template CLAUDE.md stamped copy — each starting
    identical and committed, so a test only has to write the ONE change it's
    about."""

    ANCHOR = "**The apex:**"
    HEADING = "## Honesty is absolute"

    def setUp(self):
        self._tmpdir = tempfile.TemporaryDirectory(prefix="blockscan-test-")
        self.root = Path(self._tmpdir.name)
        (self.root / "docs" / "method").mkdir(parents=True)
        (self.root / "docs" / "build" / "templates").mkdir(parents=True)
        (self.root / "tools").mkdir()

        self.write_source("Original honesty text.")
        self.write_region("- **The apex:** Original block wording.\n")
        self.write_template("- **The apex:** Original block wording.\n")
        (self.root / "tools" / "blockscan_map.json").write_text(json.dumps({
            "region": {"path": "docs/method/PROPAGATION.md",
                      "begin_marker": "floor:begin", "end_marker": "floor:end"},
            "template": {"path": "docs/build/templates/CLAUDE.md",
                        "begin_marker": "stamp:begin", "end_marker": "stamp:end"},
            "bullets": {
                "apex": {
                    "anchor": self.ANCHOR,
                    "sources": [{"path": "docs/method/APEX.md",
                                "heading": self.HEADING}],
                }
            },
        }))

        _git(self.root, "init", "-q", "-b", "main")
        _git(self.root, "config", "user.email", "test@example.com")  # leakscan:allow: RFC-2606 fixture identity for a throwaway test repo
        _git(self.root, "config", "user.name", "Test")
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "init")

    def tearDown(self):
        self._tmpdir.cleanup()

    def write_source(self, body: str) -> None:
        (self.root / "docs" / "method" / "APEX.md").write_text(
            f"# Apex\n\n{self.HEADING}\n\n{body}\n"
            "## Adaptation is continuous\n\nOther text.\n")

    def write_region(self, bullet: str) -> None:
        (self.root / "docs" / "method" / "PROPAGATION.md").write_text(
            "# Propagation\n\n<!-- floor:begin -->\n"
            "## Doctrine\n\n" + bullet +
            "- **Concurrency:** other bullet text.\n"
            "<!-- floor:end -->\n")

    def write_template(self, bullet: str) -> None:
        (self.root / "docs" / "build" / "templates" / "CLAUDE.md").write_text(
            "<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->\n"
            "## Doctrine\n\n" + bullet +
            "- **Concurrency:** other bullet text.\n"
            "<!-- stamp:end -->\n")

    def stage_all(self) -> None:
        _git(self.root, "add", "-A")

    def run_staged(self) -> "subprocess.CompletedProcess[str]":
        return subprocess.run(
            [sys.executable, bs.__file__, "--staged", "--root", str(self.root)],
            capture_output=True, text=True)

    def run_check(self) -> "subprocess.CompletedProcess[str]":
        return subprocess.run(
            [sys.executable, bs.__file__, "--check", "--root", str(self.root)],
            capture_output=True, text=True)

    def run_against(self, rev: str) -> "subprocess.CompletedProcess[str]":
        return subprocess.run(
            [sys.executable, bs.__file__, "--against", rev, "--root", str(self.root)],
            capture_output=True, text=True)


class UnchangedTree(BlockscanFixture):
    def test_nothing_staged_is_clean(self):
        r = self.run_staged()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)

    def test_whole_tree_check_is_clean(self):
        r = self.run_check()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)


class CoverageLine(BlockscanFixture):
    """115/130: every plane says how many mapped files it opened and how many
    lines it read, on the findings path as on the clean one; exit codes are
    the ones each plane already had."""

    # APEX.md 8 lines, PROPAGATION.md 8, the template 6: three files, 22 lines.
    COVERAGE = "  coverage: 3 file(s) opened \u00b7 22 line(s) read"

    def test_a_clean_whole_tree_check_counts_the_mapped_files(self):
        r = self.run_check()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertIn(self.COVERAGE, r.stdout)
        self.assertNotIn("scanned nothing", r.stdout)

    def test_a_clean_staged_run_counts_them_too(self):
        r = self.run_staged()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertIn(self.COVERAGE, r.stdout)

    def test_the_findings_path_prints_it_and_still_exits_1(self):
        self.write_source("Reworded honesty text.")
        self.stage_all()
        r = self.run_staged()
        self.assertEqual(1, r.returncode, r.stdout + r.stderr)
        self.assertIn("violation", r.stdout)
        self.assertIn(self.COVERAGE, r.stdout)

    def test_the_against_plane_prints_it(self):
        r = self.run_against("HEAD")
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertIn(self.COVERAGE, r.stdout)

    def test_json_carries_the_same_coverage(self):
        r = subprocess.run(
            [sys.executable, bs.__file__, "--check", "--json",
             "--root", str(self.root)], capture_output=True, text=True)
        self.assertEqual({"files_opened": 3, "lines_read": 22,
                          "scanned_nothing": False},
                         json.loads(r.stdout)["coverage"])


class SectionChangedNoBlockMove(BlockscanFixture):
    """The core rule: a mapped section changed, neither copy of its block
    bullet moved -> a violation, exit 1."""

    def test_reds_with_both_files_unmoved(self):
        self.write_source("Reworded honesty text.")
        self.stage_all()
        r = self.run_staged()
        self.assertEqual(1, r.returncode, r.stdout + r.stderr)
        self.assertIn("violation", r.stdout)
        self.assertIn("docs/method/PROPAGATION.md", r.stdout)
        self.assertIn("docs/build/templates/CLAUDE.md", r.stdout)


class SectionChangedBothBlocksMove(BlockscanFixture):
    """Both the region's and the template's bullet text changed alongside
    the source section -> clean."""

    def test_passes_when_both_copies_move(self):
        self.write_source("Reworded honesty text.")
        self.write_region("- **The apex:** Updated block wording.\n")
        self.write_template("- **The apex:** Updated block wording.\n")
        self.stage_all()
        r = self.run_staged()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertIn("moved", r.stdout)


class SectionChangedOnlyOneBlockMoves(BlockscanFixture):
    """Only ONE of the two copies moved -> still a violation, and it names
    the file that did not move."""

    def test_reds_and_names_the_unmoved_file(self):
        self.write_source("Reworded honesty text.")
        self.write_region("- **The apex:** Updated block wording.\n")
        # template left unmoved
        self.stage_all()
        r = self.run_staged()
        self.assertEqual(1, r.returncode, r.stdout + r.stderr)
        self.assertIn("docs/build/templates/CLAUDE.md", r.stdout)


class AgainstModeCIBackstop(BlockscanFixture):
    """`--against <rev>` asks the same question `--staged` asks, between two
    committed revisions instead of HEAD-vs-index — the CI plane's stand-in
    for a staged diff (matching harvestscan's own `--against HEAD^`)."""

    def test_committed_violation_reds_against_previous_commit(self):
        self.write_source("Reworded honesty text.")
        self.stage_all()
        _git(self.root, "commit", "-q", "-m", "reword, block not moved")
        r = self.run_against("HEAD^")
        self.assertEqual(1, r.returncode, r.stdout + r.stderr)
        self.assertIn("violation", r.stdout)

    def test_committed_and_moved_passes_against_previous_commit(self):
        self.write_source("Reworded honesty text.")
        self.write_region("- **The apex:** Updated block wording.\n")
        self.write_template("- **The apex:** Updated block wording.\n")
        self.stage_all()
        _git(self.root, "commit", "-q", "-m", "reword and move both")
        r = self.run_against("HEAD^")
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)


class AllowMarkerWithReason(BlockscanFixture):
    """A `blockscan:allow: <reason>` in the changed section suppresses the
    violation that would otherwise fire."""

    def test_passes_with_a_stated_reason(self):
        self.write_source(
            "Reworded honesty text. "
            "<!-- blockscan:allow: deliberate, template pending -->")
        self.stage_all()
        r = self.run_staged()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertIn("suppressed: 1", r.stdout)


class AllowMarkerWithoutReason(BlockscanFixture):
    """A bare mention of the marker text, with no reason, exempts nothing —
    the same tightened contract every sibling scanner's allow marker uses."""

    def test_bare_mention_does_not_exempt(self):
        self.write_source(
            "Reworded honesty text. Mentions blockscan:allow in passing.")
        self.stage_all()
        r = self.run_staged()
        self.assertEqual(1, r.returncode, r.stdout + r.stderr)
        self.assertIn("violation", r.stdout)

    def test_empty_reason_does_not_exempt(self):
        self.write_source(
            "Reworded honesty text. <!-- blockscan:allow: -->")
        self.stage_all()
        r = self.run_staged()
        self.assertEqual(1, r.returncode, r.stdout + r.stderr)


class RenamedHeadingReds(BlockscanFixture):
    """A mapped heading that no longer resolves in its source doc — renamed,
    removed, or duplicated — is a config error (the map going stale), never
    a silent pass and never suppressible by an allow marker."""

    def test_renamed_heading_is_a_config_error(self):
        (self.root / "docs" / "method" / "APEX.md").write_text(
            "# Apex\n\n## Honesty absolutely\n\nRenamed heading body.\n"
            "## Adaptation is continuous\n\nOther text.\n")
        self.stage_all()
        r = self.run_staged()
        self.assertEqual(2, r.returncode, r.stdout + r.stderr)
        self.assertIn("stale-heading", r.stdout)

    def test_renamed_heading_also_reds_whole_tree_check(self):
        (self.root / "docs" / "method" / "APEX.md").write_text(
            "# Apex\n\n## Honesty absolutely\n\nRenamed heading body.\n"
            "## Adaptation is continuous\n\nOther text.\n")
        r = self.run_check()
        self.assertEqual(2, r.returncode, r.stdout + r.stderr)
        self.assertIn("stale-heading", r.stdout)

    def test_duplicated_heading_is_ambiguous_and_reds(self):
        (self.root / "docs" / "method" / "APEX.md").write_text(
            f"# Apex\n\n{self.HEADING}\n\nFirst copy.\n"
            f"{self.HEADING}\n\nSecond copy — a genuine duplicate.\n"
            "## Adaptation is continuous\n\nOther text.\n")
        r = self.run_check()
        self.assertEqual(2, r.returncode, r.stdout + r.stderr)
        self.assertIn("stale-heading", r.stdout)


class UnknownBulletIdReds(BlockscanFixture):
    """A map entry whose anchor does not resolve to exactly one bullet in
    the region or the template — a hand-edited map drifting from the prose
    it points at — is a config error, not a silent skip."""

    def test_anchor_missing_from_region_and_template(self):
        bad_map = json.loads(
            (self.root / "tools" / "blockscan_map.json").read_text())
        bad_map["bullets"]["ghost"] = {
            "anchor": "**Does not exist anywhere:**",
            "sources": [{"path": "docs/method/APEX.md",
                        "heading": "## Adaptation is continuous"}],
        }
        (self.root / "tools" / "blockscan_map.json").write_text(json.dumps(bad_map))
        r = self.run_check()
        self.assertEqual(2, r.returncode, r.stdout + r.stderr)
        self.assertIn("missing-bullet", r.stdout)

    def test_duplicated_anchor_is_ambiguous_and_reds(self):
        # Two bullets sharing one anchor text makes it unresolvable, the
        # same "ambiguous is not a free pick" rule as a duplicated heading.
        self.write_region(
            "- **The apex:** Original block wording.\n"
            "- **The apex:** A second, unrelated bullet with the same lead-in.\n")
        r = self.run_check()
        self.assertEqual(2, r.returncode, r.stdout + r.stderr)
        self.assertIn("missing-bullet", r.stdout)


class UnmappedHeadings(BlockscanFixture):
    """320/340 -- `--check` reports headings in mapped docs that no map entry
    accounts for, advisory only, so a subsection's blind spot is visible."""

    def write_apex(self, text: str) -> None:
        (self.root / "docs" / "method" / "APEX.md").write_text(text)

    def test_unmapped_subsection_is_reported_and_labelled(self):
        self.write_apex(
            f"# Apex\n\n{self.HEADING}\n\nBody.\n\n"
            "### A subsection\n\nSub body.\n\n"
            "## Adaptation is continuous\n\nOther.\n")
        r = self.run_check()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertIn("### A subsection", r.stdout)
        self.assertIn("under mapped ## Honesty is absolute", r.stdout)
        self.assertNotIn("## Adaptation is continuous", r.stdout)
        self.assertIn("+ 1 other heading(s) no bullet cites", r.stdout)
        self.assertNotIn("top-level", r.stdout)
        self.assertIn("(--json lists them)", r.stdout)
        self.assertIn("unmapped: 2 heading(s)", r.stdout)

    def test_fully_mapped_tree_reports_nothing_new(self):
        self.write_apex(f"# Apex\n\n{self.HEADING}\n\nBody.\n")
        r = self.run_check()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertIn("blockscan clean", r.stdout)
        self.assertNotIn("unmapped", r.stdout)

    def test_headings_in_code_fences_are_ignored(self):
        self.write_apex(
            f"# Apex\n\n{self.HEADING}\n\n```\n## not a heading\n```\n")
        r = self.run_check()
        self.assertNotIn("not a heading", r.stdout)
        self.assertNotIn("unmapped", r.stdout)

    def test_json_carries_unmapped_findings_and_stays_clean(self):
        r = subprocess.run(
            [sys.executable, bs.__file__, "--check", "--json",
             "--root", str(self.root)], capture_output=True, text=True)
        out = json.loads(r.stdout)
        self.assertTrue(out["clean"])
        kinds = [f["kind"] for f in out["findings"]]
        self.assertIn("unmapped", kinds)
        self.assertIn("Adaptation is continuous", r.stdout)

    def test_stale_map_suppresses_the_unmapped_report(self):
        self.write_apex("# Apex\n\n## Honesty absolutely\n\nBody.\n")
        r = self.run_check()
        self.assertEqual(2, r.returncode, r.stdout + r.stderr)
        self.assertNotIn("unmapped", r.stdout)

    def test_staged_and_against_modes_do_not_report_unmapped(self):
        r = self.run_staged()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertNotIn("unmapped", r.stdout)

    def test_nested_heading_under_an_unmapped_parent_is_not_called_top_level(self):
        """CU3 (160/430): a `###` under an unmapped `##` is counted in the
        collapsed line, so the line must not call it top-level."""
        self.write_apex(
            f"# Apex\n\n{self.HEADING}\n\nBody.\n\n"
            "## Unmapped parent\n\nText.\n\n"
            "### Nested under the unmapped parent\n\nMore.\n")
        r = self.run_check()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertIn("unmapped: 2 heading(s)", r.stdout)
        self.assertIn("+ 2 other heading(s) no bullet cites", r.stdout)
        self.assertNotIn("top-level", r.stdout)

    def test_three_backticks_inside_a_four_backtick_fence_do_not_close_it(self):
        """CU4: the standard way Markdown shows a fenced example."""
        self.write_apex(
            f"# Apex\n\n{self.HEADING}\n\n````markdown\n```\n"
            "## inside the outer fence\n```\n````\n")
        r = self.run_check()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertNotIn("inside the outer fence", r.stdout)
        self.assertNotIn("unmapped", r.stdout)

    def test_a_longer_or_other_char_run_does_not_close_a_fence(self):
        self.write_apex(
            f"# Apex\n\n{self.HEADING}\n\n~~~\n```\n## still fenced\n```\n"
            "~~~\n\n## after the fence\n")
        r = self.run_check()
        self.assertNotIn("still fenced", r.stdout)
        self.assertIn("unmapped: 1 heading(s)", r.stdout)  # only the last

    def test_a_closer_with_an_info_string_does_not_close_a_fence(self):
        self.write_apex(
            f"# Apex\n\n{self.HEADING}\n\n```\n```python\n"
            "## still fenced\n```\n")
        r = self.run_check()
        self.assertNotIn("still fenced", r.stdout)

    def test_control_and_bidi_characters_in_a_heading_are_escaped(self):
        """CU7: heading text is echoed to a terminal."""
        self.write_apex(
            f"# Apex\n\n{self.HEADING}\n\nBody.\n\n"
            "### Sub \x1b[2Jscreen \u202eevil\n\nText.\n")
        r = self.run_check()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertNotIn("\x1b", r.stdout)
        self.assertNotIn("\u202e", r.stdout)
        self.assertIn("\\x1b[2Jscreen", r.stdout)
        self.assertIn("\\u202eevil", r.stdout)

    def test_ordinary_non_ascii_heading_text_is_left_alone(self):
        self.write_apex(
            f"# Apex\n\n{self.HEADING}\n\nBody.\n\n### Māori tohutō\n\nText.\n")
        r = self.run_check()
        self.assertIn("### Māori tohutō", r.stdout)

    def _map_with_path(self, path: str) -> None:
        mp = self.root / "tools" / "blockscan_map.json"
        cfg = json.loads(mp.read_text())
        cfg["bullets"]["apex"]["sources"][0]["path"] = path
        mp.write_text(json.dumps(cfg))

    def test_a_map_path_escaping_root_is_a_config_error(self):
        """CU6: `../` and an absolute path were read and their headings
        echoed. Refused now, as stampscan refuses a `source=` that escapes."""
        outside = self.root.parent / "blockscan-outside-probe.md"
        outside.write_text("# T\n\n## Honesty is absolute\n\n## Secret heading\n")
        self.addCleanup(outside.unlink)
        for path in (f"../{outside.name}", str(outside)):
            self._map_with_path(path)
            r = self.run_check()
            self.assertEqual(2, r.returncode, (path, r.stdout + r.stderr))
            self.assertIn("resolves outside --root", r.stderr)
            self.assertNotIn("Secret heading", r.stdout + r.stderr)

    def test_help_describes_the_unmapped_report(self):
        r = subprocess.run([sys.executable, bs.__file__, "--help"],
                           capture_output=True, text=True)
        text = " ".join(r.stdout.split())
        self.assertIn("advisory list of headings", text)
        self.assertNotIn("integrity-only", text)

    def test_module_docstring_states_the_report_scope(self):
        doc = " ".join(bs.__doc__.split())
        self.assertIn("REPORTED SCOPE", doc)
        self.assertIn("body under a doc's `#` title", doc)
        self.assertIn("mapped path resolving outside --root", doc)


class ExtractionHelpers(unittest.TestCase):
    """Unit-level coverage of the text-extraction primitives, independent of
    git or the CLI."""

    def test_extract_section_is_non_recursive(self):
        text = ("## Honesty is absolute\n\nTop text.\n\n"
               "### A nested subsection\n\nNested text.\n\n"
               "## Adaptation is continuous\n\nOther.\n")
        section = bs.extract_section(text, "## Honesty is absolute")
        self.assertNotIn("Nested text.", section)
        self.assertIn("Top text.", section)

    def test_extract_bullet_stops_at_next_top_bullet(self):
        region = ("## Doctrine\n\n"
                 "- **First:** some prose spanning\n  two lines.\n"
                 "- **Second:** other bullet.\n")
        found = bs.extract_bullet(region, "**First:**")
        self.assertIsNotNone(found)
        text, _ = found
        self.assertIn("two lines.", text)
        self.assertNotIn("Second", text)

    def test_extract_bullet_ambiguous_anchor_returns_none(self):
        region = "- **X:** one.\n- **X:** two.\n"
        self.assertIsNone(bs.extract_bullet(region, "**X:**"))


class TheRealMap(unittest.TestCase):
    """The map atelier ships, against atelier's own files."""

    ROOT = Path(__file__).resolve().parent.parent

    def test_an_edit_to_either_home_of_the_confirm_list_is_seen(self):
        """160/1280 RC4: the floor's stop-and-confirm bullet summarises the list
        in AUTONOMY.md and the record-store rule in RECORD.md, and an edit to
        either raised nothing."""
        cfg = bs.load_map(self.ROOT / "tools" / "blockscan_map.json")

        def read(path):
            return (self.ROOT / path).read_text(encoding="utf-8")

        for path, line in (
                ("docs/method/AUTONOMY.md", "## Always confirm"),
                ("docs/method/RECORD.md",
                 "## The roadmap — one file per item, a generated index")):
            def edited(p):
                return read(p).replace(line + "\n", line + "\n\nA new rule.\n") if p == path else read(p)
            with self.subTest(path=path):
                found = bs.check_costaged(self.ROOT, cfg, read, edited)
                self.assertEqual([(f.kind, f.bullet, f.source_path) for f in found],
                                 [("violation", "stop-and-confirm", path)])


class BoundedMemory(unittest.TestCase):
    """020/380 — blockscan is not a tree-walker (its unit is a small, fixed,
    hand-maintained map — see the module docstring's BOUNDED MEMORY
    section), but it used to buffer every mapped file WHOLE regardless of
    that file's size. Measured before this fix: a 7 MB larger mapped source
    document drove ~25 MB of peak-RSS growth (a ~3.6x multiplier, from the
    repeated `text.splitlines()` calls each extractor makes over the same
    text). `MAX_MAPPED_FILE_BYTES` now refuses — loudly, as a `ConfigError`
    — a mapped file over the cap rather than reading it whole, so growth
    stops at a fixed ceiling instead of scaling with the file forever.

    Runs the real CLI as a SUBPROCESS via `memprobe.run_and_measure` and
    reads peak RSS back from the kernel — see `tools/memprobe.py`."""

    BLOCKSCAN = str(TOOLS_DIR / "blockscan.py")
    ANCHOR = "**The apex:**"
    HEADING = "## Honesty is absolute"

    def _build_repo(self, extra_bytes: int) -> Path:
        tmp = Path(tempfile.mkdtemp(prefix="blockscan-mem-"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "docs" / "method").mkdir(parents=True)
        (tmp / "docs" / "build" / "templates").mkdir(parents=True)
        (tmp / "tools").mkdir()

        filler = ("x" * 200 + "\n") * (extra_bytes // 201) if extra_bytes else ""
        (tmp / "docs" / "method" / "APEX.md").write_text(
            f"# Apex\n\n{self.HEADING}\n\n" + filler +
            "Original honesty text.\n"
            "## Adaptation is continuous\n\nOther text.\n")
        (tmp / "docs" / "method" / "PROPAGATION.md").write_text(
            "# Propagation\n\n<!-- floor:begin -->\n"
            "## Doctrine\n\n- " + self.ANCHOR + " Original block wording.\n"
            "- **Concurrency:** other bullet text.\n"
            "<!-- floor:end -->\n")
        (tmp / "docs" / "build" / "templates" / "CLAUDE.md").write_text(
            "<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->\n"
            "## Doctrine\n\n- " + self.ANCHOR + " Original block wording.\n"
            "- **Concurrency:** other bullet text.\n"
            "<!-- stamp:end -->\n")
        (tmp / "tools" / "blockscan_map.json").write_text(json.dumps({
            "region": {"path": "docs/method/PROPAGATION.md",
                      "begin_marker": "floor:begin", "end_marker": "floor:end"},
            "template": {"path": "docs/build/templates/CLAUDE.md",
                        "begin_marker": "stamp:begin", "end_marker": "stamp:end"},
            "bullets": {"apex": {"anchor": self.ANCHOR,
                                 "sources": [{"path": "docs/method/APEX.md",
                                             "heading": self.HEADING}]}},
        }))
        return tmp

    def _peak_rss_for(self, extra_bytes: int) -> "memprobe.ProbeResult":
        tmp = self._build_repo(extra_bytes)
        return memprobe.run_and_measure(
            [sys.executable, self.BLOCKSCAN, "--check", "--root", str(tmp)],
            timeout=60, rss_limit_bytes=900 * 1024 * 1024)

    def test_oversized_mapped_file_is_refused_not_buffered(self):
        """The pinning case: a mapped file over `MAX_MAPPED_FILE_BYTES` must
        be REJECTED (ConfigError, exit 2) before it is ever read whole — the
        core of this fix. Fails against the pre-fix code, which read the
        file regardless of size and would have exited 0 (or reported an
        unrelated finding) instead."""
        r = self._peak_rss_for(bs.MAX_MAPPED_FILE_BYTES + (1024 * 1024))
        self.assertFalse(r.timed_out)
        self.assertFalse(r.killed_over_limit)
        self.assertEqual(2, r.returncode,
                         "an oversized mapped file must be a config error, "
                         "not silently scanned")
        self.assertIn(b"over the", r.stdout + r.stderr)

    def test_peak_memory_bounded_up_to_the_cap(self):
        """Below the cap, growth is still bounded by a fixed multiple of the
        cap itself (the repeated-splitlines overhead this fix does not
        remove) — never by the file's own unbounded size, since anything
        past the cap is refused outright by the test above."""
        small = self._peak_rss_for(100 * 1024)
        large = self._peak_rss_for(3 * 1024 * 1024)
        for r in (small, large):
            self.assertFalse(r.timed_out)
            self.assertFalse(r.killed_over_limit)
            self.assertEqual(0, r.returncode)
        growth = large.peak_rss_bytes - small.peak_rss_bytes
        # Grounded in the cap, not fitted to a measurement: even the worst
        # multiplier measured while building this fix (~3.6x) applied to the
        # ~2.9 MB delta between these two fixtures stays well under 5x it.
        bound = 5 * (3 * 1024 * 1024 - 100 * 1024)
        self.assertLess(
            growth, bound,
            f"peak RSS grew {growth / 1e6:.1f} MB for a ~2.9 MB larger "
            f"mapped source file, past the {bound / 1e6:.1f} MB bound "
            "grounded in the cap.")


class SubsectionCheck(BlockscanFixture):
    """320/340, the first slice of 320/810: an edit in an unmapped subsection
    of a mapped section is a `subsection` finding, warning-only until
    `SUBSECTION_WARN_UNTIL` and blocking from it, with the same bullet-move
    and allow-marker remedies as the direct rule. In process, because the
    date is patched and a subprocess cannot see the patch."""

    SUB_BODY = "Sub body.\n\n"

    def setUp(self):
        super().setUp()
        self.write_source("Original honesty text.\n\n### A subsection\n\n"
                          + self.SUB_BODY)
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "add subsection")

    def edit_subsection(self, text="Reworded sub body.\n\n"):
        self.write_source("Original honesty text.\n\n### A subsection\n\n" + text)
        self.stage_all()

    def run_main(self, *extra, on=None):
        when = on if on is not None else bs.SUBSECTION_WARN_UNTIL - datetime.timedelta(days=30)
        out = io.StringIO()
        with unittest.mock.patch.object(bs, "_utc_today", return_value=when), \
                contextlib.redirect_stdout(out):
            code = bs.main(["--staged", "--root", str(self.root), *extra])
        return code, out.getvalue()

    def test_a_subsection_edit_warns_and_exits_0_before_the_date(self):
        self.edit_subsection()
        code, out = self.run_main()
        self.assertEqual(code, 0, out)
        self.assertIn("subsection edit(s)", out)
        self.assertIn(bs.SUBSECTION_WARN_UNTIL.isoformat(), out)
        self.assertIn("A subsection", out)

    def test_the_day_before_the_date_is_still_a_warning(self):
        self.edit_subsection()
        code, _ = self.run_main(on=bs.SUBSECTION_WARN_UNTIL - datetime.timedelta(days=1))
        self.assertEqual(code, 0)

    def test_on_the_date_it_blocks(self):
        self.edit_subsection()
        code, out = self.run_main(on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertIn("blocking since", out)

    def test_warn_does_not_soften_it_on_the_date(self):
        self.edit_subsection()
        code, _ = self.run_main("--warn", on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 1)

    def test_json_on_the_date_reads_not_clean_and_blocking(self):
        self.edit_subsection()
        code, out = self.run_main("--json", on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 1)
        data = json.loads(out)
        self.assertFalse(data["clean"])
        self.assertEqual(data["subsection"]["count"], 1)
        self.assertTrue(data["subsection"]["blocking"])

    def test_json_before_the_date_stays_clean(self):
        self.edit_subsection()
        code, out = self.run_main("--json")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertTrue(data["clean"])
        self.assertFalse(data["subsection"]["blocking"])

    def test_moving_the_bullet_in_both_files_clears_it_on_the_date(self):
        self.edit_subsection()
        self.write_region("- **The apex:** Moved block wording.\n")
        self.write_template("- **The apex:** Moved block wording.\n")
        self.stage_all()
        code, out = self.run_main(on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 0, out)
        self.assertNotIn("subsection edit(s)", out)

    def test_moving_only_one_file_still_fires_naming_the_other(self):
        self.edit_subsection()
        self.write_region("- **The apex:** Moved block wording.\n")
        self.stage_all()
        code, out = self.run_main(on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertIn("docs/build/templates/CLAUDE.md", out)

    def test_an_allow_marker_in_the_subsection_clears_it_on_the_date(self):
        self.edit_subsection("Reworded. <!-- blockscan:allow: deliberate -->\n\n")
        code, out = self.run_main(on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 0, out)

    def test_a_bare_marker_does_not_clear_it(self):
        self.edit_subsection("Reworded. <!-- blockscan:allow -->\n\n")
        code, _ = self.run_main(on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 1)

    def test_a_subsection_added_this_commit_counts(self):
        self.write_source("Original honesty text.\n\n### A subsection\n\n"
                          + self.SUB_BODY + "### Brand new\n\nNew text.\n\n")
        self.stage_all()
        code, out = self.run_main(on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertIn("Brand new", out)

    def test_a_subsection_removed_this_commit_counts(self):
        self.write_source("Original honesty text.\n")
        self.stage_all()
        code, out = self.run_main(on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertIn("A subsection", out)

    def test_the_against_plane_reads_it_too(self):
        self.write_source("Original honesty text.\n\n### A subsection\n\nChanged.\n\n")
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "sub edit")
        out = io.StringIO()
        with unittest.mock.patch.object(bs, "_utc_today",
                                         return_value=bs.SUBSECTION_WARN_UNTIL), \
                contextlib.redirect_stdout(out):
            code = bs.main(["--against", "HEAD^", "--root", str(self.root)])
        self.assertEqual(code, 1, out.getvalue())

    def test_a_clean_tree_is_silent(self):
        code, out = self.run_main(on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 0)
        self.assertNotIn("subsection edit(s)", out)

    def test_a_fenced_heading_does_not_cut_a_subsection_short(self):
        self.write_source("Original honesty text.\n\n### A subsection\n\n"
                          "```\n## not a heading\n```\n\nFirst.\n\n")
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "fenced")
        self.write_source("Original honesty text.\n\n### A subsection\n\n"
                          "```\n## not a heading\n```\n\nSecond.\n\n")
        self.stage_all()
        code, out = self.run_main(on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        # Read as a heading, the fenced line would own the edit itself (SU6).
        self.assertIn("'### A subsection'", out)
        self.assertNotIn("'## not a heading'", out)

    def base(self, body):
        self.write_source("Original honesty text.\n\n" + body)
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "base")

    def test_a_deep_heading_under_an_unmapped_one_answers_to_the_mapped(self):
        # SU7 (M7): the nearest MAPPED ancestor, not the nearest ancestor.
        self.base("### A subsection\n\nSub.\n\n#### Deep\n\nOne.\n\n")
        self.write_source("Original honesty text.\n\n### A subsection\n\n"
                          "Sub.\n\n#### Deep\n\nTwo.\n\n")
        self.stage_all()
        code, out = self.run_main(on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertIn("'#### Deep'", out)
        self.assertIn("bullet=apex", out)

    def test_two_subsections_of_one_name_are_read_apart(self):
        # SU7 (M2): an edit to the first is not hidden by the second.
        self.base("### Same\n\nOne.\n\n### Same\n\nTwo.\n\n")
        self.write_source("Original honesty text.\n\n### Same\n\nEdited.\n\n"
                          "### Same\n\nTwo.\n\n")
        self.stage_all()
        code, out = self.run_main(on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertIn("1 subsection edit(s)", out)

    def test_a_marker_in_a_bullet_clears_a_subsection_edit(self):
        # SU7 (M3): one bullet marked and moved, the other file unmoved.
        self.edit_subsection()
        self.write_template("- **The apex:** Original block wording. "
                            "<!-- blockscan:allow: deliberate -->\n")
        self.stage_all()
        code, out = self.run_main(on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 0, out)
        self.assertIn("[skipped]", out)

    def test_the_reported_line_and_the_json_date(self):
        # SU7 (M5, M6).
        self.edit_subsection()
        _, out = self.run_main("--json")
        data = json.loads(out)
        [sub] = [f for f in data["findings"] if f["kind"] == "subsection"]
        text = (self.root / "docs/method/APEX.md").read_text().splitlines()
        self.assertEqual(text[sub["line"] - 1], "### A subsection")
        self.assertEqual(data["subsection"]["until"],
                         bs.SUBSECTION_WARN_UNTIL.isoformat())

    def test_a_rename_reads_as_one_added_and_one_removed(self):
        # SU8: neither is worded "changed", and a removed one cannot hold a marker.
        self.write_source("Original honesty text.\n\n### Renamed\n\n"
                          + self.SUB_BODY)
        self.stage_all()
        _, out = self.run_main()
        added = next(ln for ln in out.splitlines() if "'### Renamed'" in ln)
        removed = next(ln for ln in out.splitlines() if "'### A subsection'" in ln)
        self.assertIn("was added but", added)
        self.assertIn("was removed", removed)
        self.assertTrue(removed.endswith("to the bullet."), removed)

    def test_warn_does_not_say_not_blocking_on_a_run_that_blocks(self):
        # SU3: a violation and a blocking subsection finding under --warn.
        self.write_source("Reworded honesty text.\n\n### A subsection\n\n"
                          "Reworded sub body.\n\n")
        self.stage_all()
        code, out = self.run_main("--warn", on=bs.SUBSECTION_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertNotIn("not blocking this build", out)
        code, out = self.run_main("--warn")
        self.assertEqual(code, 0, out)
        self.assertIn("not blocking this build", out)

    def test_the_date_is_read_strictly_before(self):
        self.assertTrue(bs.subsection_warn_only(
            bs.SUBSECTION_WARN_UNTIL - datetime.timedelta(days=1)))
        self.assertFalse(bs.subsection_warn_only(bs.SUBSECTION_WARN_UNTIL))
        self.assertFalse(bs.subsection_warn_only(
            bs.SUBSECTION_WARN_UNTIL + datetime.timedelta(days=1)))


class SubsectionMappedElsewhere(BlockscanFixture):
    """The apex case the rule's non-recursive slice exists for: a subsection
    mapped to ANOTHER bullet answers to that bullet alone, so an edit to it
    does not fire the bullet of the section it sits in."""

    def setUp(self):
        super().setUp()
        cfg = json.loads((self.root / "tools" / "blockscan_map.json").read_text())
        cfg["bullets"]["other"] = {"anchor": "**Other:**",
                                   "sources": [{"path": "docs/method/APEX.md",
                                                "heading": "### Mapped sub"}]}
        (self.root / "tools" / "blockscan_map.json").write_text(json.dumps(cfg))
        self.write_region("- **The apex:** Original block wording.\n"
                          "- **Other:** other bullet text.\n")
        self.write_template("- **The apex:** Original block wording.\n"
                            "- **Other:** other bullet text.\n")
        self.write_source("Original honesty text.\n\n### Mapped sub\n\nM.\n\n")
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "mapped sub")

    def run_on_date(self, *extra):
        out = io.StringIO()
        with unittest.mock.patch.object(bs, "_utc_today",
                                         return_value=bs.SUBSECTION_WARN_UNTIL), \
                contextlib.redirect_stdout(out):
            code = bs.main(["--staged", "--root", str(self.root), *extra])
        return code, out.getvalue()

    def test_editing_it_does_not_fire_the_section_it_sits_in(self):
        self.write_source("Original honesty text.\n\n### Mapped sub\n\nM2.\n\n")
        self.write_region("- **The apex:** Original block wording.\n"
                          "- **Other:** other bullet moved.\n")
        self.write_template("- **The apex:** Original block wording.\n"
                            "- **Other:** other bullet moved.\n")
        self.stage_all()
        code, out = self.run_on_date()
        self.assertEqual(code, 0, out)
        self.assertNotIn("subsection edit(s)", out)

    def test_a_subsection_under_the_mapped_sub_answers_to_that_sub(self):
        self.write_source("Original honesty text.\n\n### Mapped sub\n\nM.\n\n"
                          "#### Deep\n\nDeep.\n\n")
        self.stage_all()
        code, out = self.run_on_date()
        self.assertEqual(code, 1, out)
        self.assertIn("bullet=other", out)
        self.assertNotIn("bullet=apex", out)


class ThreeStateVerdict(BlockscanFixture):
    """020/040: clean, all accepted and blocked are three states, two exit codes.
    Two bullets are mapped, so a run can excuse one and still have a live one."""

    def setUp(self):
        super().setUp()
        cfg = json.loads((self.root / "tools" / "blockscan_map.json").read_text())
        cfg["bullets"]["other"] = {"anchor": "**Other:**",
                                   "sources": [{"path": "docs/method/APEX.md",
                                                "heading": "### Mapped sub"}]}
        (self.root / "tools" / "blockscan_map.json").write_text(json.dumps(cfg))
        self.write_region("- **The apex:** Original block wording.\n"
                          "- **Other:** other bullet text.\n")
        self.write_template("- **The apex:** Original block wording.\n"
                            "- **Other:** other bullet text.\n")
        self.write_source("Original honesty text.\n\n### Mapped sub\n\nM.\n\n")
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "mapped sub")

    EXCUSED_TEXT = ("Reworded honesty text. "
                    "<!-- blockscan:allow: deliberate, template pending -->")

    def staged_json(self):
        r = subprocess.run(
            [sys.executable, bs.__file__, "--staged", "--json",
             "--root", str(self.root)], capture_output=True, text=True)
        return r.returncode, json.loads(r.stdout)

    def test_nothing_moved_is_clean(self):
        r = self.run_staged()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertTrue(r.stdout.startswith("✓ blockscan clean"), r.stdout)
        rc, doc = self.staged_json()
        self.assertEqual((0, "clean", 0, True),
                         (rc, doc["verdict"], doc["accepted"], doc["clean"]))

    def test_everything_excused_is_all_accepted_and_still_exits_0(self):
        self.write_source(self.EXCUSED_TEXT + "\n\n### Mapped sub\n\nM.\n\n")
        self.stage_all()
        r = self.run_staged()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertIn("✓ blockscan all accepted", r.stdout.splitlines()[0])
        self.assertNotIn("blockscan clean", r.stdout)
        rc, doc = self.staged_json()
        self.assertEqual((0, "accepted", 1, True),
                         (rc, doc["verdict"], doc["accepted"], doc["clean"]))

    def test_a_live_violation_is_blocked_and_exits_1(self):
        self.write_source("Original honesty text.\n\n### Mapped sub\n\nM2.\n\n")
        self.stage_all()
        r = self.run_staged()
        self.assertEqual(1, r.returncode, r.stdout + r.stderr)
        self.assertIn("✗ blockscan", r.stdout.splitlines()[0])
        self.assertNotIn("all accepted", r.stdout)
        rc, doc = self.staged_json()
        self.assertEqual((1, "blocked", False),
                         (rc, doc["verdict"], doc["clean"]))

    def test_a_live_violation_beside_an_excused_one_wins(self):
        self.write_source(self.EXCUSED_TEXT + "\n\n### Mapped sub\n\nM2.\n\n")
        self.stage_all()
        r = self.run_staged()
        self.assertEqual(1, r.returncode, r.stdout + r.stderr)
        self.assertNotIn("all accepted", r.stdout)
        rc, doc = self.staged_json()
        self.assertEqual((1, "blocked", 1),
                         (rc, doc["verdict"], doc["accepted"]))

    def test_under_warn_a_violation_is_still_blocked_in_the_verdict(self):
        self.write_source("Original honesty text.\n\n### Mapped sub\n\nM2.\n\n")
        self.stage_all()
        r = subprocess.run(
            [sys.executable, bs.__file__, "--staged", "--warn", "--json",
             "--root", str(self.root)], capture_output=True, text=True)
        self.assertEqual((0, "blocked"),
                         (r.returncode, json.loads(r.stdout)["verdict"]))


if __name__ == "__main__":
    unittest.main()
