"""Stdlib-only tests for conflictscan (no pytest needed): `python3 -m unittest`."""

import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import unittest
from pathlib import Path

# 160/320 RC10: runnable by module name from the repo root
# (`python3 -m unittest tools.test_conflictscan`), like the other tests.
sys.path.insert(0, str(Path(__file__).resolve().parent))

import conflictscan as cs
import memprobe
from test_support_verdict import ThreeStateVerdict

REPO_ROOT = Path(__file__).resolve().parent.parent

TOOLS_DIR = Path(__file__).resolve().parent


def scan(text):
    return cs.scan_text("t", text)


def kinds(text):
    return [f.kind for f in scan(text)]


class OpenerAndCloser(unittest.TestCase):
    """OPENER/CLOSER are unconditional findings — no state gate, unlike
    SEPARATOR/BASE (see AmbiguityGate below)."""

    def test_opener_alone_flags(self):
        self.assertEqual(["opener"], kinds("<<<<<<< HEAD\n"))

    def test_closer_alone_flags_even_with_no_opener(self):
        # A malformed/truncated file (only the tail of a diff was captured)
        # still flags — the shape is unambiguous on its own.
        self.assertEqual(["closer"], kinds(">>>>>>> branch\n"))

    def test_opener_requires_trailing_space(self):
        # Fewer/more than seven `<` characters, or none of the boilerplate
        # after the marker, is not the shape.
        self.assertEqual([], scan("<<<<<< HEAD\n"))
        self.assertEqual([], scan("<<<<<<<HEAD\n"))

    def test_full_conflict_all_four_lines_flag(self):
        text = "\n".join([
            "before",
            "<<<<<<< HEAD",
            "ours",
            "=======",
            "theirs",
            ">>>>>>> feature",
            "after",
        ]) + "\n"
        self.assertEqual(["opener", "separator", "closer"], kinds(text))


class AmbiguityGate(unittest.TestCase):
    """THE `=======` AMBIGUITY — a bare separator is also a valid Markdown/
    RST setext underline. The rule is exact-length AND in-conflict-state,
    both at once (see the module docstring)."""

    def test_standalone_setext_heading_is_clean(self):
        self.assertEqual([], scan("Legend\n=======\n\nbody\n"))

    def test_seven_char_heading_coincidence_is_still_clean(self):
        # Exactly seven characters above the underline — the length check
        # alone could not distinguish this from a real separator; the state
        # gate is what keeps it clean (no opener precedes it).
        self.assertEqual(7, len("Heading"[:7]))
        self.assertEqual([], scan("Heading\n=======\n"))

    def test_separator_after_opener_flags(self):
        self.assertEqual(["opener", "separator"],
                         kinds("<<<<<<< HEAD\n=======\n"))

    def test_separator_after_closer_no_longer_in_conflict(self):
        # The closer resets state — a setext heading appearing LATER in the
        # same file, after the conflict has been closed, must not flag.
        text = "<<<<<<< HEAD\n=======\n>>>>>>> x\n\nLegend\n=======\n"
        self.assertEqual(["opener", "separator", "closer"], kinds(text))

    def test_more_or_fewer_than_seven_equals_never_flags(self):
        # `wrapscan`'s own doctrine files use `===` and longer runs for
        # setext headings; only the exact seven-character shape is even a
        # CANDIDATE, and only inside an open region. The opener itself still
        # flags (see OpenerAndCloser) — it is the SEPARATOR that must not.
        self.assertEqual(["opener"], kinds("<<<<<<< HEAD\n======\n"))
        self.assertEqual(["opener"], kinds("<<<<<<< HEAD\n========\n"))

    def test_trailing_cr_still_matches(self):
        self.assertEqual(["opener", "separator"],
                         kinds("<<<<<<< HEAD\r\n=======\r\n"))


class Diff3Base(unittest.TestCase):
    def test_base_marker_inside_conflict_flags(self):
        text = "<<<<<<< HEAD\n||||||| merged common ancestors\n=======\n>>>>>>> x\n"
        self.assertEqual(["opener", "base", "separator", "closer"], kinds(text))

    def test_base_marker_outside_conflict_is_clean(self):
        self.assertEqual([], scan("||||||| stray line, no opener anywhere\n"))


class UnclosedResidual(unittest.TestCase):
    """Honest, stated trade: an unclosed opener leaves the REST of the file
    treated as still-open, so a later setext heading also flags. Accepted
    because a file that opens a conflict and never closes it is already the
    failure this scanner exists to catch (see the module docstring)."""

    def test_unclosed_opener_flags_a_later_setext_heading_too(self):
        text = "<<<<<<< HEAD\nours, never resolved\n\nLegend\n=======\n"
        self.assertEqual(["opener", "separator"], kinds(text))


class InlineQuoteIsClean(unittest.TestCase):
    """The markers appearing MID-LINE (not anchored at line start) never
    match — this is the item's own worked case, and the reason a doc that
    quotes them inline needs no allow-marker at all."""

    def test_backtick_quoted_inline_markers_do_not_flag(self):
        text = ("the markers are `<<<<<<< HEAD`, `=======`, "
                "`>>>>>>> sha` — all inline\n")
        self.assertEqual([], scan(text))


class AllowMarker(unittest.TestCase):
    def test_reasoned_marker_exempts_and_is_counted(self):
        tally = cs.Tally()
        found = cs.scan_text(
            "t", "<<<<<<< HEAD  <!-- conflictscan:allow: doc example -->\n",
            tally)
        self.assertEqual([], found)
        self.assertEqual(1, tally.marker_total)
        self.assertEqual({"opener": 1}, tally.by_marker)

    def test_bare_marker_without_reason_does_not_exempt(self):
        found = scan("<<<<<<< HEAD  <!-- conflictscan:allow -->\n")
        self.assertEqual(1, len(found))

    def test_prose_mention_does_not_exempt(self):
        found = scan("<<<<<<< HEAD  we discussed conflictscan:allow here\n")
        self.assertEqual(1, len(found))


class BinarySkip(unittest.TestCase):
    def test_null_byte_file_is_skipped(self):
        self.assertTrue(cs._looks_binary(b"\x00" + b"<<<<<<< HEAD\n"))

    def test_ordinary_text_is_not_binary(self):
        self.assertFalse(cs._looks_binary(b"<<<<<<< HEAD\n"))


