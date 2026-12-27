#!/usr/bin/env python3
"""wrapscan — the mechanical check for line-wrap / column hygiene in prose docs.

The rule (2026-07-22 invariant-candidates review, seam S1): Markdown prose
under `docs/**` (and templates) wraps at the house width (~80 cols; ambient
tolerance 81-85). A prose line *materially* over that reds — concretely,
anything at or beyond 86 columns.

GATE SCOPE — the DOCTRINE SURFACE, not all of `docs/**` (WS1, 2026-07-23 S1
cold review; Mike's ruling: option A). The recurring defect this tool targets
— ordinary prose drifting past the house width — lives in `docs/method/`,
`docs/build/`, and `docs/decisions/` bodies; there the corpus is genuinely
near-clean and a finding is real signal. Scanning all of `docs/**` instead
buries that signal under the record/log/review stores' *deliberate*
one-line-per-entry format (`docs/sessions/` and the session index it replaced,
`docs/reviews/`, `docs/decisions/README.md`'s index, harvested
`*-DONE.md`/`*-ARCHIVE.md`) — hundreds of long-by-design grep-able lines that
are not this repo's own wrapped prose, at roughly 6:1 noise to signal on the
un-scoped baseline. So: `ci.yml` invokes this tool against the three doctrine
dirs explicitly, and `.wrapscanignore` (see below) is the belt-and-braces net
for any OTHER invocation — a default `docs/**` scan, a local run with no path
args — so it too stays quiet on the record-format class rather than
reformatting it (rewrapping a deliberate one-line-per-entry format fights the
format and would recur every session; see the review's own 🎯 disposition).

This is not a taste preference being mechanised for its own sake: the corpus
already paid for it three cycles running. `SL7` (2026-07-21-2158) shipped an
over-wide line; the fix that closed it, `AC1` (2026-07-22-0244), re-shipped
the same class at 122 columns; `IR3` (2026-07-22-0257) called it "the third
shipping of the wrap class in three cycles". Nothing mechanical caught any of
the three — a human reviewer kept re-making a judgement a column count makes
trivially. This scanner is that column count.

WIRING (verified 2026-10-05): ENFORCED. The floor registry (`tools/floor.py`) runs this
scanner blocking on both planes — the pre-commit hook and CI — and
`floor.py --list` prints it `enforced`. It shipped first-of-kind and
advisory-only (CI in `--warn` mode, never the hook, until reviewed), matching
datescan's rollout discipline; Mike's ruling flipped it to blocking in CI in
4f1c10c (2026-07-23), once the doctrine-surface scope scanned clean, and the
registry (40c7a22, 2026-07-25) then put it on the hook plane too. On the hook
plane it runs `--staged` (320/600): the INDEX copy of each staged Markdown
file, scanned whole for fence context, findings kept only on the lines the
commit adds; CI keeps the whole-tree read. `--warn`
remains a report-only mode for re-baselining; the registry's `advisory` form
uses it.

THE CHECK — one measurement, six exemptions:

  * COLUMN COUNT. A line's length is its Python character count (`len(line)`
    after `str.splitlines()`, so no trailing newline is counted). This is
    honest for ASCII, which is effectively all of this repo's prose, but it is
    NOT a real *display*-width measurement: a wide (CJK) or combining-mark
    character counts as one column here same as a narrow one, so a line
    padded with wide characters could under-count its true rendered width.
    Stated, not hidden — ASCII-only prose is the house's actual convention
    (CONVENTIONS.md), so the gap is not expected to bite in practice.

  * THE LIMIT is `LINE_LIMIT` below — a named, documented, easily-tuned
    constant, not a magic number buried in a comparison. A line of length
    <= LINE_LIMIT is clean; a line of length > LINE_LIMIT (i.e. >= 86 at the
    shipped default of 85) is a finding, unless an exemption below applies.

EXEMPTIONS — deliberately named and scoped, because under-exempting here is
noise (a scanner nobody trusts trains itself off), and over-exempting is a
silent miss (a genuinely-wrappable line sails through). Documented honestly,
not rounded to "handled":

  * FENCED CODE (and one-line indented code). A fenced (``` ``` or ~~~ ~~~)
    code block is skipped whole — quoted/pasted text (a log, a diff, a
    terminal transcript) is not this repo's own prose wrapping, matching
    datescan/linkscan's `_content_lines`. A line indented 4+ columns is
    treated as an *indented* code block line and exempt too — CommonMark's
    own indented-code-block rule, applied per-line rather than block-aware.
    Honest limit: this is blunt. It also exempts an indented list-item
    continuation line (genuine wrappable prose sitting at 4+ columns under a
    list marker) — a false negative, accepted because a false *positive*
    inside real fenced/quoted code is the worse failure mode for a
    first-of-kind scanner (it shipped advisory-only; now enforced).

  * TABLE ROWS. A line is treated as a Markdown table row (a cell delimiter)
    and exempt whole-line only when it carries a STRUCTURAL pipe signal: it
    starts or ends with `|` (stripped of surrounding whitespace), or it
    contains two or more `|` characters. WS2 (2026-07-23 S1 cold review): a
    bare single-pipe check exempted any line with one inline pipe anywhere —
    a fail-open hole (a long prose line with one shell pipe, `A|B`, or a
    regex would silently pass at any length). Requiring a structural signal
    closes that: a genuine table row always has a leading/trailing `|` or at
    least one interior cell separator (two-plus pipes), while a single
    mid-sentence pipe in prose does not. Honest limit: a contrived prose line
    with two literal pipes (rare) would still be exempted; accepted as a
    cheap, precise-enough heuristic for the actual corpus.

  * HEADINGS. An ATX heading (`#` through `######` at the start of the line,
    after leading whitespace, followed by a space) is exempt — a heading is
    a label, not wrapped prose, and it is rarely the thing that overflows.

  * REFERENCE-STYLE LINK DEFINITIONS. A line matching `[id]: <url>` (the
    CommonMark reference-link-definition shape) is exempt — it is
    functionally a URL line, the same "unbreakable" reasoning as the
    single-token exemption below, just anchored at the line's own shape
    rather than inferred from where the overflow starts.

  * SINGLE UNBREAKABLE-TOKEN OVERFLOW. A line whose overflow is one long
    token that cannot be wrapped (a URL, a file path, a long identifier) is
    exempt. Heuristic: find the rightmost whitespace character at or before
    column `LINE_LIMIT`; the substring from just after it to end-of-line is
    the "tail". If that tail itself contains no whitespace, the entire
    overflow is one unbreakable token, and the line is exempt; if the tail
    contains whitespace, there was still a legal wrap point inside the
    overflow, so it is real over-wrapped prose and stays a finding. Honest
    limit, stated plainly per the task's own framing: this heuristic WILL let
    through a line that is genuinely over-wrapped prose *ending* in one long
    word — e.g. "this sentence runs on and on until it reaches
    averylongunbrokenidentifierthatpadsthelinepastlimit" reads as exempt even
    though the sentence itself could have wrapped earlier. That is the
    accepted trade-off: catching it would require reasoning about where the
    line *could* have broken, not just where it overflowed, which this
    line-local scanner does not attempt.

  * SIBLING-SCANNER ALLOW-MARKER PADDING. A line whose only reason for
    overflow is a trailing `<!-- <name>scan:allow: <reason> -->` marker
    belonging to ANY scanner in this repo (not just wrapscan's own) is
    exempt. WS4 (2026-07-23 S1 cold review): the marker contract (shared by
    every sibling scanner) requires the reason stay on the *same* line as
    the flagged content, so it can't itself be wrapped — a short, legitimate
    line can read long purely because a mandatory marker pads it (e.g.
    SIGNING.md:120, flagged at 149 cols solely by a trailing
    `leakscan:allow` marker; the prose before it is 62 columns). Heuristic:
    strip a trailing `<!-- <name>scan:allow: ... -->` (optionally followed
    by trailing whitespace) from the end of the line; if what remains is
    <= LINE_LIMIT, the marker alone caused the overflow and the line is
    exempt. Honest limit: this only recognises the house's own
    `<name>scan:allow:` marker shape — a differently-shaped trailing
    annotation is not covered — and only when the marker is the *sole*
    cause; a line that would already overflow without it still flags.

STATED RESIDUAL, HONESTLY (do not round this to "solved"):

  * Column count is a character count, not a display-width measurement (see
    above) — a Unicode-width caveat, not a bug, for an ASCII-prose house.
  * The indented-code exemption is per-line and block-unaware (see above) —
    it will also exempt some genuinely-wrappable indented prose.
  * The table-row exemption (WS2-tightened) requires a structural pipe
    signal (leading/trailing `|`, or two-plus pipes) — not a real table
    parser — it will still exempt a contrived prose line carrying two
    literal pipes (see above).
  * Setext headings (`===`/`---` underlines) are not specially exempted —
    the underline itself is short and never overflows, and the heading text
    line above it is ordinary prose subject to the same limit as any other
    line, which is the correct outcome.
  * UNCLOSED FENCE SWALLOWS THE TAIL (WS3, 2026-07-23 S1 cold review,
    ACCEPTED as a gate-time residual, not fixed). `_content_lines` pairs a
    closing fence by matching character + length, same as datescan's and
    linkscan's identical logic; a fence opened but never closed reads as
    "still inside a fenced block" for the rest of the *file* — every line
    after it, including genuine over-wrapped prose the author never meant as
    code, is silently skipped (proven by `test_malformed_unclosed_fence`,
    which asserts this on purpose). Judgement call: left as-is rather than
    reprocessing the tail, because the alternative — deciding a fence
    "doesn't count" once EOF is reached without it closing — would let a
    genuinely long *pasted* code block (a truncated log/transcript with no
    closing fence, plausible in a review or session note) get scanned as
    prose and flagged, which is the worse failure mode this tool has
    consistently chosen to avoid (see the fenced-code exemption above).
    Blast radius is bounded to the one malformed file, and the doctrine
    surface this tool now gates against is small and human-reviewed, so an
    unclosed fence is expected to be caught by inspection long before it
    hides a real over-wrap. Not solved — a scanner run over a file with a
    stray unclosed fence must not be read as "the rest of that file is
    clean."
  * DOTTED UNITTEST INVOCATION FAILS (WS5, Low, note only, no fix here).
    `python3 -m unittest tools.test_wrapscan` raises `ModuleNotFoundError` —
    only `python3 -m unittest discover -s tools` or `cd tools && python3 -m
    unittest test_wrapscan` work, because the test file imports `wrapscan`
    as a top-level module, not `tools.wrapscan`. Sibling-consistent wart:
    every scanner's test file in this repo has the identical wart (matches
    datescan's DSR7) — fixing it here alone would make wrapscan the odd one
    out, so it is left exactly as consistent as its siblings.
  * Only `docs/**` Markdown is scanned by default (prose lives there); code
    comments, commit messages, and non-Markdown prose are out of scope,
    matching every sibling scanner's default. The CI gate narrows this
    further to the doctrine surface only (see GATE SCOPE, above) —
    `docs/**` remains the *tool's* default fallback for an unscoped run, not
    what the gate itself scans.

Exit codes (fail-safe — anything but a clean scan is non-zero, UNLESS --warn):
  0  clean; or --warn was given (report-only mode — never blocks)
  1  findings, and --warn was NOT given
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
from dataclasses import dataclass, field, asdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import filewalk  # noqa: E402
import allowmarker  # noqa: E402
import report  # noqa: E402

# A line carrying this marker is intentionally exempt from every check on
# that line. Keep the reason on the same line so the exemption is
# self-documenting and greppable, same contract as the sibling scanners.
ALLOW_MARKER = "wrapscan:allow"

# "refuse": there is no sub-kind to name, so a scoped spelling is a mistake and
# not a reason (115/230 item 2).
ALLOW_RX = allowmarker.marker_rx(ALLOW_MARKER, scope="refuse")


def parse_allow(line: str) -> bool:
    """True if the line carries a REASONED allow-marker.

    wrapscan has exactly one rule (a line is over width or it is not), so the
    line IS the narrowest allowance available — there is no sub-rule to scope
    to, and inventing one would be ceremony, not narrowness
    (`method/GUARDS.md`, rule a). A marker with no reason does not exempt
    (rule c)."""
    return allowmarker.present(ALLOW_RX, line)


@dataclass
class Tally:
    """What the scan removed AFTER finding it — rule (b) of `method/GUARDS.md`."""
    by_marker: int = 0
    files_by_glob: int = 0
    # 020/380 — a physical line longer than `_MAX_LINE_BYTES` is scanned only
    # up to that cap (see `_iter_physical_lines`); counted so the truncation
    # is REPORTED rather than silent.
    lines_truncated: int = 0
    # 115/130 - coverage: Markdown files opened and physical lines read, so a
    # run over nothing cannot print the same clean result as a run over docs.
    files_opened: int = 0
    lines_read: int = 0
    # Staged Markdown files before the ignore file, on the hook plane only
    # (`report.nothing_staged`); None on the tree plane.
    staged_candidates: "int | None" = None
    # 110/060 - the `review-by` dates `.wrapscanignore`'s globs declare, read
    # by the shared `allowmarker.read_ignore_deferments`. wrapscan is the
    # first adopter; a lapsed or unreadable date WARNS and never blocks.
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
        """`  deferments: N deferment(s) with review-by · M lapsed · K
        malformed`, then one 🟡 line per lapsed or unreadable date."""
        return allowmarker.deferment_report(
            IGNORE_FILE, self.deferments + self.marker_deferments)

    @property
    def marker_total(self) -> int:
        return self.by_marker

    def accepted_parts(self) -> list[tuple[int, str]]:
        """What the scan met and then excused by a mechanism the repo wrote
        down (020/040): allow-markers and `.wrapscanignore` globs. Not the
        over-long lines scanned truncated (a coverage gap, on its own count)."""
        return report.marker_glob_parts(self.by_marker, self.files_by_glob,
                                        IGNORE_FILE)

    def note_line_truncated(self) -> None:
        self.lines_truncated += 1

    def summary(self) -> str:
        """One stable line, known zeros printed, so two runs compare."""
        return report.suppressed_line(
            [f"{self.by_marker} by allow-marker",
             f"{self.files_by_glob} file(s) by .wrapscanignore",
             f"{self.lines_truncated} over-long line(s) scanned truncated"])


# Only these extensions are scanned — dated/doc prose is Markdown, not code
# or config. Matches datescan's/linkscan's MARKDOWN_SUFFIXES.
MARKDOWN_SUFFIXES = {".md", ".markdown"}

# Paths never worth walking. Hardcode-skip ONLY names that are never
# human-authored prose — VCS, dependency, and tool-cache dirs (matches the
# sibling scanners).
SKIP_DIR_NAMES = {".git", "node_modules", "__pycache__", ".venv", "venv",
                  ".mypy_cache", ".ruff_cache", ".pytest_cache",
                  ".idea", ".vscode"}

# THE LIMIT — named and documented per the S1 rule's own instruction ("make
# the limit a named, documented constant so it's easy to tune"). House width
# is ~80 columns with an ambient tolerance of 81-85; a line of length
# LINE_LIMIT (85) or less is acceptable, a line strictly over it (>= 86) is a
# finding, subject to the exemptions above.
LINE_LIMIT = 85

# Indented-code threshold, CommonMark's own indented-code-block rule (4
# columns), applied per-line (see the header's honest limit on this).
INDENTED_CODE_COLUMNS = 4

_FENCE = re.compile(r"^(`{3,}|~{3,})")
_ATX_HEADING = re.compile(r"^#{1,6}(?:\s|$)")
_REF_LINK_DEF = re.compile(r"^\[[^\]]+\]:\s*\S")

# WS4 — any sibling scanner's allow marker, not just wrapscan's own. Matches
# the shared house shape `<!-- <name>scan:allow: <reason> -->`, anchored at
# end-of-line (trailing whitespace allowed after the closing `-->`) because
# the exemption only applies when the marker is what's *padding the tail*,
# not merely present somewhere mid-line.
_SIBLING_ALLOW_MARKER = re.compile(r"<!--\s*\w+scan:allow:.*-->\s*$")


@dataclass
class Finding:
    path: str    # the flagged Markdown file (repo-relative)
    line: int
    length: int  # the line's character count
    excerpt: str  # the line, for context (kept short in rendering)
    detail: str  # human hint at the fix


def _content_lines(text: str):
    """Yield (lineno, line) for lines outside fenced code blocks — quoted
    external text (a pasted log, a terminal transcript) is not this repo's
    own prose wrapping. Fence pairing matches datescan's/linkscan's
    _content_lines exactly: a fence closes only on a run of the same
    character at least as long as the opener, with no trailing info string.
    """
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


def _leading_columns(line: str) -> int:
    """Count leading-whitespace columns, expanding tabs to the next 4-column
    stop (matches INDENTED_CODE_COLUMNS; simple and stated, not a full
    CommonMark tab-expansion implementation)."""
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


def _is_table_row(line: str) -> bool:
    """WS2-tightened: require a STRUCTURAL pipe signal, not a bare
    single-pipe presence check — a lone inline `|` in ordinary prose (a
    shell pipeline, `A|B`, a regex) must not exempt a long line. A genuine
    table row starts or ends with `|` (once surrounding whitespace is
    stripped), or has two or more cell-delimiting pipes; either is
    structural, one bare mid-line pipe is not."""
    stripped = line.strip()
    if not stripped:
        return False
    if stripped.startswith("|") or stripped.endswith("|"):
        return True
    return stripped.count("|") >= 2


def _is_heading(line: str) -> bool:
    return bool(_ATX_HEADING.match(line.lstrip()))


def _is_ref_link_definition(line: str) -> bool:
    return bool(_REF_LINK_DEF.match(line.strip()))


def _is_single_unbreakable_token_overflow(line: str, limit: int) -> bool:
    """True if the entire overflow past `limit` columns is one whitespace-
    free token with no legal earlier wrap point inside the overflow — see
    the module header for the heuristic's stated, honest limits."""
    if len(line) <= limit:
        return False
    head = line[:limit]
    last_ws = max(head.rfind(" "), head.rfind("\t"))
    tail = line[last_ws + 1:] if last_ws != -1 else line
    return not any(ch in (" ", "\t") for ch in tail)


