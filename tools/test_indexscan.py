"""Tests for indexscan — a hand-maintained index names every file it maps.

Board `200/010` and `320/430`. Covers both directions (unlisted here;
listed-but-missing deferred to linkscan, pinned below so the deferral cannot
rot silently), the date rule (a dated index line may not predate the file it
links; later is an addendum and passes), the
`exclude=`/`before=` scope, the allow marker and its staleness, the config
errors `--warn` must never soften, the undeclared-repo pass that makes the
registry line safe to float to every child, and the registry wiring itself.
Stdlib only.
"""

import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))

import floor  # noqa: E402
import indexscan  # noqa: E402
import linkscan  # noqa: E402
from test_support_verdict import ThreeStateVerdict  # noqa: E402


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = indexscan.main(argv)
    return code, out.getvalue(), err.getvalue()


class Fixture(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name).resolve()

    def tearDown(self):
        self._td.cleanup()

    def write(self, rel, text="x\n"):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def scan(self):
        tally = indexscan.Tally()
        findings = indexscan.scan_paths([self.root], self.root, tally)
        return sorted((f.kind, f.entry) for f in findings), tally


class Unlisted(Fixture):
    def test_an_unlisted_file_is_a_finding_and_a_linked_one_is_not(self):
        self.write("docs/log/a.md")
        self.write("docs/log/b.md")
        self.write("docs/LOG.md", "# Log\n<!-- indexscan:maps dir=log match=*.md -->\n"
                   "- [a](log/a.md)\n")
        got, tally = self.scan()
        self.assertEqual(got, [("unlisted", "docs/log/b.md")])
        self.assertEqual((tally.indexes, tally.declarations, tally.entries), (1, 1, 2))

    def test_a_code_span_names_a_catalogue_entry(self):
        self.write("tools/one.py")
        self.write("tools/two.py")
        self.write("tools/README.md", "# t\n<!-- indexscan:maps dir=. match=*.py -->\n"
                   "## `one.py` — first\n| `tools/two.py --flag` | second |\n")
        got, _ = self.scan()
        self.assertEqual(got, [])

    def test_a_directory_entry_is_listed_by_a_link_into_it(self):
        self.write("inst/tool/README.md")
        self.write("inst/other/main.py")
        self.write("inst/README.md", "# i\n<!-- indexscan:maps dir=. match=* -->\n"
                   "[tool](tool/README.md)\n")
        got, _ = self.scan()
        self.assertEqual(got, [("unlisted", "inst/other")])

    def test_the_index_file_itself_is_never_an_entry(self):
        self.write("d/README.md", "# d\n<!-- indexscan:maps dir=. match=*.md -->\n")
        got, _ = self.scan()
        self.assertEqual(got, [])

    def test_a_fenced_link_is_an_example_not_a_listing(self):
        self.write("d/x/a.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md -->\n"
                   "```\n[a](x/a.md)\n```\n")
        got, _ = self.scan()
        self.assertEqual(got, [("unlisted", "d/x/a.md")])

    def test_a_root_relative_link_resolves_against_root(self):
        self.write("d/x/a.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md -->\n"
                   "[a](/d/x/a.md)\n")
        got, _ = self.scan()
        self.assertEqual(got, [])

    def test_several_declarations_in_one_index(self):
        self.write("d/a/1.md")
        self.write("d/b/2.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=a match=*.md -->\n"
                   "<!-- indexscan:maps dir=b match=*.md -->\n[1](a/1.md)\n")
        got, tally = self.scan()
        self.assertEqual(got, [("unlisted", "d/b/2.md")])
        self.assertEqual(tally.declarations, 2)

    def test_a_vanished_directory_is_a_finding_not_a_crash(self):
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=gone match=*.md -->\n")
        got, _ = self.scan()
        self.assertEqual(got, [("missing-dir", "d/gone")])

    def test_findings_exit_1_and_warn_exits_0(self):
        self.write("d/x/a.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md -->\n")
        self.assertEqual(run(["--root", str(self.root)])[0], 1)
        code, out, _ = run(["--warn", "--root", str(self.root)])
        self.assertEqual(code, 0)
        self.assertIn("unlisted", out)
        self.assertIn("advisory only", out)

    def test_json_carries_the_counts(self):
        self.write("d/x/a.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md -->\n")
        code, out, _ = run(["--json", "--root", str(self.root)])
        doc = json.loads(out)
        self.assertFalse(doc["clean"])
        self.assertEqual(doc["checked"]["declarations"], 1)
        self.assertEqual(set(doc["suppressed"]),
                         {"by_allow_marker", "by_allow_marker_kind",
                          "by_exclude", "by_before", "files_by_ignore_glob"})

    def test_ignored_files_inside_git_are_not_entries(self):
        """The shared walk is git-aware: a gitignored file can never be
        committed, so it can never be an entry an index owes a line to."""
        if subprocess.run(["git", "--version"], capture_output=True).returncode:
            self.skipTest("git unavailable")
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.write(".gitignore", "*.tmp\n")
        self.write("d/x/a.md")
        self.write("d/x/scratch.tmp")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=* -->\n[a](x/a.md)\n")
        got, _ = self.scan()
        self.assertEqual(got, [])


