"""Stdlib-only tests for the `review-by` reader in the eleven ignore-file
scanners that adopted it after `wrapscan` (board `110/060`, slice 2).

`wrapscan` has its own class in `test_wrapscan.py`; this module runs the same
five checks over every other adopter, so a scanner that loses the wiring fails
by name:

  - the count line prints every run, known zeros included;
  - a lapsed date and an unreadable date each print a 🟡 line, a future date
    prints none;
  - warn-only: the exit status is exactly what it is with no dates at all,
    both on a clean tree and on a tree the scanner blocks;
  - `--json` carries `deferments`;
  - an unreasoned glob still refuses first (exit 2).

`LineMarkerAdopters` runs the line-marker form (part 4, a `review-by` in a
`<guard>:allow:` marker's reason) over the twelve scanners that read it, and
`NoIgnoreFileMarkerAdopters` does the same for the four scanners with no ignore
file that read a marker (`attribscan`, `blockscan`, `pointerscan`,
`reviewscan`; `quotescan` and `namescan` read a commit message and do not
adopt), and `MarkerReviewByReader` pins the shared reader (`skip_words`
included, for `indexscan`, whose marker reads an entry name before the reason).

Run: `python3 -m unittest discover -s tools -p test_ignore_deferments.py`.
"""

import contextlib
import datetime
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))

import allowmarker  # noqa: E402
import attribscan  # noqa: E402
import blockscan  # noqa: E402
import conflictscan  # noqa: E402
import datescan  # noqa: E402
import indexscan  # noqa: E402
import leakscan  # noqa: E402
import licenscan  # noqa: E402
import linkscan  # noqa: E402
import pathscan  # noqa: E402
import pointerscan  # noqa: E402
import reviewscan  # noqa: E402
import secretscan  # noqa: E402
import sizescan  # noqa: E402
import spellscan  # noqa: E402
import stampscan  # noqa: E402
import wrapscan  # noqa: E402

# The ignore file's lines. Line numbers matter: the assertions below name them.
#   2  lapsed (stanza above the glob)    4  future (trailing reason)
#   7  unreadable                        10 plain reason, no date
DATED = ("# drafts, fix them. review-by: 2020-01-01\ndocs/drafts/\n\n"
         "docs/later/  # review-by: 2999-12-31\n\n"
         "# review-by: soon\ndocs/bad/\n\n# plain reason\ndocs/plain/\n")
PLAIN = "# plain reason\ndocs/plain/\n"


def _write(root, rel, text):
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def _clean_docs(root):
    _write(root, "docs/ok.md", "A short, plain line.\n")


# Per scanner: the module, its ignore file, the argv for a run over `root`, a
# builder for a clean tree and one for a tree the scanner blocks on (None where
# the scanner is report-only by default and a block needs a flag, noted).
def _argv_root_flag(root, *extra):
    return ["--root", str(root), *extra]


def _dirty_conflict(root):
    _write(root, "docs/bad.md", "<<<<<<< HEAD\nx\n=======\ny\n>>>>>>> b\n")


def _dirty_date(root):
    _write(root, "docs/bad.md", "We did it yesterday.\n")


def _dirty_link(root):
    _write(root, "docs/bad.md", "See [x](missing.md).\n")


def _dirty_path(root):
    _write(root, "docs/bad.md", "See `docs/nope/missing.md`.\n")


def _dirty_spell(root):
    _write(root, "docs/bad.md", "The color of it.\n")


def _dirty_secret(root):
    # Built from pieces so this file's own text trips neither secret scanner.
    token = "ghp_" + "a1B2c3D4e5F6" + "g7H8i9J0k1L2" + "m3N4o5P6q7R8"
    _write(root, "a.txt", f'key = "{token}"\n')


def _dirty_leak(root):
    addr = "someone.real" + "@" + "gmail" + ".com"   # pieces: see above
    _write(root, "b.txt", f"contact: {addr}\n")


def _licence_tree(root):
    _write(root, "LICENSE", "MIT License\n\nPermission is hereby granted, "
                            "free of charge, to any person obtaining a copy\n")


def _dirty_licence(root):
    _licence_tree(root)
    _write(root, "x.py", "# SPDX-License-Identifier: GPL-3.0-only\n")  # licenscan:allow: test fixture, not a real header


def _dirty_index(root):
    _write(root, "docs/log/a.md", "x\n")
    _write(root, "docs/log/b.md", "x\n")
    _write(root, "docs/LOG.md", "# Log\n<!-- indexscan:maps dir=log match=*.md -->\n"
                                "- [a](log/a.md)\n")


def _dirty_size(root):
    _write(root, "docs/ROADMAP.md", "- [ ] open\n- [x] done one\n- [x] done two\n")


def _dirty_stamp(root):
    _write(root, "docs/PARENT.md", "<!-- floor:begin -->\n- one\n- two\n<!-- floor:end -->\n")
    _write(root, "docs/child.md",
           "<!-- stamp:begin source=docs/PARENT.md region=floor -->\n"
           "- one\n- changed\n<!-- stamp:end -->\n")


def _spec(name, mod, ignore, dirty, argv=None, clean=_clean_docs, check=False):
    return dict(name=name, mod=mod, ignore=ignore, dirty=dirty, clean=clean,
                argv=argv or (lambda root, extra=(): _argv_root_flag(root, *extra)),
                check=check)


def _argv_licence(root, extra=()):
    return [*extra, str(root)]


def _argv_size(root, extra=()):
    return ["--root", str(root), "--check", *extra]


def _argv_leak(root, extra=()):
    # An empty local-terms file: never read the machine's own list.
    terms = root.parent / (root.name + "-terms.txt")
    terms.write_text("", encoding="utf-8")
    return ["--root", str(root), "--terms", str(terms), *extra]


