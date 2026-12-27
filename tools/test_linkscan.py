"""Stdlib-only tests for linkscan (no pytest needed): `python3 -m unittest`.

Pure-logic parts (slugify, heading extraction, code-stripping, target split) are
unit-tested directly. The end-to-end parts build a throwaway doc tree under a tmp
dir and drive scan_paths(), so path resolution (relative + root-relative), anchor
validation (same-file + cross-file), and the code/fence/allow skips are proven
against the real filesystem, not a mock."""

import dataclasses
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import linkscan
import memprobe
from test_support_verdict import ThreeStateVerdict

TOOLS_DIR = Path(__file__).resolve().parent


class Slugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(linkscan.slugify("Hello World"), "hello-world")

    def test_strips_inline_formatting(self):
        self.assertEqual(linkscan.slugify("`code` and **bold**"), "code-and-bold")

    def test_link_in_heading_uses_text(self):
        self.assertEqual(linkscan.slugify("[See docs](x.md)"), "see-docs")

    def test_punct_and_emdash(self):
        self.assertEqual(linkscan.slugify("A—B! (c)"), "ab-c")

    def test_duplicate_headings_get_suffixes(self):
        text = "# Notes\n## Notes\n### Notes\n"
        self.assertEqual(linkscan.heading_slugs(text), {"notes", "notes-1", "notes-2"})

    def test_headings_in_fence_ignored(self):
        text = "# Real\n```\n# Fake\n```\n## Also Real\n"
        self.assertEqual(linkscan.heading_slugs(text), {"real", "also-real"})


class InlineCode(unittest.TestCase):
    def test_strips_backtick_span(self):
        self.assertEqual(linkscan._strip_inline_code("a `x](y)` b").strip("ab "),
                         "")  # the span becomes blanks, no ']( ' survives

    def test_link_inside_code_not_yielded(self):
        text = "start\n`[nope](gone.md)` and [yes](there.md)\n"
        got = [d for _, d in linkscan.iter_links(text)]
        self.assertEqual(got, ["there.md"])

    def test_allow_marker_records_scope_and_still_yields_the_link(self):
        # The subtraction moved from extraction time to finding time
        # (GUARDS.md rule b: find first, subtract second) so the exemption can
        # be COUNTED. The link is yielded; check_file drops the finding.
        text = "[dangling](gone.md) <!-- linkscan:allow: intentional -->\n"
        scopes: dict[int, str] = {}
        self.assertEqual([(1, "gone.md")], list(linkscan.iter_links(text, scopes)))
        self.assertEqual({1: ""}, scopes)


class TargetSplit(unittest.TestCase):
    def test_path_and_anchor(self):
        self.assertEqual(linkscan.split_target("a/b.md#sec"), ("a/b.md", "sec"))

    def test_same_file_anchor(self):
        self.assertEqual(linkscan.split_target("#sec"), ("", "sec"))

    def test_percent_decoded(self):
        self.assertEqual(linkscan.split_target("a%20b.md")[0], "a b.md")

    def test_external_detected(self):
        for ext in ("https://x", "http://x", "mailto:a@b.c", "tel:123", "//host/x"):
            self.assertTrue(linkscan.is_external(ext), ext)
        for internal in ("a.md", "../a.md", "/a.md", "#sec", "a.md#sec"):
            self.assertFalse(linkscan.is_external(internal), internal)


class Angle(unittest.TestCase):
    def test_bracketed_destination_with_space(self):
        text = "[x](<a b.md>)\n"
        self.assertEqual([d for _, d in linkscan.iter_links(text)], ["a b.md"])

    def test_title_is_stripped(self):
        text = '[x](target.md "a title")\n'
        self.assertEqual([d for _, d in linkscan.iter_links(text)], ["target.md"])