class ListedButMissingIsLinkscans(Fixture):
    """The other direction is deferred, not dropped: a dangling index link is
    linkscan's finding (enforced, both planes). Pinned here so a change to
    either tool that opens the gap reds this test."""

    def test_a_dangling_index_link_is_caught_by_linkscan_not_indexscan(self):
        self.write("d/x/a.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md -->\n"
                   "[a](x/a.md)\n[gone](x/gone.md)\n")
        got, _ = self.scan()
        self.assertEqual(got, [])
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = linkscan.main(["--root", str(self.root), str(self.root / "d")])
        self.assertEqual(code, 1)
        self.assertIn("gone.md", out.getvalue())


class Exclusion(Fixture):
    def test_exclude_glob_is_counted_not_reported(self):
        self.write("d/x/a.md")
        self.write("d/x/template.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md "
                   "exclude=template.md -->\n[a](x/a.md)\n")
        got, tally = self.scan()
        self.assertEqual(got, [])
        self.assertEqual(tally.by_exclude, 1)

    def test_before_makes_old_dated_records_blameless(self):
        self.write("d/x/2026-01-05-old.md")
        self.write("d/x/2026-03-01-new.md")
        self.write("d/x/undated.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md "
                   "before=2026-02-01 -->\n")
        got, tally = self.scan()
        self.assertEqual(got, [("unlisted", "d/x/2026-03-01-new.md"),
                               ("unlisted", "d/x/undated.md")])
        self.assertEqual(tally.by_before, 1)


class AllowMarker(Fixture):
    def _index(self, marker):
        self.write("d/x/a.md")
        self.write("d/x/b.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md -->\n"
                   f"{marker}\n[a](x/a.md)\n")

    def test_a_reasoned_marker_exempts_exactly_one_entry(self):
        self._index("<!-- indexscan:allow: b.md owed by a fixture finding -->")
        got, tally = self.scan()
        self.assertEqual(got, [])
        self.assertEqual(tally.by_marker, 1)

    def test_a_marker_with_no_reason_exempts_nothing(self):
        self._index("<!-- indexscan:allow: b.md -->")
        got, tally = self.scan()
        self.assertEqual(got, [("unlisted", "d/x/b.md")])
        self.assertEqual(tally.by_marker, 0)

    def test_a_marker_for_a_listed_entry_is_stale(self):
        self._index("<!-- indexscan:allow: a.md was owed, now listed -->\n[b](x/b.md)")
        got, _ = self.scan()
        self.assertEqual(got, [("stale-allow", "a.md")])

    def test_a_marker_for_a_missing_entry_is_stale(self):
        self._index("<!-- indexscan:allow: nope.md never existed -->\n[b](x/b.md)")
        got, _ = self.scan()
        self.assertEqual(got, [("stale-allow", "nope.md")])

    def test_one_marker_exempts_one_entry_not_its_namesake_elsewhere(self):
        """IX3 (160/700): a name unlisted in two mapped directories needs a
        marker each; the first marker used to exempt both."""
        self.write("d/x/a.md")
        self.write("d/y/a.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md -->\n"
                   "<!-- indexscan:maps dir=y match=*.md -->\n"
                   "<!-- indexscan:allow: a.md owed by a fixture finding -->\n")
        got, tally = self.scan()
        self.assertEqual(got, [("unlisted", "d/y/a.md")])
        self.assertEqual(tally.by_marker, 1)

    def test_a_second_marker_for_one_entry_is_stale(self):
        """IX3: a duplicate marker was silently ignored, never reported."""
        self._index("<!-- indexscan:allow: b.md owed by one finding -->\n"
                    "<!-- indexscan:allow: b.md owed by another finding -->")
        got, tally = self.scan()
        self.assertEqual(got, [("stale-allow", "b.md")])
        self.assertEqual(tally.by_marker, 1)

    def test_the_shared_grammar_parses_it(self):
        self.assertEqual(indexscan.parse_allow("indexscan:allow: f.py why so"),
                         ("f.py", "why so"))
        self.assertIsNone(indexscan.parse_allow("indexscan:allow: <entry> <reason>"))
        self.assertIsNone(indexscan.parse_allow("indexscan:allow:"))


