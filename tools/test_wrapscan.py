"""Stdlib-only tests for wrapscan (no pytest needed): `python3 -m unittest`."""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import wrapscan as ws
import memprobe
from test_support_verdict import ThreeStateVerdict

TOOLS_DIR = Path(__file__).resolve().parent


def scan(text, limit=ws.LINE_LIMIT):
    return ws.scan_text("t", text, limit)


def lengths(text, limit=ws.LINE_LIMIT):
    return [f.length for f in scan(text, limit)]


class BoundaryLength(unittest.TestCase):
    def test_exactly_85_is_clean(self):
        self.assertEqual([], scan("a" * 85))

    def test_86_is_flagged_when_not_exempt(self):
        # 86 plain letters with no whitespace at all is one unbreakable
        # token (nowhere it could have wrapped) — the exemption applies.
        # A real over-length *prose* line (many words) must still flag.
        prose = "word " * 15 + "more words here to push it over eighty five columns"
        self.assertGreater(len(prose), 85)
        self.assertTrue(lengths(prose))

    def test_84_is_clean(self):
        self.assertEqual([], scan("b" * 84))

    def test_finding_reports_true_length(self):
        prose = "w " * 50  # 100 chars, many wrap points, genuinely over-wrapped
        fs = scan(prose)
        self.assertEqual([100], [f.length for f in fs])


class ShippedWrapClass(unittest.TestCase):
    """The class the 2026-07-22 invariant mining counted three cycles running,
    replayed with synthetic prose: SL7 (a line of about 90 columns in an
    80-wrapped file), AC1 (a 122-column line that re-shipped SL7's class) and
    IR3 (two lines materially over, "the third shipping of the wrap class in
    three cycles"; verdict `docs/reviews/2026-07-22-0257-interruption-
    resilience-cold.md`). Nothing mechanical caught any of the three. Each
    line below is many short words, so it had somewhere to wrap and no
    exemption applies; the test fails if the check stops reading prose width."""

    @staticmethod
    def _prose(columns):
        line = ("a short word " * columns)[:columns].rstrip()
        # exactly `columns` wide, ending on a word, with wrap points throughout
        return line + "x" * (columns - len(line))

    def test_a_ninety_column_prose_line_is_flagged(self):
        self.assertEqual([90], lengths(self._prose(90)))

    def test_a_122_column_prose_line_is_flagged(self):
        self.assertEqual([122], lengths(self._prose(122)))

    def test_two_lines_over_in_one_file_are_both_flagged(self):
        text = "\n".join([self._prose(88), "within the limit", self._prose(97)])
        self.assertEqual([88, 97], lengths(text))


class FencedCodeExemption(unittest.TestCase):
    def test_fenced_block_exempt(self):
        text = "prose\n```\n" + ("c" * 90) + "\n```\nmore prose\n"
        self.assertEqual([], scan(text))

    def test_tilde_fence_exempt(self):
        text = "prose\n~~~\n" + ("c" * 90) + "\n~~~\nmore prose\n"
        self.assertEqual([], scan(text))

    def test_content_outside_fence_still_checked(self):
        prose = "word " * 20  # over limit, real wrap points
        text = "```\n" + ("c" * 90) + "\n```\n" + prose + "\n"
        self.assertTrue(lengths(text))


class IndentedCodeExemption(unittest.TestCase):
    def test_four_space_indent_exempt(self):
        self.assertEqual([], scan("    " + "c" * 90))

    def test_tab_indent_exempt(self):
        self.assertEqual([], scan("\t" + "c" * 90))

    def test_three_space_indent_not_exempt(self):
        # Under CommonMark's own threshold — not indented code, still prose.
        line = "   " + "word " * 20
        self.assertTrue(lengths(line))

    def test_blank_indented_line_not_flagged_as_code_or_anything(self):
        self.assertEqual([], scan("    \n"))