SPECS = [
    _spec("conflictscan", conflictscan, ".conflictscanignore", _dirty_conflict),
    _spec("datescan", datescan, ".datescanignore", _dirty_date),
    _spec("indexscan", indexscan, ".indexscanignore", _dirty_index),
    _spec("leakscan", leakscan, ".leakscanignore", _dirty_leak, argv=_argv_leak),
    _spec("licenscan", licenscan, ".licenscanignore", _dirty_licence,
          argv=_argv_licence, clean=_licence_tree),
    _spec("linkscan", linkscan, ".linkscanignore", _dirty_link),
    _spec("pathscan", pathscan, ".pathscanignore", _dirty_path),
    _spec("secretscan", secretscan, ".secretscanignore", _dirty_secret),
    _spec("sizescan", sizescan, ".sizescanignore", _dirty_size, argv=_argv_size),
    _spec("spellscan", spellscan, ".spellscanignore", _dirty_spell),
    _spec("stampscan", stampscan, ".stampscanignore", _dirty_stamp),
]


class Adopters(unittest.TestCase):
    """One tree per scan; every adopter through the same checks."""

    def _tree(self, spec, dirty=False):
        root = Path(tempfile.mkdtemp(prefix=f"{spec['name']}-reviewby-")).resolve()
        self.addCleanup(shutil.rmtree, root, True)
        self.addCleanup(lambda: (root.parent / (root.name + "-terms.txt")).unlink(
            missing_ok=True))
        spec["clean"](root)
        if dirty:
            spec["dirty"](root)
        return root

    def _run(self, spec, root, *extra):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = spec["mod"].main(spec["argv"](root, extra))
        return rc, out.getvalue()

    def test_summary_counts_dated_lapsed_and_malformed(self):
        for spec in SPECS:
            with self.subTest(spec["name"]):
                root = self._tree(spec)
                (root / spec["ignore"]).write_text(DATED, encoding="utf-8")
                rc, out = self._run(spec, root)
                self.assertEqual(0, rc, out)
                self.assertIn("  deferments: 2 deferment(s) with review-by · "
                              "1 lapsed · 1 malformed", out)
                self.assertIn(f"🟡 {spec['ignore']}:2 'docs/drafts/' review-by "
                              "2020-01-01 LAPSED", out)
                self.assertIn(f"🟡 {spec['ignore']}:7 'docs/bad/' review-by "
                              "unreadable: 'soon'", out)
                # The future date and the plain reason are quiet.
                self.assertNotIn("docs/later/", out)
                self.assertNotIn("docs/plain/", out)

    def test_a_future_date_alone_is_quiet(self):
        for spec in SPECS:
            with self.subTest(spec["name"]):
                root = self._tree(spec)
                (root / spec["ignore"]).write_text(
                    "docs/later/  # review-by: 2999-12-31\n", encoding="utf-8")
                rc, out = self._run(spec, root)
                self.assertEqual(0, rc, out)
                self.assertIn("  deferments: 1 deferment(s) with review-by · "
                              "0 lapsed · 0 malformed", out)
                self.assertNotIn("🟡 " + spec["ignore"], out)

    def test_no_ignore_file_prints_known_zeros(self):
        for spec in SPECS:
            with self.subTest(spec["name"]):
                root = self._tree(spec)
                rc, out = self._run(spec, root)
                self.assertEqual(0, rc, out)
                self.assertIn("  deferments: 0 deferment(s) with review-by · "
                              "0 lapsed · 0 malformed", out)

    def test_a_lapsed_date_never_changes_the_exit_status(self):
        for spec in SPECS:
            with self.subTest(spec["name"]):
                root = self._tree(spec, dirty=True)
                (root / spec["ignore"]).write_text(PLAIN, encoding="utf-8")
                rc_plain, out_plain = self._run(spec, root)
                self.assertEqual(1, rc_plain, out_plain)   # the fixture really blocks
                (root / spec["ignore"]).write_text(DATED, encoding="utf-8")
                rc_dated, out_dated = self._run(spec, root)
                self.assertEqual(rc_plain, rc_dated, out_dated)
                self.assertIn("1 lapsed · 1 malformed", out_dated)

    def test_json_carries_the_deferments(self):
        for spec in SPECS:
            with self.subTest(spec["name"]):
                root = self._tree(spec)
                (root / spec["ignore"]).write_text(DATED, encoding="utf-8")
                rc, out = self._run(spec, root, "--json")
                self.assertEqual(0, rc, out)
                got = json.loads(out)["deferments"]
                self.assertEqual([2, 4, 7], [d["line"] for d in got])
                self.assertEqual([True, False, False], [d["lapsed"] for d in got])
                self.assertEqual(["soon"], got[2]["malformed"])

    def test_json_without_an_ignore_file_is_an_empty_list(self):
        for spec in SPECS:
            with self.subTest(spec["name"]):
                root = self._tree(spec)
                rc, out = self._run(spec, root, "--json")
                self.assertEqual(0, rc, out)
                self.assertEqual([], json.loads(out)["deferments"])

    def test_an_unreasoned_glob_still_refuses_first(self):
        for spec in SPECS:
            with self.subTest(spec["name"]):
                root = self._tree(spec)
                (root / spec["ignore"]).write_text("docs/x/\n", encoding="utf-8")
                rc, out = self._run(spec, root)
                self.assertEqual(2, rc, out)


