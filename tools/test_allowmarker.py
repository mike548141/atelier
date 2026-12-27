"""Tests for the shared allow-marker grammar and ignore-file loader
(`tools/allowmarker.py`, `115/080` part 2).

Two jobs. (1) Pin the mechanism's parameters: each combination accepts what
it accepted before single-sourcing and rejects what it rejected. (2) Pin each
scanner's PARAMETERS — the point of the extraction is that a per-guard
difference is now a visible argument, so a test that every scanner still
compiles the exact pattern it carried before is the guard against the
2026-08-09 failure (a shared edit silently voiding live markers). A voided
marker reads exactly like an absent one, so only a pattern pin catches it.
"""

import contextlib
import datetime
import importlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import allowmarker as am  # noqa: E402

M = "demoscan:allow"

def quiet():
    """Run the body with allowmarker's "present but unparseable" notes muted
    and forgotten, so tests neither leak nor depend on each other's. The marker
    read takes no clock (the malformed-marker grace ended 2026-12-09 and was
    deleted), so nothing here pins one."""
    stack = contextlib.ExitStack()
    stack.enter_context(mock.patch.object(am, "_NOTED", set()))
    stack.enter_context(contextlib.redirect_stderr(io.StringIO()))
    return stack


class TestMarkerGrammar(unittest.TestCase):
    """The grammar under the strict read: a broken scoped marker exempts
    nothing. The malformed shapes themselves are `TestMalformedMarkers`."""

    def setUp(self):
        stack = quiet()
        stack.__enter__()
        self.addCleanup(stack.__exit__, None, None, None)

    def test_unscoped_same_line_named_reason(self):
        rx = am.marker_rx(M)
        self.assertTrue(am.present(rx, f"x <!-- {M}: because -->"))
        self.assertTrue(am.present(rx, f"{M}:\t\"quoted"))
        self.assertTrue(am.present(rx, f"{M}:_under"))
        for bad in (f"{M}", f"{M}:", f"{M}: ", f"<!-- {M}: -->", f"{M}:-->",
                    f"x{M}: why", f"other:allow: why",
                    f"{M.upper()}: why", f"{M}\n: why"):
            self.assertFalse(am.present(rx, bad), bad)

    def test_unscoped_form_reads_a_scope_as_the_reason(self):
        # With `scope=None` the text after the colon is simply the reason, so a
        # scoped spelling is accepted: `stampscan`, `blockscan`, `attribscan`,
        # `namescan` and `quotescan` read it so.
        self.assertTrue(am.present(am.marker_rx(M), f"{M}:rule: why"))

    def test_refuse_reads_no_scope_as_a_reason(self):
        # 115/230 item 2: a scoped spelling used to be the reason and exempt.
        rx = am.marker_rx(M, scope="refuse")
        with quiet():
            for bad in (f"{M}:rule: why", f"{M}:a,b: why", f"{M}:rule:",
                        f"x <!-- {M}:some-kind: why -->"):
                self.assertFalse(am.present(rx, bad), bad)
            for good in (f"{M}: why", f"{M}: rule: why", f"{M}:why", f"{M}:why not: x",
                         f"{M}:rule: no, then {M}: a real one"):
                self.assertTrue(am.present(rx, good), good)

    def test_conflictscan_and_wrapscan_refuse_a_scoped_marker_and_say_the_form(self):
        import conflictscan
        import wrapscan
        for mod in (conflictscan, wrapscan):
            name = mod.ALLOW_MARKER
            with self.subTest(marker=name), quiet():
                err = io.StringIO()
                with contextlib.redirect_stderr(err):
                    self.assertFalse(mod.parse_allow(f"{name}:foo: why"))
                self.assertIn(f"Spell it `{name}: <reason>`", err.getvalue())
                self.assertTrue(mod.parse_allow(f"{name}: why"))

    def test_scope_without_reason_exempts_nothing(self):
        # 115/230 item 1, endorsed: `m:allow:kind` with no reason used to back
        # off to the unscoped form, read `kind` as its reason and exempt EVERY
        # kind on the line. A marker with no reason exempts nothing, so it is
        # now a mention, noted as unparseable; no grace (none was in use).
        one = am.marker_rx(M, scope="one", group="kind")
        lst = am.marker_rx(M, scope="list", group="rule")
        for text in (f"{M}:relative-time", f"x <!-- {M}:relative-time -->",
                     f"{M}:relative-time.", f"{M}:relative-time \t",
                     f"{M}:relative-time\nreason on the next line",
                     f"{M}:a,b", f"{M}:a,b -->", f"{M}:a,"):
            with self.subTest(text=text):
                self.assertIsNone(am.scope_of(one, text))
                self.assertIsNone(am.scopes_of(lst, text))
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            am.scope_of(one, f"{M}:no-reason-here")
        self.assertIn("present but unparseable", err.getvalue())
        self.assertIn(f"{M}:no-reason-here", err.getvalue())

    def test_scope_without_reason_leaves_the_other_shapes_alone(self):
        # Not this shape, so read exactly as before: a well-formed scope, the
        # unscoped form, a glued word then a space and more words (a reason
        # written without its leading space), a glued word then a quote (a
        # marker quoted in source), and a later well-formed marker on the line.
        one = am.marker_rx(M, scope="one", group="kind")
        self.assertEqual("kind", am.scope_of(one, f"{M}:kind: why"))
        self.assertEqual("", am.scope_of(one, f"{M}: why"))
        self.assertEqual("", am.scope_of(one, f"{M}:kind why it is fine"))
        self.assertEqual("", am.scope_of(one, f'"{M}:kind"'))
        self.assertEqual("email", am.scope_of(
            one, f"{M}:ipv4. then <!-- {M}:email: real reason -->"))
        # An unscoped pattern has no scope to forget a reason for.
        unscoped = am.marker_rx(M)
        text = f"{M}:kind why"
        self.assertFalse(am.is_scope_without_reason(unscoped, text, unscoped.search(text)))

    def test_unscoped_same_line_does_not_cross_newline(self):
        rx = am.marker_rx(M)
        self.assertFalse(am.present(rx, f"{M}:\nreason on next line"))

    def test_any_space_separator_crosses_newline(self):
        # The one behavioural difference among the unscoped forms: `\s*`.
        rx = am.marker_rx(M, sep=am.SEP_ANY_SPACE, named_reason=False)
        self.assertTrue(am.present(rx, f"{M}:\nreason on next line"))
        self.assertTrue(am.present(rx, f"{M}: why"))
        self.assertFalse(am.present(rx, f"{M}:"))
        self.assertFalse(am.present(rx, f"{M}"))
        self.assertIsNone(rx.search(f"{M}: why").groupdict().get("reason"))

    def test_single_scope(self):
        rx = am.marker_rx(M, scope="one", group="kind")
        self.assertEqual(am.scope_of(rx, f"{M}: why"), "")
        self.assertEqual(am.scope_of(rx, f"{M}:relative-time: why"), "relative-time")
        self.assertEqual(am.scope_of(rx, f"{M}:x_Y-9: why"), "x_Y-9")
        # No reason -> a mention, not an exemption (the malformed read: a
        # scope, a colon, a blank reason).
        self.assertIsNone(am.scope_of(rx, f"{M}:relative-time: "))
        self.assertIsNone(am.scope_of(rx, f"{M}"))
        # A comma is not part of a single scope: the pattern backs off to the
        # unscoped form, which reads as malformed and exempts nothing (it once
        # exempted the whole line, under the grace).
        self.assertIsNone(am.scope_of(rx, f"{M}:a,b: why"))

    def test_scope_group_name_is_single_sourced(self):
        # AM8: the pattern remembers the group it was built with, so a reader
        # can neither ask for another (the old IndexError mid-scan) nor drift
        # from it. A stale group argument is ignored.
        rx = am.marker_rx(M, scope="one", group="rule")
        self.assertEqual(am.scope_of(rx, f"{M}:r1: why"), "r1")
        self.assertEqual(am.scope_of(rx, f"{M}:r1: why", "rule"), "r1")
        self.assertEqual(am.scope_of(rx, f"{M}:r1: why", "kind"), "r1")
        rx = am.marker_rx(M, scope="list", group="kind")
        self.assertEqual(am.scopes_of(rx, f"{M}:a,b: why"), frozenset({"a", "b"}))
        self.assertEqual(am.scopes_of(rx, f"{M}:a: why", "rule"), frozenset({"a"}))

    def test_list_scope(self):
        rx = am.marker_rx(M, scope="list", group="rule")
        self.assertEqual(am.scopes_of(rx, f"{M}: why"), frozenset())
        self.assertEqual(am.scopes_of(rx, f"{M}:a: why"), frozenset({"a"}))
        self.assertEqual(am.scopes_of(rx, f"{M}:a,b-c: why"), frozenset({"a", "b-c"}))
        # A trailing comma backs off to the unscoped form, which reads as
        # malformed and exempts nothing; a leading one is no reason either.
        self.assertIsNone(am.scopes_of(rx, f"{M}:a,: why"))
        self.assertIsNone(am.scopes_of(rx, f"{M}:,a: why"))
        self.assertIsNone(am.scopes_of(rx, f"{M}:,: "))

    def test_reason_first_character_class(self):
        rx = am.marker_rx(M)
        for ch in ("a", "Z", "0", "_", '"', "'", "“", "‘"):
            self.assertTrue(am.present(rx, f"{M}: {ch}x"), ch)
        for ch in ("-", "<", "(", "#", "."):
            self.assertFalse(am.present(rx, f"{M}: {ch}x"), ch)

    def test_unknown_scope_mode_is_refused(self):
        with self.assertRaises(ValueError):
            am.marker_rx(M, scope="several")


