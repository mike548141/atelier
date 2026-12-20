#!/usr/bin/env python3
"""indexscan — a hand-maintained index stays true to the directory it maps.

THE CLASS (board `200/010`, option C as ruled; `320/430` is the same class
filed from a child). A hand-maintained index — a decisions index, a session
log split into an index plus detail files, a tool or instrument catalogue —
names the files of one directory. Three things can drift apart, and only one
of them was guarded:

  * LISTED BUT MISSING — the index names a file that is not there. Already
    guarded, and NOT re-checked here: `linkscan` (enforced, whole tree, both
    planes) fails a Markdown link whose target does not exist, and `pathscan`
    (warn-only) reports a backtick-named path that does not resolve. A third
    copy of either check would be a second original of it.
  * UNLISTED — a file is in the directory and the index never names it. It is
    committed, and invisible to every session that reads only the index,
    which is what the index exists to make them do. NOTHING caught this:
    a link checker has nothing to fire on when there is no link. The census
    on `200/010` found 22 hand-maintained indexes of 7 kinds across the
    estate, guarded against this direction by none of them. THIS is the
    check this file adds.
  * MISDATED — the index line links a file that is there, but the date (or
    time) on the line cannot be true of it. `linkscan` passes it: the link
    resolves. `320/430`'s second residual; see "THE DATE RULE" below.

ADOPTION IS OPT-IN, PER INDEX. An index declares, in its own text, which
directory it maps and which file pattern it covers. A file with no
declaration is never checked, so this scanner cannot red a repo that has not
declared one: an undeclared tree passes and says it checked nothing. The
declaration is a whole-line HTML comment, invisible when rendered:

    <!-- indexscan:maps dir=<path> match=<glob>[,<glob>…]
         [exclude=<glob>[,<glob>…]] [before=<YYYY-MM-DD>] -->

(on ONE line; wrapped here only for the column budget).

  dir=      the mapped directory, relative to the INDEX FILE's own directory
            (the way a Markdown link in it resolves) — `.` for an index that
            lives inside the directory it maps. Must stay inside --root.
  match=    which entries of that directory the index answers for, matched
            case-sensitively against each entry's NAME (fnmatch). An entry is
            a file or a subdirectory directly inside `dir` — a subdirectory is
            one entry, so an instrument that is a folder is listed once.
  exclude=  entries the index deliberately does not answer for (tests,
            fixtures, a template). The index file itself is always excluded.
  before=   the frozen-record precedent (`reviewscan`'s, `pathscan`'s FR2):
            an entry whose name STARTS with an ISO date earlier than this is
            blameless. Records written before the index was kept are not made
            to come clean by rewriting history. An entry with no leading date
            is never excluded by `before=`. It scopes BOTH rules: such an entry
            is not owed a line, and a line that links it is not date-checked
            (every remedy for a misdated line edits it, and the record is
            append-only), counted under `by_before` when it would have fired.

Several declarations in one index are allowed (one per directory it maps).

WHAT COUNTS AS LISTED. The index names an entry if, outside fenced code, it
carries either:

  * a Markdown link (inline `[t](dest)` or a reference definition) whose
    destination resolves — relative to the index, or to --root for a leading
    `/` — to the entry, or into it when the entry is a directory; or
  * an inline code span whose text (whole, or its first word) resolves to the
    entry relative to the mapped directory, the index's directory, or --root.
    That is how catalogues name things: `` `linkscan.py` `` in a heading,
    `` `ccrepo` `` in a table cell.

A usage example inside a fenced block is not a catalogue entry, so fences
are skipped. Only fences: an indented code block and an HTML comment are read
like prose, so a link or span in either counts as listed (IX8, 160/700). A
CommonMark angle-bracket destination holding a space, `[e](<x/e f.md>)`, is
not read, so that entry stays unlisted. Loose by design in the other
direction: ANY such link or span counts, wherever it sits — a passing mention
reads as an entry.

THE DATE RULE (kind `date-mismatch`). Opted into by the same declaration;
an index whose lines carry no dates is never touched. It reads only the
LEADING link of a list item, `- [<text>](<dest>)`, where `<text>` opens with
an ISO date (optionally ` · HHMM UTC`, `~` marking an approximate time) and
`<dest>` lands on an entry of a declared directory (`match=`/`exclude=`
apply) whose name opens with an ISO date (optionally `-HHMM-`). It fires when
the line is dated EARLIER than the file it links: a line cannot describe a
file that did not yet exist. Same date: an exact time earlier than the file's
`HHMM` start fires likewise; an approximate (`~`) time is never compared.

THE GRAMMAR, positively (what is read; anything else is not). An item is read
only if it is `- [YYYY-MM-DD[ · [~]HHMM UTC] …](dest)` at three spaces of
indent or fewer, with a real date, a bullet or an ordered-list marker, and
`dest` landing on a dated entry of a declared directory outside a fence. A
time written any other way (`14:30`, `UTC+12`, an ISO `T…Z` stamp) is NOT a
time to this rule: the date alone is checked and the rest is dropped. The
tally counts the lines it judged, which excludes an impossible date.

WHY "NOT EARLIER" AND NOT "EQUAL" (the grounding, not a guess). The real
session index has many lines whose date or time is LATER than the file they
link, legitimately: an addendum line appended when a later ruling was applied
(`2026-07-15 · addendum: …` on a `2026-07-14-…` file), and a primary line
stamped when the session closed rather than when its file began. An equality
rule fires on every one of them. "Earlier" is the only direction that is
never true of a real entry, so it is the only direction checked.

WHAT THE DATE RULE CANNOT SEE: a line dated too LATE (indistinguishable from
an addendum); the SLUG — the link text is free prose, with nothing in it to
compare against the filename, so slug drift is NOT checked and no heuristic
stands in for it; list items whose link is not the leading token; table rows;
reference-style links; items nested four or more spaces; blockquoted items and
headings; text that opens with emphasis or a glyph; an ISO `T…Z` stamp; a time
labelled with an offset, which is read as plain UTC; a four-digit counter in
the time slot, read as a time; a marker past the 1 MiB chunk cut. It does not
check whether the rest of the line is true, either.

THREATS, for the new surface (160/810 DM9). The index and the entry names are
the inputs; a hostile index is the case that matters in a public repo. What
reaches a log is the index path, a line number, an entry's name from the
directory walk, and dates captured by digit patterns: no other index text is echoed, so
a finding cannot carry a forged workflow command (every line is indented, and
`floor.py` escapes what it annotates). A hostile index cannot make the scan
read outside `--root` (`dir=` is refused, destinations are normalised and never
opened), cannot silence another guard (every marker is word-anchored to this
scanner's name), and cannot cost more than linear time (anchored patterns,
bounded lines, a finding cap). The residual is that a marker in the index
exempts what it names, which is what markers are for and is counted.

EXEMPTIONS — fail noisy, then subtract (`method/GUARDS.md` rule b). Every
subtraction is counted on the summary line, known zeros included:

  * THE ALLOW MARKER, in the index, where the index's readers see it:
        <!-- indexscan:allow: <entry> <reason> -->
    The shared grammar (`tools/allowmarker.py`, reason required); this
    scanner reads the reason's first word as the entry's name, so one
    marker exempts exactly one entry (rule a): an entry name unlisted in two
    mapped directories needs a marker each, and a second marker naming an
    entry another marker already exempts is `stale-allow` (IX3, 160/700). A marker naming no reason
    after the entry exempts nothing (rule c). A marker that exempts nothing
    — its entry is listed, gone, or outside every `match=` — is reported as
    `stale-allow`: an exemption that outlived its cause is drift too.
    That form is for `unlisted`. A `date-mismatch` takes its own scoped form,
    on the offending line itself (the narrowest unit — one line, not every
    line that names the entry), AFTER the link:
        <!-- indexscan:allow:date-mismatch: <entry> <reason> -->
    where `<entry>` is the name the line links. On any other line, or naming
    another entry, it exempts nothing and is reported `stale-allow`. A marker
    placed BEFORE the link stops the line being a leading link at all.
    Any other scope (a mistyped kind, `slug:`) exempts nothing and is reported
    `stale-allow` (160/810 DM2; the older shared grammar read it as an entry
    name and exempted nothing, and the first version of the date rule widened
    it into an `unlisted` exemption). The summary line breaks the marker count
    down by what each exempted.
    A marker quoted FILLED IN inside a code span is live (fences are skipped,
    code spans are not): quote the syntax with `<entry> <reason>` placeholders,
    which are never read as a marker.
  * `exclude=` / `before=` on the declaration are SCOPE, not exemptions: the
    declarer saying what the index answers for. Like `scope` on a softenable
    floor check they need no reason; they are counted all the same.
  * `.indexscanignore` at --root: a path glob exempts a FILE from being read
    for declarations (a fixture tree that quotes the syntax raw). Each glob
    carries a reason, as in every sibling ignore file.

THE FOURTH REQUIREMENT (`method/GUARDS.md`, declared): this guard MAKES THE
FAILURE CHEAP. It forbids nothing — an unlisted file still commits — and it
cannot: whether a file belongs in an index is the index-keeper's call. What it
does is name the drift at the commit that causes it, when the fix is one line.

Exit codes (house contract):
  0  clean — or findings under --warn (the floor registry's wiring)
  1  findings: an unlisted entry, a mapped directory that is gone, a
     misdated index line, a stale allow marker
  2  usage / config error — a malformed or unknown-key declaration, a `dir=`
     escaping --root (textually or through a symlink), a glob with braces, a
     bad `before=` date, an unreasoned ignore glob, a path that does not
     exist. NEVER downgraded by --warn: a declaration the scanner cannot read
     is a check that is not running, not a clean pass. So a line that merely
     STARTS like a declaration, outside a fence in any Markdown file, blocks
     on both floor planes in any repo, adopter or not (IX10, 160/700): a
     half-typed or pasted placeholder declaration at a line start is read as
     an attempt. A file that must quote the raw syntax goes in
     `.indexscanignore`.

Bounded: each file is read line by line (three times for a declaring index), a
physical line past `MAX_LINE_CHARS` in chunks (a link straddling the cut is the
named residual), and what is held is the set of entries of the one directory
being checked; the date rule holds nothing beyond its findings.
Zero third-party dependencies; stdlib only.
"""

