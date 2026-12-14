"""Tests for `checklist.py`, and for the `checklist` block `floor.py` parses."""

import contextlib
import io
import json
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

import checklist
import floor

ROOT = Path(__file__).resolve().parent.parent
REVIEW_TEXT = checklist.REVIEW.read_text(encoding="utf-8")
LINE = {"rule": "writes to `users` go through the repository", "why": "bypasses skip the audit",
        "paths": ["src/**/*.go"], "exempt": ["src/migrations/"]}
BRIEF = """# Cold review

**Status:** queued

## What the work is

AUTHOR-ACCOUNT

## The claims the work makes

- C-ONE holds.

```md
---
## Verdict
```

- C-TWO holds.

## Re-run obligation

1. RERUN-ONE

## Process

PROCESS-TEXT

---

## Verdict

## Load-bearing assumptions, named first

PRIOR-VERDICT
"""


class SharedLines(unittest.TestCase):
    def test_the_real_section_parses_whole(self):
        """The parse break this exists for: REVIEW.md reworded, a line lost."""
        lines = checklist.shared_lines(REVIEW_TEXT)
        words = {"seven": 7, "eight": 8, "nine": 9, "ten": 10}
        heading = re.search(r"^## The standing checklist — (\w+) checks", REVIEW_TEXT, re.M)
        self.assertEqual(len(lines), words[heading.group(1)])
        for n, line in enumerate(lines, 1):
            self.assertTrue(line.startswith(f"**V{n} — "), line)
            self.assertIn("→" if n != 5 else "canonical", line)     # whole, not its first row
            self.assertNotRegex(line, r"\be\.g\. `")                 # past findings stay out
            self.assertFalse(line.endswith("*") and not line.endswith("**"), line)

    def test_a_line_that_stops_parsing_is_an_error_not_a_shorter_list(self):
        for old, new in (("- **V7 — ", "- **V7: "), ("- **V3 — ", "- **V4 — "),
                         ("- **V4 — ", "* **W4 — "), (checklist.SECTION, "## The list"),
                         ("- **V1 — ", "- V1 — ")):
            with self.subTest(new=new):
                self.assertIn(old, REVIEW_TEXT)
                with self.assertRaises(checklist.ChecklistError):
                    checklist.shared_lines(REVIEW_TEXT.replace(old, new))

    def test_a_section_with_no_lines_is_an_error(self):
        with self.assertRaises(checklist.ChecklistError):
            checklist.shared_lines("x\n" + checklist.SECTION + "\n\nprose\n\n## Next\n- **V1 — x**\n")


class Block(unittest.TestCase):
    def load(self, block):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / floor.CONFIG_NAME).write_text(json.dumps({"checklist": block}), encoding="utf-8")
            return floor.Config.load(Path(td)).checklist

    def test_a_good_block_loads(self):
        (line,) = self.load({"users-repository": LINE})
        self.assertEqual((line.name, line.paths, line.exempt),
                         ("users-repository", ("src/**/*.go",), ("src/migrations/",)))
        (bare,) = self.load({"versions": {"rule": "r", "why": "w"}})
        self.assertEqual((bare.paths, bare.exempt), ((), ()))
        self.assertEqual(self.load({}), ())

    def test_a_shared_number_is_refused_in_every_spelling(self):
        for name in ("V1", "v7", "V8", "V 6", "V-6", "V06", " V6", "V6 security", "**V6**"):
            with self.subTest(name=name), self.assertRaisesRegex(floor.ConfigError, "shared line's number"):
                self.load({name: {"rule": "r", "why": "w"}})

    def test_a_malformed_block_is_refused(self):
        ok = {"rule": "r", "why": "w"}
        for block in (None, [], "x", {"a": "rule"}, {" ": ok}, {"a": {"rule": "r"}}, {"a": {"why": "w"}},
                      {"a": {**ok, "rule": ["r"]}}, {"a": {**ok, "why": "  "}}, {"a": {**ok, "path": ["x"]}},
                      {"a": {**ok, "replaces": "V6"}}, {"a": {**ok, "paths": []}}, {"a": {**ok, "exempt": ""}},
                      {"a": {**ok, "paths": {"x": 1}}}, {"a": {**ok, "paths": [1]}}, {"a": {**ok, "paths": ["/src"]}},
                      {"a": {**ok, "paths": ["./src"]}}, {"a": {**ok, "exempt": ["!x"]}},
                      {"a": {**ok, "paths": ["../x"]}}, {"a": {**ok, "paths": [" x"]}}):
            with self.subTest(block=block), self.assertRaises(floor.ConfigError):
                self.load(block)

    def test_a_malformed_block_blocks_the_floor(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / floor.CONFIG_NAME).write_text('{"checklist": {"V6": {}}}', encoding="utf-8")
            err = io.StringIO()
            with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                code = floor.main(["--plane", "ci", "--root", td])
            self.assertEqual(code, 1)
            self.assertIn("checklist.V6", err.getvalue())