class EndToEnd(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="linkscan-test-"))
        (self.tmp / "docs").mkdir()
        (self.tmp / "target.md").write_text("# Real Heading\n\nbody\n")
        (self.tmp / "docs" / "child.md").write_text("# Child\n## A Point\n")

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _write(self, rel, body):
        p = self.tmp / rel
        p.write_text(body)
        return p

    def test_clean_tree(self):
        self._write("index.md",
                    "# Top\n## S\n"
                    "[f](target.md)\n"
                    "[a](target.md#real-heading)\n"
                    "[same](#s)\n"
                    "[down](docs/child.md#a-point)\n"
                    "[ext](https://example.com)\n"
                    "[line](target.md#L9)\n")
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    def test_missing_file(self):
        self._write("index.md", "# T\n[x](gone.md)\n")
        fs = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual(len(fs), 1)
        self.assertEqual(fs[0].kind, "missing-file")

    def test_missing_cross_file_anchor(self):
        self._write("index.md", "# T\n[x](target.md#ghost)\n")
        fs = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual([f.kind for f in fs], ["missing-anchor"])

    def test_missing_same_file_anchor(self):
        self._write("index.md", "# T\n[x](#ghost)\n")
        fs = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual([f.kind for f in fs], ["missing-anchor"])

    def test_relative_up_and_down_resolve(self):
        # a doc in docs/ links up to root and across
        self._write("docs/deep.md", "# D\n[up](../target.md)\n[sib](child.md#a-point)\n")
        self.assertEqual(linkscan.scan_paths([self.tmp / "docs" / "deep.md"], self.tmp), [])

    def test_root_relative_link(self):
        self._write("docs/deep.md", "# D\n[abs](/target.md)\n")
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    def test_link_to_directory_ok(self):
        self._write("index.md", "# T\n[dir](docs/)\n")
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    def test_anchor_into_nonmarkdown_not_validated(self):
        (self.tmp / "code.py").write_text("x = 1\n")
        self._write("index.md", "# T\n[src](code.py#L1)\n[src2](code.py#anything)\n")
        # neither anchor is validated for a non-markdown target; file exists → clean
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    def test_ignore_glob(self):
        self._write("skip.md", "# T\n[x](gone.md)\n")
        (self.tmp / ".linkscanignore").write_text("# a reasoned fixture exemption\nskip.md\n")
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    def test_fenced_link_skipped(self):
        self._write("index.md", "# T\n```\n[x](gone.md)\n```\n")
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    def test_content_dir_named_build_is_walked(self):
        # Regression: `build`/`dist` are NOT hardcode-skipped — a content dir
        # sharing the name (atelier's own docs/build/ doctrine layer) must be
        # scanned, not masked. A repo with a real build-output dir uses
        # .linkscanignore instead.
        (self.tmp / "docs" / "build").mkdir(parents=True)
        self._write("docs/build/note.md", "# B\n[x](gone.md)\n")
        fs = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual([f.kind for f in fs], ["missing-file"])

    def test_selftest_passes(self):
        self.assertEqual(linkscan._selftest(), 0)