def _is_marker_padding_overflow(line: str, limit: int) -> bool:
    """WS4: True if the line's overflow past `limit` is caused SOLELY by a
    trailing sibling-scanner allow marker (`<!-- <name>scan:allow: ... -->`)
    — see the module header for the full reasoning and its stated limit."""
    if len(line) <= limit:
        return False
    m = _SIBLING_ALLOW_MARKER.search(line)
    if not m:
        return False
    return len(line[:m.start()].rstrip()) <= limit


def _is_exempt(line: str, limit: int = LINE_LIMIT) -> bool:
    return (_is_indented_code(line) or _is_table_row(line)
            or _is_heading(line) or _is_ref_link_definition(line)
            or _is_marker_padding_overflow(line, limit))


# Streaming-read tuning (020/380, reusing 020/370's secretscan shape — see
# `tools/secretscan.py`'s `_iter_numbered_lines`, duplicated rather than
# imported because each guard's reader differs; 160/730 RT5). `_MAX_LINE_BYTES` is
# two-plus orders of magnitude past `LINE_LIMIT` (85) — real content is never
# truncated; it exists to bound the pathological case (one absurd multi-MB
# "line") to a fixed, cheap constant instead of letting it scale with the
# file. A truncated line is a finding (160/370 BL1): its tail-dependent
# exemptions (the single-unbreakable-token check, the marker-padding check)
# were judged on the retained PREFIX and passed an 8,300-character token
# followed by prose, so they no longer apply to it; the exemptions its start
# decides (code, table row, heading, link definition) still do. RESIDUAL: the
# reported column count is the cap, not the true length, and says so.
_READ_CHUNK_BYTES = 1 * 1024 * 1024
_MAX_LINE_BYTES = 8 * 1024