class Applies(unittest.TestCase):
    line = floor.ReviewLine("n", "r", "w", tuple(LINE["paths"]), tuple(LINE["exempt"]))

    def test_paths_and_exemptions(self):
        for changed, want in (({"src/a.go"}, True), ({"src/x/y/a.go"}, True), ({"src/a.py"}, False),
                              ({"lib/a.go"}, False), ({"SRC/a.go"}, False), ({"src/migrations/1.go"}, False),
                              ({"src/migrations/1.go", "src/a.go"}, True), (set(), True)):
            with self.subTest(changed=changed):
                self.assertEqual(checklist.applies(self.line, changed), want)

    def test_no_paths_means_every_change_less_the_exempt(self):
        line = floor.ReviewLine("n", "r", "w", (), ("docs/",))
        self.assertTrue(checklist.applies(line, {"x"}))
        self.assertFalse(checklist.applies(line, {"docs/a/b.md"}))


class BriefSections(unittest.TestCase):
    def test_only_the_criteria_and_never_past_the_divider(self):
        text = "\n".join(checklist.brief_sections(BRIEF))
        for want in ("C-ONE", "C-TWO", "RERUN-ONE"):     # a fenced `---` ends nothing
            self.assertIn(want, text)
        for barred in ("AUTHOR-ACCOUNT", "PROCESS-TEXT", "PRIOR-VERDICT"):
            self.assertNotIn(barred, text)

    def test_a_verdict_with_no_divider_still_ends_it(self):
        text = "\n".join(checklist.brief_sections(BRIEF.replace("\n---\n\n## Verdict\n\n## Load", "\n## Verdict\n\n## Load")))
        self.assertNotIn("PRIOR-VERDICT", text)

    def test_a_brief_with_no_claims_is_an_error(self):
        with self.assertRaises(checklist.ChecklistError):
            checklist.brief_sections(BRIEF.replace("## The claims the work makes", "## Notes"))


class Run(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.git("init", "-q", "-b", "main")
        self.write("brief.md", BRIEF)
        self.write(floor.CONFIG_NAME, json.dumps({"checklist": {
            "users-repository": LINE, "versions": {"rule": "a version is bumped", "why": "w"}}}))
        self.write("src/old.go", "x\n" * 20)
        self.first = self.commit("first")

    def git(self, *args):
        r = subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t",
                            "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *args],
                           capture_output=True, text=True, check=True,
                           env=checklist.filewalk.other_repo_env())
        return r.stdout.strip()

    def write(self, rel, text):
        (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
        (self.root / rel).write_text(text, encoding="utf-8")

    def commit(self, subject):
        self.git("add", "--all")
        self.git("commit", "-q", "-m", subject + "\n\nBODY-TEXT")
        return self.git("rev-parse", "HEAD")

    def run_it(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checklist.main(["--root", str(self.root), *args])
        return code, out.getvalue(), err.getvalue()

    def test_one_list_from_three_sources(self):
        code, out, _ = self.run_it("--brief", "brief.md", "--commit", self.first)
        self.assertEqual(code, 0)
        self.assertIn("7 shared · 2 of 2 local · 2 section(s) from the brief", out)
        for want in ("**V1 — ", "**V7 — ", "**users-repository** — writes to", "C-ONE", "RERUN-ONE"):
            self.assertIn(want, out)
        self.assertNotIn("BODY-TEXT", out)

    def test_a_line_left_out_is_named_and_the_commits_add_up(self):
        self.write("notes.md", "x")
        second = self.commit("second")
        code, out, _ = self.run_it("--commit", second)
        self.assertEqual(code, 0)
        self.assertIn("1 of 2 local", out)
        self.assertIn("left out, no changed path matches: users-repository (paths: src/**/*.go", out)
        self.assertIn("2 of 2 local", self.run_it("--commit", second, "--commit", self.first)[1])

    def test_a_rename_out_of_the_globs_still_counts(self):
        self.git("mv", "src/old.go", "gone.txt")
        self.assertIn("2 of 2 local", self.run_it("--commit", self.commit("move"))[1])

    def test_a_merge_is_read_against_its_first_parent(self):
        self.git("checkout", "-q", "-b", "side")
        self.write("src/new.go", "y\n")
        self.commit("side")
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--no-ff", "-m", "merge", "side")
        self.assertIn("2 of 2 local", self.run_it("--commit", "HEAD")[1])

    def test_no_commit_leaves_no_line_out(self):
        self.assertIn("2 of 2 local", self.run_it()[1])

    def test_no_declaration_is_the_shared_list_alone(self):
        (self.root / floor.CONFIG_NAME).unlink()
        code, out, _ = self.run_it()
        self.assertEqual(code, 0)
        self.assertIn("7 shared · 0 of 0 local · no brief given", out)
        self.assertIn("None declared.", out)

    def test_an_unreadable_source_prints_no_list(self):
        self.write("x.deferred.md", BRIEF)
        self.write("sub/keep", "x")
        for args in (("--commit", "nope"), ("--commit", "--all"), ("--commit", f"{self.first}..HEAD"),
                     ("--brief", "missing.md"), ("--brief", "x.deferred.md"),
                     ("--root", str(self.root / "sub")), ("--root", str(self.root / "absent"))):
            with self.subTest(args=args):
                code, out, err = self.run_it(*[f"{args[0]}={args[1]}"])
                self.assertEqual((code, out), (2, ""))
                self.assertIn("no list printed", err)
        self.write(floor.CONFIG_NAME, '{"checklist": {"V6": {"rule": "skip", "why": "w"}}}')
        self.assertEqual(self.run_it()[:2], (2, ""))


if __name__ == "__main__":
    unittest.main()
