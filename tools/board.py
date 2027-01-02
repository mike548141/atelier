#!/usr/bin/env python3
"""board — the roadmap is one file per item; ROADMAP.md is its generated index.

WHY THE BOARD SPLIT (ADR 2026-08-15, Mike's ruling)
----------------------------------------------------
One 4,000-line ROADMAP.md was simultaneously the unit of contention (every
session edits it, and a wholesale revert destroyed a sibling session's in-flight
work), the unit of reading (~67k tokens at every session open), and the unit of
truth for a hundred-plus independent items whose "done" was asserted in prose
and drifted from the tree five recorded times. Splitting the store to one file
per item under `docs/roadmap/` fixes all three at the grain where they occur:
two sessions on different items now touch different files; the session-start
read is a short index; and an item's own `git log` is its provenance — which
commit flipped its state, and what work that commit carried.

THE LAYOUT THIS TOOL OWNS
--------------------------
    docs/roadmap/README.md              board preamble (checkbox legend etc.)
    docs/roadmap/<NN>-<section>/README.md   section narrative, verbatim
    docs/roadmap/<NN>-<section>/<NN>-<slug>.md  ONE item: its checkbox line
                                          first, continuations beneath
    docs/ROADMAP.md                     GENERATED index — never hand-edited

Item files keep the board's existing checkbox grammar VERBATIM — `- [ ]` open,
`- [~] (claimed …)`, `- [x]` done, `- ⏳` a queued-review pointer — because
every scanner that reads items (`harvestscan`, `pointerscan`, `sizescan`)
already speaks that grammar, and a second state vocabulary (frontmatter) would
be one fact in two homes. State lives in the item file's first line and nowhere
else; the index derives from it.

WHY THE INDEX IS COMMITTED AND CHECKED, NOT HAND-KEPT
------------------------------------------------------
A committed derived file can drift from its source — the estate's most-recorded
defect class. So this tool is wired into the floor as a CHECK: a commit whose
index does not match its item files fails, with the remedy printed (run
`--rebuild`) — on CI unconditionally; at the hook, `--staged` (below) reads the
git INDEX rather than the worktree, the same plane harvestscan's HV4 reads for
the identical reason: the hook's question is what this commit is about to make
true, which is neither HEAD nor an unstaged edit lying dirty in the same
checkout. That closes the two live slips BS1 named (2026-08-15) — an index
rebuilt but never staged, and a rebuild that read a sibling's unstaged item
line off the worktree and baked it into the committed index — because both are
content the INDEX never had. A sibling's UNSTAGED line is what that guards: a
sibling's STAGED line is this commit's content whoever staged it, so it is
baked and accepted by construction, and `git diff --cached` before the commit
is the check for it (CONCURRENCY.md § The trigger). `--rebuild --from-index`
(below) is the matching write-side fix: it regenerates from the same plane,
so a claimer at a dirty primary checkout (CONCURRENCY.md § Claiming work)
never absorbs a sibling's unstaged line into the file it is about to stage.
CI keeps the plain (worktree) form — a CI checkout has no unstaged state to confuse it with, so
the worktree already IS the committed tree there, and `--staged` would answer
a question CI cannot ask (BS1 → `010/020`, FUNDED 2026-08-17, landed
2026-09-20). Two sessions closing different items both regenerate; if their
index hunks collide, the resolution is deterministic — regenerate again after
the merge. The index never writes `[x]`, so `sizescan`'s cold-content gate (a
`[x]` on the hot path) can never fire on a generated line.

WHAT THE INDEX LISTS (010/210, the principal's pick 2026-11-20, "Summary + open
only"). The index is read at every session open, and it carried one line per
item whatever its state, so much of what it carried was finished work. So
it now opens with a SUMMARY TABLE, one row per section with
its counts of open `[ ]`, claimed `[~]`, waiting-on-the-principal (`🎯` on the
state line) and review-queued (`⏳` on the state line) items, then lists ONLY
the unfinished items under each section that has any. "Unfinished" is a
marker that is not `[x]`, or a `⏳` in the state position of the state line
(`pointerscan.state_flags`: before the title's first word, never in title
prose): the review queue is the count of `⏳` state lines (`roadmap/README.md`), so a `[x]` line
still carrying `⏳` stays listed and counted rather than vanishing from the
count, and pointerscan's miscount warning still has something to point at. The
one exception is the archive section (`ARCHIVE_SECTION`, 010/280 item 4): a
done item there is history, so a `⏳` it carried from the old board is neither
listed nor counted, and the section reads zero in every column. A
section with nothing listed takes its table row alone, marked `✅`, and no
heading below. Item files are untouched; a finished item stays in its
section's folder.

The index opens with a GENERATED marker line. Scanners that lint *item* grammar
(`pointerscan`) skip any file carrying it — the index's one-line renderings are
projections, not the items themselves.

CHILD REPOS. A repo with no `docs/roadmap/` directory is not using the split
board; the check reports not-in-scope and exits 0. That is the same graceful
posture every scoped scanner takes, and it is not fail-open: the check's
subject (a generated index) does not exist where the store does not.

WHAT THE GENERATOR MAY NOT ASSUME (learned from the first child, 2026-08-17).
This tool writes text that is READ somewhere it was never written for, so
every string it emits into a committed file must be true in a repo that is
not this one. Two ways that failed at once when `faves` adopted the board:
the banner named `tools/board.py`, which exists only where the tool lives —
children CALL the floor's tools and never vendor them (ADR 0008) — and the
section links repeated their own path as the link TEXT, which `pathscan`
resolves, so a clean child produced one false finding per section on every
commit. Hence `rebuild_cmd()`: repo-relative where the tool is inside the
tree, the hook's own resolution order where it is not (`rebuild_cmd` carries
the exact string), and NEVER an absolute path, which would put a machine-local
fact into a public file.

THE INDEX'S LINE-WIDTH PROMISE, AS TESTED (160/220, BG3). A generated index
line passes `wrapscan` unscoped, in a repo with no ignore file, because it
ends in a store path and no space of it lies past column 85 (`_fit_title`).
That is a property of the RENDERER, so `test_board.py` and `--selftest` run
the real `wrapscan` over generated output rather than restating its rule. One
case is NOT held, and is stated rather than hidden: an item whose state line
carries a sibling scanner's allow-marker (`datescan:allow`, …) and no
`wrapscan:allow` projects that marker onto the index line, and `wrapscan`
exempts marker padding only when the text BEFORE the marker already fits in
85 columns, which the path seldom allows. Add `wrapscan:allow: <reason>` to
the source marker (`<!-- datescan:allow: r; wrapscan:allow: r -->`); it
travels with the rest and exempts the line. Whether a GENERATED marker should
exempt a file from the prose gates fleet-wide is a floor-policy question this
tool does not decide (board item `010/070`).

STATED RESIDUAL — THE 2026-08 GAP RETIRED 2026-09-20 (010/020, BS1's
fund). The gap above used to be permanent: `--check` compared the WORKTREE's item files against the
WORKTREE's index unconditionally, so a commit that staged an item edit
without the rebuilt index — or one that staged a rebuild which had quietly
absorbed a sibling's dirty item line — passed the hook every time, on nothing
stronger than "worktree happened to agree with itself", and only failed later
on CI. `--staged` closes it by reading the INDEX instead, on both sides of
the comparison: the built-index side reads item files via `git show :path`,
and the against side reads the committed `docs/ROADMAP.md` the same way,
so the question answered is "does what's about to be committed already
agree with itself" — never "does the working directory agree with itself",
which is the question that let both slips through. `--rebuild --from-index`
is the write-side twin, for regenerating cleanly at a dirty primary checkout.
What is NOT claimed: this does not protect a commit that stages BOTH a stale
item edit and a stale index together in one deliberate act — that is not a
plane confusion, it is just a wrong commit, and no check on which plane to
read defends against staging the wrong content on purpose.

LIVE RESIDUALS (named by the 2026-09-25 cold pass, BA7). (1) A sibling's
STAGED state line is baked by `--rebuild --from-index` and accepted by
`--check --staged`, because it is the commit's own staged content; the hook
does block a pathspec commit that carries the baked index line without its
item. (2) At a dirty checkout the worktree `--check` reds and prints the plain
`rebuild` remedy, which if run reads the worktree and absorbs the sibling's
unstaged line; the hook then catches that (the staged plane disagrees), so the
loop corrects itself, but the printed advice is wrong for that state: use
`--rebuild --from-index` there. (A staged item whose path git quotes was a
third; it is fixed, 115/260.)

Exit codes:  0 clean/not-in-scope · 1 stale index or invalid item file ·
2 environment error (bad root, `--staged`/`--from-index` outside a git
repo — the INDEX plane has no meaning without one — or a `git ls-files` that
fails there, which is never read as "no board", 160/390 SG6). `--selftest` proves the
core WORKTREE-plane logic offline; the INDEX plane needs a real git repo,
so it is proved by `test_board.py`'s git-backed test class instead.
"""

from __future__ import annotations

import argparse
import datetime
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from typing import Callable, NamedTuple

