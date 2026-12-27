#!/usr/bin/env python3
"""reviewscan — the mechanical half of REVIEW.md. Two checks, one doctrine
file: a decision record states its review judgement, and a review brief keeps
its deferred material out of the reviewer's way.

CHECK 2 — DEFERRED MATERIAL IS NOT IN THE BRIEF (added 2026-07-29, Mike)
------------------------------------------------------------------------
REVIEW.md rule 1 defers the author's seeded questions until the reviewer's own
findings are durably written. Until now the deferral was a *section below a
divider in the brief itself*, and rule 1 called that structural. It was not.
**Reading is atomic**: a reviewer told to read the brief reads the whole file,
so the deferred section is consumed by the very act it was meant to survive,
and its "open only after…" label sits inside the thing it warns about. The
rule was unfollowable, not merely unfollowed — nobody can know where the
divider falls without reading past it. It had already leaked once through a
side channel (the 2026-07-21 pass, where a pending-changes scanner swept the
dirty brief and fed its deferred section back to the reviewer pre-draft).

So deferred material moves to a sibling file, `<brief>.deferred.md`, and this
check reds a brief that carries a deferred SECTION with no verdict beneath it
— catching the defect when the AUTHOR writes it, before any reviewer is
exposed. A brief that already has its verdict is a finished record whose
deferral was folded back in (rule 1's "split for the duration, merged at
rest"), so it passes.

What this check deliberately does NOT do: demand the fold-back. A reviewer
commits its findings BEFORE opening the deferred file — that is the whole
point of the sequence — so at that moment the brief legitimately has a verdict
heading and the sibling file still exists. A fold-back lint would fire exactly
on correct behaviour at exactly the prescribed moment, which is how a check
gets trained away (Track E). The fold-back stays a convention, honestly named
here rather than half-enforced.

CHECK 3 — A REVIEW FILE POINTS AT ITS BOARD ITEM (WARN ONLY; 320/440)
----------------------------------------------------------------------
A review file's own follow-up list and the board item that cites it drift
apart, and a reader who stops at the stale one is misled. Only the half a
machine can see is checked: a review file dated on or after
`HEADER_BOUNDARY` carries, in its header block (the lines before its first
`##` heading), a `board:` line naming its item file, or `board: none —
<grounds>`, and a `Status:` line carrying an ISO date, so "nothing has been
built" reads "nothing had been built on 2026-07-19" and stays true.

WARN ONLY, BY DESIGN: it prints a `⚠` stanza and changes no exit status, here
or in any child that floats on this scanner. Blocking needs its own date and a
fleet probe first (320/440 item 1's "reds"; not done). A back-pointer says where
the live ledger is; it does not keep the review file current. The inverse (the
board item naming the review's revision) is deliberately not checked: a second
restatement rots the same way.

CHECK 1 — A DECISION RECORD STATES ITS REVIEW JUDGEMENT
--------------------------------------------------------

REVIEW.md's remedy for the invisible-decline failure mode: where a repo records
design or direction durably, each record carries a review line — a queued
pointer, or an explicit `review: not warranted — <grounds>`. **Omission is the
bug**: a reviewer or the principal can disagree with a stated judgement; neither
can disagree with a blank. Until this tool existed the remedy was one more
written rule — the exact "read is not complied with" class it was written
against (2026-07-19 cold-pass F6). This is the structural half.

Scope, deliberately narrow (the 2026-07-18-0820 record's own grounds):

  * DECISION RECORDS only — files under a `docs/decisions/` directory named on
    the coordination-free scheme (`YYYY-MM-DD[-HHMM]-slug.md`). They are
    discrete, one-decision files, so "this record lacks the line" is a reliable
    mechanical fact.

  * ROADMAP sections are NOT linted, on purpose. A lint that demands a review
    line under every roadmap heading fires on prose and gets trained away —
    the 0820 record rejected that rung, and this tool honours the rejection.
    For those records the convention remains a convention; REVIEW.md states
    that honestly rather than letting this tool imply wider cover than it has.

  * PRESENCE only. The tool proves the line exists; whether its grounds are
    honest is judgement — the reviewer's and the principal's work, never a
    validator's (REVIEW.md: layers, not alternatives).

Adoption boundary — records dated before BOUNDARY are skipped. Decision records
are append-only once accepted (RECORD.md): retrofitting the field into frozen
records would rewrite history, so the lint binds from the day the templates
began prompting for the field. Same shape as floor.yml's SIGN_BOUNDARY — the
boundary is the mechanism's own landing date, not a number picked to pass.
Records named under the retired numeric scheme (`0001-…`) are skipped by
construction: they carry no date to test. In this repo they all predate the
convention; a child's may not (320/770 counted recent ones). So both planes count
the numbered records they did not read and say so on their own line. A scan that
matches no dated record never prints "clean": with no numbered one either it says
"not in scope" (there was nothing to check), and with some it says it read none
of them, with the warning glyph, because there was something and it could not
(160/1270, DE3). Reading a numbered record's date from its body or history stays
open.

Stated residual (2026-07-21 cold-pass RS4): the boundary reads the FILENAME
date, so a record deliberately backdated below BOUNDARY escapes the lint.
The house's real date-error mode (NZ local stamped instead of UTC) errs
forward — the safe direction — and a gaming author has a cheaper honest
hatch in `reviewscan:allow:`. Accepted, not defended against.

A line carrying `reviewscan:allow: <reason>` anywhere in a record exempts it —
self-documenting and greppable, same hatch as the sibling scanners.

On the hook plane the floor runs it `--staged` (320/600): the INDEX copy of
each decision record and review brief the commit touches, judged whole (both
checks are properties of a whole file, so there is no added-line filter, and a
deletion-only edit is judged too); CI keeps the whole-tree read.

Exit codes (fail-safe — anything but a clean scan is non-zero):
  0  clean
  1  record(s) missing the review line
  2  usage / config error (a broken scan is NOT a pass)

Zero third-party dependencies; stdlib only, so a peer who adopts atelier can
run it with the system python3 and no install — and CI needs nothing but
Python.
"""