class Ignore(unittest.TestCase):
    def test_exact_glob(self):
        self.assertTrue(cs._ignored("docs/fixture.md", ["docs/fixture.md"]))

    def test_subtree_glob(self):
        self.assertTrue(cs._ignored("docs/sessions/x.md", ["docs/sessions/"]))

    def test_non_match(self):
        self.assertFalse(cs._ignored("docs/real.md", ["docs/fixture.md"]))


class WholeTree(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _main(self, argv):
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            return cs.main(argv)

    def test_all_file_types_are_scanned_not_just_markdown(self):
        # Unlike datescan/wrapscan/spellscan, conflictscan is NOT
        # Markdown-only: a merge can fence a marker into any tracked file.
        self._write("src/app.py", "<<<<<<< HEAD\n")
        self.assertEqual(1, self._main(["--root", str(self.tmp)]))

    def test_defaults_to_whole_repo_not_docs_subdir(self):
        self._write("README.md", "<<<<<<< HEAD\n")
        self.assertEqual(1, self._main(["--root", str(self.tmp)]))

    def test_clean_tree_exits_zero(self):
        self._write("docs/note.md", "# OK\n\nLegend\n=======\n\nnothing open.\n")
        self.assertEqual(0, self._main(["--root", str(self.tmp)]))

    def test_nonexistent_path_is_an_error_not_a_pass(self):
        self.assertEqual(
            2, self._main(["--root", str(self.tmp), str(self.tmp / "gone")]))

    def test_conflictscanignore_exempts_path(self):
        self._write("docs/note.md", "<<<<<<< HEAD\n")
        self.assertEqual(1, self._main(["--root", str(self.tmp)]))
        self._write(".conflictscanignore",
                    "# a reasoned fixture exemption\ndocs/note.md\n")
        self.assertEqual(0, self._main(["--root", str(self.tmp)]))

    def test_unreasoned_ignore_glob_is_a_config_error(self):
        self._write("docs/note.md", "clean\n")
        self._write(".conflictscanignore", "docs/note.md\n")
        self.assertEqual(2, self._main(["--root", str(self.tmp)]))

    def test_binary_file_is_skipped_not_scanned(self):
        p = self.tmp / "blob.bin"
        p.write_bytes(b"\x00\x01<<<<<<< HEAD\n")
        self.assertEqual(0, self._main(["--root", str(self.tmp)]))

    def test_json_output_shape(self):
        import json
        self._write("note.md", "<<<<<<< HEAD\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cs.main(["--json", "--root", str(self.tmp)])
        self.assertEqual(1, code)
        payload = json.loads(out.getvalue())
        self.assertFalse(payload["clean"])
        self.assertEqual(1, len(payload["findings"]))
        self.assertEqual("opener", payload["findings"][0]["kind"])


class RecordsIndexIncident(unittest.TestCase):
    """The incident roadmap 320/200 records, replayed with synthetic data: a
    merge left a live three-way conflict in a records index, fencing two
    entries that both belonged, and every gate stayed green because the one
    that read that file only asked whether each record was named. Both planes
    must now refuse it, and this is the test that fails if the scanner stops
    seeing that shape, whatever else it still catches."""

    INDEX = "\n".join([
        "# Records",
        "",
        "- [first](first.md) the first record",
        "<<<<<<< HEAD",
        "- [second](second.md) the second record",
        "=======",
        "- [third](third.md) the third record",
        ">>>>>>> 0a1b2c3 (add the third record)",
        "- [fourth](fourth.md) the fourth record",
    ]) + "\n"

    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        _git(self.repo, "init", "-q")
        (self.repo / "docs").mkdir()
        (self.repo / "docs" / "INDEX.md").write_text(self.INDEX)

    def _main(self, argv):
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            return cs.main(argv)

    def test_the_fence_is_three_findings(self):
        self.assertEqual(["opener", "separator", "closer"], kinds(self.INDEX))

    def test_the_whole_tree_plane_refuses_it(self):
        self.assertEqual(1, self._main(["--root", str(self.repo)]))

    def test_the_staged_plane_refuses_it(self):
        # --staged reads the index of the repo it runs in, as the hook does
        _git(self.repo, "add", "docs/INDEX.md")
        old = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, old)
        self.assertEqual(1, self._main(["--staged", "--root", str(self.repo)]))


class ToolMarkupBlocks(unittest.TestCase):
    """320/490 — the write tool's own markup saved into a file's body. It
    landed advisory and blocks since 2026-11-29 (320/780), once every repo
    under the estate root read zero; the advisory count line stays, at 0."""

    CLOSE_C = "</content>"
    CLOSE_I = "</invoke>"
    OPEN_I = '<invoke name="Write">'
    OPEN_P = '<parameter name="content">'

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _write(self, rel, text):
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def _run(self, *extra):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = cs.main(["--root", str(self.tmp), *extra])
        return code, out.getvalue()

    def test_each_shape_is_a_blocking_finding(self):
        for line in (self.CLOSE_C, self.CLOSE_I, self.OPEN_I, self.OPEN_P,
                     '<invoke name=', self.CLOSE_C + "  ", self.CLOSE_C + "\r"):
            with self.subTest(line=line):
                got = scan("body\n" + line + "\n")
                self.assertEqual(["tool-markup"], [f.kind for f in got])
                self.assertEqual([True], [f.blocks for f in got])
                self.assertEqual([2], [f.line for f in got])

    def test_the_real_tail_is_two_findings(self):
        got = scan("text\n" + self.CLOSE_C + "\n" + self.CLOSE_I + "\n")
        self.assertEqual([2, 3], [f.line for f in got])

    def test_anything_not_exactly_the_shape_is_clean(self):
        for line in ("see " + self.CLOSE_C + " here",         # mid-line prose
                     "  " + self.CLOSE_C,                      # indented: quoted
                     self.CLOSE_C + " and then prose",         # more after the tag
                     "<invoke>", "</invoke >", "<content>",
                     "</parameter>", "</ns:invoke>", "</function_calls>",
                     "<invoke name",                           # no `=`
                     "x " + self.OPEN_I):
            with self.subTest(line=line):
                self.assertEqual([], scan(line + "\n"))

    def test_reasoned_allow_marker_exempts_and_is_counted(self):
        t = cs.Tally()
        line = self.CLOSE_C + " <!-- conflictscan:allow: the page quotes the tag on purpose -->\n"
        self.assertEqual([], cs.scan_text("t", line, t))
        self.assertEqual({"tool-markup": 1}, t.by_marker)

    def test_marker_without_reason_does_not_exempt(self):
        got = scan(self.CLOSE_C + " <!-- conflictscan:allow: -->\n")
        self.assertEqual(["tool-markup"], [f.kind for f in got])

    def test_opening_line_carries_its_marker_in_the_line_itself(self):
        line = self.OPEN_I + "  <!-- conflictscan:allow: quoted example -->\n"
        self.assertEqual([], scan(line))

    def test_it_blocks_and_the_advisory_count_stays_a_known_zero(self):
        self._write("docs/rec.md", "text\n" + self.CLOSE_C + "\n" + self.CLOSE_I + "\n")
        code, out = self._run()
        self.assertEqual(1, code)
        self.assertIn("conflictscan advisory: 0 finding(s) — reported, not blocking.", out)
        self.assertNotIn("ADVISORY FINDINGS", out)
        self.assertIn("docs/rec.md:2", out)
        self.assertIn("tool-markup", out)

    def test_clean_tree_prints_the_known_zero(self):
        self._write("a.md", "fine\n")
        code, out = self._run()
        self.assertEqual(0, code)
        self.assertIn("conflictscan advisory: 0 finding(s) — reported, not blocking.", out)
        self.assertNotIn("ADVISORY FINDINGS", out)

    def test_a_conflict_marker_and_markup_both_block(self):
        self._write("a.md", "<<<<<<< HEAD\n" + self.CLOSE_C + "\n")
        code, out = self._run()
        self.assertEqual(1, code)
        self.assertIn("conflictscan advisory: 0 finding(s)", out)
        self.assertNotIn("[advisory/tool-markup]", out)
        self.assertIn("tool-markup", out)

    def test_reasoned_ignore_glob_exempts_a_frozen_record(self):
        self._write("docs/sessions/old.md", "x\n" + self.CLOSE_C + "\n")
        self._write(".conflictscanignore",
                    "# a frozen record, not rewritten\ndocs/sessions/old.md\n")
        code, out = self._run()
        self.assertEqual(0, code)
        self.assertIn("conflictscan advisory: 0 finding(s)", out)

    def test_every_file_type_is_scanned(self):
        self._write("notes/memory.txt", "x\n" + self.CLOSE_I + "\n")
        code, out = self._run()
        self.assertEqual(1, code)
        self.assertIn("notes/memory.txt:2", out)

    def test_json_shape_carries_blocking_and_advisory_counts(self):
        self._write("a.md", self.CLOSE_C + "\n")
        code, out = self._run("--json")
        payload = json.loads(out)
        self.assertEqual(1, code)
        self.assertFalse(payload["clean"])
        self.assertTrue(payload["blocked"])
        self.assertEqual({"blocking": 1, "advisory": 0}, payload["counts"])
        self.assertTrue(payload["findings"][0]["blocks"])

    def test_cap_counts_markup_overflow_as_blocking(self):
        t = cs.Tally()
        old = cs.MAX_MATERIALIZED_FINDINGS
        cs.MAX_MATERIALIZED_FINDINGS = 2
        try:
            cs.scan_text("t", (self.CLOSE_C + "\n") * 5, t)
            cs.scan_text("t", "<<<<<<< HEAD\n", t)
        finally:
            cs.MAX_MATERIALIZED_FINDINGS = old
        self.assertEqual(0, t.advisory_over_cap)
        self.assertEqual(4, t.findings_over_cap)

    def test_staged_added_markup_is_found_too(self):
        text = "kept\n" + self.CLOSE_C + "\n"
        got = cs.scan_lines("f.md", list(enumerate(text.splitlines(), start=7)))
        self.assertEqual([8], [f.line for f in got])


class SelfTest(unittest.TestCase):
    def test_selftest_passes(self):
        self.assertEqual(0, cs._selftest())


class StagedAbsolutePathTest(unittest.TestCase):
    """Matches secretscan's/leakscan's own guard: an absolute path in
    --staged mode matches no repo-relative prefix git reports, so a naive
    implementation would silently scan nothing and exit 0."""

    def _run(self, *argv):
        return subprocess.run(
            [sys.executable, str(Path(__file__).resolve().parent / "conflictscan.py"),
             *argv],
            capture_output=True, text=True, cwd=REPO_ROOT)

    def test_absolute_staged_path_is_refused(self):
        r = self._run("--staged", "--root", str(REPO_ROOT), "/tmp/anything")
        self.assertEqual(2, r.returncode)
        self.assertIn("repo-relative", r.stderr)


def _git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), "-c", "commit.gpgsign=false", *args],
        capture_output=True, text=True, check=True,
        env={**os.environ,
             "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",  # leakscan:allow: RFC-2606 fixture identity for a throwaway test repo
             "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"})  # leakscan:allow: RFC-2606 fixture identity for a throwaway test repo


