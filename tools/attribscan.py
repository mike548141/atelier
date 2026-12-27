#!/usr/bin/env python3
"""attribscan — an attribution to the principal carries his words, or says whose it is.

WHY (board `320/100`, the second slice of `320/810`). A record says the owner
ruled something, with no quotation of him and no citation of where he said it:
`ruled 2026-08-23`, `the owner's ruling`, `his instruction`, `[x] ruled by him`.
Some were his. Some were an agent's own decision filed under his name, and
later sessions then defended it against him, because the record said he ruled
it. Every other check passed the commits that wrote it: spelling, wrapping,
links, dates and secrets are all satisfied by a confident fabrication, and no
quotation marks means a quote-checker never looks.

THE MACHINE-DECIDABLE HALF is the FORM, not the truth (the item's own offer,
`320/100`). A line that attributes a decision to him, in a place where no
quotation of him, no citation of where his words live and no statement that it
is an agent's own call stands nearby, is reported. What it is NOT: a check that
the attribution is true. A quotation can be invented; that is `320/080`'s
corpus-checking problem and this scanner does not touch it.

WHAT COUNTS. An attribution is, case-insensitively, the word `ruled` (never
`overruled`, `ruled out`, `ruled it out`) in prose; `his ruling|instruction|
directive`, `the owner's ...`, `the principal's ...`; `he directed|instructed`;
and, case-sensitively, a capitalised name's `ruling` or `directive`. Evidence,
in the same block (the lines of the same paragraph or list item, at most three
either side, inline code removed so an example in backticks is not a quote, its
backticks paired over the paragraph so a span may wrap a line): a
quotation in double quotes straight or curly, a `>` blockquote line, a citation
(`ADR` and a number, `decisions/`, `sessions/`, `transcript`, `session` and a
hex id, a board id such as `060/030`), or a demotion (`an agent's decision`, `the run's choice`, and the like:
`agent|run|session|worker|reviewer` then `'s`, an optional `own`, then
`decision|choice|reading|call|judgement`).

WHAT IT IGNORES, deliberately. Fenced code and inline code spans (a quoted
example is not a claim). A symlinked file on the whole-tree plane. `>` blockquote lines as attributions (a blockquote is a
quotation of somebody). `docs/ROADMAP.md` when `docs/roadmap/` exists (the
board's generated index: its lines are the item files', and counting both would
count one claim twice).

THE PLANES, and why this reads ADDITIONS only. Records are append-only history
(`method/RECORD.md`): an old `ruled` cannot be fixed without rewriting the record,
so a check that reddened on one would be a check nobody could clear.
  --staged       the hook plane: lines this commit adds, read against the index
                 copy of the file (context for the block comes from the whole
                 file, not only the added line).
  --range pushed the CI plane: lines the push adds, from the event's `before` or
                 a pull request's base (`commitmsg.pushed_range`), so a push of
                 three commits is not judged by its tip; `HEAD^` when no base
                 is known, and it says so (160/1330 AT5).
  --against REV  lines added between REV and HEAD. On the first commit `HEAD^`
                 does not exist and the run passes and says so.
An added line whose words the same diff also removes is old text, not judged
again: a moved or renamed file, a split log, a re-wrapped paragraph (160/1330
AT3). A line with a word changed is new text and is read.
  (neither)      whole tree, REPORT ONLY: exit 0 however many it finds, for
                 measuring what share of a repo's records carry the form.

THE DATE. Before `ATTRIBUTION_WARN_UNTIL` a finding on the staged or CI plane is
reported and exits 0. On and after it the finding exits 1, unless `--warn` was
given. The constant is compared with the UTC clock; no flag, environment
variable or config key moves it, in leakscan's `TYPE_LEVEL_UNTIL` shape, and
`--warn` is the same advisory spelling every sibling takes. The date is the
run's choice, not his (`320/810`): none before 2027-01-11, one check per four
weeks, this one second.

EXEMPTION. `attribscan:allow: <reason>` on the line or anywhere in its block.
A bare marker exempts nothing.

WHAT IT DOES NOT SEE. Truth (see above). A quotation that is not his. A
capitalised possessive other than `ruling`/`directive` (`Mike's instruction`:
only role words carry `instruction`, because a capitalised word before
`instruction` is usually a product). Records outside the scope the floor hands
it (`docs` by default, narrowed or widened by `.atelier-floor.json`).

Exit codes: 0 nothing blocking (clean, a warning before the date, `--warn`, or
any whole-tree run) · 1 a finding on the staged or CI plane on or after the
date · 2 the scan itself is broken (a broken scan is not a pass). `--json`'s
`clean` says the same as the exit code, nothing blocking: a whole-tree run with
findings is `"clean": true` and lists them under `findings` (160/1330 AT14).

Stdlib-only, like every sibling.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import subprocess
import sys
from dataclasses import dataclass, asdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import allowmarker  # noqa: E402
import commitmsg  # noqa: E402
import filewalk  # noqa: E402
import report  # noqa: E402

NAME = "attribscan"

# 320/810 slice 2 (see THE DATE above): before this date a finding is reported
# and exits 0; on and after it, it exits 1 unless `--warn` was given. Compared
# with the UTC clock, with no flag, environment variable or config key that
# moves it. A run's choice of date, not the principal's (four weeks after
# blockscan's `SUBSECTION_WARN_UNTIL`, `320/810` names the sequence).
ATTRIBUTION_WARN_UNTIL = datetime.date(2027, 2, 8)

ALLOW_MARKER = f"{NAME}:allow"
ALLOW_RX = allowmarker.marker_rx(ALLOW_MARKER, sep=allowmarker.SEP_ANY_SPACE,
                                 named_reason=False)

_SKIP_DIRS = frozenset({".git", "node_modules", ".venv", "venv", "__pycache__",
                        ".mypy_cache", ".pytest_cache", "dist", "build", ".tox"})

MAX_LISTED = 40   # findings printed before an over-cap line
WINDOW = 3        # lines either side of a hit, within a paragraph block
COLON_REACH = 6   # lines read after a blank line that follows a colon or a heading
ITEM_REACH = 8    # lines either side of a hit, within its list item: a 300-line
                  # item is not one claim's evidence, and a quote 25 lines off is
                  # about something else

# The word itself, never `overruled`, `ruled out`, `ruled-out`, `ruled it out`.
_RULED_RX = re.compile(
    r"(?<![\w-])ruled(?![\w-])(?!\s+(?:it\s+|that\s+|them\s+|this\s+)?out\b)",
    re.IGNORECASE)
_ROLE_RX = re.compile(
    r"\b(?:his|the\s+owner['’]s|the\s+principal['’]s)\s+"
    r"(?:ruling|instruction|directive)\b|\bhe\s+(?:directed|instructed)\b",
    re.IGNORECASE)
# A capital and a letter, beyond ASCII (160/1330 AT10): `Ngāio`, `Ōtaki`,
# `McDonald`. `re` has no Unicode-category class, so the capitals of Latin-1 and
# Latin Extended-A are listed from `str.isupper`, and a letter is any word
# character that is not a digit or `_`.
_UP = "[A-Z" + "".join(chr(c) for c in range(0xC0, 0x250) if chr(c).isupper()) + "]"
_LETTER = r"[^\W\d_]"
# Case-sensitive on purpose: a capitalised word before `'s ruling` is a name.
_NAME_RULING_RX = re.compile(
    rf"\b{_UP}{_LETTER}+['’]s\s+(?:ruling|directive)\b")

# A bare `ruled` is an attribution only when the same sentence names the
# principal (a pronoun or role word; a name right before it; `ruled by Name`,
# `RULED (Name)`) or states a dated ruling (`ruled 2026-08-23`, the incident's
# own form). "as ruled", "the ruled wording", a review's own RULED verdict name
# nobody, so they are not an attribution of his. A name that is really an agent,
# a tool or a sentence opener is not a name here.
_PRINCIPAL_WORD_RX = re.compile(r"\b(?:he|him|his|himself|owner|principal)\b",
                                re.IGNORECASE)
_NAME_BEFORE_RX = re.compile(
    rf"(?<![\w'’-])({_UP}{_LETTER}{{2,}})(?:\s+(?:and|&)\s+{_UP}{_LETTER}+)?\s+"
    r"(?:(?:\w+ly|also|then|later|had|has|have|first|again|already|just|now|"
    r"himself|herself)\s+)*$")
_RULED_BY_NAME_RX = re.compile(
    rf"^ruled\s*(?:\(\s*)?(?:by\s+)?(?:the\s+)?({_LETTER}{{2,}})", re.IGNORECASE)
_RULED_DATED_RX = re.compile(r"^ruled(?:\s+on)?\s+\d{4}-\d\d-\d\d\b", re.IGNORECASE)
_NOT_A_NAME = frozenset(n.lower() for n in (
    "Claude", "Fable", "Opus", "Sonnet", "Haiku", "Mythos", "Codex", "Gemini",
    "Agent", "Run", "Session", "Worker", "Reviewer", "Atelier", "Board",
    "The", "This", "That", "These", "Those", "It", "We", "They", "You", "There",
    "Here", "Who", "Which", "What", "When", "Where", "If", "As", "And", "But",
    "Or", "So", "Then", "Also", "Not", "Never", "Once", "Just", "Has", "Have",
    "Had", "Is", "Was", "Were", "Are", "Be", "Been", "Being", "Nobody", "No",
    "None", "Everyone", "Someone", "Anyone", "One", "All", "Both", "Each",
    "Licence", "License", "Decision", "Decisions", "Default", "Scope", "Design",
    "Proposal", "Option", "Question", "Finding", "Verdict", "Counsel"))
# `the ruled wording`, `both ruled spellings`, `as ruled`, `Ruled exceptions`,
# `ruled away`: the word as an adjective or a label, not a claim that he decided.
_ADJ_BEFORE_RULED_RX = re.compile(
    r"\b(?:the|a|an|its|their|this|these|those|both|any|each|every|\d+|one|two|"
    r"three|four|five|six|seven|eight|nine|ten)\s+$", re.IGNORECASE)
_AS_RULED_RX = re.compile(r"\bas\s+$", re.IGNORECASE)
_ADJ_AFTER_RULED_RX = re.compile(
    r"^\s+(?:exceptions?|wording|default|scope|shape|spellings?|route|untrack|"
    r"half|commitment|amendments?|author|window|parity|away)\b", re.IGNORECASE)

# Pending and negated forms are not a claim that he decided: "awaiting his
# ruling", "to be ruled on", "has not ruled", "no ruling yet", a "ruling round".
# Read around THIS occurrence, within its sentence, so a later real claim in the
# same sentence still counts.
_PENDING_BEFORE_ROLE_RX = re.compile(
    r"\b(?:await(?:s|ing|ed)?|pending|until|unless|needs?|needed|needing|"
    r"requires?|required|requests?|requested|requesting|seeks?|seeking|owed|"
    r"owes?|due|get(?:ting)?|obtain(?:ing)?|without|not|never|not\s+(?:on|by)|"
    r"(?:stay|stays|remain|remains)\s+open\s+for|blocked\s+(?:on|by)|"
    r"ask(?:s|ed|ing)?(?:\s+for)?|(?:waiting|waits?|wait)\s+(?:for|on))"
    r"\s+(?:(?:the|a|an|any|more|another|for)\s+){0,2}$", re.IGNORECASE)
# `for his ruling` is a pending ask; `the reason for his ruling` is a claim.
_FOR_ROLE_RX = re.compile(r"\bfor\s+$", re.IGNORECASE)
_REASON_FOR_RX = re.compile(
    r"\b(?:reasons?|rationale|basis|grounds?|reasoning|why|case|justification)"
    r"(?:\s+\w+){0,2}\s+for\s+$", re.IGNORECASE)
_PENDING_AFTER_ROLE_RX = re.compile(
    r"^\s*(?:(?:round|queue|request|needed|owed|pending|due)\b|"
    r"(?:never|did\s+not|does\s+not|do\s+not|didn['’]t|doesn['’]t)\s+\w+|"
    r"(?:wanted|sought|asked)\b|"
    r"(?:is|are|was|will\s+be|remains?|still)\s+(?:still\s+)?"
    r"(?:needed|owed|pending|due|awaited|required|requested|outstanding|open)\b)",
    re.IGNORECASE)
_PENDING_BEFORE_RULED_RX = re.compile(
    r"(?:\b(?:to\s+be|be|get\s+it|until\s+(?:the\s+)?\w+(?:\s+(?:has|have))?|"
    r"unless\s+(?:the\s+)?\w+(?:\s+has)?|once\s+(?:the\s+)?\w+\s+(?:has|have)|"
    r"if\s+(?:the\s+)?\w+(?:\s+(?:has|have))?|whether\s+(?:the\s+)?\w+(?:\s+has)?|"
    r"(?:not|never)(?:\s+(?:yet|been|have|had|ever|once|so\s+far|actually|"
    r"really|formally|explicitly))*|"
    r"yet\s+to(?:\s+be)?)|n['’]t)\s+$", re.IGNORECASE)

# A quotation: two words or six characters at least, so a scare-quoted `"$8"`
# or `"x"` is not his words. An odd count of quote marks in a block means a
# quotation crosses the block's edge (opened or closed past it).
_QUOTE_RX = re.compile(r'["“](?:[^"“”]{6,}|[^"“”]*\s[^"“”]*)["”]')
# Board ids: three digits, a slash, three or four (`020/2710`), optionally a
# third part; a repo name before one (`infra 030/420`, `infra:470/120`) is no
# obstacle because only the id is read. `reviews/` and `decisions/` paths, a
# board item's path, a session by name or id, the rulings register, a memory
# note, and the question device (where an answer is a picked option).
_CITATION_RX = re.compile(
    r"\bADR\s*[- ]?\d|decisions/|sessions/|reviews/|\btranscript\b"
    r"|\bsession\s+(?:[0-9a-f]{6,}\b|`?[a-z]+-[\w-]*\d[\w-]*)"
    r"|(?<!\d)\d{3}/\d{3,4}(?:/\d{3,4})?(?!\d)"
    r"|roadmap/\d{3}-[\w-]+/(?:\d{3,4}-)?"
    r"|\bfeedback_\w+|\[\[[\w-]+\]\]|\bmemory\s+`|\bby\s+selection\s+from\b"
    r"|\(:\d+[-–]\d+\)",
    re.IGNORECASE)
# Case-sensitive: the rulings register (`RULINGS.md`), not any word "rulings".
_CITATION_CS_RX = re.compile(r"\bRULINGS\b")
# A short quotation of his is real ("*\"no\"*", "*\"yes\"*") when the line says
# it is his; a short scare-quote is not.
_SHORT_QUOTE_RX = re.compile(r'["“][^"“”\s]{2,5}["”]')
_SAID_RX = re.compile(r"\b(?:verbatim|answer(?:ed)?|word|words|pick|said|wrote|replied|"
                      r"typed|asked|reply)\b", re.IGNORECASE)
# A bare ADR named without its number ("per the ADR", "the two ADRs"): only in
# the attribution's own sentence, and case-sensitive, so a lower-case `adr` or
# a later "the ADR was written against" is not a citation.
_ADR_NAME_RX = re.compile(r"\bADRs?\b")
_DEMOTION_RX = re.compile(
    r"\b(?:agent|run|session|worker|reviewer)['’]s\s+(?:own\s+)?"
    r"(?:decision|choice|reading|call|judg(?:e)?ment)\b"
    r"|\b\w+['’]s,?\s+not\s+(?:his|the\s+(?:owner|principal)['’]s)\b",
    re.IGNORECASE)

_INLINE_CODE_RX = re.compile(r"`+[^`]*`+")
_LIST_ITEM_RX = re.compile(r"^\s*(?:[-*+]\s|\d+\.\s)")
_FENCE_RX = re.compile(r"^(`{3,}|~{3,})")
_SENT_END_RX = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9*_\[(\"“`'])")
_ENDS_COLON_RX = re.compile(r":[*_)\]\s]*$")


class ConfigError(RuntimeError):
    """Something the scan needs is unusable; fail closed."""


def _utc_today() -> datetime.date:
    return datetime.datetime.now(datetime.timezone.utc).date()


def warn_only_today(today: datetime.date | None = None) -> bool:
    """True strictly before `ATTRIBUTION_WARN_UNTIL` (UTC). Tests patch
    `_utc_today`; nothing a caller can pass at the command line reaches it."""
    return (today or _utc_today()) < ATTRIBUTION_WARN_UNTIL


@dataclass
class Finding:
    path: str
    line: int
    word: str
    excerpt: str


# --------------------------------------------------------- the block scan --

def _fenced(lines: list[str]) -> set[int]:
    """Zero-based indexes of lines inside a fenced code block. The shared
    sibling rule: an opener is three or more backticks or tildes, closed only
    by a BARE run of the same character at least as long."""
    out: set[int] = set()
    fence_char = ""
    fence_len = 0
    for i, line in enumerate(lines):
        stripped = line.lstrip()
        m = _FENCE_RX.match(stripped)
        if fence_len:
            out.add(i)
            if (m and m.group(1)[0] == fence_char and len(m.group(1)) >= fence_len
                    and stripped.rstrip() == m.group(1)):
                fence_char, fence_len = "", 0
            continue
        if m:
            fence_char, fence_len = m.group(1)[0], len(m.group(1))
            out.add(i)
    return out


def _is_blockquote(line: str) -> bool:
    return line.lstrip().startswith(">")


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip(" \t"))


def _is_heading(line: str) -> bool:
    return line.lstrip().startswith("#")


def _item_range(lines: list[str], i: int) -> tuple[int, int] | None:
    """The (lo, hi) inclusive range of the WHOLE list item holding line `i`: its
    opening line, its continuation lines, blank lines inside it, nested items
    and headings indented inside it. A sibling item, a dedented line after a
    blank, or a heading at the item's own indent ends it. None when `i` is in no
    list item. The innermost item wins, so a claim in a nested item is read
    against that item, not the parent's."""
    if _is_heading(lines[i]):
        return None
    if _LIST_ITEM_RX.match(lines[i]):
        k = i
    else:
        cur = _indent(lines[i])
        k = None
        seen_blank = False
        for j in range(i - 1, -1, -1):
            ln = lines[j]
            if not ln.strip():
                seen_blank = True
                continue
            if _is_heading(ln):
                break
            if _LIST_ITEM_RX.match(ln):
                # indented under it, or a lazy continuation (no blank between)
                if _indent(ln) < cur or (cur == _indent(ln) and not seen_blank):
                    k = j
                break
            if _indent(ln) < cur:
                break
        if k is None:
            return None
    base = _indent(lines[k])
    hi = k
    blank_run = False
    for m in range(k + 1, len(lines)):
        ln = lines[m]
        if not ln.strip():
            blank_run = True
            continue
        ind = _indent(ln)
        if _is_heading(ln) and ind <= base:
            break
        if _LIST_ITEM_RX.match(ln):
            if ind > base:
                hi, blank_run = m, False
                continue
            break
        if ind > base or not blank_run:   # a continuation, or a lazy one
            hi, blank_run = m, False
            continue
        break
    return k, hi