class DateRule(Fixture):
    """`320/430`'s second residual: an index line whose date or time cannot
    be true of the file it links. Only 'the line predates the file' fires —
    later is an addendum, which the real session index is full of."""

    DECL = "<!-- indexscan:maps dir=log match=*.md -->\n"

    def index(self, *lines, files=("2026-07-14-1200-x.md",), decl=None):
        for f in files:
            self.write(f"d/log/{f}")
        self.write("d/I.md", "# i\n" + (decl or self.DECL) + "\n".join(lines) + "\n")

    def dates(self):
        got, tally = self.scan()
        return [g for g in got if g[0] != "unlisted"], tally

    def test_a_line_dated_before_its_file_is_flagged(self):
        self.index("- [2026-07-13 · early](log/2026-07-14-1200-x.md) — t")
        got, tally = self.dates()
        self.assertEqual(got, [("date-mismatch", "d/log/2026-07-14-1200-x.md")])
        self.assertEqual(tally.dated_lines, 1)

    def test_an_exact_time_before_the_file_start_is_flagged(self):
        self.index("- [2026-07-14 · 1100 UTC · early](log/2026-07-14-1200-x.md) — t")
        self.assertEqual(self.dates()[0],
                         [("date-mismatch", "d/log/2026-07-14-1200-x.md")])

    def test_matching_and_later_lines_pass(self):
        self.index("- [2026-07-14 · 1200 UTC · same](log/2026-07-14-1200-x.md)",
                   "- [2026-07-14 · 1830 UTC · later time](log/2026-07-14-1200-x.md)",
                   "- [2026-07-14 · no time](log/2026-07-14-1200-x.md)",
                   "- [2026-07-16 · addendum · later day](log/2026-07-14-1200-x.md)")
        got, tally = self.dates()
        self.assertEqual(got, [])
        self.assertEqual(tally.dated_lines, 4)

    def test_an_approximate_time_is_never_compared(self):
        self.index("- [2026-07-14 · ~1100 UTC · rough](log/2026-07-14-1200-x.md)")
        self.assertEqual(self.dates()[0], [])

    def test_a_counter_numbered_file_has_no_time_to_compare(self):
        self.index("- [2026-07-10 · 0100 UTC · t](log/2026-07-10-01-old.md)",
                   files=("2026-07-10-01-old.md",))
        self.assertEqual(self.dates()[0], [])

    def test_an_undated_index_is_untouched(self):
        """No dates in the link text, or no dates in the file names: nothing
        to compare, so nothing to fire on — the rule cannot red such an index."""
        self.index("- [ADR five](log/2026-07-14-1200-x.md)",
                   "- [2026-07-13 · looks dated](log/undated-name.md)",
                   files=("2026-07-14-1200-x.md", "undated-name.md"))
        got, tally = self.dates()
        self.assertEqual(got, [])
        self.assertEqual(tally.dated_lines, 0)

    def test_only_the_leading_link_of_a_list_item_counts(self):
        self.index("- [Title](log/2026-07-14-1200-x.md) — see [2026-07-01](log/"
                   "2026-07-14-1200-x.md)",
                   "Prose [2026-07-01 · x](log/2026-07-14-1200-x.md)",
                   "```", "- [2026-07-01 · fenced](log/2026-07-14-1200-x.md)", "```")
        self.assertEqual(self.dates()[0], [])

    def test_an_impossible_date_is_not_our_class(self):
        self.index("- [2026-13-45 · junk](log/2026-07-14-1200-x.md)")
        self.assertEqual(self.dates()[0], [])

    def test_a_link_into_a_directory_entry_is_compared_by_the_entry_name(self):
        self.write("d/log/2026-07-14-1200-bundle/part.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=log match=* -->\n"
                   "- [2026-07-01 · t](log/2026-07-14-1200-bundle/part.md)\n")
        self.assertEqual(self.dates()[0],
                         [("date-mismatch", "d/log/2026-07-14-1200-bundle")])

    def test_excluded_and_unmatched_entries_are_not_answered_for(self):
        self.index("- [2026-07-01 · t](log/2026-07-14-1200-x.md)",
                   decl="<!-- indexscan:maps dir=log match=*.md "
                        "exclude=2026-07-14-*.md -->\n")
        self.assertEqual(self.dates()[0], [])

    def test_the_scoped_marker_on_the_line_exempts_that_line_only(self):
        mark = ("<!-- indexscan:allow:date-mismatch: 2026-07-14-1200-x.md "
                "back-dated on purpose -->")
        self.index(f"- [2026-07-01 · t](log/2026-07-14-1200-x.md) {mark}",
                   "- [2026-07-02 · u](log/2026-07-14-1200-x.md)")
        got, tally = self.dates()
        self.assertEqual(got, [("date-mismatch", "d/log/2026-07-14-1200-x.md")])
        self.assertEqual(tally.by_marker, 1)
        self.assertEqual(
            [f.line for f in indexscan.scan_paths([self.root], self.root,
                                                  indexscan.Tally())], [4])

    def test_a_marker_off_its_line_or_for_another_entry_is_stale(self):
        self.index("<!-- indexscan:allow:date-mismatch: 2026-07-14-1200-x.md "
                   "not on the line -->",
                   "- [2026-07-14 · fine](log/2026-07-14-1200-x.md) "
                   "<!-- indexscan:allow:date-mismatch: other.md wrong name -->")
        got, _ = self.dates()
        self.assertEqual(got, [("stale-allow", "2026-07-14-1200-x.md"),
                               ("stale-allow", "other.md")])

    def test_a_marker_naming_the_wrong_entry_does_not_exempt(self):
        self.index("- [2026-07-01 · t](log/2026-07-14-1200-x.md) "
                   "<!-- indexscan:allow:date-mismatch: other.md oops -->")
        got, tally = self.dates()
        self.assertEqual(got, [("date-mismatch", "d/log/2026-07-14-1200-x.md"),
                               ("stale-allow", "other.md")])
        self.assertEqual(tally.by_marker, 0)

    def test_the_unscoped_unlisted_marker_does_not_exempt_a_date_mismatch(self):
        self.index("<!-- indexscan:allow: 2026-07-14-1200-x.md was owed -->",
                   "- [2026-07-01 · t](log/2026-07-14-1200-x.md)")
        got, _ = self.dates()
        self.assertEqual(got, [("date-mismatch", "d/log/2026-07-14-1200-x.md"),
                               ("stale-allow", "2026-07-14-1200-x.md")])

    def test_before_scopes_the_date_rule_and_counts_what_it_excused(self):
        # 160/810 DM1: a frozen entry is blameless for `unlisted`, and every
        # remedy for a misdated line edits it, so it is blameless here too.
        self.index("- [2026-07-01 · t](log/2026-07-14-1200-x.md)",
                   decl="<!-- indexscan:maps dir=log match=*.md "
                        "before=2026-08-01 -->\n")
        got, tally = self.dates()
        self.assertEqual(got, [])
        self.assertEqual(tally.by_before, 2)   # the entry, and the line
        self.assertEqual(tally.dated_lines, 0)  # a frozen line is not compared

    def test_before_does_not_excuse_a_later_entry(self):
        self.index("- [2026-07-01 · t](log/2026-07-14-1200-x.md)",
                   decl="<!-- indexscan:maps dir=log match=*.md "
                        "before=2026-07-14 -->\n")
        self.assertEqual(self.dates()[0],
                         [("date-mismatch", "d/log/2026-07-14-1200-x.md")])

    def test_an_unknown_marker_kind_exempts_nothing(self):
        # 160/810 DM2: the first version of the date rule read any kind other
        # than `date-mismatch` as an `unlisted` exemption.
        self.write("d/log/a.md")
        self.write("d/log/b.md")
        self.write("d/I.md", "# i\n" + self.DECL + "[a](log/a.md)\n"
                   "<!-- indexscan:allow:slug: b.md a mistyped scope -->\n")
        got, tally = self.scan()
        self.assertEqual(got, [("stale-allow", "b.md"),
                               ("unlisted", "d/log/b.md")])
        self.assertEqual(tally.by_marker, 0)

    def test_a_differently_cased_kind_is_unknown_too(self):
        self.index("- [2026-07-01 · t](log/2026-07-14-1200-x.md) "
                   "<!-- indexscan:allow:Date-Mismatch: 2026-07-14-1200-x.md r -->")
        got, tally = self.dates()
        self.assertEqual(got, [("date-mismatch", "d/log/2026-07-14-1200-x.md"),
                               ("stale-allow", "2026-07-14-1200-x.md")])
        self.assertEqual(tally.by_marker, 0)

    def test_an_impossible_date_is_not_counted_as_compared(self):
        # 160/810 DM3.
        self.index("- [2026-13-45 · junk](log/2026-07-14-1200-x.md)")
        self.assertEqual(self.dates()[1].dated_lines, 0)

    def test_the_marker_count_says_what_each_marker_exempted(self):
        # 160/810 DM12.
        self.write("d/log/2026-07-14-1200-x.md")
        self.write("d/log/o.md")
        self.write("d/I.md", "# i\n" + self.DECL +
                   "<!-- indexscan:allow: o.md owed -->\n"
                   "- [2026-07-01 · t](log/2026-07-14-1200-x.md) "
                   "<!-- indexscan:allow:date-mismatch: 2026-07-14-1200-x.md r -->\n")
        code, out, _ = run(["--root", str(self.root)])
        self.assertEqual(code, 0, out)
        self.assertIn("2 by allow-marker", out)
        self.assertIn("allow-marker breakdown: date-mismatch×1, unlisted×1", out)
        doc = json.loads(run(["--json", "--root", str(self.root)])[1])
        self.assertEqual({"date-mismatch": 1, "unlisted": 1},
                         doc["suppressed"]["by_allow_marker_kind"])

    def test_the_finding_names_the_three_causes_and_where_the_marker_goes(self):
        self.index("- [2026-07-01 · t](log/2026-07-14-1200-x.md)")
        code, out, _ = run(["--root", str(self.root)])
        self.assertIn("the file is named by its creation time", out)
        self.assertIn("AFTER the link", out)
        self.assertIn("indexscan:allow:date-mismatch: 2026-07-14-1200-x.md",
                      out)

    def test_the_cap_holds_and_is_counted(self):
        self.index(*[f"- [2026-07-01 · {i}](log/2026-07-14-1200-x.md)"
                     for i in range(5)])
        old = indexscan.MAX_MATERIALIZED_FINDINGS
        indexscan.MAX_MATERIALIZED_FINDINGS = 3
        try:
            tally = indexscan.Tally()
            findings = indexscan.scan_paths([self.root], self.root, tally)
        finally:
            indexscan.MAX_MATERIALIZED_FINDINGS = old
        self.assertEqual((len(findings), tally.findings_over_cap), (3, 2))
        code, out, _ = run(["--warn", "--root", str(self.root)])
        self.assertIn("date-mismatch", out)

    def test_warn_exits_0_findings_exit_1_and_json_carries_the_count(self):
        self.index("- [2026-07-01 · t](log/2026-07-14-1200-x.md)")
        self.assertEqual(run(["--root", str(self.root)])[0], 1)
        self.assertEqual(run(["--warn", "--root", str(self.root)])[0], 0)
        doc = json.loads(run(["--json", "--root", str(self.root)])[1])
        self.assertEqual(doc["checked"]["dated_lines"], 1)
        self.assertEqual(doc["findings"][0]["kind"], "date-mismatch")

    def test_the_marker_grammar_parses_both_forms(self):
        self.assertEqual(indexscan.parse_allow_scoped(
            "indexscan:allow:date-mismatch: f.md why so"),
            ("date-mismatch", "f.md", "why so"))
        self.assertEqual(indexscan.parse_allow_scoped("indexscan:allow: f.md why so"),
                         ("", "f.md", "why so"))
        self.assertIsNone(indexscan.parse_allow_scoped(
            "indexscan:allow:date-mismatch: f.md"))
        # Quoted in documentation with its placeholders unfilled: not a marker.
        self.assertIsNone(indexscan.parse_allow_scoped(
            "`<!-- indexscan:allow:date-mismatch: <entry> <reason> -->`"))

    def test_documentation_quoting_the_scoped_form_raises_no_stale_allow(self):
        self.write("d/log/a.md")
        self.write("d/I.md", "# i\n" + self.DECL + "[a](log/a.md)\n"
                   "Write `<!-- indexscan:allow:date-mismatch: <entry> <reason> -->`"
                   " on the line.\n")
        self.assertEqual(self.scan()[0], [])