from __future__ import annotations

import argparse
import datetime
import fnmatch
import json
import posixpath
import re
import sys
import urllib.parse
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))
import filewalk  # noqa: E402
import allowmarker  # noqa: E402
import report  # noqa: E402

ALLOW_MARKER = "indexscan:allow"
ALLOW_RX = allowmarker.marker_rx(ALLOW_MARKER, scope="one")
DATE_KIND = "date-mismatch"

# A declaration is a WHOLE LINE that opens an HTML comment with the keyword —
# documentation quoting the syntax inside a code span or a fence is never one
# (the stampscan precedent, ST1). Once a line opens like this it must parse,
# or the scan stops with exit 2.
DECL_START_RX = re.compile(r"^\s{0,3}<!--\s*indexscan:maps\b")
DECL_RX = re.compile(r"^\s{0,3}<!--\s*indexscan:maps\b(?P<body>.*?)-->\s*$")
DECL_KEYS = ("dir", "match", "exclude", "before")
ISO_DATE_RX = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LEADING_DATE_RX = re.compile(r"^(\d{4}-\d{2}-\d{2})")

# The leading link of a list item, and what a dated link text opens with.
LEAD_LINK_RX = re.compile(
    r"^\s{0,3}(?:[-*+]|\d{1,9}[.)])\s+\[(?P<text>[^\]]*)\]\(\s*<?(?P<dest>[^)\s>]+)")
