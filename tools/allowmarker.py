"""The single-sourced allow-marker grammar and ignore-file loader shared by the
scanners (`115/080`, part 2; the GA1 finding).

Before this module each scanner carried its own copy of two mechanisms:

  * the reasoned allow-marker regex plus its `parse_allow` reader
    (`<scanner>:allow[:<scope>]: <reason>`), at fourteen regex sites across
    twelve files; and
  * the reason-required `.<scanner>ignore` loader, its `_ignored` glob test
    and its `IgnoreFileError`, eleven textually identical copies.

On 2026-08-09 a change to shared parsing, applied copy by copy, silently
voided nine live allow-markers across three child repos — and a voided marker
reads exactly like an absent one. Single-sourcing is the upstream fix.

WHAT THIS MODULE DELIBERATELY DOES NOT DO: unify behaviour. The scanners'
acceptance rules differ on purpose or by history, and every difference is a
PARAMETER here, never a default someone can drift into:

  * `scope`   — None (the marker takes no sub-scope), "one" (one optional
                `:<name>` scope), "list" (comma-joined names; `leakscan`) or
                "refuse" (no sub-scope, and a scoped spelling exempts nothing;
                `conflictscan` and `wrapscan`, `115/230` item 2).
  * `group`   — the regex group name (`rule` or `kind`); cosmetic to callers
                but kept so each scanner's compiled pattern is byte-identical
                to what it carried before.
  * `sep`     — what may sit between the colon and the reason: `[ \\t]*`
                (same line only) or `\\s*` (may cross a newline).
  * `named_reason` — whether the reason's first character is a named group.

The reason's first character must be a word character or an opening quote;
that rule is not a parameter because every scanner already shared it, and a
marker inside its own HTML comment (`<!-- x:allow: -->`) must not mistake the
comment closer for a reason (DSR8).

Each scanner keeps its own `ALLOW_MARKER` constant, its own `parse_allow`
wrapper and its own result type (str / frozenset / bool); only the mechanism
is shared. `tools/test_allowmarker.py` pins the parameter combinations the
callers pass, and the ignore loader's `same_line_reason` on its own (160/1850
PF5); it does not pin every combination the parameters allow.

WHAT IT FAILS CLOSED ON (160/480, the cold pass on this module; Mike
2026-11-09, "Strict, with a warning period"):

  * a MALFORMED scoped marker (`m:allow:ipv4:`, `m:allow:email, ipv4: why`)
    exempts nothing: it no longer backs off to the unscoped form and exempts
    the whole line (AM2, and LK1 which is the same finding). It did until
    2026-12-09, with a stderr warning, and that grace code is deleted;
  * a SCOPE WITH NO REASON (`m:allow:kind`, `m:allow:a,b`, nothing after it)
    exempts nothing: it used to back off the same way (`115/230` item 1);
  * a mention of the syntax inside an inline code span is not a marker (AM3);
  * a reader asks the pattern for its own scope group, so the group name is
    stated once (AM8).

The ignore-file loader and its glob test take the same kind of parameter
(210/590, the GA1 finding's second half). `publishscan` read its ignore file
with its own copy, stricter on purpose, and now calls `load_ignore_globs` with
`same_line_reason`, `refuse_glued_hash`, `strip_controls` and `file_only`, and
`ignored` with `case_sensitive` and `directories=False`; every one defaults to
the reading the other scanners had, so none of them moved. Nothing of that
copy is left behind: its one distinct error type, `StrictIgnoreFileError`,
lives here too.

The `\\s*` separator exists for the multi-line marker searches (`blockscan`'s
region text, `stampscan`'s block head, `attribscan`'s list block, the commit
message `namescan` and `quotescan` read); every other site reads one line.

THE UNIT OF REUSE is the `tools/` directory. The scanners import this module,
`filewalk` and `report`, so a single scanner file copied alone does not run.
"""

from __future__ import annotations

import datetime
import fnmatch
import re
import sys
from typing import NamedTuple
from pathlib import Path

# First character of a reason: a word character or an opening quote.
REASON_START = r"[\w\"\'“‘]"

_SCOPE_ONE = r"[A-Za-z0-9_-]+"
_SCOPE_LIST = r"[A-Za-z0-9_-]+(?:,[A-Za-z0-9_-]+)*"

SEP_SAME_LINE = r"[ \t]*"
SEP_ANY_SPACE = r"\s*"


def _utc_today() -> datetime.date:
    return datetime.datetime.now(datetime.timezone.utc).date()


# pattern -> (marker, group name) for every scoped pattern `marker_rx` built;
# the malformed read needs the marker word and the group the reader asks for.
_SCOPED: "dict[re.Pattern[str], tuple[str, str]]" = {}
# pattern -> marker word, for EVERY pattern `marker_rx` built (scoped or not):
# the "present but unparseable" note (110/010) needs the word the pattern is for.
_MARKER_OF: "dict[re.Pattern[str], str]" = {}
# The unparseable-marker heads already noted in this process (one note each).
_NOTED: set[str] = set()


def marker_rx(marker: str, *, scope: str | None = None, group: str = "kind",
              sep: str = SEP_SAME_LINE, named_reason: bool = True) -> "re.Pattern[str]":
    """Compile the reasoned allow-marker pattern for `marker`
    (e.g. `"datescan:allow"`), word-boundary anchored, colon then a
    non-empty reason. A scoped pattern is remembered with its marker word and
    group name, so `scope_of` / `scopes_of` need no group argument (AM8) and
    can recognise a malformed scope (AM2). `scope="refuse"` is an unscoped
    pattern that does not read `<scope>: why` as its reason (115/230 item 2):
    names glued to the first colon that reach a second one are a scope the
    scanner has no use for, not a reason."""
    if scope is None:
        scope_part = ""
    elif scope == "refuse":
        scope_part = r"(?!:" + _SCOPE_LIST + r":)"
    elif scope == "one":
        scope_part = r"(?::(?P<" + group + r">" + _SCOPE_ONE + r"))?"
    elif scope == "list":
        scope_part = r"(?::(?P<" + group + r">" + _SCOPE_LIST + r"))?"
    else:
        raise ValueError(f"unknown scope mode: {scope!r}")
    reason = (r"(?P<reason>" + REASON_START + r")") if named_reason else REASON_START
    rx = re.compile(r"\b" + re.escape(marker) + scope_part + r":" + sep + reason)
    _MARKER_OF[rx] = marker
    if scope in ("one", "list"):
        _SCOPED[rx] = (marker, group)
    return rx


def blank_code_spans(text: str) -> str:
    """Blank inline `code spans`, keeping the length, so a mention of the
    marker syntax inside one is not read as a marker (AM3). Backtick runs must
    match in length (CommonMark). A line is the unit: an unmatched backtick
    run, or a span that would cross a newline, is left as it is. Identical to
    the helper `datescan`, `linkscan`, `spellscan` and `stampscan` carry for
    their own content, which blank code spans AFTER the marker was read."""
    if "`" not in text:
        return text
    return "".join(_blank_line(ln) for ln in text.splitlines(keepends=True))