class StagedRealGitRepo(unittest.TestCase):
    """Drives an actual `git add`/staged diff, the way the pre-commit hook
    would — proves `staged_added_lines` reads the index, not the worktree
    or an unrelated tree (matches the discipline `test_precommit.py` and the
    mixed-root suite already hold every other scanner to)."""

    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        _git(self.repo, "init", "-q")
        self._old_cwd = os.getcwd()
        os.chdir(self.repo)

    def tearDown(self):
        os.chdir(self._old_cwd)

    def _main(self, argv):
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            return cs.main(argv)

    def test_staged_addition_of_a_conflict_marker_blocks(self):
        (self.repo / "note.md").write_text("<<<<<<< HEAD\n=======\n>>>>>>> x\n")
        _git(self.repo, "add", "note.md")
        self.assertEqual(1, self._main(["--staged", "--root", str(self.repo)]))

    def test_staged_clean_file_passes(self):
        (self.repo / "note.md").write_text("# fine\n\nLegend\n=======\n")
        _git(self.repo, "add", "note.md")
        self.assertEqual(0, self._main(["--staged", "--root", str(self.repo)]))

    def test_unstaged_marker_is_invisible_to_staged_mode(self):
        # By design (matches secretscan/leakscan): --staged reads the INDEX,
        # not the worktree — an edit that was never `git add`-ed is not part
        # of the commit this hook is guarding.
        (self.repo / "tracked.md").write_text("clean\n")
        _git(self.repo, "add", "tracked.md")
        _git(self.repo, "commit", "-q", "-m", "init")
        (self.repo / "tracked.md").write_text("clean\n<<<<<<< HEAD\n")
        self.assertEqual(0, self._main(["--staged", "--root", str(self.repo)]))