TEXT_STAMP_RX = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2})(?:\s*·\s*(?P<approx>~?)(?P<time>\d{4})\s*UTC\b)?")
NAME_STAMP_RX = re.compile(r"^(?P<date>\d{4}-\d{2}-\d{2})(?:-(?P<time>\d{4})(?=-|\.|$))?")

FENCE_RX = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
LINK_RX = re.compile(r"\]\(\s*<?([^)\s>]+)>?")
REFDEF_RX = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*<?([^\s>]+)>?")
CODE_RX = re.compile(r"`([^`\n]+)`")
SCHEME_RX = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")

INDEX_SUFFIXES = (".md", ".markdown")
SKIP_DIR_NAMES = {".git", "node_modules", "__pycache__", ".venv", "venv",
                  ".mypy_cache", ".ruff_cache", ".pytest_cache",
                  ".idea", ".vscode"}

MAX_LINE_CHARS = 1 << 20
MAX_MATERIALIZED_FINDINGS = 50_000


class ConfigError(ValueError):
    """A declaration that cannot be read. Exit 2, never softened."""


IgnoreFileError = allowmarker.IgnoreFileError


IGNORE_FILE = ".indexscanignore"


def load_ignore_globs(root: Path) -> list[str]:
    """Globs from `.indexscanignore`, each carrying a stated reason —
    single-sourced in `tools/allowmarker.py`; this supplies only the name."""
    return allowmarker.load_ignore_globs(root, IGNORE_FILE)


@dataclass(frozen=True)
class Decl:
    index: str                 # repo-relative path of the index file
    line: int
    dir: str                   # repo-relative mapped directory ("" = root)
    match: tuple[str, ...]
    exclude: tuple[str, ...]
    before: str | None


@dataclass
class Finding:
    path: str      # the index file
    line: int      # the declaration (or allow marker) the finding belongs to
    kind: str      # unlisted | missing-dir | date-mismatch | stale-allow
    entry: str     # repo-relative path of the entry (or the mapped dir)
    detail: str


@dataclass
class Tally:
    indexes: int = 0
    declarations: int = 0
    entries: int = 0
    by_marker: int = 0
    by_marker_kind: dict[str, int] = field(default_factory=dict)
    by_exclude: int = 0
    by_before: int = 0
    files_by_glob: int = 0
    dated_lines: int = 0
    # IX5 (160/700): declarations whose match= found nothing in a directory
    # that has entries, so a dead glob shows as a number, not a clean head.
    empty_matches: int = 0
    findings_over_cap: int = 0
    # 115/130 - coverage: every Markdown file opened to look for a declaration
    # (`indexes` above counts only those that declared one), so a tree where
    # nothing declares reads differently from a tree with nothing in it.
    files_opened: int = 0
    # 110/060 - the `review-by` dates `.indexscanignore`'s globs declare
    # (`allowmarker.read_ignore_deferments`). A lapsed or unreadable date
    # WARNS and never blocks.
    deferments: list = field(default_factory=list)
    # 110/060 part 4 - the `review-by` dates the index's own line markers
    # declare (`allowmarker.record_marker_deferment`); warn-only, like the glob
    # form, and reported on the same `deferments:` line.
    marker_deferments: list = field(default_factory=list)
    _materialized: int = field(default=0, repr=False, compare=False)

    def deferment_report(self) -> str:
        return allowmarker.deferment_report(
            IGNORE_FILE, self.deferments + self.marker_deferments)

    @property
    def out_of_scope(self) -> bool:
        """Files were opened and none declares a mapped directory: adoption is
        opt-in per index, so the check is legitimately not in scope here. That
        is a state, not an alarm (GUARDS.md: say so rather than look clean)."""
        return self.files_opened > 0 and self.declarations == 0

    def coverage(self) -> str:
        # No warning glyph and no "covers nothing" when out of scope: the guard
        # did not fail to look, there is simply no declaration to check.
        return report.coverage_line(
            self.files_opened, self.declarations,
            unit="declaration(s) checked", noun="Markdown file(s) opened",
            not_in_scope=("no index declares a mapped directory."
                          if self.out_of_scope else None))

    def coverage_json(self) -> dict:
        return report.coverage_dict(self.files_opened, self.declarations,
                                    unit_key="declarations_checked",
                                    in_scope=not self.out_of_scope)

    def accepted_parts(self) -> list[tuple[int, str]]:
        """What the scan met and then excused by a mechanism the repo wrote
        down (020/040): allow-markers, `.indexscanignore` globs, and the two
        hatches an index declares in its own header, `exclude=` (an entry it
        deliberately does not answer for) and `before=` (a frozen-record
        cut-off). Each subtracts something the `match=` glob matched. Not the
        findings past the cap (counted, not excused)."""
        return [(self.by_marker, "by allow-marker"),
                (self.by_exclude, "by exclude="),
                (self.by_before, "by before="),
                (self.files_by_glob, f"file(s) by {IGNORE_FILE}")]

    def note_marker(self, kind: str) -> None:
        """One exemption by an allow-marker, counted in the total and by what
        it exempted (`unlisted` or `date-mismatch`, 160/810 DM12): the total
        alone could not say whether any date finding was being exempted."""
        self.by_marker += 1
        self.by_marker_kind[kind] = self.by_marker_kind.get(kind, 0) + 1

    def take_finding_slot(self) -> bool:
        if self._materialized < MAX_MATERIALIZED_FINDINGS:
            self._materialized += 1
            return True
        self.findings_over_cap += 1
        return False

    def summary(self) -> str:
        return (f"  checked: {self.declarations} declaration(s) in "
                f"{self.indexes} index file(s), {self.entries} entr(ies) mapped, "
                f"{self.dated_lines} dated index line(s) compared, "
                f"{self.empty_matches} declaration(s) matching nothing in a "
                f"non-empty directory\n"
                + self.coverage() + "\n"
                + report.suppressed_line(
                    [f"{self.by_marker} by allow-marker",
                     f"{self.by_exclude} by exclude=",
                     f"{self.by_before} by before=",
                     f"{self.files_by_glob} file(s) by .indexscanignore",
                     report.cap_part(self.findings_over_cap,
                                     MAX_MATERIALIZED_FINDINGS)],
                    breakdown=self.by_marker_kind)
                + "\n" + self.deferment_report())