from __future__ import annotations

import argparse
import codecs
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import allowmarker  # noqa: E402
import filewalk  # noqa: E402
from fence import Fence  # noqa: E402
import report  # noqa: E402

# The day the record templates began carrying the field (the artefact's landing
# date). Records frozen before it are blameless and append-only — see docstring.
BOUNDARY = "2026-07-21"

# Check 3 (warn only, 320/440). Review files named for a day before this are
# blameless: they are frozen records, and retrofitting a header would rewrite
# history. The day after the check landed (2026-11-09), in the shape of BOUNDARY.
HEADER_BOUNDARY = "2026-11-10"

# `2026-07-21-0736-slug.md` or `2026-07-13-slug.md` (pre-HHMM records keep
# their names — retired-scheme files are never renamed).
RECORD_NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})(?:-\d{4})?-.+\.md$")

# `**Review**: …` (ADR header), `review: not warranted — …` (inline), a list
# bullet, blockquoted, or SHOUTED — the field, not one typography. The value
# must be non-empty (RS3): the thing whose presence the rule demands is a
# JUDGEMENT, and `**Review**:` with nothing after the colon is the blank the
# rule exists to make impossible, wearing the field's clothes.
REVIEW_LINE = re.compile(r"^[\s>*-]*(?:\*\*)?[Rr](?:eview|EVIEW)(?:\*\*)?\s*:\s*\S")

# Check 3's two header fields. Tolerant of typography, as REVIEW_LINE is:
# `**Board**:`, `**Board:**`, `board:`, a bullet or a blockquote. The value is
# what follows the colon; `_NEXT_FIELD` ends a wrapped `Status:` value.
_FIELD = r"^[\s>*-]*(?:\*\*)?{name}\s*(?:\*\*)?\s*:\s*(?:\*\*)?\s*(\S.*)$"
BOARD_LINE = re.compile(_FIELD.format(name="board"), re.IGNORECASE)
STATUS_LINE = re.compile(_FIELD.format(name="status"), re.IGNORECASE)
# A next field, bold or in the plain form the field regexes also read (`Tier: `, up
# to three words, capitalised). A `Board:` line with nothing after the colon takes
# its value from the next line.
_NEXT_FIELD = re.compile(
    r"^[\s>*-]*(?:\*\*[^*\n]+(?::\*\*|\*\*\s*:)|[A-Z][\w-]*(?: [\w-]+){0,2}:\s)")
_BOARD_BARE = re.compile(r"^[\s>*-]*(?:\*\*)?board\s*(?:\*\*)?\s*:\s*(?:\*\*)?\s*$",
                         re.IGNORECASE)
# `none` then a separator then grounds; or a pointer to an item file.
_BOARD_NONE = re.compile(r"^`?none`?\s*[-\u2013\u2014:]\s*\S", re.IGNORECASE)
# Deliberately loose: any `.md` path is a pointer and any `NNNN-NN-NN` a date.
# Whether the file exists or the day is real is not checked.
_BOARD_PATH = re.compile(r"\S\.md\b")
_ISO_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
_SECTION_HEADING = re.compile(r"^#{2,6}\s")
HEADER_MAX_LINES = 60

ALLOW_MARKER = "reviewscan:allow:"
ALLOW_BASE = "reviewscan:allow"

# GUARDS.md rule (c): a marker only counts with a colon and a non-empty reason,
# so prose that merely mentions the marker text exempts nothing. Tightened
# 2026-08-05 — a bare marker used to exempt on a substring match.
ALLOW_RX = allowmarker.marker_rx(ALLOW_BASE, scope="one", group="kind")


def parse_allow(text: str) -> str | None:
    """The scope of the allow-marker, or None if there is no reasoned one.

    `""` means the whole record; `"deferral"` is the DEFERRAL_ALLOW scope
    that check 2 requires (an unscoped allow must not silently waive the
    deferral guard too — DF3). A marker with no reason returns None."""
    return allowmarker.scope_of(ALLOW_RX, text, "kind")



