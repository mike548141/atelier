"""Test support: the three-state verdict, pinned once for every scanner (020/040).

A scanner that found things and excused every one exits 0 like one that found
nothing, and the two are opposite states, so the headline and the `--json`
`verdict` say which (`report.pass_head`, `report.verdict_fields`). A scanner's
test module mixes `ThreeStateVerdict` into a `unittest.TestCase`, names its
module and three small trees, and gets the same four pins:

* nothing found            -> exit 0, `clean` headline, verdict `clean`;
* all excused              -> exit 0, `all accepted` headline, verdict
                              `accepted`, `accepted` equal to what was excused,
                              and `clean` still true (it keeps its meaning);
* a live finding           -> exit 1, `blocked`, whatever else is excused;
* live beside excused      -> exit 1, `blocked`, `accepted` still counted.

A scanner whose argv or fixtures differ overrides `argv`, `build` or `run`.
"""

import contextlib
import io
import json
import shutil
import tempfile
from pathlib import Path


class ThreeStateVerdict:
    # --- the scanner's own part ------------------------------------------
    module = None            # the scanner module (has `main(argv) -> int`)
    NAME = ""                # its headline name
    CLEAN = {}               # files that hold nothing the scanner finds
    EXCUSED = {}             # files whose every finding is excused
    LIVE = {}                # files with a live finding (and no excuse)
    EXPECT_ACCEPTED = 1      # what `EXCUSED` counts as excused
    BLOCKED_HEAD = None      # a live run's headline start (default `✗ <NAME>`)
    JSON = True              # the scanner has `--json`
    HAS_CLEAN = True         # its `--json` carries the older `clean` key
    # a scanner with a different mixing of the files (a git index, say)
    # overrides `build`.

    @property
    def blocked_head(self):
        return self.BLOCKED_HEAD or f"✗ {self.NAME}"

    def argv(self, root):
        return ["--root", str(root), "."]

    def build(self, files):
        root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        for rel, text in files.items():
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
        return root

    def run_scan(self, files, *extra):
        """(exit code, stdout) of one run over a fresh tree of `files`."""
        root = self.build(files)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(
                io.StringIO()):
            rc = self.module.main(self.argv(root) + list(extra))
        return rc, buf.getvalue()

    def run_json(self, files):
        rc, out = self.run_scan(files, "--json")
        return rc, json.loads(out)

    # --- the pins ---------------------------------------------------
    def test_nothing_found_is_clean(self):
        rc, out = self.run_scan(self.CLEAN)
        self.assertEqual(0, rc)
        self.assertIn(f"✓ {self.NAME} clean", out.splitlines()[0])
        if self.JSON:
            rc, doc = self.run_json(self.CLEAN)
            self.assertEqual((0, "clean", 0), (rc, doc["verdict"], doc["accepted"]))
            if self.HAS_CLEAN:
                self.assertTrue(doc["clean"])

    def test_everything_excused_is_all_accepted_and_still_exits_0(self):
        rc, out = self.run_scan(self.EXCUSED)
        head = out.splitlines()[0]
        self.assertEqual(0, rc)
        self.assertIn(f"✓ {self.NAME} all accepted", head)
        self.assertIn("excused, not absent", head)
        self.assertNotIn(f"{self.NAME} clean", out)
        if self.JSON:
            rc, doc = self.run_json(self.EXCUSED)
            self.assertEqual(0, rc)
            self.assertEqual(("accepted", self.EXPECT_ACCEPTED),
                             (doc["verdict"], doc["accepted"]))
            # `clean` keeps the meaning it had before the verdict was added.
            if self.HAS_CLEAN:
                self.assertTrue(doc["clean"])

    def test_a_live_finding_is_blocked_and_exits_1(self):
        rc, out = self.run_scan(self.LIVE)
        self.assertEqual(1, rc)
        self.assertIn(self.blocked_head, out.splitlines()[0])
        self.assertNotIn("all accepted", out)
        if self.JSON:
            rc, doc = self.run_json(self.LIVE)
            self.assertEqual((1, "blocked"), (rc, doc["verdict"]))
            if self.HAS_CLEAN:
                self.assertFalse(doc["clean"])

    def test_a_live_finding_beside_excused_ones_wins(self):
        rc, out = self.run_scan({**self.EXCUSED, **self.LIVE})
        self.assertEqual(1, rc)
        self.assertIn(self.blocked_head, out.splitlines()[0])
        self.assertNotIn("all accepted", out)
        if self.JSON:
            rc, doc = self.run_json({**self.EXCUSED, **self.LIVE})
            self.assertEqual((1, "blocked", self.EXPECT_ACCEPTED),
                             (rc, doc["verdict"], doc["accepted"]))