def note_marker_date(into: list, line: str, path: str, lineno: int) -> None:
    """Record into `into` the `review-by` of a marker the readers have just
    counted (110/060 part 4). The marker's reason is `<entry> <reason>`, so the
    entry word is skipped (`skip_words=1`) and never read as part of the date."""
    allowmarker.record_marker_deferment(into, ALLOW_RX, line, path, lineno,
                                        skip_words=1)


def parse_allow(line: str) -> tuple[str, str] | None:
    """`(entry, reason)` for a reasoned marker, else None. The shared grammar
    finds the marker; its reason's first word names the entry, and the rest
    must still carry a reason (rule c) or the marker exempts nothing."""
    hit = parse_allow_scoped(line)
    return None if hit is None else hit[1:]


def parse_allow_scoped(line: str) -> tuple[str, str, str] | None:
    """`(scope, entry, reason)`; scope is "" for the unscoped form."""
    m = ALLOW_RX.search(line)
    if not m:
        return None
    rest = line[m.start("reason"):]
    rest = rest.split("-->", 1)[0].strip()
    entry, _, reason = rest.partition(" ")
    entry = entry.strip().rstrip("/")
    if not entry or not re.search(r"\w", reason):
        return None
    if not m.group("kind") and entry.endswith(":"):
        # `allow:date-mismatch: <entry> <reason>` quoted with its placeholders
        # unfilled: the grammar's unscoped branch would read `date-mismatch:`
        # as an entry name. No entry name ends in a colon; this is a scoped
        # marker with no reason of its own, which exempts nothing.
        return None
    return m.group("kind") or "", entry, reason.strip()


def _iter_lines(path: Path):
    """`(lineno, text, at_line_start)`, bounded per read: a physical line
    longer than `MAX_LINE_CHARS` arrives as several chunks, only the first
    marked as a line start (fences and declarations are decided there)."""
    with open(path, encoding="utf-8", errors="replace", newline="") as fh:
        lineno = 0
        at_start = True
        while True:
            chunk = fh.readline(MAX_LINE_CHARS)
            if not chunk:
                return
            if at_start:
                lineno += 1
            yield lineno, chunk.rstrip("\r\n"), at_start
            at_start = chunk.endswith(("\n", "\r"))


def _unfenced(path: Path):
    """The lines of a Markdown file that are outside fenced code."""
    fence: str | None = None
    for lineno, text, at_start in _iter_lines(path):
        if at_start:
            m = FENCE_RX.match(text)
            if m:
                mark = m.group(1)
                if fence is None:
                    fence = mark
                    continue
                if mark[0] == fence[0] and len(mark) >= len(fence) \
                        and not text.strip()[len(mark):].strip():
                    fence = None
                    continue
        if fence is None:
            yield lineno, text, at_start


def _norm(path: str) -> str | None:
    """A repo-relative POSIX path, or None if it leaves the root."""
    p = posixpath.normpath(path)
    if p == ".":
        return ""
    if p.startswith("../") or p == ".." or p.startswith("/"):
        return None
    return p


def _join(base: str, rel: str) -> str | None:
    return _norm(posixpath.join(base, rel) if base else rel)