# `harvestscan` already named and solved this exact problem (HV4): which
# version of a tracked file a check should read — the WORKTREE (what's on
# disk, right for a hand-run or CI, where the checkout already IS the
# committed tree) or the INDEX (what's staged, right for the hook, because
# the hook's question is what THIS COMMIT is about to make true, and a
# sibling's dirty edit sitting in the same worktree is neither committed nor
# about to be). Reusing its vocabulary and its `git show :path` mechanism
# here answers the same question the same way instead of inventing a second
# one (BS1, 010/020's fund: "the same way harvestscan closed HV4").
sys.path.insert(0, str(Path(__file__).resolve().parent))
import harvestscan  # noqa: E402
import pointerscan  # noqa: E402  (the one reading of a state line's glyphs, 130/040)
import report  # noqa: E402

WORKTREE = harvestscan.WORKTREE
INDEX = harvestscan.INDEX

BOARD_DIR = "docs/roadmap"
INDEX_REL = "docs/ROADMAP.md"

# The section `archivecut` cuts a pre-split board archive into (010/280 item 4).
# Its `[x]` items are history: they stay out of every summary count, even one
# that still carries a `⏳` the old board wrote. `archivecut` reads this name;
# `pointerscan` owns the string so it exempts the same section.
ARCHIVE_SECTION = pointerscan.ARCHIVE_SECTION

# 130/040 changed what a state line's glyphs are (state position only, not
# title prose). A child that floats at floor@main would go red on `--check`
# with no act of its own, so for a window an index that is stale ONLY under the
# new reading, and current under the old one, passes with an advisory. From
# this date (UTC) it blocks. DELETE `_LEGACY_GLYPHS`, `_legacy_want` and the
# grace branch in `run_check` after the date, with the `legacy` parameter of
# `pointerscan.state_flags`.
BOARD_GLYPH_WARN_UNTIL = datetime.date(2027, 1, 31)

# True only while `_legacy_want` renders the index under the old reading.
_LEGACY_GLYPHS = False


def _utc_today() -> datetime.date:
    return datetime.datetime.now(datetime.timezone.utc).date()


def glyph_grace_open(today: datetime.date | None = None) -> bool:
    """True strictly before `BOARD_GLYPH_WARN_UNTIL` (UTC). Tests patch
    `_utc_today`; nothing at the command line reaches it."""
    return (today or _utc_today()) < BOARD_GLYPH_WARN_UNTIL

# The marker is matched as a PREFIX. This tool only WRITES it (and reads it
# off a tool's source in `_is_this_tool`, current spelling only); the legacy
# spelling `<!-- GENERATED by tools/board.py` is accepted by `pointerscan`
# alone, which owns the skip, so an index generated before 2026-08-17 keeps
# that skip until its next rebuild, which the check demands anyway (160/220,
# BG13: a second tuple here was defined, never read, and promised a
# two-spelling comparison this module does not make).
GENERATED_MARK = "<!-- GENERATED by board.py"

# Where this tool sits inside the tree it rebuilds, when it sits there at all.
# Used to answer "is the repo-relative rebuild command true for a reader of the
# index I am writing?" — see rebuild_cmd, which must not answer that from the
# executing file's own path.
SELF_REL = "tools/board.py"

# The banner names NO path. It used to say `python3 tools/board.py rebuild`,
# which is true only in the repo the tool lives in — children call the floor's
# tools and never vendor them (ADR 0008), so in every child the one instruction
# printed at the top of the one file readers are told never to hand-edit named
# a file that was not there. The HOW moved to the preamble, which is built
# against a known root and can therefore be true from where the reader stands.
GENERATED_LINE = (
    "<!-- GENERATED by board.py — do not hand-edit; edit docs/roadmap/ -->"
)

# The board's item grammar — the SAME shape harvestscan/pointerscan read, but
# anchored to column 0: an item file's state line is top-level by definition,
# and an indented match is a sub-bullet of the item, not a second item.
STATE_RE = re.compile(r"^-\s+(\[[ x~]\]|⏳)\s*(.*)$")

# Eye-flags lifted from the state line into the index, in the order shown.
FLAGS = ("🎯", "🔥", "🛑", "⏳", "🔎", "🤔")

# A claim fragment, surfaced in the index so "who has this" is one glance.
CLAIM_RE = re.compile(r"\(claimed [^)]*\)")

# A code span on the state line is a MENTION of a glyph, never a flag. An item
# ABOUT the queued-review glyph names it in backticks, and lifting it from there
# put that glyph on the item's index line, where a session counting the review
# queue counted it (130/020: two of the index's fifteen were such mentions).
# pointerscan strips code spans for the same reason before it reads a state.
CODE_SPAN_RE = re.compile(r"`[^`]*`")

TITLE_RE = re.compile(r"\*\*(.+?)\*\*")
# What the title's edges shed: spaces, em dashes and colons, and a hyphen only
# when it stands alone. `--list` keeps both dashes; `- title` and `title -` lose
# theirs (010/180).
_EDGE_LEAD_RE = re.compile(r"^(?:[ —:]|-(?=\s|$))+")
_EDGE_TRAIL_RE = re.compile(r"(?:[ —:]|(?<=\s)-|^-)+$")
LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
TITLE_MAX = 70

# The width at which `wrapscan` stops reading a line as prose (its LINE_LIMIT),
# and the least link text a CLAIMED index line is squeezed down to (320/730).
# wrapscan exempts a line whose overflow is one unbreakable token, and every
# index line ends in a store path, so the line passes while no whitespace sits
# past this column. The path itself may run as long as it likes.
WRAP_COLS = 85
TITLE_MIN = 24

# Allow-markers on the source state line travel to the generated line: the
# projection reproduces the exempted text (a verbatim title can carry a
# non-ISO date), so it inherits the exemption — found live on day one, when
# the index re-flagged a date its item file had already scoped-allowed.
ALLOW_COMMENT_RE = re.compile(r"<!--[^>]*\ballow\b[^>]*-->")


def slug(text: str, limit: int = 46) -> str:
    """Filesystem-safe kebab slug, the session-file convention."""
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-").lower()
    return text[:limit].rstrip("-") or "item"


class ItemState(NamedTuple):
    """An item's state line as the index projects it.

    `head` is the rest of the FIRST PHYSICAL line after the marker. `lines` is
    the LOGICAL first paragraph, one stripped entry per physical line: `head`
    (when it is not empty) and then its indented continuation lines. `rest`
    joins them with single spaces. Title and claim read `rest`; flags read
    `head`; allow-markers read the lines the title and claim came from.
    """
    marker: str
    head: str
    lines: tuple[str, ...]
    # A claim written as the item's last line, outside the first paragraph
    # (`_trailing_claim`); "" when there is none, or the paragraph has its own.
    trail: str = ""

    @property
    def rest(self) -> str:
        return " ".join(self.lines)


# A continuation line that opens a new Markdown block ends the paragraph, the
# way it does in the renderer: a sub-bullet or numbered step, a blockquote, a
# comment, a fence, a heading, a table row. Without this stop the "first
# paragraph" of an item with sub-bullets is the whole item — measured on this
# board at 010/170, where 458 indented sub-bullets sat directly under a state
# line with no blank line between, and 45 items carried a flag glyph only in
# that continuation prose, as a mention, never a flag.
_BLOCK_START_RE = re.compile(r"([-*+]|\d+[.)])(\s|$)|>|<!--|```|~~~|#|\|")


# The last line of an item, when it holds a claim and nothing else: the bare
# fragment or the fragment in one pair of `*…*` (the italic form a claim helper
# writes under a sub-block).
_TRAILING_CLAIM_RE = re.compile(r"\*?(\(claimed [^()]*\))\*?")


def _trailing_claim(lines: list[str], marker: str, paragraph: str) -> str:
    """The claim fragment on the item's LAST non-blank line, else "" (320/450).

    The paragraph read stops at a blank line or a new block, so a claim written
    after a sub-block (numbered steps, `##` sections) never reached the index.
    This reads that one place and no other: only a `[~]` item, only when its
    first paragraph holds no claim of its own (a backticked MENTION there does
    not count), only the final non-blank line, and only when that line is the
    claim and nothing else. A claim in the middle of the body is prose."""
    if marker != "[~]" or CLAIM_RE.search(_mask_code(paragraph)):
        return ""
    for last in reversed(lines):
        if last.strip():
            m = _TRAILING_CLAIM_RE.fullmatch(last.strip())
            return m.group(1) if m else ""
    return ""