# Check 2. A HEADING, never prose: "Deferral exposure — named, not denied" is a
# brief honestly declaring what it saw early, and reddening that would punish
# the disclosure the doctrine asks for. Only a section heading declares that
# deferred CONTENT is sitting in this file. The words `deferred`/`seeded`
# anywhere in the heading, not a "Deferred" prefix: the first cut was
# prefix-anchored and "## Seeded questions" or "## Author's deferred
# questions" passed green (DF1, the 2026-08-02 cold pass) — and the authors
# this net exists to catch are exactly the ones not using the canonical
# vocabulary. A renamed section using neither word still escapes; that limit
# is named in REVIEW.md rule 1 rather than implied away.
DEFERRED_HEADING = re.compile(r"^#{1,6}\s.*\b(deferred|seeded)\b",
                              re.IGNORECASE)

# The two things a marker's scope can name (160/480 AM4). `deferral` waives
# check 2 alone; the unscoped form waives check 1 alone (and, as for every
# scanner, a scope naming neither keeps the old whole-unit reach, `covers`).
FINDING_KINDS = frozenset({"review-line", "deferral"})

# Check 2's exemption is SCOPED: an unscoped `reviewscan:allow:` placed for a
# review-line reason must not silently waive the deferral guard too (DF3).
DEFERRAL_ALLOW = "reviewscan:allow:deferral:"

# Any heading carrying the word — "## Verdict", "# Verdict — PASS", "## Cold
# verdict (Fable, 2026-07-26)". Matching the word rather than one house
# spelling: the corpus already writes it three ways, and a lint that only knows
# one of them reds finished records for their typography.
VERDICT_HEADING = re.compile(r"^#{1,6}\s.*\bverdict\b", re.IGNORECASE)


# Streaming-read tuning (020/380, reusing 020/370's WINDOWING shape — see
# `tools/secretscan.py`'s identical mechanism). Fixed sizes independent of
# the file scanned: peak memory for reading ANY one record or brief is
# bounded by `LINE_WINDOW_BYTES + LINE_WINDOW_OVERLAP`, never by the file's
# own size. Duplicated here rather than imported (each guard's reader
# differs); the tool imports only the stdlib and `filewalk`, `allowmarker`
# and `report` beside it (160/730 RT5).
#
# The WINDOW SIZE is grounded in THIS tool's own shapes (`tools/linkscan.py`
# makes the same argument in more detail, and measured the same effect):
# nothing this tool matches — `REVIEW_LINE`, `VERDICT_HEADING`,
# `DEFERRED_HEADING`, `FENCE` — is an open-ended token the way a credential
# is; every one is a short, `^`-anchored line shape. 256 KiB is generous by
# orders of magnitude over any real line here, and keeps an adversarial
# file's per-window footprint small enough that windowing many overlong
# lines does not itself compound allocator overhead.
READ_CHUNK_BYTES = 1 * 1024 * 1024
LINE_WINDOW_BYTES = 256 * 1024
LINE_WINDOW_OVERLAP = 4 * 1024


def _iter_file_lines(path: Path):
    """Yield (line, is_first_window) for `path`, reading it in fixed-size
    chunks so peak memory is bounded by a constant regardless of the file's
    size or its longest line (020/380) — replaces the old whole-file
    `read_text()` -> `text.splitlines()`, which held the file and its full
    line list at once.

    A fence delimiter, a review line, or a verdict/deferred heading is
    always a short, `^`-anchored line — so it is always resolved within a
    physical line's FIRST window. `is_first_window` lets callers skip
    re-running those start-anchored checks on a continuation window of an
    overlong line, as `tools/fence.py` says a windowed
    reader may. The allow-marker search is NOT
    gated on it — a marker can sit anywhere on a line, so every window is
    checked, matching the old whole-text `in` / `.search()` as closely as a
    bounded read can (a marker split exactly across one window's cut is the
    one stated residual, mitigated by the overlap)."""
    with open(path, "rb") as fh:
        yield from _iter_fh_lines(fh)


def _iter_fh_lines(fh):
    """`_iter_file_lines` over an open binary stream: the same bounded
    windowed read, so a staged blob git streams to us (320/600) is held no
    more whole than a file on disk is."""
    decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")
    pending = ""
    first = True
    while True:
        chunk = fh.read(READ_CHUNK_BYTES)
        if not chunk:
            break
        pending += decoder.decode(chunk)
        # 160/660 LN2: walk an offset and cut `pending` once per chunk; the
        # per-line `pending = pending[nl + 1:]` re-copied the remainder for
        # every line (the 110/140 defect the other readers had fixed).
        start = 0
        while True:
            nl = pending.find("\n", start)
            if nl == -1:
                break
            yield pending[start:nl], first
            start = nl + 1
            first = True
        if start:
            pending = pending[start:]
        if len(pending) >= LINE_WINDOW_BYTES:
            yield pending, first
            pending = pending[-LINE_WINDOW_OVERLAP:]
            first = False
    pending += decoder.decode(b"", final=True)
    if pending:
        yield pending, first