class SuggestedFix(unittest.TestCase):
    """A broken link's replacement path is computable in the commonest cases —
    naming it turns a chore into an obvious edit. Advisory only: a suggestion
    never changes a verdict or an exit code, and nothing is rewritten."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="linkscan-suggest-"))

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _write(self, rel, body):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body)
        return p

    def test_root_relative_path_written_two_levels_down(self):
        # The commonest break: `tools/real.py` inside docs/method/ resolves to
        # docs/method/tools/real.py. The writer meant the repo root.
        self._write("tools/real.py", "x\n")
        self._write("docs/method/F.md", "# T\n\n[a](tools/real.py)\n")
        f = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual(len(f), 1)
        self.assertEqual(f[0].kind, "missing-file")
        self.assertEqual(f[0].suggest, "../../tools/real.py")
        # And the suggestion is what it claims to be: it resolves.
        self.assertTrue((self.tmp / "docs/method" / f[0].suggest).exists())

    def test_unique_basename_elsewhere_is_suggested(self):
        # The moved-or-renamed case: one file in the tree carries that name.
        self._write("docs/build/MOVED.md", "# M\n")
        self._write("docs/method/F.md", "# T\n\n[a](MOVED.md)\n")
        f = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual(len(f), 1)
        self.assertEqual(f[0].suggest, "../build/MOVED.md")

    def test_ambiguous_basename_suggests_nothing(self):
        # Two candidates means guessing which. A confident wrong suggestion
        # costs more than none, so it stays silent — but still reports the break.
        self._write("docs/build/DUP.md", "# A\n")
        self._write("docs/method/sub/DUP.md", "# B\n")
        self._write("docs/method/F.md", "# T\n\n[a](DUP.md)\n")
        f = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual(len(f), 1)
        self.assertEqual(f[0].suggest, "")

    def test_no_candidate_anywhere_suggests_nothing(self):
        self._write("docs/method/F.md", "# T\n\n[a](nowhere/gone.md)\n")
        f = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual(len(f), 1)
        self.assertEqual(f[0].suggest, "")

    def test_dot_directories_are_not_link_targets(self):
        # A match under .github (or .git) is not something a reader can follow.
        self._write(".github/workflows/NOTE.md", "# N\n")
        self._write("docs/method/F.md", "# T\n\n[a](NOTE.md)\n")
        f = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual(f[0].suggest, "")

    def test_a_nested_linked_worktree_offers_no_suggestion(self):
        """LW4 (160/410): not as the target, and not as a second match that
        silences the right one."""
        self._write("wt/.git", "gitdir: /elsewhere\n")
        for rel in ("wt/a/x.md", "wt/a/only-there.md", "b/x.md"):
            self._write(rel, "x\n")
        self._write("docs/F.md", "# T\n\n[a](x.md) [b](only-there.md)\n")
        f = linkscan.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual(["../b/x.md", ""], [x.suggest for x in f])

    def test_suggestion_is_advisory_only(self):
        # The verdict and the exit code must not move because a fix was named.
        self._write("tools/real.py", "x\n")
        self._write("docs/method/F.md", "# T\n\n[a](tools/real.py)\n")
        f = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertTrue(f[0].suggest)
        self.assertEqual(linkscan.main(["--root", str(self.tmp), str(self.tmp)]), 1)
        out = linkscan.render_human(f)
        self.assertIn("did you mean", out)
        # A clean tree says nothing about suggestions.
        self.assertNotIn("did you mean", linkscan.render_human([]))

    def test_json_carries_the_suggestion(self):
        self._write("tools/real.py", "x\n")
        self._write("docs/method/F.md", "# T\n\n[a](tools/real.py)\n")
        f = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual(dataclasses.asdict(f[0])["suggest"], "../../tools/real.py")


class ReviewFindings(unittest.TestCase):
    """Pins for the 2026-07-10 Fable review findings (L1–L10): each was a
    live-proven false negative, false positive, or silent green before the fix."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="linkscan-review-"))

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _write(self, rel, body):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body)
        return p

    # L1 — a typo'd path arg must never scan nothing and report clean.
    def test_nonexistent_path_arg_is_usage_error(self):
        self.assertEqual(linkscan.main([str(self.tmp / "no-such-dir")]), 2)

    def test_nonexistent_root_is_usage_error(self):
        self.assertEqual(
            linkscan.main(["--root", str(self.tmp / "no-such-root"),
                           str(self.tmp)]), 2)

    # L2 — a case-mismatched link passes exists() on APFS but 404s on GitHub.
    def test_case_mismatch_flagged(self):
        self._write("Target.md", "# H\n")
        self._write("doc.md", "# D\n[x](target.md)\n")
        fs = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual([f.kind for f in fs], ["missing-file"])

    # L3 — a link resolving above the scan root exists locally, 404s on GitHub.
    def test_link_escaping_root_flagged(self):
        (self.tmp / "outside.md").write_text("# O\n")
        repo = self.tmp / "repo"
        repo.mkdir()
        (repo / "doc.md").write_text("# D\n[x](../outside.md)\n")
        fs = linkscan.scan_paths([repo], repo)
        self.assertEqual([f.kind for f in fs], ["outside-root"])

    # L4 — GitHub fragment matching is exact; a wrong-case anchor is a break.
    def test_wrong_case_anchor_flagged_with_hint(self):
        self._write("doc.md", "# T\n## A Section\n[x](#A-Section)\n")
        fs = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual([f.kind for f in fs], ["missing-anchor"])
        self.assertIn("#a-section", fs[0].detail)

    def test_exact_anchor_still_passes(self):
        self._write("t.md", "# Real Heading\n")
        self._write("doc.md", "# D\n[x](t.md#real-heading)\n")
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    # L4 — the slugger keeps literal underscores (GitHub does).
    def test_snake_case_heading_anchor(self):
        self._write("doc.md", "# T\n## snake_case name\n[x](#snake_case-name)\n")
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    def test_underscore_emphasis_unwrapped(self):
        self.assertEqual(linkscan.slugify("_Emph_ text"), "emph-text")

    # L5 — a destination with balanced parens is a legal filename.
    def test_paren_destination_resolves(self):
        self._write("a(1).md", "# H\n")
        self._write("doc.md", "# D\n[x](a(1).md)\n")
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    def test_paren_destination_missing_reports_full_dest(self):
        self._write("doc.md", "# D\n[x](gone(1).md)\n")
        fs = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual([(f.kind, f.target) for f in fs],
                         [("missing-file", "gone(1).md")])

    # L6 — setext headings mint real GitHub anchors.
    def test_setext_heading_anchor_resolves(self):
        self._write("t.md", "Real Setext Heading\n===================\n\nbody\n")
        self._write("doc.md", "# D\n[x](t.md#real-setext-heading)\n")
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    def test_divider_after_blank_is_not_a_heading(self):
        # the house `---` verdict divider (blank line above) mints no anchor
        slugs = linkscan.heading_slugs("# T\n\nprose\n\n---\n\nmore\n")
        self.assertEqual(slugs, {"t"})

    # L7 — fence tracking is length- and info-string-aware.
    def test_four_backtick_fence_keeps_inner_example_as_code(self):
        self._write("doc.md",
                    "# D\n\n````markdown\n```\n[example](fake.md)\n```\n````\n")
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    def test_info_string_line_does_not_close_a_fence(self):
        self._write("doc.md",
                    "# D\n\n```\n```python\n[example](fake.md)\n```\n")
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    def test_unclosed_fence_swallows_to_eof(self):
        # matches GitHub: an unclosed fence is code to end-of-file
        self._write("doc.md", "# D\n```\n[gone](missing.md)\n")
        self.assertEqual(linkscan.scan_paths([self.tmp], self.tmp), [])

    def test_real_break_after_closed_nested_fence_still_flags(self):
        self._write("doc.md",
                    "# D\n\n````\n```\n[ex](fake.md)\n```\n````\n\n[gone](missing.md)\n")
        fs = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual([(f.kind, f.target) for f in fs],
                         [("missing-file", "missing.md")])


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
                for p in linkscan._walk_files(self.tmp)}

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


def _reference_strip_inline_code(line: str) -> str:
    """The pre-110/120 per-character implementation, kept verbatim as the
    oracle for the faster one."""
    out = []
    i = 0
    n = len(line)
    while i < n:
        if line[i] == "`":
            j = i
            while j < n and line[j] == "`":
                j += 1
            ticks = line[i:j]
            close = line.find(ticks, j)
            if close != -1 and line[close:close + len(ticks)] == ticks \
                    and (close + len(ticks) >= n or line[close + len(ticks)] != "`"):
                out.append(" " * (close + len(ticks) - i))
                i = close + len(ticks)
                continue
        out.append(line[i])
        i += 1
    return "".join(out)


