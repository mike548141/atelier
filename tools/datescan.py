#!/usr/bin/env python3
"""datescan — the mechanical check for absolute-UTC dating discipline in records.

The rule (2026-07-22 invariant-candidates review, seam S3): a dated record
states ISO-8601 absolute dates stamped from `date -u`; it never carries a
relative-time word ("today", "yesterday", "last week") whose meaning drifts
with the reader's "now"; and a dated maintenance edit carries its date. The
house has already paid for a real miss of this class — a standing correction
that cost a five-file sweep when a record was stamped from local NZ time
(a day ahead of UTC in the evening) instead of `date -u`. A rule enforced by
intent alone fails the next tired session the same way; this is the machine
that catches the shape of the mistake before it lands.

WIRING (verified 2026-10-05): ENFORCED. The floor registry (`tools/floor.py`) runs this
scanner blocking on both planes — the pre-commit hook and CI — and
`floor.py --list` prints it `enforced`. It shipped first-of-kind and
advisory-only (`--warn` in CI, kept out of the hook until reviewed); the
flip to blocking in CI was Mike's ruling in d24caec (2026-07-23), after the
cold review passed and the docs re-baselined to zero genuine breaches, and
the registry (40c7a22, 2026-07-25) then put it on the hook plane too. On the
hook plane it runs `--staged` (320/600): the INDEX copy of each staged Markdown
file, scanned whole for fence context, findings kept only on the lines the
commit adds; CI keeps the whole-tree read. `--warn` remains a report-only
mode for re-baselining; the registry's `advisory` form uses it.

Two independent checks, both over `docs/**` Markdown by default:

  * RELATIVE-TIME-WORD DENYLIST — a fixed set of English words/phrases whose
    meaning is relative to the moment of reading, not an absolute point in
    time ("today", "yesterday", "tomorrow", "last week", "next month", …).
    Any hit outside an exemption is flagged: the fix is either an ISO-8601
    date stamped from `date -u`, or the sentence doesn't need dating at all.

  * ISO/UTC SHAPE CHECK — two sub-checks over date-*looking* text:
      - a non-ISO absolute date (`23/07/2026`, `23 July 2026`, `July 23, 2026`)
        is flagged as `non-iso-date` — the shape is unambiguous but not the
        house format (RECORD.md, CONVENTIONS.md: `YYYY-MM-DD`).
      - an ISO-*shaped* date (`\\d{4}-\\d{2}-\\d{2}`) that is not a real
        calendar date (`2026-13-40`) is flagged as `invalid-iso-date` — the
        shape is right but the value is impossible, a stronger signal than a
        typo elsewhere: something was hand-typed, not machine-stamped.

EXEMPTIONS — deliberately generous, because a false positive here costs a
comment, but a noisy scanner trains itself away (the house's own standing
preference: under-flag with clear exemptions over being noisy). Three layers,
same shape as the sibling scanners:

  * QUOTED EXTERNAL TEXT. A fenced (``` ```) code block is skipped whole,
    matching linkscan/sizescan; a 4-space-indented code block (CommonMark's
    other code-block form) is skipped per-line the same way wrapscan does
    (DSR6) — before this fix only fenced code was exempt. An inline
    `` `code span` `` is blanked before either check runs (linkscan's
    `_strip_inline_code`), so a literal `` `today` `` in a code example
    never fires.

    A blockquoted line (`>` at the start, after leading whitespace) never
    BLOCKS; since 115/090 it is read and REPORTED (see REPORT-ONLY below).
    STATED HONESTLY, NOT ROUNDED UP (DSR1 finding on the
    original wording): `>` is not only how a quoted external source's words
    read in Markdown — it is ALSO this house's own callout-block style (see
    COMMUNICATION.md; `AUTONOMY.md`'s own `>` blocks; the `> 🎯 S1…` seam
    candidates in the S3 intent doc are the repo's own normative text, not a
    quotation). The blockquote skip therefore over-exempts: a relative-time
    claim inside the house's own `>`-styled callout is silently missed, not
    just a genuinely-quoted external source's. A per-line "is this an
    attribution quote or a callout" classifier was considered and rejected —
    the house's own icon vocabulary is deliberately NOT a fixed, closed set
    (COMMUNICATION.md: "don't ration the icon vocabulary to a fixed set"),
    so any icon-based classifier would itself silently miss callouts using an
    icon not on its list, trading one silent-miss class for another instead
    of removing it. This scanner picks the honest, simpler statement over a
    heuristic that would look more precise than it is: **every** `>` line is
    exempt from blocking, house callouts included, and that is a real gap,
    not a stated limit that turned out narrower in practice. What closed the
    SILENT half of it is the report-only tier below: the gap still cannot
    block, and a `>` line's dating is now listed, with two exceptions that
    still print nothing anywhere (DQ5, 160/988): a `>` line indented four
    or more columns (a quote nested under a list item) is read as indented
    code first and skipped, and a bare "today" with no date cue is not
    reported on any line (see REPORT-ONLY below).

  * PROSE *ABOUT* RELATIVE TIME — the hard exemption, because "this rule bans
    the word today" and "the meeting is today" are structurally identical to
    a regex. The only mechanically-honest signal available is USE vs MENTION
    by punctuation: a relative-time word or phrase inside a quoted SPAN — a
    matching pair of quote marks with the opener before the match and the
    closer at or after it (`"today"`, `'yesterday'`, curly “last week”, or a
    multi-word phrase inside a longer quoted example like `"new this year"`)
    — is treated as a MENTION (the word itself is the topic) and exempted.
    This is exactly the shape the S3 rule's own worked examples use. DSR4:
    the span check (not just the two characters immediately flanking the
    match) is what makes the multi-word case work — the original adjacency-
    only check missed a banned phrase sitting mid-quote. It is a narrow,
    honest heuristic, not a parser: prose that discusses relative time WITHOUT
    quoting the word ("the meaning of yesterday drifts by design") still
    false-positives, and is meant to be closed with a `datescan:allow`; and
    the wider span check makes the OTHER direction (a genuine use that
    happens to sit inside an unrelated quoted sentence) slightly more likely
    too — both are accepted trade-offs, not new blind spots.

  * THE ALLOW MARKER / IGNORE FILE. A line carrying `datescan:allow: <reason>`
    anywhere is exempt from every check on that line; the scoped form
    `datescan:allow:<kind>: <reason>` exempts that one kind only. The grammar
    is the shared one (`allowmarker.py`, first tightened here as the S3 cold
    review's DSR8 and since followed by every sibling): the marker sits at a
    word boundary and is followed by a colon and a non-empty reason, so prose
    that merely *mentions* the marker text, or a scope with no reason after
    it, exempts nothing. A glob in `.datescanignore` at the scan root exempts
    a path wholesale (mirrors every sibling scanner's ignore file).

REPORT-ONLY (115/090, Mike's answer 2026-11-03: "Carry on to datescan", the
leakscan tier built the same way: nothing that blocks today stops blocking).
A blockquoted line gets every check a prose line gets; each hit is listed in
a report-only block, counted on a `datescan advisory: N finding(s)` line
printed on every run (zero included, the floor board reads it), and never
moves the exit code. A finding's `response` defaults to block, so a finding
built without saying fails safe into the gate. An allow-marker or a
`.datescanignore` glob exempts a report-only hit exactly as a blocking one.
A LOCAL DATE reports too, on the `--staged` plane only (320/270). While this
machine's calendar day is not UTC's, a line the commit ADDS that carries the
machine's date is listed as `local-date`: `2026-09-09` is well-formed whether it
is the right day or a day ahead, so shape alone never saw it. It never blocks,
because a deadline or a day somebody named in local time reads the same; a line
that names its zone or says "local time" is not listed. Measured over atelier's 30 days
to 2026-12-13: 59 of the 532 commits made while the two days differed would have
listed one, some a record's own date a day ahead and most a local day named with
no zone. CI cannot ask (its clock is UTC, and a committed line's moment is gone).
The bare "today" below is NOT reported: measured across the estate it is
~2,650 hits, overwhelmingly the "currently" sense, a flood rather than a
reading. `test_datescan.BlockingSetPinned` pins one fixture per check that
blocked, and the edges a one-line narrowing would move: `>` after a list
marker, in a heading, in a table row and mid-line, each "today" cue and its
window, both slash-date field orders and a two-digit year (DQ1, 160/988). A
narrowing it has no fixture for can still pass it. Design and
residuals: `datescan.off-rules.design.md`.

STATED RESIDUAL, HONESTLY (do not round this to "solved"):

  * The rule's third clause — "a dated maintenance edit carries its date" —
    is NOT mechanically checked here. Naming "this line is a maintenance
    edit that needed a date and didn't get one" requires knowing the edit's
    *intent*, which a text scanner cannot see; guessing would make this the
    kind of noisy tool the house has already rejected once (sizescan's
    prose-cold-content residual is the same shape). That clause stays
    caught at review, never measured.
  * The quote-flanked MENTION heuristic is punctuation-shaped, not
    semantic — unquoted prose *about* relative time still false-positives
    (see above), and a *use* that happens to sit inside quotation marks for
    an unrelated reason (a quoted sentence that itself says "we'll ship
    tomorrow") would wrongly exempt. Both directions are accepted trade-offs,
    not blind spots — they're the reason this scanner first shipped
    advisory-only, until reviewed.
  * "today" is narrowed to date-adjacent contexts (a dating cue word, or an
    ISO date elsewhere on the line — see TODAY_RX/_is_date_adjacent_today,
    DSR3), because the reviewed corpus found it used ~9:1 as a "currently"
    hedge rather than a calendar-date claim. The accepted cost: a bare,
    genuine "today = this date" claim with no cue and no ISO date alongside
    it on the same line now scans clean — a real silent-miss, traded
    deliberately for killing the dominant noise source.
  * The non-ISO date patterns are common English/NZ shapes (slash-dates,
    dash-dates, "23 July 2026", "July 23, 2026") — not exhaustive of every
    locale's date grammar. A three-numeral slash/dash requirement
    (`DD/MM/YYYY`, not `DD/MM`) keeps ordinary fractions ("3/4 of the work")
    from false-firing. Named gap (DSR5): a slash date in ISO field order,
    `2026/07/23` (YYYY/MM/DD), still scans clean — the slash-date pattern
    only reads `DD/MM/YYYY`. The numeral-triple patterns (slash-date,
    dash-date) also require the pair to be a plausible (day, month) coordinate
    in either field order (`_plausible_date_fields`, DSR2) — this is what
    keeps a session number like `23/26/27` from false-firing as a date; it is
    a plausibility gate, not a real calendar-date check (that's ISO_DATE_RX's
    job on the actual ISO shape).
  * Only `docs/**` Markdown is scanned by default (dated records live there);
    code comments, commit messages, and non-Markdown prose are out of scope.

Exit codes (fail-safe — anything but a clean scan is non-zero, UNLESS --warn):
  0  clean, or report-only findings only; or --warn was given (report-only
     mode — never blocks)
  1  blocking findings, and --warn was NOT given
  2  usage / config error (a broken scan is NOT a pass)

Zero third-party dependencies; stdlib only, so a peer who adopts atelier can
run it with the system python3 and no install — and CI needs nothing but
Python.
"""