def _para_range(lines: list[str], i: int, fenced: set[int]) -> tuple[int, int]:
    """The paragraph (or the item's own text) holding line `i`: contiguous
    non-blank lines, ending at a heading, a fence or a new list item. No cap:
    a sentence is bounded by its full stop, not by a line count."""
    def stops(j: int) -> bool:
        return (not lines[j].strip()) or _is_heading(lines[j]) or j in fenced

    lo = i
    while lo > 0 and not _LIST_ITEM_RX.match(lines[lo]) and not stops(lo - 1):
        lo -= 1
    hi = i
    while (hi + 1 < len(lines) and not stops(hi + 1)
           and not _LIST_ITEM_RX.match(lines[hi + 1])):
        hi += 1
    return lo, hi


def _block_bounds(lines: list[str], i: int, info: dict | None = None
                  ) -> tuple[int, int]:
    """The (lo, hi) inclusive window of lines read as evidence for line `i`.

    In a list item: the item (its continuation lines, blank lines inside it,
    nested items), at most `ITEM_REACH` lines either side. Outside one: its
    paragraph, at most `WINDOW` lines either side; a blank line, a heading or a
    list item ends it. Either way, when the block ends in a colon, or the hit is
    itself a heading, the next block after any blank lines is read too
    (`COLON_REACH` lines of it): "in his words:" then a blank line then the
    quotation."""
    def stops(line: str) -> bool:
        return not line.strip() or _is_heading(line)

    def is_item(line: str) -> bool:
        return bool(_LIST_ITEM_RX.match(line))

    item = _item_range(lines, i)
    if item is not None:
        lo, hi = max(item[0], i - ITEM_REACH), min(item[1], i + ITEM_REACH)
    else:
        lo = i
        # Going up: stop at the top of this item (include the line that opens it).
        while lo > 0 and i - lo < WINDOW and not is_item(lines[lo]):
            if stops(lines[lo - 1]):
                break
            lo -= 1
        hi = i
        while hi + 1 < len(lines) and hi - i < WINDOW:
            if stops(lines[hi + 1]) or is_item(lines[hi + 1]):
                break
            hi += 1
    # Across a blank line after a colon, or after a heading.
    if _ENDS_COLON_RX.search(lines[hi].rstrip()) or (hi == i and _is_heading(lines[i])):
        j = hi + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j < len(lines) and not _is_heading(lines[j]):
            end = j
            while (end + 1 < len(lines) and end - j < COLON_REACH - 1
                   and lines[end + 1].strip() and not _is_heading(lines[end + 1])):
                end += 1
            hi = end
            if info is not None:
                info["extended"] = True
    return lo, hi