# scanner -> {attribute: (marker-attribute, kwargs)}. The single place the
# per-guard parameters are written down; each row pins the pattern the scanner
# compiled BEFORE the extraction, as a literal.
_REASON = r"[\w\"\'“‘]"
# Scanners that import allowmarker for its ignore-file loader alone.
# `signscan` reads its accepted-exception list (115/520) with
# `read_reasoned_lines` and has no allow-marker of its own; its list's
# grammar is pinned by test_signscan's accepted-list cases.
_LOADER_ONLY = {"publishscan", "signscan"}
# Reads another scanner's marker through that scanner's own pattern (`leakscan`,
# pinned below), so it has none of its own to pin (160/1340 PN6).
_READS_ANOTHERS = {"pdlistscan"}

_PIN = {
    "conflictscan": {"ALLOW_RX": r"\bconflictscan:allow(?!:[A-Za-z0-9_-]+(?:,[A-Za-z0-9_-]+)*:):[ \t]*(?P<reason>" + _REASON + ")"},
    # Scoped since 320/430: `:date-mismatch:` is the line-bound form.
    "indexscan": {"ALLOW_RX": r"\bindexscan:allow(?::(?P<kind>[A-Za-z0-9_-]+))?:[ \t]*(?P<reason>" + _REASON + ")"},
    "wrapscan": {"ALLOW_RX": r"\bwrapscan:allow(?!:[A-Za-z0-9_-]+(?:,[A-Za-z0-9_-]+)*:):[ \t]*(?P<reason>" + _REASON + ")"},
    "datescan": {
        "ALLOW_SCOPE_RX": r"\bdatescan:allow(?::(?P<kind>[A-Za-z0-9_-]+))?:[ \t]*(?P<reason>" + _REASON + ")"},
    "pathscan": {
        "ALLOW_SCOPE_RX": r"\bpathscan:allow(?::(?P<kind>[A-Za-z0-9_-]+))?:[ \t]*(?P<reason>" + _REASON + ")"},
    "stampscan": {"ALLOW_MARKER_RX": r"\bstampscan:allow:\s*" + _REASON},
    "leakscan": {"ALLOW_RX": r"\bleakscan:allow(?::(?P<rule>[A-Za-z0-9_-]+(?:,[A-Za-z0-9_-]+)*))?:[ \t]*(?P<reason>"
                             + _REASON + ")"},
    "secretscan": {"ALLOW_RX": r"\bsecretscan:allow(?::(?P<rule>[A-Za-z0-9_-]+))?:[ \t]*(?P<reason>" + _REASON + ")"},
    "spellscan": {"ALLOW_RX": r"\bspellscan:allow(?::(?P<rule>[A-Za-z0-9_-]+))?:[ \t]*(?P<reason>" + _REASON + ")"},
    "linkscan": {"ALLOW_RX": r"\blinkscan:allow(?::(?P<rule>[A-Za-z0-9_-]+))?:[ \t]*(?P<reason>" + _REASON + ")"},
    "licenscan": {"ALLOW_RX": r"\blicenscan:allow(?::(?P<kind>[A-Za-z0-9_-]+))?:[ \t]*(?P<reason>" + _REASON + ")"},
    "sizescan": {"ALLOW_RX": r"\bsizescan:allow(?::(?P<kind>[A-Za-z0-9_-]+))?:[ \t]*(?P<reason>" + _REASON + ")"},
    "pointerscan": {"ALLOW_RX": r"\bpointerscan:allow(?::(?P<kind>[A-Za-z0-9_-]+))?:[ \t]*(?P<reason>" + _REASON + ")"},
    "reviewscan": {"ALLOW_RX": r"\breviewscan:allow(?::(?P<kind>[A-Za-z0-9_-]+))?:[ \t]*(?P<reason>" + _REASON + ")"},
    # blockscan spelled its quote class `[\w\"'“‘]` (no backslash before the
    # apostrophe); the two are the same character set, pinned as the shared form.
    "blockscan": {"ALLOW_MARKER_RX": r"\bblockscan:allow:\s*" + _REASON},
    "attribscan": {"ALLOW_RX": r"\battribscan:allow:\s*" + _REASON},
    "namescan": {"ALLOW_RX": r"\bnamescan:allow:[ \t]*" + _REASON},
    "quotescan": {"ALLOW_RX": r"\bquotescan:allow:\s*" + _REASON},
}