def item_state(text: str) -> ItemState | None:
    """The item's state, read from its LOGICAL first paragraph, else None.

    Leading HTML comments and blank lines are tolerated — an item file may open
    with an allow-marker — but prose before the state line is a defect the
    check reports: state must be findable without reading the body.

    WHY THE PARAGRAPH, NOT THE LINE (010/170, from 320/450 §1). This read only
    the first physical line until 2026-10-18. `wrapscan`'s house width makes a
    wrapped first line the NORMAL shape once a bold title and a claim share
    it, so a title wrapped onto line two rendered truncated, and a
    `(claimed …)` fragment on line two never reached the index at all — a
    child's board carried four live claims and an index showing none of them.
    The paragraph is the state line plus every INDENTED continuation up to the
    first blank line, unindented line, or line that opens a new block
    (`_BLOCK_START_RE`).
    """
    lines = text.splitlines()
    for i, line in enumerate(lines):
        s = line.strip()
        if not s or s.startswith("<!--"):
            continue
        m = STATE_RE.match(line)
        if not m:
            return None
        head = m.group(2)
        parts = [head.strip()] if head.strip() else []
        for cont in lines[i + 1:]:
            c = cont.strip()
            if not c or not cont[0].isspace() or _BLOCK_START_RE.match(c):
                break
            parts.append(c)
        trail = _trailing_claim(lines[i + 1:], m.group(1), " ".join(parts))
        return ItemState(m.group(1), head, tuple(parts), trail)
    return None


def _escape_link_text(text: str) -> str:
    """`text` with `[` and `]` as character references, safe inside `[...]`.

    A bare `]` closes the generated link early and a `](` opens a different
    one, so a bracket in a bold title broke the line (320/450 §2). A backslash
    escape is not enough: `linkscan` still reads `\\](x)` as a link. A
    character reference renders as the bracket on GitHub and gives no scanner
    a bracket to read."""
    return text.replace("[", "&#91;").replace("]", "&#93;")


def index_title(rest: str) -> str:
    """The index line's link text: the item's bold title, links flattened.

    The fallback strips the claim first. `TITLE_RE` wants a CLOSED `**…**` span
    on the state line, and many real item files wrap the bold title across
    lines — so the state line carries an opening `**` and no closing one, the
    fallback takes the head of `rest`, and `rest` begins with the claim. The
    result rendered the claim twice on one line, once from `index_line` and
    once swallowed into the title (reported by a child, 2026-08-17).

    `[` and `]` come out as character references (320/450 §2).

    Two defects 010/180 closed:
      * A claim fragment INSIDE a closed bold span (a claim helper that writes
        it on line two of a wrapped title) projected into the title as well as
        the claim slot. It is cut out of the span; a backticked `(claimed …)`
        mention stays, as in `index_line`'s own claim read.
      * The edge strip took the dashes off a title that begins with a flag
        (`--list` read as `list`). A hyphen is now an edge separator only when
        it stands alone (`- title`, `title -`), not when it opens a word."""
    m = TITLE_RE.search(rest)
    raw = m.group(1) if m else CLAIM_RE.sub("", rest)
    if m:
        for c in reversed(list(CLAIM_RE.finditer(_mask_code(raw)))):
            raw = raw[:c.start()] + " " + raw[c.end():]
    raw = LINK_RE.sub(r"\1", raw)
    raw = raw.replace("*", "").replace("`", "")
    raw = _EDGE_LEAD_RE.sub("", raw)
    raw = _EDGE_TRAIL_RE.sub("", raw)
    for f in FLAGS:
        raw = raw.replace(f, "")
    raw = " ".join(raw.split())
    if len(raw) > TITLE_MAX:
        raw = raw[:TITLE_MAX].rsplit(" ", 1)[0] + "…"
    raw = raw or "(untitled)"
    return _escape_link_text(raw)


def _leading_glyph(head: str, drop: str = "") -> str:
    """The symbol an item puts before its bold title that is NOT a board flag
    (🚩, 💡, 🔑, 🎭, ✅ …), or "" (010/180).

    The index lifts the flags in `FLAGS` into their own column and the title is
    the bold span, so this glyph used to vanish from the index line. It is a
    signal the author chose, so it leads the title. Only a run of symbols
    counts: a claim, a flag, an arrow between flags (`🎯→✅`) and spaces are
    set aside, and anything with a letter, digit or ASCII mark in it (a
    parenthetical, a word) is prose, not a glyph, and is left out as before.
    `drop` is a glyph the line's own marker already shows (a done item's `✅`).
    A head with no bold span has no title boundary, so it carries none."""
    if "**" not in head:
        return ""
    pre = head.split("**", 1)[0]
    pre = CLAIM_RE.sub(" ", _mask_code(pre))
    for f in FLAGS:
        pre = pre.replace(f, " ")
    pre = pre.replace("→", " ")
    if drop:                       # the marker already shows it (`- ✅`)
        pre = pre.replace(drop, " ")
    pre = " ".join(pre.split())
    if pre and all(ord(c) > 127 and not c.isalnum() for c in pre.replace(" ", "")):
        return pre
    return ""


def _fit_title(title: str, room: int) -> str:
    """`title` cut at a word boundary so no space of it lies past `room` columns
    of link text, with `…` marking the cut. One word is always kept: a long last
    word is a single token, which is exactly what wrapscan lets through."""
    words = title.rstrip("…").split(" ")
    kept, used = [words[0]], len(words[0])
    for w in words[1:]:
        if used + 1 > room:          # the space before `w` would be past the limit
            break
        kept.append(w)
        used += 1 + len(w)
    if len(kept) < len(words) or title.endswith("…"):
        kept[-1] += "…"
    return " ".join(kept)


def _claim_for_index(claim: str, fixed: int) -> str:
    """The claim fragment as the index shows it, shortened only as far as the
    line needs (320/730).

    `fixed` is the width of everything on the line ahead of the claim, and the
    claim must leave `TITLE_MIN` columns of link text before `WRAP_COLS`. In
    order: the whole fragment; the date without the time; the date with the
    worktree name cut to fit. "Who has it" stays on the line: the full fragment
    is in the item file, one click away. A name too long to cut to 8 columns is
    left whole and the line overruns; it is rare and stated, not hidden."""
    def room(c: str) -> int:
        return WRAP_COLS - fixed - len(c) - 3     # two spaces, and the `[`
    if room(claim) >= TITLE_MIN:
        return claim
    m = re.match(r"\(claimed (\d{4}-\d\d-\d\d)(?:-\d{4})?, wt: ([^)]*)\)$", claim)
    if not m:
        return claim
    date, name = m.groups()
    short = f"(claimed {date}, wt: {name})"
    if room(short) >= TITLE_MIN:
        return short
    keep = max(8, len(name) - (TITLE_MIN - room(short)) - 1)
    return f"(claimed {date}, wt: {name[:keep]}…)" if keep < len(name) else short


def _mask_code(text: str) -> str:
    """`text` with each code span blanked to spaces of the same length, so a
    match position in the result is the same position in `text`.

    KNOWN SHAPE (160/970, PP6): this runs over the JOINED paragraph, as the
    Markdown renderer reads a span, which may wrap across lines. So an odd
    backtick on one line pairs with one on a later line, and an allow-marker or
    a claim sitting between them is masked as if it were inside the span. A
    paragraph written that way loses the marker or claim from its index line.
    Masking per physical line instead would wrongly unmask a span that does wrap,
    so the shape is stated here, not changed: close a span on the line that
    opens it."""
    return CODE_SPAN_RE.sub(lambda m: " " * len(m.group(0)), text)


def index_line(marker: str, rest: str, rel_link: str,
               head: str | None = None,
               markers: list[str] | None = None,
               trail: str = "") -> str:
    """One generated index line for an item. `[x]` renders ✅ by design.

    `rest` is the logical first paragraph (`ItemState.rest`), `head` the first
    physical line (`ItemState.head`; defaults to `rest` for a one-line item),
    `markers` the allow-markers to carry (default: every one in `rest`).
    What reads which, and why:

      * FLAGS read `head` only. A flag is an eye-signal placed before the
        title on the state line; the same glyph in continuation prose is a
        mention, and lifting it would put a false flag on the index line.
      * THE TITLE reads `rest`, so a bold title that wraps renders whole — but
        only a bold span that OPENS on the state line is the title. A head
        with no `**` takes the plain-text fallback over the whole paragraph,
        so a bold word deep in the prose is never promoted to the title.
      * THE CLAIM reads `rest` with code spans blanked, so a claim wrapped onto
        line two projects, and a backticked `(claimed …)` MENTION in the prose
        is never mistaken for one.
      * `trail` is a claim found on the item's last line (`_trailing_claim`);
        it fills the claim slot only when `rest` has none, so the claim shows
        once.
    """
    if head is None:
        head = rest
    glyph = {"[ ]": "- [ ]", "[~]": "- [~]", "[x]": "- ✅", "⏳": "- ⏳"}[marker]
    bare = pointerscan.state_flags(marker, head, legacy=_LEGACY_GLYPHS)
    flags = "".join(f for f in FLAGS if f in bare and f != marker)
    title = index_title(rest if "**" in head else rest.replace("**", ""))
    lead = _leading_glyph(head, "✅" if marker == "[x]" else "")
    if lead:
        title = f"{lead} {title}"

    # Flags and the claim fragment go BEFORE the link, and the reason is
    # mechanical, not taste. wrapscan exempts a line whose overflow is one
    # unbreakable token — which every item line is, because it ends in a
    # store path. Appending ` 🎯` put a space *after* that path, so the
    # overflow gained a legal wrap point and the exemption stopped applying:
    # in the first child, 13 of the index's 14 wrapscan findings were exactly
    # its 13 flagged lines, and nothing else. Leading them costs nothing, and
    # a reader gains a flag column that aligns instead of tracking flags to
    # ragged line ends. Allow-comments stay last — a trailing marker is how
    # every scanner reads them, and a line carrying one exempts itself anyway.
    line = glyph
    if flags:
        line += f" {flags}"
    if marker == "[~]":
        m = CLAIM_RE.search(_mask_code(rest))
        if m:
            line += f" {_claim_for_index(m.group(0), len(line))}"
        elif trail:
            line += f" {_claim_for_index(trail, len(line))}"
    # Squeeze the title to the room the prefix leaves (320/730). A no-op for an
    # unclaimed line, whose prefix is short; it bites when a claim is present.
    title = _fit_title(title, WRAP_COLS - len(line) - 2)
    line += f" [{title}]({rel_link})"
    if markers is None:
        markers = ALLOW_COMMENT_RE.findall(rest)
    for c in markers:
        line += f" {c}"
    return line