class StagedQuotedPaths(unittest.TestCase):
    """115/260 — a staged file whose path git quotes was never scanned: its
    `+++ "b/…"` header did not start `+++ b/`, so its added lines belonged to
    no file. Real git, each spelling git quotes: a non-ASCII directory, a
    double quote, a tab, a backslash."""

    NAMES = ["café/note.md", 'say "hi".md', "tab\tname.md",
             "back\\slash.md"]

    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        _git(self.repo, "init", "-q")
        self._old_cwd = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, self._old_cwd)

    def _stage(self, name, text):
        p = self.repo / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        _git(self.repo, "add", "--", name)

    def _main(self, argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), \
                contextlib.redirect_stderr(io.StringIO()):
            return cs.main(argv), buf.getvalue()

    def test_added_lines_are_keyed_by_the_real_path(self):
        for name in self.NAMES:
            with self.subTest(name=name):
                self._stage(name, "<<<<<<< HEAD\n")
                self.assertIn(name, cs.staged_added_lines())

    def test_a_planted_marker_is_found_and_the_path_reported_unquoted(self):
        for name in self.NAMES:
            with self.subTest(name=name):
                self._stage(name, "ok\n<<<<<<< HEAD\n=======\n>>>>>>> x\n")
                code, out = self._main(
                    ["--staged", "--root", str(self.repo), "--json"])
                self.assertEqual(1, code)
                paths = {f["path"] for f in json.loads(out)["findings"]}
                self.assertIn(name, paths)
                _git(self.repo, "rm", "-q", "-f", "--", name)

    def test_a_clean_quoted_path_still_passes(self):
        self._stage("café/ok.md", "# fine\n")
        code, _ = self._main(["--staged", "--root", str(self.repo)])
        self.assertEqual(0, code)


class StagedPosedHeader(unittest.TestCase):
    """115/280 — an added line whose text begins `++ b/…` prints as `+++ b/…`,
    which `report.diff_header_path` accepts as a header. The old reader moved
    attribution to the posed (here ignored) path, hiding the marker after it,
    and dropped the posed line itself as "not an added line"."""

    MARKER = "<" * 7 + " HEAD"

    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        _git(self.repo, "init", "-q")
        (self.repo / ".conflictscanignore").write_text(
            "docs/ignored.md  # fixture: the path the posed header names\n")
        self._old_cwd = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, self._old_cwd)

    def _stage(self, name, text):
        p = self.repo / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        _git(self.repo, "add", "--", name)

    def _paths(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), \
                contextlib.redirect_stderr(io.StringIO()):
            code = cs.main(["--staged", "--root", str(self.repo), "--json"])
        return code, sorted(f["path"] for f in json.loads(buf.getvalue())["findings"])

    def test_a_posed_ignored_header_does_not_hide_the_marker_after_it(self):
        self._stage("posed.md", f"ok\n++ b/docs/ignored.md\n{self.MARKER}\n")
        self.assertEqual(
            {"posed.md": [(1, "ok"), (2, "++ b/docs/ignored.md"),
                          (3, self.MARKER)]},
            cs.staged_added_lines())
        self.assertEqual((1, ["posed.md"]), self._paths())

    def test_a_posed_quoted_header_does_not_hide_it_either(self):
        self._stage("posed.md", f'++ "b/docs/ignored.md"\n{self.MARKER}\n')
        self.assertEqual((1, ["posed.md"]), self._paths())

    def test_a_posed_line_is_itself_kept(self):
        # A marker must open its line, so `++ <<<<<<<` is no finding; the
        # point is that the posed line is no longer dropped as a "header".
        self._stage("posed.md", f"++ {self.MARKER}\n")
        self.assertEqual({"posed.md": [(1, f"++ {self.MARKER}")]},
                         cs.staged_added_lines())

    def test_a_real_ignored_file_is_still_ignored(self):
        self._stage("docs/ignored.md", self.MARKER + "\n")
        self.assertEqual((0, []), self._paths())


class StagedRealLineNumbers(unittest.TestCase):
    """115/300 — a finding on the staged plane is reported at its line in the
    file, not at its position among the file's added lines. The old code
    joined the added lines and numbered the blob from 1, so a marker staged
    on line 5 of a file whose lines 1-4 were already committed was reported
    at line 1."""

    OPENER = "<" * 7 + " HEAD"
    CLOSER = ">" * 7 + " feature"

    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        _git(self.repo, "init", "-q")
        self._old_cwd = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, self._old_cwd)

    def _commit(self, name, lines):
        (self.repo / name).write_text("\n".join(lines) + "\n")
        _git(self.repo, "add", "--", name)
        _git(self.repo, "-c", "commit.gpgsign=false", "commit", "-q",
             "-m", "base")

    def _stage(self, name, lines):
        (self.repo / name).write_text("\n".join(lines) + "\n")
        _git(self.repo, "add", "--", name)

    def _found(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), \
                contextlib.redirect_stderr(io.StringIO()):
            code = cs.main(["--staged", "--root", str(self.repo), "--json"])
        return code, [(f["path"], f["line"], f["kind"])
                      for f in json.loads(buf.getvalue())["findings"]]

    def test_a_marker_below_unchanged_lines_reports_its_file_line(self):
        base = ["a", "b", "c", "d"]
        self._commit("c.md", base)
        self._stage("c.md", base + [self.OPENER])
        self.assertEqual({"c.md": [(5, self.OPENER)]},
                         cs.staged_added_lines())
        self.assertEqual((1, [("c.md", 5, "opener")]), self._found())

    def test_findings_in_a_second_hunk_report_their_file_lines(self):
        base = [f"l{i}" for i in range(1, 31)]
        self._commit("two.md", base)
        # The opener lands on new line 5; 20 unchanged lines later (more than
        # a hunk's context, so git cuts a second hunk) the closer lands on 26.
        new = base[:4] + [self.OPENER] + base[4:24] + [self.CLOSER] + base[24:]
        self._stage("two.md", new)
        self.assertEqual((1, [("two.md", 5, "opener"),
                              ("two.md", 26, "closer")]), self._found())

    def test_a_new_file_still_reports_from_line_one(self):
        self._stage("fresh.md", ["# title", self.OPENER])
        self.assertEqual((1, [("fresh.md", 2, "opener")]), self._found())