class LeakscanBinaries(unittest.TestCase):
    """leakscan reads `.leakscanbinaries` too: one count line over both files,
    each file's 🟡 lines naming their own file, and `file` in the JSON."""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="leakscan-binaries-")).resolve()
        self.addCleanup(shutil.rmtree, self.root, True)
        self.terms = self.root.parent / (self.root.name + "-terms.txt")
        self.terms.write_text("", encoding="utf-8")
        self.addCleanup(self.terms.unlink, missing_ok=True)
        _write(self.root, "docs/ok.md", "Plain.\n")
        _write(self.root, ".leakscanignore",
               "# gone soon. review-by: 2020-01-01\ndocs/old/\n")
        # Entries here are never matched (no such binary): the date reader
        # judges the comments, so a lapsed date is read from a real-shaped line.
        _write(self.root, ".leakscanbinaries",
               "# the logo, redraw it. review-by: 2020-02-02\n"
               + "ab" * 32 + "  assets/logo.png\n")

    def _run(self, *extra):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            rc = leakscan.main(["--root", str(self.root), "--terms", str(self.terms),
                                *extra])
        return rc, out.getvalue()

    def test_both_files_count_on_one_line(self):
        rc, out = self._run()
        self.assertIn("  deferments: 2 deferment(s) with review-by · 2 lapsed · "
                      "0 malformed", out)
        self.assertIn("🟡 .leakscanignore:2 'docs/old/' review-by 2020-01-01 LAPSED", out)
        self.assertIn("🟡 .leakscanbinaries:2 ", out)
        self.assertIn("review-by 2020-02-02 LAPSED", out)
        self.assertEqual(1, out.count("  deferments:"))

    def test_json_names_the_file_in_each_entry(self):
        rc, out = self._run("--json")
        got = json.loads(out)["deferments"]
        self.assertEqual([".leakscanignore", ".leakscanbinaries"],
                         [d["file"] for d in got])

    def test_a_lapsed_binary_date_does_not_change_the_exit_status(self):
        rc_dated, _ = self._run()
        (self.root / ".leakscanbinaries").write_text(
            "# the logo, redraw it.\n" + "ab" * 32 + "  assets/logo.png\n",
            encoding="utf-8")
        rc_plain, _ = self._run()
        self.assertEqual(rc_plain, rc_dated)


# ------------------------------------------------ line markers (part 4) --
#
# `review-by: YYYY-MM-DD` in a line marker's reason. Each fixture line carries a
# finding its scanner would block on, exempted by a marker whose reason is the
# argument. The marker word is joined from pieces (`name + ":allow"`) so this
# file's own lines carry no marker for the floor to read.

def _marker(name, reason, comment=True):
    m = name + ":allow: " + reason
    return f"<!-- {m} -->" if comment else m


def _marked_wrap(reason):
    return "docs/a.md", "x " * 70 + _marker("wrapscan", reason) + "\n"


def _marked_date(reason):
    return "docs/a.md", "We did it yesterday. " + _marker("datescan", reason) + "\n"


def _marked_link(reason):
    return "docs/a.md", "See [x](missing.md). " + _marker("linkscan", reason) + "\n"


def _marked_path(reason):
    return "docs/a.md", ("See `docs/nope/missing.md`. "
                         + _marker("pathscan", reason) + "\n")


def _marked_spell(reason):
    return "docs/a.md", "The color of it. " + _marker("spellscan", reason) + "\n"


def _marked_secret(reason):
    token = "ghp_" + "a1B2c3D4e5F6" + "g7H8i9J0k1L2" + "m3N4o5P6q7R8"
    return "c.txt", f'key = "{token}"  # ' + _marker("secretscan", reason, False) + "\n"


def _marked_leak(reason):
    addr = "someone.real" + "@" + "gmail" + ".com"
    return "c.txt", f"contact: {addr}  " + _marker("leakscan", reason, False) + "\n"


def _marked_conflict(reason):
    return "docs/a.md", "<<<<<<< HEAD " + _marker("conflictscan", reason, False) + "\n"


def _marked_licence(reason):
    # Pieces: the SPDX header is a fixture, not a header of this file.
    head = "# SPDX-License-" + "Identifier: GPL-3.0-only  # "
    return "y.py", head + _marker("licenscan", reason, False) + "\n"


def _marked_index(reason):
    # The marker is the file's first line; its entry is `y.md`, a file the
    # index does not list. A second file, so the dirty tree's own index stays.
    text = (_marker("indexscan", "y.md " + reason) + "\n"
            "<!-- indexscan:maps dir=m match=*.md -->\n- [x](m/x.md)\n")
    return "docs/MARKED.md", text, {"docs/m/x.md": "x\n", "docs/m/y.md": "y\n"}


def _marked_index_date(reason):
    # The line-bound form, `indexscan:allow:date-mismatch: <entry> <reason>`:
    # an index line dated before the file it links.
    mark = _marker("indexscan", "", False).replace("allow:", "allow:date-mismatch:")
    text = ("<!-- indexscan:maps dir=m match=*.md -->\n"
            "- [2026-07-01 · t](m/2026-07-14-1200-x.md) <!-- "
            + mark + "2026-07-14-1200-x.md " + reason + " -->\n")
    return "docs/MARKED.md", text, {"docs/m/2026-07-14-1200-x.md": "x\n"}


def _marked_size(reason):
    # An archive store with a live item, exempted by its header marker.
    return "docs/ROADMAP-DONE.md", (_marker("sizescan", reason) + "\n"
                                    "- [ ] still open\n")


_STAMP_PARENT = {
    "docs/PARENT.md": "<!-- floor:begin -->\n- one\n- two\n<!-- floor:end -->\n"}


def _marked_stamp(reason):
    # The marker trails the stamp:begin line, where the scanner allows it.
    text = ("<!-- stamp:begin source=docs/PARENT.md region=floor --> "
            + _marker("stampscan", reason) + "\n"
            "- one\n- changed\n<!-- stamp:end -->\n")
    return "docs/marked.md", text, _STAMP_PARENT


def _marked_stamp_inside(reason):
    # The marker on a line INSIDE the stamped block, line 3 of the file.
    text = ("<!-- stamp:begin source=docs/PARENT.md region=floor -->\n"
            "- one\n- changed " + _marker("stampscan", reason) + "\n"
            "<!-- stamp:end -->\n")
    return "docs/marked.md", text, _STAMP_PARENT


