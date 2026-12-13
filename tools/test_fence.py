"""Tests for fence: one rule for which Markdown lines are code (490/110)."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fence  # noqa: E402
import floor  # noqa: E402
import pointerscan  # noqa: E402
import reviewscan  # noqa: E402
import sizescan  # noqa: E402

# Each case: the lines, and the ones that are text.
CASES = {
    "a plain block": ("a\n```\nx\n```\nb", "ab"),
    "a longer fence holds a shorter one": ("a\n````\n```\nx\n```\ny\n````\nb", "ab"),
    "tildes are a fence": ("a\n~~~\nx\n~~~\nb", "ab"),
    "the other character does not close": ("a\n```\n~~~\nx\n```\nb", "ab"),
    "an info string opens and never closes": ("a\n```py\nx\n```py\ny\n```\nb", "ab"),
    "a longer run closes": ("a\n```\nx\n`````\nb", "ab"),
    "an indented fence": ("a\n    ```\n    x\n    ```\nb", "ab"),
    "a block never closed": ("a\n```\nx\ny", "a"),
    "two ticks are no fence": ("a\n``\nb", "a``b"),
}


def text_of(body: str) -> str:
    f = fence.Fence()
    return "".join(line for line in body.split("\n") if f.is_text(line))


class TheRule(unittest.TestCase):
    def test_each_case(self):
        for name, (body, want) in CASES.items():
            with self.subTest(name):
                self.assertEqual(text_of(body), want)

    def test_open_says_the_file_ended_inside_a_block(self):
        f = fence.Fence()
        for line in ("```", "x"):
            f.is_text(line)
        self.assertTrue(f.open)
        f.is_text("```")
        self.assertFalse(f.open)


class TheToolsUseIt(unittest.TestCase):
    """The case each of these read as live text before: an example quoted in a
    three-tick fence, itself inside a four-tick one."""

    def quoted(self, line: str) -> str:
        return f"````\n```\n{line}\n```\n{line}\n````\n"

    def test_pointerscan(self):
        self.assertEqual(pointerscan.parse_items(self.quoted("- [ ] **x**")), [])
        self.assertEqual(pointerscan._record_lines(self.quoted("Commitment: x")), [])

    def test_sizescan_both_readers(self):
        body = self.quoted("- [x] done")
        self.assertEqual(sizescan.cold_item_count(body, "ROADMAP.md"), 0)
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ROADMAP.md"
            p.write_text(body, encoding="utf-8")
            self.assertEqual(sizescan._scan_file_metrics(p, "ROADMAP.md")[2], 0)

    def test_reviewscan(self):
        rows = [(line, True) for line in self.quoted("## Deferred").split("\n")]
        self.assertTrue(reviewscan.scan_brief(Path("x.md"), rows))

    def test_floor_knows_both_characters(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "x.md"
            p.write_text("# Real\n" + self.quoted("# Quoted") + "~~~\n# Tilde\n~~~\n# After\n", encoding="utf-8")
            self.assertEqual(floor._heading_set(p), {"real", "after"})


if __name__ == "__main__":
    unittest.main()