def _iter_physical_lines(path: Path):
    """Yield `(lineno, text, truncated)` for every physical line in `path`,
    reading and decoding it in fixed-size chunks so peak memory for ONE file
    is bounded by `_MAX_LINE_BYTES` (plus one read chunk in flight) —
    independent of the file's total size or its longest line. Replaces the
    old `read_text()` whole-file string → `text.splitlines()` whole-file
    list, which held the file's content twice over at once (measured while
    building this fix: ~93 MB of growth for a 23 MB larger many-line file,
    ~48 MB for a 23 MB larger single-line file)."""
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


def scan_text(path: str, text: str, limit: int = LINE_LIMIT,
              tally: "Tally | None" = None) -> list[Finding]:
    return _scan_numbered_lines(path, _content_lines(text), limit, tally)


def scan_file(path: Path, rel: str, limit: int = LINE_LIMIT,
             tally: "Tally | None" = None) -> list[Finding]:
    """Bounded-memory disk variant of `scan_text` (020/380): streams `path`
    in fixed-size chunks instead of reading it whole — see
    `_iter_physical_lines`. A file that VANISHES mid-walk (a race with another
    process) reports nothing from it; one that exists but cannot be read
    (permissions, an I/O error) raises, and `_main` turns that into exit 2 -
    a broken scan is not a pass (RT1, 160/730)."""
    try:
        return _scan_numbered_lines(rel, _content_lines_from_file(path, tally),
                                    limit, tally)
    except OSError as e:
        if not report.is_vanished(e):
            raise
        return []