def _strip_code(text: str) -> str:
    return _INLINE_CODE_RX.sub(" ", text)


def _blank(m: re.Match) -> str:
    return re.sub(r"[^\n]", " ", m.group(0))


def _code_free_lines(lines: list[str], fenced: set[int]) -> list[str]:
    """Every line with its inline code spans blanked to spaces, the spans
    paired over the whole paragraph rather than line by line, because a span
    may wrap across a line break (160/1330 AT15): read one line at a time, the
    closing backtick at the top of the next line pairs with the wrong opener
    and an example of the grammar in backticks is read as prose. Lengths and
    line breaks are kept, so an offset into a line means the same in both."""
    out = list(lines)
    i = 0
    while i < len(lines):
        if not lines[i].strip() or i in fenced:
            i += 1
            continue
        j = i
        while j + 1 < len(lines) and lines[j + 1].strip() and j + 1 not in fenced:
            j += 1
        joined = _INLINE_CODE_RX.sub(_blank, "\n".join(lines[i:j + 1]))
        out[i:j + 1] = joined.split("\n")
        i = j + 1
    return out


def _quote_crosses_edge(text: str) -> bool:
    """An odd number of quote marks: a quotation opens or closes past the block
    (a long quotation of his words runs more lines than the window holds)."""
    if text.count('"') % 2:
        return True
    return text.count("“") != text.count("”")