def _parse_decl(text: str, lineno: int, index_rel: str) -> Decl:
    where = f"{index_rel}:{lineno}"
    m = DECL_RX.match(text)
    if not m:
        raise ConfigError(f"{where}: an indexscan:maps declaration must be one "
                          "whole-line HTML comment ending in '-->'")
    fields: dict[str, str] = {}
    for tok in m.group("body").split():
        key, eq, value = tok.partition("=")
        if not eq or not value:
            raise ConfigError(f"{where}: {tok!r} is not key=value")
        if key not in DECL_KEYS:
            raise ConfigError(f"{where}: unknown key {key!r} — a mistyped key "
                              "would narrow the check without saying so; "
                              f"known keys: {', '.join(DECL_KEYS)}")
        if key in fields:
            raise ConfigError(f"{where}: {key!r} given twice")
        fields[key] = value
    for required in ("dir", "match"):
        if required not in fields:
            raise ConfigError(f"{where}: {required}= is required")
    raw_dir = fields["dir"]
    if raw_dir.startswith("/"):
        raise ConfigError(f"{where}: dir={raw_dir!r} must be relative to the index")
    mapped = _join(posixpath.dirname(index_rel), raw_dir.rstrip("/") or ".")
    if mapped is None:
        raise ConfigError(f"{where}: dir={raw_dir!r} resolves outside --root")

    def globs(key: str) -> tuple[str, ...]:
        if key not in fields:
            return ()
        if "{" in fields[key] or "}" in fields[key]:
            # IX5 (160/700): fnmatch has no braces, and `{a,b}.md` splits on
            # its comma into two globs that match nothing: the silent
            # narrowing the unknown-key error exists to refuse.
            raise ConfigError(f"{where}: {key}={fields[key]!r} uses braces, "
                              "which a glob here does not expand — list the "
                              "globs with commas instead")
        out = tuple(g for g in fields[key].split(",") if g)
        if not out:
            raise ConfigError(f"{where}: {key}= names no glob")
        return out

    before = fields.get("before")
    if before is not None:
        if not ISO_DATE_RX.match(before):
            raise ConfigError(f"{where}: before={before!r} is not YYYY-MM-DD")
        try:
            datetime.date.fromisoformat(before)
        except ValueError:
            raise ConfigError(f"{where}: before={before!r} is not a real date")
    return Decl(index_rel, lineno, mapped, globs("match"), globs("exclude"), before)


def discover(path: Path, index_rel: str, deferments: "list | None" = None
             ) -> tuple[list[Decl], dict[str, list[int]],
                        list[tuple[int, str, str]]]:
    """Pass 1 over one Markdown file: its declarations, its unscoped allow
    markers (entry -> line) and the markers whose scope names a kind this
    scanner does not have, as `(line, kind, entry)`. Those exempt nothing and
    are reported `stale-allow` (160/810 DM2): the rule-matching scanners
    already read an unknown scope that way, and indexscan has no live scoped
    marker to protect, so there is no reason to widen it.

    `deferments`, when given, collects the `review-by` of each marker read
    here (110/060 part 4); the caller keeps it only for a file that declares."""
    decls: list[Decl] = []
    allows: dict[str, list[int]] = {}   # entry name -> marker lines (IX3)
    unknown: list[tuple[int, str, str]] = []
    for lineno, text, at_start in _unfenced(path):
        if "indexscan:" not in text:
            continue
        if at_start and DECL_START_RX.match(text):
            decls.append(_parse_decl(text, lineno, index_rel))
            continue
        hit = parse_allow_scoped(text)
        if hit is None or hit[0] == DATE_KIND:   # that form is line-bound
            continue
        if deferments is not None:
            note_marker_date(deferments, text, index_rel, lineno)
        if hit[0]:
            unknown.append((lineno, hit[0], hit[1]))
        else:
            allows.setdefault(hit[1], []).append(lineno)
    return decls, allows, unknown


def _entries(root: Path, mapped: str) -> set[str] | None:
    """Names directly inside the mapped directory — files and subdirectories
    — that could be committed (the shared walk: git-aware, skip-dirs pruned,
    nested worktrees never entered). None if the directory is gone."""
    base = root / mapped if mapped else root
    if not base.is_dir():
        return None
    # IX2 (160/700): `dir=` is refused textually when it climbs out of
    # --root, but a committed symlink on the way could still lead outside,
    # and the outside directory's names were printed as findings. Resolve,
    # then contain.
    try:
        base.resolve().relative_to(root.resolve())
    except ValueError:
        raise ConfigError(f"dir={mapped or '.'!r} resolves outside --root "
                          "through a symlink")
    names: set[str] = set()
    for p in filewalk.walk_files(base, SKIP_DIR_NAMES):
        try:
            names.add(p.relative_to(base).parts[0])
        except (ValueError, IndexError):
            continue
    return names


def _references(path: Path, index_rel: str, mapped_dirs: set[str],
                wanted: set[str]) -> set[str]:
    """Pass 2: which of `wanted` (repo-relative entry paths) the index names."""
    index_dir = posixpath.dirname(index_rel)
    found: set[str] = set()

    def mark(candidate: str | None) -> None:
        while candidate:
            if candidate in wanted:
                found.add(candidate)
                return
            candidate = posixpath.dirname(candidate)

    for _lineno, text, _start in _unfenced(path):
        dests = LINK_RX.findall(text)
        m = REFDEF_RX.match(text)
        if m:
            dests.append(m.group(1))
        for dest in dests:
            if dest.startswith("#") or dest.startswith("//") or SCHEME_RX.match(dest):
                continue
            dest = urllib.parse.unquote(dest.split("#", 1)[0].split("?", 1)[0])
            if not dest:
                continue
            mark(_norm(dest.lstrip("/")) if dest.startswith("/")
                 else _join(index_dir, dest))
        for span in CODE_RX.findall(text):
            span = span.strip()
            tokens = {span, span.split()[0]} if span else set()
            for tok in tokens:
                tok = tok.rstrip("/")
                if not tok or tok.startswith("/") or SCHEME_RX.match(tok):
                    continue
                for base in (*mapped_dirs, index_dir, ""):
                    mark(_join(base, tok))
    return found