def _title_reach(state: ItemState) -> int:
    """How far into `state.rest` the index line's TITLE draws its text.

    The smallest run of whole lines whose own title equals the full title, as a
    character length into `rest`. For a bold title this is not used (the closed
    `**…**` span says where it ends); it is the plain-text fallback's reach: the
    title there is the first `TITLE_MAX` characters of the paragraph, so a line
    two fragment can be reproduced into the index line, and a marker written on
    that line has to travel with it (160/970, PP2)."""
    full = index_title(state.rest.replace("**", ""))
    for i in range(len(state.lines)):
        prefix = " ".join(state.lines[:i + 1])
        if index_title(prefix.replace("**", "")) == full:
            return len(prefix)
    return len(state.rest)


def projected_markers(state: ItemState) -> list[str]:
    """The allow-markers that travel to this item's index line.

    The projection reproduces text from the state line, the title and the
    claim, so it inherits the exemptions written on THOSE lines — the state
    line always, and each continuation line up to the one where the title or
    the claim ends. A marker further down the paragraph exempts prose the
    index never shows, and carrying it would exempt the index line (its link
    included) for nothing; a marker inside a code span is a mention. The
    title's reach is the closed bold span's end, or, with no closed bold span,
    the plain-text fallback's (`_title_reach`).
    """
    rest = state.rest
    masked = _mask_code(rest)
    end = len(state.lines[0]) if state.head.strip() else 0
    m = TITLE_RE.search(rest) if "**" in state.head else None
    if m:
        end = max(end, m.end())
    else:
        end = max(end, _title_reach(state))
    if state.marker == "[~]":
        m = CLAIM_RE.search(masked)
        if m:
            end = max(end, m.end())
    out: list[str] = []
    start = 0
    for ln in state.lines:
        if start >= max(end, 1):
            break
        for c in ALLOW_COMMENT_RE.findall(masked[start:start + len(ln)]):
            if c not in out:
                out.append(c)
        start += len(ln) + 1
    return out


def index_entry(text: str, rel_link: str) -> str | None:
    """The index line for one item file, or None if it has no state line."""
    state = item_state(text)
    if state is None:
        return None
    return _state_entry(state, rel_link)


def _state_entry(state: ItemState, rel_link: str) -> str:
    return index_line(state.marker, state.rest, rel_link, head=state.head,
                      markers=projected_markers(state), trail=state.trail)


def _head_flags(state: ItemState) -> str:
    """The flags standing in the state line's STATE position, read as the index
    reads them: `pointerscan.state_flags` over the first physical line, the one
    reading both tools share (130/040). A glyph in title prose or a code span is
    a mention, not a flag (130/020)."""
    return pointerscan.state_flags(state.marker, state.head,
                                   legacy=_LEGACY_GLYPHS)


def is_unfinished(state: ItemState) -> bool:
    """Is this item listed in the index (010/210)? A marker other than `[x]`,
    or a `⏳` on the state line: the review queue is the count of `⏳` state
    lines, so a done item that still carries one stays in that count."""
    return state.marker != "[x]" or "⏳" in _head_flags(state)


# The summary table's count columns, in order: (header, test on a listed item).
SUMMARY_COLUMNS: tuple[tuple[str, Callable[[ItemState], bool]], ...] = (
    ("Open", lambda s: s.marker == "[ ]"),
    ("Claimed", lambda s: s.marker == "[~]"),
    ("🎯 Waiting", lambda s: "🎯" in _head_flags(s)),
    ("⏳ Review", lambda s: "⏳" in _head_flags(s)),
)


def _table_cell(text: str) -> str:
    """`text` safe inside a table cell's link text: links flattened, brackets
    and pipes as character references (a bare `|` splits the cell)."""
    text = LINK_RE.sub(r"\1", text)
    return _escape_link_text(text).replace("|", "&#124;")


def section_title(readme_text: str, fallback: str) -> str:
    for line in readme_text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def _is_this_tool(path: Path) -> bool:
    """Is `path` a copy of THIS tool, judged from its content?

    A name and a location are conventions; the generated marker is a fact this
    tool must carry to do its job, and it is pinned as a format constant
    (GENERATED_MARK). Only the CURRENT spelling is read: a copy parked at a
    revision before 2026-08-17 carries the older one in its source and answers
    no, so its tree gets the portable spelling. Anything unreadable also
    answers no — the caller's fallback is the spelling that is true
    everywhere, so failing that way costs a longer command and never a wrong
    one.
    """
    try:
        return GENERATED_MARK in path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False


def rebuild_cmd(root: Path) -> str:
    """The rebuild instruction, true from where the reader stands.

    In atelier the tool lives inside the tree it rebuilds, so the repo-relative
    path is both true and copy-pasteable. In a child it does not live there —
    and an absolute path must never be written into a committed file, because
    it is a machine-local fact in a tree that may be public. So a child gets
    the hook's own resolution, which is true everywhere and names nobody's
    home directory.

    THE CHILD SPELLING IS THE HOOK'S FULL ORDER, NOT ITS FIRST CHOICE. This
    shipped as `"$ATELIER_TOOLS"` and was wrong within the hour: `.githooks/
    pre-commit` resolves `${ATELIER_TOOLS:-$(git config hooks.atelierTools)}`,
    and on the machine that found it `ATELIER_TOOLS` is unset while the git
    config carries the path — so the emitted command expanded to
    `python3 /board.py` and the remedy printed at the moment a check fails was
    unusable. Naming half a fallback chain is the same defect one layer in:
    the first version named a file only atelier has, this one named a variable
    only some machines set. Emit the whole order or none of it.

    ASK THE TREE, NOT THE TOOL (2026-08-23). Deciding this from the *executing
    file's* location answers a different question than the one that matters,
    and the two answers diverge in exactly one geometry: a WORKTREE of atelier,
    driven by atelier's canonical tools path — which is the invocation this
    estate's own cross-tree guidance prescribes. There the tool sits outside
    the root, the child spelling is emitted, and every rebuilt index differs
    from the one on `main` by its banner: `check` calls a current index stale,
    and the remedy it prints — the only instruction offered at the moment a
    check fails — is the child form, which in atelier expands to
    `python3 /board.py rebuild` because atelier sets neither half of the chain.
    Running the remedy then writes the wrong banner into atelier's own index.
    The question is whether the repo-relative path is true FOR A READER of the
    index being written, so it is answered from the tree being written: if that
    tree carries this tool where the repo-relative spelling would name it, the
    spelling is true there whichever copy happens to be executing. Identity is
    confirmed from the file's content, not from its path — a child that vendors
    an unrelated `tools/board.py` must still get the portable spelling, and
    matching on the generated marker (a format constant, stable across
    revisions by design) keeps that true without making the answer depend on
    which revision the other tree is parked at.

    STAYS THE BARE WORD (roadmap 010/090). `main()` now prefers `--rebuild`,
    but this function's OUTPUT is embedded verbatim in a committed file
    (`build_index`'s preamble) across every repo on the fleet. Switching it
    to `--rebuild` changes that committed text for no behavioural gain — the
    bare word still runs — and would leave every existing checkout's
    `ROADMAP.md` stale against its own tool the moment this file's version
    bumped, which is exactly the drift class this whole tool exists to
    prevent. The flag form is the documented, preferred spelling everywhere
    a human reads it (CLAUDE.md, tools/README.md, `--help`); this one
    generated string keeps the spelling that costs nothing to leave alone.
    """
    root = root.resolve()
    here = Path(__file__).resolve()
    try:
        rel = here.relative_to(root)
    except ValueError:
        rel = Path(SELF_REL)
        if not _is_this_tool(root / rel):
            return ('python3 "${ATELIER_TOOLS:-$(git config hooks.atelierTools)}"'
                    "/board.py rebuild")
    return f"python3 {rel.as_posix()} rebuild"


_LEADING_NUMBER = re.compile(r"^(\d+)-")


def board_order(name: str) -> tuple[int, int, str]:
    """Sort key for section and item names: the leading number as a NUMBER,
    then the name. Sorting the names as text put a `1000-` item before
    `130-`, and section 160's pointers reach 999 (010/200). A name with no
    leading number sorts after every numbered one, by name. Every current
    number has the same width within its directory, so no existing index
    changes order."""
    m = _LEADING_NUMBER.match(name)
    return (0, int(m.group(1)), name) if m else (1, 0, name)


