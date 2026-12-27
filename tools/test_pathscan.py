"""Stdlib-only tests for pathscan (no pytest needed): `python3 -m unittest`."""

import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

try:
    # `python3 -m unittest tools.test_pathscan` from the repo root — tools/
    # is a namespace package (no __init__.py needed), so this is a proper
    # package-relative import.
    from . import pathscan as ps
except ImportError:
    # `cd tools && python3 -m unittest test_pathscan` (what CI uses) — no
    # parent package in scope, fall back to the plain top-level import.
    import pathscan as ps

import memprobe
from test_support_verdict import ThreeStateVerdict

TOOLS_DIR = Path(__file__).resolve().parent


def cand(line):
    return list(ps.iter_candidates(line))


class CandidateDetection(unittest.TestCase):
    def test_known_top_dir_prefix_is_candidate(self):
        self.assertIn("docs/method/00-APEX.md", cand("see docs/method/00-APEX.md"))

    def test_known_extension_suffix_is_candidate_without_top_dir(self):
        self.assertIn("some/other/thing.py", cand("see some/other/thing.py"))

    def test_backtick_wrapped_path_is_candidate(self):
        self.assertIn("tools/pathscan.py", cand("see `tools/pathscan.py` here"))

    def test_no_slash_never_a_candidate(self):
        # A single-segment mention (no directory) never matches — the token
        # regex requires at least one '/', a deliberate floor against
        # flagging every dotted abbreviation/version as a "path".
        self.assertEqual([], cand("see LICENSE and CLAUDE.md and v1.2.3"))

    def test_fraction_not_a_candidate(self):
        self.assertEqual([], cand("reduced scope by 3/4 of the work"))

    def test_unrelated_slashed_prose_without_cue_not_a_candidate(self):
        # Neither a known top-dir prefix nor a known extension suffix.
        self.assertEqual([], cand("this/that is not a path we recognise"))

    def test_trailing_sentence_period_trimmed(self):
        self.assertIn("tools/pathscan.py", cand("See `tools/pathscan.py`."))

    def test_double_trailing_dot_left_alone(self):
        got = cand("a stray docs/x.md..")
        self.assertTrue(got == [] or got[0] != "docs/x.md")


class GlobExemption(unittest.TestCase):
    def test_glob_star_exempt(self):
        self.assertEqual([], cand("try `src/**/*.go` as an example"))

    def test_glob_question_mark_exempt(self):
        self.assertEqual([], cand("docs/method/ch?.md is a glob-ish example"))

    def test_wildcard_does_not_split_the_token(self):
        # Regression: the lookbehind must exclude `*`/`?` too, not just
        # \w/./ — otherwise a match can spuriously START right after the
        # wildcard, splitting e.g. `toolu_*.txt/.json` into a truncated
        # `.txt/.json` candidate that then dodges the glob-placeholder
        # filter entirely (found live on this repo's own baseline run).
        got = cand("older `<uuid>/toolu_*.txt/.json` files")
        self.assertNotIn(".txt/.json", got)
        self.assertEqual([], got)


class RootAnchoredTokenSkippedWhole(unittest.TestCase):
    """E8 — reported by a child repo 2026-08-09, fixed 2026-08-10.

    The docstring has always claimed a leading-`/` root-anchored mention is
    SKIPPED. It was skipped only when the path held no hyphen: the lookbehind
    excluded `/`, `\\w`, `.`, `*` and `?` but NOT `-`, so a match could resync
    mid-token at the first hyphen and emit a truncated path nobody wrote.
    `/.well-known/security.txt` came out as `known/security.txt` and was
    reported missing against a file that plainly existed.

    Same shape as `test_wildcard_does_not_split_the_token` above, and the
    same invariant closes both: the lookbehind must exclude EVERY character
    the token class accepts, plus `/`. These tests pin the invariant from
    both sides — a root-anchored token is skipped WHOLE, and a hyphenated
    token that is NOT root-anchored is still caught."""

    def _findings(self, text):
        return ps.scan_text(ps.Path("/nonexistent-root-xyz/t.md"),
                            ps.Path("/nonexistent-root-xyz"), text)

    def test_reported_case_yields_no_truncated_candidate(self):
        got = cand("Published at /.well-known/security.txt on the site.")
        self.assertNotIn("known/security.txt", got)
        self.assertEqual([], got)

    def test_hyphen_in_any_earlier_segment_resyncs(self):
        # Not dot-directories at large: ANY hyphen before the last `/`.
        self.assertEqual([], cand("see /docs/some-dir/x.md here"))
        self.assertEqual([], cand("see /a/b-c/d.md here"))

    def test_unhyphenated_root_anchored_still_skipped(self):
        # This shape was ALREADY skipped — the bug hid behind it, because the
        # docstring's claim read as true whenever the path had no hyphen.
        self.assertEqual([], cand("see /docs/x.md here"))

    def test_blanked_placeholder_tail_is_skipped(self):
        # The docstring names this exact case ("the tail of a just-blanked
        # `<placeholder>`") as skipped. It was not: blanking `<plugin-path>`
        # left `/.claude-plugin/plugin.json`, which resynced to
        # `plugin/plugin.json`. Live on this repo's own review corpus.
        got = cand("run `<plugin-path>/.claude-plugin/plugin.json` to check")
        self.assertNotIn("plugin/plugin.json", got)
        self.assertEqual([], got)

    def test_home_anchored_path_is_skipped(self):
        # `~/.claude/skills/create-repo/SKILL.md` resynced to `repo/SKILL.md`
        # — six live findings on this repo's own records, all of them this.
        got = cand("see `~/.claude/skills/create-repo/SKILL.md` for it")
        self.assertNotIn("repo/SKILL.md", got)

    def test_hyphenated_relative_paths_still_candidates(self):
        # The other direction: the fix must not blind the scanner to the
        # ordinary hyphenated paths this house writes constantly.
        self.assertIn("site/.well-known/sbom.json",
                      cand("see site/.well-known/sbom.json for the SBOM"))
        self.assertIn("tools/pre-commit.sample",
                      cand("see `tools/pre-commit.sample` here"))
        self.assertIn("docs/reviews/2026-07-26-2215-pathscan-s2-cold.md",
                      cand("see docs/reviews/2026-07-26-2215-pathscan-s2-cold.md"))

    def test_token_starting_at_a_hyphen_still_matches(self):
        # The lookbehind change must not swallow a token whose run BEGINS
        # with a hyphen — the char before the hyphen is what is tested, and
        # a markdown bullet's space clears it.
        self.assertIn("docs/method/x.md", cand("- docs/method/x.md"))

    def test_broken_hyphenated_path_still_flagged(self):
        # End-to-end, the load-bearing negative: a genuinely broken relative
        # path with a hyphen must still produce a finding. If this ever goes
        # quiet the fix has over-reached into a blanket hyphen exemption.
        findings = self._findings("see `docs/some-dir/ghost.md` for the rule\n")
        self.assertEqual(1, len(findings))
        self.assertEqual("docs/some-dir/ghost.md", findings[0].target)

    def test_genuinely_broken_root_anchored_path_is_the_accepted_cost(self):
        # Stated plainly rather than rounded away: skipping WHOLE means a
        # root-anchored mention that IS broken also goes unflagged. That is
        # the docstring's named false negative, unchanged by this fix — the
        # defect was the truncation, never the skip. Widening the scanner to
        # resolve root-anchored paths is a separate design decision, and one
        # that would not have helped the reporting repo either: its
        # `/.well-known/…` mentions are published site URLs, not repo paths.
        self.assertEqual([], self._findings("see /docs/no-such-dir/ghost.md\n"))


class RootAnchoredEndToEnd(unittest.TestCase):
    """E8's minimal repro as the reporting child repo ran it, end to end over
    a real tree: the two relative mentions resolve, and the root-anchored one
    no longer invents a missing path beside them."""

    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ps.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def test_child_repo_repro_scans_clean(self):
        self._write("site/.well-known/sbom.json", "{}\n")
        self._write("site/.well-known/security.txt", "contact\n")
        self._write("docs/note.md",
                    "See site/.well-known/sbom.json for the SBOM.\n"
                    "See site/.well-known/security.txt for contact.\n"
                    "Published at /.well-known/security.txt on the site.\n")
        self.assertEqual([], ps.scan_paths([self.tmp / "docs"], self.tmp))


class EllipsisExemption(unittest.TestCase):
    def test_unicode_ellipsis_exempt(self):
        self.assertEqual([], cand("see `docs/reviews/2026-07-10-…` for detail"))

    def test_ascii_ellipsis_exempt(self):
        self.assertEqual([], cand("see `docs/reviews/2026-07-10-...` for detail"))

    def test_no_ellipsis_still_a_candidate(self):
        self.assertIn("docs/reviews/2026-07-10-atelier-foundation.md",
                     cand("see `docs/reviews/2026-07-10-atelier-foundation.md`"))


class PathToThingExemption(unittest.TestCase):
    def test_path_to_thing_exempt(self):
        self.assertEqual([], cand("copy from `path/to/thing.md` as a placeholder"))

    def test_path_to_thing_case_insensitive(self):
        self.assertEqual([], cand("copy from `Path/To/Thing.md` as a placeholder"))


class AngleBracketExemption(unittest.TestCase):
    def test_angle_bracket_placeholder_exempt(self):
        self.assertEqual([], cand("see <repo>/docs/foo.md for the pattern"))

    def test_bare_angle_bracket_alone_exempt(self):
        # The <name> placeholder itself never becomes a candidate (no slash
        # inside it); a real path elsewhere on the same line still is.
        self.assertEqual(
            ["docs/method/00-APEX.md"],
            cand("fill in <name> then docs/method/00-APEX.md"))


class UrlExemption(unittest.TestCase):
    def test_https_url_exempt(self):
        self.assertEqual([], cand("see https://example.com/tools/real.py here"))

    def test_mailto_exempt(self):
        self.assertEqual([], cand("mailto:someone/docs/x.md is not a path"))

    def test_protocol_relative_exempt(self):
        self.assertEqual([], cand("see //example.com/docs/x.md here"))