class StagedReaderPins(StagedRealLineNumbers):
    """160/800 and 160/830 — what the shared staged reader is pinned to, seen
    through this guard. Inherits the fixture helpers of the class above (and
    so also re-runs its three tests, which is harmless)."""

    def _tree(self, name):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), \
                contextlib.redirect_stderr(io.StringIO()):
            code = cs.main(["--root", str(self.repo), "--json", name])
        return code, [(f["path"], f["line"], f["kind"])
                      for f in json.loads(buf.getvalue())["findings"]]

    def test_a_typechange_to_a_file_holding_a_marker_blocks(self):
        # 160/800 SX3: a file that replaces a symlink was never in the diff.
        os.symlink("elsewhere", self.repo / "t.md")
        _git(self.repo, "add", "--", "t.md")
        _git(self.repo, "-c", "commit.gpgsign=false", "commit", "-q", "-m", "b")
        (self.repo / "t.md").unlink()
        self._stage("t.md", ["x", self.OPENER])
        self.assertEqual((1, [("t.md", 2, "opener")]), self._found())

    def test_a_marker_in_text_a_diff_attribute_hides_blocks(self):
        # 160/800 SX4: `-diff` staged with the file printed "Binary files
        # differ" and no line.
        self._stage(".gitattributes", ["*.cfg -diff"])
        self._stage("a.cfg", ["x", self.OPENER])
        self.assertEqual((1, [("a.cfg", 2, "opener")]), self._found())

    def test_a_blank_line_between_two_edits_is_not_a_refusal(self):
        # 160/800 SX1, through the guard: refused (exit 2) before the pins.
        self._commit("b.md", ["a", "", "b"])
        _git(self.repo, "config", "diff.suppressBlankEmpty", "true")
        _git(self.repo, "config", "diff.interHunkContext", "3")
        self._stage("b.md", ["A", "", "B", self.OPENER])
        self.assertEqual((1, [("b.md", 4, "opener")]), self._found())

    def test_a_line_separator_before_a_marker_agrees_on_both_planes(self):
        # 160/830 RN1: a form feed, VT, NEL, U+2028 or lone CR inside an added
        # line is not a line break to git. The marker after it is not at column
        # 0, so neither plane flags it. (`str.splitlines` made the old staged
        # plane flag it: the exit code moved 1 -> 0, towards the tree plane.)
        for sep in ("\x0c", "\x0b", "\x85", "\u2028", "\r"):
            with self.subTest(sep=repr(sep)):
                name = "sep%d.md" % ord(sep)
                (self.repo / name).write_bytes(
                    ("a" + sep + self.OPENER + "\n").encode())
                _git(self.repo, "add", "--", name)
                self.assertEqual((0, []), self._found())
                self.assertEqual((0, []), self._tree(name))


class BoundedMemory(unittest.TestCase):
    """020/380 — the same class of defect `020/370` fixed in `secretscan`,
    applied here: peak memory must be bounded by a constant that does not
    grow with the size of the input. Mike's ruling, verbatim: "it should not
    matter how much it scans it should no have this affect."

    Runs the real CLI as a SUBPROCESS via `memprobe.run_and_measure` and
    reads its peak RSS back from the kernel — `tracemalloc` only sees the
    Python heap, not the whole OS process (see `tools/memprobe.py`'s module
    docstring).

    Content is plain filler prose with no conflict-marker-shaped line
    anywhere, so both runs produce zero findings — the only thing that
    differs between a small and a large run is how many bytes there are to
    read."""

    CONFLICTSCAN = str(TOOLS_DIR / "conflictscan.py")
    SMALL_BYTES = 1 * 1024 * 1024
    LARGE_BYTES = 8 * 1024 * 1024
    # Grounded in the FIX's design, not fitted to a measurement
    # (`ground-numeric-limits`): the one piece of per-file state the
    # streaming reader ever buffers is a single window of one physical
    # line, capped at `LINE_WINDOW_BYTES + LINE_WINDOW_OVERLAP` (~4.06 MiB)
    # — see `conflictscan._iter_numbered_lines`. Both runs produce zero
    # findings, so growth between them should be close to zero. Allowing
    # 4x that window leaves generous headroom for interpreter/allocator
    # noise while staying far below what a whole-file-buffered
    # implementation shows for this size delta.
    GROWTH_BOUND_BYTES = 4 * (cs.LINE_WINDOW_BYTES + cs.LINE_WINDOW_OVERLAP)

    @staticmethod
    def _build(target_bytes: int, path: Path) -> None:
        with open(path, "w") as f:
            written = 0
            i = 0
            while written < target_bytes:
                line = f"this is filler line number {i} - no conflict marker here at all\n"
                f.write(line)
                written += len(line)
                i += 1

    def _peak_rss_for(self, size_bytes: int) -> int:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        self._build(size_bytes, tmp / "data.txt")
        result = memprobe.run_and_measure(
            [sys.executable, self.CONFLICTSCAN, "--root", str(tmp), str(tmp)],
            timeout=60, rss_limit_bytes=900 * 1024 * 1024)
        self.assertFalse(result.timed_out, "scan did not finish in time")
        self.assertFalse(result.killed_over_limit,
                         "scan exceeded the 900 MB safety limit")
        self.assertEqual(0, result.returncode,
                         "filler content must not itself flag anything")
        return result.peak_rss_bytes

    def test_peak_memory_does_not_scale_with_input_size(self):
        small_peak = self._peak_rss_for(self.SMALL_BYTES)
        large_peak = self._peak_rss_for(self.LARGE_BYTES)
        growth = large_peak - small_peak
        self.assertLess(
            growth, self.GROWTH_BOUND_BYTES,
            f"peak RSS grew {growth / 1e6:.1f} MB for a "
            f"{(self.LARGE_BYTES - self.SMALL_BYTES) / 1e6:.1f} MB larger input "
            f"(small={small_peak / 1e6:.1f} MB, large={large_peak / 1e6:.1f} MB) "
            "— memory is scaling with input size again (020/380).")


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
                for p in cs._walk_files(self.tmp)}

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