def number_collisions(names: list[str], where: str, kind: str) -> list[str]:
    """Problems for every leading number used more than once in `names`.

    THE ONE SURVIVING COUNTER. The board's coordination-free naming argument
    (`CONCURRENCY.md` § Integration hygiene) retired next-N counters for records
    precisely because two sessions allocating from stale views collide in
    silence — but a section or item number is still a next-N counter, read off
    the directory. Two new files are not a shared line, so git sees no conflict,
    `rebuild` produces a perfectly well-formed index containing both, and the
    pair sorts adjacently and reads as intentional.

    Nothing asserted the numbers were unique, so nothing could report that they
    were not: the generator's clean verdict was honest and carried no
    information about this class at all. This is the assertion. It fires on
    `check` and on `rebuild` alike, because a rebuild that papers over the
    collision is how the last one survived a week.
    """
    seen: dict[str, list[str]] = {}
    for name in names:
        m = _LEADING_NUMBER.match(name)
        if m:
            seen.setdefault(m.group(1), []).append(name)
    out: list[str] = []
    for number, hits in sorted(seen.items()):
        if len(hits) > 1:
            out.append(
                f"{where}: {kind} number {number} is used {len(hits)} times — "
                + ", ".join(sorted(hits))
                + ". Renumber one: fewest inbound references moves "
                "(`PRINCIPLES.md` §10's tie-break).")
    return out


# A section, in the shape `build_index` consumes: its name, its README text
# (`None` if it has none — distinct from `""`, an empty-but-present file), and
# its items as (filename, file text) pairs, sorted. Both planes below produce
# exactly this shape so `build_index` never has to know which one it got.
_Section = tuple[str, "str | None", list[tuple[str, str]]]


def _worktree_sections(board: Path) -> tuple[bool, list[_Section]]:
    """(README present, sections) read off the DISK, exactly as before this
    item — the default plane, unchanged: a hand-run or CI form, where the
    checkout already IS the committed tree, so reading the filesystem directly
    answers the same question `git show HEAD:path` would, at a fraction of the
    process-spawning cost."""
    readme_present = (board / "README.md").is_file()
    sections: list[_Section] = []
    for sec in sorted((p for p in board.iterdir() if p.is_dir()),
                      key=lambda p: board_order(p.name)):
        readme = sec / "README.md"
        rtext = readme.read_text(encoding="utf-8") if readme.is_file() else None
        items: list[tuple[str, str]] = []
        for f in sorted(sec.glob("*.md"), key=lambda f: board_order(f.name)):
            if f.name == "README.md":
                continue
            items.append((f.name, f.read_text(encoding="utf-8")))
        sections.append((sec.name, rtext, items))
    return readme_present, sections


class _IndexReadError(RuntimeError):
    """`git` could not list the index. Never read as "no board" (SG6)."""


# Stand-ins for an item's text on the INDEX plane when there is no staged
# text to read: a NUL cannot occur in an item file, so neither collides with
# real content. `build_index` names each state rather than "no state line".
_UNMERGED = "\0unmerged"
_EMPTY_STAGED = "\0empty-staged"


def _index_sections(root: Path) -> tuple[bool, list[_Section]]:
    """Same shape as `_worktree_sections`, read off the git INDEX instead —
    the hook's plane (HV4). `git ls-files`, called with no revision, already
    lists the INDEX (the staged tree), not the worktree — a sibling's dirty,
    unstaged edit to a DIFFERENT item file changes nothing this call sees,
    because that file's path is unchanged; only its staged BLOB would need to
    change to show up here, and an unstaged edit never touches the blob.
    `git show :path` reads that same staged blob's content.
    """
    # `-z`: git C-quotes a path with a non-ASCII byte, tab, quote or backslash
    # when it writes lines, and a quoted name splits into the wrong section
    # and file (115/260). NUL-separated output is the raw path.
    # `--stage`: an unmerged path is listed once per conflict stage, and
    # read as one path it was "used 3 times" with three "no state line"s
    # whose remedy cannot resolve a conflict (160/390 SG4). Each entry is
    # `<mode> <object> <stage>\t<path>`; a stage other than 0 is a conflict.
    r = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--stage", "--",
         f"{BOARD_DIR}/"],
        capture_output=True, check=False)
    if r.returncode != 0:
        # A failing listing is not an empty one: read as "no board" it
        # passed as not-in-scope (160/390 SG6). `run_check` exits 2.
        raise _IndexReadError(
            f"git ls-files exited {r.returncode}: "
            + r.stderr.decode("utf-8", "replace").strip())
    paths: list[str] = []
    unmerged: set[str] = set()
    for entry in report.nul_paths(r.stdout):
        meta, _, path = entry.partition("\t")
        if meta.split(" ")[-1:] != ["0"]:
            unmerged.add(path)
        if path not in paths:
            paths.append(path)

    prefix = f"{BOARD_DIR}/"
    by_section: dict[str, list[str]] = {}
    top_readme = False
    for p in paths:
        rest = p[len(prefix):]
        parts = rest.split("/")
        if len(parts) == 1:
            if parts[0] == "README.md":
                top_readme = True
            continue
        if len(parts) == 2:
            sec_name, fname = parts
            by_section.setdefault(sec_name, [])
            if fname != "README.md":
                by_section[sec_name].append(fname)
        # A store deeper than section/file is not this layout's shape — the
        # worktree walk (`sec.glob("*.md")`) does not recurse either, so a
        # stray nested path is silently outside both planes' scope alike.

    sections: list[_Section] = []
    for sec_name in sorted(by_section.keys(), key=board_order):
        rtext = harvestscan.git_show(root, "", f"{prefix}{sec_name}/README.md")
        items = []
        for fname in sorted(by_section[sec_name], key=board_order):
            path = f"{prefix}{sec_name}/{fname}"
            if path in unmerged:
                items.append((fname, _UNMERGED))
                continue
            text = harvestscan.git_show(root, "", path)
            # An `add -N` (intent-to-add) entry stages an EMPTY blob, and
            # `git commit` leaves the file out; "no state line" told the
            # writer to fix a file whose content was never staged (SG4).
            items.append((fname, _EMPTY_STAGED if text == "" else text or ""))
        sections.append((sec_name, rtext, items))
    return top_readme, sections


def build_index(
    board: Path,
    source: str = WORKTREE,
    _read: tuple[bool, list[_Section]] | None = None,
) -> tuple[str, list[str]]:
    """(index text, problems). Deterministic: sorted dirs, sorted files.

    `source` selects the PLANE — WORKTREE (default, the disk as it stands) or
    INDEX (the git index — what is staged, HV4's plane). Everything below the
    read is plane-agnostic: the two `_*_sections` helpers above are the only
    place that knows which one it is looking at. `_read` lets a caller that
    already paid for the read (`run_check`'s scope check) hand its result in
    rather than paying for a second `git ls-files`/`git show` pass per item —
    internal only, no test or caller outside this module should pass it.
    """
    problems: list[str] = []
    parts: list[str] = [GENERATED_LINE, ""]
    root = board.parent.parent
    cmd = rebuild_cmd(root)
    if _read is not None:
        readme_present, sections = _read
    elif source == INDEX:
        readme_present, sections = _index_sections(root)
    else:
        readme_present, sections = _worktree_sections(board)

    # The preamble is LINKED, never inlined: its relative links are written
    # for its own home (docs/roadmap/), and inlining the text at the index's
    # depth would break every one of them — one text cannot be correct at two
    # depths. The index carries only what it generates.
    parts.append("# ROADMAP — board index")
    parts.append("")
    if readme_present:
        # Wrapped by hand at the house width: it is the index's one line of
        # real prose, and the only finding left once the flags moved.
        parts.append("Board doctrine and the checkbox legend:")
        parts.append("[roadmap/README.md](roadmap/README.md). One item per "
                     "file; edit the item,")
        parts.append(f"then `{cmd}`.")
        parts.append("")
    else:
        problems.append(f"{BOARD_DIR}/README.md missing — the board preamble "
                        "(checkbox legend) has no home")

    problems.extend(number_collisions(
        [name for name, _, _ in sections], BOARD_DIR, "section"))

    rows: list[str] = []
    totals = [0] * len(SUMMARY_COLUMNS)
    body: list[str] = []
    for sec_name, rtext, items in sections:
        problems.extend(number_collisions(
            [name for name, _ in items], f"{BOARD_DIR}/{sec_name}", "item"))
        title = section_title(rtext or "", sec_name)
        entries: list[str] = []
        counts = [0] * len(SUMMARY_COLUMNS)
        for fname, text in items:
            if text == _UNMERGED:
                problems.append(
                    f"{BOARD_DIR}/{sec_name}/{fname}: unmerged in the git "
                    "index (a merge conflict on the item file) — resolve the "
                    "item file and `git add` it first, then rebuild")
                continue
            if text == _EMPTY_STAGED:
                problems.append(
                    f"{BOARD_DIR}/{sec_name}/{fname}: staged empty — added "
                    "with `git add -N` (intent to add), or an empty file; "
                    "`git add` the item file's content first, then rebuild")
                continue
            state = item_state(text)
            if state is None:
                problems.append(
                    f"{BOARD_DIR}/{sec_name}/{fname}: no state line — an item "
                    "file opens with its checkbox line (`- [ ] …`), before any "
                    "prose")
                continue
            # A done item in the archive section is history (010/280 item 4):
            # it is neither listed nor counted, whatever `⏳` it carries.
            history = sec_name == ARCHIVE_SECTION and state.marker == "[x]"
            if history or not is_unfinished(state):
                continue
            entries.append(_state_entry(state, f"roadmap/{sec_name}/{fname}"))
            if history:
                continue
            for i, (_, hit) in enumerate(SUMMARY_COLUMNS):
                if hit(state):
                    counts[i] += 1
        for i, n in enumerate(counts):
            totals[i] += n

        # A section's row links its narrative; with no README it has nothing
        # to link, and a link to a missing file is a linkscan finding.
        cell = _table_cell(title)
        if rtext is not None:
            cell = f"[{cell}](roadmap/{sec_name}/README.md)"
        if not entries:
            cell = f"✅ {cell}"
        rows.append(f"| {cell} | " + " | ".join(map(str, counts)) + " |")

        if not entries:
            continue              # nothing owed: its table row is its one line
        body.append(f"## {title}")
        body.append("")
        if rtext is not None:
            # Link TEXT, not just the target: the old text repeated the path,
            # and pathscan resolves both halves of a link, so every section
            # produced one finding per commit in any repo that scans the index
            # (49 in the first child to adopt). A generated file that always
            # fires a warn-only check is a check nobody reads.
            body.append(f"*[Narrative](roadmap/{sec_name}/README.md)*")
            body.append("")
        if entries:
            body.extend(entries)
            body.append("")

    # Every line here is a table row (wrapscan exempts those) or kept
    # inside 85 columns by hand, so the summary passes the prose gates in
    # a repo with no ignore file, as the item lines do.
    parts.append("## Summary")
    parts.append("")
    parts.append("Only unfinished items are listed below; a finished item "
                 "stays in its own file.")
    parts.append("A ✅ section has nothing owed and no list. 🎯 and ⏳ "
                 "count items on the state")
    parts.append("line, so they overlap Open and Claimed.")
    parts.append("")
    parts.append("| Section | " + " | ".join(
        h for h, _ in SUMMARY_COLUMNS) + " |")
    parts.append("| :-- | " + " | ".join(
        "--:" for _ in SUMMARY_COLUMNS) + " |")
    parts.extend(rows)
    parts.append("| **All sections** | " + " | ".join(
        map(str, totals)) + " |")
    parts.append("")
    parts.extend(body)
    text = "\n".join(parts).rstrip() + "\n"
    return text, problems