class HomePathPrefixExemption(unittest.TestCase):
    """320/170 — a second child's false-positive report, re-probed 2026-09-06.

    `~/nosuch/same.sh` already scanned clean, but by accident: the token
    regex's lookbehind blocks a match starting right after the `/`, the same
    guard that skips a root-anchored `/docs/x.md` (E8). `~claude/nosuch/same.sh`
    had no such accident — nothing before this stopped a match starting at
    `claude`, since `~` was never in the token class the lookbehind excludes —
    so it matched from `claude/` onward and was checked against this repo's
    tree. Both spellings now blank the same way, at `_strip_non_candidates`,
    same layer as the angle-bracket and scheme-URL exemptions."""

    def test_tilde_username_prefix_is_skipped(self):
        got = cand("run `~claude/nosuch/same.sh` to reproduce")
        self.assertNotIn("claude/nosuch/same.sh", got)
        self.assertEqual([], got)

    def test_tilde_slash_prefix_still_skipped(self):
        # The spelling that was already clean, pinned so a future change to
        # the new blanking cannot quietly reopen it.
        self.assertEqual([], cand("run `~/nosuch/same.sh` to reproduce"))

    def test_bare_prose_tilde_username_is_skipped_too(self):
        # Not just inside a backtick span — the exemption is a blanking pass
        # before candidate-hunting, so bare prose gets it as well.
        self.assertEqual([], cand("see ~claude/nosuch/same.sh for the repro"))

    def test_a_real_path_elsewhere_on_the_line_still_flags(self):
        # The blanking must be scoped to the home-path token, not swallow the
        # rest of the line.
        self.assertEqual(
            ["docs/method/00-APEX.md"],
            cand("compare ~claude/nosuch/same.sh against docs/method/00-APEX.md"))

    def test_tilde_not_before_a_slash_is_left_alone(self):
        # The lookahead requires an immediate `/` — a `~` used for something
        # else on the line (e.g. shell "roughly equals" prose) is not this
        # scanner's to interpret, and a genuine path later in the line still
        # must be caught.
        self.assertIn("docs/method/00-APEX.md",
                      cand("size is ~40 lines, see docs/method/00-APEX.md"))


class BraceExpansion(unittest.TestCase):
    """320/010 class C — `{a,b}` used to truncate the token at the brace
    (`docs/COLLECTING-{X,Y}.md` became `docs/COLLECTING-`)."""

    def test_each_alternative_is_a_candidate(self):
        self.assertEqual(["docs/COLLECTING-X.md", "docs/COLLECTING-Y.md"],
                         cand("see docs/COLLECTING-{X,Y}.md for both"))

    def test_backticked_brace_expands_too(self):
        self.assertEqual(["docs/a.md", "docs/b.md"], cand("see `docs/{a,b}.md`"))

    def test_brace_in_a_directory_segment_and_nested(self):
        self.assertEqual(
            ["docs/m/x.md", "docs/m/y.md", "docs/n/x.md", "docs/n/y.md"],
            cand("`docs/{m,n}/{x,y}.md`"))
        # Nested groups are out of the token shape: skipped, never truncated.
        self.assertEqual([], cand("`docs/{a,{b,c}}.md`"))

    def test_empty_alternative_allowed(self):
        self.assertEqual(["tools/x.py", "tools/x.py.bak"],
                         cand("`tools/x.py{,.bak}`"))

    def test_comma_less_group_is_a_placeholder_and_skipped(self):
        self.assertEqual([], cand("see `docs/{slug}.md`"))
        self.assertEqual([], cand("see `docs/{1..3}.md`"))

    def test_shell_variable_brace_skipped_whole(self):
        self.assertEqual([], cand("under ${HOME}/notes/x.md"))

    def test_dollar_src_prefix_unchanged(self):
        self.assertEqual(["SRC/docs/x.md"], cand("`$SRC/docs/x.md`"))

    def test_runaway_expansion_skipped(self):
        self.assertEqual([], cand("`docs/{a,b}{a,b}{a,b}{a,b}{a,b}{a,b}{a,b}.md`"))

    def test_glob_still_exempt_beside_braces(self):
        self.assertEqual([], cand("`docs/*.md` and `docs/{a,b}*.md`"))

    def test_comma_separated_list_unaffected(self):
        self.assertEqual(["docs/a.md", "docs/b.md"], cand("see docs/a.md,docs/b.md"))

    def test_end_to_end_missing_alternative_still_caught(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "docs").mkdir()
        (tmp / "docs" / "a.md").write_text("x\n")
        (tmp / "docs" / "note.md").write_text(
            "both `docs/{a,b}.md` and `docs/{a,c}.md`\n")
        found = sorted(f.target for f in ps.scan_paths([tmp / "docs"], tmp))
        self.assertEqual(["docs/b.md", "docs/c.md"], found)

    def test_all_present_alternatives_scan_clean(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "docs").mkdir()
        for n in ("a.md", "b.md"):
            (tmp / "docs" / n).write_text("x\n")
        (tmp / "docs" / "note.md").write_text("both `docs/{a,b}.md`\n")
        self.assertEqual([], ps.scan_paths([tmp / "docs"], tmp))


class InlineCodeSpanInvocation(unittest.TestCase):
    """320/170 — `./x.sh run` inside a fence was clean, inside an inline code
    span was flagged. Same text, different wrapper."""

    def test_dot_slash_command_with_an_argument_is_skipped(self):
        self.assertEqual([], cand("run `./nosuch/same.sh run` to reproduce"))
        self.assertEqual([], cand("run `./nosuch/same.sh --all x` to go"))

    def test_a_span_holding_only_the_dot_slash_path_is_a_citation(self):
        # 160/490 PX2. Nothing about a lone `./path` tells a command from a
        # citation, and the old skip hid a stale citation whenever a span held
        # only the path. An argument after the token is what marks a command.
        self.assertEqual(["./nosuch/same.sh"],
                         cand("run `./nosuch/same.sh` to reproduce"))
        self.assertEqual(["./tools/nosuch.py"], cand("see `./tools/nosuch.py`."))
        self.assertEqual(["./nosuch/same.sh"], cand("`./nosuch/same.sh  `"))

    def test_the_allow_marker_is_the_way_to_keep_a_bare_command(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "docs").mkdir()
        (tmp / "docs" / "n.md").write_text(
            "run `./nosuch/same.sh` <!-- pathscan:allow: a child's own script -->\n"
            "run `./nosuch/other.sh`\n")
        tally = ps.Tally()
        found = ps.scan_paths([tmp / "docs"], tmp, tally)
        self.assertEqual(["./nosuch/other.sh"], [f.target for f in found])
        self.assertEqual(1, tally.marker_total)

    def test_fenced_spelling_is_equally_clean(self):
        self.assertEqual(
            [], [t for _, l in ps._content_lines("```sh\n./nosuch/same.sh run\n```\n")
                 for t in cand(l)])

    def test_bare_prose_dot_slash_still_checked(self):
        self.assertEqual(["./nosuch/same.sh"], cand("run ./nosuch/same.sh now"))

    def test_dot_slash_mid_span_still_checked(self):
        self.assertEqual(["./nosuch/same.sh"], cand("`see ./nosuch/same.sh`"))

    def test_plain_missing_path_in_span_still_flagged(self):
        self.assertEqual(["tools/nosuch.py"], cand("run `tools/nosuch.py run`"))

    def test_unclosed_backtick_not_treated_as_span(self):
        self.assertEqual(["./nosuch/same.sh"], cand("odd `./nosuch/same.sh"))


class MarkdownLinkDestinationSkipped(unittest.TestCase):
    def test_link_destination_not_a_candidate(self):
        # This is linkscan's job — pathscan must not re-check it.
        self.assertEqual([], cand("a [broken link](tools/also-ghost.py) here"))

    def test_link_text_still_scanned(self):
        # The visible link TEXT, if backtick-wrapped, is still in scope.
        got = cand("[see `tools/pathscan.py`](tools/pathscan.py)")
        self.assertEqual(["tools/pathscan.py"], got)


class FencedCodeExemption(unittest.TestCase):
    def test_fenced_block_skipped_wholesale(self):
        text = "prose\n```\n`tools/ghost.py` inside a fenced example\n```\nmore\n"
        findings = ps.scan_text(ps.Path("/nonexistent-root-xyz/t.md"), ps.Path("/nonexistent-root-xyz"), text)
        self.assertEqual([], findings)


class StubExemption(unittest.TestCase):
    """The stub cue (TODO / "(none yet)") is a LINE-level exemption applied
    in scan_text, not a per-candidate filter — iter_candidates() alone still
    yields the token; the line as a whole is skipped before that even runs."""

    def _findings(self, text):
        return ps.scan_text(ps.Path("/nonexistent-root-xyz/t.md"), ps.Path("/nonexistent-root-xyz"), text)

    def test_todo_cue_exempts_line(self):
        self.assertEqual(
            [], self._findings("`docs/future/plan.md` is not built yet <!-- TODO -->\n"))

    def test_none_yet_cue_exempts_line(self):
        self.assertEqual(
            [], self._findings("`docs/future/plan.md` is a stub (none yet)\n"))

    def test_none_yet_case_insensitive(self):
        self.assertEqual(
            [], self._findings("`docs/future/plan.md` is a stub (None Yet)\n"))

    def test_cue_on_other_line_does_not_exempt(self):
        # Narrowed to the SAME line only — a stated, deliberate limit.
        text = ("`docs/future/plan.md` is coming.\n"
                "(none yet) — see the line above.\n")
        findings = ps.scan_text(ps.Path("/nonexistent-root-xyz/t.md"), ps.Path("/nonexistent-root-xyz"), text)
        self.assertEqual(1, len(findings))
        self.assertEqual("docs/future/plan.md", findings[0].target)


class PrivateRepoLabel(unittest.TestCase):
    """320/170: the line says the path is in a private repo, so it is not ours."""

    def _targets(self, text):
        root = ps.Path("/nonexistent-root-xyz")
        return [f.target for f in ps.scan_text(root / "t.md", root, text)]

    def test_a_path_labelled_private_repo_is_skipped(self):
        for text in ("see `docs/nosuch/x.md` (private repo).\n",
                     "see docs/nosuch/x.md (private repo)\n",
                     "see `docs/nosuch/x.md` (Private Repo)\n"):
            with self.subTest(text=text):
                self.assertEqual([], self._targets(text))

    def test_only_the_labelled_path_and_only_those_words(self):
        self.assertEqual(["docs/nosuch/a.md"], self._targets(
            "`docs/nosuch/a.md` and `docs/nosuch/b.md` (private repo)\n"))
        for text in ("`docs/nosuch/x.md` (a private repo)\n",
                     "`docs/nosuch/x.md`\n(private repo)\n",
                     "`docs/nosuch/x.md` is in a private repo\n",
                     "(private repo) `docs/nosuch/x.md`\n"):
            with self.subTest(text=text):
                self.assertEqual(["docs/nosuch/x.md"], self._targets(text))