class TableRowExemption(unittest.TestCase):
    def test_table_row_with_pipes_exempt(self):
        self.assertEqual([], scan("| " + "c" * 90 + " |"))

    def test_row_without_pipe_still_checked(self):
        prose = "word " * 20
        self.assertTrue(lengths(prose))

    def test_leading_pipe_only_exempt(self):
        # No trailing pipe, but a leading one is still a structural signal.
        self.assertEqual([], scan("| " + "c" * 90))

    def test_trailing_pipe_only_exempt(self):
        self.assertEqual([], scan("c" * 90 + " |"))

    def test_two_interior_pipes_exempt(self):
        # No leading/trailing pipe, but two cell-delimiting pipes inside.
        line = "word " * 5 + "|" + "c" * 40 + "|" + "word " * 5
        self.assertTrue(len(line) > 85)
        self.assertEqual([], scan(line))

    def test_single_inline_pipe_no_longer_exempt(self):
        # WS2 (2026-07-23 S1 cold review): a lone inline pipe (a shell
        # pipeline, `A|B`, a regex) in ordinary prose must NOT fail-open
        # exempt an otherwise genuinely over-wrapped line — only a
        # structural signal (leading/trailing pipe, or 2+ pipes) does.
        line = "word " * 15 + "a|b " + "word " * 5
        self.assertTrue(len(line) > 85)
        self.assertTrue(lengths(line))


class HeadingExemption(unittest.TestCase):
    def test_atx_heading_exempt(self):
        self.assertEqual([], scan("# " + "h" * 90))

    def test_deep_atx_heading_exempt(self):
        self.assertEqual([], scan("###### " + "h" * 90))

    def test_hash_in_prose_not_a_heading(self):
        # A '#' not at line start (after whitespace) is not a heading.
        prose = "word " * 15 + "#hashtag " + "word " * 5
        self.assertTrue(lengths(prose))


class ReferenceLinkDefinitionExemption(unittest.TestCase):
    def test_ref_link_definition_exempt(self):
        self.assertEqual(
            [], scan("[ref]: https://example.invalid/" + "p" * 90))

    def test_non_ref_line_with_brackets_still_checked(self):
        prose = "See [this thing] over here: " + "word " * 15
        self.assertTrue(lengths(prose))


class SingleUnbreakableTokenExemption(unittest.TestCase):
    def test_trailing_url_exempt(self):
        line = "See the doc at " + "a" * 90
        self.assertEqual([], scan(line))

    def test_whole_line_one_token_exempt(self):
        # No whitespace anywhere — nowhere it could have wrapped.
        self.assertEqual([], scan("y" * 86))

    def test_multiword_overflow_flagged(self):
        # A real wrap point still exists inside the overflow region itself.
        line = "w" * 87 + " ww"
        self.assertTrue(lengths(line))

    def test_short_trailing_token_after_many_words_is_exempt(self):
        # Per the heuristic as specified: the overflow region is judged on
        # its own — if the tail past the limit is a single token, it is
        # exempt even though earlier words in the line wrapped fine. This is
        # the documented, accepted trade-off (see module header).
        line = "word " * 17 + "xx"
        self.assertEqual([], scan(line))


class AllowMarker(unittest.TestCase):
    def test_inline_allow_marker_exempts_line(self):
        line = ("word " * 20) + " <!-- wrapscan:allow: selftest fixture -->"
        self.assertEqual([], scan(line))


class SiblingMarkerPaddingExemption(unittest.TestCase):
    """WS4 (2026-07-23 S1 cold review): a line whose overflow is caused
    SOLELY by a trailing sibling-scanner allow marker — not wrapscan's own
    — must be exempt, because that marker's reason must stay on the same
    line by its own contract and cannot be wrapped away."""

    def test_trailing_leakscan_marker_padding_exempt(self):
        short_prose = "See the note on committer addresses here for context"
        self.assertLessEqual(len(short_prose), 85)
        line = short_prose + "  <!-- leakscan:allow: GitHub's public web-flow committer address -->"
        self.assertGreater(len(line), 85)
        self.assertEqual([], scan(line))

    def test_trailing_datescan_marker_padding_exempt(self):
        short_prose = "This line is short enough on its own to be clean"
        self.assertLessEqual(len(short_prose), 85)
        line = short_prose + "  <!-- datescan:allow: reviewed and confirmed absolute -->"
        self.assertGreater(len(line), 85)
        self.assertEqual([], scan(line))

    def test_marker_does_not_rescue_genuine_overflow(self):
        # If the prose BEFORE the marker is itself over the limit, the
        # marker is not the sole cause — must still flag.
        long_prose = "word " * 20
        self.assertGreater(len(long_prose), 85)
        line = long_prose + "  <!-- leakscan:allow: selftest fixture -->"
        self.assertTrue(lengths(line))

    def test_signing_md_120_regression(self):
        # The exact real-world line WS4 was raised against.
        line = "  `GitHub <noreply@github.com>`): `git log --show-signature` / <!-- leakscan:allow: GitHub's public web-flow committer address, not personal data -->"  # leakscan:allow: GitHub's public web-flow committer address, not personal data
        self.assertEqual(149, len(line))
        self.assertEqual([], scan(line))