def scan_record(path: Path, suppressed: list[int] | None = None,
                lines=None, marker_deferments: list | None = None,
                rel: str | None = None) -> bool:
    """True if the record satisfies the rule (has the line, or is exempt).

    `suppressed` collects one entry per record an allow-marker exempted, so a
    clean run can state what it subtracted (`method/GUARDS.md`, rule b).
    `lines` is a ready line source (the staged index copy, 320/600); by
    default the file on disk is read.

    `marker_deferments`, when given, collects the `review-by` of the marker
    that exempted the record (110/060 part 4), under `rel` (default `path`).
    Warn-only: it changes nothing returned."""
    # A `review:` inside a fenced code block is a QUOTED example, not the
    # record's own judgement (RS2) — track fence state and skip fenced lines.
    fence = Fence()
    lineno = 0
    for line, is_first in (lines if lines is not None
                           else _iter_file_lines(path)):
        if is_first:
            lineno += 1         # a continuation window stays on its line
        if allowmarker.covers(parse_allow(line), "review-line", FINDING_KINDS):
            if suppressed is not None:
                suppressed.append(1)
            _note_marker_date(marker_deferments, line, rel or str(path), lineno)
            return True
        if not is_first:
            continue
        if fence.is_text(line) and REVIEW_LINE.match(line):
            return True
    return False


def _note_marker_date(into: list | None, line: str, rel: str,
                      lineno: int) -> None:
    """Keep the `review-by` of the allow-marker just counted on `line`
    (110/060 part 4). Warn-only; a no-op without a list to fill."""
    if into is not None:
        allowmarker.record_marker_deferment(into, ALLOW_RX, line, rel, lineno)


def scan_brief(path: Path, lines=None, marker_deferments: list | None = None,
               rel: str | None = None) -> bool:
    """True if the brief satisfies rule 1's placement rule (or is exempt).

    Fails only for the one mechanically-reliable shape: a deferred SECTION
    present in a brief that has no verdict yet — i.e. deferred content sitting
    where a reviewer will read it before its findings exist. `lines` is a
    ready line source (the staged index copy, 320/600); by default the file on
    disk is read.
    """
    fence = Fence()
    has_deferred = has_verdict = False
    lineno = 0
    for line, is_first in (lines if lines is not None
                           else _iter_file_lines(path)):
        if is_first:
            lineno += 1
        if parse_allow(line) == "deferral":
            _note_marker_date(marker_deferments, line, rel or str(path), lineno)
            return True
        if not is_first:
            continue
        if not fence.is_text(line):
            continue
        # Verdict wins on a dual-word heading ("## Verdict — deferred folded
        # in"): it IS a verdict heading, and any verdict passes the file.
        if VERDICT_HEADING.match(line):
            has_verdict = True
        elif DEFERRED_HEADING.match(line):
            has_deferred = True
    return has_verdict or not has_deferred


def _header_block(lines):
    """The lines of a review file's header block: up to the first `##` heading
    or `HEADER_MAX_LINES`, continuation windows of a long line and anything
    inside a code fence (a quoted example, RS2) skipped. The one reading of where the header ends, for `header_warnings` and
    `board_values`."""
    fence = Fence()
    for n, (line, is_first) in enumerate(lines):
        if n >= HEADER_MAX_LINES:
            return
        if not is_first or not fence.is_text(line):
            continue
        if _SECTION_HEADING.match(line):
            return
        yield line


def board_values(lines) -> list[str]:
    """What a review file's header says its board item is: the value of each
    `Board:` line in the header block, in the typographies `BOARD_LINE` reads
    (`**Board:** docs/roadmap/<section>/<item>.md`, `board: none -- <why>`), or
    on the line under it where the value wrapped.
    `lines` is a line source as `_iter_file_lines` yields it. `pointerscan`
    reads a brief by this, so a queued pointer is briefed when a brief names
    it, not when its own prose says so."""
    return _board_values(list(_header_block(lines)))


def _board_values(block: list[str]) -> list[str]:
    out = []
    for line, after in zip(block, [*block[1:], ""]):
        # The bare form first: BOARD_LINE reads `**Board:**` as the value `**`.
        if _BOARD_BARE.match(line):
            if after.strip() and not _NEXT_FIELD.match(after):
                out.append(after.strip())
            continue
        m = BOARD_LINE.match(line)
        if m:
            out.append(m.group(1))
    return out


def board_values_of(text: str) -> list[str]:
    """`board_values` for a file already read as one string."""
    return board_values((ln, True) for ln in text.split("\n"))


def header_warnings(lines) -> list[str]:
    """Check 3 (warn only, 320/440): what a review file's header block lacks.

    `lines` is a line source as `_iter_file_lines` yields it. Reads only the
    header block: up to the first `##` heading, or `HEADER_MAX_LINES`. Returns
    `"board"` when no `board:` line names an item file or says `none — <why>`,
    and `"status"` when no `Status:` line carries an ISO date (the line itself
    or the lines it wraps onto, up to a blank line or the next `**Field:**`)."""
    block = list(_header_block(lines))
    board_ok = any(_BOARD_NONE.match(v) or _BOARD_PATH.search(v)
                   for v in _board_values(block))
    status_seen = status_dated = False
    in_status = False
    for line in block:
        if in_status:
            if not line.strip() or _NEXT_FIELD.match(line):
                in_status = False
            elif _ISO_DATE.search(line):
                status_dated = True
        m = STATUS_LINE.match(line)
        if m and not status_seen:
            status_seen = in_status = True
            if _ISO_DATE.search(m.group(1)):
                status_dated = True
    out = []
    if not board_ok:
        out.append("board")
    if not status_dated:
        out.append("status")
    return out