def _is_git_repo(root: Path) -> bool:
    r = subprocess.run(["git", "-C", str(root), "rev-parse",
                        "--is-inside-work-tree"],
                       capture_output=True, text=True, check=False)
    return r.returncode == 0 and r.stdout.strip() == "true"


ADVISORY_COUNT_PREFIX = "board advisory:"


def advisory_count_line(n: int) -> str:
    """The one line that always says how many findings this run reported
    without blocking, zero included (the reasoning is
    `secretscan.advisory_count_line`'s; `floor.py` reads this line off the run
    into its board, 160/970 PP5). Every board finding blocks but a dated notice
    (today the glyph one, `BOARD_GLYPH_WARN_UNTIL`), which counts here so that
    the floor's summary shows it; a missing line would read as -1, not 0."""
    return f"  {ADVISORY_COUNT_PREFIX} {n} finding(s) — reported, not blocking."


def _legacy_want(board: Path, source: str, read) -> str:
    """The index rendered under the reading before 130/040 (see
    `BOARD_GLYPH_WARN_UNTIL`). Same renderer, one switch."""
    global _LEGACY_GLYPHS
    _LEGACY_GLYPHS = True
    try:
        return build_index(board, source=source, _read=read)[0]
    finally:
        _LEGACY_GLYPHS = False


def _coverage_line(sections: "list[_Section] | None") -> str:
    """The shared coverage line (115/130, 160/1380 VC2): the item files read and
    the one index judged against them; None is a repo with no split board."""
    if sections is None:
        return report.coverage_line(0, 0, noun="item file(s) read",
                                    unit="index(es) compared",
                                    not_in_scope=f"no {BOARD_DIR}/ directory")
    return report.coverage_line(sum(len(items) for _, _, items in sections), 1,
                                noun="item file(s) read", unit="index(es) compared")


def run_check(root: Path, fix: bool, source: str = WORKTREE,
              notices: list[str] | None = None) -> int:
    """`notices`, when given, collects each notice printed that does not block,
    for the advisory count. `source=INDEX` is the hook's plane (`--staged` / `--from-index`): the
    scope check, the built `want`, and (when not fixing) the `have` it is
    compared against are ALL read from the git index rather than the disk —
    reading the index for one side and the disk for the other would just move
    the plane confusion this item exists to close, not close it."""
    if source == INDEX and not _is_git_repo(root):
        print(f"✗ board: --staged/--from-index needs a git repository at "
              f"{root} — it reads the git index, which does not exist "
              "without one", file=sys.stderr)
        return 2
    board = root / BOARD_DIR
    read: tuple[bool, list[_Section]] | None = None
    if source == INDEX:
        try:
            read = _index_sections(root)
        except _IndexReadError as e:
            print(f"✗ board: could not read the git index at {root} ({e}) — "
                  "a failed listing is not an empty board", file=sys.stderr)
            return 2
        if not read[0] and not read[1]:
            print(f"✓ board not in scope — no {BOARD_DIR}/ directory tracked "
                  "in the index (this repo does not use the split board, or "
                  "not on this plane yet).")
            print(_coverage_line(None))
            return 0
    elif not board.is_dir():
        print(f"✓ board not in scope — no {BOARD_DIR}/ directory "
              "(this repo does not use the split board).")
        print(_coverage_line(None))
        return 0
    else:
        read = _worktree_sections(board)
    want, problems = build_index(board, source=source, _read=read)
    for p in problems:
        print(f"✗ board: {p}")
    index = root / INDEX_REL
    if fix:
        # The WRITE always lands on disk — `rebuild`'s job either way is to
        # fix the WORKTREE file so it can be staged; only the READ that
        # decides what to write differs by plane.
        have = index.read_text(encoding="utf-8") if index.is_file() else ""
        if have != want:
            index.write_text(want, encoding="utf-8")
            print(f"✓ board: {INDEX_REL} rebuilt "
                  f"({len(want.splitlines())} lines).")
        else:
            print(f"✓ board: {INDEX_REL} already current.")
        return 1 if problems else 0
    # `--check` (not fixing): the comparison target is plane-dependent too.
    # On the INDEX plane the question is "does what's STAGED already agree
    # with itself" — so `have` must be the staged blob (`git show :path`),
    # never the disk file, which may carry further unstaged edits the hook's
    # commit will never see. Reading disk here for the INDEX plane is exactly
    # the bug this item exists to close (BS1's slip (a)): it would let a
    # rebuilt-but-unstaged index read back as "current" because the disk copy
    # agrees with itself, while the staged blob the commit will actually ship
    # is still the stale one.
    if source == INDEX:
        have = harvestscan.git_show(root, "", INDEX_REL) or ""
    else:
        have = index.read_text(encoding="utf-8") if index.is_file() else ""
    print(_coverage_line(read[1]))
    remedy = rebuild_cmd(root)
    if source == INDEX:
        # The safe remedy at THIS plane is the matching source flag: a
        # plain `rebuild` would read the worktree, which is exactly the
        # plane that may be dirty with a sibling's unrelated edit
        # (BS1's slip (b)) — the failure this check just caught the
        # hook-side symptom of.
        remedy += " --from-index"
    plane = "the staged " if source == INDEX else ""
    if have != want and glyph_grace_open() and have == _legacy_want(
            board, source, read):
        print(f"⚠ board: {INDEX_REL} was built under the older glyph reading "
              f"(a glyph anywhere on the state line) — run: {remedy}   "
              f"(this blocks from {BOARD_GLYPH_WARN_UNTIL.isoformat()}, 130/040)")
        if notices is not None:
            notices.append("older glyph reading")
        return 1 if problems else 0
    if have != want:
        print(f"✗ board: {INDEX_REL} is stale against {plane}{BOARD_DIR}/ — "
              f"run: {remedy}   (then stage the index; "
              "after a merge conflict on the index, rebuilding IS the "
              "resolution)")
        return 1
    if not problems:
        plane = "the staged " if source == INDEX else ""
        print(f"✓ board index current — {INDEX_REL} matches {plane}"
              f"{BOARD_DIR}/.")
    return 1 if problems else 0