class StripInlineCodeEquivalence(unittest.TestCase):
    def test_matches_the_per_character_original_on_random_backtick_soup(self):
        import random
        rng = random.Random(1201)
        alphabet = ["`", "``", "```", "a", "b ", "](x)", " ", "[l](p.md)"]
        for _ in range(3000):
            line = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 24)))
            self.assertEqual(linkscan._strip_inline_code(line),
                             _reference_strip_inline_code(line), repr(line))

    def test_no_backtick_line_is_returned_untouched(self):
        self.assertEqual(linkscan._strip_inline_code("plain [a](b.md)"),
                         "plain [a](b.md)")


class StreamingReaderChunks(unittest.TestCase):
    """110/120 — the reader walks an offset instead of re-slicing the
    remainder per line (quadratic in lines per chunk: 51 MB of ordinary
    short lines took >120 s before, 8 s after). Behaviour must not move:
    same lines, same numbers, fence state carried across chunk edges."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="linkscan-stream-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def test_matches_in_memory_reader_at_every_chunk_size(self):
        body = ("# T\n[a](a.md)\n```\n[ghost](ghost.md)\n```\n"
                "~~~~\n[g2](g2.md)\n~~~\n[still fenced](g3.md)\n~~~~\n"
                "café [b](b.md)\n\n[c](c.md)")
        f = self.tmp / "s.md"
        f.write_text(body, encoding="utf-8")
        want = list(linkscan._content_lines(f.read_text(encoding="utf-8")))
        self.assertTrue(want)
        for chunk in list(range(1, 33)) + [4096]:
            old = linkscan.READ_CHUNK_BYTES
            linkscan.READ_CHUNK_BYTES = chunk
            try:
                got = list(linkscan._iter_file_content_lines(f))
            finally:
                linkscan.READ_CHUNK_BYTES = old
            self.assertEqual(got, want, f"chunk={chunk}")


class FindingCapAndMemo(unittest.TestCase):
    """110/120 — findings are capped like leakscan/secretscan/conflictscan
    and link resolution is memoised per (directory, path)."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="linkscan-cap-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        (self.tmp / "docs").mkdir()
        (self.tmp / "docs" / "real.md").write_text("# Real\n## Sec\n")

    def _write(self, rel, body):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body)
        return p

    def test_cap_holds_and_overflow_is_counted(self):
        lines = [f"[x{i}](gone-{i}.md)" for i in range(10)]
        lines += ["[a](gone-a.md) <!-- linkscan:allow: fixture -->",
                  "[b](gone-b.md) <!-- linkscan:allow: fixture -->"]
        self._write("docs/n.md", "\n".join(lines) + "\n")
        orig = linkscan.MAX_MATERIALIZED_FINDINGS
        linkscan.MAX_MATERIALIZED_FINDINGS = 4
        try:
            tally = linkscan.Tally()
            got = linkscan.scan_paths([self.tmp], self.tmp, tally)
            out = linkscan.render_human(got, tally)
        finally:
            linkscan.MAX_MATERIALIZED_FINDINGS = orig
        self.assertEqual(len(got), 4)
        self.assertEqual(tally.findings_over_cap, 6)
        self.assertEqual(tally.marker_total, 2)       # exempt: counted, no slot used
        self.assertIn("10 broken internal link(s)", out)    # the TRUE total
        self.assertIn("…and 6 more broken link(s)", out)
        self.assertIn("6 beyond the 4-finding cap", out)

    def test_overflow_alone_is_never_clean(self):
        self._write("docs/n.md", "[x](gone.md)\n")
        orig = linkscan.MAX_MATERIALIZED_FINDINGS
        linkscan.MAX_MATERIALIZED_FINDINGS = 0
        try:
            import contextlib
            import io
            import json
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = linkscan.main(["--root", str(self.tmp), "--json", str(self.tmp)])
        finally:
            linkscan.MAX_MATERIALIZED_FINDINGS = orig
        data = json.loads(buf.getvalue())
        self.assertEqual(rc, 1)
        self.assertFalse(data["clean"])
        self.assertEqual(data["findings"], [])
        self.assertEqual(data["findings_over_cap"], 1)

    def test_known_zero_prints_when_the_cap_is_not_reached(self):
        """Stable field set: the over-cap count prints as 0 in the summary
        and in --json on a run under the cap."""
        import contextlib
        import io
        import json
        self._write("docs/n.md", "[x](gone.md)\n")
        tally = linkscan.Tally()
        linkscan.scan_paths([self.tmp], self.tmp, tally)
        self.assertIn("· 0 beyond the 50000-finding cap (counted, not listed)",
                      tally.summary())
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            linkscan.main(["--root", str(self.tmp), "--json", str(self.tmp)])
        self.assertEqual(json.loads(buf.getvalue())["findings_over_cap"], 0)

    def test_same_link_text_resolves_per_directory_not_globally(self):
        """The memo is keyed by (directory, path): `t.md` is fine from a/
        and broken from b/ — a path-only key would give both the same
        answer."""
        self._write("docs/a/t.md", "# T\n")
        self._write("docs/a/x.md", "[ok](t.md)\n[ok2](t.md#t)\n")
        self._write("docs/b/y.md", "[bad](t.md)\n")
        got = linkscan.scan_paths([self.tmp], self.tmp)
        self.assertEqual([(f.path, f.line, f.kind) for f in got],
                         [("docs/b/y.md", 1, "missing-file")])

    def test_resolution_runs_once_per_directory_and_path(self):
        self._write("docs/m.md", "[x](gone.md)\n" * 300 + "[y](real.md)\n" * 300)
        calls = []
        real = linkscan._resolve_link

        def counting(md_file, root, path, *a, **k):
            calls.append(path)
            return real(md_file, root, path, *a, **k)

        linkscan._resolve_link = counting
        try:
            got = linkscan.scan_paths([self.tmp / "docs" / "m.md"], self.tmp)
        finally:
            linkscan._resolve_link = real
        self.assertEqual(len(got), 300)               # every occurrence still reported
        self.assertEqual(sorted(calls), ["gone.md", "real.md"])

    def test_memoised_path_still_validates_each_links_own_anchor(self):
        self._write("docs/m.md", "[a](real.md#sec)\n[b](real.md#nope)\n"
                                 "[c](real.md#sec)\n[d](real.md#nope2)\n")
        got = linkscan.scan_paths([self.tmp / "docs" / "m.md"], self.tmp)
        self.assertEqual([(f.line, f.kind) for f in got],
                         [(2, "missing-anchor"), (4, "missing-anchor")])

    def test_allow_marker_applies_to_its_own_line_only_past_the_prune_size(self):
        """The marker map is pruned while streaming; 200 lines of markers
        followed by an un-exempted broken link must not leak the exemption."""
        marked = "".join(f"[m{i}](gone-{i}.md) <!-- linkscan:allow: fixture -->\n"
                         for i in range(200))
        self._write("docs/m.md", marked + "[bare](gone-bare.md)\n"
                                 "[kind](gone-k.md) <!-- linkscan:allow:missing-anchor: wrong kind -->\n")
        tally = linkscan.Tally()
        got = linkscan.scan_paths([self.tmp / "docs" / "m.md"], self.tmp, tally)
        self.assertEqual([f.line for f in got], [201, 202])
        self.assertEqual(tally.marker_total, 200)

    def test_basename_index_keeps_two_paths_and_suggestions_are_unchanged(self):
        for d in "abcde":
            self._write(f"docs/{d}/dup.md", "# d\n")
        self._write("docs/z/solo-file.md", "# s\n")
        idx = linkscan._BasenameIndex(self.tmp)
        self.assertEqual(len(idx.matches("dup.md")), 2)      # capped, still "ambiguous"
        self.assertEqual(len(idx.matches("solo-file.md")), 1)
        self._write("docs/q.md", "[amb](nowhere/dup.md)\n[uniq](nowhere/solo-file.md)\n")
        got = linkscan.scan_paths([self.tmp / "docs" / "q.md"], self.tmp)
        sug = {f.target: f.suggest for f in got}
        self.assertEqual(sug["nowhere/dup.md"], "")
        self.assertEqual(sug["nowhere/solo-file.md"], "z/solo-file.md")


