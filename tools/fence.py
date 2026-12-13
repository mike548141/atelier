"""One rule for Markdown code fences: which lines are text, which are code.

A scanner that reads Markdown skips fenced code, because a quoted example is
not an item, a pointer or a heading. The easy rule, "any fence line flips the
state", reads a three-backtick example inside a four-backtick block as live text
(490/110). This is the other rule, CommonMark's where it bites: a fence closes
only on a run of the SAME character at least as long as its opener, with nothing
after it, so a ```python line inside an open block is content, not a close.

Feed it lines in order. A caller that reads a long line in windows feeds the
first window only: a delimiter is a handful of characters, so a line that needed
a second window was never one.

    fence = Fence()
    for line in lines:
        if not fence.is_text(line):
            continue

`fence.open` after the last line says the file ended inside a block.

Not here: indented code blocks, and HTML comments. No caller reads either.
Stdlib only; loaded by `linkscan`, `pointerscan`, `sizescan`, `reviewscan` and
`floor.py`. The other scanners hold their own copy of the same rule and move here
when next touched. `ccclose` has the Node copy, and its tests run both.
"""

from __future__ import annotations

import re

_RUN = re.compile(r"(`{3,}|~{3,})")


class Fence:
    def __init__(self) -> None:
        self.open = False
        self._run = ""      # the opener's own run of characters

    def is_text(self, line: str) -> bool:
        """True when `line` is neither a fence delimiter nor inside a block."""
        stripped = line.strip()
        m = _RUN.match(stripped)
        if self.open:
            if m and stripped[0] == self._run[0] and len(m.group(1)) >= len(self._run) \
                    and stripped == m.group(1):
                self.open = False
            return False
        if m:
            self.open, self._run = True, m.group(1)
            return False
        return True