class Declarations(Fixture):
    def test_a_declared_index_reports_coverage_without_a_warning(self):
        """115/130: the coverage line counts the files opened and the
        declarations checked, and warns only when there were none."""
        self.write("d/x/a.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md -->\n"
                   "- [a](x/a.md)\n")
        code, out, _ = run(["--root", str(self.root)])
        self.assertEqual(code, 0)
        self.assertIn("coverage: 2 Markdown file(s) opened \u00b7 1 "
                      "declaration(s) checked", out)
        self.assertNotIn("scanned nothing", out)

    def test_quoted_syntax_is_not_a_declaration(self):
        self.write("d/x/a.md")
        self.write("d/I.md", "# i\nWrite `<!-- indexscan:maps dir=x match=*.md -->`.\n"
                   "```\n<!-- indexscan:maps dir=x match=*.md -->\n```\n")
        got, tally = self.scan()
        self.assertEqual(got, [])
        self.assertEqual(tally.declarations, 0)

    def test_config_errors_exit_2_even_under_warn(self):
        cases = {
            "unknown key": "<!-- indexscan:maps dir=x match=*.md exlude=y -->",
            "missing match": "<!-- indexscan:maps dir=x -->",
            "escapes root": "<!-- indexscan:maps dir=../../.. match=* -->",
            "absolute dir": "<!-- indexscan:maps dir=/etc match=* -->",
            "bad date": "<!-- indexscan:maps dir=x match=* before=2026-02-30 -->",
            "not key=value": "<!-- indexscan:maps dir=x match=* stray -->",
            "unclosed": "<!-- indexscan:maps dir=x match=*",
            "repeated key": "<!-- indexscan:maps dir=x dir=y match=* -->",
            "braces": "<!-- indexscan:maps dir=x match={a,b}.md -->",
        }
        for label, line in cases.items():
            with self.subTest(label):
                self.write("d/I.md", f"# i\n{line}\n")
                (self.root / "d" / "x").mkdir(parents=True, exist_ok=True)
                code, _, err = run(["--warn", "--root", str(self.root)])
                self.assertEqual(code, 2, err)
                self.assertIn("d/I.md:2", err)

    def test_a_symlinked_dir_outside_root_exits_2_and_names_nothing(self):
        """IX2 (160/700): `dir=` was contained textually only, so a committed
        symlink inside the repo led the walk outside and printed the outside
        directory's file names as findings."""
        with tempfile.TemporaryDirectory() as outside:
            Path(outside, "secret-name.md").write_text("x\n", encoding="utf-8")
            (self.root / "d").mkdir(parents=True, exist_ok=True)
            (self.root / "d" / "x").symlink_to(outside)
            self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md -->\n")
            code, out, err = run(["--warn", "--root", str(self.root)])
            self.assertEqual(code, 2, out + err)
            self.assertIn("d/I.md:2", err)
            self.assertNotIn("secret-name", out + err)

    def test_a_symlinked_dir_inside_root_is_still_mapped(self):
        self.write("d/real/a.md")
        (self.root / "d" / "x").symlink_to(self.root / "d" / "real")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md -->\n")
        got, _ = self.scan()
        self.assertEqual(got, [("unlisted", "d/x/a.md")])

    def test_a_dead_glob_on_a_non_empty_dir_is_a_visible_count(self):
        """IX5: a declaration whose globs match nothing used to read as a
        clean head with nothing to show for it."""
        self.write("d/x/a.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.txt -->\n")
        code, out, _ = run(["--root", str(self.root)])
        self.assertEqual(code, 0)
        self.assertIn("1 declaration(s) matching nothing in a non-empty "
                      "directory", out)

    def test_two_declarations_on_one_dir_count_each_entry_once(self):
        """IX5: two declarations mapping one directory double-counted."""
        self.write("d/x/a.md")
        self.write("d/x/b.md")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=*.md -->\n"
                   "<!-- indexscan:maps dir=x match=a* -->\n"
                   "[a](x/a.md) [b](x/b.md)\n")
        _, tally = self.scan()
        self.assertEqual(tally.entries, 2)

    def test_a_dir_that_is_a_file_says_so(self):
        """IX8 (c): `missing-dir` said "does not exist" of a file."""
        self.write("d/x")
        self.write("d/I.md", "# i\n<!-- indexscan:maps dir=x match=* -->\n")
        tally = indexscan.Tally()
        findings = indexscan.scan_paths([self.root], self.root, tally)
        self.assertEqual(["missing-dir"], [f.kind for f in findings])
        self.assertIn("is a file", findings[0].detail)

    def test_an_unreasoned_ignore_glob_exits_2(self):
        self.write(".indexscanignore", "fixtures/\n")
        self.assertEqual(run(["--root", str(self.root)])[0], 2)

    def test_a_reasoned_ignore_glob_skips_a_fixture_index(self):
        self.write(".indexscanignore", "fixtures/  # quotes the syntax raw\n")
        self.write("fixtures/I.md", "<!-- indexscan:maps dir=gone match=* -->\n")
        got, tally = self.scan()
        self.assertEqual(got, [])
        self.assertEqual(tally.files_by_glob, 1)

    def test_a_missing_path_argument_exits_2(self):
        self.assertEqual(run(["--root", str(self.root), "nope"])[0], 2)