class Allowances(unittest.TestCase):
    """GUARDS.md — narrow, noisy, reasoned, declared."""

    def _scan(self, text):
        d = Path(tempfile.mkdtemp(prefix="linkscan-allow-"))
        self.addCleanup(__import__("shutil").rmtree, d, True)
        (d / "a.md").write_text(text, encoding="utf-8")
        tally = linkscan.Tally()
        return linkscan.scan_paths([d], d, tally), tally

    def test_marker_with_reason_exempts_and_is_counted(self):
        findings, tally = self._scan(
            "[dangling](gone.md) <!-- linkscan:allow: intentional -->\n")
        self.assertEqual([], findings)
        self.assertEqual(1, tally.marker_total)
        self.assertEqual({"missing-file": 1}, tally.by_marker)

    # Rule (c) — a marker with no reason is a mention, not an exemption.
    def test_bare_marker_without_reason_does_not_exempt(self):
        findings, _ = self._scan("[dangling](gone.md) <!-- linkscan:allow -->\n")
        self.assertEqual(1, len(findings))

    def test_prose_mention_does_not_exempt(self):
        findings, _ = self._scan(
            "we use linkscan:allow here; see [dangling](gone.md)\n")
        self.assertEqual(1, len(findings))

    # Rule (a) — a marker for one kind must not exempt another.
    def test_scoped_marker_exempts_only_its_own_kind(self):
        findings, _ = self._scan(
            "[x](gone.md) <!-- linkscan:allow:missing-anchor: wrong kind -->\n")
        self.assertEqual(["missing-file"], [f.kind for f in findings])

    def test_scoped_marker_matching_the_kind_exempts(self):
        findings, _ = self._scan(
            "[x](gone.md) <!-- linkscan:allow:missing-file: deliberate -->\n")
        self.assertEqual([], findings)

    def test_clean_tally_reports_known_zeros(self):
        self.assertIn("0 by allow-marker", linkscan.Tally().summary())