class TestScannerParametersPinned(unittest.TestCase):
    def test_every_scanner_compiles_its_pre_extraction_pattern(self):
        for name, attrs in _PIN.items():
            mod = importlib.import_module(name)
            for attr, literal in attrs.items():
                with self.subTest(scanner=name, attr=attr):
                    self.assertEqual(getattr(mod, attr).pattern, literal)

    def test_pins_cover_every_scanner_that_imports_the_module(self):
        tools = Path(__file__).resolve().parent
        importers = {p.stem for p in tools.glob("*scan.py")
                     if not p.name.startswith("test_")
                     and "import allowmarker" in p.read_text(encoding="utf-8")}
        # `publishscan` imports the module for its ignore-file loader only: it
        # has no marker regex to pin (210/590), and its parameters are pinned
        # by `test_publishscan_passes_its_strict_parameters`.
        self.assertEqual(importers, set(_PIN) | _LOADER_ONLY | _READS_ANOTHERS)

    def test_publishscan_passes_its_strict_parameters(self):
        import publishscan
        self.assertIs(publishscan.BadIgnoreFile, am.StrictIgnoreFileError)
        self.assertIs(publishscan.CONTROL_CHARS_RE, am.C0_CONTROLS_RE)
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            f = root / ".publishscanignore"
            f.write_text("# above\nfoo.md\n", encoding="utf-8")        # stanza: refused
            with self.assertRaises(am.StrictIgnoreFileError):
                publishscan.load_ignores(root)
            f.write_text("a#b.md # r\n", encoding="utf-8")               # glued: refused
            with self.assertRaises(am.StrictIgnoreFileError):
                publishscan.load_ignores(root)
            f.write_text("\x1b[2Ja.md # r\n", encoding="utf-8")          # stripped
            self.assertEqual(publishscan.load_ignores(root), ["[2Ja.md"])
            f.unlink()
            f.mkdir()                                                    # a directory: no globs
            self.assertEqual(publishscan.load_ignores(root), [])
        self.assertFalse(publishscan._ignored("docs/a.md", ["docs/"]))   # no dir prefix
        self.assertFalse(publishscan._ignored(".env", [".ENV"]))         # case-sensitive

    def test_publishscan_matches_case_sensitively_where_fnmatch_folds(self):
        """160/1850 PF1: on a POSIX host `fnmatch` does not fold case, so the
        assertion above passes with or without `case_sensitive=True`. Folding
        case the way Windows does tells the two apart."""
        import publishscan
        from unittest import mock
        with mock.patch("os.path.normcase", str.lower):
            self.assertTrue(am.ignored(".env", [".ENV"]))       # folds here
            self.assertFalse(publishscan._ignored(".env", [".ENV"]))

    def test_same_line_reason_alone_does_not_refuse_a_glued_hash(self):
        """160/1850 PF5: the docstring says so, and this pins it."""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / ".x").write_text("a#b.md # r\n", encoding="utf-8")
            self.assertEqual(am.load_ignore_globs(root, ".x",
                                                  same_line_reason=True),
                             ["a"])
            with self.assertRaises(am.StrictIgnoreFileError):
                am.load_ignore_globs(root, ".x", same_line_reason=True,
                                     refuse_glued_hash=True)

    def test_file_only_follows_a_symlink_to_a_file(self):
        """160/1850 PF2: `file_only` means a regular file or a symlink to
        one, as its docstring now says."""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "real").write_text("a.md # r\n", encoding="utf-8")
            try:
                (root / ".x").symlink_to(root / "real")
            except (OSError, NotImplementedError):
                self.skipTest("no symlinks here")
            self.assertEqual(am.load_ignore_globs(
                root, ".x", same_line_reason=True, file_only=True), ["a.md"])

    def test_scoped_parsers_keep_their_result_types(self):
        with quiet():    # the unparseable cases below print a stderr note (110/010)
            self._scoped_parsers_keep_their_result_types()

    def _scoped_parsers_keep_their_result_types(self):
        import leakscan, conflictscan, wrapscan, datescan, secretscan  # noqa: E401
        self.assertEqual(leakscan.parse_allow("leakscan:allow:email,local-term: r"),
                         frozenset({"email", "local-term"}))
        self.assertEqual(leakscan.parse_allow("leakscan:allow: r"), frozenset())
        self.assertIsNone(leakscan.parse_allow("leakscan:allow:"))
        self.assertIs(conflictscan.parse_allow("conflictscan:allow: r"), True)
        self.assertIs(conflictscan.parse_allow("conflictscan:allow"), False)
        self.assertIs(wrapscan.parse_allow("wrapscan:allow: r"), True)
        self.assertEqual(datescan.parse_allow("datescan:allow:relative-time: r"), "relative-time")
        self.assertEqual(datescan.parse_allow("datescan:allow: r"), "")
        self.assertIsNone(datescan.parse_allow("datescan:allow"))
        self.assertEqual(secretscan.parse_allow("secretscan:allow:assigned: r"), "assigned")

    def test_ignore_wrappers_pass_their_own_filename(self):
        for name in ("conflictscan", "datescan", "indexscan", "leakscan", "licenscan", "linkscan", "pathscan",
                     "secretscan", "sizescan", "spellscan", "stampscan", "wrapscan"):
            mod = importlib.import_module(name)
            with self.subTest(scanner=name), tempfile.TemporaryDirectory() as td:
                root = Path(td)
                (root / f".{name}ignore").write_text("docs/x.md\n", encoding="utf-8")
                with self.assertRaises(am.IgnoreFileError) as cm:
                    mod.load_ignore_globs(root)
                self.assertEqual(cm.exception.filename, f".{name}ignore")
                self.assertIs(mod.IgnoreFileError, am.IgnoreFileError)