def _quote_opens_near(para: str, para_first_line: int, i: int) -> bool:
    """A quotation in the hit's own paragraph that OPENS within `WINDOW` lines
    of the hit counts however far it runs (a long quotation of his words closes
    past the window), and so does a paragraph with an odd number of quote marks
    (one runs past the paragraph)."""
    if _quote_crosses_edge(para):
        return True
    for m in _QUOTE_RX.finditer(para):
        line = para_first_line + para.count("\n", 0, m.start())
        if abs(line - i) <= WINDOW:
            return True
    return False


def _has_evidence(block: list[str], sentence: str = "",
                  quote_near: bool = False,
                  code_free: list[str] | None = None) -> bool:
    """`code_free` is `block` with its inline code blanked (`_code_free_lines`);
    without it each line is stripped on its own."""
    if any(_is_blockquote(ln) for ln in block):
        return True
    joined = "\n".join(block)
    if code_free is None:
        code_free = [_strip_code(x) for x in block]
    text = "\n".join(code_free)
    if any(_SHORT_QUOTE_RX.search(ln) and _SAID_RX.search(ln) for ln in code_free):
        return True
    if quote_near:
        return True
    # A citation usually IS in backticks (a path, a board id), so it reads the
    # raw block; a quotation and a demotion read the block with code removed,
    # because an example in backticks is not his words or anybody's call.
    return bool(_QUOTE_RX.search(text) or _CITATION_RX.search(joined)
                or _CITATION_CS_RX.search(joined) or _DEMOTION_RX.search(text)
                or _ADR_NAME_RX.search(sentence))