class CoverageLine(unittest.TestCase):
    """115/130: the run says how many Markdown files it opened and how many
    internal links it evaluated, on the findings path as on the clean one."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="linkscan-cov-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def _main(self, *argv):
        import contextlib
        import io
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = linkscan.main(["--root", str(self.tmp), *argv])
        return rc, out.getvalue()

    def test_a_clean_run_counts_files_and_internal_links(self):
        (self.tmp / "t.md").write_text("# T\n")
        (self.tmp / "a.md").write_text(
            "[t](t.md) [self](#a) [ext](https://example.com)\n# A\n")
        rc, out = self._main(str(self.tmp))
        self.assertEqual(0, rc)
        self.assertIn("  coverage: 2 Markdown file(s) opened \u00b7 2 internal "
                      "link(s) checked", out)
        self.assertNotIn("scanned nothing", out)

    def test_the_findings_path_prints_it_and_still_exits_1(self):
        (self.tmp / "a.md").write_text("[x](gone.md)\n")
        rc, out = self._main(str(self.tmp))
        self.assertEqual(1, rc)
        self.assertIn("missing-file", out)
        self.assertIn("coverage: 1 Markdown file(s) opened \u00b7 1 internal "
                      "link(s) checked", out)

    def test_markdown_with_no_internal_links_says_so_and_exits_0(self):
        (self.tmp / "a.md").write_text("# nothing to follow\n")
        rc, out = self._main(str(self.tmp))
        self.assertEqual(0, rc)
        self.assertIn("coverage: 1 Markdown file(s) opened \u00b7 0 internal "
                      "link(s) checked", out)
        self.assertIn("scanned nothing: no links were evaluated", out)

    def test_an_empty_tree_says_no_files_were_evaluated(self):
        rc, out = self._main(str(self.tmp))
        self.assertEqual(0, rc)
        self.assertIn("coverage: 0 Markdown file(s) opened", out)
        self.assertIn("scanned nothing: no files were evaluated", out)

    def test_json_carries_the_same_coverage(self):
        import json
        (self.tmp / "a.md").write_text("[t](a.md)\n")
        rc, out = self._main("--json", str(self.tmp))
        self.assertEqual({"files_opened": 1, "links_checked": 1,
                          "scanned_nothing": False},
                         json.loads(out)["coverage"])


class ReferenceDefinitions(unittest.TestCase):
    """The reference family, checked at the definition (roadmap 020/320).

    The defect this pins was not silence — it was an affirmative
    `✓ every internal link resolves` at exit 0 over a file whose five broken
    links were all reference-style. So the shape that matters most here is the
    negative one: a form that must NOT be read as a link definition, because
    the fix's whole safety argument is that ordinary prose cannot trip it.
    """

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="linkscan-ref-"))
        (self.tmp / "target.md").write_text("# Real Heading\n\nbody\n")

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _scan(self, body):
        (self.tmp / "index.md").write_text("# T\n" + body)
        return linkscan.scan_paths([self.tmp], self.tmp)

    def test_broken_definition_is_found(self):
        fs = self._scan("a [usage][ref] here\n\n[ref]: gone.md\n")
        self.assertEqual(["missing-file"], [f.kind for f in fs])

    def test_every_usage_form_is_covered_by_one_definition(self):
        # Full, collapsed, shortcut and image usages of ONE label: one finding,
        # reported at the definition, which is where the fix goes.
        fs = self._scan("[t][ref] [ref][] [ref] ![alt][ref]\n\n[ref]: gone.md\n")
        self.assertEqual(1, len(fs))
        self.assertEqual(4, fs[0].line)  # the definition line, not a usage

    def test_definition_anchor_is_validated(self):
        fs = self._scan("[t][ref]\n\n[ref]: target.md#ghost\n")
        self.assertEqual(["missing-anchor"], [f.kind for f in fs])

    def test_resolving_definition_is_clean(self):
        self.assertEqual([], self._scan("[t][ref]\n\n[ref]: target.md\n"))

    def test_title_and_angle_forms_are_read(self):
        fs = self._scan('[a][one] [b][two]\n\n'
                        '[one]: gone-a.md "a title"\n'
                        '[two]: <gone b.md>\n')
        self.assertEqual(["gone b.md", "gone-a.md"],
                         sorted(f.target for f in fs))

    def test_external_definition_is_skipped(self):
        self.assertEqual([], self._scan("[t][e]\n\n[e]: https://example.com/x\n"))

    def test_indented_up_to_three_spaces_still_counts(self):
        fs = self._scan("[t][ref]\n\n   [ref]: gone.md\n")
        self.assertEqual(1, len(fs))

    # --- the negative half: shapes that must stay silent -------------------

    def test_prose_brackets_are_not_definitions(self):
        self.assertEqual([], self._scan(
            "prose with [square brackets] and a citation [1] in it\n"
            "an index expression `arr[0]` too\n"))

    def test_unquoted_tail_is_not_a_definition(self):
        # CommonMark requires a definition's title to be quoted or in parens,
        # so this is prose — and the `$` anchor is what keeps it out.
        self.assertEqual([], self._scan("[note]: this is not a definition\n"))

    def test_footnote_definition_is_not_a_link_definition(self):
        # A one-word footnote is the dangerous case: without the `^` exclusion
        # it is indistinguishable from a definition naming a bare filename.
        self.assertEqual([], self._scan("text[^1]\n\n[^1]: because\n"))

    def test_definition_inside_a_fence_is_skipped(self):
        self.assertEqual([], self._scan("```\n[ref]: gone.md\n```\n"))

    def test_allow_marker_on_a_definition_exempts_it(self):
        self.assertEqual([], self._scan(
            "[t][ref]\n\n[ref]: gone.md <!-- linkscan:allow: deliberate -->\n"))


class BoundedMemory(unittest.TestCase):
    """020/380 — linkscan's share of the "every guard runs in bounded
    memory" ruling (`020/370` extended to the whole guard layer). Mike's
    ruling, verbatim: "it should not matter how much it scans it should no
    have this affect". The testable form here: peak memory for reading ONE
    file does not grow with that file's size.

    Runs the real CLI as a SUBPROCESS via `memprobe.run_and_measure` and
    reads its peak RSS back from the kernel — the same whole-process number
    that thrashed the principal's machine in 020/370's incident, which
    `tracemalloc` cannot see (it only sees Python-heap allocations, not the
    C-level string buffers and regex working memory the old whole-file read
    actually held — see `tools/memprobe.py`'s module docstring).
    """

    LINKSCAN = str(TOOLS_DIR / "linkscan.py")
    PY = sys.executable

    @staticmethod
    def _build_many_lines(target_bytes: int, path: Path) -> None:
        with open(path, "w") as f:
            written = 0
            i = 0
            while written < target_bytes:
                line = (f"this is filler line number {i} with no "
                       f"link-shaped content at all\n")
                f.write(line)
                written += len(line)
                i += 1

    @staticmethod
    def _build_single_line(target_bytes: int, path: Path) -> None:
        filler = "word " * (target_bytes // 5)
        path.write_text("# Big\n\n" + filler + " [ok](target.md)\n")

    def _run(self, root: Path) -> int:
        # Safety (020/370's own incident): a hard kill well short of the 1 GB
        # line, and a ceiling so a regression that reintroduces catastrophic
        # behaviour fails the test instead of hanging CI.
        result = memprobe.run_and_measure(
            [self.PY, self.LINKSCAN, "--root", str(root), str(root)],
            timeout=90, rss_limit_bytes=900 * 1024 * 1024)
        self.assertFalse(result.timed_out, "scan did not finish in time")
        self.assertFalse(result.killed_over_limit,
                         "scan exceeded the 900 MB safety limit")
        return result.peak_rss_bytes

    def _peak_for_many_lines(self, size_bytes: int) -> int:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        self._build_many_lines(size_bytes, tmp / "data.md")
        return self._run(tmp)

    def _peak_for_single_line(self, size_bytes: int) -> int:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "target.md").write_text("# T\n\nbody\n")
        self._build_single_line(size_bytes, tmp / "big.md")
        return self._run(tmp)

    # Grounded in the FIX's design, not fitted to a measurement
    # (`ground-numeric-limits`): the one piece of per-file state the
    # streaming reader ever buffers is a single window of one physical
    # line, capped at `LINE_WINDOW_BYTES + LINE_WINDOW_OVERLAP` (~260 KiB —
    # see `linkscan._iter_file_content_lines`, and its own comment for why
    # the window is far smaller than secretscan's: nothing this tool
    # matches is an open-ended token the way a credential is). 8 MB is
    # generous headroom over the measured noise floor (0.9-1.7 MB across
    # repeated trials on this box) while staying far below the ~28 MB the
    # pre-fix whole-file-read code showed for the SAME 1 MiB -> 8 MiB size
    # delta (measured while building this fix, against the pre-020/380
    # `linkscan.py`) — so the bound discriminates a real regression from
    # ordinary run-to-run noise.
    GROWTH_BOUND_BYTES = 8 * 1024 * 1024

    def test_many_line_file_peak_does_not_scale_with_size(self):
        """The common real-world shape: content made of ordinary short
        lines. This is the one that matters for actual repos — decision
        records and review briefs are prose, not one giant line."""
        small_peak = self._peak_for_many_lines(1 * 1024 * 1024)
        large_peak = self._peak_for_many_lines(8 * 1024 * 1024)
        growth = large_peak - small_peak
        self.assertLess(
            growth, self.GROWTH_BOUND_BYTES,
            f"peak RSS grew {growth / 1e6:.1f} MB for a 7 MB larger "
            f"many-line input (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB) — memory is scaling with "
            "input size again (020/380).")

    def test_overlong_single_line_peak_does_not_scale_with_size(self):
        """The stated residual: a physical line so long it must be windowed
        (`_iter_file_content_lines`'s docstring). Bounded means the SAME
        thing here as for ordinary content — the windowing mechanism itself
        must not let peak memory track the line's total length. Uses a
        wider growth allowance than the many-line test: even the bounded
        windowed path does more per-window work (fence/link regex scans,
        `_strip_inline_code`) than a short ordinary line, so its constant is
        higher — the property under test is still ZERO growth with size,
        not a tight absolute number."""
        small_peak = self._peak_for_single_line(8 * 1024 * 1024)
        large_peak = self._peak_for_single_line(32 * 1024 * 1024)
        growth = large_peak - small_peak
        # 160/370 BL7: the bound was 100 MB, which a reader that regressed to
        # holding the line whole plus one copy (~48-72 MB for this 24 MB
        # difference) would pass. The windowed path holds one window, as the
        # many-line path does, so it gets the same grounded headroom
        # (`GROWTH_BOUND_BYTES`, above); measured growth here is under 1 MB.
        bound = self.GROWTH_BOUND_BYTES
        self.assertLess(
            growth, bound,
            f"peak RSS grew {growth / 1e6:.1f} MB for a 24 MB larger "
            f"single-line input (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB) — the windowed reader is no "
            "longer bounding memory for an overlong physical line (020/380).")


class LinkscanVerdict(ThreeStateVerdict, unittest.TestCase):
    """020/040: clean, all accepted and blocked are three states, two exit codes."""
    module = linkscan
    NAME = "linkscan"
    CLEAN = {"a.md": "[ok](b.md)\n", "b.md": "# B\n"}
    EXCUSED = {"c.md": "[gone](gone.md) <!-- linkscan:allow: intentional -->\n"}
    LIVE = {"d.md": "[gone](gone.md)\n"}

    def test_an_ignored_file_makes_the_run_accepted(self):
        files = {"e.md": "[gone](gone.md)\n",
                 ".linkscanignore": "# a reasoned exemption\ne.md\n"}
        rc, out = self.run_scan(files)
        self.assertEqual(0, rc)
        self.assertIn("1 file(s) by .linkscanignore", out.splitlines()[0])


class OverlongLineSeam(unittest.TestCase):
    """160/370 BL3: two windows of an over-long line share the overlap, and
    a broken link there was listed twice. Windows shrunk so a fixture stays
    small; the constants are read at call time."""

    def test_a_link_in_the_overlap_is_listed_once(self):
        import contextlib
        import io
        import json
        from unittest import mock
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "a.md").write_text("a " * 125 + "[x](missing.md) " + "b " * 300
                                  + "[y](missing.md) " + "c " * 200 + "\n")
        with mock.patch.object(linkscan, "READ_CHUNK_BYTES", 64), \
                mock.patch.object(linkscan, "LINE_WINDOW_BYTES", 300), \
                mock.patch.object(linkscan, "LINE_WINDOW_OVERLAP", 80):
            self.assertEqual(2, len(list(linkscan.iter_links_from_path(tmp / "a.md"))))
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                linkscan.main(["--root", str(tmp), "--json", str(tmp)])
        self.assertEqual(2, len(json.loads(buf.getvalue())["findings"]))



class LineEndsAndSpans(unittest.TestCase):
    """160/640: lone CR ends a line, so a marker stays on its line (BP2); a
    window cut inside a code span drops no link (BP3); a held finding is
    clipped (BP4)."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _json(self, text):
        import contextlib
        import io
        import json
        (self.tmp / "a.md").write_bytes(text.encode("utf-8"))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = linkscan.main(["--root", str(self.tmp), "--json", str(self.tmp)])
        return rc, json.loads(buf.getvalue())

    def test_a_marker_on_a_lone_cr_line_exempts_that_line_only(self):
        rc, doc = self._json("[a](gone1.md) <!-- linkscan:allow: fixture -->\r"
                             "text\r[b](gone2.md)\r")
        self.assertEqual(1, rc)
        self.assertEqual([(3, "gone2.md")],
                         [(f["line"], f["target"]) for f in doc["findings"]])

    def test_lone_cr_and_crlf_twins_agree(self):
        text = "# Head\n[a](gone1.md)\nok <!-- linkscan:allow: fixture -->\n[b](#head)\n"
        lf = self._json(text)[1]["findings"]
        for eol in ("\r", "\r\n"):
            with self.subTest(eol=eol):
                got = self._json(text.replace("\n", eol))[1]["findings"]
                self.assertEqual(lf, got)

    def test_a_window_cut_inside_a_code_span_drops_no_link(self):
        from unittest import mock
        unit = "`code span` [x{i}](missing{i}.md) "
        for pad in range(0, 24, 3):
            with self.subTest(pad=pad):
                line = "p" * pad + "".join(unit.format(i=i) for i in range(60))
                want = sorted({d for _n, d in linkscan.iter_links(line + "\n")})
                (self.tmp / "a.md").write_text(line + "\n")
                with mock.patch.object(linkscan, "READ_CHUNK_BYTES", 64), \
                        mock.patch.object(linkscan, "LINE_WINDOW_BYTES", 300), \
                        mock.patch.object(linkscan, "LINE_WINDOW_OVERLAP", 80):
                    got = sorted(d for _n, d in
                                 linkscan.iter_links_from_path(self.tmp / "a.md"))
                self.assertEqual(want, got)
                self.assertEqual(60, len(got))

    def test_a_held_finding_is_clipped(self):
        f = linkscan.Finding("a.md", 1, "missing-file", "x" * 5000, "y" * 5000,
                             "z" * 5000)
        for text in (f.target, f.detail, f.suggest):
            self.assertLessEqual(len(text), linkscan.MAX_HELD_TEXT_CHARS + 20)

if __name__ == "__main__":
    unittest.main()