class UndeclaredRepo(Fixture):
    """Children float on floor.py@main: the registry line reaches every child
    on its next run. It must check nothing — and pass — until a child
    declares an index."""

    def test_an_undeclared_repo_passes_and_says_it_checked_nothing(self):
        self.write("README.md", "# r\n[a](docs/a.md)\n")
        self.write("docs/a.md")
        self.write("docs/sessions/2026-01-01-x.md")
        for argv in (["--root", str(self.root)],
                     ["--warn", "--root", str(self.root), str(self.root)]):
            code, out, _ = run(argv)
            self.assertEqual(code, 0)
            self.assertIn("no index declares", out)
            self.assertIn("0 declaration(s)", out)
            # 115/130: and it says plainly that the check is not in scope
            # here (no declaration exists), as a state, not an alarm.
            self.assertIn("coverage: 3 Markdown file(s) opened \u00b7 0 "
                          "declaration(s) checked \u2014 not in scope here: "
                          "no index declares a mapped directory.", out)
            self.assertNotIn("scanned nothing", out)
            self.assertNotIn("covers nothing", out)
            self.assertNotIn("\u26a0", out)

    def test_json_says_not_in_scope_rather_than_scanned_nothing(self):
        self.write("README.md", "# r\n")
        code, out, _ = run(["--json", "--root", str(self.root)])
        self.assertEqual(code, 0)
        self.assertEqual({"files_opened": 1, "declarations_checked": 0,
                          "scanned_nothing": False, "in_scope": False},
                         json.loads(out)["coverage"])

    def test_an_empty_tree_still_warns_that_it_scanned_nothing(self):
        code, out, _ = run(["--root", str(self.root)])
        self.assertEqual(code, 0)
        self.assertIn("coverage: 0 Markdown file(s) opened", out)
        self.assertIn("scanned nothing", out)

    def test_the_floor_runs_it_clean_on_an_undeclared_repo(self):
        self.write("docs/a.md", "# a\n")
        for plane in ("ci", "hook"):
            with self.subTest(plane=plane):
                if plane == "hook":
                    subprocess.run(["git", "init", "-q", str(self.root)], check=True)
                r = subprocess.run(
                    [sys.executable, str(TOOLS_DIR / "floor.py"), "--plane", plane,
                     "--root", str(self.root), "--tools", str(TOOLS_DIR), "--json"],
                    capture_output=True, text=True, cwd=self.root)
                results = {x["name"]: x for x in json.loads(r.stdout)["results"]}
                self.assertEqual(results["indexscan"]["state"], "warn-only")
                self.assertEqual(results["indexscan"]["rc"], 0, r.stderr)