def _blank_line(line: str) -> str:
    if "`" not in line:
        return line
    out: list[str] = []
    i = 0
    n = len(line)
    no_close: set[str] = set()      # tick runs known to have no later match
    while i < n:
        tick = line.find("`", i)
        if tick == -1:
            out.append(line[i:])
            break
        if tick > i:
            out.append(line[i:tick])
            i = tick
        j = i
        while j < n and line[j] == "`":
            j += 1
        ticks = line[i:j]
        if ticks not in no_close:
            close = line.find(ticks, j)
            if close == -1:
                no_close.add(ticks)
            elif line[close:close + len(ticks)] == ticks \
                    and (close + len(ticks) >= n or line[close + len(ticks)] != "`"):
                out.append(" " * (close + len(ticks) - i))
                i = close + len(ticks)
                continue
        out.append(line[i])
        i += 1
    return "".join(out)


def present(rx: "re.Pattern[str]", text: str) -> bool:
    """True if `text` carries a reasoned marker (the unscoped readers). A
    marker inside an inline code span is a mention, not a marker (AM3). A line
    that carries the marker word outside a code span but no marker is noted
    once on stderr (110/010)."""
    text = blank_code_spans(text)
    if rx.search(text) is not None:
        return True
    _note_unparseable(rx, text)
    return False


# 110/010: A MARKER THAT PARSES AS NOTHING READS EXACTLY LIKE NO MARKER. When a
# line carries the marker WORD (outside an inline code span, so a documented
# mention stays quiet) but no allowance is recognised, the reader says so, once
# per distinct head per run, on stderr, beside the findings the scan prints. A
# NOTE ONLY: it changes no result and no exit status, and it shows the head of
# the marker, never the line. The head is the word, plus what is glued to it only
# where that is shaped like a scope (lower-case words, `_SCOPE_SHAPED_RX`);
# anything else glued there is counted and not shown, since it may be the secret
# itself (`secretscan:allow:<token>`, 160/1310 VH1). A pattern that takes no scope
# shows the word and its colon. It fires on any line a reader is asked about,
# finding or not, because the reader is not told whether the line has one.
_NOTE_HEAD_LEN = 40
_SCOPE_WORD = r"[a-z]{1,16}(?:-[a-z]{1,16}){0,3}[0-9]{0,2}"
_SCOPE_SHAPED_RX = re.compile(rf":{_SCOPE_WORD}(?:,{_SCOPE_WORD})*,?(?=:|$)")


def _glued_shown(glued: str) -> str:
    """What the note prints of the run glued to a marker word: a scope-shaped
    head, then a count of whatever follows it."""
    m = _SCOPE_SHAPED_RX.match(glued)
    keep = m.end() if m and m.end() <= _NOTE_HEAD_LEN else 0
    if glued[keep:keep + 1] == ":":
        keep += 1
    rest = len(glued) - keep
    return glued[:keep] + (f"...({rest} not shown)" if rest else "")


def _note_unparseable(rx: "re.Pattern[str]", blanked: str) -> None:
    """Note the marker word on `blanked` (code spans already blanked) when the
    pattern matched nothing there. Never raises; prints at most once per head."""
    marker = _MARKER_OF.get(rx)
    if marker is None or marker not in blanked:
        return
    # The word must end at a colon, a space or the end of the line: a code string
    # such as `"leakscan:allow"` is a mention in source, not an attempt at one.
    # A pattern with no scope has nothing after the colon worth showing: what is
    # glued there is the author's own text, which may be the very name the guard
    # hides (160/1410 NS8), so that head stops at the colon.
    glued = r"[^\s<>`]*" if rx in _SCOPED else r":?"
    head = re.search(r"\b" + re.escape(marker) + r"(?![^\s:])(" + glued + ")", blanked)
    if head is None:
        return
    shown = marker + (_glued_shown(head.group(1)) if rx in _SCOPED else head.group(1))
    if shown in _NOTED:
        return
    _NOTED.add(shown)
    form = f"{marker}[:<scope>]: <reason>" if rx in _SCOPED else f"{marker}: <reason>"
    print(f"allowmarker: note: allow-marker present but unparseable, so it "
          f"allows nothing: `{shown}`. Spell it `{form}` "
          f"(tools/README.md, 'Allow markers and ignore files').", file=sys.stderr)


def unparseable_seen() -> list[str]:
    """The marker heads noted as present but unparseable so far in this process."""
    return sorted(_NOTED)


def _group_of(rx: "re.Pattern[str]", group: str | None) -> str:
    """The scope group's name. A pattern `marker_rx` built remembers its own,
    and that wins over any argument, so a reader cannot ask for a group the
    pattern does not have (AM8: the two defaults disagreed, and the mismatch
    raised mid-scan on the first marked file)."""
    reg = _SCOPED.get(rx)
    if reg is not None:
        return reg[1]
    names = [g for g in ("kind", "rule") if g in rx.groupindex]
    if group in rx.groupindex:
        return group
    if len(names) != 1:
        raise ValueError("pattern has no scope group; build it with scope=")
    return names[0]


# A glued run after the marker's first colon (no space, so the author did not
# mean it as a free-text reason) that reaches a second colon: the shape of a
# scope that failed to parse. Either it has no reason (`m:allow:ipv4:`), or the
# scope holds a space or a stray character (`m:allow:email, ipv4: why`), or a
# trailing comma (`m:allow:a,: why`). `<`, `>` and the backtick end the run, so
# an HTML comment closer or a following code span is not read as a scope.
def _malformed_rx(marker: str) -> "re.Pattern[str]":
    return re.compile(r"\b" + re.escape(marker) + r":(?=[A-Za-z0-9_-])[^:<>`\n]{1,80}?:")


def is_malformed(rx: "re.Pattern[str]", text: str, m: "re.Match[str]",
                 group: str | None = None) -> bool:
    """Did match `m` of scoped pattern `rx` read a BROKEN scoped marker as an
    unscoped one? True when the match took no scope but the text at its start
    is the glued scope-then-colon shape. A well-formed scoped marker has its
    scope in the group, and an honest unscoped one (`m:allow: why`) has a space
    after the first colon, so neither is malformed."""
    reg = _SCOPED.get(rx)
    if reg is None:
        return False
    if m.group(_group_of(rx, group)):
        return False
    mal = _malformed_rx(reg[0]).match(text, m.start())
    return mal is not None


# 115/230 item 1: A SCOPE WITH NO REASON. `m:allow:relative-time` with nothing
# after it (or `-->`, a full stop, a line end: anything that cannot start a
# reason) is a scoped marker that forgot its reason. The optional scope group
# used to back off and read the scope word as an unscoped reason, so the marker
# exempted EVERY kind on its line, the opposite of "a marker with no reason
# exempts nothing". It now exempts nothing, and the reader's
# "present but unparseable" note names it. A glued scope followed by a SPACE and
# words (`m:allow:kind why`) still reads as an unscoped reason, as before: that
# is the shape an author writing a reason without its leading space produces.
def _no_reason_rx(marker: str) -> "re.Pattern[str]":
    return re.compile(r"\b" + re.escape(marker) + r":" + _SCOPE_LIST + r",?"
                      r"(?![A-Za-z0-9_,:-])[ \t]*(?:$|(?=[^ \t]))(?!" + REASON_START + r")")