def _dirty_wrap(root):
    _write(root, "docs/bad.md", "y " * 70 + "\n")


MARKER_SPECS = [
    _spec("wrapscan", wrapscan, ".wrapscanignore", _dirty_wrap),
    _spec("datescan", datescan, ".datescanignore", _dirty_date),
    _spec("linkscan", linkscan, ".linkscanignore", _dirty_link),
    _spec("pathscan", pathscan, ".pathscanignore", _dirty_path),
    _spec("spellscan", spellscan, ".spellscanignore", _dirty_spell),
    _spec("secretscan", secretscan, ".secretscanignore", _dirty_secret),
    _spec("leakscan", leakscan, ".leakscanignore", _dirty_leak, argv=_argv_leak),
    _spec("conflictscan", conflictscan, ".conflictscanignore", _dirty_conflict),
    _spec("licenscan", licenscan, ".licenscanignore", _dirty_licence,
          argv=_argv_licence, clean=_licence_tree),
    _spec("indexscan", indexscan, ".indexscanignore", _dirty_index),
    _spec("sizescan", sizescan, ".sizescanignore", _dirty_size, argv=_argv_size),
    _spec("stampscan", stampscan, ".stampscanignore", _dirty_stamp),
]
_MARKED = {"wrapscan": _marked_wrap, "datescan": _marked_date,
           "linkscan": _marked_link, "pathscan": _marked_path,
           "spellscan": _marked_spell, "secretscan": _marked_secret,
           "leakscan": _marked_leak, "conflictscan": _marked_conflict,
           "licenscan": _marked_licence, "indexscan": _marked_index,
           "sizescan": _marked_size, "stampscan": _marked_stamp}


class LineMarkerAdopters(unittest.TestCase):
    """The twelve scanners that read `review-by` in a line marker's reason
    (110/060 part 4): reported on the same `deferments:` line and in the same
    `--json` field, warn-only, and never a change to what the marker exempts."""

    _tree = Adopters._tree
    _run = Adopters._run

    def _marked(self, spec, root, reason, builders=_MARKED):
        # A builder returns `(rel, text)` or `(rel, text, {extra rel: text})`:
        # the fixtures a scanner needs beside the marked file.
        rel, text, *extra = builders[spec["name"]](reason)
        for other, body in (extra[0] if extra else {}).items():
            _write(root, other, body)
        _write(root, rel, text)
        return rel

    def test_a_lapsed_marker_date_is_reported(self):
        for spec in MARKER_SPECS:
            with self.subTest(spec["name"]):
                root = self._tree(spec)
                rel = self._marked(spec, root, "kept for now, review-by: 2020-01-01")
                rc, out = self._run(spec, root)
                self.assertEqual(0, rc, out)
                self.assertIn("  deferments: 1 deferment(s) with review-by · "
                              "1 lapsed · 0 malformed", out)
                self.assertIn(f"🟡 {rel}:1 {spec['name']}:allow review-by "
                              "2020-01-01 LAPSED", out)

    def test_an_unreadable_marker_date_is_reported(self):
        for spec in MARKER_SPECS:
            with self.subTest(spec["name"]):
                root = self._tree(spec)
                rel = self._marked(spec, root, "kept for now, review-by: soon")
                rc, out = self._run(spec, root)
                self.assertEqual(0, rc, out)
                self.assertIn("0 lapsed · 1 malformed", out)
                self.assertIn(f"🟡 {rel}:1 {spec['name']}:allow review-by "
                              "unreadable: 'soon'", out)

    def test_a_future_or_absent_date_is_quiet(self):
        for spec in MARKER_SPECS:
            with self.subTest(spec["name"]):
                root = self._tree(spec)
                rel = self._marked(spec, root, "kept for now, review-by: 2999-12-31")
                rc, out = self._run(spec, root)
                self.assertIn("  deferments: 1 deferment(s) with review-by · "
                              "0 lapsed · 0 malformed", out)
                self.assertNotIn(f"🟡 {rel}", out)
                self._marked(spec, root, "kept for now")
                rc, out = self._run(spec, root)
                self.assertIn("  deferments: 0 deferment(s) with review-by · "
                              "0 lapsed · 0 malformed", out)

    def test_warn_only_and_the_exemption_is_unchanged(self):
        # The same tree with the marker's reason dated (lapsed, unreadable)
        # and undated: identical exit status and identical `suppressed:` line,
        # on a tree the scanner passes and on one it blocks.
        for spec in MARKER_SPECS:
            for dirty in (False, True):
                with self.subTest(spec["name"], dirty=dirty):
                    root = self._tree(spec, dirty=dirty)
                    runs = []
                    for reason in ("kept for now",
                                   "kept for now, review-by: 2020-01-01",
                                   "kept for now, review-by: soon"):
                        self._marked(spec, root, reason)
                        rc, out = self._run(spec, root)
                        supp = [ln for ln in out.splitlines()
                                if ln.startswith("  suppressed:")]
                        runs.append((rc, supp))
                    self.assertEqual(1 if dirty else 0, runs[0][0], runs)
                    self.assertEqual(runs[0], runs[1])
                    self.assertEqual(runs[0], runs[2])

    def test_json_carries_the_marker_deferment(self):
        for spec in MARKER_SPECS:
            with self.subTest(spec["name"]):
                root = self._tree(spec)
                rel = self._marked(spec, root, "kept for now, review-by: 2020-01-01")
                rc, out = self._run(spec, root, "--json")
                self.assertEqual(0, rc, out)
                self.assertEqual(
                    [{"file": rel, "line": 1, "marker": spec["name"] + ":allow",
                      "review_by": "2020-01-01", "lapsed": True, "malformed": []}],
                    json.loads(out)["deferments"])

    def test_glob_and_marker_deferments_share_one_count_line(self):
        for spec in MARKER_SPECS:
            with self.subTest(spec["name"]):
                root = self._tree(spec)
                self._marked(spec, root, "kept for now, review-by: 2020-01-01")
                (root / spec["ignore"]).write_text(DATED, encoding="utf-8")
                rc, out = self._run(spec, root)
                self.assertEqual(0, rc, out)
                self.assertEqual(1, out.count("  deferments:"))
                self.assertIn("  deferments: 3 deferment(s) with review-by · "
                              "2 lapsed · 1 malformed", out)