from __future__ import annotations

import argparse
import codecs
import fnmatch
import json
import re
import sys
import time
from dataclasses import dataclass, field, asdict
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import filewalk  # noqa: E402
import allowmarker  # noqa: E402
import report  # noqa: E402

# A line carrying this marker is intentionally exempt: from every check on that
# line in the unscoped form, from one kind in the scoped form. Keep the reason
# on the same line so the exemption is self-documenting and greppable, same
# contract as the sibling scanners.
ALLOW_MARKER = "datescan:allow"

# DSR8 (tightened past the bare-substring read the siblings once had; every
# sibling has since followed, and the grammar is now one shared module,
# `allowmarker.py`): the marker sits at a word boundary (so it cannot hide
# inside a longer token) and is followed by a colon and a non-empty reason,
# `datescan:allow: <reason>`. The reason must start with a WORD character (not
# just any non-whitespace) so an empty-reason marker inside its own HTML
# comment, `<!-- datescan:allow: -->`, is not mistaken for a reason of "-->".
# A scope (`datescan:allow:<kind>: <reason>`) narrows it to one finding kind.
ALLOW_SCOPE_RX = allowmarker.marker_rx(ALLOW_MARKER, scope="one", group="kind")


def parse_allow(line: str) -> str | None:
    """The scope of the line's allow-marker, or None if it carries none.

    `""` means every kind on the line; a kind name means just that one.
    A marker with no reason returns None — a mention, not an exemption."""
    return allowmarker.scope_of(ALLOW_SCOPE_RX, line, "kind")