def is_scope_without_reason(rx: "re.Pattern[str]", text: str, m: "re.Match[str]",
                            group: str | None = None) -> bool:
    """Did match `m` of scoped pattern `rx` read a scope with NO reason
    (`m:allow:kind`, `m:allow:a,b`) as an unscoped marker whose reason is the
    scope word? (115/230 item 1.) A well-formed scoped marker has its scope in
    the group, so it is never this."""
    reg = _SCOPED.get(rx)
    if reg is None:
        return False
    if m.group(_group_of(rx, group)):
        return False
    return _no_reason_rx(reg[0]).match(text, m.start()) is not None


def _read(rx: "re.Pattern[str]", text: str, group: str | None):
    """The first marker match that counts, or None. Code spans are blanked
    first (AM3). A malformed match (AM2) and a scope with no reason (115/230
    item 1) never count: the strict read goes on to any well-formed marker
    later on the line."""
    group = _group_of(rx, group)
    reg = _SCOPED.get(rx)
    if reg is not None and reg[0] not in text:
        return None             # cheap exit: the marker word is not on the line
    text = blank_code_spans(text)
    for m in rx.finditer(text):
        if is_malformed(rx, text, m, group) or is_scope_without_reason(rx, text, m, group):
            continue
        return m, group
    _note_unparseable(rx, text)
    return None


def scope_of(rx: "re.Pattern[str]", text: str, group: str | None = None) -> str | None:
    """The marker's scope, `""` for the unscoped form, None when there is no
    reasoned marker. Needs a `scope="one"` pattern from `marker_rx`; the group
    is the one the pattern was built with (a `group` argument is accepted for
    old callers and ignored)."""
    got = _read(rx, text, group)
    if got is None:
        return None
    m, group = got
    return m.group(group) or ""


def scopes_of(rx: "re.Pattern[str]", text: str, group: str | None = None) -> frozenset[str] | None:
    """As `scope_of` for a `scope="list"` pattern: the named scopes as a
    frozenset (empty for the unscoped form), None when there is no marker."""
    got = _read(rx, text, group)
    if got is None:
        return None
    m, group = got
    names = m.group(group)
    return frozenset(names.split(",")) if names else frozenset()


def names_no_rule(scope, known, case_sensitive: bool = False) -> bool:
    """True when a marker's scope names something outside `known` (AM10): a
    typo or a rule that does not exist, which is silently inert in the
    rule-matching scanners. `scope` is a str (`""` = unscoped, names nothing) or
    a frozenset of names; None (no marker) names nothing. Matching is
    case-insensitive on both sides by default, for the scanners whose markers
    match a rule whatever its case. A scanner that compares a marker's scope
    exactly (`secretscan`) passes `case_sensitive=True`, so a marker in the
    wrong case, which exempts nothing there, is counted as naming no rule rather
    than as a working one (160/1370 YB3)."""
    if scope is None or scope == "" or scope == frozenset():
        return False
    names = [scope] if isinstance(scope, str) else list(scope)
    if case_sensitive:
        return any(n not in known for n in names)
    low = {k.lower() for k in known}
    return any(n.lower() not in low for n in names)


def covers(scope: str | None, kind: str, kinds: frozenset[str]) -> bool:
    """Does a marker whose scope is `scope` exempt a finding of `kind`, in a
    scanner whose finding kinds are `kinds`? (`115/080`, the marker-scope half.)

    For the scanners that used to READ a scope and then ignore it, so that any
    reasoned marker exempted every kind of finding in its unit (`licenscan`,
    `sizescan`, `pointerscan`; the AM4 finding). The rule is additive, so a
    marker that exempted something before exempts exactly the same now:

      * `None` (no reasoned marker) exempts nothing;
      * `""` (the unscoped form) exempts every kind, as before;
      * a scope that NAMES one of `kinds` exempts that kind only — the new,
        narrower hatch, and the one a printed finding ID points at;
      * any other scope exempts every kind, as before. Not endorsed: it is
        the same class of widening as `115/230` item 1 (a marker that names
        too little exempts more, not less). Item 1 itself, a scope with no
        reason, is closed; this half, a REASONED marker whose scope names no
        kind, is still open on that item, because refusing it would void any
        live marker written that way.

    The rule-matching scanners (`secretscan`, `datescan`, `linkscan`,
    `leakscan`, `spellscan`) do not use this: there an unknown scope already
    exempts nothing, and that stays theirs."""
    if scope is None:
        return False
    if scope in kinds:
        return scope == kind
    return True


def is_blanket(scope: str | None, kinds: frozenset[str]) -> bool:
    """True when a marker's scope exempts EVERY kind (`covers` for all of
    `kinds`): the unscoped form, or a scope naming none of them."""
    return scope is not None and scope not in kinds


class IgnoreFileError(ValueError):
    """An ignore file granted an exemption with no reason stated anywhere."""

    def __init__(self, filename: str, entries: list[tuple[int, str]]):
        self.filename = filename
        self.entries = entries
        detail = "; ".join(f"line {n}: '{g}'" for n, g in entries)
        super().__init__(
            f"{filename}: {len(entries)} glob(s) with no stated reason — "
            f"{detail}. Every exemption states its reason where a reviewer "
            f"reads it (method/GUARDS.md): put a comment above the stanza, or "
            f"a trailing '# reason' on the line.")


# C0 controls plus DEL: what a strict loader drops from the text it ingests
# (`strip_controls`). The set `publishscan` has always stripped (C1F3 / PA4).
C0_CONTROLS_RE = re.compile(r"[\x00-\x1f\x7f]")


class StrictIgnoreFileError(ValueError):
    """A strict-form ignore file broke its one-line grammar. Carries the whole
    message, not entries: the strict loader stops at the FIRST offending line
    (`load_ignore_globs(same_line_reason=..., refuse_glued_hash=...)`)."""


def read_reasoned_parts(f: Path) -> list[tuple[int, str, str, str | None]]:
    """The grammar of `read_reasoned_lines` before its two reason places are
    merged: `(line number, entry, trailing, stanza)`. `trailing` is the text
    after the first `#` on the entry's own line (empty when none); `stanza` is
    the comment block directly above it, its lines joined by a space, or None
    when no comment block covers the entry (a blank line ends a stanza; a
    stanza of bare `#` lines is the empty string, still a block). A caller
    that records something beside the reason (G3's who and when) reads both
    places, so a trailing note never hides the stanza's reason.
    `read_reasoned_lines` is built on this, so the two cannot drift. An
    absent file reads as no entries."""
    if not f.exists():
        return []
    return reasoned_parts_from_text(
        f.read_text(encoding="utf-8", errors="replace"))