def _scan_numbered_lines(path: str, numbered_lines, limit: int = LINE_LIMIT,
                         tally: "Tally | None" = None) -> list[Finding]:
    findings: list[Finding] = []
    for item in numbered_lines:
        lineno, line = item[0], item[1]
        truncated = len(item) > 2 and item[2]
        allowed = parse_allow(line)
        if allowed and tally is not None:
            allowmarker.record_marker_deferment(
                tally.marker_deferments, ALLOW_RX, line, path, lineno)
        length = len(line)
        if length <= limit:
            continue
        # FIND FIRST, SUBTRACT SECOND (rule b): the over-width line is
        # measured before the allowance is consulted, so the exemption is
        # counted instead of disappearing at the top of the loop.
        if allowed:
            if tally is not None:
                tally.by_marker += 1
            continue
        if truncated:
            # 160/370 BL1: a line past the read cap is over the limit by
            # definition. Only the exemptions its start decides still apply;
            # the unbreakable-token and marker-padding ones read the tail,
            # which was never read, and on the prefix alone they passed an
            # 8,300-character token followed by prose.
            if (_is_indented_code(line) or _is_table_row(line)
                    or _is_heading(line) or _is_ref_link_definition(line)):
                continue
            findings.append(Finding(
                path, lineno, length, line[:97] + "...",
                f"more than {_MAX_LINE_BYTES} columns (only that much was read), "
                f"over the {limit}-column house limit — wrap it"))
            continue
        if _is_exempt(line, limit):
            continue
        if _is_single_unbreakable_token_overflow(line, limit):
            continue
        excerpt = line if len(line) <= 100 else line[:97] + "..."
        findings.append(Finding(
            path, lineno, length, excerpt,
            f"{length} columns, over the {limit}-column house limit — wrap it"))
    return findings


