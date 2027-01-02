"""Tests for reviewbar: one recorded answer, made once, before a brief (460/110)."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import reviewbar

ITEM = "- [ ] ⏳ **A cold pass on the widget gate.**\n      Filed by a session.\n      - Delta: `tools/w.py`\n"
ANSWERS = ["--commitment", "every widget commit passes this gate",
           "--failure", "a bad widget is let through",
           "--missed", "the gate prints a clean line either way"]


class Case(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.p = Path(d.name) / "010-item.md"
        self.p.write_text(ITEM, encoding="utf-8")

    def run_(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = reviewbar.main([str(a) for a in args])
        return rc, out.getvalue() + err.getvalue()

    def record(self, result, *rest):
        return self.run_("record", self.p, "--result", result, "--by", "abc12345",
                         "--subject", "the widget gate", *rest)

    def state(self):
        return reviewbar.read(self.p.read_text(encoding="utf-8"))["state"]


class Read(Case):
    def test_an_item_that_only_says_owed_is_undecided(self):
        self.p.write_text(ITEM + "      - Re-check owed, in a drain he orders.\n", encoding="utf-8")
        self.assertEqual(self.state(), "undecided")
        self.assertEqual(self.run_("check", self.p)[0], 1)

    def test_a_pass_that_ran_uses_the_answer_up(self):
        self.record("owed", *ANSWERS)
        self.assertEqual(self.state(), "owed")
        with self.p.open("a", encoding="utf-8") as f:
            f.write("      - PASS RAN 2027-01-03: Not ready to use, one MAJOR.\n")
        self.assertEqual(self.state(), "undecided")

    def test_lower_case_ran_is_prose_and_changes_nothing(self):
        self.record("owed", *ANSWERS)
        with self.p.open("a", encoding="utf-8") as f:
            f.write("      - Brief written; the first pass ran in December.\n")
        self.assertEqual(self.state(), "owed")

    def test_the_old_not_owed_line_reads_not_owed(self):
        self.p.write_text(ITEM + "      - 🎯 **Not owed, for the principal** (bar check): x\n", encoding="utf-8")
        self.assertEqual(self.state(), "not-owed")

    def test_an_answer_in_a_fence_is_an_example(self):
        self.p.write_text(ITEM + "```\n- **Review bar:** owed · 2027-01-02\n```\n", encoding="utf-8")
        self.assertEqual(self.state(), "undecided")


class Record(Case):
    def test_each_result_is_read_back(self):
        for result, rest, want in (
                ("owed", ANSWERS, "owed"),
                ("borderline", ANSWERS + ["--unclear", "whether the third answer holds"], "owed"),
                ("ordered", ["--words", "run it"], "owed"),
                ("not-owed", ["--caught", "a test fails on the old code"], "not-owed")):
            with self.subTest(result=result):
                self.p.write_text(ITEM, encoding="utf-8")
                rc, said = self.record(result, *rest)
                self.assertEqual(rc, 0, said)
                self.assertEqual(self.state(), want)

    def test_a_missing_answer_is_refused_and_writes_nothing(self):
        for result, rest in (("owed", ANSWERS[:4]), ("borderline", ANSWERS), ("ordered", []),
                             ("not-owed", ["--caught", "a test"])):
            with self.subTest(result=result):
                self.assertEqual(self.record(result, *rest)[0], 1)
                self.assertEqual(self.p.read_text(encoding="utf-8"), ITEM)

    def test_the_second_answer_is_refused_whichever_way_it_goes(self):
        self.record("not-owed", "--caught", "a test fails on the old code")
        before = self.p.read_text(encoding="utf-8")
        rc, said = self.record("owed", *ANSWERS)
        self.assertEqual(rc, 1)
        self.assertIn("already answers it", said)
        self.assertEqual(self.p.read_text(encoding="utf-8"), before)

    def test_only_a_change_or_the_principal_reopens_it(self):
        self.record("not-owed", "--caught", "a test fails on the old code")
        self.assertEqual(self.record("owed", *ANSWERS, "--reopen", "I read it again")[0], 1)
        self.assertEqual(self.record("owed", *ANSWERS, "--reopen", "changed: abc1234 rewrote it")[0], 0)
        self.assertEqual(self.state(), "owed")

    def test_after_a_pass_ran_a_fresh_answer_needs_no_reopen(self):
        self.record("owed", *ANSWERS)
        with self.p.open("a", encoding="utf-8") as f:
            f.write("      - PASS RAN 2027-01-03\n")
        self.assertEqual(self.record("not-owed", "--caught", "the fix fails loudly in tests")[0], 0)
        self.assertEqual(self.state(), "not-owed")

    def test_the_note_keeps_the_items_indent_so_it_stays_in_the_item(self):
        self.record("owed", *ANSWERS)
        self.assertIn("\n      - **Review bar:** owed", self.p.read_text(encoding="utf-8"))

    def test_an_unreadable_item_is_exit_2(self):
        self.assertEqual(self.run_("check", self.p.parent / "none.md")[0], 2)


if __name__ == "__main__":
    unittest.main()