def _clock(hhmm: str | None) -> int | None:
    """Minutes since midnight for a real `HHMM`, else None (not a time)."""
    if not hhmm or not (hhmm[:2] < "24" and hhmm[2:] < "60"):
        return None
    return int(hhmm[:2]) * 60 + int(hhmm[2:])


def _real_date(iso: str) -> bool:
    try:
        datetime.date.fromisoformat(iso)
    except ValueError:
        return False
    return True


def _entry_path(dest: str, index_dir: str, decls: list[Decl]
                ) -> tuple[str, Decl] | None:
    """The repo-relative path of the declared-directory entry a link
    destination lands on (the file, or the subdirectory it is inside) and the
    declaration that answers for it, honouring `match=` and `exclude=`; None
    if it lands on none."""
    if SCHEME_RX.match(dest) or dest.startswith(("#", "//")):
        return None
    dest = urllib.parse.unquote(dest.split("#", 1)[0].split("?", 1)[0])
    if not dest:
        return None
    path = _norm(dest.lstrip("/")) if dest.startswith("/") else _join(index_dir, dest)
    if not path:
        return None
    for d in decls:
        if d.dir:
            if not path.startswith(d.dir + "/"):
                continue
            rest = path[len(d.dir) + 1:]
        else:
            rest = path
        name = rest.split("/", 1)[0]
        if name and any(fnmatch.fnmatchcase(name, g) for g in d.match) \
                and not any(fnmatch.fnmatchcase(name, g) for g in d.exclude):
            return (f"{d.dir}/{name}" if d.dir else name), d
    return None


def _misdated(text: str, name: str) -> tuple[bool, str | None]:
    """`(compared, why)`: whether the line's date was a real one the rule could
    judge, and why it cannot be true of the dated entry it links (None if it
    can). Only 'the line predates the file' counts (see THE DATE RULE).
    `compared` is False for an impossible date on either side, so the tally
    counts what was judged, not what looked dated (160/810 DM3)."""
    t, n = TEXT_STAMP_RX.match(text), NAME_STAMP_RX.match(name)
    if not t or not n or not _real_date(t["date"]) or not _real_date(n["date"]):
        return False, None
    if t["date"] < n["date"]:
        return True, (
            f"the line is dated {t['date']} but the file it links begins "
            f"{n['date']} — an entry cannot predate its file. " + _REMEDY)
    if t["date"] == n["date"] and t["time"] and not t["approx"]:
        lt, ln = _clock(t["time"]), _clock(n["time"])
        if lt is not None and ln is not None and lt < ln:
            return True, (
                f"the line says {t['time']} UTC but the file it links "
                f"begins {n['time']} UTC the same day — an entry cannot "
                "predate its file. " + _REMEDY)
    return True, None


# The three real causes of a misdated line, named so that the reader does not
# change a true stamp to fit a misnamed file (160/810 DM6): the line's stamp is
# wrong, its link is wrong, or the FILE is named by its creation time rather
# than the session's start (`RECORD.md`) and the line is the true one.
_REMEDY = ("Either the line's stamp is wrong, or its link is, or the file is "
           "named by its creation time rather than the session's start (then "
           "the line is true and the file is misnamed). Otherwise append "
           "'<!-- {marker}:{kind}: {{name}} <reason> -->' AFTER the link on "
           "that line").format(marker=ALLOW_MARKER, kind=DATE_KIND)


def check_dates(path: Path, index_rel: str, decls: list[Decl],
                tally: Tally) -> list[Finding]:
    """Pass 3 (THE DATE RULE): one streaming read; holds nothing but the
    findings. A line-bound `date-mismatch` marker is consumed here too, so a
    marker that exempted nothing is reported as stale. A line that links an
    entry `before=` calls blameless is not judged (it is counted under
    `by_before` when it would have fired), because every remedy for it edits
    a frozen record (160/810 DM1)."""
    findings: list[Finding] = []
    index_dir = posixpath.dirname(index_rel)
    for lineno, text, at_start in _unfenced(path):
        if not at_start:
            continue
        marker = None
        if "indexscan:allow" in text:
            hit = parse_allow_scoped(text)
            if hit is not None and hit[0] == DATE_KIND:
                marker = hit[1]
                note_marker_date(tally.marker_deferments, text, index_rel, lineno)
        why = entry = None
        name = ""
        m = LEAD_LINK_RX.match(text)
        if m:
            found = _entry_path(m["dest"], index_dir, decls)
            entry, decl = found if found else (None, None)
            name = posixpath.basename(entry) if entry else ""
            if entry is not None and NAME_STAMP_RX.match(name) \
                    and TEXT_STAMP_RX.match(m["text"]):
                compared, why = _misdated(m["text"], name)
                lead = LEADING_DATE_RX.match(name)
                if decl.before and lead and lead.group(1) < decl.before:
                    # Frozen: blameless, as for `unlisted`. Not compared.
                    if why is not None:
                        tally.by_before += 1
                    why = None
                elif compared:
                    tally.dated_lines += 1
        if why is None:
            if marker is not None:
                _add(findings, tally, Finding(
                    index_rel, lineno, "stale-allow", marker,
                    f"this {DATE_KIND} marker exempts nothing — its line is "
                    "not a misdated link to that entry — remove it"))
            continue
        if marker is not None and marker == name:
            tally.note_marker(DATE_KIND)
            continue
        if marker is not None:
            _add(findings, tally, Finding(
                index_rel, lineno, "stale-allow", marker,
                f"this {DATE_KIND} marker names {marker!r} but the line "
                f"links {name!r} — it exempts nothing"))
        _add(findings, tally, Finding(
            index_rel, lineno, DATE_KIND, entry,
            why.replace("{name}", name)))
    return findings