IgnoreFileError = allowmarker.IgnoreFileError


IGNORE_FILE = ".wrapscanignore"


def load_ignore_globs(root: Path, tally: "Tally | None" = None) -> list[str]:
    """Globs from `.wrapscanignore`, each of which MUST carry a stated reason.
    Single-sourced (115/080 part 2) in `tools/allowmarker.py`; this
    scanner supplies only its own ignore-file name. With a `tally`, the
    globs' `review-by` dates are read into it too (110/060), after the
    reasons are checked, so an unreasoned glob still refuses first."""
    globs = allowmarker.load_ignore_globs(root, IGNORE_FILE)
    if tally is not None:
        tally.deferments = allowmarker.read_ignore_deferments(root, IGNORE_FILE)
    return globs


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


def scan_paths(paths: list[Path], root: Path, limit: int = LINE_LIMIT,
               tally: "Tally | None" = None) -> list[Finding]:
    globs = load_ignore_globs(root, tally)
    findings: list[Finding] = []
    for md in iter_markdown(paths, root, globs, tally):
        findings.extend(scan_file(md, _rel(md, root), limit, tally))
    return findings


def scan_staged(added: dict[str, set[int]], root: Path, limit: int = LINE_LIMIT,
                tally: "Tally | None" = None) -> list[Finding]:
    """The hook plane (320/600): what this commit is about to make true.

    `added` is path -> the line numbers the staged diff adds
    (`report.staged_added_by_path`). Each staged Markdown file is read from the
    INDEX, whole, so the fence state is right, and only findings on an ADDED
    line are kept: a defect already in the file is the whole-tree plane's
    (CI's), and an unstaged edit on disk is nobody's business here. Reading the
    working tree instead is what let one writer's draft block another's commit
    and let a staged defect pass once its disk copy was fixed."""
    globs = load_ignore_globs(root, tally)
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
            found = _scan_numbered_lines(rel, numbered, limit, tally)
        findings.extend(f for f in found if f.line in added[rel])
    return findings