@dataclass
class Tally:
    """What the scan removed AFTER finding it — rule (b) of `method/GUARDS.md`.

    A guard that subtracts silently prints the same clean tick for "nothing
    matched" and "everything matched and was exempted"."""
    by_marker: dict[str, int] = field(default_factory=dict)
    files_by_glob: int = 0
    # 020/380 — a physical line longer than `_MAX_LINE_BYTES` is scanned only
    # up to that cap (see `_iter_physical_lines`); this counts how many times
    # that happened, so the truncation is REPORTED rather than silent.
    lines_truncated: int = 0
    # 160/480 AM10: allow-markers whose scope names a rule that does not
    # exist, which are silently inert (the finding they were written for still
    # reports). Counted so a typo is visible on a clean run too.
    unknown_scope_markers: int = 0
    # 115/130 — coverage, the sibling of the suppression count: how many
    # Markdown files were opened and how many physical lines read, so a run
    # over nothing cannot print the same clean result as a run over everything.
    files_opened: int = 0
    lines_read: int = 0
    # Staged Markdown files before the ignore file, on the hook plane only
    # (`report.nothing_staged`); None on the tree plane.
    staged_candidates: "int | None" = None
    # 110/060 - the `review-by` dates `.datescanignore`'s globs declare
    # (`allowmarker.read_ignore_deferments`). A lapsed or unreadable date
    # WARNS and never blocks.
    deferments: list = field(default_factory=list)
    # 110/060 part 4 - the `review-by` dates a counted line marker's reason
    # declares (`allowmarker.record_marker_deferment`); warn-only, like the
    # glob form, and reported on the same `deferments:` line.
    marker_deferments: list = field(default_factory=list)

    def coverage(self) -> str:
        return report.coverage_line(
            self.files_opened, self.lines_read,
            not_in_scope=report.nothing_staged(self.staged_candidates))

    def deferment_report(self) -> str:
        return allowmarker.deferment_report(
            IGNORE_FILE, self.deferments + self.marker_deferments)

    @property
    def marker_total(self) -> int:
        return sum(self.by_marker.values())

    def accepted_parts(self) -> list[tuple[int, str]]:
        """What the scan met and then excused by a mechanism the repo wrote
        down (020/040): allow-markers and `.datescanignore` globs. Not the
        report-only blockquote class (it has its own advisory line), not inert
        markers, not coverage gaps."""
        return report.marker_glob_parts(self.marker_total, self.files_by_glob,
                                        IGNORE_FILE)

    def note_marker(self, kind: str) -> None:
        self.by_marker[kind] = self.by_marker.get(kind, 0) + 1

    def note_unknown_scope(self) -> None:
        self.unknown_scope_markers += 1

    def note_line_truncated(self) -> None:
        self.lines_truncated += 1

    def summary(self) -> str:
        """One stable line, known zeros printed, so two runs compare."""
        return report.suppressed_line(
            [f"{self.marker_total} by allow-marker",
             f"{self.files_by_glob} file(s) by .datescanignore",
             f"{self.lines_truncated} over-long line(s) scanned truncated",
             f"{self.unknown_scope_markers} marker(s) naming no rule"],
            breakdown=self.by_marker)


# What a marker's scope may name (160/480 AM10): the finding kinds below.
FINDING_KINDS = frozenset({"relative-time-word", "non-iso-date", "invalid-iso-date", "local-date",
                           "over-long-line"})

# 160/370 BL1: a content line longer than the read cap (`_MAX_LINE_BYTES`) is
# read only up to it, so a relative-time word or a date past the cap was never
# seen while the scan exited 0. The scan now fails closed on such a line with a
# finding of its own kind, blocking like the others (reporting on a blockquote),
# exempted the usual ways: a scoped marker in the read part, or an ignore glob.
OVER_LONG_KIND = "over-long-line"

# Only these extensions are scanned — dated records are Markdown prose, not
# code or config. Matches linkscan's MARKDOWN_SUFFIXES.
MARKDOWN_SUFFIXES = {".md", ".markdown"}

# Paths never worth walking. Hardcode-skip ONLY names that are never
# human-authored prose — VCS, dependency, and tool-cache dirs (matches the
# sibling scanners; see linkscan.py's header for why `build`/`dist` are
# deliberately absent).
SKIP_DIR_NAMES = {".git", "node_modules", "__pycache__", ".venv", "venv",
                  ".mypy_cache", ".ruff_cache", ".pytest_cache",
                  ".idea", ".vscode"}

# The relative-time denylist. Deliberately a fixed, modest set of unambiguous
# relative-time words/phrases — not every possible hedge ("recently",
# "currently", "soon" are excluded: their relation to a specific moving
# anchor date is weaker, and the house explicitly prefers under-flagging with
# clear exemptions over a noisy scanner that trains itself away. Multi-word
# phrases are matched as literal word sequences; sorted longest-first so a
# longer phrase wins the alternation over a shorter prefix (not load-bearing
# here since none is a prefix of another, but keeps the invariant honest).
#
# NOTE: "today" is deliberately NOT in this list — see TODAY_RX and
# _is_date_adjacent below (DSR3). Every other term here is unambiguous: they
# occur almost exclusively as a claim about a specific point in time. "today"
# is not — the corpus review found it used overwhelmingly as a weak-anchor
# hedge ("still correct today", i.e. "currently"), the exact class this list
# already excludes for "recently"/"currently"/"soon". "today" straddles both
# senses, so it gets its own narrower check instead of a bare denylist entry.
RELATIVE_TIME_TERMS = sorted([
    "tonight", "tomorrow", "yesterday",
    "last night", "last week", "last month", "last year",
    "next week", "next month", "next year",
    "this week", "this month", "this year",
    "the other day", "a few days ago", "a few weeks ago", "a few months ago",
], key=len, reverse=True)

RELATIVE_TIME_RX = re.compile(
    r"\b(?:" + "|".join(re.escape(t) for t in RELATIVE_TIME_TERMS) + r")\b",
    re.IGNORECASE)

# DSR3: "today" is checked separately, narrowed to DATE-ADJACENT contexts —
# a cue word/phrase that signals "today" is standing in for a specific
# calendar date, not just hedging "at present". Cues: an explicit dating verb
# ("date[d]", "stamp[ed]", "dating"), the "as of" construction, or an
# ISO-8601-shaped date appearing anywhere else on the same line (e.g. "Today,
# 2026-07-23" or "today (2026-07-23)" — comparing/pairing "today" with a real
# date is itself evidence it's being used as one).
#
# HONEST LIMIT (do not round this to "solved"): this narrows false positives
# at the cost of a real false-negative class — a bare, genuine calendar-date
# claim with no cue word and no ISO date alongside it on the same line
# ("Filed today.") now scans clean. That trade is deliberate: the reviewed
# corpus showed the hedge sense dominates ~9:1, so the bare form is now
# treated as the common (silent-miss-accepted) case rather than the flagged
# one — the same under-flag-over-noise call the denylist already makes for
# "recently"/"currently"/"soon".
TODAY_RX = re.compile(r"\btoday\b", re.IGNORECASE)
TODAY_CUE_RX = re.compile(r"\b(?:date[ds]?|dating|stamp(?:ed)?)\b|\bas\s+of\b",
                           re.IGNORECASE)
_TODAY_CUE_WINDOW = 40  # characters either side of the match to scan for a cue


def _is_date_adjacent_today(line: str, start: int, end: int) -> bool:
    """DSR3: True if a "today" match at [start, end) sits near a dating cue
    (see TODAY_CUE_RX) or an ISO-8601-shaped date NEARBY (same window) —
    the narrowing heuristic that keeps the currently-sense "today" quiet
    while still catching the calendar-date sense. Window-based, not
    grammar-aware: see the honest limit noted above TODAY_RX.

    Both checks are windowed around the match, NOT scanned over the whole
    line — an earlier version of this heuristic checked the ISO date over
    the whole line, which false-fired on long lines carrying an unrelated
    ISO-dated link path or citation far from the "today" match (found live
    in docs/SESSIONS.md during this fix's own re-baseline, e.g. a line
    linking to `sessions/2026-07-14-2142-....md` while separately using
    "today" in the currently-sense sixty-odd characters away)."""
    lo = max(0, start - _TODAY_CUE_WINDOW)
    hi = min(len(line), end + _TODAY_CUE_WINDOW)
    window = line[lo:hi]
    return bool(TODAY_CUE_RX.search(window) or ISO_DATE_RX.search(window))