def _rel(p: Path, root: Path) -> str:
    try:
        return p.resolve().relative_to(root).as_posix()
    except ValueError:
        return p.as_posix()


def _index_files(paths: list[Path], root: Path, globs: list[str], tally: Tally):
    seen: set[str] = set()
    for base in paths:
        candidates = [base] if base.is_file() else filewalk.walk_files(base, SKIP_DIR_NAMES)
        for p in candidates:
            if p.suffix.lower() not in INDEX_SUFFIXES:
                continue
            rel = _rel(p, root)
            if rel in seen:
                continue
            seen.add(rel)
            if allowmarker.ignored(rel, globs):
                tally.files_by_glob += 1
                continue
            yield p, rel


def _add(findings: list[Finding], tally: Tally, f: Finding) -> None:
    if tally.take_finding_slot():
        findings.append(f)


def check_index(path: Path, index_rel: str, decls: list[Decl],
                allows: dict[str, list[int]], root: Path, tally: Tally,
                unknown: "Sequence[tuple[int, str, str]]" = ()) -> list[Finding]:
    findings: list[Finding] = []
    tally.indexes += 1
    candidates: dict[str, Decl] = {}       # repo-relative entry -> its declaration
    for d in decls:
        tally.declarations += 1
        try:
            names = _entries(root, d.dir)
        except ConfigError as e:
            raise ConfigError(f"{index_rel}:{d.line}: {e}")
        if names is None:
            is_file = (root / d.dir).exists() if d.dir else False
            _add(findings, tally, Finding(
                index_rel, d.line, "missing-dir", d.dir or ".",
                ("the declared directory is a file, not a directory"
                 if is_file else "the declared directory does not exist")
                + " — fix dir= or remove the declaration"))
            continue
        matched = 0
        for name in sorted(names):
            entry = f"{d.dir}/{name}" if d.dir else name
            if entry == index_rel:
                continue
            if not any(fnmatch.fnmatchcase(name, g) for g in d.match):
                continue
            matched += 1
            if any(fnmatch.fnmatchcase(name, g) for g in d.exclude):
                tally.by_exclude += 1
                continue
            if d.before:
                m = LEADING_DATE_RX.match(name)
                if m and m.group(1) < d.before:
                    tally.by_before += 1
                    continue
            if entry not in candidates:     # two declarations, one dir (IX5)
                tally.entries += 1
                candidates[entry] = d
        if names and not matched:
            tally.empty_matches += 1
    listed = _references(path, index_rel, {d.dir for d in decls}, set(candidates))
    # IX3 (160/700): one marker exempts exactly one entry. A name unlisted in
    # two mapped directories needs a marker each, and a second marker naming
    # an entry another already exempts is left over, so reported stale.
    unspent = {name: list(lines) for name, lines in allows.items()}
    for entry, d in sorted(candidates.items()):
        if entry in listed:
            continue
        name = posixpath.basename(entry)
        if unspent.get(name):
            unspent[name].pop(0)
            tally.note_marker("unlisted")
            continue
        _add(findings, tally, Finding(
            index_rel, d.line, "unlisted", entry,
            "in the mapped directory and never named by the index — add its "
            "line, widen exclude=, or mark it "
            f"'<!-- {ALLOW_MARKER}: {name} <reason> -->'"))
    findings.extend(check_dates(path, index_rel, decls, tally))
    for line, kind, name in unknown:
        _add(findings, tally, Finding(
            index_rel, line, "stale-allow", name,
            f"this marker's scope {kind!r} names no kind indexscan has — it "
            f"exempts nothing; the unscoped form exempts an unlisted entry, "
            f"'{DATE_KIND}:' a misdated line — fix the scope or remove it"))
    for line, name in sorted((ln, n) for n, lines in unspent.items()
                             for ln in lines):
        _add(findings, tally, Finding(
            index_rel, line, "stale-allow", name,
            "this allow marker exempts nothing — the entry is listed, "
            "gone, outside every match=, or already exempted by another "
            "marker — remove it"))
    return findings


def scan_paths(paths: list[Path], root: Path, tally: Tally) -> list[Finding]:
    globs = load_ignore_globs(root)
    findings: list[Finding] = []
    for p, rel in _index_files(paths, root, globs, tally):
        tally.files_opened += 1
        read_dates: list = []
        decls, allows, unknown = discover(p, rel, read_dates)
        if not decls:
            continue    # not an index: a marker in it is nobody's to date
        tally.marker_deferments.extend(read_dates)
        findings.extend(check_index(p, rel, decls, allows, root, tally,
                                    unknown))
    return findings