class TestIgnoreFile(unittest.TestCase):
    def load(self, text, name=".demoscanignore"):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / name).write_bytes(text.encode("utf-8"))  # no newline translation
            return am.load_ignore_globs(root, name)

    def test_absent_file_is_no_globs(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(am.load_ignore_globs(Path(td), ".demoscanignore"), [])

    def test_trailing_reason(self):
        self.assertEqual(self.load("a/b.md # why\n"), ["a/b.md"])

    def test_stanza_reason_covers_following_globs_until_blank(self):
        self.assertEqual(self.load("# why\na.md\nb.md\n"), ["a.md", "b.md"])
        with self.assertRaises(am.IgnoreFileError) as cm:
            self.load("# why\na.md\n\nb.md\n")
        self.assertEqual(cm.exception.entries, [(4, "b.md")])

    def test_bare_glob_is_a_config_error(self):
        with self.assertRaises(am.IgnoreFileError) as cm:
            self.load("a.md\n")
        self.assertEqual(cm.exception.entries, [(1, "a.md")])
        self.assertIn(".demoscanignore: 1 glob(s) with no stated reason", str(cm.exception))

    def test_empty_trailing_reason_is_unreasoned(self):
        with self.assertRaises(am.IgnoreFileError):
            self.load("a.md #\n")
        with self.assertRaises(am.IgnoreFileError):
            self.load("a.md #   \n")

    def test_hash_without_space_still_splits(self):
        # Unlike publishscan's stricter loader, this one splits on the first '#'.
        self.assertEqual(self.load("a.md#why\n"), ["a.md"])

    def test_comment_only_and_blank_lines_yield_nothing(self):
        self.assertEqual(self.load("# a\n\n   \n#\n # b\n"), [])

    def test_all_unreasoned_are_reported_together(self):
        with self.assertRaises(am.IgnoreFileError) as cm:
            self.load("a.md\n\nb.md\n")
        self.assertEqual(cm.exception.entries, [(1, "a.md"), (3, "b.md")])

    def test_crlf_lines(self):
        self.assertEqual(self.load("# why\r\na.md\r\n\r\nb.md # r\r\n"), ["a.md", "b.md"])

    def test_glob_that_is_only_a_hash_is_skipped(self):
        self.assertEqual(self.load("# x\n#\n"), [])

    def test_reasoned_lines_return_the_reason_text(self):
        # The grammar `.leakscanbinaries` (G3) reuses: same presence test,
        # and the reason text itself, trailing first, else the stanza's.
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "x"
            f.write_text("# brand\n#\n# assets\na.png\nb.png # own\n\nc.png\n#\nd.png\n",
                         encoding="utf-8")
            self.assertEqual(am.read_reasoned_lines(f),
                             [(4, "a.png", "brand assets"), (5, "b.png", "own"),
                              (7, "c.png", None), (9, "d.png", "")])
            self.assertEqual(am.read_reasoned_lines(Path(td) / "absent"), [])

    def test_a_glob_with_control_or_bidi_characters_is_not_echoed_raw(self):
        # 160/480 AM9: the error echoes the glob; through any scanner's `main`
        # the message passes report.broken, which drops C0/C1 controls and the
        # bidi override/isolate set (160/730 RT3). Pinned here for the loader.
        hostile = "docs/\u202egnp.md\x1b[2J"
        with tempfile.TemporaryDirectory() as td:
            Path(td, ".leakscanignore").write_text(hostile + "\n", encoding="utf-8")
            r = subprocess.run([sys.executable, "-I", str(Path(am.__file__).parent / "leakscan.py"),
                                "--root", td, td], capture_output=True, text=True)
        self.assertEqual(2, r.returncode, r.stdout + r.stderr)
        self.assertIn("no stated reason", r.stderr)
        for bad in ("\u202e", "\x1b"):
            self.assertNotIn(bad, r.stderr)

    # 210/590: publishscan's stricter reading, as parameters. Every default
    # stays what the other scanners read (the tests above pin that); each
    # strict parameter is pinned on its own so none can ride along with another.
    STRICT = dict(same_line_reason=True, refuse_glued_hash=True,
                  strip_controls=True, file_only=True)

    def strict(self, text, name=".demoscanignore", **kw):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / name).write_bytes(text.encode("utf-8"))
            return am.load_ignore_globs(root, name, **(kw or self.STRICT))

    def test_same_line_reason_refuses_a_stanza_reason(self):
        self.assertEqual(self.load("# why\na.md\n"), ["a.md"])      # default: binds
        with self.assertRaises(am.StrictIgnoreFileError) as cm:
            self.strict("# why\na.md\n")
        self.assertEqual(
            str(cm.exception),
            ".demoscanignore:2: 'a.md' has no trailing '# reason' — every "
            "exemption states its reason where a reviewer reads it")

    def test_same_line_reason_accepts_a_trailing_reason_and_skips_comments(self):
        self.assertEqual(self.strict("# note\n\na.md  # why\n   \nb/*.py # r\n"),
                         ["a.md", "b/*.py"])

    def test_same_line_reason_refuses_an_empty_reason_and_names_the_glob(self):
        for text in ("a.md #\n", "a.md #   \n"):
            with self.assertRaises(am.StrictIgnoreFileError) as cm:
                self.strict(text)
            self.assertEqual(
                str(cm.exception),
                ".demoscanignore:1: 'a.md' has no trailing '# reason' — every "
                "exemption states its reason where a reviewer reads it")

    def test_strict_stops_at_the_first_offending_line(self):
        with self.assertRaises(am.StrictIgnoreFileError) as cm:
            self.strict("ok.md # r\nfoo#bar.md # r\nbare.md\n")
        self.assertIn(":2:", str(cm.exception))   # not line 3, and not a tally

    def test_refuse_glued_hash_is_loud(self):
        self.assertEqual(self.load("a.md#why\n"), ["a.md"])         # default: splits
        with self.assertRaises(am.StrictIgnoreFileError) as cm:
            self.strict("foo#bar.md # deliberate\n")
        self.assertEqual(
            str(cm.exception),
            ".demoscanignore:1: put a space before '# reason' — a glob may not "
            "contain '#', and a '#' glued to the glob would silently exempt a "
            "different path than written")

    def test_refuse_glued_hash_alone_leaves_the_stanza_grammar(self):
        kw = dict(refuse_glued_hash=True)
        self.assertEqual(self.strict("# why\na.md\nb.md # r\n", **kw), ["a.md", "b.md"])
        with self.assertRaises(am.StrictIgnoreFileError):
            self.strict("# why\na.md#x\n", **kw)
        with self.assertRaises(am.IgnoreFileError):                 # bare: stanza error
            self.strict("a.md\n", **kw)

    def test_strip_controls_strips_before_the_glob_is_kept_or_echoed(self):
        self.assertEqual(self.strict("\x1b[2J\x1b[Ha.md # r\n"), ["[2J[Ha.md"])
        with self.assertRaises(am.StrictIgnoreFileError) as cm:
            self.strict("\x1b[2Ja.md\n")
        self.assertNotIn("\x1b", str(cm.exception))
        self.assertIn("'[2Ja.md'", str(cm.exception))
        # Default (off): the control byte rides along untouched.
        self.assertEqual(self.load("# why\n\x1ba.md\n"), ["\x1ba.md"])

    def test_strip_controls_splits_lines_before_stripping(self):
        # \x1c is a line break to str.splitlines: it breaks first, then goes.
        self.assertEqual(self.strict("a.md # r\x1cb.md # r\n"), ["a.md", "b.md"])

    def test_strip_controls_reaches_the_stanza_path_too(self):
        kw = dict(strip_controls=True)
        self.assertEqual(self.strict("# why\n\x07a.md\n", **kw), ["a.md"])

    def test_file_only_reads_a_directory_as_no_globs(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / ".demoscanignore").mkdir()
            self.assertEqual(am.load_ignore_globs(Path(td), ".demoscanignore",
                                                  file_only=True), [])
            with self.assertRaises(OSError):                         # default: the read fails
                am.load_ignore_globs(Path(td), ".demoscanignore")

    def test_strict_absent_file_is_no_globs(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(am.load_ignore_globs(Path(td), ".x", **self.STRICT), [])

    def test_ignored_case_sensitive_and_no_directory_prefix(self):
        self.assertTrue(am.ignored("docs/sub/a.md", ["docs/"]))       # defaults unchanged
        self.assertFalse(am.ignored("docs/sub/a.md", ["docs/"], directories=False))
        self.assertFalse(am.ignored("docs/sub/a.md", ["docs"], directories=False))
        self.assertTrue(am.ignored("docs/sub/a.md", ["docs/*"], directories=False))
        self.assertTrue(am.ignored(".ENV", [".ENV"], case_sensitive=True))
        self.assertFalse(am.ignored(".env", [".ENV"], case_sensitive=True))
        # The two parameters are independent.
        self.assertTrue(am.ignored("docs/a.md", ["docs/"], case_sensitive=True))
        self.assertTrue(am.ignored("a.md", ["a.md"], directories=False))

    def test_c0_controls_regex_is_c0_and_del_only(self):
        self.assertEqual(am.C0_CONTROLS_RE.sub("", "a\x00\x1f\x7fb\x80c\u202ed"),
                         "ab\x80c\u202ed")

    def test_ignored_matches_glob_or_directory_prefix(self):
        self.assertTrue(am.ignored("docs/a.md", ["docs/*.md"]))
        self.assertTrue(am.ignored("docs/sub/a.md", ["docs/"]))
        self.assertTrue(am.ignored("docs/sub/a.md", ["docs"]))
        self.assertFalse(am.ignored("other/a.md", ["docs/"]))
        self.assertFalse(am.ignored("a.md", []))

    def test_fnmatch_semantics_are_not_gitignores(self):
        # 160/480 AM6: the ignore files call themselves "gitignore-style"; they
        # are not. Pinned as the stated behaviour, so a change is deliberate.
        self.assertTrue(am.ignored("docs/sub/a.md", ["docs/*.md"]))   # * crosses /
        self.assertFalse(am.ignored("docs/a.md", ["/docs/a.md"]))     # leading / never matches
        self.assertFalse(am.ignored("a.md", ["!a.md"]))               # ! is a literal
        self.assertFalse(am.ignored("x.md", ["**/x.md"]))             # no top-level match
        self.assertTrue(am.ignored("docs/x.md", ["**/x.md"]))


class TestMalformedMarkers(unittest.TestCase):
    """160/480 AM2 (and LK1, the same finding): a scoped marker whose scope is
    broken used to back off to the unscoped form and exempt every rule on its
    line. Mike, 2026-11-09: "Strict, with a warning period". It exempts
    nothing now: the warning period ended 2026-12-09 and its code is deleted."""

    ONE = am.marker_rx(M, scope="one", group="kind")
    LIST = am.marker_rx(M, scope="list", group="rule")
    # Each is a scoped marker that failed to parse as one.
    BROKEN = (
        f"{M}:ipv4:",                      # scope, no reason
        f"{M}:ipv4: ",                     # scope, blank reason
        f"x <!-- {M}:ipv4: -->",           # scope, comment closer for a reason
        f"{M}:email, ipv4: why",           # a space inside the scope
        f"{M}:a,: why",                    # a trailing comma
        f"{M}:e.mail: why",                # a stray character in the scope
    )
    # Each is a marker that parses as intended and must never be flagged.
    FINE = (
        f"{M}:ipv4: why",
        f"{M}: why",
        f"{M}: why: more",                 # a colon inside the reason
        f"{M}: see ADR 0005: public",
        f"{M}:ipv4: why: more",
    )

    def test_a_broken_marker_exempts_nothing(self):
        for text in self.BROKEN:
            with self.subTest(text=text), quiet():
                self.assertIsNone(am.scope_of(self.ONE, text))
                self.assertIsNone(am.scopes_of(self.LIST, text))

    def test_a_well_formed_marker_is_never_flagged(self):
        for text in self.FINE:
            with self.subTest(text=text), quiet():
                err = io.StringIO()
                with contextlib.redirect_stderr(err):
                    self.assertIsNotNone(am.scope_of(self.ONE, text), text)
                    self.assertIsNotNone(am.scopes_of(self.LIST, text), text)
                self.assertEqual("", err.getvalue(), text)

    def test_scopes_are_read_as_written(self):
        with quiet():
            self.assertEqual("ipv4", am.scope_of(self.ONE, f"{M}:ipv4: why"))
            self.assertEqual(frozenset({"a", "b"}),
                             am.scopes_of(self.LIST, f"{M}:a,b: why"))
            self.assertEqual("", am.scope_of(self.ONE, f"{M}: why"))

    def test_a_comma_list_is_malformed_for_a_single_scope_scanner(self):
        with quiet():
            self.assertIsNone(am.scope_of(self.ONE, f"{M}:a,b: why"))
            self.assertEqual(frozenset({"a", "b"}),
                             am.scopes_of(self.LIST, f"{M}:a,b: why"))

    def test_a_later_well_formed_marker_still_counts(self):
        text = f"{M}:ipv4: <!-- {M}:email: real reason -->"
        with quiet():
            self.assertEqual("email", am.scope_of(self.ONE, text.replace(
                f"{M}:ipv4: <", f"{M}:ipv4:; <")))   # first is broken, second counts

    def test_an_unscoped_pattern_has_no_malformed_notion(self):
        # Such a pattern reads the text after the colon as the reason.
        rx = am.marker_rx(M)
        with quiet():
            self.assertTrue(am.present(rx, f"{M}:ipv4:"[:-1] + ": why"))
            self.assertTrue(am.present(rx, f"{M}:foo: why"))

    def test_a_bare_scope_word_with_no_second_colon_exempts_nothing(self):
        # Not the malformed shape (no second colon) but 115/230 item 1's: a
        # scope with no reason, which exempts nothing.
        with quiet():
            self.assertIsNone(am.scope_of(self.ONE, f"{M}:relative-time"))

    def test_the_marker_read_takes_no_clock(self):
        # The strict read is the same on every day: no date decides it, and
        # nothing a caller passes (a flag, an environment variable) can move it.
        boom = mock.Mock(side_effect=AssertionError("the marker read asked the clock"))
        with quiet(), mock.patch.object(am, "_utc_today", boom):
            for text in self.BROKEN:
                self.assertIsNone(am.scope_of(self.ONE, text), text)
                self.assertIsNone(am.scopes_of(self.LIST, text), text)
            self.assertEqual("ipv4", am.scope_of(self.ONE, f"{M}:ipv4: why"))
        boom.assert_not_called()


class TestUnparseableNote(unittest.TestCase):
    """110/010: a marker that parses as nothing reads like no marker, so a line
    that carries the marker word outside a code span but no allowance gets a
    one-line stderr note. A note only: no result and no exit status moves."""

    ONE = am.marker_rx(M, scope="one", group="kind")
    LIST = am.marker_rx(M, scope="list", group="rule")
    UNSCOPED = am.marker_rx(M)
    ANYSPACE = am.marker_rx(M, sep=am.SEP_ANY_SPACE, named_reason=False)

    def run_read(self, fn, rx, text):
        with quiet():
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                got = fn(rx, text)
            return got, err.getvalue(), am.unparseable_seen()

    def test_every_reader_notes_a_marker_with_no_reason(self):
        text = f"x = 1  # {M}"
        for fn, rx in ((am.scope_of, self.ONE), (am.scopes_of, self.LIST),
                       (am.present, self.UNSCOPED), (am.present, self.ANYSPACE)):
            with self.subTest(rx=rx.pattern):
                got, err, seen = self.run_read(fn, rx, text)
                self.assertFalse(got)
                self.assertIn("present but unparseable", err)
                self.assertEqual(1, err.count("\n"))
                self.assertEqual([M], seen)

    def test_the_note_shows_the_head_and_never_the_line(self):
        _, err, _ = self.run_read(am.scope_of, self.ONE,
                                  f"password = hunter2  # {M}:ipv4:")
        self.assertIn(f"`{M}:ipv4:`", err)
        self.assertNotIn("hunter2", err)

    def test_a_secret_glued_to_the_marker_is_not_echoed(self):
        # 160/1310 VH1: a token written where the scope goes was printed.
        for glued, shown in (
                (":ghx_Zq81LmN0pQ2rS4tU6vW8", ":...(24 not shown)"),
                ("://user:pass9@example.org/x", ":...(26 not shown)"),  # leakscan:allow:email: a fictional URL credential, example.org
                (":mypassphrasewithoutspaces", ":...(25 not shown)")):
            with self.subTest(glued=glued):
                _, err, seen = self.run_read(am.scope_of, self.ONE, M + glued)
                self.assertEqual([M + shown], seen)
                self.assertNotIn("Zq81", err)
                self.assertNotIn("pass9", err)

    def test_the_note_of_a_scopeless_marker_stops_at_its_colon(self):
        # 160/1410 NS8: `namescan:allow:<name>` echoed the name it hides
        for rx in (self.UNSCOPED, self.ANYSPACE):
            _, err, seen = self.run_read(am.present, rx, f"{M}:-hiddenname")
            self.assertIn(f"`{M}:`", err)
            self.assertNotIn("hiddenname", err)
            self.assertEqual([f"{M}:"], seen)

    def test_reason_of_reads_the_counted_marker_to_the_line_end(self):
        self.assertEqual("why not", am.reason_of(self.LIST, f"x {M}:a: why not\nnext"))
        self.assertEqual("why", am.reason_of(self.UNSCOPED, f"{M}: why"))
        self.assertIsNone(am.reason_of(self.LIST, f"`{M}: why`"))

    def test_a_good_marker_is_never_noted(self):
        for fn, rx, text in ((am.scope_of, self.ONE, f"{M}:ipv4: why"),
                             (am.scopes_of, self.LIST, f"{M}: why"),
                             (am.present, self.UNSCOPED, f"{M}: why"),
                             (am.present, self.ANYSPACE, f"{M}:\nwhy")):
            with self.subTest(text=text):
                got, err, seen = self.run_read(fn, rx, text)
                self.assertTrue(got is not None and got is not False)
                self.assertEqual(("", []), (err, seen))

    def test_a_line_without_the_word_is_silent(self):
        for fn, rx in ((am.scope_of, self.ONE), (am.present, self.UNSCOPED)):
            got, err, seen = self.run_read(fn, rx, "nothing to see")
            self.assertEqual(("", []), (err, seen))

    def test_a_mention_in_a_code_span_is_silent(self):
        for fn, rx in ((am.scope_of, self.ONE), (am.scopes_of, self.LIST),
                       (am.present, self.UNSCOPED)):
            _, err, seen = self.run_read(fn, rx, f"write `{M}: <reason>` to allow")
            self.assertEqual(("", []), (err, seen))

    def test_a_broken_scoped_marker_is_noted(self):
        # It allows nothing, which is exactly when the reader needs telling.
        got, err, seen = self.run_read(am.scope_of, self.ONE, f"{M}:ipv4:")
        self.assertIsNone(got)
        self.assertIn("present but unparseable", err)

    def test_the_note_is_printed_once_per_distinct_head(self):
        with quiet():
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                for _ in range(3):
                    am.scope_of(self.ONE, f"{M}")
                am.scope_of(self.ONE, f"{M}:")
            self.assertEqual(2, err.getvalue().count("present but unparseable"))
            self.assertEqual(sorted([M, f"{M}:"]), am.unparseable_seen())

    def test_the_head_is_bounded_and_printable(self):
        _, err, seen = self.run_read(am.scope_of, self.ONE,
                                     f"{M}:!\u202e" + "!" * 200)
        self.assertEqual(1, len(seen))
        self.assertLessEqual(len(seen[0]), len(M) + 40)
        self.assertTrue(seen[0].isascii())

    def test_a_code_string_naming_the_marker_is_not_an_attempt(self):
        for text in (f'if "{M}" in line:', f"x = '{M}'", f"({M})", f"{M}, then"):
            _, err, seen = self.run_read(am.scope_of, self.ONE, text)
            self.assertEqual(("", []), (err, seen), text)


class TestCodeSpans(unittest.TestCase):
    """160/480 AM3: a mention of the syntax inside an inline code span is not a
    marker. stampscan alone did this before; now every reader does."""

    ONE = am.marker_rx(M, scope="one", group="kind")
    LIST = am.marker_rx(M, scope="list", group="rule")
    UNSCOPED = am.marker_rx(M)
    ANYSPACE = am.marker_rx(M, sep=am.SEP_ANY_SPACE, named_reason=False)

    def test_blanking_keeps_length_and_leaves_plain_text(self):
        for text in ("no ticks", f"`{M}: why`", f"a `b` c ``d`e`` f", "x ` unmatched",
                     "line one\n`two`\nthree\n"):
            self.assertEqual(len(text), len(am.blank_code_spans(text)), text)
        self.assertEqual("no ticks", am.blank_code_spans("no ticks"))
        self.assertEqual("x ` unmatched", am.blank_code_spans("x ` unmatched"))
        self.assertEqual("a" + " " * 5 + "c", am.blank_code_spans("a `b` c"))
        self.assertEqual("a" + " " * 9 + "f", am.blank_code_spans("a ``d`e`` f"))

    def test_a_mention_in_a_code_span_exempts_nothing_in_every_reader(self):
        with quiet():
            text = f"the line `{M}:ipv4: because`"
            self.assertIsNone(am.scope_of(self.ONE, text))
            self.assertIsNone(am.scopes_of(self.LIST, text))
            self.assertFalse(am.present(self.UNSCOPED, text))
            self.assertFalse(am.present(self.ANYSPACE, text))

    def test_a_marker_outside_the_span_still_counts(self):
        with quiet():
            text = f"the line `code` <!-- {M}:ipv4: because -->"
            self.assertEqual("ipv4", am.scope_of(self.ONE, text))
            self.assertEqual(frozenset({"ipv4"}), am.scopes_of(self.LIST, text))
            self.assertTrue(am.present(self.UNSCOPED, text))

    def test_an_unmatched_backtick_hides_nothing(self):
        with quiet():
            self.assertEqual("", am.scope_of(self.ONE, f"it`s <!-- {M}: because -->"))

    def test_a_multiline_text_is_blanked_line_by_line(self):
        with quiet():
            self.assertFalse(am.present(self.ANYSPACE, f"`{M}: why`\nnext line"))
            self.assertTrue(am.present(self.ANYSPACE, f"`x`\n{M}:\nwhy"))
            # A line is the unit: a span that would cross a newline is not one.
            self.assertTrue(am.present(self.ANYSPACE, f"`{M}:\nwhy`"))


class TestUnknownScopeTally(unittest.TestCase):
    """160/480 AM10: a scope naming no rule is silently inert in the
    rule-matching scanners (the finding it was written for still reports), so
    the suppression tally counts it and a typo shows even on a clean run."""

    def test_the_helper(self):
        known = {"email", "Ipv4"}
        self.assertFalse(am.names_no_rule(None, known))
        self.assertFalse(am.names_no_rule("", known))
        self.assertFalse(am.names_no_rule(frozenset(), known))
        self.assertFalse(am.names_no_rule("email", known))
        self.assertFalse(am.names_no_rule("IPV4", known))
        self.assertTrue(am.names_no_rule("emial", known))
        self.assertTrue(am.names_no_rule(frozenset({"email", "emial"}), known))

    def test_each_rule_matching_scanner_counts_a_typo_and_not_a_real_scope(self):
        import datescan, leakscan, linkscan, secretscan, spellscan
        cases = (
            ("leakscan", lambda t, tally: leakscan.scan_text("t", t, [], frozenset(), tally),
             "x  # leakscan:allow:ipv44: typo", "x  # leakscan:allow:ipv4: real"),
            ("secretscan", lambda t, tally: secretscan.scan_text("t", t, frozenset(), tally),
             # `assigned`, the short spelling: before `320/840` this marker
             # was counted as real while it exempted nothing; since then it
             # exempts too, so the assertion holds by behaviour (160/1370 YB10)
             "x  # secretscan:allow:not-a-rule: typo", "x  # secretscan:allow:assigned: real"),
            ("spellscan", lambda t, tally: spellscan.scan_text("t", t, tally),
             "color <!-- spellscan:allow:colour: typo -->", "color <!-- spellscan:allow:color: real -->"),
            ("datescan", lambda t, tally: datescan.scan_text("t", t, tally),
             "today <!-- datescan:allow:relative-time: typo -->",
             "today <!-- datescan:allow:relative-time-word: real -->"),
        )
        for name, run, typo, real in cases:
            mod = importlib.import_module(name)
            with self.subTest(scanner=name):
                t = mod.Tally()
                run(typo, t)
                self.assertEqual(1, t.unknown_scope_markers)
                self.assertIn("1 marker(s) naming no rule", t.summary())
                t = mod.Tally()
                run(real, t)
                self.assertEqual(0, t.unknown_scope_markers)
                self.assertIn("0 marker(s) naming no rule", t.summary())
                t = mod.Tally()
                run("plain line", t)
                self.assertEqual(0, t.unknown_scope_markers)

    def test_linkscan_counts_a_typo(self):
        import linkscan
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "a.md").write_text(
                "[x](ghost.md) <!-- linkscan:allow:missing-fil: typo -->\n"
                "[y](ghost2.md) <!-- linkscan:allow:missing-file: real -->\n",
                encoding="utf-8")
            t = linkscan.Tally()
            linkscan.scan_paths([root], root, t)
        self.assertEqual(1, t.unknown_scope_markers)
        self.assertIn("1 marker(s) naming no rule", t.summary())

    def test_the_json_surface_carries_it(self):
        with tempfile.TemporaryDirectory() as td:
            Path(td, "a.md").write_text("color <!-- spellscan:allow:colour: typo -->\n",
                                        encoding="utf-8")
            r = subprocess.run([sys.executable, "-I", str(Path(am.__file__).parent / "spellscan.py"),
                                "--json", "--root", td, td], capture_output=True, text=True)
        import json
        self.assertEqual(1, json.loads(r.stdout)["suppressed"]["markers_naming_no_rule"], r.stderr)