def render_human(findings: list[Finding], limit: int,
                 tally: "Tally | None" = None) -> str:
    if not findings:
        out = report.pass_head(
            "wrapscan", f"no prose lines over {limit} columns.",
            tally.accepted_parts() if tally is not None else [])
        return out + ("\n" + tally.summary() + "\n" + tally.deferment_report()
                      + "\n" + tally.coverage()
                      if tally is not None else "")
    lines = [report.findings_head("wrapscan", len(findings),
                                  tail=f" (limit {limit} columns).")]
    for f in sorted(findings, key=lambda x: (x.path, x.line)):
        lines.append(f"  {f.path}:{f.line}  [{f.length} cols] {f.detail}")
    if tally is not None:
        lines.append("")
        lines.append(tally.summary())
        lines.append(tally.deferment_report())
        lines.append(tally.coverage())
    lines.append("\n  A real over-wrap: rewrap the prose at the house width (~80 cols).")
    lines.append(f"  A deliberate exemption: append '<!-- {ALLOW_MARKER}: <reason> -->'")
    lines.append("  to the line, or add a path glob to .wrapscanignore.")
    lines.append("  A marker with no reason exempts nothing.")
    return "\n".join(lines)


def _main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="wrapscan",
        description="Check docs/** for prose lines materially over the house "
                    "wrap width (line-wrap / column hygiene).")
    ap.add_argument("paths", nargs="*",
                    help="files/dirs to scan (default: <root>/docs if present, "
                         "else the whole root)")
    ap.add_argument("--root", default=".",
                    help="repo root for .wrapscanignore and relative paths")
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
    ap.add_argument("--limit", type=int, default=LINE_LIMIT,
                    help=f"column limit; lines longer are findings (default: {LINE_LIMIT})")
    ap.add_argument("--selftest", action="store_true",
                    help="run built-in checks and exit")
    args = ap.parse_args(argv)

    if args.selftest:
        return report.quiet_selftest("wrapscan", _selftest)

    root = Path(args.root).resolve()
    rc = report.refuse_missing_root("wrapscan", root, args.root)
    if rc is not None:
        return rc

    tally = Tally()
    if args.staged:
        rc = report.refuse_other_repo("wrapscan", root)
        if rc is not None:
            return rc
        try:
            added = report.staged_added_by_path()
        except report.STAGED_DIFF_FAILURES as e:
            return report.git_diff_failed("wrapscan", e)
        # Repo-relative scope, normalised and refused the way the other staged
        # guards do (`report.scope_staged`, roadmap 115/360): an absolute or
        # escaping path would match nothing and a scan of nothing exits 0.
        rc, added = report.scope_staged("wrapscan", added, args.paths, "docs/")
        if rc is not None:
            return rc
        try:
            findings = scan_staged(added, root, args.limit, tally)
        except report.STAGED_DIFF_FAILURES as e:
            return report.git_diff_failed("wrapscan", e)
        except OSError as e:
            return report.cannot_read("wrapscan", e)
    else:
        if args.paths:
            # A RELATIVE target resolves against --root, never the caller's cwd:
            # mixing the two reads one repo's file under another repo's rules,
            # and neither half of the output says so (roadmap 010/110).
            targets = report.resolve_targets(root, args.paths)
        else:
            docs = root / "docs"
            targets = [docs] if docs.is_dir() else [root]

        rc = report.refuse_escaping_targets("wrapscan", root, args.paths)
        if rc is not None:
            return rc
        rc = report.refuse_missing_paths("wrapscan", targets)
        if rc is not None:
            return rc
        try:
            findings = scan_paths(targets, root, args.limit, tally)
        except OSError as e:
            return report.cannot_read("wrapscan", e)

    if args.json:
        print(json.dumps({
            "clean": not findings,
            # 020/040: beside `clean`, which keeps its meaning. Under --warn a
            # live finding is `blocked` here though the exit stays 0.
            **report.verdict_fields(len(findings), tally.accepted_parts()),
            "warn": args.warn,
            "limit": args.limit,
            "findings": [asdict(f) for f in findings],
            "suppressed": {
                "by_allow_marker": tally.by_marker,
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
        print(render_human(findings, args.limit, tally))
        if findings and args.warn:
            print(report.WARN_NOTICE)

    return report.exit_code(len(findings), warn=args.warn)


def _selftest() -> int:
    """Minimal smoke test so `wrapscan --selftest` proves the engine on any
    box, even where the unittest file isn't shipped."""
    import shutil
    import tempfile

    tmp = Path(tempfile.mkdtemp(prefix="wrapscan-self-"))
    (tmp / "docs").mkdir()
    ok_85 = "x" * 85
    over_86 = "y" * 86
    prose_over = "This is a normal prose sentence padded out well past the " \
                 "house limit of eighty five columns for sure yes indeed."
    single_token_tail = "See the doc at " + ("a" * 90)
    table_row = "| " + ("z" * 90) + " |"
    heading = "# " + ("h" * 90)
    indented = "    " + ("c" * 90)
    fenced = "```\n" + ("f" * 90) + "\n```\n"
    ref_link = "[ref]: https://example.invalid/" + ("p" * 90)
    (tmp / "docs" / "note.md").write_text(
        "\n".join([
            ok_85,                                   # exactly 85, clean
            over_86,                                  # 86, single token but no ws before -> whole line is token, exempt (unbreakable)
            prose_over,                                # over limit, multi-word overflow -> finding
            single_token_tail,                         # overflow is one token -> exempt
            table_row,                                 # table row -> exempt
            heading,                                   # heading -> exempt
            indented,                                   # indented code -> exempt
            ref_link,                                   # ref link def -> exempt
            "allowed " + ("q" * 90) + "  <!-- wrapscan:allow: selftest fixture -->",
            "",
        ]) + fenced
    )
    findings = scan_paths([tmp / "docs"], tmp)
    lengths = sorted(f.length for f in findings)
    expected = sorted([len(prose_over)])
    ok = lengths == expected
    if not ok:
        print(f"FAIL: got lengths {lengths}, expected {expected}")

    # Boundary: 85 clean, 86 flagged when it's genuinely multi-word overflow.
    boundary_findings = scan_text("t", "a" * 85 + "\nb bb " + "c" * 82)
    if any(f.length == 85 for f in boundary_findings):
        print("FAIL: an 85-column line must not be flagged")
        ok = False
    # A line whose overflow region itself contains more than one token (a
    # space still inside the overflow, past LINE_LIMIT) is genuine
    # over-wrapped prose, not a single unbreakable token — must be flagged.
    multiword_overflow = "w" * 87 + " ww"
    if len(multiword_overflow) <= 85:
        print("FAIL: selftest fixture miscalibrated (multiword_overflow too short)")
        ok = False
    if not scan_text("t", multiword_overflow):
        print("FAIL: a line with a real wrap point inside the overflow must be flagged")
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
    (clean / "ok.md").write_text("# OK\n\nShort line, nothing to flag here.\n")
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
    return report.guarded_main("wrapscan", _main, argv, (IgnoreFileError,))

if __name__ == "__main__":
    sys.exit(main())