def _header_in_scope(name: str) -> bool:
    """A review file named for a day on or after `HEADER_BOUNDARY`."""
    m = RECORD_NAME.match(name)
    return bool(m and m.group(1) >= HEADER_BOUNDARY)


def brief_header_warnings(path: Path) -> list[str]:
    """`header_warnings` for the file on disk; [] outside the boundary."""
    if not _header_in_scope(path.name):
        return []
    return header_warnings(_iter_file_lines(path))


def _is_reviews_dir(p: Path) -> bool:
    return (p.is_dir() and p.name == "reviews" and p.parent.name == "docs"
            and "templates" not in p.parts)


def _dir_briefs(reviews_dir: Path) -> list[Path]:
    """Review briefs in a reviews dir.

    Skips README.md (the dir's own index, not a brief) and `*.deferred.md`
    (the sibling this rule EXISTS to create — reddening it would forbid the
    remedy).
    """
    return [f for f in sorted(reviews_dir.glob("*.md"))
            if f.name != "README.md" and not f.name.endswith(".deferred.md")]


def find_briefs(paths: list[Path]) -> list[Path]:
    """Review briefs in scope — same three invocation shapes as find_records."""
    briefs: list[Path] = []
    for base in paths:
        if base.is_file():
            if (_is_reviews_dir(base.parent) and base.suffix == ".md"
                    and base.name != "README.md"
                    and not base.name.endswith(".deferred.md")):
                briefs.append(base)
        elif _is_reviews_dir(base):
            briefs.extend(_dir_briefs(base))
        else:
            for reviews_dir in filewalk.dirs_named(base, "docs", "reviews"):
                if _is_reviews_dir(reviews_dir):
                    briefs.extend(_dir_briefs(reviews_dir))
    return sorted(dict.fromkeys(briefs))


def _dir_records(decisions_dir: Path) -> list[Path]:
    records = []
    for f in sorted(decisions_dir.glob("*.md")):
        m = RECORD_NAME.match(f.name)
        if m and m.group(1) >= BOUNDARY:
            records.append(f)
    return records


NUMBERED_NAME = re.compile(r"^\d{4}-(?!\d{2}-\d{2}\b).+\.md$")


def count_unread_numbered(paths: list[Path]) -> int:
    """Records named `NNNN-slug.md` that this scan does not read.

    They carry no date for the BOUNDARY gate, so `find_records` skips them by
    construction. The count is for the output only, so a pass over a repo that
    keeps its records under that scheme says what it did not look at (320/770).
    """
    dirs: list[Path] = []
    seen: set[Path] = set()
    for base in paths:
        if base.is_file():
            if _is_decisions_dir(base.parent) and NUMBERED_NAME.match(base.name):
                seen.add(base)
        elif _is_decisions_dir(base):
            dirs.append(base)
        else:
            dirs.extend(d for d in filewalk.dirs_named(base, "docs", "decisions")
                        if _is_decisions_dir(d))
    for d in dict.fromkeys(dirs):
        seen.update(f for f in d.glob("*.md") if NUMBERED_NAME.match(f.name))
    return len(seen)


def _is_decisions_dir(p: Path) -> bool:
    return (p.is_dir() and p.name == "decisions" and p.parent.name == "docs"
            and "templates" not in p.parts)


def find_records(paths: list[Path]) -> list[Path]:
    """Decision records in scope: docs/decisions/<date-named>.md, post-boundary.

    A base may be a tree to search, a decisions dir itself, or a single record
    file — the natural hand-run invocations (RS1: an explicitly-named path
    must be scanned, never silently matched by nothing and greened).
    """
    records: list[Path] = []
    for base in paths:
        if base.is_file():
            m = RECORD_NAME.match(base.name)
            if (m and m.group(1) >= BOUNDARY
                    and _is_decisions_dir(base.parent)):
                records.append(base)
        elif _is_decisions_dir(base):
            records.extend(_dir_records(base))
        else:
            for decisions_dir in filewalk.dirs_named(base, "docs", "decisions"):
                if _is_decisions_dir(decisions_dir):
                    records.extend(_dir_records(decisions_dir))
    return sorted(dict.fromkeys(records))


def staged_numbered(rel: str) -> bool:
    """Is this staged path a numbered record `count_unread_numbered` would count?"""
    p = Path(rel)
    return (NUMBERED_NAME.match(p.name) is not None
            and p.parent.name == "decisions" and p.parent.parent.name == "docs"
            and "templates" not in p.parts)


def staged_kind(rel: str) -> str | None:
    """`"record"`, `"brief"` or None for a repo-relative staged path: the same
    classification `find_records` / `find_briefs` make from the disk, decided
    from the path alone, since the file is read from the index (320/600)."""
    p = Path(rel)
    if p.suffix != ".md" or "templates" in p.parts:
        return None
    parent = p.parent
    if parent.parent.name != "docs":
        return None
    if parent.name == "decisions":
        m = RECORD_NAME.match(p.name)
        return "record" if m and m.group(1) >= BOUNDARY else None
    if (parent.name == "reviews" and p.name != "README.md"
            and not p.name.endswith(".deferred.md")):
        return "brief"
    return None