def _sentence_of(para: str, off: int) -> tuple[str, int]:
    """The sentence of `para` holding offset `off`, and `off` within it."""
    starts = [0] + [m.end() for m in _SENT_END_RX.finditer(para)]
    s = max(x for x in starts if x <= off)
    later = [x for x in starts if x > off]
    e = later[0] if later else len(para)
    return para[s:e], off - s


def _names_principal(sent: str, start: int) -> bool:
    """Does the sentence name the principal for the `ruled` at `start`: a
    pronoun or role word anywhere in it, a name right before it, or `by Name`."""
    if _PRINCIPAL_WORD_RX.search(sent):
        return True
    m = _NAME_BEFORE_RX.search(sent[:start])
    if m and m.group(1).lower() not in _NOT_A_NAME:
        return True
    m = _RULED_BY_NAME_RX.match(sent[start:])
    return bool(m and m.group(1)[0].isupper()
                and m.group(1).lower() not in _NOT_A_NAME)


def _candidates(text: str):
    """(kind, start, end, word) of every attribution word in `text`, in order."""
    out = []
    for kind, rx in (("ruled", _RULED_RX), ("role", _ROLE_RX),
                     ("name", _NAME_RULING_RX)):
        for m in rx.finditer(text):
            out.append((kind, m.start(), m.end(), m.group(0)))
    out.sort(key=lambda c: c[1])
    return out


def _is_claim(kind: str, sent: str, start: int, end: int) -> bool:
    """Is this occurrence a claim that he decided, once pending and negated
    forms, adjective uses and a sentence that names nobody are set aside?"""
    before = sent[:start]
    after = sent[end:]
    if kind == "ruled":
        if _PENDING_BEFORE_RULED_RX.search(before):
            return False
        if _ADJ_BEFORE_RULED_RX.search(before) or _ADJ_AFTER_RULED_RX.match(after):
            return False
        if _AS_RULED_RX.search(before) and not re.match(r"\s+by\b", after, re.I):
            return False
        if _RULED_DATED_RX.match(sent[start:]):
            return True
        return _names_principal(sent, start)
    if _PENDING_BEFORE_ROLE_RX.search(before) or _PENDING_AFTER_ROLE_RX.match(after):
        return False
    if _FOR_ROLE_RX.search(before) and not _REASON_FOR_RX.search(before):
        return False
    return True


def _is_decision_record(path: str) -> bool:
    """A file under a `decisions/` directory is itself the record of a decision:
    the ADR body states what was decided and by whom, so the form check has
    nothing to ask of it."""
    return "decisions" in path.replace("\\", "/").split("/")[:-1]


def _first_claim(lines: list[str], i: int, fenced: set[int],
                 code_free: list[str] | None = None
                 ) -> tuple[str, str, bool] | None:
    """(the attribution word of line `i` that is a claim, its sentence, whether
    a quotation of his opens near it), or None."""
    if code_free is None:
        code_free = _code_free_lines(lines, fenced)
    text = code_free[i]
    cands = _candidates(text)
    if not cands:
        return None
    plo, phi = _para_range(lines, i, fenced)
    stripped = code_free[plo:phi + 1]
    para = "\n".join(stripped)
    base = sum(len(x) + 1 for x in stripped[:i - plo])
    for kind, start, end, word in cands:
        sent, rel = _sentence_of(para, base + start)
        if _is_claim(kind, sent, rel, rel + (end - start)):
            return word, sent, _quote_opens_near(para, plo, i)
    return None