# Non-ISO absolute-date shapes. A three-numeral slash date requires TWO
# slashes (`DD/MM/YYYY`), so an ordinary fraction ("3/4 of the work") never
# matches — only one slash there.
_MONTH = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
          r"Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|"
          r"Nov(?:ember)?|Dec(?:ember)?)")


def _plausible_date_fields(a: int, b: int) -> bool:
    """DSR2: True if the numeral pair (a, b) could plausibly be (day, month)
    or (month, day) in EITHER field order — used to keep the numeral-triple
    patterns below (slash-date, dash-date) from firing on ordinary numeric
    triples that are not dates at all, e.g. a session number `23/26/27`
    (23 is a plausible day, but 26 is not a plausible month in either
    reading). Deliberately not a full calendar-date validator — the ISO
    shape check owns real invalid-date detection (leap years etc); this is
    just a coordinate-plausibility gate ahead of the noisier free-form
    patterns."""
    return (1 <= a <= 31 and 1 <= b <= 12) or (1 <= a <= 12 and 1 <= b <= 31)


# Each entry is (kind, pattern, validator). The validator, if given, is
# called with the first two captured numeral groups (as ints); a False
# return drops the match as an implausible date rather than a finding —
# see _plausible_date_fields. Patterns with no numeral ambiguity (the month
# is spelled out) carry no validator.
NON_ISO_PATTERNS: list[tuple[str, "re.Pattern[str]", object]] = [
    ("slash-date", re.compile(r"\b(\d{1,2})/(\d{1,2})/(\d{2,4})\b"),
     _plausible_date_fields),
    # DSR5: dash DD-MM-YYYY (e.g. `23-07-2026`) — a form that scanned clean
    # before this fix. Requires a 4-digit year so it can't be confused with
    # an ISO date (which requires a 4-digit YEAR FIRST — ISO_DATE_RX owns
    # that shape) or a hyphenated identifier. The `(?<!\d{4}-)` lookbehind
    # is load-bearing: without it this pattern false-fires on the house's
    # own session-log ID convention, `YYYY-MM-DD-HHMM`
    # (e.g. `2026-07-22-1021` reads its trailing `07-22-1021` as a
    # plausible MM-DD-"year" triple — found live in docs/SESSIONS.md during
    # this fix's own re-baseline). Still doesn't cover every locale's
    # dash-date grammar (see the header's honest residual).
    ("dash-date", re.compile(r"(?<!\d{4}-)\b(\d{1,2})-(\d{1,2})-(\d{4})\b"),
     _plausible_date_fields),
    ("month-day-year", re.compile(
        rf"\b{_MONTH}\.?\s+\d{{1,2}}(?:st|nd|rd|th)?,?\s+\d{{4}}\b", re.IGNORECASE),
     None),
    ("day-month-year", re.compile(
        rf"\b\d{{1,2}}(?:st|nd|rd|th)?\s+(?:of\s+)?{_MONTH}\.?,?\s+\d{{4}}\b",
        re.IGNORECASE),
     None),
]

# An ISO-8601-SHAPED date. Digits-only, so a template placeholder like the
# literal text `YYYY-MM-DD` never matches (no digits to capture).
ISO_DATE_RX = re.compile(r"\b(\d{4})-(\d{2})-(\d{2})\b")

# Quote-mark pairs used for the USE-vs-MENTION heuristic: a relative-time word
# immediately flanked by a matching pair is treated as a MENTION (prose about
# the word) and exempted — the exact shape the S3 rule's own worked examples
# use ('no relative-time words ("today", "yesterday", "last week")').
_QUOTE_PAIRS = {'"': '"', "'": "'", "“": "”", "‘": "’"}

_FENCE = re.compile(r"^(`{3,}|~{3,})")

# --- the report-only tier (115/090) --------------------------------------
#
# A finding's response. Defaulted to block on `Finding`, so a finding built
# anywhere without saying fails SAFE, into the gate (secretscan's and
# leakscan's shape). Only a hit on a blockquoted line builds an advisory one.
RESPONSE_BLOCK = "block"
RESPONSE_ADVISORY = "advisory"
# `Finding.where` for a hit on a blockquoted (`>`) line: the one surface this
# scanner exempts from blocking that is ALSO the house's own callout style.
WHERE_BLOCKQUOTE = "blockquote"
# `Finding.where` for the local calendar date on a line the commit adds, while
# UTC is on another day (320/270). Only the staged plane can ask it.
WHERE_STAGED = "staged"
# A line that says which frame it is in has declared it: this machine's own
# zone names (NZST, NZDT), a UTC offset, or the words "local time", "day" or "date".
_ZONE_NAMED_RX = re.compile("|".join(
    [r"[+-]\d{2}:\d{2}\b", r"\b[Ll]ocal (?:time|date|day)\b"]
    + [rf"\b{re.escape(z)}\b" for z in time.tzname if z not in ("UTC", "GMT")]))
# The line `render_human` prints on EVERY run, zero included, so a reader and
# `tools/floor.py`'s board read the count off one run (the advisory-count
# contract, `floor.advisory_count_rx`).
ADVISORY_COUNT_PREFIX = "datescan advisory:"


@dataclass
class Finding:
    path: str          # the flagged Markdown file (repo-relative)
    line: int
    kind: str          # one of FINDING_KINDS
    match: str          # the matched text, as written
    detail: str        # human hint at the fix
    # 115/090: "block" | "advisory". Defaulted to block (fails safe).
    response: str = RESPONSE_BLOCK
    # "" for a prose line; WHERE_BLOCKQUOTE for a hit on a `>` line, which
    # reports and never blocks; WHERE_STAGED for a local-date hit, likewise.
    where: str = ""

    @property
    def blocks(self) -> bool:
        # Anything but the one report-only value blocks, so a misspelt or
        # missing response fails safe into the gate (DQ10, 160/988).
        return self.response != RESPONSE_ADVISORY


def _content_lines(text: str):
    """Yield (lineno, line) for lines outside fenced code blocks — quoted
    external text (a pasted log, an example doc) is not this repo's own
    dating claim. Fence pairing matches linkscan's _content_lines exactly:
    a fence closes only on a run of the same character at least as long as
    the opener, with no trailing info string."""
    in_fence = False
    fence_char = ""
    fence_len = 0
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.lstrip()
        m = _FENCE.match(stripped)
        if in_fence:
            if m and m.group(1)[0] == fence_char and len(m.group(1)) >= fence_len \
                    and stripped.rstrip() == m.group(1):
                in_fence = False
            continue
        if m:
            in_fence = True
            fence_char = m.group(1)[0]
            fence_len = len(m.group(1))
            continue
        yield lineno, line


def _is_blockquote(line: str) -> bool:
    return line.lstrip().startswith(">")