def render_human(findings: list[Finding], tally: Tally) -> str:
    total = len(findings) + tally.findings_over_cap
    if not total:
        head = report.pass_head(
            "indexscan",
            "every mapped entry is named by its index and no dated line "
            "predates its file." if tally.declarations
            else "no index declares a mapped directory "
                 "(nothing to check; adoption is opt-in per index).",
            tally.accepted_parts())
        return head + "\n" + tally.summary()
    lines = [report.findings_head("indexscan", total)]
    for f in sorted(findings, key=lambda x: (x.path, x.line, x.entry)):
        lines.append(f"  {f.path}:{f.line}  [{f.kind}] {f.entry} → {f.detail}")
    if tally.findings_over_cap:
        lines.append(f"  …and {tally.findings_over_cap} more finding(s), counted "
                     "but not listed.")
    lines.append("")
    lines.append(tally.summary())
    return "\n".join(lines)


def _main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="indexscan",
        description="Check that every hand-maintained index which declares a "
                    "mapped directory names every entry in it, and that no "
                    "dated index line predates the file it links.")
    ap.add_argument("paths", nargs="*",
                    help="files/dirs to search for declaring indexes (default: --root)")
    ap.add_argument("--root", default=".",
                    help="repo root: where dir= must stay, and .indexscanignore")
    ap.add_argument("--warn", action="store_true",
                    help="report findings but exit 0 (the floor's warn-only "
                         "wiring); config errors still exit 2")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--selftest", action="store_true",
                    help="run built-in checks and exit")
    args = ap.parse_args(argv)

    if args.selftest:
        return _selftest()

    root = Path(args.root).resolve()
    rc = report.refuse_missing_root("indexscan", root, args.root)
    if rc is not None:
        return rc
    targets = report.resolve_targets(root, args.paths or [str(root)])
    rc = report.refuse_escaping_targets("indexscan", root, args.paths)
    if rc is not None:
        return rc
    rc = report.refuse_missing_paths("indexscan", targets)
    if rc is not None:
        return rc

    tally = Tally()
    try:
        findings = scan_paths(targets, root, tally)
    except ConfigError as e:
        return report.broken("indexscan", str(e))
    except OSError as e:
        return report.cannot_read("indexscan", e)

    tally.deferments = allowmarker.read_ignore_deferments(root, IGNORE_FILE)
    total = len(findings) + tally.findings_over_cap
    if args.json:
        print(json.dumps({
            "clean": not total,
            # 020/040: beside `clean`, which keeps its meaning. Under --warn a
            # live finding is `blocked` here though the exit stays 0.
            **report.verdict_fields(total, tally.accepted_parts()),
            "warn": args.warn,
            "findings": [asdict(f) for f in findings],
            "findings_over_cap": tally.findings_over_cap,
            "checked": {"indexes": tally.indexes,
                        "declarations": tally.declarations,
                        "entries": tally.entries,
                        "dated_lines": tally.dated_lines,
                        "empty_matches": tally.empty_matches},
            "coverage": tally.coverage_json(),
            "suppressed": {"by_allow_marker": tally.by_marker,
                           "by_allow_marker_kind": dict(
                               sorted(tally.by_marker_kind.items())),
                           "by_exclude": tally.by_exclude,
                           "by_before": tally.by_before,
                           "files_by_ignore_glob": tally.files_by_glob},
            "deferments": allowmarker.deferments_dict(
                tally.deferments + tally.marker_deferments),
        }, indent=2))
    else:
        print(render_human(findings, tally))
        if total and args.warn:
            print(report.WARN_NOTICE)
    return report.exit_code(total, warn=args.warn)


def _selftest() -> int:
    """Prove the engine offline, even where the unittest file isn't shipped."""
    import shutil
    import tempfile

    tmp = Path(tempfile.mkdtemp(prefix="indexscan-self-"))
    ok = True
    try:
        rec = tmp / "docs" / "records"
        rec.mkdir(parents=True)
        for name in ("2026-01-01-old.md", "2026-05-01-listed.md",
                     "2026-05-02-orphan.md", "2026-05-03-allowed.md",
                     "template.md"):
            (rec / name).write_text("# r\n", encoding="utf-8")
        (tmp / "docs" / "INDEX.md").write_text(
            "# Index\n"
            "<!-- indexscan:maps dir=records match=*.md exclude=template.md "
            "before=2026-02-01 -->\n"
            "<!-- indexscan:allow: 2026-05-03-allowed.md selftest fixture -->\n"
            "- [listed](records/2026-05-01-listed.md)\n"
            "- [2026-04-30 · back-dated](records/2026-05-01-listed.md) — x\n"
            "- [2026-05-09 · addendum](records/2026-05-01-listed.md) — later is fine\n"
            "```\n- [fenced](records/2026-05-02-orphan.md)\n```\n",
            encoding="utf-8")
        tally = Tally()
        got = sorted((f.kind, f.entry) for f in scan_paths([tmp], tmp.resolve(), tally))
        want = [("date-mismatch", "docs/records/2026-05-01-listed.md"),
                ("unlisted", "docs/records/2026-05-02-orphan.md")]
        if got != want:
            print(f"FAIL: got {got}, expected {want}")
            ok = False
        if (tally.by_marker, tally.by_exclude, tally.by_before) != (1, 1, 1):
            print(f"FAIL: subtraction counts {tally}")
            ok = False
        empty = tmp / "empty"
        empty.mkdir()
        (empty / "README.md").write_text("# nothing declared\n", encoding="utf-8")
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            undeclared = main(["--root", str(empty)])
        if undeclared != 0:
            print("FAIL: an undeclared tree must pass")
            ok = False
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("selftest OK" if ok else "selftest FAILED")
    return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    return report.guarded_main("indexscan", _main, argv, (IgnoreFileError,))


if __name__ == "__main__":
    sys.exit(main())