def scan_text(text: str, path: str, lines_of_interest: set[int] | None = None,
              marker_deferments: list | None = None) -> list[Finding]:
    """Findings in one Markdown file's text. `lines_of_interest` (one-based) is
    the added-line set of a diff plane; None means every line.

    `marker_deferments`, when given, collects the `review-by` of each allow
    marker that exempted a block (110/060 part 4). Warn-only: it changes no
    finding."""
    if _is_decision_record(path):
        return []
    lines = text.splitlines()
    fenced = _fenced(lines)
    code_free = _code_free_lines(lines, fenced)
    findings: list[Finding] = []
    for i, line in enumerate(lines):
        lineno = i + 1
        if lines_of_interest is not None and lineno not in lines_of_interest:
            continue
        if i in fenced or _is_blockquote(line):
            continue
        claim = _first_claim(lines, i, fenced, code_free)
        if claim is None:
            continue
        word, sentence, quote_near = claim
        info: dict = {}
        lo, hi = _block_bounds(lines, i, info)
        block = lines[lo:hi + 1]
        block_free = code_free[lo:hi + 1]
        # A block read past a colon or a heading may end inside a long quotation.
        quote_near = quote_near or (info.get("extended", False)
                                    and _quote_crosses_edge("\n".join(block_free)))
        if _has_evidence(block, sentence, quote_near, block_free):
            continue
        if allowmarker.present(ALLOW_RX, "\n".join(block)):
            if marker_deferments is not None:
                allowmarker.record_text_marker_deferments(
                    marker_deferments, ALLOW_RX, "\n".join(block), path, lo + 1)
            continue
        findings.append(Finding(path, lineno, word,
                                report.safe_text(line.strip())[:120]))
    return findings


def _is_generated_board(root: Path, rel: str) -> bool:
    return rel == "docs/ROADMAP.md" and (root / "docs" / "roadmap").is_dir()


# ------------------------------------------------------------ the planes --

def _in_scope(rel: str, scopes: list[str]) -> bool:
    if not scopes:
        return True
    for s in scopes:
        if s in (".", "") or rel == s or rel.startswith(s.rstrip("/") + "/"):
            return True
    return False


def _rel_scopes(root: Path, paths: list[str]) -> list[str]:
    """Positional paths as repo-relative POSIX strings; an absolute one is
    rendered from `root` (the floor hands absolute paths on the CI plane)."""
    out = []
    for p in paths:
        if Path(p).is_absolute():
            try:
                out.append(Path(p).resolve().relative_to(root).as_posix())
            except ValueError:
                continue
        else:
            out.append(p.rstrip("/"))
    return out


def _note_read(cov: dict | None, text: str) -> None:
    """115/130 coverage: one more file opened, and the lines it held."""
    if cov is not None:
        cov["files"] = cov.get("files", 0) + 1
        cov["lines"] = cov.get("lines", 0) + len(text.splitlines())


_HUNK_COUNTS_RX = re.compile(r"^@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")


def _norm(text: str) -> str:
    return " ".join(text.split())


def removed_text(raw: bytes) -> str:
    """Every removed line of a `--unified=0` diff, whitespace collapsed and
    joined by single spaces, in diff order: the text the diff takes away
    (160/1330 AT3)."""
    parts: list[str] = []
    old_rem = new_rem = 0
    for b in raw.split(b"\n"):
        line = b.decode("utf-8", "replace")
        if line.endswith("\r"):
            line = line[:-1]
        if old_rem or new_rem:
            kind = line[:1]
            if kind == "-" and old_rem:
                old_rem -= 1
                parts.append(_norm(line[1:]))
            elif kind == "+" and new_rem:
                new_rem -= 1
            elif kind == " ":
                old_rem, new_rem = max(old_rem - 1, 0), max(new_rem - 1, 0)
            continue
        m = _HUNK_COUNTS_RX.match(line)
        if m:
            old_rem = 1 if m.group(1) is None else int(m.group(1))
            new_rem = 1 if m.group(2) is None else int(m.group(2))
    return " ".join(p for p in parts if p)


def drop_moved(linenos: set[int], text: str, removed: str) -> set[int]:
    """`linenos` less the added lines whose text the same diff also removes:
    a line moved to another file, a file renamed or split, or a paragraph
    re-wrapped is old text, and "additions only" means it is not judged again
    (160/1330 AT3). The test is on words, whitespace collapsed, so a line
    re-wrapped from the end of one old line and the start of the next still
    matches. An edited line, a single word changed, is new text and is read."""
    if not removed:
        return linenos
    lines = text.splitlines()
    kept = set()
    for n in linenos:
        t = _norm(lines[n - 1]) if 0 < n <= len(lines) else ""
        if t and t in removed:
            continue
        kept.add(n)
    return kept


def _staged_removed(root: Path) -> str:
    """The removed text of the staged change, every `.md` path and deletion
    included, renames not followed (so a moved file's old lines are here)."""
    out = report.pinned_diff(root, "--cached", "--unified=0", "--no-color",
                             "--no-ext-diff", "--no-relative", "--no-renames",
                             "--src-prefix=a/", "--dst-prefix=b/", "--", "*.md")
    if out.returncode != 0:
        raise ConfigError("git diff --cached failed: "
                          f"{out.stderr.decode('utf-8', 'replace').strip()}")
    return removed_text(out.stdout)


def scan_staged(root: Path, paths: list[str],
                cov: dict | None = None,
                marker_deferments: list | None = None
                ) -> tuple[list[Finding], int]:
    """Added lines of every staged `.md` file, in scope, against its index copy."""
    added = report.staged_added_by_path()
    rc, kept = report.scope_staged(NAME, added, paths, "docs/")
    if rc is not None:
        raise SystemExit(rc)
    if cov is not None:
        cov["staged_candidates"] = 0
    findings: list[Finding] = []
    scanned = 0
    removed: str | None = None
    for rel, linenos in sorted(kept.items()):
        if not rel.endswith(".md") or _is_generated_board(root, rel):
            continue
        if cov is not None:
            cov["staged_candidates"] += 1
        with report.staged_blob(rel) as stream:
            text = stream.read().decode("utf-8", "replace")
        scanned += 1
        _note_read(cov, text)
        if removed is None:
            removed = _staged_removed(root)
        linenos = drop_moved(linenos, text, removed)
        findings.extend(scan_text(text, rel, linenos, marker_deferments))
    return findings, scanned


def _git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True)