def scan_staged(staged: dict, suppressed: list[int] | None = None,
                warnings: list[tuple[str, str]] | None = None,
                marker_deferments: list | None = None
                ) -> tuple[list[str], list[str], list[str], list[str]]:
    """The hook plane (320/600): what this commit is about to make true.

    Both checks judge a WHOLE file (does the record carry a review line? does
    the brief carry a deferred section with no verdict?), so there is no
    added-line filter to apply as the line scanners do: that would pass a
    commit which deleted a record's review line, an edit that adds nothing.
    The unit is therefore the whole INDEX copy of every staged record or brief
    (`staged`: path -> anything, from `report.staged_paths`), judged by the
    same `scan_record` / `scan_brief` as the disk read. A file the commit does
    not touch is not judged here; CI's whole-tree read owns that.

    `warnings` collects Check 3's `(path, kind)` pairs for a staged review file
    in scope (warn only, 320/440); it never changes what is returned.

    Returns (records, record_failures, briefs, misplaced_briefs), all
    repo-relative."""
    records: list[str] = []
    failures: list[str] = []
    briefs: list[str] = []
    misplaced: list[str] = []
    for rel in sorted(staged):
        kind = staged_kind(rel)
        if kind is None:
            continue
        with report.staged_blob(rel) as fh:
            lines = _iter_fh_lines(fh)
            if kind == "record":
                records.append(rel)
                if not scan_record(Path(rel), suppressed, lines=lines,
                                   marker_deferments=marker_deferments):
                    failures.append(rel)
            else:
                briefs.append(rel)
                if not scan_brief(Path(rel), lines=lines,
                                  marker_deferments=marker_deferments):
                    misplaced.append(rel)
            for _ in lines:   # drain: git must see the stream read to its end
                pass
        if kind == "brief" and warnings is not None and _header_in_scope(Path(rel).name):
            with report.staged_blob(rel) as fh:
                lines = _iter_fh_lines(fh)
                warnings.extend((rel, k) for k in header_warnings(lines))
                for _ in lines:
                    pass
    return records, failures, briefs, misplaced


def run(paths: list[Path], root: Path, as_json: bool) -> int:
    records = find_records(paths)
    _suppressed: list[int] = []
    rel = lambda ps: [str(p.relative_to(root)) for p in ps]  # noqa: E731
    marker_deferments: list = []
    failures = [r for r in records
                if not scan_record(r, _suppressed,
                                   marker_deferments=marker_deferments,
                                   rel=str(r.relative_to(root)))]
    briefs = find_briefs(paths)
    misplaced = [b for b in briefs
                 if not scan_brief(b, marker_deferments=marker_deferments,
                                   rel=str(b.relative_to(root)))]
    warnings = [(str(b.relative_to(root)), k)
                for b in briefs for k in brief_header_warnings(b)]
    return _render(rel(records), rel(failures), rel(briefs), rel(misplaced),
                   len(_suppressed), as_json,
                   unread_numbered=count_unread_numbered(paths),
                   warnings=warnings, marker_deferments=marker_deferments)


_WARN_SHOWN = 20
_WARN_WORDS = {"board": "no `board:` line naming its item file (or `none \u2014 <grounds>`)",
               "status": "no `Status:` line carrying an ISO date"}


def _warning_lines(warnings: list[tuple[str, str]]) -> list[str]:
    """Check 3's stanza (warn only): empty when there is nothing to say, so a
    repo with no review file in scope sees the output it always saw."""
    if not warnings:
        return []
    files = sorted({p for p, _ in warnings})
    out = [f"\u26a0 {len(files)} review file(s) dated {HEADER_BOUNDARY} or later "
           f"lack a header field (warn only, not blocking):"]
    for p, k in warnings[:_WARN_SHOWN]:
        out.append(f"  {p} \u2014 {_WARN_WORDS[k]}")
    if len(warnings) > _WARN_SHOWN:
        out.append(f"  \u2026and {len(warnings) - _WARN_SHOWN} more")
    out.append("  Header lines: `**Board:** docs/roadmap/<section>/<item>.md` "
               "(or `none \u2014 <grounds>`) and `**Status:** <state>, <ISO date>`.")
    return out