# DSR6: CommonMark's indented-code-block rule (4+ leading columns), applied
# per-line like wrapscan's INDENTED_CODE_COLUMNS/_is_indented_code — a
# 4-space-indented code example wasn't exempt before this fix (only fenced
# code was), so a relative-time word or non-ISO date inside one flagged.
INDENTED_CODE_COLUMNS = 4


def _leading_columns(line: str) -> int:
    """Count leading-whitespace columns, expanding tabs to the next 4-column
    stop. Simple and stated, not a full CommonMark tab-expansion
    implementation (matches wrapscan's helper of the same name/shape)."""
    cols = 0
    for ch in line:
        if ch == " ":
            cols += 1
        elif ch == "\t":
            cols += INDENTED_CODE_COLUMNS - (cols % INDENTED_CODE_COLUMNS)
        else:
            break
    return cols


def _is_indented_code(line: str) -> bool:
    if line.strip() == "":
        return False
    return _leading_columns(line) >= INDENTED_CODE_COLUMNS


def _strip_inline_code(line: str) -> str:
    """Blank out inline `code spans` so a link-shaped/date-shaped example
    inside them isn't read as a live claim. Identical to linkscan's helper —
    backtick runs must match in length (CommonMark)."""
    out: list[str] = []
    i = 0
    n = len(line)
    while i < n:
        if line[i] == "`":
            j = i
            while j < n and line[j] == "`":
                j += 1
            ticks = line[i:j]
            close = line.find(ticks, j)
            if close != -1 and line[close:close + len(ticks)] == ticks \
                    and (close + len(ticks) >= n or line[close + len(ticks)] != "`"):
                out.append(" " * (close + len(ticks) - i))
                i = close + len(ticks)
                continue
        out.append(line[i])
        i += 1
    return "".join(out)


def _is_quoted_mention(line: str, start: int, end: int) -> bool:
    """USE-vs-MENTION by punctuation: True if the match falls inside a quoted
    SPAN — the nearest matching pair of quote marks with the opener before
    the match and the closer at or after it. This is DSR4's fix: the
    original check only looked at the two characters immediately flanking
    the match, so a banned word inside a multi-word quoted example (`"new
    this year"`, matching the phrase "this year") was wrongly caught — the
    opening quote sits before "new", not immediately before "this". Checking
    the enclosing span instead of adjacency catches both the single-word
    case (`"today"`) and the multi-word case.

    Honest limit (unchanged from before DSR4, see module docstring): this is
    still punctuation-shaped, not semantic. A genuine USE that happens to
    sit inside an unrelated quoted sentence — a quote that itself says
    "we'll ship tomorrow" — is still wrongly exempted; a span check makes
    this slightly MORE likely (a wider net), not less. Accepted trade-off,
    same direction the header already documents."""
    for open_ch, close_ch in _QUOTE_PAIRS.items():
        open_pos = line.rfind(open_ch, 0, start)
        if open_pos == -1:
            continue
        close_pos = line.find(close_ch, end)
        if close_pos == -1:
            continue
        between = line[open_pos + 1:start]
        # Straight quotes reuse the same character for open and close, so a
        # stray same-char quote between the candidate opener and the match
        # means `open_pos` is really the CLOSE of some earlier, unrelated
        # quoted segment — not a genuine opener for this match.
        if close_ch == open_ch:
            if close_ch in between:
                continue
        elif open_ch in between:
            continue
        return True
    return False


# Streaming-read tuning (020/380, reusing 020/370's secretscan shape — see
# `tools/secretscan.py`'s `_iter_numbered_lines`, duplicated rather than
# imported because each guard's reader differs; 160/730 RT5). Every constant is a FIXED
# size, independent of the file or tree being scanned. `_MAX_LINE_BYTES` is
# two-plus orders of magnitude past any realistic wrapped-prose line (the
# house width is ~80-85 columns; even a long URL or table row rarely runs to
# a few hundred characters) — real content is never truncated; it exists to
# bound the pathological case (one absurd multi-MB "line") to a fixed, cheap
# constant instead of letting it scale with the file.
_READ_CHUNK_BYTES = 1 * 1024 * 1024
_MAX_LINE_BYTES = 8 * 1024


def _iter_physical_lines(path: Path):
    """Yield `(lineno, text, truncated)` for every physical line in `path`,
    reading and decoding it in fixed-size chunks so peak memory for ONE file
    is bounded by `_MAX_LINE_BYTES` (plus one read chunk in flight) —
    independent of the file's total size or its longest line. Replaces the
    old `read_text()` whole-file string → `text.splitlines()` whole-file
    list, which held the file's content twice over at once, scaling peak
    memory directly with file size (measured while building this fix: ~95 MB
    of growth for a 23 MB larger many-line file, ~268 MB for a 23 MB larger
    single-line file — see the board item's before/after table)."""
    with open(path, "rb") as fh:
        yield from _iter_physical_lines_fh(fh)


def _iter_physical_lines_fh(fh):
    """`_iter_physical_lines` over an open binary stream: the same bounded
    chunked read, so a staged blob git streams to us (320/600) is held no
    more whole than a file on disk is."""
    decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")
    lineno = 1
    pending = ""
    truncated = False

    def feed(text: str):
        nonlocal lineno, pending, truncated
        # 160/660 LN2: walk an offset through `text`. Re-slicing the rest of
        # the decoded chunk once per line copied it again for every line, a
        # cost quadratic in the lines per chunk (the 110/140 defect).
        start, size = 0, len(text)
        while start < size:
            nl = text.find("\n", start)
            end = size if nl == -1 else nl
            room = _MAX_LINE_BYTES - len(pending)
            if room > 0:
                pending += text[start:min(end, start + room)]
            if end - start > max(room, 0):
                truncated = True
            if nl == -1:
                break
            start = nl + 1
            yield lineno, pending, truncated
            lineno += 1
            pending = ""
            truncated = False

    while True:
        chunk = fh.read(_READ_CHUNK_BYTES)
        if not chunk:
            break
        yield from feed(decoder.decode(chunk))
    tail = decoder.decode(b"", final=True)
    if tail:
        yield from feed(tail)
    if pending or truncated:
        yield lineno, pending, truncated


def _content_lines_from_file(path: Path, tally: "Tally | None" = None):
    return _content_lines_from_physical(_iter_physical_lines(path), tally)


def _content_lines_from_physical(physical, tally: "Tally | None" = None):
    """Streaming equivalent of `_content_lines`: same fence-pairing state
    machine, sourced from `_iter_physical_lines` instead of a whole-file
    `text.splitlines()` list (020/380). A truncated over-long line is scanned
    only up to the cap; the truncation is counted, never silent, and travels
    with the line so the scan fails closed on it (160/370 BL1)."""
    in_fence = False
    fence_char = ""
    fence_len = 0
    if tally is not None:
        tally.files_opened += 1
    for lineno, line, truncated in physical:
        if tally is not None:
            tally.lines_read += 1
        if truncated and tally is not None:
            tally.note_line_truncated()
        stripped = line.lstrip()
        m = _FENCE.match(stripped)
        if in_fence:
            if m and m.group(1)[0] == fence_char and len(m.group(1)) >= fence_len \
                    and stripped.rstrip() == m.group(1):
                in_fence = False
            continue
        if m:
            in_fence = True
            fence_char = m.group(1)[0]
            fence_len = len(m.group(1))
            continue
        # 160/370 BL1: the truncation travels with the line, so the scan can
        # fail closed on it instead of passing a tail it never read.
        yield lineno, line, truncated