class FailOpenGuard(unittest.TestCase):
    def test_empty_file_is_clean_not_a_crash(self):
        self.assertEqual([], scan(""))

    def test_whitespace_only_file_is_clean(self):
        self.assertEqual([], scan("\n\n   \n"))

    def test_malformed_unclosed_fence_does_not_crash(self):
        # An unterminated fence must not raise, and must not silently
        # swallow prose outside it that was never inside the (never-closed)
        # fence to begin with.
        text = "```\nunclosed fence forever\n" + ("word " * 20)
        # Everything after the opening fence is treated as inside it (fails
        # toward under-flagging, the house's stated preference), but the
        # call itself must not raise and must not be mistaken for "clean and
        # safe" — an empty result here is a known, accepted trade-off, not a
        # crash, which is what this guard actually proves.
        try:
            result = scan(text)
        except Exception as e:  # pragma: no cover - the guard is the point
            self.fail(f"malformed input must not crash: {e!r}")
        self.assertIsInstance(result, list)


class Limit(unittest.TestCase):
    def test_custom_limit_respected(self):
        # Multi-word so a tighter limit finds a real wrap point inside the
        # (now-)overflow — a single unbreakable blob would exempt regardless
        # of the limit and defeat the point of this test.
        line = "word " * 10
        self.assertEqual([], scan(line, limit=60))
        self.assertTrue(lengths(line, limit=40))


class Ignore(unittest.TestCase):
    def test_exact_glob(self):
        self.assertTrue(ws._ignored("docs/fixture.md", ["docs/fixture.md"]))

    def test_subtree_glob(self):
        self.assertTrue(ws._ignored("docs/sessions/x.md", ["docs/sessions/"]))
        self.assertTrue(ws._ignored("docs/sessions/x.md", ["docs/sessions"]))

    def test_non_match(self):
        self.assertFalse(ws._ignored("docs/real.md", ["docs/fixture.md"]))