class NewLineMarkerSites(unittest.TestCase):
    """The marker sites the twelve-scanner loop above does not reach: the
    second `indexscan` form, a `stampscan` marker inside the block, and the
    `licenscan` marker that retires an unrecognised LICENSE."""

    _tree = Adopters._tree
    _run = Adopters._run
    _marked = LineMarkerAdopters._marked
    LAPSED = "kept for now, review-by: 2020-01-01"

    def _spec(self, name):
        return next(sp for sp in MARKER_SPECS if sp["name"] == name)

    def test_the_line_bound_index_marker_is_dated_too(self):
        spec = self._spec("indexscan")
        root = self._tree(spec)
        rel = self._marked(spec, root, self.LAPSED,
                           {"indexscan": _marked_index_date})
        rc, out = self._run(spec, root)
        self.assertEqual(0, rc, out)
        self.assertIn("1 by allow-marker", out)
        self.assertIn(f"🟡 {rel}:2 indexscan:allow review-by 2020-01-01 LAPSED", out)
        # An undated one exempts exactly the same, with no deferment.
        self._marked(spec, root, "kept for now", {"indexscan": _marked_index_date})
        rc2, out2 = self._run(spec, root)
        self.assertEqual(0, rc2, out2)
        self.assertIn("1 by allow-marker", out2)
        self.assertIn("deferments: 0 deferment(s)", out2)

    def test_the_index_entry_word_is_never_read_as_the_date(self):
        # The entry sits where the reason would start, so it is skipped: a
        # file literally named like a date token is an entry, not a deferment.
        into = []
        allowmarker.record_marker_deferment(
            into, indexscan.ALLOW_RX,
            "<!-- " + "index" + "scan:allow: " + "review-by:2020-01-01 why -->",
            "d/I.md", 1, "2026-01-01", skip_words=1)
        self.assertEqual([], into)
        allowmarker.record_marker_deferment(
            into, indexscan.ALLOW_RX,
            "<!-- " + "index" + "scan:allow: " + "f.md why review-by: 2020-01-01 -->",
            "d/I.md", 1, "2026-01-01", skip_words=1)
        self.assertEqual([("d/I.md", True)], [(d.path, d.lapsed) for d in into])

    def test_a_stampscan_marker_inside_the_block_is_dated(self):
        spec = self._spec("stampscan")
        root = self._tree(spec)
        rel = self._marked(spec, root, self.LAPSED,
                           {"stampscan": _marked_stamp_inside})
        rc, out = self._run(spec, root)
        self.assertEqual(0, rc, out)
        self.assertIn(f"🟡 {rel}:3 stampscan:allow review-by 2020-01-01 LAPSED", out)

    def test_a_stampscan_marker_on_a_floor_stamp_is_ignored_and_so_not_dated(self):
        # FV2: a marker inside a floor stamp skips nothing, so nothing is
        # honoured and nothing is reported.
        spec = self._spec("stampscan")
        root = self._tree(spec)
        _write(root, "docs/method/PROPAGATION.md",
               "<!-- floor:begin -->\n- one\n- two\n<!-- floor:end -->\n")
        _write(root, "docs/child.md",
               "<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor --> "
               + _marker("stampscan", self.LAPSED) + "\n- one\n- changed\n"
               "<!-- stamp:end -->\n")
        rc, out = self._run(spec, root)
        self.assertEqual(1, rc, out)            # the floor drift still blocks
        self.assertIn("deferments: 0 deferment(s)", out)

    def test_a_licenscan_marker_retiring_an_unrecognised_licence_is_dated(self):
        spec = self._spec("licenscan")
        root = self._tree(spec)
        _write(root, "LICENSE", "Acme internal terms, all rights reserved.\n"
               + _marker("licenscan", self.LAPSED, False) + "\n")
        rc, out = self._run(spec, root)
        self.assertEqual(0, rc, out)
        self.assertIn("🟡 LICENSE:2 licenscan:allow review-by 2020-01-01 LAPSED", out)


# ------------------------- the scanners with no ignore file (part 4, 2026-11-28) --
#
# `attribscan`, `blockscan`, `pointerscan` and `reviewscan` honour a line marker
# but have no ignore file, so a dated marker is their only deferment. They
# print the shared `deferments:` block only when a marker carries a date (a tree
# with none prints exactly what it always did) and always carry `deferments` in
# `--json`. `quotescan` and `namescan` read a marker from a commit message,
# which cannot be re-dated, and are not adopters. Each case below builds a tree
# in a temp dir, writes one marked file whose reason is the argument, and runs
# the scanner in process: `write(ctx, reason, dirty)` returns the marked file's
# repo-relative path and the marker's line, `run(ctx, *extra)` gives (rc, out).

def _git_in(root, *args):
    subprocess.run(["git", "-C", str(root), "-c", "user.name=t",
                    "-c", "user.email=tester", "-c", "commit.gpgsign=false",
                    *args], check=True, capture_output=True,
                   env={"GIT_CONFIG_GLOBAL": "/dev/null",
                        "GIT_CONFIG_SYSTEM": "/dev/null",
                        "PATH": "/usr/bin:/bin:/usr/local/bin:/opt/homebrew/bin",
                        "HOME": str(root)})