def _has_parent(root: Path) -> bool:
    out = _git(root, "rev-list", "--parents", "-n", "1", "HEAD")
    return out.returncode == 0 and len(out.stdout.split()) > 1


def scan_against(root: Path, rev: str, paths: list[str],
                 cov: dict | None = None,
                 marker_deferments: list | None = None
                 ) -> tuple[list[Finding], int, str]:
    """Added lines of every `.md` file between `rev` and HEAD, in scope.
    Returns (findings, files scanned, a note for the head line)."""
    verify = _git(root, "rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}")
    if verify.returncode != 0:
        if rev == "HEAD^" and not _has_parent(root):
            return [], 0, "first commit: nothing to compare"
        raise ConfigError(f"cannot resolve revision {rev!r}; refusing to pass over it")
    diff = report.pinned_diff(root, "--unified=0", "--no-ext-diff", "--no-color",
                              "--no-renames", "--src-prefix=a/", "--dst-prefix=b/",
                              rev, "HEAD", "--", "*.md")
    if diff.returncode != 0:
        raise ConfigError(f"git diff failed: {diff.stderr.decode('utf-8', 'replace').strip()}")
    scopes = _rel_scopes(root, paths)
    added: dict[str, set[int]] = {}
    for rel, lineno, _text in report.parse_added_lines(diff.stdout):
        added.setdefault(rel, set()).add(lineno)
    removed = removed_text(diff.stdout)
    findings: list[Finding] = []
    scanned = 0
    for rel, linenos in sorted(added.items()):
        if not rel.endswith(".md") or not _in_scope(rel, scopes) \
                or _is_generated_board(root, rel):
            continue
        show = _git(root, "show", f"HEAD:{rel}")
        if show.returncode != 0:
            raise ConfigError(f"git show HEAD:{rel} failed: "
                              f"{show.stderr.decode('utf-8', 'replace').strip()}")
        scanned += 1
        text = show.stdout.decode("utf-8", "replace")
        _note_read(cov, text)
        linenos = drop_moved(linenos, text, removed)
        findings.extend(scan_text(text, rel, linenos, marker_deferments))
    return findings, scanned, ""


def scan_pushed(root: Path, paths: list[str], cov: dict | None = None,
                marker_deferments: list | None = None
                ) -> tuple[list[Finding], int, str]:
    """The CI plane over the whole push (160/1330 AT5): the lines added since
    the event's `before` (or a pull request's base), worked out as the message
    plane's checks do (`commitmsg.pushed_range`). With no event, or a base not
    in the clone, it reads `HEAD^` and says so; on a first commit, nothing."""
    spec, why = commitmsg.pushed_range(root)
    if not spec or spec == "HEAD":
        return [], 0, "first commit: nothing to compare"
    base = spec[:-len("..HEAD")] if spec.endswith("..HEAD") else "HEAD^"
    findings, scanned, note = scan_against(root, base, paths, cov, marker_deferments)
    return findings, scanned, (f"{why}; {note}" if why and note else why or note)


def scan_tree(root: Path, paths: list[str],
              cov: dict | None = None,
              marker_deferments: list | None = None
              ) -> tuple[list[Finding], int, int]:
    """Whole tree: every `.md` under the targets, every line. Report only."""
    targets = report.resolve_targets(root, paths or ["."])
    rc = report.refuse_missing_paths(NAME, targets)
    if rc is not None:
        raise SystemExit(rc)
    findings: list[Finding] = []
    scanned = 0
    touched = 0
    for target in targets:
        files = [target] if target.is_file() else filewalk.walk_files(target, _SKIP_DIRS)
        for path in files:
            # A symlinked file is not read (160/1330 AT12): one pointing out of
            # the repo has no repo path, and one pointing at an in-repo file
            # would read that file under a `.md` name.
            if path.suffix != ".md" or path.is_symlink() or not path.is_file():
                continue
            try:
                rel = path.resolve().relative_to(root).as_posix()
            except ValueError:
                continue
            if _is_generated_board(root, rel):
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            _note_read(cov, text)
            hits = scan_text(text, rel, None, marker_deferments)
            scanned += 1
            touched += 1 if hits else 0
            findings.extend(hits)
    return findings, scanned, touched


# ------------------------------------------------------------- reporting --

def render(findings: list[Finding], *, blocking: bool, mode: str, scanned: int,
           note: str, touched: int | None = None) -> str:
    until = ATTRIBUTION_WARN_UNTIL.isoformat()
    lines: list[str] = []
    if not findings:
        where = f"{note} " if note else ""
        lines.append(report.clean_head(
            NAME, f"{where}no attribution to the principal without his words "
                  f"({scanned} file(s) read)."))
    elif blocking:
        # The CI plane blocks a build, not a commit (160/1330 AT14).
        lines.append(report.findings_head(
            NAME, len(findings), "unquoted attribution(s)",
            " in added lines — commit blocked." if mode == "staged"
            else " in added lines — blocked."))
    elif mode == "tree":
        lines.append(
            f"⚠ {NAME}: {len(findings)} unquoted attribution(s) in the tree "
            f"(whole-tree report only: exit 0). {touched} of {scanned} file(s).")
    else:
        lines.append(
            f"⚠ {NAME}: {len(findings)} unquoted attribution(s) in added lines "
            f"(warning; blocking from {until}).")
    if findings and note:
        lines.append(f"  ({note})")
    for f in findings[:MAX_LISTED]:
        # The path is tracked text a pull request can land, as the excerpt
        # is (160/1330 AT6).
        lines.append(f"  {report.safe_text(f.path)}:{f.line}  [{f.word}] {f.excerpt}")
    if len(findings) > MAX_LISTED:
        lines.append(report.over_cap_line(len(findings) - MAX_LISTED, MAX_LISTED))
    if findings:
        # The citation first (160/1330 AT13): it puts no words of his
        # beside his name in a public record.
        lines.append("  Cite where his words live, quote him, say it is an "
                     "agent's decision, or add '"
                     f"<!-- {ALLOW_MARKER}: <reason> -->'.")
    return "\n".join(lines)