class AllowMarker(unittest.TestCase):
    def test_allow_marker_with_reason_exempts_line(self):
        text = "`tools/ghost.py` is fine <!-- pathscan:allow: intentional example -->\n"
        findings = ps.scan_text(ps.Path("/nonexistent-root-xyz/t.md"), ps.Path("/nonexistent-root-xyz"), text)
        self.assertEqual([], findings)

    def test_empty_reason_not_exempt(self):
        text = "`tools/ghost.py` <!-- pathscan:allow -->\n"
        findings = ps.scan_text(ps.Path("/nonexistent-root-xyz/t.md"), ps.Path("/nonexistent-root-xyz"), text)
        self.assertEqual(1, len(findings))

    def test_mere_mention_of_marker_not_exempt(self):
        text = "we discussed the pathscan:allow marker; see `tools/ghost.py`\n"
        findings = ps.scan_text(ps.Path("/nonexistent-root-xyz/t.md"), ps.Path("/nonexistent-root-xyz"), text)
        self.assertEqual(1, len(findings))

    def test_marker_requires_word_boundary(self):
        text = "xpathscan:allow: reason `tools/ghost.py`\n"
        findings = ps.scan_text(ps.Path("/nonexistent-root-xyz/t.md"), ps.Path("/nonexistent-root-xyz"), text)
        self.assertEqual(1, len(findings))


class DocumentedBlindSpots(unittest.TestCase):
    """Characterisation tests for the limits the module docstring NAMES
    (PS2, PS6, PS7). These pin documented behaviour, not desired behaviour —
    if one of them starts failing the docstring is what needs updating."""

    def _findings(self, text):
        return ps.scan_text(ps.Path("/nonexistent-root-xyz/t.md"),
                            ps.Path("/nonexistent-root-xyz"), text)

    def test_bold_wrapped_path_is_invisible(self):
        # PS2: the lookbehind excludes `*`, so no match starts inside `**`.
        self.assertEqual([], cand("see **docs/ghost.md** for the rule"))

    def test_underscore_wrapped_path_is_invisible(self):
        # PS2: `_` is a word character, so the token starts at the `_`.
        self.assertNotIn("docs/ghost.md", cand("see _docs/ghost.md_ here"))

    def test_bold_plus_backticks_is_caught(self):
        # PS2's stated exception — backticks give a clean boundary.
        self.assertIn("docs/ghost.md", cand("see **`docs/ghost.md`** here"))

    def test_todo_about_something_else_masks_a_real_break(self):
        # PS6: the stub cue is LINE-level; this is its cost, documented.
        self.assertEqual(
            [], self._findings("fix `docs/ghost.md` — TODO tidy the prose\n"))

    def test_indented_code_block_is_scanned(self):
        # PS7: only FENCED blocks are exempt. An indented block is scanned.
        findings = self._findings("prose\n\n    see `docs/ghost.md` indented\n")
        self.assertEqual(1, len(findings))
        self.assertEqual("docs/ghost.md", findings[0].target)


class DatePlaceholderExemption(unittest.TestCase):
    """PS3: a token carrying a literal uppercase `YYYY`/`HHMM` segment is a
    naming-convention TEMPLATE, not a claim that such a file exists. Live on
    docs/build/templates/docs/decisions/template.md, where the token also
    sits inside a `<...>` placeholder span that WRAPS across a line break —
    so the line-local blanking pass never sees it."""

    def test_full_date_time_template_exempt(self):
        self.assertEqual(
            [], cand("queued — docs/reviews/YYYY-MM-DD-HHMM-slug.md · or ·"))

    def test_yyyy_alone_exempt(self):
        self.assertEqual([], cand("see `docs/sessions/YYYY-MM-DD-slug.md`"))

    def test_hhmm_alone_exempt(self):
        self.assertEqual([], cand("see `docs/reviews/HHMM-slug.md`"))

    def test_lowercase_is_not_a_cue(self):
        # Case-SENSITIVE by design: `yyyy` in a real filename must not buy
        # a silent exemption.
        self.assertIn("docs/notes/yyyy-thing.md",
                      cand("see `docs/notes/yyyy-thing.md`"))

    def test_mm_dd_alone_are_not_cues(self):
        # Deliberately narrow — two-letter uppercase runs occur in real
        # filenames, so MM/DD alone must not exempt.
        self.assertIn("docs/method/MM-DD.md", cand("see `docs/method/MM-DD.md`"))


class DirectoryIndexRetry(unittest.TestCase):
    """Deferred-Q2 counsel: an EXTENSIONLESS token is retried with
    `.md`/`.markdown` appended under every anchor — GitHub's directory-index
    convention (`tools/README` is really `tools/README.md`). Monotone-safe:
    the retry can only drop findings, never invent one."""

    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ps.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def test_bare_readme_resolves_to_md(self):
        self._write("tools/README.md", "# tools\n")
        self._write("docs/note.md", "see `tools/README` for the index\n")
        self.assertEqual([], ps.scan_paths([self.tmp / "docs"], self.tmp))

    def test_bare_readme_resolves_to_markdown(self):
        self._write("tools/README.markdown", "# tools\n")
        self._write("docs/note.md", "see `tools/README` for the index\n")
        self.assertEqual([], ps.scan_paths([self.tmp / "docs"], self.tmp))

    def test_extensionless_with_no_md_still_flagged(self):
        # The retry is not a blanket pass: nothing on disk, still a finding.
        self._write("docs/note.md", "see `docs/decisions/0001` for the call\n")
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual(1, len(findings))
        self.assertEqual("docs/decisions/0001", findings[0].target)

    def test_token_with_extension_is_not_retried(self):
        # `tools/ghost.py` must NOT be satisfied by `tools/ghost.py.md`.
        self._write("tools/ghost.py.md", "# decoy\n")
        self._write("docs/note.md", "see `tools/ghost.py` here\n")
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual(1, len(findings))
        self.assertEqual("tools/ghost.py", findings[0].target)


class RootFileDocsRelativeAnchor(unittest.TestCase):
    """PS1 — anchor 4. A file with NO `docs/` ancestor (a ROOT file) writes
    docs-relative shorthand exactly as a file inside docs/ does, but has no
    enclosing docs/ for anchor 3 to find. `<root>/docs` is that anchor.
    Mutually exclusive with anchor 3 by construction."""

    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ps.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def test_root_readme_resolves_docs_relative_shorthand(self):
        # The live shape: README.md:51 writes `method/REVIEW.md`, meaning
        # docs/method/REVIEW.md — 51 of 64 doctrine-surface findings were
        # this one shape before anchor 4.
        self._write("docs/method/REVIEW.md", "# review\n")
        self._write("README.md", "see `method/REVIEW.md` for the rules\n")
        self.assertEqual(
            [], ps.scan_paths([self.tmp / "README.md"], self.tmp))

    def test_non_root_file_outside_docs_also_gets_the_anchor(self):
        # The rule is "no docs/ ancestor", not "at the repo root" — a file
        # under tools/ writes the same shorthand.
        self._write("docs/method/REVIEW.md", "# review\n")
        self._write("tools/README.md", "see `method/REVIEW.md` here\n")
        self.assertEqual(
            [], ps.scan_paths([self.tmp / "tools" / "README.md"], self.tmp))

    def test_root_file_still_flags_a_genuine_break(self):
        # Anchor 4 widens resolution; it must not blanket-pass.
        self._write("docs/method/REVIEW.md", "# review\n")
        self._write("README.md", "see `method/GHOST.md` for the rules\n")
        findings = ps.scan_paths([self.tmp / "README.md"], self.tmp)
        self.assertEqual(1, len(findings))
        self.assertEqual("method/GHOST.md", findings[0].target)

    def test_finding_detail_names_the_anchor_actually_tried(self):
        self._write("README.md", "see `method/GHOST.md` for the rules\n")
        findings = ps.scan_paths([self.tmp / "README.md"], self.tmp)
        self.assertIn("docs-relative shorthand", findings[0].detail)

    def test_doc_under_docs_keeps_the_enclosing_anchor_wording(self):
        self._write("docs/note.md", "see `method/GHOST.md` here\n")
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertIn("outermost enclosing docs/", findings[0].detail)

    def test_root_level_markdown_is_scannable(self):
        # PS4 prep: the gate scope the review recommends is the doctrine
        # surface PLUS root-level *.md, so root files must scan as explicit
        # targets even though the DEFAULT scope is docs/ only.
        self._write("README.md", "see `tools/ghost.py` from the root\n")
        findings = ps.scan_paths([self.tmp / "README.md"], self.tmp)
        self.assertEqual(1, len(findings))
        self.assertEqual("README.md", findings[0].path)


class DualResolution(unittest.TestCase):
    """A bare-prose path resolves if it exists under ANY of four anchors —
    the scan root, the linking file's own directory, and then EITHER its
    outermost enclosing docs/ directory (a file under docs/) OR
    `<root>/docs` (a file outside it) — see module docstring, THE CHECK
    step 5, and RootFileDocsRelativeAnchor above for the fourth. Found
    necessary by running this scanner over atelier's own corpus:
    docs/build/REPO-STANDARD.md routinely drops the `docs/` prefix and
    writes `method/RECORD.md`, meaning `docs/method/RECORD.md` — NOT
    sibling-relative to its own directory (docs/build/), which has no
    method/ child — while README.md at the repo root writes the same
    target root-relative as `docs/method/RECORD.md`. Every anchor that
    applies must be tried."""

    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ps.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def test_resolves_root_relative_from_nested_doc(self):
        self._write("tools/real.py", "# real\n")
        self._write("docs/sub/note.md", "see `tools/real.py` from a nested doc\n")
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual([], findings)

    def test_resolves_directory_relative_when_prefix_dropped(self):
        # The corpus-observed shape: a doc INSIDE docs/ names a sibling path
        # without repeating the docs/ prefix. Root-relative alone would
        # falsely flag this; the directory-relative fallback is what saves it.
        self._write("docs/other/thing.md", "# thing\n")
        self._write("docs/note.md", "see `other/thing.md` from its sibling\n")
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual([], findings)

    def test_resolves_via_nearest_docs_ancestor_when_nested_deep(self):
        # The DOMINANT real-corpus shape: a file two levels under docs/
        # (docs/deep/sub/) still writes `method/far.md` meaning
        # `docs/method/far.md` — not relative to ITS OWN directory
        # (docs/deep/sub/, which has no method/ child).
        self._write("docs/method/far.md", "# far\n")
        self._write("docs/deep/sub/note.md", "see `method/far.md` from deep down\n")
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual([], findings)

    def test_uses_outermost_docs_ancestor_not_nearest(self):
        # Found live on atelier's own corpus: docs/build/templates/docs/ is
        # itself a nested dir literally named "docs" (repo-craft scaffolding
        # that mimics a CHILD repo's docs/ folder). A file under it has TWO
        # ancestors named "docs" — the OUTER (real) one is the correct
        # anchor, not the inner (templated) one, which has no method/ child.
        self._write("docs/method/far.md", "# far\n")
        self._write("docs/templates/docs/child.md", "see `method/far.md` here\n")
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual([], findings)

    def test_neither_resolution_still_flags(self):
        # Widening to three anchors can only DROP findings, never invent
        # one: a path absent under all three is still a real finding.
        self._write("docs/note.md", "see `other/ghost.md` from nowhere real\n")
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual(1, len(findings))
        self.assertEqual("other/ghost.md", findings[0].target)

    def test_directory_target_resolves(self):
        (self.tmp / "docs" / "method").mkdir(parents=True)
        self._write("docs/note.md", "see the `docs/method/` directory\n")
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual([], findings)

    def test_missing_directory_flagged(self):
        self._write("docs/note.md", "see the `docs/decisions/` directory\n")
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual(1, len(findings))
        self.assertEqual("docs/decisions", findings[0].target)