class TestReviewBy(unittest.TestCase):
    """110/060 slice 1: a glob's attached comment may date the deferment with
    `review-by: YYYY-MM-DD`; lapsed is strictly before the UTC date given."""

    TODAY = "2026-11-17"

    def defs(self, text, today=TODAY):
        return am.ignore_deferments(text, today)

    def test_stanza_date_covers_every_glob_in_the_stanza(self):
        d = self.defs("# old drafts, fix them. review-by: 2026-01-01\na/\nb/\n\nc/  # why\n")
        self.assertEqual([(2, "a/", "2026-01-01"), (3, "b/", "2026-01-01"), (5, "c/", None)],
                         [(x.line, x.glob, x.review_by) for x in d])
        self.assertTrue(d[0].lapsed and d[1].lapsed)
        self.assertFalse(d[2].lapsed)

    def test_trailing_reason_can_carry_the_date(self):
        [d] = self.defs("docs/x.md  # draft, review-by: 2027-03-01\n")
        self.assertEqual("2027-03-01", d.review_by)
        self.assertFalse(d.lapsed)

    def test_lapsed_is_strictly_before_today(self):
        on, before = (self.defs(f"g  # review-by: {x}\n")[0]
                      for x in (self.TODAY, "2026-11-16"))
        self.assertFalse(on.lapsed)
        self.assertTrue(before.lapsed)

    def test_today_may_be_a_date_object(self):
        [d] = am.ignore_deferments("g  # review-by: 2026-11-16\n",
                                   datetime.date(2026, 11, 17))
        self.assertTrue(d.lapsed)

    def test_malformed_dates_are_reported_never_dropped(self):
        for bad in ("soon", "2026-13-01", "2026-02-30", "26-11-17", ""):
            with self.subTest(bad=bad):
                [d] = self.defs(f"# review-by: {bad}\ng\n")
                self.assertIsNone(d.review_by)
                self.assertFalse(d.lapsed)
                self.assertEqual((bad,), d.malformed)

    def test_two_different_dates_on_one_glob_are_malformed(self):
        [d] = self.defs("# review-by: 2027-01-01\ng  # review-by: 2027-02-01\n")
        self.assertIsNone(d.review_by)
        self.assertEqual(("2027-01-01", "2027-02-01"), d.malformed)

    def test_the_same_date_twice_is_one_date(self):
        [d] = self.defs("# review-by: 2027-01-01\ng  # review-by: 2027-01-01\n")
        self.assertEqual("2027-01-01", d.review_by)

    def test_trailing_punctuation_is_prose_not_the_date(self):
        [d] = self.defs("# revisit (review-by: 2027-01-01).\ng\n")
        self.assertEqual("2027-01-01", d.review_by)

    def test_a_word_merely_ending_in_review_by_is_not_the_token(self):
        [d] = self.defs("# pre-review-by: 2020-01-01 is not ours\ng\n")
        self.assertIsNone(d.review_by)
        self.assertEqual((), d.malformed)

    def test_no_comment_and_unrelated_reasons_have_no_date(self):
        d = self.defs("# a plain reason\ng\nh  # another\n")
        self.assertEqual([None, None], [x.review_by for x in d])
        self.assertEqual([(), ()], [x.malformed for x in d])

    def test_blank_line_ends_the_dated_stanza(self):
        d = self.defs("# review-by: 2020-01-01\ng\n\n# fresh reason\nh\n")
        self.assertEqual(["2020-01-01", None], [x.review_by for x in d])

    def test_absent_file_reads_as_none(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual([], am.read_ignore_deferments(Path(td), ".demoscanignore"))

    def test_file_reader_defaults_to_the_utc_clock(self):
        with tempfile.TemporaryDirectory() as td:
            Path(td, ".demoscanignore").write_text("g  # review-by: 2026-11-16\n")
            with mock.patch.object(am, "_utc_today", return_value=datetime.date(2026, 11, 16)):
                self.assertFalse(am.read_ignore_deferments(Path(td), ".demoscanignore")[0].lapsed)
            with mock.patch.object(am, "_utc_today", return_value=datetime.date(2026, 11, 17)):
                self.assertTrue(am.read_ignore_deferments(Path(td), ".demoscanignore")[0].lapsed)

    def test_report_lines_print_known_zeros(self):
        self.assertEqual(
            ["  deferments: 0 deferment(s) with review-by · 0 lapsed · 0 malformed"],
            am.deferment_lines(".demoscanignore", [], self.TODAY))

    def test_report_lines_flag_lapsed_and_malformed_in_amber(self):
        d = self.defs("# review-by: 2026-11-16\na\n\n# review-by: 2026-11-01\nb\n\n"
                      "# review-by: 2099-01-01\nc\n\n# review-by: soon\nd\n")
        lines = am.deferment_lines(".demoscanignore", d, self.TODAY)
        self.assertEqual("  deferments: 3 deferment(s) with review-by · 2 lapsed · 1 malformed",
                         lines[0])
        self.assertIn("🟡 .demoscanignore:2 'a' review-by 2026-11-16 LAPSED (1 day over)", lines[1])
        self.assertIn("'b' review-by 2026-11-01 LAPSED (16 days over)", lines[2])
        self.assertIn("🟡 .demoscanignore:11 'd' review-by unreadable: 'soon'", lines[3])
        self.assertEqual(4, len(lines))

    def test_an_echoed_glob_is_neutralised(self):
        d = self.defs("docs/\u202egnp.md\x1b[2J  # review-by: 2020-01-01\n")
        out = "\n".join(am.deferment_lines(".demoscanignore", d, self.TODAY))
        for bad in ("\u202e", "\x1b"):
            self.assertNotIn(bad, out)

    def test_json_surface_lists_only_dated_or_malformed_globs(self):
        d = self.defs("# review-by: 2020-01-01\na\n\n# why\nb\n\n# review-by: x\nc\n")
        self.assertEqual(
            [{"line": 2, "glob": "a", "review_by": "2020-01-01", "lapsed": True, "malformed": []},
             {"line": 8, "glob": "c", "review_by": None, "lapsed": False, "malformed": ["x"]}],
            am.deferments_dict(d))

    def test_the_glob_set_matches_the_loader(self):
        # One grammar: every glob the loader returns is a deferment, in order.
        text = "# r\na\nb  # r2\n\n# r3 review-by: 2027-01-01\nc\n"
        with tempfile.TemporaryDirectory() as td:
            Path(td, ".demoscanignore").write_text(text)
            self.assertEqual(am.load_ignore_globs(Path(td), ".demoscanignore"),
                             [x.glob for x in self.defs(text)])


class TestCensus(unittest.TestCase):
    def test_census_lists_malformed_markers_and_skips_good_ones_and_code(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "a.md").write_text(
                "ok <!-- leakscan:allow:ipv4: because -->\n"
                "bad <!-- leakscan:allow:ipv4: -->\n"
                "bad2 leakscan:allow:email, ipv4: why\n"
                "doc `leakscan:allow:ipv4:` in code\n"
                "plain leakscan:allow: reason\n"
                "list leakscan:allow:email,ipv4: ok\n"
                "one secretscan:allow:a,b: a list for a one-scope scanner\n",
                encoding="utf-8")
            rows = am.census(root)
            self.assertEqual([("a.md", 2, "leakscan:allow:ipv4:", False),
                              ("a.md", 3, "leakscan:allow:email, ipv4:", False),
                              ("a.md", 7, "secretscan:allow:a,b:", False)], rows)

    def test_a_quoted_marker_is_labelled_a_mention(self):
        """SML2, SML7 (160/1190): a fixture, or a code span that wraps."""
        m = "leakscan" + ":allow:ipv4:"
        for before, mention in (("bad ", False), ('x = "', True), ("x = '", True),
                                ("write it as `", True), ("it's a ", False),
                                ("the boys' ", True), ('"a" b ', False)):
            with self.subTest(before=before):
                self.assertEqual([(m, mention)], am.census_line(before + m))

    def test_a_file_its_scanner_ignores_is_counted_and_not_listed(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / ".leakscanignore").write_text("fix/  # test data\n", encoding="utf-8")
            (root / "fix").mkdir()
            (root / "fix" / "a.md").write_text(
                "x leakscan" + ":allow:ipv4:\ny linkscan" + ":allow:a,b:\n",
                encoding="utf-8")
            by_glob = []
            rows = am.census(root, None, by_glob)
            self.assertEqual([("fix/a.md", 2, "linkscan" + ":allow:a,b:", False)], rows)
            self.assertEqual(["fix/a.md"], by_glob)

    def test_the_printed_head_is_bounded_and_printable(self):
        """SML1 (160/1190): the head was printed raw, whatever was glued to it."""
        glued = "a\x1b[2J\u202eEVIL\x07" + "T" * 60
        with tempfile.TemporaryDirectory() as td:
            Path(td, "a.md").write_text(
                "x leakscan" + ":allow:" + glued + ": why\n", encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(0, am.main(["--census", "--root", td]))
        line = out.getvalue().splitlines()[0]
        self.assertTrue(line.isprintable(), repr(line))
        self.assertIn("leakscan" + ":allow:a?[2J?EVIL?T", line)
        self.assertNotIn("T" * 40, line)

    def test_the_cli_reports_and_exits_zero(self):
        with tempfile.TemporaryDirectory() as td:
            Path(td, "a.md").write_text("x leakscan:allow:ipv4:\n", encoding="utf-8")
            r = subprocess.run([sys.executable, "-I", str(Path(am.__file__)),
                                "--census", "--root", td],
                               capture_output=True, text=True)
            self.assertEqual(0, r.returncode, r.stderr)
            self.assertIn("a.md:1: leakscan:allow:ipv4:", r.stdout)
            self.assertIn("1 malformed scoped marker", r.stdout)


class TestCensusSaysWhatItDidNotRead(unittest.TestCase):
    """350/020 item 7: a file the census skips for its size is counted and
    named, and a census that skipped nothing says so."""

    BAD = "x leakscan" + ":allow:ipv4:\n"       # spelled in two parts: the file is scanned too

    def _tree(self, td, big_size):
        root = Path(td)
        (root / "small.md").write_text(self.BAD, encoding="utf-8")
        (root / "big.md").write_text(self.BAD + "y" * big_size + "\n", encoding="utf-8")
        return root

    def test_an_oversized_file_is_listed_not_silently_skipped(self):
        with tempfile.TemporaryDirectory() as td, \
                mock.patch.object(am, "CENSUS_MAX_BYTES", 100):
            root = self._tree(td, 500)
            skipped = []
            rows = am.census(root, skipped)
            self.assertEqual([("small.md", 1, "leakscan:allow:ipv4:", False)], rows)
            self.assertEqual([("big.md", "over 3 MB")], skipped)

    def test_the_cli_prints_the_count_and_the_name(self):
        with tempfile.TemporaryDirectory() as td, \
                mock.patch.object(am, "CENSUS_MAX_BYTES", 100):
            root = self._tree(td, 500)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(0, am.main(["--census", "--root", str(root)]))
            text = out.getvalue()
            self.assertIn("allowmarker: 1 file(s) not read", text)
            self.assertIn("big.md (over 3 MB)", text)
            self.assertIn("1 malformed scoped marker", text)

    def test_a_file_at_the_limit_is_read_and_a_run_that_skipped_nothing_says_zero(self):
        with tempfile.TemporaryDirectory() as td, \
                mock.patch.object(am, "CENSUS_MAX_BYTES", 100):
            root = Path(td)
            body = self.BAD + "y" * (100 - len(self.BAD) - 1) + "\n"
            self.assertEqual(100, len(body.encode()))
            (root / "edge.md").write_text(body, encoding="utf-8")
            skipped = []
            self.assertEqual([("edge.md", 1, "leakscan:allow:ipv4:", False)],
                             am.census(root, skipped))
            self.assertEqual([], skipped)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                am.main(["--census", "--root", str(root)])
            self.assertIn("allowmarker: 0 file(s) not read", out.getvalue())

    def test_the_old_one_argument_call_still_works(self):
        with tempfile.TemporaryDirectory() as td:
            Path(td, "a.md").write_text(self.BAD, encoding="utf-8")
            self.assertEqual(1, len(am.census(Path(td))))


class TestCovers(unittest.TestCase):
    """115/080's additive scope rule for the scanners that used to read a
    scope and ignore it (licenscan, sizescan, pointerscan)."""

    K = frozenset({"alpha", "beta"})

    def test_no_marker_covers_nothing(self):
        self.assertFalse(am.covers(None, "alpha", self.K))
        self.assertFalse(am.is_blanket(None, self.K))

    def test_the_unscoped_form_covers_every_kind(self):
        self.assertTrue(am.covers("", "alpha", self.K))
        self.assertTrue(am.covers("", "beta", self.K))
        self.assertTrue(am.is_blanket("", self.K))

    def test_a_named_kind_covers_only_itself(self):
        self.assertTrue(am.covers("alpha", "alpha", self.K))
        self.assertFalse(am.covers("alpha", "beta", self.K))
        self.assertFalse(am.is_blanket("alpha", self.K))

    def test_a_scope_naming_no_kind_still_covers_every_kind(self):
        # Existing, not endorsed: the 115/230 item-1 class (a reasoned marker
        # whose scope names no kind), still open on that item, kept so that no
        # live marker narrows until it is ruled.
        self.assertTrue(am.covers("gamma", "alpha", self.K))
        self.assertTrue(am.is_blanket("gamma", self.K))

    def test_the_scanners_using_it_declare_their_kinds(self):
        import licenscan
        import pointerscan
        import sizescan
        self.assertEqual(sizescan.FINDING_KINDS,
                         {"cold-content", "harvest-integrity", "size-advisory"})
        self.assertEqual(pointerscan.FINDING_KINDS, {"grammar", "cycle", "state"})
        self.assertEqual(licenscan.FINDING_KINDS,
                         {"no-license", "unknown-license", "mismatch", "incompatible",
                          "unknown-declaration", "expect-mismatch"})


if __name__ == "__main__":
    unittest.main()


class TestValueEntries(unittest.TestCase):
    """320/140: the vouched-value file's grammar. The reason and the date are
    read by the ignore file's own reader, so the two cannot disagree."""

    D = "ab" * 32

    def read(self, text):
        return am.value_entries(text, "2026-12-14")

    def test_a_whole_entry_from_either_reason_place(self):
        got, refused, _ = self.read(f"# why\n{self.D.upper()}  a b/*.json\n\n"
                                    f"{self.D} c/  # because\n")
        self.assertEqual([], refused)
        self.assertEqual([(2, self.D, "a b/*.json", "why"), (4, self.D, "c/", "because")],
                         [tuple(e) for e in got])

    def test_a_refusal_names_the_line_and_never_its_text(self):
        bad = ["zz" * 32 + "  p/*  # why", self.D[:40] + "  p/*  # why",
               self.D + "  # why", self.D + "  */**  # why", self.D + "  p/*"]
        got, refused, _ = self.read("\n".join(bad))
        self.assertEqual([], got)
        self.assertEqual([1, 2, 3, 4, 5], [n for n, _ in refused])
        for (_n, why), line in zip(refused, bad):
            self.assertNotIn(line.split()[0], why)

    def test_the_dates_are_the_ones_the_floor_line_counts(self):
        text = (f"{self.D}  p/*  # why, review-by: 2026-01-01\n"
                f"nope  p/*  # why, review-by: 2026-01-01\n"
                f"{self.D}  q/*  # why, review-by: soon\n")
        _, _, dated = self.read(text)
        self.assertEqual(
            am.deferment_summary(am.ignore_deferments(
                text, "2026-12-14"), "2026-12-14"),
            am.deferment_summary(dated, "2026-12-14"))
        self.assertEqual(["p/*", "(refused entry)", "q/*"], [d.glob for d in dated])


class TestLoadsByFilePath(unittest.TestCase):
    """Other repos load this module by file path, without registering it in
    `sys.modules` (a child's own hook does), so nothing in it may need that
    registration: a `dataclass` does, and broke every commit in such a child
    from 2026-11-17 to 2026-11-20 (`115/470`). Run in a fresh interpreter so
    this test's own import cannot mask the failure."""

    def test_loads_without_a_sys_modules_entry(self):
        path = Path(__file__).resolve().parent / "allowmarker.py"
        code = (
            "import importlib.util, sys\n"
            f"spec = importlib.util.spec_from_file_location('allowmarker', {str(path)!r})\n"
            "m = importlib.util.module_from_spec(spec)\n"
            "spec.loader.exec_module(m)\n"
            "assert 'allowmarker' not in sys.modules\n"
            "print(m.ignore_deferments('a/**  # review-by: 2026-01-01\\n', '2026-02-01')[0].lapsed)\n"
        )
        r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.strip(), "True")