class ReaderLinear(unittest.TestCase):
    """110/140 — `_iter_numbered_lines` walks an offset instead of re-slicing
    the remaining buffer for every line. Two checks, neither timed (FW11):
    the new reader yields exactly what the old one did across chunk and
    window boundaries, and the characters it copies stay linear in the input.
    """

    @staticmethod
    def _old_reader(path):
        """The pre-110/140 loop, kept here as the oracle."""
        import codecs
        decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")
        lineno = 1
        pending = ""
        with open(path, "rb") as fh:
            first_chunk = True
            while True:
                chunk = fh.read(cs.READ_CHUNK_BYTES)
                if first_chunk:
                    first_chunk = False
                    if cs._looks_binary(chunk):
                        return
                if not chunk:
                    break
                pending += decoder.decode(chunk)
                while True:
                    nl = pending.find("\n")
                    if nl == -1:
                        break
                    yield lineno, pending[:nl], True
                    pending = pending[nl + 1:]
                    lineno += 1
                if len(pending) >= cs.LINE_WINDOW_BYTES:
                    yield lineno, pending, False
                    pending = pending[-cs.LINE_WINDOW_OVERLAP:]
            pending += decoder.decode(b"", final=True)
            if pending:
                yield lineno, pending, True

    def _write(self, data: bytes) -> Path:
        d = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d, True)
        p = d / "f.txt"
        p.write_bytes(data)
        return p

    def _small_windows(self, chunk=64):
        from unittest import mock
        for name, value in (("READ_CHUNK_BYTES", chunk),
                            ("LINE_WINDOW_BYTES", 300),
                            ("LINE_WINDOW_OVERLAP", 20)):
            patcher = mock.patch.object(cs, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_new_reader_matches_old_across_boundaries(self):
        self._small_windows()
        cases = {
            "short lines": b"".join(b"line %d\n" % i for i in range(400)),
            "blank and crlf": b"\n\n\r\nabc\r\n\n" * 40,
            "no trailing newline": b"a\nbb\nccc",
            "only newlines": b"\n" * 200,
            "multibyte on edges": ("h\u00e9llo w\u00f6rld \u00fc\n" * 120).encode(),
            "invalid utf8": (b"ok\n\xff\xfe bad\n" * 80),
            "overlong then short": b"x" * 1000 + b"\n" + b"tail\n" * 50,
            "short then overlong": b"head\n" * 50 + b"y" * 1000,
            "chunk-sized lines": (b"z" * 63 + b"\n") * 30,
            "window-sized line": b"w" * 299 + b"\n" + b"w" * 300 + b"\n",
            "empty": b"",
        }
        for name, data in cases.items():
            with self.subTest(name):
                p = self._write(data)
                self.assertEqual(list(cs._iter_numbered_lines(p)),
                                 list(self._old_reader(p)))

    def test_new_reader_matches_old_when_pending_meets_the_window(self):
        # 160/660 LN4: with a 64-byte chunk `pending` steps 256 -> 320 and
        # never equals the 300 window, so "at least" against "more than" went
        # untested. A 60-byte chunk lands on 300 exactly. Seeded random
        # inputs, a later NUL, a byte-order mark and lone CRs widen the rest.
        import random
        self._small_windows(chunk=60)
        rng = random.Random(660)
        cases = {
            "exact window": b"q" * 300 + b"\n" + b"r" * 600 + b"\n",
            "nul after the first chunk": b"a" * 100 + b"\x00b\n" * 30,
            "byte-order mark": "\ufeffbom line\n".encode() * 40,
            "lone cr": b"one\rtwo\rthree\n" * 40,
        }
        pieces = [b"a", b"\n", b"\r\n", b"\xc3\xa9", b"\x00", b"\xff", b" "]
        for i in range(25):
            cases["random %d" % i] = b"q" * 64 + b"".join(
                rng.choice(pieces) * rng.randint(1, 120)
                for _ in range(rng.randint(1, 60)))
        for name, data in cases.items():
            with self.subTest(name):
                p = self._write(data)
                self.assertEqual(list(cs._iter_numbered_lines(p)),
                                 list(self._old_reader(p)))

    def test_characters_copied_stay_linear_across_many_chunks(self):
        # 160/660 LN4: the linearity check below reads one file smaller than
        # one read chunk; this one crosses some 1,300 chunks.
        self._small_windows()
        data = b"0123456789abcdef\n" * 5000
        p = self._write(data)
        n, copied = self._copied(cs._iter_numbered_lines, p)
        self.assertEqual(n, 5000)
        self.assertLessEqual(copied, 3 * len(data))

    @staticmethod
    def _counting_decoder(counter, real_factory):

        class CountingStr(str):
            def __getitem__(self, key):
                out = str.__getitem__(self, key)
                if isinstance(key, slice):
                    counter[0] += len(out)
                    return CountingStr(out)
                return out

            def __add__(self, other):
                return CountingStr(str.__add__(self, other))

            def __radd__(self, other):
                return CountingStr(str.__add__(other, self))

        inner = real_factory("utf-8")(errors="replace")

        class Decoder:
            def decode(self, data, final=False):
                return CountingStr(inner.decode(data, final))
        return Decoder()

    def _copied(self, reader, path):
        import codecs as codecs_module
        from unittest import mock
        counter = [0]
        real = codecs_module.getincrementaldecoder
        with mock.patch.object(cs.codecs, "getincrementaldecoder",
                               lambda *a, **k: (lambda **kw: self._counting_decoder(counter, real))):
            n = sum(1 for _ in reader(path))
        return n, counter[0]

    def test_characters_copied_are_linear_in_the_input(self):
        # Many short lines per chunk is the shape that was quadratic. Count
        # the characters the reader slices instead of timing it.
        data = b"0123456789abcdef\n" * 20000          # 340 KB, 20k lines
        p = self._write(data)
        n, copied = self._copied(cs._iter_numbered_lines, p)
        self.assertEqual(n, 20000)
        self.assertLessEqual(copied, 3 * len(data),
                             f"reader sliced {copied} characters for "
                             f"{len(data)} of input: not linear (110/140)")
        # The oracle must fail the same bound, or the check proves nothing.
        _, old_copied = self._copied(self._old_reader, p)
        self.assertGreater(old_copied, 10 * len(data))


class StagedPositionalScope(unittest.TestCase):
    """115/360 — a staged positional is a repo-relative scope, and its
    spelling must not decide whether the scan runs. A bare `.` became the
    prefix `./`, matched no git path, emptied the set and printed clean over a
    planted finding. `.` now means no restriction, `./docs` means `docs`, and
    a path leaving the repo is refused. A scope that merely excludes every
    staged file is NOT refused: the hook plane passes the check's declared
    scope, and a commit touching only files outside it is a legitimate pass.
    Since 160/950 git decides what a positional names, so a spelling git does
    not know (a typo, the wrong case) is refused, never read as clean.
    """

    # Assembled so this file does not itself carry the shape it plants.
    BAD = "<<<<<<" + "< HEAD\nx\n=======\ny\n>>>>>>" + "> other"

    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        subprocess.run(["git", "-C", str(self.repo), "init", "-q"], check=True)

        old = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, old)
        for d in ("docs", "src", "src-extra", "caf\u00e9"):
            (self.repo / d).mkdir()
        (self.repo / "src" / "keep.txt").write_text("kept\n")
        # `src` is tracked with nothing staged under it; `src-extra` shares
        # its name prefix and holds the planted finding (160/950 QS4/QU1).
        self._git("add", "--", "src/keep.txt")
        self._git("commit", "-q", "-m", "seed")
        (self.repo / "docs" / "a.txt").write_text(self.BAD + "\n")
        (self.repo / "src-extra" / "b.txt").write_text(self.BAD + "\n")
        (self.repo / "caf\u00e9" / "c.txt").write_text(self.BAD + "\n")
        self._git("add", "--", "docs/a.txt", "src-extra/b.txt", "caf\u00e9/c.txt")

    def _git(self, *args):
        # Host-independent: a fixture commit must not inherit the host's
        # signing or identity config (160/950 QS9).
        subprocess.run(
            ["git", "-C", str(self.repo), "-c", "user.name=t",
             "-c", "user.email=t",
             "-c", "commit.gpgsign=false", *args],
            check=True, capture_output=True)

    def _main(self, *paths):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cs.main(["--staged", "--root", str(self.repo), *paths])
        return code, err.getvalue()

    def test_bare_dot_scans_the_staged_set(self):
        self.assertEqual(1, self._main(".")[0])
        self.assertEqual(1, self._main("./")[0])

    def test_dot_slash_prefix_means_the_same_path_without_it(self):
        self.assertEqual(1, self._main("./docs")[0])
        self.assertEqual(1, self._main("./docs/")[0])
        self.assertEqual(1, self._main("docs//")[0])
        self.assertEqual(1, self._main("docs")[0])

    def test_no_positional_still_scans(self):
        self.assertEqual(1, self._main()[0])

    def test_a_path_leaving_the_repo_is_refused(self):
        for p in ("..", "../x", "./../x", "docs/../../x"):
            with self.subTest(p=p):
                code, err = self._main(p)
                self.assertEqual(2, code, "an environment error, not a pass")
                self.assertIn("climb out of the repo", err)

    def test_prefix_boundary_is_a_directory_not_a_name_prefix(self):
        """`src` is the `src/` subtree, not every path starting `src`: the
        planted finding sits in `src-extra/` and a `src` scope must not reach
        it, while `src-extra` must (160/950 QS4)."""
        self.assertEqual(0, self._main("src")[0])
        self.assertEqual(1, self._main("src-extra")[0])
        self.assertEqual(1, self._main("src", "src-extra")[0])

    def test_an_exact_file_positional_is_that_file(self):
        """The file/directory distinction each guard copy must pin (QU1)."""
        self.assertEqual(1, self._main("docs/a.txt")[0])
        self.assertEqual(1, self._main("./docs/a.txt")[0])
        self.assertEqual(0, self._main("src/keep.txt")[0])

    def test_a_scope_with_nothing_staged_under_it_is_not_refused(self):
        """The hook plane's shape: a tracked directory this commit does not
        touch. Filtering to nothing here is scope, not spelling."""
        self.assertEqual(0, self._main("src")[0])
        self.assertEqual(0, self._main("./src")[0])

    def test_a_positional_git_does_not_know_is_refused(self):
        """160/950 QS1/QS2: a typo, a literal glob, an unexpanded `~`, or a
        spelling that differs from git's by CASE names no path git lists. It
        used to filter the set to nothing and exit 0 over a planted finding."""
        for p in ("no-such-dir", "docs/*", "~/docs", "Docs", "DOCS/a.txt",
                  "Docs/a.txt", "docs/A.txt"):
            with self.subTest(p=p):
                code, err = self._main(p)
                self.assertEqual(2, code, "an environment error, not a pass")
                self.assertIn("name nothing git knows", err)

    def test_one_unknown_positional_refuses_even_beside_a_known_one(self):
        code, err = self._main("docs", "Docs")
        self.assertEqual(2, code)
        self.assertIn("Docs", err)

    def test_a_unicode_variant_spelling_never_reads_clean(self):
        """160/950 QS1: the filesystem forgives a decomposed (NFD) spelling of
        the NFC directory git stores. Git resolves it (macOS precomposes) or
        the positional is refused; exit 0 over the planted finding is the bug."""
        nfd = unicodedata.normalize("NFD", "caf\u00e9")
        self.assertNotEqual(nfd, "caf\u00e9")
        for spelling in (nfd, nfd + "/c.txt"):
            with self.subTest(spelling=spelling):
                code, _err = self._main(spelling)
                self.assertIn(code, (1, 2))
        self.assertEqual(1, self._main("caf\u00e9")[0])

    def test_the_cwd_repo_must_be_the_root_repo(self):
        """160/950 QS3: the staged diff is the cwd repo's. A cwd in another
        repo with `--root` here read the wrong index and printed clean."""
        other = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, other, ignore_errors=True)
        subprocess.run(["git", "-C", str(other), "init", "-q"], check=True)
        os.chdir(other)
        for paths in ((), ("docs",)):
            with self.subTest(paths=paths):
                code, err = self._main(*paths)
                self.assertEqual(2, code, "an environment error, not a pass")
                self.assertIn("not the repo --root names", err)

    def test_a_subdirectory_cwd_reads_the_same_scope(self):
        """Positionals are repo-root-relative whatever the cwd (QS3)."""
        os.chdir(self.repo / "docs")
        self.assertEqual(1, self._main("docs")[0])
        self.assertEqual(1, self._main("docs/a.txt")[0])
        self.assertEqual(1, self._main(".")[0])
        code, err = self._main("a.txt")      # cwd-relative: not git's spelling
        self.assertEqual(2, code)
        self.assertIn("name nothing git knows", err)