class RecordedMissingPaths(unittest.TestCase):
    """Two of the three occurrences the S2 rule was drawn from, replayed with
    synthetic text: foundation H2 (a README names a decisions directory
    before it exists) and post-method B14 (a pointer at a map the repo does
    not hold). Both are bare prose or a single backtick span, none a Markdown
    link, which is the gap `linkscan` cannot see. Each fails if pathscan
    stops reporting the named path. The third, post-method B11 ("seed from
    `templates/`"), is NOT replayed because pathscan cannot see it: a bare
    top-level directory outside `KNOWN_TOP_DIRS` is never a candidate."""

    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ps.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _scan(self, text):
        p = self.tmp / "docs" / "note.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return [f.target for f in ps.scan_paths([self.tmp / "docs"], self.tmp)]

    def test_h2_a_listed_directory_that_does_not_exist_is_flagged(self):
        self.assertEqual(
            ["docs/decisions"],
            self._scan("Layout:\n\n- `docs/decisions/` holds the records\n"))

    def test_b14_a_pointer_at_a_map_the_repo_does_not_hold_is_flagged(self):
        self.assertEqual(
            ["docs/estate/ACCESS-MAP.md"],
            self._scan("The consolidated map is `docs/estate/ACCESS-MAP.md`.\n"))


class Ignore(unittest.TestCase):
    def test_exact_glob(self):
        self.assertTrue(ps._ignored("docs/fixture.md", ["docs/fixture.md"]))

    def test_subtree_glob(self):
        self.assertTrue(ps._ignored("docs/sessions/x.md", ["docs/sessions/"]))
        self.assertTrue(ps._ignored("docs/sessions/x.md", ["docs/sessions"]))

    def test_non_match(self):
        self.assertFalse(ps._ignored("docs/real.md", ["docs/fixture.md"]))