def _main(argv: list[str] | None) -> int:
    ap = argparse.ArgumentParser(
        prog=NAME,
        description="An attribution to the principal carries a quotation of "
                    "him, a citation of where he said it, or says it is an "
                    "agent's decision.")
    ap.add_argument("paths", nargs="*",
                    help="files or directories to scan (default: the whole "
                         "repo). Repo-relative with --staged")
    ap.add_argument("--root", default=".", help="repo root")
    ap.add_argument("--staged", action="store_true",
                    help="the hook plane: lines this commit adds")
    ap.add_argument("--against", default=None, metavar="REV",
                    help="the CI plane: lines added between REV and HEAD")
    ap.add_argument("--range", choices=["pushed"], default=None,
                    help="the CI plane over the whole push: lines added since "
                         "the event's base (HEAD^ when none is known)")
    ap.add_argument("--warn", action="store_true",
                    help="report findings but exit 0 for them")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--selftest", action="store_true",
                    help="prove the tool against its own fixtures, then exit")
    args = ap.parse_args(argv)

    if args.selftest:
        return report.quiet_selftest(NAME, _selftest)
    if sum((args.staged, args.against is not None, args.range is not None)) > 1:
        return report.broken(NAME, "--staged, --against and --range are mutually "
                                   "exclusive")

    root = Path(args.root).resolve()
    rc = report.refuse_missing_root(NAME, root, args.root)
    if rc is not None:
        return rc

    note = ""
    touched: int | None = None
    cov: dict = {"files": 0, "lines": 0}
    marker_deferments: list = []
    if args.staged:
        rc = report.refuse_other_repo(NAME, root)
        if rc is not None:
            return rc
        try:
            findings, scanned = scan_staged(root, args.paths, cov, marker_deferments)
        except report.STAGED_DIFF_FAILURES as e:
            return report.git_diff_failed(NAME, e)
        mode = "staged"
    elif args.against is not None:
        findings, scanned, note = scan_against(root, args.against, args.paths, cov,
                                                  marker_deferments)
        mode = "against"
    elif args.range is not None:
        findings, scanned, note = scan_pushed(root, args.paths, cov, marker_deferments)
        mode = "against"
    else:
        findings, scanned, touched = scan_tree(root, args.paths, cov, marker_deferments)
        mode = "tree"

    gating = mode != "tree"
    unread = report.nothing_staged(cov.get("staged_candidates"))
    blocks = gating and bool(findings) and not args.warn and not warn_only_today()
    reported_not_blocking = 0 if blocks else len(findings)

    if args.json:
        print(json.dumps({
            "clean": not blocks,
            "mode": mode,
            "warn": args.warn,
            "scanned_files": scanned,
            "files_with_findings": touched,
            "findings": [asdict(f) for f in findings],
            "blocking": blocks,
            "until": ATTRIBUTION_WARN_UNTIL.isoformat(),
            "coverage": report.coverage_dict(cov["files"], cov["lines"],
                                             in_scope=not unread),
            "deferments": allowmarker.deferments_dict(marker_deferments),
        }, indent=2))
    else:
        print(render(findings, blocking=blocks, mode=mode, scanned=scanned,
                     note=note, touched=touched))
        print(report.advisory_count_line(NAME, reported_not_blocking))
        print(report.coverage_line(cov["files"], cov["lines"],
                                   not_in_scope=unread))
        if args.warn and findings and gating:
            print(report.WARN_NOTICE)
        # 110/060 part 4: no ignore file, so only a dated marker prints this.
        for ln in allowmarker.marker_deferment_lines(marker_deferments):
            print(ln)
    return report.exit_code(blocks)


def main(argv: list[str] | None = None) -> int:
    return report.guarded_main(NAME, _main, argv, (ConfigError,))


def _selftest() -> int:
    """Minimal smoke test: the shape of each detector over fixtures."""
    fails: list[str] = []

    def check(name: str, got, want) -> None:
        if got != want:
            fails.append(f"{name}: got {got!r}, want {want!r}")

    def hits(text: str) -> int:
        return len(scan_text(text, "x.md"))

    check("a bare ruled naming him", hits("He ruled this on 2026-08-23.\n"), 1)
    check("a bare ruled naming nobody", hits("It was applied as ruled.\n"), 0)
    check("a dated ruled", hits("The port-forward, ruled 2026-08-23.\n"), 1)
    check("a pending form", hits("Awaiting his ruling on the name.\n"), 0)
    check("under decisions/", len(scan_text("He ruled it.\n", "docs/decisions/1.md")), 0)
    check("ruled out", hits("We ruled that out on 2026-08-23.\n"), 0)
    check("overruled", hits("It was overruled.\n"), 0)
    check("a quote nearby clears it",
          hits('He ruled, in his words: "Build the check".\n'), 0)
    check("his ruling", hits("See his ruling on this.\n"), 1)
    check("demoted", hits("He ruled by no one: the run's choice.\n"), 0)
    check("inline code", hits("`ruled 2026-08-23` is the phrase.\n"), 0)
    check("fenced", hits("```\nruled 2026-08-23\n```\n"), 0)
    check("blockquote line", hits("> ruled 2026-08-23\n"), 0)
    check("citation", hits("He ruled, see decisions/0005-going-public.md.\n"), 0)
    check("allow marker",
          hits("He ruled. <!-- attribscan:allow: a worked example -->\n"), 0)
    check("bare marker", hits("He ruled. <!-- attribscan:allow -->\n"), 1)
    for f in fails:
        print(f"{NAME} selftest FAIL: {f}", file=sys.stderr)
    print(f"{NAME} selftest: {'FAILED' if fails else 'ok'} ({len(fails)} failure(s))")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