def scan_text(path: str, text: str, tally: "Tally | None" = None) -> list[Finding]:
    return _scan_numbered_lines(path, _content_lines(text), tally)


def scan_file(path: Path, rel: str, tally: "Tally | None" = None) -> list[Finding]:
    """Bounded-memory disk variant of `scan_text` (020/380): streams `path`
    in fixed-size chunks instead of reading it whole — see
    `_iter_physical_lines`. A file that VANISHES mid-walk (a race with another
    process) reports nothing from it; one that exists but cannot be read
    (permissions, an I/O error) raises, and `_main` turns that into exit 2 -
    a broken scan is not a pass (RT1, 160/730)."""
    try:
        return _scan_numbered_lines(rel, _content_lines_from_file(path, tally), tally)
    except OSError as e:
        if not report.is_vanished(e):
            raise
        return []


_RELATIVE_DETAIL = ("relative to the reader's 'now', not an absolute date — "
                    "replace with an ISO-8601 date stamped from `date -u`")


_LOCAL_DETAIL = ("this machine's date, and UTC is on another day now: a record "
                 "dates from `date -u`")


def _line_hits(line: str):
    """Yield `(kind, match, detail)` for every check's hit on one content
    line (inline code already blanked). The checks are the same on every
    line; whether a hit blocks is the caller's decision (115/090)."""
    for m in RELATIVE_TIME_RX.finditer(line):
        if _is_quoted_mention(line, m.start(), m.end()):
            continue
        yield "relative-time-word", m.group(0), _RELATIVE_DETAIL

    for m in TODAY_RX.finditer(line):
        if _is_quoted_mention(line, m.start(), m.end()):
            continue
        if not _is_date_adjacent_today(line, m.start(), m.end()):
            continue
        yield "relative-time-word", m.group(0), _RELATIVE_DETAIL

    for kind, rx, validator in NON_ISO_PATTERNS:
        for m in rx.finditer(line):
            if validator is not None:
                a, b = int(m.group(1)), int(m.group(2))
                if not validator(a, b):
                    continue
            yield "non-iso-date", m.group(0), f"not ISO-8601 ({kind}) — write YYYY-MM-DD"

    for m in ISO_DATE_RX.finditer(line):
        y, mo, d = (int(g) for g in m.groups())
        try:
            date(y, mo, d)
        except ValueError:
            yield ("invalid-iso-date", m.group(0),
                   "ISO-8601-shaped but not a real calendar date")


def local_day_off_utc(now: datetime | None = None) -> str:
    """The machine's calendar date when it differs from UTC's right now, else
    "": the one date a session working from the wall clock would write in
    place of the UTC one (320/270)."""
    now = now or datetime.now(timezone.utc)
    here = now.astimezone().date().isoformat()
    return here if here != now.astimezone(timezone.utc).date().isoformat() else ""


def _scan_numbered_lines(path: str, numbered_lines, tally: "Tally | None" = None,
                         local_day: str = "") -> list[Finding]:
    findings: list[Finding] = []
    # Line -> allowance scope. Recorded, not acted on: the finding forms first
    # so the exemption can be counted (rule b, find first and subtract second).
    allow_by_line: dict[int, str] = {}
    for item in numbered_lines:
        lineno, raw_line = item[0], item[1]
        truncated = len(item) > 2 and item[2]
        scope = parse_allow(raw_line)
        if scope is not None:
            allow_by_line[lineno] = scope
            if tally is not None:
                allowmarker.record_marker_deferment(
                    tally.marker_deferments, ALLOW_SCOPE_RX, raw_line, path, lineno)
            if (tally is not None and scope
                    and allowmarker.names_no_rule(scope, FINDING_KINDS)):
                tally.note_unknown_scope()
        # Indented code first: a line that is both code and `>`-led is code,
        # exempt whole, exactly as before (it was skipped either way).
        if _is_indented_code(raw_line):
            continue
        # 115/090: a blockquoted line is read like any other and its hits
        # REPORT, never block. Every check is the same; only the response
        # differs, so the blocking set below is untouched.
        if _is_blockquote(raw_line):
            response, where = RESPONSE_ADVISORY, WHERE_BLOCKQUOTE
        else:
            response, where = RESPONSE_BLOCK, ""
        line = _strip_inline_code(raw_line)
        for kind, match, detail in _line_hits(line):
            findings.append(Finding(path, lineno, kind, match, detail,
                                    response=response, where=where))
        if truncated:
            findings.append(Finding(
                path, lineno, OVER_LONG_KIND, f"over {_MAX_LINE_BYTES} characters",
                f"only the first {_MAX_LINE_BYTES} characters of this line were "
                "read, so the rest is unchecked — break the line, or exempt "
                "the file with a .datescanignore glob",
                response=response, where=where))
        if local_day and not _ZONE_NAMED_RX.search(line):
            findings.extend(
                Finding(path, lineno, "local-date", local_day, _LOCAL_DETAIL,
                        response=RESPONSE_ADVISORY, where=WHERE_STAGED)
                for m in ISO_DATE_RX.finditer(line) if m.group(0) == local_day)
    # SUBTRACT SECOND, scoped by finding kind so a marker written for a
    # relative-time word does not also exempt a non-ISO date on the line.
    kept: list[Finding] = []
    for f in findings:
        scope = allow_by_line.get(f.line)
        if scope is not None and scope in ("", f.kind):
            if tally is not None:
                tally.note_marker(f.kind)
            continue
        kept.append(f)
    return kept


IgnoreFileError = allowmarker.IgnoreFileError


IGNORE_FILE = ".datescanignore"


def load_ignore_globs(root: Path) -> list[str]:
    """Globs from `.datescanignore`, each of which MUST carry a stated reason.
    Single-sourced (115/080 part 2) in `tools/allowmarker.py`; this
    scanner supplies only its own ignore-file name."""
    return allowmarker.load_ignore_globs(root, IGNORE_FILE)


def _ignored(rel: str, globs: list[str]) -> bool:
    return allowmarker.ignored(rel, globs)


def _rel(p: Path, root: Path) -> str:
    try:
        return str(p.resolve().relative_to(root.resolve()))
    except ValueError:
        return str(p)


def _walk_files(base: Path):
    """Every regular file under `base`, streamed one at a time. Single-sourced
    (115/080 part 1) in `tools/filewalk.py` — see that module's docstring
    for the mechanism and the 020/160 (E9) linked-worktree skip.
    `SKIP_DIR_NAMES` is this scanner's own per-guard parameter, passed in
    rather than shared."""
    return filewalk.walk_files(base, SKIP_DIR_NAMES)