def _render(records: list[str], failures: list[str], briefs: list[str],
            misplaced: list[str], n_suppressed: int, as_json: bool,
            unread_numbered: int = 0,
            warnings: list[tuple[str, str]] | None = None,
            marker_deferments: list | None = None) -> int:
    warnings = warnings or []
    marker_deferments = marker_deferments or []
    # 115/130 - coverage: every decision record gets the review-line check and
    # every brief the deferral check, one file each, so files opened and checks
    # run are one count here. Zero of both is a run that judged nothing.
    n_checked = len(records) + len(briefs)
    # A numbered record is something to check that this scan cannot read, so a
    # run over those alone keeps the "scanned nothing" alarm; a run over nothing
    # at all is out of scope (GUARDS.md draws the line, 160/1270 DE3).
    in_scope = bool(n_checked or unread_numbered)
    coverage = report.coverage_line(
        n_checked, n_checked, unit="check(s) run",
        not_in_scope=None if in_scope
        else "no dated decision record and no review brief")
    # 020/040: the excuse is a `reviewscan:allow` marker that exempted a record
    # (briefs' deferral markers are not in this tally, so not in this count).
    accepted = [(n_suppressed, "record(s) by allow-marker")]
    if as_json:
        print(json.dumps({
            # `verdict` is about what blocks and what was excused. A run that
            # matched no record is `clean` here (nothing blocks, nothing was
            # excused); `coverage.scanned_nothing` and `checked: []` say it
            # judged no record, and its human line is "not in scope" or "read
            # none of", never "clean" (320/770).
            **report.verdict_fields(len(failures) + len(misplaced), accepted),
            "checked": records,
            "failures": failures,
            "briefs_checked": briefs,
            "briefs_misplaced_deferral": misplaced,
            "unread_numbered_records": unread_numbered,
            "review_header_warnings": [{"path": p, "missing": k} for p, k in warnings],
            "coverage": report.coverage_dict(n_checked, n_checked,
                                             unit_key="checks_run",
                                             in_scope=in_scope),
            "deferments": allowmarker.deferments_dict(marker_deferments),
        }, indent=2))
        return report.exit_code(len(failures) + len(misplaced))

    if failures:
        for r in failures:
            print(f"✗ {r} — no review line. Add one:")
        print()
        print("Every decision record states its review judgement (REVIEW.md):")
        print("  **Review**: queued — docs/reviews/<brief>.md")
        print("  **Review**: not warranted — <grounds>")
        print("Omission is the bug: a blank can't be disagreed with. A genuine")
        print(f"exception carries `{ALLOW_MARKER} <reason>` on a line.")
    if misplaced:
        if failures:
            print()
        for b in misplaced:
            print(f"✗ {b} — deferred section inside the "
                  "brief, with no verdict yet.")
        print()
        print("REVIEW.md rule 1: deferred material lives in a SIBLING file,")
        print("not below a divider — reading is atomic, so a deferred section")
        print("is consumed by the act of reading the brief it sits in.")
        print("  mv the section into <brief>.deferred.md and point at it;")
        print("  the reviewer opens it only once its findings are written,")
        print("  then folds it back below the verdict and deletes it.")
        print(f"A genuine exception carries `{DEFERRAL_ALLOW} <reason>` —")
        print("scoped, so a review-line exemption does not waive this check.")
    if failures or misplaced:
        print(coverage)
    if not failures and not misplaced and not records:
        # Zero records matched: nothing was judged, so "clean" would read as
        # compliance over a repo whose records this scan cannot see (320/770).
        # Same exit status; only the wording changes.
        head = (f"⚠️ reviewscan read none of {unread_numbered} decision "
                "record(s): named by number (NNNN-slug), with no date to gate on"
                if unread_numbered else
                "✓ reviewscan not in scope for decision records — 0 "
                f"post-{BOUNDARY} dated record(s) matched")
        print(f"{head}; nothing was checked for a review line. {len(briefs)} "
              "review brief(s) keep deferred material out of the brief.")
        print(report.suppressed_line(
            [f"{n_suppressed} record(s) by allow-marker"]))
        print(coverage)
    elif not failures and not misplaced:
        print(report.pass_head(
            "reviewscan",
            f"{len(records)} post-{BOUNDARY} decision record(s) carry a review "
            f"line; {len(briefs)} review brief(s) keep deferred material out "
            "of the brief.", accepted))
        print(report.suppressed_line(
            [f"{n_suppressed} record(s) by allow-marker"]))
        print(coverage)
    if unread_numbered and (records or failures or misplaced):
        print(f"  not read: {unread_numbered} numbered NNNN-slug record(s), which "
              "carry no date to gate on")
    for ln in _warning_lines(warnings):
        print(ln)
    # 110/060 part 4: no ignore file, so only a dated marker prints this.
    for ln in allowmarker.marker_deferment_lines(marker_deferments):
        print(ln)
    return report.exit_code(len(failures) + len(misplaced))