def reasoned_parts_from_text(text: str) -> list[tuple[int, str, str, str | None]]:
    """`read_reasoned_parts` over text already in hand (110/060): the one
    grammar, so the review-by reader and the glob loader cannot disagree on
    which comment block belongs to which glob."""
    out: list[tuple[int, str, str, str | None]] = []
    stanza: list[str] = []
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line:
            stanza = []
            continue
        if line.startswith("#"):
            stanza.append(line.lstrip("#").strip())
            continue
        entry, _, trailing = line.partition("#")
        entry = entry.strip()
        if not entry:
            continue
        out.append((n, entry, trailing.strip(),
                    " ".join(s for s in stanza if s) if stanza else None))
    return out


def read_reasoned_lines(f: Path) -> list[tuple[int, str, str | None]]:
    """The reason grammar every reason-required config file shares, as
    `(line number, entry, reason)` triples — `reason` is None for an entry no
    reason covers. An absent file reads as no entries.

    An entry is reasoned if it carries a trailing `# reason` (publishscan's
    form) OR sits under a comment block in its own stanza; a blank line ends a
    stanza. The entry is the text before the first `#`, stripped, so an entry
    can never itself contain `#`. Callers decide what an unreasoned entry
    costs (both current callers refuse it as a config error): this reader
    only says which entries have a reason and what it is.

    Single-sourced so `.leakscanignore` and `.leakscanbinaries` (G3) cannot
    drift apart on what "reasoned" means."""
    if not f.exists():
        return []
    return _reasoned_lines_from_text(
        f.read_text(encoding="utf-8", errors="replace"))


def _reasoned_lines_from_text(text: str) -> list[tuple[int, str, str | None]]:
    out: list[tuple[int, str, str | None]] = []
    for n, entry, trailing, stanza in reasoned_parts_from_text(text):
        # A stanza of bare `#` lines still counts as a reason block — the
        # presence test the ignore loader always made — so the text may be
        # empty while the entry is reasoned; None is reserved for "no reason".
        if trailing:
            reason: str | None = trailing
        elif stanza is not None:
            reason = stanza
        else:
            reason = None
        out.append((n, entry, reason))
    return out