def iter_markdown(paths: list[Path], root: Path, globs: list[str],
                  tally: "Tally | None" = None):
    for base in paths:
        candidates = [base] if base.is_file() else _walk_files(base)
        for p in candidates:
            if p.suffix.lower() not in MARKDOWN_SUFFIXES:
                continue
            if _ignored(_rel(p, root), globs):
                if tally is not None:
                    tally.files_by_glob += 1
                continue
            yield p


def scan_paths(paths: list[Path], root: Path,
               tally: "Tally | None" = None) -> list[Finding]:
    globs = load_ignore_globs(root)
    findings: list[Finding] = []
    for md in iter_markdown(paths, root, globs, tally):
        findings.extend(scan_file(md, _rel(md, root), tally))
    return findings


def scan_staged(added: dict[str, set[int]], root: Path,
                tally: "Tally | None" = None) -> list[Finding]:
    """The hook plane (320/600): what this commit is about to make true.

    `added` is path -> the line numbers the staged diff adds
    (`report.staged_added_by_path`). Each staged Markdown file is read from the
    INDEX, whole, so the fence state is right, and only findings on an ADDED
    line are kept: a defect already in the file is the whole-tree plane's
    (CI's), and an unstaged edit on disk is nobody's business here."""
    globs = load_ignore_globs(root)
    local_day = local_day_off_utc()
    findings: list[Finding] = []
    if tally is not None:
        tally.staged_candidates = 0
    for rel in sorted(added):
        if Path(rel).suffix.lower() not in MARKDOWN_SUFFIXES:
            continue
        if any(part in SKIP_DIR_NAMES for part in Path(rel).parts[:-1]):
            continue
        if tally is not None:
            tally.staged_candidates += 1
        if _ignored(rel, globs):
            if tally is not None:
                tally.files_by_glob += 1
            continue
        with report.staged_blob(rel) as fh:
            numbered = _content_lines_from_physical(
                _iter_physical_lines_fh(fh), tally)
            found = _scan_numbered_lines(rel, numbered, tally, local_day)
        findings.extend(f for f in found if f.line in added[rel])
    return findings


def advisory_count_line(n: int) -> str:
    """The one line that always says how many findings this run reported
    without blocking (115/090). ALWAYS printed, zero included, for the reason
    `secretscan.advisory_count_line` gives: a line printed only when non-zero
    makes "no line" mean both "nothing found" and "the wording drifted", and
    `tools/floor.py` reads this line for its board."""
    return report.advisory_count_line("datescan", n)   # one home (DQ9)


def render_advisory(advisory: list[Finding]) -> list[str]:
    """The report-only block (115/090). It shares no wording with the blocking
    block (not the ✗, not the remediation paragraph), so a reader can tell at
    a glance which list stopped the commit."""
    if not advisory:
        return []
    lines = ["",
             "🟡 REPORT-ONLY FINDINGS — none of these blocked anything.",
             "   A blockquoted (>) line never blocks: it may be a quoted "
             "source's own words.",
             "   It is also the house's callout style, so its dates are "
             "still read and shown here."]
    if any(f.kind == "local-date" for f in advisory):
        lines.append("   [local-date]: right for a deadline, or a day named in "
                     "local time (say so on")
        lines.append("   the line, e.g. NZDT); wrong for the day a record was "
                     "written.")
    for f in sorted(advisory, key=lambda x: (x.path, x.line)):
        lines.append(report.with_id(
            f"     {f.path}:{f.line}  [advisory/{f.where}] [{f.kind}] "
            f"{f.match!r} → {f.detail}", "datescan", f.kind))
    lines.append("   Your own callout: fix it like any dating slip. A quoted "
                 "source's words:")
    lines.append(f"   leave them, or exempt the line with "
                 f"'<!-- {ALLOW_MARKER}:<kind>: <reason> -->'.")
    return lines


def render_human(findings: list[Finding], tally: "Tally | None" = None) -> str:
    # 115/090: `findings` may carry report-only findings (blockquoted lines);
    # they are listed in their own block and never counted as blocking.
    advisory = [f for f in findings if not f.blocks]
    findings = [f for f in findings if f.blocks]
    tail = [advisory_count_line(len(advisory)), *render_advisory(advisory)]
    if not findings:
        out = [report.pass_head(
            "datescan", "no relative-time words or non-ISO dates found.",
            tally.accepted_parts() if tally is not None else [])]
        if tally is not None:
            out.append(tally.summary())
            out.append(tally.deferment_report())
            out.append(tally.coverage())
        return "\n".join(out + tail)
    lines = [report.findings_head("datescan", len(findings))]
    for f in sorted(findings, key=lambda x: (x.path, x.line)):
        lines.append(report.with_id(
            f"  {f.path}:{f.line}  [{f.kind}] {f.match!r} → {f.detail}",
            "datescan", f.kind))
    lines.append("\n  A real dating slip: fix the word/date (stamp from `date -u`, ISO-8601).")
    lines.append(f"  A deliberate exemption: append '<!-- {ALLOW_MARKER}: <reason> -->'")
    lines.append("  to the line, or add a path glob to .datescanignore.")
    if tally is not None:
        # 115/130: the findings path says what it covered too.
        lines.append(tally.deferment_report())
        lines.append(tally.coverage())
    return "\n".join(lines + tail)