def selftest() -> int:
    """Prove the tool detects its own fixtures — red and green legs."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        d = Path(td) / "docs" / "decisions"
        d.mkdir(parents=True)
        (d / "2026-07-25-1200-good.md").write_text(
            "# Good\n\n**Status**: draft • **Date**: 2026-07-25\n"
            "**Review**: not warranted — records-only edit\n")
        (d / "2026-07-25-1300-bad.md").write_text(
            "# Bad\n\n**Status**: draft • **Date**: 2026-07-25\n")
        (d / "2026-07-15-0900-frozen.md").write_text(
            "# Pre-boundary, frozen — must be skipped\n")
        (d / "0001-numeric-scheme.md").write_text(
            "# Retired scheme — must be skipped\n")
        (d / "README.md").write_text("# Not a record\n")
        (d / "2026-07-25-1400-exempt.md").write_text(
            "# Exempt\n<!-- reviewscan:allow: selftest fixture -->\n")
        tpl = Path(td) / "docs" / "build" / "templates" / "docs" / "decisions"
        tpl.mkdir(parents=True)
        (tpl / "2026-07-25-1500-shipped-example.md").write_text(
            "# A dated example inside a templates tree — must be skipped\n")

        r = Path(td) / "docs" / "reviews"
        r.mkdir(parents=True)
        (r / "2026-07-29-1200-leaky.md").write_text(
            "# Brief\n\n## Deferred — seeded questions\n\nQ1\n")
        (r / "2026-07-29-1300-split.md").write_text(
            "# Brief\n\nDeferred material: 2026-07-29-1300-split.deferred.md\n")
        (r / "2026-07-29-1300-split.deferred.md").write_text(
            "## Deferred — seeded questions\n\nQ1\n")
        (r / "2026-07-29-1400-finished.md").write_text(
            "# Brief\n\n## Deferred — folded back\n\n## Cold verdict\n\nPASS\n")
        (r / "2026-07-29-1500-prose.md").write_text(
            "# Brief\n\n- **Deferral exposure** — named, not denied: …\n")
        (r / "2026-07-29-1600-fenced.md").write_text(
            "# Brief\n\n```\n## Deferred — an EXAMPLE of the heading\n```\n")
        (r / "README.md").write_text("## Deferred — index, not a brief\n")

        records = find_records([Path(td)])
        failures = [rec.name for rec in records if not scan_record(rec)]
        briefs = find_briefs([Path(td)])
        misplaced = [b.name for b in briefs if not scan_brief(b)]
        ok = (sorted(rec.name for rec in records) == [
                  "2026-07-25-1200-good.md", "2026-07-25-1300-bad.md",
                  "2026-07-25-1400-exempt.md"]
              and failures == ["2026-07-25-1300-bad.md"]
              and sorted(b.name for b in briefs) == [
                  "2026-07-29-1200-leaky.md", "2026-07-29-1300-split.md",
                  "2026-07-29-1400-finished.md", "2026-07-29-1500-prose.md",
                  "2026-07-29-1600-fenced.md"]
              and misplaced == ["2026-07-29-1200-leaky.md"])
        print("reviewscan selftest:", "OK" if ok else "FAILED")
        if not ok:
            print("  in scope:", sorted(rec.name for rec in records))
            print("  failures:", failures)
            print("  briefs:", sorted(b.name for b in briefs))
            print("  misplaced:", misplaced)
        return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="REVIEW.md's mechanical half: decision records carry a "
                    "review line, and review briefs keep deferred material in "
                    "a sibling file")
    ap.add_argument("paths", nargs="*",
                    help="files or directories to scan (default: --root)")
    ap.add_argument("--root", default=".",
                    help="repo root, for relative reporting (default: .)")
    ap.add_argument("--staged", action="store_true",
                    help="the hook plane: judge the STAGED (index) copy of "
                         "each decision record and review brief the commit "
                         "touches, whole; paths then scope the staged set and "
                         "are repo-relative (default: every staged one; run "
                         "from the repo root, as a hook does)")
    ap.add_argument("--json", action="store_true",
                    help="machine-readable output")
    ap.add_argument("--selftest", action="store_true",
                    help="prove the tool against its own fixtures, then exit")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()

    root = Path(args.root).resolve()
    if not root.is_dir():
        return report.broken("reviewscan", f"--root {args.root} is not a directory")
    if args.staged:
        rc = report.refuse_other_repo("reviewscan", root)
        if rc is not None:
            return rc
        try:
            staged = dict.fromkeys(report.staged_paths())
        except report.STAGED_DIFF_FAILURES as e:
            return report.git_diff_failed("reviewscan", e)
        # Repo-relative scope, normalised and refused the way the other staged
        # guards do (`report.scope_staged`, roadmap 115/360).
        rc, staged = report.scope_staged("reviewscan", staged, args.paths,
                                         "docs/")
        if rc is not None:
            return rc
        suppressed: list[int] = []
        header_warns: list[tuple[str, str]] = []
        marker_deferments: list = []
        try:
            recs, fails, briefs, misplaced = scan_staged(staged, suppressed,
                                                         header_warns,
                                                         marker_deferments)
        except report.STAGED_DIFF_FAILURES as e:
            return report.git_diff_failed("reviewscan", e)
        except OSError as e:
            return report.cannot_read("reviewscan", e)
        return _render(recs, fails, briefs, misplaced, len(suppressed),
                       args.json,
                       unread_numbered=sum(map(staged_numbered, staged)),
                       warnings=header_warns,
                       marker_deferments=marker_deferments)
    # A RELATIVE target resolves against --root, never the caller's cwd:
    # mixing the two reads one repo's file under another repo's rules,
    # and neither half of the output says so (roadmap 010/110).
    paths = [((root / p) if not Path(p).is_absolute()
              else Path(p)).resolve()
             for p in (args.paths or [args.root])]
    for p in paths:
        if not p.exists():
            return report.broken("reviewscan", f"{p} does not exist")
    return run(paths, root, args.json)


if __name__ == "__main__":
    sys.exit(main())