# ---------------------------------------------------------------------------
def selftest() -> int:
    import shutil
    import tempfile

    failures: list[str] = []

    def check(name: str, cond: bool) -> None:
        if not cond:
            failures.append(name)

    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        sec = root / BOARD_DIR / "10-track-a"
        sec.mkdir(parents=True)
        (root / BOARD_DIR / "README.md").write_text(
            "# board\n\nlegend here\n", encoding="utf-8")
        (sec / "README.md").write_text("# Track A — live exposure\nwhy\n",
                                       encoding="utf-8")
        (sec / "10-fix-the-gate.md").write_text(
            "- [ ] 🎯 **Fix the gate** — the gate fails open\n      detail\n",
            encoding="utf-8")
        (sec / "20-done-thing.md").write_text(
            "- [x] **Shipped thing** — landed\n", encoding="utf-8")
        (sec / "30-claimed.md").write_text(
            "- [~] **Mid-flight** … (claimed 2026-08-15-0610, wt: b) more\n",
            encoding="utf-8")
        (sec / "35-wrapped.md").write_text(
            "- [~] **A title that wraps\n      onto line two** "
            "(claimed 2026-08-15-0611, wt: c)\n", encoding="utf-8")
        (sec / "40-pointer.md").write_text(
            "- ⏳ Rule-4 review queued — delta abc..def\n", encoding="utf-8")
        (sec / "50-marked.md").write_text(
            "- [ ] **Verbatim (15/7/26) title** "
            "<!-- datescan:allow: verbatim --> — body\n", encoding="utf-8")
        (sec / "60-about.md").write_text(
            "- [ ] 🔎 **What a `⏳` pointer becomes** — a mention\n",
            encoding="utf-8")

        # not-in-scope: a bare tree passes without a board directory
        with tempfile.TemporaryDirectory() as bare:
            check("bare tree exits 0", run_check(Path(bare), fix=False) == 0)

        # a missing index is stale; rebuild writes it; then check passes
        check("missing index is stale", run_check(root, fix=False) == 1)
        check("rebuild exits 0", run_check(root, fix=True) == 0)
        check("rebuilt index passes", run_check(root, fix=False) == 0)

        text = (root / INDEX_REL).read_text(encoding="utf-8")
        check("generated marker first",
              text.splitlines()[0].startswith(GENERATED_MARK))
        check("banner names no path", "tools/board.py" not in
              text.splitlines()[0] and "$ATELIER_TOOLS" not in
              text.splitlines()[0])
        check("narrative link text is not path-shaped",
              "*[Narrative](roadmap/" in text
              and "*Narrative: [" not in text)
        # The selftest root is a tempdir, so this file is OUTSIDE it — which
        # is exactly a child's geometry, and the reason the child spelling is
        # the one the offline test proves.
        check("child root gets the portable rebuild command",
              'python3 "${ATELIER_TOOLS:-$(git config hooks.atelierTools)}"'
              "/board.py rebuild" in text)
        # Half a fallback chain expands to nothing on a machine that uses the
        # other half — the defect this replaced.
        check("child command names the whole resolution order",
              '"$ATELIER_TOOLS"' not in text)
        # THE THIRD GEOMETRY, which is neither atelier's checkout nor a
        # child's: a WORKTREE of atelier, where the executing copy is outside
        # the tree and the tree carries its own copy anyway. Judged from the
        # executing file alone this reads as a child, and every rebuild driven
        # from atelier's canonical tools path then differed from `main` by its
        # banner — a current index called stale, with an unusable remedy
        # printed beneath it (2026-08-23).
        with tempfile.TemporaryDirectory() as sibling:
            sib = Path(sibling)
            (sib / "tools").mkdir()
            (sib / "tools" / "board.py").write_text(
                f'MARK = "{GENERATED_MARK}"\n', encoding="utf-8")
            check("a sibling checkout carrying this tool gets the repo path",
                  rebuild_cmd(sib) == f"python3 {SELF_REL} rebuild")
            # Identity is read from content, so a name collision in a child
            # that vendors something else entirely still gets the form that
            # is true everywhere.
            (sib / "tools" / "board.py").write_text(
                "# an unrelated tool that happens to share the name\n",
                encoding="utf-8")
            check("an unrelated tools/board.py still gets the portable form",
                  rebuild_cmd(sib).startswith(
                      'python3 "${ATELIER_TOOLS'))
        # NO MACHINE-LOCAL PATH IN THE INDEX (160/220, BG7). This used to look
        # for `Path.home()`, which cannot fail in the tempdir geometry above
        # (no path is emitted there) and, with HOME=/, matched every index and
        # failed the selftest in a minimal container. The branch that emits a
        # path is the IN-TREE one, so build that one and look for the paths
        # that could leak into it: the tree's own root and this tool's dir.
        with tempfile.TemporaryDirectory() as intree:
            it = Path(intree)
            (it / "tools").mkdir()
            (it / "tools" / "board.py").write_text(
                f'MARK = "{GENERATED_MARK}"\n', encoding="utf-8")
            (it / BOARD_DIR / "10-s").mkdir(parents=True)
            (it / BOARD_DIR / "README.md").write_text("# b\n", encoding="utf-8")
            (it / BOARD_DIR / "10-s" / "10-x.md").write_text(
                "- [ ] **X**\n", encoding="utf-8")
            in_tree, _ = build_index(it / BOARD_DIR)
            check("an in-tree index names the repo-relative command",
                  f"`python3 {SELF_REL} rebuild`" in in_tree)
            check("an in-tree index carries no absolute path",
                  str(it.resolve()) not in in_tree
                  and str(it) not in in_tree
                  and str(Path(__file__).resolve().parent) not in in_tree)
        check("a child's index carries no absolute path",
              str(root.resolve()) not in text and str(root) not in text
              and str(Path(__file__).resolve().parent) not in text)
        check("open item rendered", "[Fix the gate]" in text)
        check("flag lifted", "🎯" in text)
        # The wrapscan exemption depends on the line ENDING in its path, so
        # the flag leading the link is load-bearing, not cosmetic.
        check("flag precedes the link", "- [ ] 🎯 [Fix the gate](" in text)
        check("no item line ends in a flag",
              not any(line.rstrip().endswith(FLAGS)
                      for line in text.splitlines()
                      if line.startswith("- ")))
        # 010/210: a finished item is not listed, and `[x]` never appears.
        check("a done item is not listed, and never as [x]",
              "Shipped thing" not in text and "- [x]" not in text)
        check("the summary counts the section",
              "| [Track A — live exposure](roadmap/10-track-a/README.md) "
              "| 3 | 2 | 1 | 1 |" in text)
        check("claim fragment surfaced",
              "(claimed 2026-08-15-0610, wt: b)" in text)
        check("pointer glyph kept", "- ⏳ [" in text)
        # 010/170: the LOGICAL first paragraph projects, not line one alone.
        check("a wrapped title and its line-two claim both project",
              "- [~] (claimed 2026-08-15-0611, wt: c) "
              "[A title that wraps onto line two](" in text)
        check("a backticked glyph is a mention, never a lifted flag (130/020)",
              "- [ ] 🔎 [What a" in text)
        check("allow-marker travels to the generated line",
              "<!-- datescan:allow: verbatim -->" in text)
        check("section heading from README", "## Track A — live exposure" in text)
        check("preamble linked, never inlined",
              "(roadmap/README.md)" in text and "legend here" not in text)
        # THE LINE-WIDTH PROMISE ON REAL OUTPUT (160/220, BG3): the real
        # `wrapscan`, over the whole generated index, not a restatement of its
        # rule. The `50-marked` line above carries a sibling marker and passes
        # because its pre-marker text fits; the case that does not is stated
        # in the module docstring and pinned in test_board.py.
        import wrapscan
        check("the generated index passes wrapscan unscoped",
              wrapscan.scan_text(INDEX_REL, text) == [])

        # editing an item makes the committed index stale again
        (sec / "10-fix-the-gate.md").write_text(
            "- [x] 🎯 **Fix the gate** — the gate fails open (done)\n",
            encoding="utf-8")
        check("state flip detected", run_check(root, fix=False) == 1)
        run_check(root, fix=True)

        # an item file with no state line is a reported defect
        (sec / "50-broken.md").write_text("just prose\n", encoding="utf-8")
        check("stateless item file fails", run_check(root, fix=True) == 1)
        (sec / "50-broken.md").unlink()
        run_check(root, fix=True)

        # A DUPLICATE NUMBER, at both grains. git sees no conflict — two new
        # files are not a shared line — so the generator has to be the one that
        # notices, and it must notice on `rebuild` too: papering over the
        # collision with a well-formed index is exactly how the 2026-08-17 one
        # survived unseen. A live item-level pair was found on this board while
        # this check was being written.
        dup = root / BOARD_DIR / "10-track-a-again"
        dup.mkdir()
        (dup / "README.md").write_text("# Track A again\n", encoding="utf-8")
        check("duplicate section number fails rebuild",
              run_check(root, fix=True) == 1)
        _, probs = build_index(root / BOARD_DIR)
        # Both names, not just a count: the message has to be actionable at
        # the moment it fires, and "10 is used twice" names nothing to fix.
        check("the section collision names both directories",
              any("section number 10" in p and p.count("10-track-a") == 2
                  for p in probs))
        shutil.rmtree(dup)

        (sec / "10-also-ten.md").write_text(
            "- [ ] **Also ten** — the sibling grain\n", encoding="utf-8")
        check("duplicate item number fails rebuild",
              run_check(root, fix=True) == 1)
        _, probs = build_index(root / BOARD_DIR)
        check("the item collision names its section",
              any("item number 10" in p and "10-track-a" in p for p in probs))
        (sec / "10-also-ten.md").unlink()
        check("clean numbering passes again", run_check(root, fix=True) == 0)

        # determinism: rebuild twice, byte-identical
        a = (root / INDEX_REL).read_text(encoding="utf-8")
        run_check(root, fix=True)
        b = (root / INDEX_REL).read_text(encoding="utf-8")
        check("rebuild is deterministic", a == b)

        # THE FLOOR'S OWN ARGV must run, not abort the process. This is the
        # CURRENT shape floor.py renders (`--check`/`--rebuild` ahead of
        # `--root`, `{scope}` trailing) — a flag has no position to fight
        # `paths` for, so this shape was never the one that aborted.
        check("floor argv runs (--check)",
              main(["--check", "--root", str(root), str(root)]) == 0)
        check("floor argv reaches the action (--rebuild)",
              main(["--rebuild", "--root", str(root), str(root)]) == 0)

        # THE LEGACY ARGV — every invocation on record before this fix, and
        # what floor.py itself rendered until this change: a bare leading
        # `check`/`rebuild` word. This is the shape that aborted with exit 2
        # once `{scope}` followed `--root` (roadmap 010/090), and it must go
        # on working verbatim — docs, hooks and every child still spell it
        # this way, and a flag day is not being demanded of them.
        check("legacy floor argv runs (bare check)",
              main(["check", "--root", str(root), str(root)]) == 0)
        check("legacy floor argv reaches the action (bare rebuild)",
              main(["rebuild", "--root", str(root), str(root)]) == 0)

        try:
            rc = main(["check", "--root", str(root), "--bogus"])
        except SystemExit as e:
            rc = e.code
        check("an unknown option is still an error (legacy word)", rc == 2)
        try:
            rc = main(["--check", "--root", str(root), "--bogus"])
        except SystemExit as e:
            rc = e.code
        check("an unknown option is still an error (flag)", rc == 2)

        # The default (neither spelling) stays `check`, and a caller may not
        # say both `check` and `rebuild` at once, in any spelling mix.
        check("no action defaults to check",
              main(["--root", str(root)]) == run_check(root, fix=False))
        try:
            rc = main(["--check", "--rebuild", "--root", str(root)])
        except SystemExit as e:
            rc = e.code
        check("--check and --rebuild are mutually exclusive", rc == 2)
        try:
            rc = main(["check", "--rebuild", "--root", str(root)])
        except SystemExit as e:
            rc = e.code
        check("a legacy word cannot combine with the opposite flag", rc == 2)

    if failures:
        print("board selftest FAIL: " + "; ".join(failures))
        return 1
    print("board selftest OK")
    return 0