class CoverageLine(unittest.TestCase):
    """115/130 - the tally is followed by a coverage line, and a run over
    nothing says so while still exiting 0."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _run(self, *extra):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = cs.main(["--root", str(self.tmp), *extra])
        return rc, out.getvalue()

    def test_clean_run_counts_files_and_lines(self):
        (self.tmp / "a.txt").write_text("one\ntwo\nthree\n")
        rc, out = self._run()
        self.assertEqual(0, rc)
        self.assertIn("  coverage: 1 file(s) opened \u00b7 3 line(s) read", out)
        self.assertNotIn("scanned nothing", out)

    def test_finding_run_still_reports_coverage(self):
        (self.tmp / "a.txt").write_text("x\n<<<<<<< HEAD\ny\n")
        rc, out = self._run()
        self.assertEqual(1, rc)
        self.assertIn("coverage: 1 file(s) opened \u00b7 3 line(s) read", out)

    def test_run_over_nothing_says_scanned_nothing_and_still_exits_0(self):
        rc, out = self._run()
        self.assertEqual(0, rc)
        self.assertIn("coverage: 0 file(s) opened \u00b7 0 line(s) read", out)
        self.assertIn("scanned nothing", out)

    def test_json_carries_the_same_coverage(self):
        (self.tmp / "a.txt").write_text("one\n")
        rc, out = self._run("--json")
        self.assertEqual({"files_opened": 1, "lines_read": 1,
                          "scanned_nothing": False},
                         json.loads(out)["coverage"])


class PrunedDirectoryCount(unittest.TestCase):
    """115/560 (the plain-tree class is 320/900): files the walk steps over
    under a skip-named directory are counted on the tally, in `--json` and as
    a coverage warning, never as a change of exit code. Git mode is the case
    that was silent: an untracked, not-ignored file under `.vscode/`."""

    CONFLICT = "<<<<<<< HEAD\nx\n=======\ny\n>>>>>>> other\n"

    def _tree(self, *subdirs, git=True):
        d = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, d, True)
        if git:
            subprocess.run(["git", "init", "-q"], cwd=d, check=True,
                           capture_output=True)
        for sub in subdirs:
            (d / sub).mkdir()
            (d / sub / "c.txt").write_text(self.CONFLICT)
        return d

    def _main(self, *argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
            rc = cs.main(list(argv))
        return rc, buf.getvalue()

    def test_git_mode_counts_an_untracked_file_under_a_skip_name(self):
        d = self._tree(".vscode", "ctl")
        rc, out = self._main("--root", str(d), str(d))
        self.assertEqual(rc, 1, out)
        self.assertIn(" · 1 file(s) under a pruned directory", out)
        self.assertIn("1 file(s) under a pruned directory were not read", out)
        self.assertIn("ctl/c.txt:", out)
        self.assertNotIn(".vscode/c.txt:", out)   # the scanned set is unchanged
        rc, out = self._main("--root", str(d), "--json", str(d))
        self.assertEqual(json.loads(out)["suppressed"]["files_under_pruned_directory"], 1)

    def test_plain_tree_counts_too(self):
        d = self._tree(".vscode", "ctl", git=False)
        rc, out = self._main("--root", str(d), str(d))
        self.assertIn(" · 1 file(s) under a pruned directory", out)

    def test_a_tracked_file_under_a_skip_name_is_read_not_counted(self):
        d = self._tree(".vscode")
        subprocess.run(["git", "add", ".vscode/c.txt"], cwd=d, check=True,
                       capture_output=True)
        rc, out = self._main("--root", str(d), str(d))
        self.assertEqual(rc, 1, out)
        self.assertIn(".vscode/c.txt:", out)
        self.assertIn(" · 0 file(s) under a pruned directory", out)
        self.assertNotIn("were not read", out)

    def test_the_warning_never_changes_the_exit_code(self):
        d = self._tree(".vscode")
        rc, out = self._main("--root", str(d), str(d))
        self.assertEqual(rc, 0, out)
        self.assertIn("1 file(s) under a pruned directory were not read", out)


class ConflictscanVerdict(ThreeStateVerdict, unittest.TestCase):
    """020/040: clean, all accepted and blocked are three states, two exit codes."""
    module = cs
    NAME = "conflictscan"
    CLEAN = {"a.md": "plain words\n"}
    EXCUSED = {"b.md": "<<<<<<< HEAD  <!-- conflictscan:allow: doc example -->\n"}
    LIVE = {"c.md": "<<<<<<< HEAD\n"}

    def test_an_ignored_file_makes_the_run_accepted(self):
        files = {"d.md": "<<<<<<< HEAD\n",
                 ".conflictscanignore": "# a reasoned exemption\nd.md\n"}
        rc, out = self.run_scan(files)
        self.assertEqual(0, rc)
        self.assertIn("1 file(s) by .conflictscanignore", out.splitlines()[0])


class StagedPathControls(unittest.TestCase):
    """160/760 QP9: a staged file name can carry terminal control bytes, and
    the human report printed it raw."""

    def test_the_path_is_printed_without_controls(self):
        f = cs.Finding("a\x1b[2Jb\x07.txt", 3, "opener", "<<<<<<< HEAD", "fix")
        out = cs.render_human([f], cs.Tally())
        self.assertNotIn("\x1b", out)
        self.assertNotIn("\x07", out)
        self.assertIn("a[2Jb.txt:3", out)


if __name__ == "__main__":
    unittest.main()