def _inproc(main, argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = main(argv)
    return rc, out.getvalue()


class _Case:
    name = ""
    word = ""           # the marker word the entry names

    def make(self, root):
        """Build the baseline tree under `root`."""

    def write(self, root, reason, dirty):
        raise NotImplementedError

    def run(self, root, *extra):
        raise NotImplementedError

    def blocked_rc(self):
        return 1


class _AttribCase(_Case):
    name, word = "attribscan", "attribscan:allow"

    def make(self, root):
        _write(root, "docs/seed.md", "A plain line.\n")
        _git_in(root, "init", "-q", "-b", "main")
        _git_in(root, "add", "-A")
        _git_in(root, "commit", "-q", "-m", "c")

    def write(self, root, reason, dirty):
        _write(root, "docs/a.md", "He ruled. " + _marker("attribscan", reason) + "\n")
        _write(root, "docs/bad.md", "He ruled.\n" if dirty else "A plain line.\n")
        _git_in(root, "add", "-A")
        return "docs/a.md", 1

    def run(self, root, *extra):
        # The hook plane, after the warning date, so an unmarked attribution
        # blocks; the tree plane only reports.
        after = attribscan.ATTRIBUTION_WARN_UNTIL + datetime.timedelta(days=1)
        here = os.getcwd()
        os.chdir(root)
        try:
            with unittest.mock.patch.object(attribscan, "_utc_today",
                                            return_value=after):
                return _inproc(attribscan.main,
                               ["--staged", "--root", str(root), *extra, "docs"])
        finally:
            os.chdir(here)


_BLOCK_MAP = {
    "region": {"path": "docs/method/PROPAGATION.md",
               "begin_marker": "floor:begin", "end_marker": "floor:end"},
    "template": {"path": "docs/build/templates/CLAUDE.md",
                 "begin_marker": "stamp:begin", "end_marker": "stamp:end"},
    "bullets": {
        "apex": {"anchor": "**The apex:**",
                 "sources": [{"path": "docs/method/APEX.md",
                              "heading": "## Honesty is absolute"}]},
        "beta": {"anchor": "**Beta:**",
                 "sources": [{"path": "docs/method/APEX.md",
                              "heading": "## Adaptation is continuous"}]}}}


class _BlockCase(_Case):
    name, word = "blockscan", "blockscan:allow"
    # Where the marker goes: the changed section, the changed subsection
    # beneath it, or the region's bullet (moved alone, so the template's copy
    # did not move and only the marker keeps the finding away).
    where = "section"

    def _apex(self, body="Original honesty text.", detail="Old detail.",
              other="Other text."):
        return ("# Apex\n\n## Honesty is absolute\n\n" + body + "\n\n"
                "### Detail\n\n" + detail + "\n\n"
                "## Adaptation is continuous\n\n" + other + "\n")

    def _region(self, apex="Original block wording."):
        return ("# Propagation\n\n<!-- floor:begin -->\n## Doctrine\n\n"
                f"- **The apex:** {apex}\n- **Beta:** beta text.\n"
                "<!-- floor:end -->\n")

    def make(self, root):
        _write(root, "tools/blockscan_map.json", json.dumps(_BLOCK_MAP))
        _write(root, "docs/method/APEX.md", self._apex())
        _write(root, "docs/method/PROPAGATION.md", self._region())
        _write(root, "docs/build/templates/CLAUDE.md",
               "<!-- stamp:begin source=docs/method/PROPAGATION.md "
               "region=floor -->\n## Doctrine\n\n"
               "- **The apex:** Original block wording.\n- **Beta:** beta text.\n"
               "<!-- stamp:end -->\n")
        _git_in(root, "init", "-q", "-b", "main")
        _git_in(root, "add", "-A")
        _git_in(root, "commit", "-q", "-m", "c")

    def write(self, root, reason, dirty):
        mark = _marker("blockscan", reason)
        other = "Changed other text." if dirty else "Other text."
        if self.where == "section":
            _write(root, "docs/method/APEX.md", self._apex(
                body="Reworded honesty text. " + mark, other=other))
            rel, line = "docs/method/APEX.md", 5
        elif self.where == "subsection":
            _write(root, "docs/method/APEX.md", self._apex(
                detail="New detail. " + mark, other=other))
            rel, line = "docs/method/APEX.md", 9
        else:
            _write(root, "docs/method/APEX.md", self._apex(
                body="Reworded honesty text.", other=other))
            _write(root, "docs/method/PROPAGATION.md",
                   self._region("Updated block wording. " + mark))
            rel, line = "docs/method/PROPAGATION.md", 6
        _git_in(root, "add", "-A")
        return rel, line

    def run(self, root, *extra):
        return _inproc(blockscan.main, ["--staged", "--root", str(root), *extra])


class _BlockSubsectionCase(_BlockCase):
    where = "subsection"


class _BlockBulletCase(_BlockCase):
    where = "bullet"


class _PointerCase(_Case):
    name, word = "pointerscan", "pointerscan:allow"
    first_line = False      # True: the marker is the file's first line

    def make(self, root):
        pass

    def write(self, root, reason, dirty):
        item = (f"- {pointerscan.QUEUED} **Review queued.** Is that right?")
        rel = "docs/roadmap/450-x/010-q.md"
        mark = _marker("pointerscan", reason)
        if self.first_line:
            _write(root, rel, mark + "\n# Items\n\n" + item + "\n")
            line = 1
        else:
            _write(root, rel, "# Items\n\n" + item + " " + mark + "\n")
            line = 3
        # A second file whose item carries no marker: the findings branch.
        _write(root, "docs/roadmap/450-x/020-bad.md",
               "# Items\n\n" + item + "\n" if dirty else "# Items\n")
        return rel, line

    def run(self, root, *extra):
        # `--block` outside a git work tree: the bar gate cannot run, which
        # is exit 2 whatever the marker says (a status a date must not move).
        return _inproc(pointerscan.main,
                       ["--root", str(root), "--block", *extra, "docs"])

    def blocked_rc(self):
        return 2

    def clean_rc(self):
        return 2


class _PointerFirstLineCase(_PointerCase):
    first_line = True


class _ReviewCase(_Case):
    name, word = "reviewscan", "reviewscan:allow"
    brief = False

    def make(self, root):
        _write(root, "docs/decisions/2026-07-22-1200-ok.md",
               "# ok\n**Review**: not warranted — test\n")

    def write(self, root, reason, dirty):
        mark = _marker("reviewscan", reason)
        if self.brief:
            mark = mark.replace("allow:", "allow:deferral:")
            rel = "docs/reviews/x-brief.md"
            _write(root, rel, "# Brief\n\n## Deferred questions\n\nlater\n" + mark + "\n")
            line = 6
        else:
            rel = "docs/decisions/2026-07-22-1200-a.md"
            _write(root, rel, "# t\n" + mark + "\n")
            line = 2
        if dirty:
            _write(root, "docs/decisions/2026-07-22-1200-bad.md", "# no line\n")
        return rel, line

    def run(self, root, *extra):
        return _inproc(reviewscan.main, ["--root", str(root), *extra, str(root)])


class _ReviewBriefCase(_ReviewCase):
    brief = True


NO_IGNORE_CASES = [_AttribCase(), _BlockCase(), _BlockSubsectionCase(),
                   _BlockBulletCase(), _PointerCase(), _PointerFirstLineCase(),
                   _ReviewCase(), _ReviewBriefCase()]


def _deferment_free(out):
    """`out` without the shared block: the lines the scanner always printed."""
    return [ln for ln in out.splitlines()
            if not ln.startswith("  deferments:") and not ln.startswith("    \U0001F7E1")]


class NoIgnoreFileMarkerAdopters(unittest.TestCase):
    """The four no-ignore-file scanners that read `review-by` in a line
    marker's reason (110/060 part 4, 2026-11-28). Warn-only and additive."""

    LAPSED = "kept for now, review-by: 2020-01-01"

    def _tree(self, case, dirty=False):
        root = Path(tempfile.mkdtemp(prefix=f"{case.name}-reviewby-")).resolve()
        self.addCleanup(shutil.rmtree, root, True)
        case.make(root)
        return root

    def _cases(self):
        for case in NO_IGNORE_CASES:
            yield type(case).__name__, case

    def test_a_lapsed_marker_date_is_reported(self):
        for label, case in self._cases():
            with self.subTest(label):
                root = self._tree(case)
                rel, line = case.write(root, self.LAPSED, False)
                rc, out = case.run(root)
                self.assertIn("  deferments: 1 deferment(s) with review-by · "
                              "1 lapsed · 0 malformed", out)
                self.assertIn(f"\U0001F7E1 {rel}:{line} {case.word} review-by "
                              "2020-01-01 LAPSED", out)
                self.assertEqual(1, out.count("  deferments:"), out)

    def test_an_unreadable_marker_date_is_reported(self):
        for label, case in self._cases():
            with self.subTest(label):
                root = self._tree(case)
                rel, line = case.write(root, "kept for now, review-by: soon", False)
                rc, out = case.run(root)
                self.assertIn("0 lapsed · 1 malformed", out)
                self.assertIn(f"\U0001F7E1 {rel}:{line} {case.word} review-by "
                              "unreadable: 'soon'", out)

    def test_a_future_date_is_counted_quietly_and_an_undated_marker_is_silent(self):
        for label, case in self._cases():
            with self.subTest(label):
                root = self._tree(case)
                rel, line = case.write(root, "kept for now, review-by: 2999-12-31", False)
                rc, out = case.run(root)
                self.assertIn("  deferments: 1 deferment(s) with review-by · "
                              "0 lapsed · 0 malformed", out)
                self.assertNotIn(f"\U0001F7E1 {rel}", out)
                # No date at all: no block, and nothing else changes either.
                case.write(root, "kept for now", False)
                rc2, out2 = case.run(root)
                self.assertNotIn("deferments:", out2)
                self.assertEqual(rc, rc2)

    def test_warn_only_and_every_pre_existing_line_is_unchanged(self):
        # The same tree with the reason dated (lapsed, unreadable, future) and
        # undated: the same exit status and, once the shared block is set
        # aside, the very same output, on a tree that passes and on one the
        # scanner blocks (or cannot run, for `pointerscan --block`).
        for label, case in self._cases():
            for dirty in (False, True):
                with self.subTest(label, dirty=dirty):
                    root = self._tree(case)
                    runs = []
                    for reason in ("kept for now",
                                   "kept for now, review-by: 2020-01-01",
                                   "kept for now, review-by: soon",
                                   "kept for now, review-by: 2999-12-31"):
                        case.write(root, reason, dirty)
                        rc, out = case.run(root)
                        runs.append((rc, _deferment_free(out)))
                    for r in runs[1:]:
                        self.assertEqual(runs[0], r)
                    if dirty:
                        self.assertEqual(case.blocked_rc(), runs[0][0], runs)

    def test_json_carries_the_marker_deferment(self):
        for label, case in self._cases():
            with self.subTest(label):
                root = self._tree(case)
                rel, line = case.write(root, self.LAPSED, False)
                rc, out = case.run(root, "--json")
                self.assertEqual(
                    [{"file": rel, "line": line, "marker": case.word,
                      "review_by": "2020-01-01", "lapsed": True, "malformed": []}],
                    json.loads(out)["deferments"])

    def test_json_without_a_dated_marker_is_an_empty_list(self):
        for label, case in self._cases():
            with self.subTest(label):
                root = self._tree(case)
                case.write(root, "kept for now", False)
                rc, out = case.run(root, "--json")
                self.assertEqual([], json.loads(out)["deferments"])

    def test_attribscan_tree_plane_reads_it_too(self):
        root = Path(tempfile.mkdtemp(prefix="attribscan-tree-")).resolve()
        self.addCleanup(shutil.rmtree, root, True)
        _write(root, "docs/a.md", "x\n\nHe ruled. " + _marker("attribscan", self.LAPSED) + "\n")
        rc, out = _inproc(attribscan.main, ["--root", str(root)])
        self.assertEqual(0, rc, out)
        self.assertIn("\U0001F7E1 docs/a.md:3 attribscan:allow review-by 2020-01-01 LAPSED", out)

    def test_a_marker_that_exempts_nothing_is_not_dated(self):
        # The marker is read where the scanner counts it: a line that is no
        # attribution, and a deferral-scoped marker on a record (it waives the
        # brief check, not the review line), are nobody's deferment.
        root = Path(tempfile.mkdtemp(prefix="attribscan-idle-")).resolve()
        self.addCleanup(shutil.rmtree, root, True)
        _write(root, "docs/a.md", "A plain line. " + _marker("attribscan", self.LAPSED) + "\n")
        rc, out = _inproc(attribscan.main, ["--root", str(root)])
        self.assertNotIn("deferments:", out)
        case = _ReviewCase()
        root = self._tree(case)
        _write(root, "docs/decisions/2026-07-22-1200-a.md",
               "# t\n" + _marker("reviewscan", self.LAPSED).replace(
                   "allow:", "allow:deferral:") + "\n")
        rc, out = case.run(root)
        self.assertEqual(1, rc, out)           # the record still lacks its line
        self.assertNotIn("deferments:", out)


class MarkerReviewByReader(unittest.TestCase):
    """`allowmarker.marker_review_by`: the reason a counted marker carries,
    read by the glob reader's own token rules."""

    am = allowmarker
    W = allowmarker.marker_rx("wrap" + "scan:allow")
    L = allowmarker.marker_rx("leak" + "scan:allow", scope="list", group="rule")
    B = allowmarker.marker_rx("block" + "scan:allow", sep=allowmarker.SEP_ANY_SPACE,
                              named_reason=False)

    def read(self, rx, text):
        return self.am.marker_review_by(rx, text)

    def test_reads_the_date_up_to_a_comment_closer(self):
        w = "wrap" + "scan:allow: "
        self.assertEqual(("2027-01-31", ()),
                         self.read(self.W, f"x <!-- {w}why review-by: 2027-01-31 -->"))
        self.assertEqual(("2027-01-31", ()),
                         self.read(self.W, f"x <!-- {w}why review-by: 2027-01-31-->"))

    def test_no_date_and_no_counted_marker_read_as_none(self):
        w = "wrap" + "scan:allow:"
        self.assertIsNone(self.read(self.W, f"x <!-- {w} why -->"))
        # A marker with no reason counts for nothing, so its line's date is not its own.
        self.assertIsNone(self.read(self.W, f"x <!-- {w} --> review-by: 2020-01-01"))

    def test_a_date_in_a_code_span_is_a_mention(self):
        w = "wrap" + "scan:allow: "
        self.assertIsNone(self.read(self.W, f"x <!-- {w}why `review-by: 2020-01-01` -->"))

    def test_a_second_marker_keeps_its_own_reason(self):
        line = ("a " + "leak" + "scan:allow:email: fixture review-by: 2020-01-01; "
                + "secret" + "scan:allow: x review-by: 2030-01-01")
        self.assertEqual(("2020-01-01", ()), self.read(self.L, line))

    def test_two_dates_or_a_bad_one_are_malformed(self):
        w = "wrap" + "scan:allow: "
        self.assertEqual((None, ("2020-01-01", "2021-01-01")), self.read(
            self.W, f"<!-- {w}x review-by: 2020-01-01 review-by: 2021-01-01 -->"))
        self.assertEqual((None, ("2026-02-30",)), self.read(
            self.W, f"<!-- {w}x review-by: 2026-02-30 -->"))

    def test_a_reason_on_the_next_line_is_read_there(self):
        b = "block" + "scan:allow:"
        self.assertEqual(("2020-05-05", ()), self.read(
            self.B, f"<!-- {b}\n  moving review-by: 2020-05-05 -->"))

    def test_record_keeps_one_entry_per_file_line(self):
        w = "wrap" + "scan:allow: "
        into = []
        text = f"<!-- {w}x review-by: 2020-01-01 -->"
        for _ in range(3):
            self.am.record_marker_deferment(into, self.W, text, "d/a.md", 4,
                                            "2026-01-01")
        self.assertEqual(1, len(into))
        self.assertEqual(("d/a.md", 4, True), (into[0].path, into[0].line,
                                               into[0].lapsed))

    def test_a_block_is_read_line_by_line_from_its_first_line(self):
        w = "wrap" + "scan:allow: "
        into = []
        text = f"plain\n<!-- {w}x review-by: 2020-01-01 -->\nmore"
        self.am.record_text_marker_deferments(into, self.W, text, "d/a.md", 10,
                                              "2026-01-01")
        self.assertEqual([("d/a.md", 11)], [(d.path, d.line) for d in into])
        self.am.record_text_marker_deferments(into, self.W, "no date here",
                                              "d/a.md", 1, "2026-01-01")
        self.assertEqual(1, len(into))

    def test_no_dated_marker_prints_no_block_at_all(self):
        self.assertEqual([], self.am.marker_deferment_lines([]))
        into = []
        self.am.record_marker_deferment(
            into, self.W, "<!-- " + "wrap" + "scan:allow: x review-by: 2999-01-01 -->",
            "d/a.md", 1, "2026-01-01")
        lines = self.am.marker_deferment_lines(into, "2026-01-01")
        self.assertEqual(["  deferments: 1 deferment(s) with review-by · "
                          "0 lapsed · 0 malformed"], lines)


if __name__ == "__main__":
    unittest.main()