class WholeTree(unittest.TestCase):
    def setUp(self):
        import shutil
        import tempfile
        self.tmp = ws.Path(tempfile.mkdtemp())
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
            return ws.main(argv)

    def test_defaults_to_docs_subdir(self):
        long_prose = "word " * 20
        self._write("README.md", long_prose + " outside docs\n")
        self._write("docs/note.md", long_prose + " inside docs\n")
        self.assertEqual(1, self._main(["--root", str(self.tmp)]))
        findings = ws.scan_paths([self.tmp / "docs"], self.tmp)
        self.assertEqual(1, len(findings))
        self.assertEqual("docs/note.md", findings[0].path)

    def test_falls_back_to_root_when_no_docs_dir(self):
        self._write("note.md", ("word " * 20) + " no docs dir here\n")
        self.assertEqual(1, self._main(["--root", str(self.tmp)]))

    def test_nonexistent_path_is_an_error_not_a_pass(self):
        self.assertEqual(
            2, self._main(["--root", str(self.tmp), str(self.tmp / "gone")]))

    def test_warn_always_exits_zero(self):
        self._write("docs/note.md", ("word " * 20) + "\n")
        self.assertEqual(
            0, self._main(["--warn", "--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_without_warn_findings_exit_one(self):
        self._write("docs/note.md", ("word " * 20) + "\n")
        self.assertEqual(
            1, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_clean_tree_exits_zero(self):
        self._write("docs/note.md", "# OK\n\nShort line only.\n")
        self.assertEqual(
            0, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_wrapscanignore_exempts_path(self):
        self._write("docs/note.md", ("word " * 20) + "\n")
        self.assertEqual(
            1, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))
        self._write(".wrapscanignore", "# a reasoned fixture exemption\ndocs/note.md\n")
        self.assertEqual(
            0, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_non_markdown_files_skipped(self):
        self._write("docs/note.txt", ("word " * 20) + "\n")
        self.assertEqual(
            0, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))

    def test_custom_limit_via_cli(self):
        self._write("docs/note.md", ("word " * 10) + "\n")
        self.assertEqual(
            0, self._main(["--root", str(self.tmp), str(self.tmp / "docs")]))
        self.assertEqual(
            1, self._main(["--root", str(self.tmp), "--limit", "40",
                           str(self.tmp / "docs")]))


class SelfTest(unittest.TestCase):
    def test_selftest_passes(self):
        self.assertEqual(0, ws._selftest())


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
                for p in ws._walk_files(self.tmp)}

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


class Allowances(unittest.TestCase):
    """GUARDS.md — narrow, noisy, reasoned, declared."""

    def _long(self, suffix=""):
        return "x " * 50 + suffix

    def test_marker_with_reason_exempts_and_is_counted(self):
        tally = ws.Tally()
        found = ws.scan_text(
            "t", self._long("<!-- wrapscan:allow: an unbreakable table row -->") + "\n",
            ws.LINE_LIMIT, tally)
        self.assertEqual([], found)
        self.assertEqual(1, tally.by_marker)

    # Rule (c) — a marker with no reason is a mention, not an exemption.
    def test_bare_marker_without_reason_does_not_exempt(self):
        found = ws.scan_text("t", self._long("<!-- wrapscan:allow -->") + "\n")
        self.assertEqual(1, len(found))

    def test_prose_mention_does_not_exempt(self):
        found = ws.scan_text("t", self._long("we discussed wrapscan:allow here") + "\n")
        self.assertEqual(1, len(found))

    def test_clean_tally_reports_known_zeros(self):
        self.assertIn("0 by allow-marker", ws.Tally().summary())


class IgnoreFileReviewBy(unittest.TestCase):
    """110/060 slice 1: wrapscan is the first adopter of the shared review-by
    reader. A lapsed or unreadable date prints 🟡 and never changes the exit
    status (warn-only until a later slice switches blocking on)."""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="wrapscan-reviewby-"))
        self.addCleanup(shutil.rmtree, self.root, True)
        (self.root / "docs").mkdir()
        (self.root / "docs" / "ok.md").write_text("Short line.\n")
        (self.root / ".wrapscanignore").write_text(
            "# drafts, rewrap them. review-by: 2020-01-01\ndocs/drafts/\n\n"
            "docs/later/  # review-by: 2999-12-31\n\n"
            "# review-by: soon\ndocs/bad/\n\n# plain reason\ndocs/plain/\n")

    def _run(self, *extra):
        import contextlib
        import io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ws.main(["--root", str(self.root), *extra, str(self.root / "docs")])
        return rc, buf.getvalue()

    def test_summary_counts_dated_lapsed_and_malformed(self):
        rc, out = self._run()
        self.assertEqual(0, rc, out)
        self.assertIn("  deferments: 2 deferment(s) with review-by · 1 lapsed · 1 malformed", out)
        self.assertIn("🟡 .wrapscanignore:2 'docs/drafts/' review-by 2020-01-01 LAPSED", out)
        self.assertIn("🟡 .wrapscanignore:7 'docs/bad/' review-by unreadable: 'soon'", out)

    def test_a_lapsed_date_never_changes_the_exit_status_with_findings(self):
        (self.root / "docs" / "long.md").write_text(
            "word " * 30 + "\n")
        rc, out = self._run()
        self.assertEqual(1, rc, out)   # the finding blocks; the date does not add to it
        self.assertIn("1 lapsed", out)

    def test_json_carries_the_deferments(self):
        import json
        rc, out = self._run("--json")
        self.assertEqual(0, rc)
        got = json.loads(out)["deferments"]
        self.assertEqual([2, 4, 7], [d["line"] for d in got])
        self.assertEqual([True, False, False], [d["lapsed"] for d in got])

    def test_no_ignore_file_prints_known_zeros(self):
        (self.root / ".wrapscanignore").unlink()
        rc, out = self._run()
        self.assertEqual(0, rc)
        self.assertIn("  deferments: 0 deferment(s) with review-by · 0 lapsed · 0 malformed", out)

    def test_an_unreasoned_glob_still_refuses_first(self):
        (self.root / ".wrapscanignore").write_text("docs/x/\n")
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            rc = ws.main(["--root", str(self.root), str(self.root / "docs")])
        self.assertEqual(2, rc)


class BoundedMemory(unittest.TestCase):
    """020/380 — applying 020/370's bounded-memory fix to wrapscan. Mike's
    ruling, verbatim: "it should not matter how much it scans it should no
    have this affect". Measured BEFORE this fix (see the board item's own
    before/after table): a 23 MB larger many-line docs file drove ~93 MB of
    peak-RSS growth, and a 23 MB larger SINGLE-line file drove ~48 MB — both
    from the old `read_text()` whole-file string plus `text.splitlines()`
    whole-file list, the same double-materialization shape secretscan's
    `020/370` fixed.

    Runs the real CLI as a SUBPROCESS via `memprobe.run_and_measure` and
    reads peak RSS back from the kernel — see `tools/memprobe.py`.

    Content is short filler lines (well under the column limit), so both
    runs produce zero findings — the only thing that differs is how many
    bytes there are to read."""

    WRAPSCAN = str(TOOLS_DIR / "wrapscan.py")
    SMALL_BYTES = 1 * 1024 * 1024
    LARGE_BYTES = 8 * 1024 * 1024
    # See test_datescan.BoundedMemory's identical comment: a literal, not a
    # reference to `ws._READ_CHUNK_BYTES`/`_MAX_LINE_BYTES`, grounded in the
    # same fixed per-file state (a 1 MiB read chunk plus one physical line
    # capped at 8 KiB — `wrapscan._iter_physical_lines`), 8x over for
    # allocator noise.
    GROWTH_BOUND_BYTES = 8 * (1 * 1024 * 1024 + 8 * 1024)

    @staticmethod
    def _build_many_line(target_bytes: int, path: Path) -> None:
        with open(path, "w") as f:
            written = 0
            i = 0
            while written < target_bytes:
                line = f"short line {i}\n"
                f.write(line)
                written += len(line)
                i += 1

    @staticmethod
    def _build_one_line(target_bytes: int, path: Path) -> None:
        with open(path, "w") as f:
            f.write("x" * target_bytes)
            f.write("\n")

    def _peak_rss_for(self, builder, size_bytes: int) -> int:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        docs = tmp / "docs"
        docs.mkdir()
        builder(size_bytes, docs / "note.md")
        result = memprobe.run_and_measure(
            [sys.executable, self.WRAPSCAN, "--root", str(tmp), str(docs)],
            timeout=60, rss_limit_bytes=900 * 1024 * 1024)
        self.assertFalse(result.timed_out, "scan did not finish in time")
        self.assertFalse(result.killed_over_limit,
                         "scan exceeded the 900 MB safety limit")
        # The one-huge-line case IS a single over-limit "line" (one giant
        # unbreakable token) and correctly exits 1; the many-short-lines case
        # must stay clean. Only the growth is asserted below either way.
        return result.peak_rss_bytes

    def test_peak_memory_does_not_scale_with_many_line_file_size(self):
        small_peak = self._peak_rss_for(self._build_many_line, self.SMALL_BYTES)
        large_peak = self._peak_rss_for(self._build_many_line, self.LARGE_BYTES)
        growth = large_peak - small_peak
        self.assertLess(
            growth, self.GROWTH_BOUND_BYTES,
            f"peak RSS grew {growth / 1e6:.1f} MB for a "
            f"{(self.LARGE_BYTES - self.SMALL_BYTES) / 1e6:.1f} MB larger "
            f"many-line file (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB) — memory is scaling with "
            "input size again (020/380).")

    def test_peak_memory_does_not_scale_with_single_line_length(self):
        small_peak = self._peak_rss_for(self._build_one_line, self.SMALL_BYTES)
        large_peak = self._peak_rss_for(self._build_one_line, self.LARGE_BYTES)
        growth = large_peak - small_peak
        self.assertLess(
            growth, self.GROWTH_BOUND_BYTES,
            f"peak RSS grew {growth / 1e6:.1f} MB for a "
            f"{(self.LARGE_BYTES - self.SMALL_BYTES) / 1e6:.1f} MB longer "
            f"single line (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB) — memory is scaling with "
            "input size again (020/380).")


def _git(repo, *args):
    import subprocess
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True, text=True, check=True,
        env={**__import__("os").environ,
             "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",  # leakscan:allow: RFC-2606 fixture identity for a throwaway test repo
             "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"})  # leakscan:allow: RFC-2606 fixture identity for a throwaway test repo