class WholeTreeAndExitCodes(unittest.TestCase):
    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ps.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _main(self, argv):
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            return ps.main(argv)

    def test_defaults_to_docs_subdir(self):
        self._write("README.md", "see `tools/ghost.py` outside docs\n")
        self._write("docs/note.md", "see `tools/ghost.py` inside docs\n")
        self.assertEqual(1, self._main(["--root", str(self.tmp)]))
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual(1, len(findings))
        self.assertEqual("docs/note.md", findings[0].path)

    def test_records_are_excluded_by_default_when_a_dir_expands(self):
        """FR2 (ruled 2026-08-23): records name the tree as it stood when
        written and can never come clean — a child's default scope must not
        pull them in. Dead paths in records: invisible by default."""
        self._write("docs/reviews/old-review.md", "see `tools/ghost.py`\n")
        self._write("docs/sessions/old-session.md", "see `tools/ghost.py`\n")
        self._write("docs/ROADMAP-DONE.md", "see `tools/ghost.py`\n")
        self._write("docs/live.md", "all real: `docs/ROADMAP-DONE.md`\n")
        self.assertEqual(0, self._main(["--root", str(self.tmp)]))

    def test_the_retired_session_index_is_no_longer_a_record(self):
        """010/290: no repo that runs these tools keeps a one-file session
        index, so its name left RECORDS_GLOBS; a stray one is scanned like any
        other doc. The session log is the folder `docs/sessions`."""
        self.assertNotIn("docs/SESSIONS.md", ps.RECORDS_GLOBS)
        self.assertIn("docs/sessions", ps.RECORDS_GLOBS)
        self._write("docs/SESSIONS.md", "see `tools/ghost.py`\n")
        self.assertEqual(1, self._main(["--root", str(self.tmp)]))

    def test_include_records_selects_them(self):
        self._write("docs/reviews/old-review.md", "see `tools/ghost.py`\n")
        self.assertEqual(1, self._main(["--root", str(self.tmp),
                                        "--include-records"]))

    # 320/880 part 1 -- a closed board item is a record.
    ITEM = "docs/roadmap/010-a-section/020-an-item.md"

    def _item(self, state, rel=None):
        self._write(rel or self.ITEM,
                    state + " **An item.**\n      body names `tools/ghost.py`\n")

    def _scan(self, *extra):
        tally = ps.Tally()
        found = ps.scan_paths([self.tmp / "docs"], self.tmp, tally,
                              include_records="--include-records" in extra)
        return found, tally

    def test_a_closed_board_item_is_a_record(self):
        self._item("- [x]")
        found, tally = self._scan()
        self.assertEqual([], found)
        self.assertEqual(1, tally.files_by_records)
        self.assertEqual(0, self._main(["--root", str(self.tmp)]))

    def test_an_open_or_claimed_board_item_is_still_scanned(self):
        for state in ("- [ ]", "- [~]", "- ⏳"):
            with self.subTest(state=state):
                self._item(state)
                found, tally = self._scan()
                self.assertEqual(1, len(found))
                self.assertEqual(0, tally.files_by_records)
                self.assertEqual(1, self._main(["--root", str(self.tmp)]))

    def test_a_closed_item_is_read_after_a_leading_allow_comment(self):
        self._write(self.ITEM, "<!-- wrapscan:allow: x -->\n- [x] **I.**\n"
                    "      `tools/ghost.py`\n")
        self.assertEqual([], self._scan()[0])

    def test_a_section_readme_is_not_an_item(self):
        self._write("docs/roadmap/010-a-section/README.md",
                    "- [x] looks like a state line\n`tools/ghost.py`\n")
        self.assertEqual(1, len(self._scan()[0]))

    def test_a_malformed_or_empty_first_line_is_live(self):
        for text in ("", "\n\n", "prose first\n- [x] later\n`tools/ghost.py`\n",
                     "-[x] no space\n`tools/ghost.py`\n",
                     "- [X] capital\n`tools/ghost.py`\n",
                     "- [?] other\n`tools/ghost.py`\n"):
            with self.subTest(text=text):
                self._write(self.ITEM, text)
                found, tally = self._scan()
                self.assertEqual(0, tally.files_by_records)
                self.assertEqual(1 if "ghost" in text else 0, len(found))

    def test_only_a_file_one_level_under_a_section_is_an_item(self):
        # not a board item by position: too deep, or loose in the board dir
        self._item("- [x]", "docs/roadmap/010-a-section/sub/020-deep.md")
        self._item("- [x]", "docs/roadmap/020-loose.md")
        self._item("- [x]", "docs/notes/020-elsewhere.md")
        self.assertEqual(3, len(self._scan()[0]))

    def test_closed_items_come_back_with_include_records_or_when_named(self):
        self._item("- [x]")
        self.assertEqual(1, len(self._scan("--include-records")[0]))
        self.assertEqual(1, self._main(["--root", str(self.tmp),
                                        str(self.tmp / self.ITEM)]))

    def test_a_record_named_explicitly_is_always_scanned(self):
        self._write("docs/reviews/old-review.md", "see `tools/ghost.py`\n")
        self.assertEqual(1, self._main(["--root", str(self.tmp),
                                        str(self.tmp / "docs/reviews/old-review.md")]))

    def test_falls_back_to_root_when_no_docs_dir(self):
        self._write("note.md", "see `tools/ghost.py`, no docs dir here\n")
        self.assertEqual(1, self._main(["--root", str(self.tmp)]))

    def test_nonexistent_path_is_an_error_not_a_pass(self):
        self.assertEqual(
            2, self._main(["--root", str(self.tmp), str(self.tmp / "gone")]))

    def test_nonexistent_root_is_an_error(self):
        self.assertEqual(2, self._main(["--root", str(self.tmp / "gone-root")]))

    def test_warn_always_exits_zero(self):
        self._write("docs/note.md", "see `tools/ghost.py`\n")
        self.assertEqual(
            0, self._main(["--warn", "--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_without_warn_findings_exit_one(self):
        self._write("docs/note.md", "see `tools/ghost.py`\n")
        self.assertEqual(
            1, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_clean_tree_exits_zero(self):
        self._write("tools/real.py", "# real\n")
        self._write("docs/note.md", "see `tools/real.py`, which exists\n")
        self.assertEqual(
            0, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_pathscanignore_exempts_path(self):
        self._write("docs/note.md", "see `tools/ghost.py`\n")
        self.assertEqual(
            1, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))
        self._write(".pathscanignore", "# a reasoned fixture exemption\ndocs/note.md\n")
        self.assertEqual(
            0, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_non_markdown_files_skipped(self):
        self._write("docs/note.txt", "see `tools/ghost.py`, not markdown\n")
        self.assertEqual(
            0, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_json_output_shape(self):
        import contextlib
        import io
        import json
        self._write("docs/note.md", "see `tools/ghost.py`\n")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ps.main(["--json", "--root", str(self.tmp), str(self.tmp / "docs")])
        payload = json.loads(buf.getvalue())
        self.assertFalse(payload["clean"])
        self.assertEqual(1, len(payload["findings"]))
        self.assertEqual("missing-path", payload["findings"][0]["kind"])


class CoverageLine(unittest.TestCase):
    """115/130: the run says how many Markdown files it opened and how many
    candidate path references it evaluated, on the findings path as on the
    clean one; exit codes are those the same runs already had."""

    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ps.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _capture(self, argv):
        import contextlib
        import io
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = ps.main(argv)
        return rc, out.getvalue()

    def test_a_clean_run_counts_files_and_references(self):
        self._write("tools/real.py", "# real\n")
        self._write("docs/note.md", "see `tools/real.py`, which exists\n")
        rc, out = self._capture(["--root", str(self.tmp), str(self.tmp / "docs")])
        self.assertEqual(0, rc)
        self.assertIn("  coverage: 1 Markdown file(s) opened \u00b7 1 path "
                      "reference(s) checked", out)
        self.assertNotIn("scanned nothing", out)

    def test_the_findings_path_prints_it_and_still_exits_1(self):
        self._write("docs/note.md", "see `tools/ghost.py`\n")
        rc, out = self._capture(["--root", str(self.tmp), str(self.tmp / "docs")])
        self.assertEqual(1, rc)
        self.assertIn("missing-path", out)
        self.assertIn("coverage: 1 Markdown file(s) opened \u00b7 1 path "
                      "reference(s) checked", out)

    def test_markdown_with_no_candidate_says_so_and_exits_0(self):
        self._write("docs/note.md", "prose with nothing path-shaped\n")
        rc, out = self._capture(["--root", str(self.tmp), str(self.tmp / "docs")])
        self.assertEqual(0, rc)
        self.assertIn("coverage: 1 Markdown file(s) opened \u00b7 0 path "
                      "reference(s) checked", out)
        self.assertIn("scanned nothing: no path references were evaluated", out)

    def test_json_carries_the_same_coverage(self):
        import json
        self._write("docs/note.md", "see `tools/ghost.py`\n")
        rc, out = self._capture(["--json", "--root", str(self.tmp),
                                 str(self.tmp / "docs")])
        self.assertEqual({"files_opened": 1, "path_references_checked": 1,
                          "scanned_nothing": False},
                         json.loads(out)["coverage"])


class DeclaredResolutionRoots(unittest.TestCase):
    """320/010 Class A — Mike's ruling 2026-09-19: a repo laid out
    `src/<pkg>/` declares that root in `.atelier-floor.json` so prose
    naming `sub/module.py` resolves as `src/<pkg>/sub/module.py`, without
    a fourth base anchor and without every reference repeating the package
    prefix. See module docstring, DECLARED RESOLUTION ROOTS."""

    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ps.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _declare_roots(self, paths, why="src/<pkg> layout (320/010 Class A)"):
        import json
        self._write(".atelier-floor.json",
                    json.dumps({"roots": {"pathscan": {"paths": paths, "why": why}}}))

    def _run_main(self, argv):
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            return ps.main(argv)

    def test_undeclared_still_reds(self):
        # The package-source-root gap this item was filed over: neither the
        # scan root, the file's own directory, nor the docs anchor reaches
        # a src/<pkg>/ layout with no declaration.
        self._write("src/mypkg/sub/module.py", "# module\n")
        self._write("docs/note.md", "see `sub/module.py` for the code\n")
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual(1, len(findings))
        self.assertEqual("sub/module.py", findings[0].target)

    def test_declared_root_resolves_the_same_token(self):
        self._write("src/mypkg/sub/module.py", "# module\n")
        self._write("docs/note.md", "see `sub/module.py` for the code\n")
        self._declare_roots(["src/mypkg"])
        self.assertEqual([], ps.scan_paths([self.tmp / "docs"], self.tmp))

    def test_message_names_the_declared_root(self):
        self._write("src/mypkg/sub/module.py", "# module\n")
        self._write("docs/note.md", "see `sub/other.py` for the code\n")
        self._declare_roots(["src/mypkg"])
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual(1, len(findings))
        self.assertIn("declared root(s) src/mypkg", findings[0].detail)

    def test_no_floor_config_is_not_an_error(self):
        # Absence is the default: most repos declare nothing.
        self._write("docs/note.md", "clean prose, nothing missing here\n")
        self.assertEqual(
            0, self._run_main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_absolute_root_fails_loudly(self):
        self._write("docs/note.md", "see `sub/module.py` here\n")
        self._declare_roots(["/etc"])
        with self.assertRaises(ps.FloorConfigError):
            ps.scan_paths([self.tmp / "docs"], self.tmp)

    def test_dotdot_root_fails_loudly(self):
        self._write("docs/note.md", "see `sub/module.py` here\n")
        self._declare_roots(["../outside"])
        with self.assertRaises(ps.FloorConfigError):
            ps.scan_paths([self.tmp / "docs"], self.tmp)

    def test_missing_directory_root_fails_loudly(self):
        self._write("docs/note.md", "see `sub/module.py` here\n")
        self._declare_roots(["src/ghost-pkg"])
        with self.assertRaises(ps.FloorConfigError):
            ps.scan_paths([self.tmp / "docs"], self.tmp)

    def test_missing_why_fails_loudly(self):
        import json
        self._write("src/mypkg/sub/module.py", "# module\n")
        self._write("docs/note.md", "see `sub/module.py` here\n")
        self._write(".atelier-floor.json",
                    json.dumps({"roots": {"pathscan": {"paths": ["src/mypkg"]}}}))
        with self.assertRaises(ps.FloorConfigError):
            ps.scan_paths([self.tmp / "docs"], self.tmp)

    def test_empty_paths_fails_loudly(self):
        self._declare_roots([])
        self._write("docs/note.md", "see `sub/module.py` here\n")
        with self.assertRaises(ps.FloorConfigError):
            ps.scan_paths([self.tmp / "docs"], self.tmp)

    def test_bad_declaration_exits_2_via_main(self):
        self._write("docs/note.md", "see `sub/module.py` here\n")
        self._declare_roots(["/etc"])
        self.assertEqual(
            2, self._run_main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_ill_typed_declarations_are_config_errors(self):
        # 160/350 SP5: a number or bool raised a bare TypeError, an object was
        # read as its keys, and "" or "." passed as a root.
        import json
        self._write("src/mypkg/sub/module.py", "# module\n")
        self._write("docs/note.md", "see `sub/module.py` here\n")
        for paths in (5, True, {"src/mypkg": 1}, [5], [""], ["."], ["./"]):
            with self.subTest(paths=paths):
                self._declare_roots(paths)
                with self.assertRaises(ps.FloorConfigError):
                    ps.scan_paths([self.tmp / "docs"], self.tmp)
                self.assertEqual(2, self._run_main(
                    ["--root", str(self.tmp), str(self.tmp / "docs")]))
        self._write(".atelier-floor.json", json.dumps([{"roots": {}}]))
        with self.assertRaises(ps.FloorConfigError):
            ps.load_declared_roots(self.tmp)

    def test_a_symlinked_root_that_leaves_the_repo_fails_loudly(self):
        # 160/350 SP6: the lexical check passed a repo-relative symlink to an
        # outside directory; one that stays inside is still a root.
        import shutil
        import tempfile
        outside = ps.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, outside, ignore_errors=True)
        self._write("src/mypkg/sub/module.py", "# module\n")
        (self.tmp / "out").symlink_to(outside, target_is_directory=True)
        (self.tmp / "in").symlink_to(self.tmp / "src" / "mypkg",
                                     target_is_directory=True)
        self._declare_roots(["out"])
        with self.assertRaises(ps.FloorConfigError):
            ps.load_declared_roots(self.tmp)
        self._declare_roots(["in"])
        self.assertEqual(["in"], ps.load_declared_roots(self.tmp))

    def test_unrelated_floor_config_keys_are_untouched(self):
        # A repo's existing .atelier-floor.json (scope/advisory/etc, owned by
        # floor.py) carries no `roots` key at all — the common case for every
        # repo that has not opted into this feature.
        import json
        self._write(".atelier-floor.json", json.dumps(
            {"licence": "Apache-2.0", "scope": {"wrapscan": {"paths": ["docs"], "why": "x"}}}))
        self._write("docs/note.md", "see `sub/module.py` here\n")
        findings = ps.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual(1, len(findings))


class Allowances(unittest.TestCase):
    """GUARDS.md — narrow, noisy, reasoned, declared.

    (Moved above the __main__ block 2026-08-06, PD1: defined after
    `unittest.main()` by the 0228793 merge, these ran under discovery but
    were silently dropped by a direct `python3 tools/test_pathscan.py`
    run.)"""

    def test_html_comment_close_is_not_a_reason(self):
        self.assertIsNone(ps.parse_allow("x <!-- pathscan:allow: -->"))
        self.assertEqual("", ps.parse_allow("x <!-- pathscan:allow: real reason -->"))
        # 160/480 AM4: the one kind is named; a code-span mention is no marker.
        self.assertEqual("missing-path",
                         ps.parse_allow("x <!-- pathscan:allow:missing-path: why -->"))
        self.assertIsNone(ps.parse_allow("see `<!-- pathscan:allow: why -->` here"))
        self.assertEqual(frozenset({"missing-path"}), ps.FINDING_KINDS)

    def test_bare_marker_without_reason_is_not_an_allowance(self):
        self.assertIsNone(ps.parse_allow("x <!-- pathscan:allow -->"))

    def test_clean_tally_reports_known_zeros(self):
        summary = ps.Tally().summary()
        self.assertIn("0 by allow-marker", summary)
        self.assertIn("0 file(s) by .pathscanignore", summary)


class SelfTest(unittest.TestCase):
    def test_selftest_passes(self):
        self.assertEqual(0, ps._selftest())


class BoundedMemory(unittest.TestCase):
    """020/380 — the machine-thrash defect, this tool's own shape of it.

    `iter_markdown`'s old `[p for p in base.rglob("*") if ...]` forced the
    ENTIRE subtree into a list — holding every `Path` object the walk found,
    matching or not, descending into `.git`/`node_modules`/etc. at full
    depth — before a single file was filtered, let alone scanned. Fixed by
    `_walk_files` (`tools/pathscan.py`), an `os.walk` with in-place dirname
    pruning matching the sibling scanners' shape.

    Isolates FILE COUNT specifically (not content size, which is
    `licenscan`'s own `BoundedMemory` shape): padding files are plain `.txt`,
    never markdown, so they add to the walk's file count without adding a
    single candidate to scan. Measured the same way as
    `test_secretscan.py::BoundedMemory` — a subprocess + `memprobe`, because
    peak RSS is a whole-process number `tracemalloc` cannot see.
    """

    PATHSCAN = str(TOOLS_DIR / "pathscan.py")
    SMALL_FILE_COUNT = 2_000
    LARGE_FILE_COUNT = 20_000
    # Grounded in the FIX's design, not fitted to a measurement
    # (`ground-numeric-limits`): `_walk_files` never holds more than one
    # `Path` at a time, so growth between a 2,000-file and a 20,000-file tree
    # should be close to zero. secretscan's own `_walk_files` docstring
    # measured the pre-fix list-materialised shape at ~1 KiB held per file,
    # so the same 18,000-file delta here predicts ~18 MB of pre-fix growth.
    # 12 MB leaves headroom above interpreter/allocator noise while staying
    # below that predicted figure.
    GROWTH_BOUND_BYTES = 12 * 1024 * 1024

    @staticmethod
    def _build(root: Path, count: int) -> None:
        docs = root / "docs"
        docs.mkdir(exist_ok=True)
        (docs / "note.md").write_text("# note\n\nNo path references here.\n")
        for i in range(count):
            (root / f"pad_{i}.txt").write_text("filler\n")

    def _peak_rss_for(self, count: int) -> int:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        self._build(tmp, count)
        result = memprobe.run_and_measure(
            [sys.executable, self.PATHSCAN, "--root", str(tmp), str(tmp)],
            timeout=90, rss_limit_bytes=900 * 1024 * 1024)
        self.assertFalse(result.timed_out, "scan did not finish in time")
        self.assertFalse(result.killed_over_limit,
                         "scan exceeded the 900 MB safety limit")
        return result.peak_rss_bytes

    def test_peak_memory_does_not_scale_with_file_count(self):
        small_peak = self._peak_rss_for(self.SMALL_FILE_COUNT)
        large_peak = self._peak_rss_for(self.LARGE_FILE_COUNT)
        growth = large_peak - small_peak
        self.assertLess(
            growth, self.GROWTH_BOUND_BYTES,
            f"peak RSS grew {growth / 1e6:.1f} MB for "
            f"{self.LARGE_FILE_COUNT - self.SMALL_FILE_COUNT} more files in "
            f"the tree (small={small_peak / 1e6:.1f} MB, large="
            f"{large_peak / 1e6:.1f} MB) — memory is scaling with file count "
            "again (020/380).")


class LinkedWorktreeSkipped(unittest.TestCase):
    """020/160 (E9): `_walk_files` must prune a directory whose `.git` entry
    is a regular FILE (`gitdir: <path>`, the linked-worktree/submodule
    marker) — not just one literally named `.git` that is a directory.
    Before this fix a session's own gitignored `.claude/worktrees/<name>/`
    grew into a full second checkout of the tree that the walk descended
    into anyway, double-counting every finding (measured in `faves`
    2026-08-15: `pathscan .` reported 4 findings where 2 were real)."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _found(self):
        return {str(p.relative_to(self.tmp))
                for p in ps._walk_files(self.tmp)}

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


class StreamingReader(unittest.TestCase):
    """110/120 — pathscan reads files incrementally (the same bounded-line
    reader mechanism as secretscan/leakscan/linkscan) instead of
    `read_text()` + `splitlines()`. The contract tested here: it produces
    EXACTLY the lines and line numbers the whole-text path did, whatever
    the chunk size, and an overlong line's windows never invent a finding."""

    SAMPLE = (
        "# Title\n"
        "see `tools/a.py` and café — docs/x.md…\n"
        "```\n"
        "inside fence tools/ghost.py\n"
        "````\n"                       # a longer run closes a shorter opener
        "after fence 1 docs/b.md\n"
        "~~~python\n"
        "tilde fence body\n"
        "~~~\n"
        "\r\n"                         # CRLF blank
        "crlf line docs/c.md\r\n"
        "lone-cr a\rb docs/d.md\n"     # \r splits a line, as splitlines did
        "form\x0cfeed docs/e.md\n"
        "\n"
        "```\n"
        "unterminated fence to EOF tools/ghost2.py"   # no trailing newline
    )

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pathscan-stream-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _expected(self, path):
        text = path.read_text(encoding="utf-8", errors="replace")
        return list(ps._content_lines(text))

    def _streamed(self, path):
        return [(n, line) for n, line, _f, _l in ps._iter_file_content_lines(path)]

    def test_matches_whole_text_reader_at_every_chunk_size(self):
        f = self.tmp / "s.md"
        f.write_bytes(self.SAMPLE.encode("utf-8"))  # no newline translation (3.9)
        want = self._expected(f)
        self.assertTrue(want)
        for chunk in list(range(1, 40)) + [64, 4096]:
            with mock.patch.object(ps, "READ_CHUNK_BYTES", chunk):
                self.assertEqual(self._streamed(f), want, f"chunk={chunk}")

    def test_fence_state_carries_across_chunk_boundaries(self):
        """A fence opened in one chunk must still be open for lines that
        arrive in a later one — the ghost path inside it stays unseen."""
        body = ("pre docs/a.md\n```\n" + "docs/ghost-in-fence.md\n" * 50
                + "```\npost docs/b.md\n")
        f = self.tmp / "fence.md"
        f.write_text(body)
        for chunk in (3, 7, 50, 1000):
            with mock.patch.object(ps, "READ_CHUNK_BYTES", chunk):
                got = [line for _n, line, _f, _l in ps._iter_file_content_lines(f)]
            self.assertEqual(got, ["pre docs/a.md", "post docs/b.md"], f"chunk={chunk}")

    def test_binary_looking_markdown_is_still_scanned(self):
        """`read_text` never sniffed for NUL; the reader must not start."""
        f = self.tmp / "nul.md"
        f.write_bytes(b"docs/x.md\x00 tools/ghost.py\n")
        self.assertEqual(len(self._streamed(f)), 1)

    def test_overlong_line_is_one_line_number_of_windows(self):
        f = self.tmp / "long.md"
        f.write_text("short\n" + "w " * 400 + "\nlast\n")
        # A small CHUNK as well: windowing only bites on the text still
        # pending (no newline yet) when a chunk ends.
        with mock.patch.object(ps, "READ_CHUNK_BYTES", 30), \
                mock.patch.object(ps, "LINE_WINDOW_BYTES", 100), \
                mock.patch.object(ps, "LINE_WINDOW_OVERLAP", 10):
            got = list(ps._iter_file_content_lines(f))
        nums = [n for n, _l, _a, _b in got]
        self.assertEqual(nums[0], 1)
        self.assertEqual(nums[-1], 3)
        self.assertEqual(set(nums[1:-1]), {2})
        mids = [(a, b) for n, _l, a, b in got if n == 2]
        self.assertGreater(len(mids), 2)         # really was windowed
        self.assertTrue(mids[0][0])              # first window flagged first
        self.assertTrue(mids[-1][1])             # last flagged final
        self.assertTrue(all(not b for _a, b in mids[:-1]))

    def test_fence_opened_on_a_line_skips_its_overlong_continuation(self):
        f = self.tmp / "fl.md"
        f.write_text("```\n" + "x" * 500 + "\n```\nok\n")
        with mock.patch.object(ps, "READ_CHUNK_BYTES", 30), \
                mock.patch.object(ps, "LINE_WINDOW_BYTES", 100), \
                mock.patch.object(ps, "LINE_WINDOW_OVERLAP", 10):
            got = [line for _n, line, _a, _b in ps._iter_file_content_lines(f)]
        self.assertEqual(got, ["ok"])


class FloorRegionSkipped(unittest.TestCase):
    """320/610 — a `stamp:begin … region=floor` block in a repo that does not
    hold the canonical source is atelier's floor copied verbatim, checked by
    stampscan, not by this tree. Its atelier-relative paths must not report;
    the same path outside the block still must; where the canonical source
    IS in the tree (atelier itself) the block is scanned as before."""

    BEGIN = "<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->"
    END = "<!-- stamp:end -->"
    FLOOR = "The expected toolbox is atelier's: `method/TOOLBOX.md`.\n"

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pathscan-floor-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def _scan(self, text, canonical_here=False, via_file=False):
        if canonical_here:
            (self.tmp / "docs" / "method").mkdir(parents=True)
            (self.tmp / "docs" / "method" / "PROPAGATION.md").write_text("x\n")
        md = self.tmp / "CLAUDE.md"
        if via_file:
            md.write_text(text)
            return ps.scan_file(md, self.tmp)
        return ps.scan_text(md, self.tmp, text)

    def _child(self, outside=""):
        return (self.BEGIN + "\n## Doctrine\n" + self.FLOOR + self.END
                + "\n" + outside)

    def test_child_floor_region_names_unresolvable_path_clean(self):
        for via_file in (False, True):
            self.assertEqual([], self._scan(self._child(), via_file=via_file))

    def test_same_path_outside_the_region_still_reports(self):
        for via_file in (False, True):
            got = self._scan(self._child("see `method/TOOLBOX.md` here\n"),
                             via_file=via_file)
            self.assertEqual([("missing-path", "method/TOOLBOX.md", 5)],
                             [(f.kind, f.target, f.line) for f in got])

    def test_path_before_the_region_still_reports(self):
        got = self._scan("see `method/TOOLBOX.md`\n" + self._child())
        self.assertEqual([1], [f.line for f in got])

    def test_canonical_source_in_tree_means_region_is_scanned(self):
        for via_file in (False, True):
            got = self._scan(self._child(), canonical_here=True, via_file=via_file)
            self.assertEqual(["method/TOOLBOX.md"], [f.target for f in got])
            shutil.rmtree(self.tmp / "docs")

    def test_other_region_or_source_is_not_skipped(self):
        for begin in (
            "<!-- stamp:begin source=docs/method/PROPAGATION.md region=other -->",
            "<!-- stamp:begin source=docs/OTHER.md region=floor -->",
        ):
            text = begin + "\n" + self.FLOOR + self.END + "\n"
            self.assertEqual(["method/TOOLBOX.md"],
                             [f.target for f in self._scan(text)])

    def test_narrow_attribute_and_trailing_allow_comment_still_a_floor_stamp(self):
        text = ("<!-- stamp:begin source=docs/method/PROPAGATION.md "
                "region=floor narrow=x --> <!-- wrapscan:allow: one line -->\n"
                + self.FLOOR + self.END + "\n")
        self.assertEqual([], self._scan(text))

    def test_marker_inside_a_fence_is_not_a_stamp(self):
        text = "```\n" + self.BEGIN + "\n```\nsee `method/TOOLBOX.md`\n"
        self.assertEqual([4], [f.line for f in self._scan(text)])

    def test_fence_inside_the_region_does_not_end_it_early(self):
        text = (self.BEGIN + "\n```\n" + self.END + "\n```\n" + self.FLOOR
                + self.END + "\nsee `method/TOOLBOX.md`\n")
        got = self._scan(text)
        self.assertEqual([7], [f.line for f in got])

    def test_unterminated_begin_skips_to_eof(self):
        self.assertEqual([], self._scan(self.BEGIN + "\n" + self.FLOOR))

    def test_regexes_and_floor_identity_match_stampscan(self):
        import stampscan
        self.assertEqual(stampscan._STAMP_BEGIN_RX.pattern, ps._STAMP_BEGIN_RX.pattern)
        self.assertEqual(stampscan._STAMP_END_RX.pattern, ps._STAMP_END_RX.pattern)
        self.assertEqual(stampscan.FLOOR_SOURCE, ps.FLOOR_SOURCE)
        self.assertEqual(stampscan.FLOOR_REGION, ps.FLOOR_REGION)

    def test_what_the_skip_hides_in_the_real_floor_is_the_one_known_path(self):
        """FK6 (160/997): the skip covers the whole region, so the next path the
        floor names is hidden in every child too. This fails until somebody has
        looked at it: a path a child should hold must not be hidden."""
        import stampscan
        source = Path(__file__).resolve().parent.parent / ps.FLOOR_SOURCE
        region = stampscan.extract_region(source.read_text(encoding="utf-8"),
                                          ps.FLOOR_REGION)
        hidden = ps.scan_text(self.tmp / "CLAUDE.md", self.tmp,
                              "\n".join(region), skip_floor=False)
        self.assertEqual({"method/TOOLBOX.md"}, {f.target for f in hidden})

    def test_whole_tree_scan_applies_it_end_to_end(self):
        (self.tmp / "CLAUDE.md").write_text(self._child())
        (self.tmp / "NOTES.md").write_text("see `method/TOOLBOX.md`\n")
        got = ps.scan_paths([self.tmp], self.tmp)
        self.assertEqual([("NOTES.md", "method/TOOLBOX.md")],
                         [(f.path, f.target) for f in got])

    def test_continuation_window_of_an_overlong_region_line_is_skipped(self):
        f = self.tmp / "CLAUDE.md"
        f.write_text(self.BEGIN + "\n" + "x" * 500 + " `method/TOOLBOX.md`\n"
                     + self.END + "\nok\n")
        with mock.patch.object(ps, "READ_CHUNK_BYTES", 30), \
                mock.patch.object(ps, "LINE_WINDOW_BYTES", 100), \
                mock.patch.object(ps, "LINE_WINDOW_OVERLAP", 10):
            got = [line for _n, line, _a, _b in
                   ps._iter_file_content_lines(f, skip_floor=True)]
        self.assertEqual(got, ["ok"])


class WindowedLinesInventNothing(unittest.TestCase):
    """A token cut by a window edge is whole in the neighbouring window; the
    cut halves must not become findings, and the whole token must be judged
    exactly once. Swept across alignments so every token meets an edge."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pathscan-window-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        (self.tmp / "docs").mkdir()
        for i in range(8):
            (self.tmp / "docs" / f"real-{i}.md").write_text("# r\n")

    def _scan(self, line, window, overlap):
        f = self.tmp / "docs" / "w.md"
        f.write_text(line + "\n")
        with mock.patch.object(ps, "READ_CHUNK_BYTES", 40), \
                mock.patch.object(ps, "LINE_WINDOW_BYTES", window), \
                mock.patch.object(ps, "LINE_WINDOW_OVERLAP", overlap):
            return ps.scan_file(f, self.tmp, ps.Tally())

    def test_real_tokens_never_become_findings_at_any_alignment(self):
        for pad in range(0, 40):
            line = " " * pad + " ".join(f"docs/real-{i % 8}.md" for i in range(30))
            for window in (96, 101, 130):
                self.assertEqual(self._scan(line, window, 32), [],
                                 f"pad={pad} window={window}")

    def test_one_ghost_is_reported_once_at_any_alignment(self):
        for pad in range(0, 40):
            line = (" " * pad + " ".join(f"docs/real-{i % 8}.md" for i in range(15))
                    + " docs/ghost-xyz.md "
                    + " ".join(f"docs/real-{i % 8}.md" for i in range(15)))
            for window in (96, 101, 130):
                got = self._scan(line, window, 32)
                self.assertEqual([f.target for f in got], ["docs/ghost-xyz.md"],
                                 f"pad={pad} window={window}")


class FindingCap(unittest.TestCase):
    """110/120 — findings are capped like leakscan/secretscan/conflictscan
    (`MAX_MATERIALIZED_FINDINGS`, `Tally.take_finding_slot`): the excess is
    counted, never listed, and the reported total is the true total."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pathscan-cap-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        (self.tmp / "docs").mkdir()
        lines = [f"see docs/ghost-{i}.md" for i in range(12)]
        # Two exempted lines: they must neither use a slot nor be lost.
        lines += ["docs/allowed-1.md <!-- pathscan:allow: fixture -->",
                  "docs/allowed-2.md <!-- pathscan:allow: fixture -->"]
        (self.tmp / "docs" / "n.md").write_text("\n".join(lines) + "\n")

    def test_cap_holds_and_overflow_is_counted(self):
        with mock.patch.object(ps, "MAX_MATERIALIZED_FINDINGS", 5):
            tally = ps.Tally()
            got = ps.scan_paths([self.tmp / "docs"], self.tmp, tally)
        self.assertEqual(len(got), 5)
        self.assertEqual(tally.findings_over_cap, 7)
        self.assertEqual(tally.marker_total, 2)   # exempted, counted, no slot used

    def test_render_reports_the_true_total(self):
        with mock.patch.object(ps, "MAX_MATERIALIZED_FINDINGS", 5):
            tally = ps.Tally()
            got = ps.scan_paths([self.tmp / "docs"], self.tmp, tally)
            out = ps.render_human(got, tally)
        self.assertIn("12 finding(s)", out)
        self.assertIn("…and 7 more finding(s)", out)
        self.assertIn("7 beyond the 5-finding cap", out)

    def test_cli_exit_code_and_json_carry_the_overflow(self):
        import contextlib
        import io
        import json
        with mock.patch.object(ps, "MAX_MATERIALIZED_FINDINGS", 5):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = ps.main(["--root", str(self.tmp), "--json", str(self.tmp / "docs")])
        data = json.loads(buf.getvalue())
        self.assertEqual(rc, 1)
        self.assertFalse(data["clean"])
        self.assertEqual(len(data["findings"]), 5)
        self.assertEqual(data["findings_over_cap"], 7)

    def test_overflow_alone_is_never_clean_and_warn_still_exits_zero(self):
        import contextlib
        import io
        with mock.patch.object(ps, "MAX_MATERIALIZED_FINDINGS", 0):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(
                    ps.main(["--root", str(self.tmp), str(self.tmp / "docs")]), 1)
                self.assertEqual(
                    ps.main(["--warn", "--root", str(self.tmp), str(self.tmp / "docs")]), 0)

    def test_known_zero_prints_when_the_cap_is_not_reached(self):
        """The field set is stable: a run under the cap still prints the
        over-cap count (0) in the summary and in --json, so two runs can be
        read side by side, as with the other guards."""
        import contextlib
        import io
        import json
        tally = ps.Tally()
        ps.scan_paths([self.tmp / "docs"], self.tmp, tally)
        self.assertIn("· 0 beyond the 50000-finding cap (counted, not listed)",
                      tally.summary())
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ps.main(["--root", str(self.tmp), "--json", str(self.tmp / "docs")])
        self.assertEqual(json.loads(buf.getvalue())["findings_over_cap"], 0)


class ResolutionMemo(unittest.TestCase):
    def test_repeated_token_is_resolved_once_per_file(self):
        tmp = Path(tempfile.mkdtemp(prefix="pathscan-memo-"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "docs").mkdir()
        md = tmp / "docs" / "m.md"
        md.write_text("\n".join(f"line {i} docs/ghost.md and docs/m.md"
                                for i in range(200)) + "\n")
        calls = []
        real = ps._resolves

        def counting(*a, **k):
            calls.append(a[2])
            return real(*a, **k)

        with mock.patch.object(ps, "_resolves", counting):
            got = ps.scan_file(md, tmp)
        self.assertEqual(len(got), 200)           # still one finding per line
        self.assertEqual(sorted(set(calls)), ["docs/ghost.md", "docs/m.md"])
        self.assertEqual(len(calls), 2)


class LongLineBlanking(unittest.TestCase):
    def test_single_pass_matches_exact_loop_on_ordinary_content(self):
        unit = ("see [x](other.md) and <repo>/docs/a.md at https://e.com/x.md "
                "~me/docs/b.md `tools/real.py` ")
        line = unit * 1000
        self.assertGreater(len(line), ps._EXACT_BLANK_MAX_CHARS)
        fast = ps._strip_non_candidates(line)
        with mock.patch.object(ps, "_EXACT_BLANK_MAX_CHARS", 10 ** 9):
            exact = ps._strip_non_candidates(line)
        self.assertEqual(fast, exact)

    def test_dense_links_on_one_long_line_finish_quickly(self):
        import time
        line = "[x](other.md) " * 20_000            # 280 KB, 20k link dests
        t0 = time.monotonic()
        self.assertEqual(list(ps.iter_candidates(line)), [])
        self.assertLess(time.monotonic() - t0, 10)


class BraceExpansionPerFileCap(unittest.TestCase):
    """160/490 PX1 — the cap was per token (64), so nothing bounded a line or a
    file: 25,000 tokens of 64 alternatives took 142 s and 1.8 GB. The budget is
    per FILE, a token that would overspend it is skipped whole, and the skip is
    COUNTED, never silent. These pin the count of disk lookups (the cost), not
    the clock, so a slow machine cannot flake them."""

    GROUP = "{" + ",".join(f"a{i}" for i in range(64)) + "}"

    def hostile(self, tokens: int) -> str:
        return " ".join(f"docs/t{n}/x-{self.GROUP}.md" for n in range(tokens))

    def test_one_line_of_many_wide_tokens_does_bounded_lookups(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "docs").mkdir()
        (tmp / "docs" / "h.md").write_text(self.hostile(2_000) + "\n")
        calls = []
        real = ps._resolves

        def counting(*a, **k):
            calls.append(a[2])
            return real(*a, **k)

        tally = ps.Tally()
        with mock.patch.object(ps, "_resolves", counting):
            ps.scan_paths([tmp / "docs"], tmp, tally)
        self.assertLessEqual(len(calls), ps._MAX_EXPANSIONS_PER_FILE)
        self.assertEqual(2_000 - ps._MAX_EXPANSIONS_PER_FILE // 64,
                         tally.brace_tokens_over_cap)

    def test_the_boundary_is_exact(self):
        with mock.patch.object(ps, "_MAX_EXPANSIONS_PER_FILE", 128):
            b = ps._ExpansionBudget()
            two = f"`docs/x-{self.GROUP}.md` `docs/y-{self.GROUP}.md`"
            self.assertEqual(128, len(list(ps.iter_candidates(two, budget=b))))
            self.assertEqual(0, b.skipped)
            self.assertEqual(
                [], list(ps.iter_candidates(f"`docs/z-{{a,b}}.md`", budget=b)))
            self.assertEqual(1, b.skipped)      # the third token, skipped whole

    def test_exactly_64_alternatives_yields_64_and_65_is_skipped(self):
        self.assertEqual(64, len(cand(f"`docs/x-{self.GROUP}.md`")))
        sixty_five = "{" + ",".join(f"a{i}" for i in range(65)) + "}"
        self.assertEqual([], cand(f"`docs/x-{sixty_five}.md`"))

    def test_the_budget_is_per_file_not_per_run(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "docs").mkdir()
        for n in ("a", "b"):
            (tmp / "docs" / f"{n}.md").write_text("see `docs/{p,q}.md`\n")
        with mock.patch.object(ps, "_MAX_EXPANSIONS_PER_FILE", 2):
            tally = ps.Tally()
            found = ps.scan_paths([tmp / "docs"], tmp, tally)
        self.assertEqual(0, tally.brace_tokens_over_cap)
        self.assertEqual(4, len(found))         # p.md and q.md, in each file

    def test_ordinary_files_never_meet_the_cap(self):
        # The busiest file in the corpus the cap was grounded on used 35.
        self.assertGreater(ps._MAX_EXPANSIONS_PER_FILE, 35 * 10)

    def test_the_count_prints_every_run_and_in_json(self):
        import contextlib
        import io
        import json
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "docs").mkdir()
        (tmp / "docs" / "h.md").write_text(f"see `docs/{{p,q}}.md`\n")
        quiet = ps.Tally()
        ps.scan_paths([tmp / "docs"], tmp, quiet)
        self.assertIn("· 0 brace token(s) past the 1024-alternative per-file cap "
                      "(counted, not checked)", quiet.summary())
        with mock.patch.object(ps, "_MAX_EXPANSIONS_PER_FILE", 1):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ps.main(["--root", str(tmp), "--json", str(tmp / "docs")])
        self.assertEqual(1, json.loads(buf.getvalue())["brace_tokens_over_cap"])
        with mock.patch.object(ps, "_MAX_EXPANSIONS_PER_FILE", 1):
            tally = ps.Tally()
            ps.scan_paths([tmp / "docs"], tmp, tally)
            self.assertIn("1 brace token(s) past the 1-alternative",
                          tally.summary())


class FindingNamesWhatWasWritten(unittest.TestCase):
    """160/490 PX5 — `Finding.target` is an expansion now, so a reader searching
    the line for it found nothing. The detail names the written token."""

    def scan(self, text):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "docs").mkdir()
        (tmp / "docs" / "a.md").write_text("x\n")
        (tmp / "docs" / "n.md").write_text(text + "\n")
        return ps.scan_paths([tmp / "docs"], tmp)

    def test_an_expanded_finding_names_the_written_token(self):
        (f,) = self.scan("both `docs/{a,b}.md`")
        self.assertEqual("docs/b.md", f.target)
        self.assertIn("expanded from the written `docs/{a,b}.md`", f.detail)

    def test_a_plain_finding_is_unchanged(self):
        (f,) = self.scan("see `docs/b.md`")
        self.assertNotIn("expanded from", f.detail)

    def test_sources_pair_each_candidate_with_its_written_text(self):
        self.assertEqual(
            [("docs/x1.md", "docs/x{1,2}.md"), ("docs/x2.md", "docs/x{1,2}.md"),
             ("docs/y.md", None)],
            list(ps.iter_candidate_sources("`docs/x{1,2}.md` and `docs/y.md`")))


class HumanRenderingStripsControls(unittest.TestCase):
    """160/490 PX6 — a brace group accepts any character but braces, whitespace
    and `/`, so an escape or a bidi override in one reached the terminal inside
    the printed target. `--json` escapes them; the human line now strips them."""

    def test_escape_and_bidi_characters_do_not_reach_the_human_output(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "docs").mkdir()
        (tmp / "docs" / "n.md").write_text(
            "see `docs/x{a\x1b[2J,b\u202e}.md`\n", encoding="utf-8")
        tally = ps.Tally()
        found = ps.scan_paths([tmp / "docs"], tmp, tally)
        self.assertTrue(any("\x1b" in f.target for f in found), "fixture")
        out = ps.render_human(found, tally)
        for bad in ("\x1b", "\u202e"):
            self.assertNotIn(bad, out)
        self.assertIn("docs/xa[2J.md", out)

    def test_json_keeps_the_raw_text_escaped(self):
        import json
        f = ps.Finding("a.md", 1, "missing-path", "docs/x\x1b.md", "d")
        self.assertIn("\\u001b", json.dumps({"t": f.target}))


class SelftestExercisesBothBehaviours(unittest.TestCase):
    """160/490 PX11 — `--selftest` exercised neither the brace expansion nor the
    `./` skip, so a regression in either left the self-check green."""

    def test_the_selftest_source_names_both(self):
        src = (TOOLS_DIR / "pathscan.py").read_text(encoding="utf-8")
        body = src[src.index("def _selftest"):]
        self.assertIn("{ghost,real}", body)
        self.assertIn("./nosuch/same.sh", body)


class PathscanVerdict(ThreeStateVerdict, unittest.TestCase):
    """020/040: clean, all accepted and blocked are three states, two exit codes."""
    module = ps
    NAME = "pathscan"
    CLEAN = {"README.md": "see `tools/real.py`\n", "tools/real.py": "x\n"}
    EXCUSED = {"README.md": "see `tools/ghost.py` <!-- pathscan:allow: a stub -->\n"}
    LIVE = {"LIVE.md": "see `tools/ghost.py`\n"}

    def test_an_ignored_file_makes_the_run_accepted(self):
        files = {"d.md": "see `tools/ghost.py`\n",
                 ".pathscanignore": "# a reasoned exemption\nd.md\n"}
        rc, out = self.run_scan(files)
        self.assertEqual(0, rc)
        self.assertIn("1 file(s) by .pathscanignore", out.splitlines()[0])

    def test_a_record_file_left_out_by_default_is_not_an_excuse(self):
        # The scan's own default exclusion, said on `suppressed:`, is not
        # something the repo wrote down: a run that used it stays clean.
        files = {"docs/sessions/2026-01-01-0000-x.md": "see `tools/ghost.py`\n",
                 "README.md": "plain\n"}
        rc, doc = self.run_json(files)
        self.assertEqual((0, "clean", 0), (rc, doc["verdict"], doc["accepted"]))

    def test_under_warn_a_live_finding_is_still_blocked_in_the_verdict(self):
        rc, doc = self.run_json({**self.LIVE})
        self.assertEqual((1, "blocked"), (rc, doc["verdict"]))
        root = self.build(self.LIVE)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ps.main(["--root", str(root), "--warn", "--json", "."])
        doc = json.loads(buf.getvalue())
        self.assertEqual((0, "blocked"), (rc, doc["verdict"]))



class LineEndsAndWindows(unittest.TestCase):
    """160/640: the streaming reader splits where `splitlines()` splits (BP1,
    BP6), a continuation window never re-takes the fence verdict and the
    nested blanking on an ordinary line is exact (BP8), and a held finding's
    text is clipped (BP4). Windows shrunk so fixtures stay small; the
    constants are read at call time."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _scan(self, text, **sizes):
        md = self.tmp / "a.md"
        md.write_bytes(text.encode("utf-8"))
        patches = [mock.patch.object(ps, k, v) for k, v in sizes.items()]
        for p in patches:
            p.start()
        try:
            return ps.scan_file(md, self.tmp, ps.Tally())
        finally:
            for p in patches:
                p.stop()

    SMALL = dict(READ_CHUNK_BYTES=100, LINE_WINDOW_BYTES=100,
                 LINE_WINDOW_OVERLAP=10)

    def test_a_lone_cr_file_reads_line_by_line_past_a_top_fence(self):
        """BP1: a fence at the top of a long lone-CR file silenced it all
        (60,000 findings became 0, exit 1 became 0)."""
        text = "```\rcode\r```\r" + "".join(
            f"See tools/ghost{i}.py here.\r" for i in range(40))
        got = self._scan(text, **self.SMALL)
        self.assertEqual(list(range(4, 44)), [f.line for f in got])

    def test_a_form_feed_before_lf_is_two_line_ends(self):
        """BP6: `splitlines()` counts `\\x0c\\n` as two line ends."""
        got = self._scan("intro\x0c\nSee tools/ghost.py here.\n")
        self.assertEqual([3], [f.line for f in got])

    def test_crlf_is_one_line_end_even_across_a_chunk_cut(self):
        body = "".join(f"See tools/ghost{i}.py ok.\r\n" for i in range(30))
        got = self._scan(body, **self.SMALL)
        self.assertEqual(list(range(1, 31)), [f.line for f in got])

    def test_a_continuation_window_never_reopens_a_fence(self):
        """BP8: a later window that starts with a fence run must not toggle
        the fence; if it did, the next line would be read as code."""
        line = "a" * 90 + "```" + "b" * 300
        got = self._scan(line + "\nSee tools/ghost.py here.\n", **self.SMALL)
        self.assertEqual([2], [f.line for f in got])

    def test_nested_blanking_is_exact_on_an_ordinary_line(self):
        """BP8: below the 16 KiB threshold the blank-and-rescan loop runs;
        one pass leaves `<a     c>` behind."""
        self.assertEqual(" " * 9, ps._strip_non_candidates("<a <b> c>"))

    def test_a_held_finding_is_clipped(self):
        """BP4: a held finding carried its whole token twice."""
        f = ps.Finding("a.md", 1, "missing-path", "x" * 5000, "y" * 5000)
        self.assertLessEqual(len(f.target), ps.MAX_HELD_TEXT_CHARS + 20)
        self.assertLessEqual(len(f.detail), ps.MAX_HELD_TEXT_CHARS + 20)
        self.assertIn("(+4488 chars)", f.target)
        self.assertEqual("tools/a.py",
                         ps.Finding("a.md", 1, "missing-path", "tools/a.py", "d").target)

if __name__ == "__main__":
    unittest.main()