def _main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="datescan",
        description="Check docs/** for relative-time words and non-ISO-8601 dates "
                    "(absolute-UTC dating discipline).")
    ap.add_argument("paths", nargs="*",
                    help="files/dirs to scan (default: <root>/docs if present, "
                         "else the whole root)")
    ap.add_argument("--root", default=".",
                    help="repo root for .datescanignore and relative paths")
    ap.add_argument("--warn", action="store_true",
                    help="report findings but always exit 0 (report-only "
                         "mode, for re-baselining or a warn-first rollout; "
                         "the floor registry runs it without this by default)")
    ap.add_argument("--staged", action="store_true",
                    help="the hook plane: read the STAGED (index) copy of each "
                         "Markdown file and report only on the lines the "
                         "commit adds; paths then scope the staged set and "
                         "are repo-relative (default: every staged Markdown "
                         "file; run from the repo root, as a hook does)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--selftest", action="store_true",
                    help="run built-in checks and exit")
    args = ap.parse_args(argv)

    if args.selftest:
        return report.quiet_selftest("datescan", _selftest)

    root = Path(args.root).resolve()
    rc = report.refuse_missing_root("datescan", root, args.root)
    if rc is not None:
        return rc

    tally = Tally()
    if args.staged:
        rc = report.refuse_other_repo("datescan", root)
        if rc is not None:
            return rc
        try:
            added = report.staged_added_by_path()
        except report.STAGED_DIFF_FAILURES as e:
            return report.git_diff_failed("datescan", e)
        # Repo-relative scope, normalised and refused the way the other staged
        # guards do (`report.scope_staged`, roadmap 115/360): an absolute or
        # escaping path would match nothing and a scan of nothing exits 0.
        rc, added = report.scope_staged("datescan", added, args.paths, "docs/")
        if rc is not None:
            return rc
        try:
            findings = scan_staged(added, root, tally)
        except report.STAGED_DIFF_FAILURES as e:
            return report.git_diff_failed("datescan", e)
        except OSError as e:
            return report.cannot_read("datescan", e)
    else:
        if args.paths:
            # A RELATIVE target resolves against --root, never the caller's cwd:
            # mixing the two reads one repo's file under another repo's rules,
            # and neither half of the output says so (roadmap 010/110).
            targets = report.resolve_targets(root, args.paths)
        else:
            docs = root / "docs"
            targets = [docs] if docs.is_dir() else [root]

        rc = report.refuse_escaping_targets("datescan", root, args.paths)
        if rc is not None:
            return rc
        rc = report.refuse_missing_paths("datescan", targets)
        if rc is not None:
            return rc
        try:
            findings = scan_paths(targets, root, tally)
        except OSError as e:
            return report.cannot_read("datescan", e)

    # 115/090: report-only findings (blockquoted lines) are kept out of
    # `blocking`, which alone feeds the exit code.
    blocking = [f for f in findings if f.blocks]
    advisory = [f for f in findings if not f.blocks]
    tally.deferments = allowmarker.read_ignore_deferments(root, IGNORE_FILE)
    if args.json:
        print(json.dumps({
            # `clean` and `findings` keep their meaning: BLOCKING findings
            # only, which before 115/090 was every finding. Report-only ones
            # are under `advisory`, so a consumer that gated on `clean` gates
            # on exactly what it did.
            "clean": not blocking,
            "blocked": bool(blocking) and not args.warn,
            # 020/040: beside `clean`, which keeps its meaning. Under --warn a
            # live finding is `blocked` here though the exit stays 0.
            **report.verdict_fields(len(blocking), tally.accepted_parts()),
            "counts": {"blocking": len(blocking), "advisory": len(advisory)},
            "warn": args.warn,
            "findings": report.finding_dicts("datescan", blocking,
                                             lambda f: f.kind),
            "advisory": {
                "findings": report.finding_dicts("datescan", advisory,
                                                 lambda f: f.kind),
            },
            "suppressed": {
                "by_allow_marker": tally.marker_total,
                "by_allow_marker_rule": tally.by_marker,
                "markers_naming_no_rule": tally.unknown_scope_markers,
                "files_by_ignore_glob": tally.files_by_glob,
            },
            # 160/370 BL1: what the prose tally shows, for a machine reader.
            "lines_truncated": tally.lines_truncated,
            "deferments": allowmarker.deferments_dict(
                tally.deferments + tally.marker_deferments),
            "coverage": report.coverage_dict(
                tally.files_opened, tally.lines_read,
                in_scope=not report.nothing_staged(tally.staged_candidates)),
        }, indent=2))
    else:
        print(render_human(findings, tally))
        if blocking and args.warn:
            print(report.WARN_NOTICE)

    return report.exit_code(len(blocking), warn=args.warn)


def _selftest() -> int:
    """Minimal smoke test so `datescan --selftest` proves the engine on any
    box, even where the unittest file isn't shipped."""
    import shutil
    import tempfile

    tmp = Path(tempfile.mkdtemp(prefix="datescan-self-"))
    (tmp / "docs").mkdir()
    (tmp / "docs" / "note.md").write_text(
        "# Note\n\n"
        "Landed today after the change last week.\n"                     # DSR3: bare "today" (no cue) exempt; "last week" flagged
        "Stamped 2026-07-23 correctly.\n"                                 # clean ISO
        "Filed on 23/07/2026 by hand.\n"                                  # non-iso slash-date
        "Filed on 23-07-2026 by hand too.\n"                              # DSR5: non-iso dash-date
        "Session 23/26/27 is not a date.\n"                               # DSR2: implausible numeral triple, exempt
        "Filed on July 23, 2026 by hand.\n"                               # non-iso month-day-year
        "Bogus date 2026-13-40 here.\n"                                   # invalid iso
        "The rule bans relative-time words like \"today\" and \"yesterday\".\n"  # quoted mentions, exempt
        "Banned phrases include \"new this year\" in the doc's own list.\n"  # DSR4: multi-word quoted mention, exempt
        "`tomorrow` is just an example in code.\n"                        # code span, exempt
        "> quoted external text says it happened yesterday.\n"           # blockquote: reports, never blocks
        "```\nshipped tomorrow in this fenced block\n```\n"               # fenced, exempt
        "    shipped tomorrow in this indented code block\n"              # DSR6: indented code, exempt
        "reduced scope by 3/4 of the work.\n"                             # fraction, not a date
        "Stamped today, all fields correct.\n"                            # DSR3: date-adjacent "today", flagged
        "allowed today  <!-- datescan:allow: selftest fixture -->\n"     # allow marker (with reason), exempt
    )
    found = scan_paths([tmp / "docs"], tmp)
    findings = [f for f in found if f.blocks]
    kinds = sorted((f.kind, f.match.lower()) for f in findings)
    expected = sorted([
        ("relative-time-word", "last week"),
        ("relative-time-word", "today"),
        ("non-iso-date", "23/07/2026"),
        ("non-iso-date", "23-07-2026"),
        ("non-iso-date", "july 23, 2026"),
        ("invalid-iso-date", "2026-13-40"),
    ])
    ok = kinds == expected
    if not ok:
        print(f"FAIL: got {kinds}, expected {expected}")
    # 115/090: the blockquoted line reports, and only it.
    advisory = sorted((f.kind, f.match.lower(), f.where)
                      for f in found if not f.blocks)
    if advisory != [("relative-time-word", "yesterday", WHERE_BLOCKQUOTE)]:
        print(f"FAIL: report-only findings {advisory}")
        ok = False

    # main() plumbing: --warn always exits 0 even with findings; without it,
    # findings exit 1 and a clean scan exits 0.
    if main(["--warn", "--root", str(tmp), str(tmp / "docs")]) != 0:
        print("FAIL: --warn should always exit 0")
        ok = False
    if main(["--root", str(tmp), str(tmp / "docs")]) != 1:
        print("FAIL: findings without --warn should exit 1")
        ok = False
    clean = tmp / "clean"
    clean.mkdir()
    (clean / "ok.md").write_text("# OK\n\nStamped 2026-07-23, nothing relative here.\n")
    if main(["--root", str(tmp), str(clean)]) != 0:
        print("FAIL: a clean scan should exit 0")
        ok = False

    print("selftest OK" if ok else "selftest FAILED")
    shutil.rmtree(tmp, ignore_errors=True)
    return 0 if ok else 1



def main(argv: list[str] | None = None) -> int:
    """Exit 2 on an ignore file that grants an exemption with no reason.

    A broken scan is not a pass (the house exit-code contract), and an
    unexplained exemption makes the scan's own scope untrustworthy."""
    return report.guarded_main("datescan", _main, argv, (IgnoreFileError,))

if __name__ == "__main__":
    sys.exit(main())