class StagedPlane(unittest.TestCase):
    """320/600, first slice: `--staged` reads the INDEX, and only the lines a
    commit adds. Drives real `git add` in a throwaway repo from its root, as the
    hook does. Pairs a false block with a false pass, because fixing one
    direction alone is how the other gets missed."""

    BAD = ("word " * 30).rstrip() + "\n"
    GOOD = "short line\n"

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

    def _run(self, *extra):
        import contextlib
        import io
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = ws.main(["--staged", "--root", str(self.repo), *extra])
        return rc, out.getvalue()

    def _commit(self, *paths):
        _git(self.repo, "add", *paths)
        _git(self.repo, "commit", "-q", "-m", "c")

    def test_false_block_an_unstaged_draft_does_not_block(self):
        self._write("docs/a.md", self.GOOD)
        self._commit("docs/a.md")
        self._write("docs/a.md", self.GOOD + "also fine\n")
        _git(self.repo, "add", "docs/a.md")
        self._write("docs/draft.md", self.BAD)          # never staged
        rc, out = self._run("docs")
        self.assertEqual(0, rc, out)
        # ...and the working-tree plane still sees it, so the test is not vacuous.
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(1, ws.main(["--root", str(self.repo), "docs"]))

    def test_false_pass_a_staged_defect_fixed_on_disk_still_blocks(self):
        self._write("docs/c.md", self.BAD)
        _git(self.repo, "add", "docs/c.md")
        self._write("docs/c.md", self.GOOD)             # fixed after `git add`
        rc, out = self._run("docs")
        self.assertEqual(1, rc, out)
        self.assertIn("docs/c.md:1", out)

    def test_a_staged_clean_file_passes(self):
        self._write("docs/ok.md", self.GOOD)
        _git(self.repo, "add", "docs/ok.md")
        self.assertEqual(0, self._run("docs")[0])

    def test_only_added_lines_report_not_a_defect_already_in_the_file(self):
        self._write("docs/old.md", self.BAD)
        self._commit("docs/old.md")
        self._write("docs/old.md", self.BAD + self.GOOD)
        _git(self.repo, "add", "docs/old.md")
        rc, out = self._run("docs")
        self.assertEqual(0, rc, out)

    def test_an_added_defect_in_an_edited_file_reports_its_real_line(self):
        self._write("docs/e.md", self.GOOD + self.GOOD)
        self._commit("docs/e.md")
        self._write("docs/e.md", self.GOOD + self.GOOD + self.BAD)
        _git(self.repo, "add", "docs/e.md")
        rc, out = self._run("docs")
        self.assertEqual(1, rc, out)
        self.assertIn("docs/e.md:3", out)

    def test_fence_context_comes_from_the_whole_staged_file(self):
        # The added line sits inside a fence opened by an UNCHANGED line above
        # it. Scanning added lines alone would call it prose and block.
        self._write("docs/f.md", "```\n" + self.GOOD + "```\n")
        self._commit("docs/f.md")
        self._write("docs/f.md", "```\n" + self.GOOD + self.BAD + "```\n")
        _git(self.repo, "add", "docs/f.md")
        rc, out = self._run("docs")
        self.assertEqual(0, rc, out)

    def test_scope_narrows_the_staged_set(self):
        self._write("notes/x.md", self.BAD)
        _git(self.repo, "add", "notes/x.md")
        # A scope must name a path git knows (160/950): `docs` is tracked, with
        # nothing wrong staged under it, so it narrows the set to a clean pass.
        self._write("docs/ok.md", "Fine.\n")
        _git(self.repo, "add", "docs/ok.md")
        self.assertEqual(0, self._run("docs")[0])
        self.assertEqual(1, self._run("notes")[0])
        self.assertEqual(1, self._run()[0])
        self.assertEqual(2, self._run("nowhere")[0])   # names nothing git knows

    def test_an_absolute_scope_is_refused_not_passed(self):
        self._write("docs/x.md", self.BAD)
        _git(self.repo, "add", "docs/x.md")
        self.assertEqual(2, self._run(str(self.repo / "docs"))[0])

    def test_ignore_glob_still_applies(self):
        self._write("docs/frozen/z.md", self.BAD)
        self._write(".wrapscanignore", "# frozen record, kept as written\ndocs/frozen/**\n")
        _git(self.repo, "add", "docs/frozen/z.md")
        self.assertEqual(0, self._run("docs")[0])

    def test_json_mode_reports_the_staged_finding(self):
        import json
        self._write("docs/j.md", self.BAD)
        _git(self.repo, "add", "docs/j.md")
        rc, out = self._run("docs", "--json")
        self.assertEqual(1, rc)
        self.assertEqual("docs/j.md", json.loads(out)["findings"][0]["path"])