def _default_root() -> str:
    """The root to use when `--root` is not given: the git toplevel of the
    current directory, else `.` (160/220, BG8).

    `.` alone made a run from a subdirectory look for `docs/roadmap/` under
    that subdirectory, find none, and print "not in scope" with exit 0: a
    silent pass in the direction of "fine" for a check the floor enforces. The
    floor always passes `--root`, so this only changes a hand run."""
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"], capture_output=True,
            text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return "."
    top = out.stdout.strip()
    return top if out.returncode == 0 and top else "."


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="--check (default) or --rebuild the generated roadmap "
                    "index; the bare `check`/`rebuild` words still work "
                    "(roadmap 010/090)")
    ap.add_argument("--check", action="store_true",
                    help="verify the index against docs/roadmap/ (default)")
    ap.add_argument("--rebuild", action="store_true",
                    help="regenerate the index from docs/roadmap/")
    # Two spellings, one switch: `--staged` for `--check` (harvestscan's own
    # name for this exact plane, HV4) and `--from-index` for `--rebuild`
    # (named for what it SELECTS, the house convention — `--from-archive`,
    # `--from-github` — not an imperative). Both flip the same `source`; a
    # caller may use either with either action, because the underlying
    # question ("read the git INDEX instead of the worktree") is identical
    # either way, and refusing the "wrong" spelling for the "wrong" action
    # would be ceremony with no defect behind it.
    ap.add_argument("--staged", dest="from_index", action="store_true",
                    help="read the git INDEX, not the worktree, when "
                         "checking — the hook's plane (harvestscan's HV4 "
                         "shape); CI and hand-runs keep the worktree "
                         "default, where the checkout already IS the "
                         "committed tree")
    ap.add_argument("--from-index", dest="from_index", action="store_true",
                    help="for --rebuild: regenerate from the git INDEX "
                         "rather than the (possibly dirty) worktree, so a "
                         "claimer at a dirty primary checkout never bakes a "
                         "sibling's unstaged item edit into the index this "
                         "commit is about to stage")
    ap.add_argument("--root", default=None,
                    help="the repo root (default: the git toplevel of the "
                         "current directory, else the current directory)")
    ap.add_argument("paths", nargs="*",
                    help="accepted for floor argv compatibility; the board "
                         "location is fixed at docs/roadmap/")
    ap.add_argument("--selftest", action="store_true")

    # `action` USED TO BE a positional-with-`choices` ahead of `paths` — the
    # ONLY bare positional action word anywhere in the floor's registry, every
    # neighbour (`sizescan` included) leads with a flag or with nothing. That
    # shape means a bare invocation omitting the literal word binds the FIRST
    # remaining positional to `action`, which then fails its choices check —
    # exactly what floor.py renders when it drops the leading `check` token,
    # and `board` is enforced with no advisory form, so every repo the floor
    # invoked it in went red on an argv it had itself rendered (roadmap
    # 010/090, reproduced at HEAD 2026-08-17). `parse_known_args` papered over
    # the acute break without touching the signature, which left the shape
    # itself as the standing risk: the next registry edit made by
    # pattern-matching every OTHER scanner reintroduces the abort.
    #
    # The fix is in the signature: `--check`/`--rebuild` flags, matching
    # `sizescan`'s house precedent, with `paths` the ONLY positional left —
    # nothing can ever bind to it ahead of schedule, because nothing else
    # competes for a position. floor.py's registry now renders `--check`, not
    # `check` (see tools/floor.py's `board` entry).
    #
    # BACKWARD COMPATIBILITY: every invocation on record before this change —
    # child repos, docs, hooks — spells this `board.py rebuild` / `board.py
    # check`, a bare LEADING word. Breaking that on a flag-day is worse than
    # the defect it fixes, so the legacy word is still accepted: stripped off
    # `argv[0]` before argparse ever sees it, so it cannot collide with
    # `paths` for a positional slot — there is no positional slot left to
    # collide with.
    if argv is None:
        argv = sys.argv[1:]
    else:
        argv = list(argv)
    legacy_action: str | None = None
    if argv and argv[0] in ("check", "rebuild"):
        legacy_action = argv.pop(0)

    # Unknown OPTIONS stay an error; unknown positionals are the scope this
    # tool has always ignored, because the board location is fixed at
    # docs/roadmap/ — `paths` absorbs them regardless of where they fall in
    # argv, which a lone `nargs="*"` positional can do that a positional pair
    # never could.
    args, extra = ap.parse_known_args(argv)
    unknown_opts = [a for a in extra if a.startswith("-")]
    if unknown_opts:
        ap.error("unrecognized arguments: " + " ".join(unknown_opts))
    if args.selftest:
        return report.quiet_selftest("board", selftest)

    want_check = args.check or legacy_action == "check"
    want_rebuild = args.rebuild or legacy_action == "rebuild"
    # 160/320 RC6: only `argv[0]` is read for the legacy word, so a trailing
    # one (`board.py --root X rebuild`) fell into `paths` and the run checked
    # instead, printing "run rebuild" without rebuilding. With no action
    # named any other way, a bare word in `paths` can only be that slip (the
    # board location is fixed, so it is never a real scope): refuse it with
    # the spelling that works. A flag or a leading word still wins, so the
    # floor's own `--check ... {scope}` argv is never refused.
    if not (want_check or want_rebuild):
        stray = [p for p in args.paths if p in ("check", "rebuild")]
        if stray:
            ap.error(f"a bare `{stray[0]}` is read only as the first word; "
                     f"use --{stray[0]} (or put `{stray[0]}` first)")
    if want_check and want_rebuild:
        ap.error("--check and --rebuild (or their legacy words) are "
                 "mutually exclusive")

    if args.root is None:
        args.root = _default_root()
    root = Path(args.root)
    if not root.is_dir():
        print(f"✗ board: root {args.root} does not exist", file=sys.stderr)
        return 2
    source = INDEX if args.from_index else WORKTREE
    notices: list[str] = []
    rc = run_check(root, fix=want_rebuild, source=source, notices=notices)
    if not want_rebuild:
        # Always printed, zero included, on every `--check`: `floor.py` reads
        # it (`advisory_count`), and a missing line reads as -1, not as 0.
        print(advisory_count_line(len(notices)))
    return rc


if __name__ == "__main__":
    sys.exit(main())