def load_ignore_globs(root: Path, filename: str, *,
                      same_line_reason: bool = False,
                      refuse_glued_hash: bool = False,
                      strip_controls: bool = False,
                      file_only: bool = False) -> list[str]:
    """Globs from `<root>/<filename>`, each of which MUST carry a stated reason.

    GUARDS.md rule (c): an ignore glob is the widest allowance a scanner
    grants — a whole path, every rule, indefinitely — so it is the last place
    an unexplained exemption should be possible. (One kind of finding takes no
    glob at all: sizescan's cold-content gate on a hot-path roadmap, ruled
    "never allow it". GUARDS.md § *Acceptance*, 160/790 HX3.) A glob is reasoned if it
    carries a trailing `# reason` (publishscan's form) OR sits under a comment
    block in its own stanza. A blank line ends a stanza, so a bare glob under
    no comment at all is refused (`read_reasoned_lines` is the grammar).

    An unreasoned glob is a CONFIG ERROR, not a warning: raised as
    `IgnoreFileError`, which callers surface as exit 2 — a broken scan is not
    a pass. An absent file is not an error: no globs.

    The four keyword parameters are `publishscan`'s stricter reading (210/590;
    GA1, "Make it one module"). All default to off, so every other scanner
    reads exactly as before:

      * `same_line_reason` — the reason must sit on the glob's OWN line as a
        trailing `# reason`; a comment block above does not bind to the glob it
        happens to sit near. The first glob without one raises
        `StrictIgnoreFileError`, not `IgnoreFileError`. On its own it does not
        refuse a glued `#`: `a#b.md # r` reads as the glob `a`. Pass
        `refuse_glued_hash` with it, as `publishscan` does (160/1850 PF5).
      * `refuse_glued_hash` — a `#` with no whitespace before it is refused
        (PA3, ruled 2026-08-03): a glob cannot contain `#`, and splitting there
        would silently exempt a different path than written. Applies to any
        line that carries a `#` after a glob, in either reason mode, and raises
        `StrictIgnoreFileError` at the first such line.
      * `strip_controls` — C0 controls and DEL, and only those, are dropped
        from each line as it is read (C1F3 / PA4). C1 controls and the bidi
        override and isolate controls stay in the glob and in the error's text.
        What keeps them off a terminal is `report.broken`, which strips both
        before it prints; a caller that prints the exception itself does not
        get that (160/1850 PF6). Lines are split first, so a control character
        that `str.splitlines` treats as a break still breaks.
      * `file_only` — only a regular file, or a symlink to one, counts
        (`Path.is_file()` follows links); anything else (a directory of that
        name) reads as no globs, where the default lets the read fail
        (160/1850 PF2).
    """
    f = root / filename
    if not (f.is_file() if file_only else f.exists()):
        return []
    lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
    if strip_controls:
        lines = [C0_CONTROLS_RE.sub("", ln) for ln in lines]
    if same_line_reason or refuse_glued_hash:
        out: list[str] = []
        for n, raw in enumerate(lines, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            idx = line.find("#")
            if idx == -1:
                if same_line_reason:
                    raise StrictIgnoreFileError(
                        f"{filename}:{n}: '{line}' has no trailing '# reason' — "
                        "every exemption states its reason where a reviewer "
                        "reads it")
                out.append(line)
                continue
            if refuse_glued_hash and not line[idx - 1].isspace():
                raise StrictIgnoreFileError(
                    f"{filename}:{n}: put a space before '# reason' — a glob "
                    "may not contain '#', and a '#' glued to the glob would "
                    "silently exempt a different path than written")
            glob = line[:idx].strip()
            reason = line[idx + 1:].strip()
            if same_line_reason and not reason:
                raise StrictIgnoreFileError(
                    f"{filename}:{n}: '{glob}' has no trailing '# reason' — "
                    "every exemption states its reason where a reviewer reads it")
            out.append(glob)
        if same_line_reason:
            return out
    entries = _reasoned_lines_from_text("\n".join(lines))
    unreasoned = [(n, g) for n, g, reason in entries if reason is None]
    if unreasoned:
        raise IgnoreFileError(filename, unreasoned)
    return [g for _, g, _ in entries]


def ignored(rel: str, globs: list[str], *, case_sensitive: bool = False,
            directories: bool = True) -> bool:
    """True if repo-relative `rel` matches any glob, or sits under a glob
    treated as a directory (`g/` or `g`).

    The match is `fnmatch`, NOT gitignore (AM6), whatever an ignore file's
    header says: `*` also crosses `/` (`docs/*.md` matches `docs/sub/a.md`),
    `**` means the same as `*` (and `**/x` misses a top-level `x`), a leading
    `/` never matches, and `!` is a literal character that negates nothing. A
    glob that can never match exempts nothing, silently, so write each one as a
    path from the repo root.

    Two parameters carry `publishscan`'s narrower reading (210/590):
    `case_sensitive=True` matches with `fnmatchcase`, so one ignore file means
    the same on every host (`fnmatch` folds case on Windows only; PL7), and
    `directories=False` drops the directory-prefix form, so only a glob that
    matches the whole path exempts it."""
    match = fnmatch.fnmatchcase if case_sensitive else fnmatch.fnmatch
    return any(match(rel, g)
               or (directories and match(rel, g.rstrip("/") + "/*"))
               for g in globs)


# ------------------------------------------------------------- review-by --
#
# 110/060: a path-level deferment can carry an expiry. An optional
# `review-by: YYYY-MM-DD` in the comment attached to a glob (the stanza above
# it, or its trailing `# reason`) dates the deferment, the way an `advisory`'s
# `review-by` dates a whole check. This reader only says what the file
# declares and which dates have passed; what a lapsed date costs is the
# caller's (warn-only in its first adopter, wrapscan).

# The token: the word `review-by`, a colon, then whatever runs to the next
# space. The run is read whole and judged afterwards, so `review-by: soon`,
# `review-by: 2026-13-01` and a bare `review-by:` are each REPORTED as
# malformed, never skipped as if no date had been written.
_REVIEW_BY_RX = re.compile(r"(?<![\w-])review-by:[ \t]*(\S*)")
_ISO_DATE_RX = re.compile(r"\d{4}-\d{2}-\d{2}")


class Deferment(NamedTuple):
    """One ignore-file glob and the `review-by` its attached comment carries.

    `review_by` is the ISO date when exactly one well-formed date is declared,
    else None. `malformed` holds the unreadable token(s) when a `review-by:` is
    written but no single valid date can be read from it (a bad date, an empty
    value, or two different dates on one glob); `lapsed` is True when
    `review_by` is strictly before the date the caller judged against, the
    same comparison as a floor advisory's (`floor.Advisory.expired`).

    A LINE MARKER's deferment (part 4) is the same tuple with `path` set to
    the file the marker sits in, `line` its line there and `glob` the marker
    word (`wrapscan:allow`); an ignore-file glob's `path` is "".

    A NamedTuple, not a dataclass: other repos load this module by file
    path without registering it in `sys.modules`, and `dataclasses` looks
    the class's module up there while it builds the class (`115/470`)."""
    line: int
    glob: str
    review_by: str | None
    lapsed: bool = False
    malformed: tuple[str, ...] = ()
    path: str = ""


def _read_review_by(comment: str) -> tuple[str | None, tuple[str, ...]]:
    tokens = _REVIEW_BY_RX.findall(comment)
    good: list[str] = []
    bad: list[str] = []
    for tok in tokens:
        # A trailing full stop or comma is prose punctuation, not the date.
        tok = tok.rstrip(".,;)")
        if _ISO_DATE_RX.fullmatch(tok):
            try:
                datetime.date.fromisoformat(tok)
            except ValueError:
                bad.append(tok)
                continue
            good.append(tok)
        else:
            bad.append(tok)
    if bad:
        return None, tuple(bad)
    dates = sorted(set(good))
    if len(dates) > 1:
        return None, tuple(dates)
    return (dates[0] if dates else None), ()


def ignore_deferments(text: str, today: str | datetime.date) -> list[Deferment]:
    """Every glob in an ignore file's `text`, in file order, with the
    `review-by` its attached comment declares (or None) and whether that date
    has lapsed against `today` (a UTC date, ISO string or `date`).

    The attached comment is the stanza above the glob AND its trailing
    `# reason`, read by the same grammar as `load_ignore_globs`
    (`reasoned_parts_from_text`): a stanza's date covers every glob in it, and a
    blank line ends it. Reasons are not checked here; that is the loader's job,
    so a caller runs both."""
    today_s = today.isoformat() if isinstance(today, datetime.date) else today
    out: list[Deferment] = []
    for n, glob, trailing, stanza in reasoned_parts_from_text(text):
        comment = " ".join(c for c in (stanza or "", trailing) if c)
        by, bad = _read_review_by(comment)
        out.append(Deferment(n, glob, by, by is not None and by < today_s, bad))
    return out


def read_ignore_deferments(root: Path, filename: str,
                           today: str | datetime.date | None = None) -> list[Deferment]:
    """`ignore_deferments` over `<root>/<filename>`; an absent file is none.
    `today` defaults to the UTC clock (`_utc_today`, which tests patch)."""
    f = root / filename
    if not f.exists():
        return []
    return ignore_deferments(f.read_text(encoding="utf-8", errors="replace"),
                             today if today is not None else _utc_today())


# ------------------------------------------------------ vouched values --
#
# 320/140: an exemption that names a VALUE, for a file that can carry no marker
# (JSON has no comments) and is too much to hide behind a glob. One entry a line:
#
#     <sha256 of the exact token, 64 hex>  <path glob>  # <reason>
#
# in the reason grammar of an ignore file (a trailing `# reason`, or the comment
# stanza above), with the same optional `review-by:`. The file holds a digest,
# never the value. Which findings a value may excuse is the scanner's to say;
# this reader only says which lines are whole entries.
#
# An ignore file's unreasoned glob is a config error (exit 2). Here a line that is
# not a whole entry is REFUSED instead: it excuses nothing, so the finding it was
# written for still fires, and the scanner names the line. A refusal carries the
# line NUMBER and the fault, never the line's text: the likeliest mistake is to
# paste the value where its digest belongs, and an error message must not then
# print it into a CI log.
_DIGEST_RX = re.compile(r"[0-9A-Fa-f]{64}")
_SHORT_HEX_RX = re.compile(r"[0-9A-Fa-f]{1,63}")
_REFUSED_LABEL = "(refused entry)"


class ValueEntry(NamedTuple):
    """One whole vouched-value entry: the digest in lower case, and the glob
    it counts in (`ignored` is the match, as for an ignore file)."""
    line: int
    digest: str
    glob: str
    reason: str


def _value_fault(parts: list[str], reason: str) -> str | None:
    """Why an entry's parts are not a whole entry, or None. Never quotes them."""
    if not _DIGEST_RX.fullmatch(parts[0]):
        if _SHORT_HEX_RX.fullmatch(parts[0]):
            return (f"its digest is {len(parts[0])} characters; a whole SHA-256 "
                    "is 64")
        return "it does not start with a whole SHA-256 digest (64 hex characters)"
    if len(parts) < 2:
        return "it names no path"
    if re.search(r"\w", parts[1]) is None:
        return "its path is wildcards alone, which is no path"
    # A date is not a reason: what is left once the `review-by:` is taken out
    # must still say something.
    if re.search(r"\w", _REVIEW_BY_RX.sub("", reason)) is None:
        return "it states no reason"
    return None


def value_entries(text: str, today: str | datetime.date
                  ) -> tuple[list[ValueEntry], list[tuple[int, str]], list[Deferment]]:
    """`(entries, refused, deferments)` from a vouched-value file's `text`:
    the whole entries in file order, `(line number, fault)` for every other
    line, and each line's `review-by` as `ignore_deferments` reads it (so the
    floor line, which reads the file through that, counts the same dates). A
    deferment's `glob` is the entry's path, or a fixed label for a refused
    line: never the line's own text."""
    entries: list[ValueEntry] = []
    refused: list[tuple[int, str]] = []
    dated: list[Deferment] = []
    for (n, body, trailing, stanza), d in zip(reasoned_parts_from_text(text),
                                              ignore_deferments(text, today)):
        parts = body.split(None, 1)
        reason = " ".join(c for c in (stanza, trailing) if c)
        fault = _value_fault(parts, reason)
        if fault is None:
            entries.append(ValueEntry(n, parts[0].lower(), parts[1], reason))
        else:
            refused.append((n, fault))
        dated.append(d._replace(glob=_REFUSED_LABEL if fault else parts[1]))
    return entries, refused, dated


def read_value_entries(root: Path, filename: str,
                       today: str | datetime.date | None = None):
    """`value_entries` over `<root>/<filename>`; an absent file is three empty
    lists."""
    f = root / filename
    if not f.exists():
        return [], [], []
    return value_entries(f.read_text(encoding="utf-8", errors="replace"),
                         today if today is not None else _utc_today())


# ------------------------------------------------- review-by on a marker --
#
# 110/060 part 4: a LINE MARKER can carry the same expiry. `<guard>:allow:` is
# pure acceptance by construction, so a marker written for something meant to
# be fixed had no date. An optional `review-by: YYYY-MM-DD` in the marker's
# REASON now dates it, read by the token reader above (`_read_review_by`), so
# a marker's date and a glob's cannot be read two ways.
#
# The marker grammar is unchanged: whether a marker counts, and what it
# exempts, is decided by the marker's own reader before this runs, and this
# reader only ever looks at a marker that already counted. So a reason that
# already held the words `review-by:` keeps exactly the meaning it had; the
# most it can gain is a 🟡 report line, never a changed exemption or exit.
#
# The reason is the text from its first character to the end of that line,
# cut at the next `<word>:allow` marker head (a second marker on the line has
# its own reason) and at an HTML or C comment closer (`-->`, `*/`), so
# `<!-- wrapscan:allow: why review-by: 2027-01-31-->` reads the date. Code
# spans are blanked first, as the marker reader does (AM3): a `review-by:`
# inside backticks is a mention, not a date.
_NEXT_MARKER_RX = re.compile(r"\b[A-Za-z][\w-]*:allow(?=[:\s]|$)")
_COMMENT_CLOSE_RX = re.compile(r"-->|\*/")


def _counted_match(rx: "re.Pattern[str]", text: str):
    """The marker match the scanners' readers count on `text`, or None: the
    scoped readers' `_read` (malformed and scope-without-reason rules
    included), else `present`'s plain search over the blanked text."""
    if rx in _SCOPED:
        got = _read(rx, text, None)
        return got[0] if got is not None else None
    return rx.search(blank_code_spans(text))


def reason_of(rx: "re.Pattern[str]", text: str) -> str | None:
    """The reason of the marker `rx` counts on `text`: from its first character
    to the end of the line, code spans blanked. None when no marker counts.
    For a guard that judges what a counted reason says (`marker_review_by`, and
    `pdlistscan`'s `invented` markers)."""
    m = _counted_match(rx, text)
    if m is None:
        return None
    blanked = blank_code_spans(text)    # same length, so `m`'s offsets hold
    start = m.end() - 1                 # every pattern ends on the reason's 1st char
    end = blanked.find("\n", start)
    return blanked[start:end if end != -1 else len(blanked)]


def marker_review_by(rx: "re.Pattern[str]", text: str, skip_words: int = 0
                     ) -> tuple[str | None, tuple[str, ...]] | None:
    """`(review_by, malformed)` declared in the reason of the marker `rx`
    counts on `text`, as `_read_review_by` reads a glob's comment; None when
    no marker counts or its reason has no `review-by:` at all.

    `skip_words` says where the reason begins, for a marker whose grammar puts
    something before it: `indexscan:allow: <entry> <reason>` has the entry name
    first, so it passes 1 and the entry word is never read as a date. 0, the
    default, is the whole text after the colon."""
    if "review-by:" not in text:
        return None             # cheap exit: most marked lines carry no date
    reason = reason_of(rx, text)
    if reason is None:
        return None
    for _ in range(skip_words):
        reason = re.sub(r"^\s*\S+", "", reason, count=1)
    for cut in (_NEXT_MARKER_RX, _COMMENT_CLOSE_RX):
        hit = cut.search(reason)
        if hit is not None:
            reason = reason[:hit.start()]
    by, bad = _read_review_by(reason)
    if by is None and not bad:
        return None
    return by, bad


def record_marker_deferment(into: list, rx: "re.Pattern[str]", text: str,
                            path: str, line: int,
                            today: str | datetime.date | None = None,
                            skip_words: int = 0) -> None:
    """Append to `into` the `Deferment` a counted line marker's `review-by`
    declares (110/060 part 4), once per (path, line). A scanner calls this
    where its reader has just counted a marker, with the file and line it is
    reading, and reports `into` beside its ignore-file deferments. Changes no
    result: warn-only, like the glob form. `skip_words` is
    `marker_review_by`'s: the words of the marker's grammar before its reason."""
    got = marker_review_by(rx, text, skip_words)
    if got is None:
        return
    if any(d.path == path and d.line == line for d in into):
        return
    by, bad = got
    today_d = today or _utc_today()
    today_s = today_d.isoformat() if isinstance(today_d, datetime.date) else today_d
    into.append(Deferment(line, _MARKER_OF.get(rx, "allow-marker"), by,
                          by is not None and by < today_s, bad, path))


def record_text_marker_deferments(into: list, rx: "re.Pattern[str]", text: str,
                                  path: str, first_line: int = 1,
                                  today: str | datetime.date | None = None
                                  ) -> None:
    """`record_marker_deferment` over every line of a multi-line `text`, which
    starts at `first_line` of `path`: for a scanner whose marker exempts a
    block (a doc section, a bullet, a list item) rather than one line, so the
    entry names the line the marker is on. Warn-only; changes no result."""
    if "review-by:" not in text:
        return                  # cheap exit: most blocks carry no date
    for off, line in enumerate(text.split("\n")):
        record_marker_deferment(into, rx, line, path, first_line + off, today)


def marker_deferment_lines(deferments: list[Deferment],
                           today: str | datetime.date | None = None
                           ) -> list[str]:
    """`deferment_lines` for a scanner with no ignore file (110/060 part 4):
    nothing at all while no marker carries a date, so a tree with none prints
    what it always did; once one does, the same one count line and 🟡 lines as
    every other scanner, each naming the file its marker sits in."""
    if not deferments:
        return []
    return deferment_lines("", deferments, today)


def deferment_lines(filename: str, deferments: list[Deferment],
                    today: str | datetime.date | None = None) -> list[str]:
    """The warn-only report for a scanner's human output: one stable count line,
    known zeros printed, then one 🟡 line per lapsed or malformed date.

    `  deferments: N deferment(s) with review-by · M lapsed · K malformed`.
    Warn-only by design in this slice (110/060): the line changes no exit
    status, so a child running the floor at @main is never blocked by it."""
    # A glob is text a pull request can land: echo it through the one shared
    # neutraliser (160/790 HX2). Imported here, so the rest of this module
    # keeps needing nothing but the standard library.
    import report
    _printable = report.safe_text
    dated = [d for d in deferments if d.review_by is not None]
    lapsed = [d for d in dated if d.lapsed]
    bad = [d for d in deferments if d.malformed]
    out = [f"  deferments: {len(dated)} deferment(s) with review-by · "
           f"{len(lapsed)} lapsed · {len(bad)} malformed"]
    today_d = today or _utc_today()
    today_s = today_d.isoformat() if isinstance(today_d, datetime.date) else today_d
    def where(d: Deferment) -> str:
        # A glob names its ignore file and quotes the glob; a line marker
        # (part 4) names the file it sits in and the marker word.
        if d.path:
            return f"{_printable(d.path)}:{d.line} {_printable(d.glob)}"
        return f"{filename}:{d.line} '{_printable(d.glob)}'"

    for d in lapsed:
        days = (datetime.date.fromisoformat(today_s)
                - datetime.date.fromisoformat(d.review_by)).days
        # Worded as the floor line words an expired advisory (`floor._days_over`).
        over = "1 day over" if days == 1 else f"{days} days over"
        out.append(f"    🟡 {where(d)} review-by {d.review_by} LAPSED ({over})")
    for d in bad:
        shown = ", ".join(f"'{_printable(t)}'" for t in d.malformed)
        out.append(f"    🟡 {where(d)} review-by "
                   f"unreadable: {shown} (write one YYYY-MM-DD date)")
    return out


def deferment_report(filename: str, deferments: list[Deferment]) -> str:
    """`deferment_lines` joined for a scanner's human output (110/060): the
    one call every ignore-file scanner makes after its `suppressed:` line."""
    return "\n".join(deferment_lines(filename, deferments))


def deferment_report_multi(sources: list[tuple[str, list[Deferment]]]) -> str:
    """`deferment_report` for a scanner with more than one dated file
    (`leakscan`: `.leakscanignore` and `.leakscanbinaries`): ONE count line
    over every file, then each file's 🟡 lines, each naming its file."""
    parts = [deferment_lines(name, ds) for name, ds in sources]
    dated = sum(1 for _, ds in sources for d in ds if d.review_by is not None)
    lapsed = sum(1 for _, ds in sources for d in ds if d.lapsed)
    bad = sum(1 for _, ds in sources for d in ds if d.malformed)
    head = (f"  deferments: {dated} deferment(s) with review-by · "
            f"{lapsed} lapsed · {bad} malformed")
    return "\n".join([head] + [ln for p in parts for ln in p[1:]])


def deferments_dict(deferments: list[Deferment],
                    filename: str | None = None) -> list[dict]:
    """The JSON surface: one object per glob that declares a review-by, read
    well or not, so a later slice (the floor line, the fleet board) reads the
    same facts the human line prints. A scanner with several dated files names
    the file in each object (`filename`); one with a single file need not. A
    line marker's object (part 4) always names its `file` and carries
    `marker` (the marker word) where a glob's carries `glob`."""
    out = []
    for d in deferments:
        if d.review_by is None and not d.malformed:
            continue
        if d.path:
            # A line marker (part 4): its own file, and `marker` for `glob`.
            out.append({"file": d.path, "line": d.line, "marker": d.glob,
                        "review_by": d.review_by, "lapsed": d.lapsed,
                        "malformed": list(d.malformed)})
            continue
        o = {"line": d.line, "glob": d.glob, "review_by": d.review_by,
             "lapsed": d.lapsed, "malformed": list(d.malformed)}
        out.append({"file": filename, **o} if filename is not None else o)
    return out


# ---------------------------------------------------- deferment summary --
#
# What the FLOOR LINE and the FLEET BOARD read (110/060 part 2). Neither runs
# the scanners' `--json` for this: the floor line streams a scanner's own
# output, and the board reads a child's files off a checkout or the default
# branch without running anything. Both read the ignore file the scanner
# reads, through the one parser above, so the line a scanner prints, the floor
# note and the board row cannot come to disagree about a date.

# Check name -> the ignore file(s) that check reads. Pinned from both sides by
# `test_ignore_deferments.py`: it fails when a scanner's own file name moves
# and this map does not.
DEFERMENT_FILES: dict[str, tuple[str, ...]] = {
    "conflictscan": (".conflictscanignore",),
    "datescan": (".datescanignore",),
    "indexscan": (".indexscanignore",),
    "leakscan": (".leakscanignore", ".leakscanbinaries"),
    "licenscan": (".licenscanignore",),
    "linkscan": (".linkscanignore",),
    "pathscan": (".pathscanignore",),
    "secretscan": (".secretscanignore", ".secretscanvalues"),
    "sizescan": (".sizescanignore",),
    "spellscan": (".spellscanignore",),
    "stampscan": (".stampscanignore",),
    "wrapscan": (".wrapscanignore",),
}


def deferment_summary(deferments: list[Deferment],
                      today: str | datetime.date | None = None) -> dict:
    """One check's deferments as a flat, always-complete dict, known zeros
    kept so a `--json` consumer's field set is the same on every run:

    `dated` (globs with one well-formed review-by), `lapsed`, `malformed`,
    `longest_days_over` (the oldest lapsed date's age in days, 0 if none) and
    `next_review_by` (the soonest date not yet lapsed, "" if none)."""
    today_d = today or _utc_today()
    today_s = today_d.isoformat() if isinstance(today_d, datetime.date) else today_d
    dated = [d for d in deferments if d.review_by is not None]
    lapsed = [d for d in dated if d.review_by < today_s]
    live = sorted(d.review_by for d in dated if d.review_by >= today_s)
    over = max(((datetime.date.fromisoformat(today_s)
                 - datetime.date.fromisoformat(d.review_by)).days
                for d in lapsed), default=0)
    return {"dated": len(dated), "lapsed": len(lapsed),
            "malformed": sum(1 for d in deferments if d.malformed),
            "longest_days_over": over,
            "next_review_by": live[0] if live else ""}


def merge_deferment_summaries(parts: list[dict]) -> dict:
    """Combine per-file summaries (leakscan's two files) into one."""
    nxt = sorted(p["next_review_by"] for p in parts if p["next_review_by"])
    return {"dated": sum(p["dated"] for p in parts),
            "lapsed": sum(p["lapsed"] for p in parts),
            "malformed": sum(p["malformed"] for p in parts),
            "longest_days_over": max((p["longest_days_over"] for p in parts),
                                     default=0),
            "next_review_by": nxt[0] if nxt else ""}


def deferment_problem(summary: dict, name: str = "") -> str:
    """The 🟡 words for a summary with a lapsed or unreadable date, "" when it
    has neither; `name` leads it on the board, where several checks share a
    row. Warn-only (110/060 part 2): shared by the floor line and the
    fleet board so the two spell it the same."""
    bits: list[str] = []
    if summary["lapsed"]:
        n = summary["longest_days_over"]
        age = ("today" if n < 1 else "1 day over" if n == 1
               else f"{n} days over")
        bits.append(f"{summary['lapsed']} lapsed (longest {age})")
    if summary["malformed"]:
        bits.append(f"{summary['malformed']} unreadable review-by")
    if not bits:
        return ""
    lead = f"{name} deferments" if name else "deferments"
    return f"🟡 {lead}: {', '.join(bits)} — warning only"


def deferment_summary_for(check: str, read, today: str | None = None) -> dict:
    """The merged summary for `check`, reading each of its ignore files with
    `read(filename) -> text | None` (None: absent or unreadable, both read as no
    deferments here: the scanner reports its own unreadable file). A check with
    no ignore file in `DEFERMENT_FILES` returns the all-zero summary."""
    today = today or _utc_today().isoformat()
    parts = []
    for fn in DEFERMENT_FILES.get(check, ()):
        try:
            text = read(fn)
        except (OSError, UnicodeError):
            text = None
        parts.append(deferment_summary(
            ignore_deferments(text, today) if text else [], today))
    return merge_deferment_summaries(parts) if parts else deferment_summary([], today)


# ---------------------------------------------------------------- census --
#
# `python3 tools/allowmarker.py --census [--root DIR]` lists every malformed
# scoped marker (the AM2 shape) in a tree, so a repo can find and fix its own;
# each exempts nothing. Read-only; exit 0 either way (it reports; the scan is
# what moves).

_SCOPED_MARKER_WORDS = ("leakscan", "secretscan", "spellscan", "linkscan",
                        "datescan", "pathscan", "licenscan", "sizescan",
                        "pointerscan", "reviewscan", "indexscan")
_CENSUS_RX = re.compile(r"\b(?:" + "|".join(_SCOPED_MARKER_WORDS) + r"):allow(?=:)")
# leakscan alone takes a comma-joined list; every other scoped scanner takes one.
_GOOD_TAIL_LIST_RX = re.compile(r":" + _SCOPE_LIST + r":" + SEP_SAME_LINE + REASON_START)
_GOOD_TAIL_ONE_RX = re.compile(r":" + _SCOPE_ONE + r":" + SEP_SAME_LINE + REASON_START)


# Text that opens before a marker and has not closed: a string in code, or a code
# span that wraps to the next line. An apostrophe inside a word opens nothing.
_OPENERS = (re.compile(r'"'), re.compile(r"`"), re.compile(r"(?<!\w)'|'(?!\w)"))


def _is_probable_mention(before: str) -> bool:
    """Is a marker after `before` probably quoted, not meant (160/1190 SML2,
    SML7)? A label for the census reader; no scanner asks this."""
    return any(len(rx.findall(before)) % 2 for rx in _OPENERS)


def census_line(line: str) -> list[tuple[str, bool]]:
    """The malformed scoped-marker heads on `line` (code spans blanked first,
    as the readers do): glued scope-then-colon with no valid scoped reason. Each
    with whether it is probably a mention."""
    line = blank_code_spans(line)
    out: list[tuple[str, bool]] = []
    for m in _CENSUS_RX.finditer(line):
        tail = line[m.end():]
        good = _GOOD_TAIL_LIST_RX if m.group(0).startswith("leakscan:") else _GOOD_TAIL_ONE_RX
        if good.match(tail):
            continue
        mal = re.compile(r":(?=[A-Za-z0-9_-])[^:<>`\n]{1,80}?:").match(tail)
        if mal:
            out.append((m.group(0) + mal.group(0),
                        _is_probable_mention(line[:m.start()])))
    return out


def _shown_head(head: str) -> str:
    """A census head as printed: the marker word and up to `_NOTE_HEAD_LEN`
    characters after it, anything unprintable as `?`. The rest is the author's
    own text, which may hold a control character or a secret (SML1)."""
    keep = head.index(":allow") + len(":allow") + _NOTE_HEAD_LEN
    shown = re.sub(r"[^\x20-\x7e]", "?", head[:keep])
    return shown + ("…" if len(head) > keep else "")


CENSUS_LISTED_CAP = 20
CENSUS_MAX_BYTES = 3_000_000   # a file over this is not read by the census (350/020 item 7)


def census(root: Path, not_read: list[tuple[str, str]] | None = None,
           by_glob: list[str] | None = None) -> list[tuple[str, int, str, bool]]:
    """The malformed scoped markers in a tree: path, line, head, and whether it is
    probably a mention. A file the census does not read (over
    `CENSUS_MAX_BYTES`, or unreadable) is appended to `not_read`, when given, as
    `(path, why)`: it was skipped, and the caller says so. A marker in a file its
    own scanner is told to ignore can exempt nothing there, so it is left out and
    its path appended to `by_glob`."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import filewalk
    globs: dict[str, list[str]] = {}
    for name in _SCOPED_MARKER_WORDS:
        try:
            globs[name] = load_ignore_globs(root, f".{name}ignore")
        except (OSError, ValueError):
            globs[name] = []        # the scanner itself refuses this file
    found: list[tuple[str, int, str, bool]] = []
    for f in filewalk.walk_files(root, {".git", "node_modules", "__pycache__"}):
        rel = f.relative_to(root).as_posix()
        try:
            if f.stat().st_size > CENSUS_MAX_BYTES:
                if not_read is not None:
                    not_read.append((rel, "over 3 MB"))
                continue
            raw = f.read_bytes()
        except OSError:
            if not_read is not None:
                not_read.append((rel, "unreadable"))
            continue
        if b"\0" in raw[:4096] or b":allow" not in raw:
            continue
        for n, line in enumerate(raw.decode("utf-8", "replace").splitlines(), 1):
            if ":allow" in line:
                for head, mention in census_line(line):
                    if ignored(rel, globs[head.split(":", 1)[0]]):
                        if by_glob is not None:
                            by_glob.append(rel)
                    else:
                        found.append((rel, n, head, mention))
    return found


def main(argv: list[str] | None = None) -> int:
    import argparse
    ap = argparse.ArgumentParser(
        prog="allowmarker",
        description="List malformed scoped allow-markers in a tree (read-only).")
    ap.add_argument("--census", action="store_true", required=True,
                    help="list malformed scoped markers")
    ap.add_argument("--root", default=".")
    args = ap.parse_args(argv)
    skipped: list[tuple[str, str]] = []
    by_glob: list[str] = []
    rows = census(Path(args.root).resolve(), skipped, by_glob)
    import report       # `census` has put this directory on the path
    for rel, n, head, mention in rows:
        print(f"{report.safe_text(rel)}:{n}: {_shown_head(head)}"
              + ("  (probably a mention: inside a quote or an open code span)"
                 if mention else ""))
    # Always printed, zero included: a census that skipped nothing says so, and
    # one that skipped files names them, so a count of none is never a guess.
    shown = "; ".join(f"{report.safe_text(rel)} ({why})"
                      for rel, why in skipped[:CENSUS_LISTED_CAP])
    more = (f"; and {len(skipped) - CENSUS_LISTED_CAP} more"
            if len(skipped) > CENSUS_LISTED_CAP else "")
    print(f"allowmarker: {len(skipped)} file(s) not read (over "
          f"{CENSUS_MAX_BYTES // 1_000_000} MB or unreadable)"
          + (f": {shown}{more}" if skipped else ""))
    print(f"allowmarker: {len(rows)} malformed scoped marker(s); each exempts "
          f"nothing · {sum(1 for r in rows if r[3])} probably a mention · "
          f"{len(by_glob)} more in files their scanner ignores")
    return 0


if __name__ == "__main__":
    sys.exit(main())