class CoverageLine(unittest.TestCase):
    """115/130 - the tally is followed by a coverage line, and a run over
    nothing says so while still exiting 0."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        (self.tmp / "docs").mkdir()

    def _run(self, *extra):
        import contextlib
        import io
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = ws.main(["--root", str(self.tmp), *extra])
        return rc, out.getvalue()

    def test_clean_run_counts_files_and_lines(self):
        (self.tmp / "docs" / "a.md").write_text("short\nlines\n")
        rc, out = self._run()
        self.assertEqual(0, rc)
        self.assertIn("  coverage: 1 file(s) opened \u00b7 2 line(s) read", out)
        self.assertNotIn("scanned nothing", out)

    def test_finding_run_still_reports_coverage(self):
        (self.tmp / "docs" / "a.md").write_text(("word " * 30).rstrip() + "\n")
        rc, out = self._run()
        self.assertEqual(1, rc)
        self.assertIn("coverage: 1 file(s) opened \u00b7 1 line(s) read", out)

    def test_run_over_nothing_says_scanned_nothing_and_still_exits_0(self):
        rc, out = self._run()
        self.assertEqual(0, rc)
        self.assertIn("coverage: 0 file(s) opened \u00b7 0 line(s) read", out)
        self.assertIn("scanned nothing", out)

    def test_json_carries_the_same_coverage(self):
        import json
        (self.tmp / "docs" / "a.md").write_text("short\n")
        rc, out = self._run("--json")
        self.assertEqual({"files_opened": 1, "lines_read": 1,
                          "scanned_nothing": False, "in_scope": True},
                         json.loads(out)["coverage"])


class WrapscanVerdict(ThreeStateVerdict, unittest.TestCase):
    """020/040: clean, all accepted and blocked are three states, two exit codes."""
    module = ws
    NAME = "wrapscan"
    LONG = "word " * 40
    CLEAN = {"a.md": "short line\n"}
    EXCUSED = {"b.md": LONG + " <!-- wrapscan:allow: an unbreakable row -->\n"}
    LIVE = {"c.md": LONG + "\n"}

    def test_an_ignored_file_makes_the_run_accepted(self):
        files = {"d.md": self.LONG + "\n",
                 ".wrapscanignore": "# a reasoned exemption\nd.md\n"}
        rc, out = self.run_scan(files)
        self.assertEqual(0, rc)
        self.assertIn("1 file(s) by .wrapscanignore", out.splitlines()[0])


class OverLongLineFailsClosed(unittest.TestCase):
    """160/370 BL1: an 8,300-character unbreakable token followed by prose
    was a finding before the 8 KiB read cap and clean after it, because the
    exemption was judged on the prefix. A line past the cap is now a finding,
    unless its start alone exempts it."""

    def scan(self, text):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        p = tmp / "note.md"
        p.write_text(text)
        return ws.scan_file(p, "note.md")

    def test_a_token_past_the_cap_then_prose_is_a_finding(self):
        fs = self.scan("x" * 8300 + " and then some ordinary prose\n")
        self.assertEqual(1, len(fs))
        self.assertIn("more than", fs[0].detail)

    def test_a_heading_or_table_row_past_the_cap_stays_exempt(self):
        self.assertEqual([], self.scan("# " + "h" * 8300 + "\n"))
        self.assertEqual([], self.scan("| " + "c" * 8300 + " |\n"))

    def test_the_json_carries_the_truncation_count(self):
        import contextlib
        import io
        import json
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "note.md").write_text("y" * 8300 + " prose\n")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ws.main(["--root", str(tmp), "--json", str(tmp)])
        self.assertEqual(1, json.loads(buf.getvalue())["lines_truncated"])


if __name__ == "__main__":
    unittest.main()