class Registry(unittest.TestCase):
    def test_registered_warn_only_on_both_planes(self):
        s = floor.BY_NAME["indexscan"]
        for argv in (s.hook, s.ci, s.advisory):
            self.assertIn("--warn", argv)
        self.assertTrue(s.warns_only("hook") and s.warns_only("ci"))
        self.assertEqual(s.default_scope, "root")
        self.assertFalse(s.opt_in)

    def test_selftest_passes(self):
        r = subprocess.run([sys.executable, str(TOOLS_DIR / "indexscan.py"),
                            "--selftest"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class AtelierAdoption(unittest.TestCase):
    """atelier declares its own indexes (the census named them). Pinned so a
    declaration deleted in passing is noticed — an index that silently stops
    declaring is a check that silently stops running."""

    def test_atelier_declares_its_three_indexes(self):
        """The fourth, the session index `docs/SESSIONS.md`, was retired on
        2026-11-20 (`010/270`): the folder of session files is the index, so
        nothing is left to drift from it."""
        repo = TOOLS_DIR.parent
        for rel in ("docs/decisions/README.md", "tools/README.md",
                    "instruments/README.md"):
            with self.subTest(index=rel):
                decls, _, _ = indexscan.discover(repo / rel, rel)
                self.assertTrue(decls, f"{rel} carries no indexscan:maps line")


class IndexscanVerdict(ThreeStateVerdict, unittest.TestCase):
    """020/040: clean, all accepted and blocked are three states, two exit codes."""
    module = indexscan
    NAME = "indexscan"
    DECL_X = "# i\n<!-- indexscan:maps dir=x match=*.md -->\n"
    CLEAN = {"d/x/a.md": "x\n", "d/I.md": DECL_X + "[a](x/a.md)\n"}
    EXCUSED = {"d/x/a.md": "x\n", "d/x/b.md": "x\n",
               "d/I.md": DECL_X + "<!-- indexscan:allow: b.md owed by a fixture -->\n"
                                  "[a](x/a.md)\n"}
    LIVE = {"e/y/c.md": "x\n",
            "e/I.md": "# i\n<!-- indexscan:maps dir=y match=*.md -->\n"}

    def test_the_two_header_hatches_make_the_run_accepted(self):
        for hatch in ("exclude=b.md", "before=2026-02-01"):
            with self.subTest(hatch=hatch):
                files = {"d/x/a.md": "x\n",
                         "d/x/2026-01-01-b.md" if "before" in hatch else "d/x/b.md": "x\n",
                         "d/I.md": "# i\n<!-- indexscan:maps dir=x match=*.md "
                                   f"{hatch} -->\n[a](x/a.md)\n"}
                rc, doc = self.run_json(files)
                self.assertEqual((0, "accepted", 1),
                                 (rc, doc["verdict"], doc["accepted"]))

    def test_an_ignored_file_makes_the_run_accepted(self):
        files = {**self.LIVE, ".indexscanignore": "# a reasoned exemption\ne/I.md\n"}
        rc, out = self.run_scan(files)
        self.assertEqual(0, rc)
        self.assertIn("1 file(s) by .indexscanignore", out.splitlines()[0])

    def test_no_declaration_at_all_stays_clean(self):
        rc, doc = self.run_json({"a.md": "plain\n"})
        self.assertEqual((0, "clean", 0), (rc, doc["verdict"], doc["accepted"]))


if __name__ == "__main__":
    unittest.main()
