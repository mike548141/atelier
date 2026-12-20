#!/usr/bin/env python3
"""linkscan — the mechanical check that atelier's internal links resolve.

atelier's whole architecture is "thin anchor, fat pointer" (PROPAGATION.md): a
child inlines a safety floor and *points up* to the canonical doctrine; a doc
states a bearing and *points* to the case-law. That design is only as sound as
its pointers. A relative link that 404s — a renamed file, a moved doc, a typo'd
anchor — is a silent hole in the doctrine graph: the reader is told "see X" and X
isn't there. Intent doesn't catch that; a machine does. This is the machine.

Scope, deliberately narrow (a broad flaky tool is worse than a sharp honest one):

  * INTERNAL links only. `[text](path)` and `![alt](path)` whose destination is a
    relative or root-relative path. External schemes (http, https, mailto, tel,
    ftp…) and protocol-relative `//host` are SKIPPED — verifying them means the
    network, which is flaky, slow, and a different tool's job.

  * REFERENCE-STYLE links, checked at their DEFINITION (`[label]: dest`) rather
    than at their usages. CommonMark's whole reference family — full
    `[text][ref]`, collapsed `[ref][]`, shortcut `[ref]` and image `![alt][ref]`
    — routes through one definition line, so validating definitions covers every
    usage form at once. It also dodges the hazard of the obvious alternative: a
    shortcut-form matcher fires on ordinary prose (`[square brackets]`,
    `arr[0]`, a citation `[1]`). Until 2026-08-23 the whole family was invisible
    — not unresolved, never *extracted* — and a file whose only broken links
    were reference-style reported "every internal link resolves" at exit 0
    (roadmap `020/320`). The residue a definition-only check leaves is the
    **undefined label**: `[text][nope]` with no `[nope]:` line renders as
    literal text rather than a link, and nothing here notices. Named as a limit
    rather than chased, because chasing it needs the usage matcher this design
    exists to avoid. Footnote definitions (`[^1]: …`) are not link definitions
    and are skipped.

  * FILE existence — the destination path must resolve to a real file or dir,
    relative to the linking file (or the repo root for a leading `/` — GitHub
    resolves those against the repository root too). The on-disk name must match
    the link's case exactly (a case-insensitive local filesystem hides a
    mismatch that a case-sensitive host 404s), and the target must live inside
    the scan root (GitHub cannot serve anything above the repository root).

  * ANCHOR existence — for a `#fragment` into a Markdown file (or same-file), the
    fragment must match a heading anchor **exactly** — GitHub fragment matching
    is exact, so `#A-Section` does not reach `#a-section`. Both ATX (`#`) and
    setext (underline `===`/`---`) headings mint anchors. `#L42`-style line
    anchors are line references, not headings, and are skipped. Anchors into
    non-Markdown targets aren't validated (nothing to validate against).

Links inside fenced (``` ```) or inline (`` `…` ``) code are ignored — they are
examples, not live pointers. Wiki-style `[[name]]` memory links are NOT Markdown
links (no `](`) and are out of scope by design.

Exit codes (fail-safe — anything but a clean scan is non-zero):
  0  clean
  1  broken link(s) found
  2  usage / config error (a broken scan is NOT a pass)

Zero third-party dependencies; stdlib only, so a peer who adopts atelier can run
it with the system python3 and no install — and CI needs nothing but Python.
"""

from __future__ import annotations

import argparse
import codecs
import fnmatch
import json
import os
import re
import sys
import unicodedata
from dataclasses import dataclass, field, asdict
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import filewalk  # noqa: E402
import allowmarker  # noqa: E402
import report  # noqa: E402
import estate  # noqa: E402
from fence import Fence  # noqa: E402

# A line carrying this marker is intentionally exempt (e.g. a deliberately
# dangling pointer in a doc, or a template placeholder). Keep the reason on the
# same line so the exemption is self-documenting and greppable.
ALLOW_MARKER = "linkscan:allow"

ALLOW_RX = allowmarker.marker_rx(ALLOW_MARKER, scope="one", group="rule")


def parse_allow(line: str) -> str | None:
    """The scope of the line's allow-marker, or None if it carries none.

    `""` means every rule on the line; a rule name means just that one. A
    marker with no reason returns None — it is a mention, not an exemption
    (`method/GUARDS.md`, rule c)."""
    return allowmarker.scope_of(ALLOW_RX, line, "rule")


# 110/120 — the run-wide cap on fully built findings, reused from leakscan /
# secretscan / conflictscan (020/380) rather than re-derived: each held
# `Finding` costs on the order of 1 KiB, so ~50 MiB of findings regardless
# of input size. Past it a finding is COUNTED (`Tally.findings_over_cap`),
# never dropped silently, and the true total is `len(findings) + over_cap`.
MAX_MATERIALIZED_FINDINGS = 50_000


@dataclass
class Tally:
    """What the scan removed AFTER finding it — rule (b) of `method/GUARDS.md`.

    A guard that subtracts silently prints the same clean tick for "nothing
    matched" and "everything matched and was exempted"."""
    by_marker: dict[str, int] = field(default_factory=dict)
    files_by_glob: int = 0
    # 110/120 — see MAX_MATERIALIZED_FINDINGS.
    findings_over_cap: int = 0
    # 160/480 AM10: allow-markers whose scope names a rule that does not
    # exist, which are silently inert (the finding they were written for still
    # reports). Counted so a typo is visible on a clean run too.
    unknown_scope_markers: int = 0
    # 115/130 coverage: Markdown files opened as link sources, and the internal
    # links evaluated in them, so a tree that held no links reads differently
    # from a tree whose links all resolve.
    files_opened: int = 0
    links_checked: int = 0
    # 110/060 - the `review-by` dates `.linkscanignore`'s globs declare
    # (`allowmarker.read_ignore_deferments`). A lapsed or unreadable date
    # WARNS and never blocks.
    deferments: list = field(default_factory=list)
    # 110/060 part 4 - the `review-by` dates a counted line marker's reason
    # declares (`allowmarker.record_marker_deferment`); warn-only, like the
    # glob form, and reported on the same `deferments:` line.
    marker_deferments: list = field(default_factory=list)
    _materialized: int = field(default=0, repr=False, compare=False)

    def deferment_report(self) -> str:
        return allowmarker.deferment_report(
            IGNORE_FILE, self.deferments + self.marker_deferments)

    def coverage(self) -> str:
        return report.coverage_line(self.files_opened, self.links_checked,
                                    unit="internal link(s) checked",
                                    noun="Markdown file(s) opened",
                                    units_what="links")

    @property
    def marker_total(self) -> int:
        return sum(self.by_marker.values())

    def accepted_parts(self) -> list[tuple[int, str]]:
        """What the scan met and then excused by a mechanism the repo wrote
        down (020/040): allow-markers and `.linkscanignore` globs. Not inert
        markers (they excuse nothing) and not coverage gaps."""
        return report.marker_glob_parts(self.marker_total, self.files_by_glob,
                                        IGNORE_FILE)

    def take_finding_slot(self) -> bool:
        """True if a finding may still be fully built and held; False once
        the run-wide cap is reached, in which case it is counted in
        `findings_over_cap` instead and the caller builds nothing."""
        if self._materialized < MAX_MATERIALIZED_FINDINGS:
            self._materialized += 1
            return True
        self.findings_over_cap += 1
        return False

    def note_marker(self, rule: str) -> None:
        self.by_marker[rule] = self.by_marker.get(rule, 0) + 1

    def note_unknown_scope(self) -> None:
        self.unknown_scope_markers += 1

    def summary(self) -> str:
        """One stable line, known zeros printed, so two runs compare. The
        over-cap count prints every run, 0 included, exactly as leakscan,
        secretscan and conflictscan do (the field set never varies)."""
        return report.suppressed_line(
            [f"{self.marker_total} by allow-marker",
             f"{self.files_by_glob} file(s) by .linkscanignore",
             report.cap_part(self.findings_over_cap, MAX_MATERIALIZED_FINDINGS),
             f"{self.unknown_scope_markers} marker(s) naming no rule"],
            breakdown=self.by_marker)


# Only these extensions are parsed for links and headings; everything else is a
# link *target* (checked for existence) but never a *source*.
MARKDOWN_SUFFIXES = {".md", ".markdown"}

# Paths never worth walking. Hardcode-skip ONLY names that are never
# human-authored prose — VCS, dependency, and tool-cache dirs. Ambiguous names
# a content dir can legitimately share (`build`, `dist`) are DELIBERATELY absent:
# atelier's own `docs/build/` is a first-class doctrine layer, and skipping it by
# name silently masked 14 files from every whole-tree scan — a false negative,
# linkscan's cardinal sin. The tool cannot tell "build output" from "content
# named build" by name alone, so it must not guess; a repo with a real
# build-output dir names it in `.linkscanignore` (one line). Over-scanning a
# generated dir is cheap; masking a doctrine layer is not.
SKIP_DIR_NAMES = {".git", "node_modules", "__pycache__", ".venv", "venv",
                  ".mypy_cache", ".ruff_cache", ".pytest_cache",
                  ".idea", ".vscode"}

# A URI scheme (http:, mailto:, tel:…) or a protocol-relative //host prefix:
# not our link to check.
_SCHEME = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.\-]*:|//)")

# `#L12` or `#L12-L20`: a GitHub line reference into source, not a heading.
_LINE_ANCHOR = re.compile(r"^L\d+(?:-L\d+)?$")

# An inline Markdown link/image destination: `](dest)` or `](dest "title")`,
# where dest is either <bracketed> (may hold spaces) or a bare run of non-space
# chars allowing one level of balanced parens (`a(1).md` is a legal filename).
_LINK = re.compile(
    r"!?\]\(\s*(<[^>]*>|(?:[^()\s]|\([^()\s]*\))+)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)")

# A link reference definition: up to three spaces of indent, `[label]:`, the
# destination, and an OPTIONAL quoted or parenthesised title — then end of line.
#
# THE END ANCHOR IS THE WHOLE GUARD, and it is why this cannot be loosened
# casually. CommonMark says a definition's title must be quoted or in parens, so
# anchoring at `$` is what keeps ordinary prose out: `[note]: this is prose`
# leaves `is prose` unmatched and correctly fails to be a definition, while
# `[note]: word` — one bare token, indistinguishable from a real definition —
# is one. That is the same trade the rest of this tool takes: a shape that
# cannot be told apart from a link IS treated as a link, and the allow-marker
# is the hatch.
#
# A label starting with `^` is a FOOTNOTE definition (`[^1]: text`), not a link
# definition — GitHub's extension, and its body is prose. Excluded at the label
# so a one-word footnote cannot be read as a path.
_LINK_DEF = re.compile(
    r"^ {0,3}\[(?!\^)([^\]]+)\]:\s*"
    r"(<[^>]*>|\S+)"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^()]*\)))?\s*$")

# An ATX heading line: leading #'s then the text (trailing #'s stripped).
_ATX = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")

# A setext underline (`===` / `---`), and a line that cannot be the heading
# *text* above one (list/quote/table/heading/rule shapes — conservative: a
# skipped setext heading costs at worst one allow-marker on an exotic link).
_SETEXT_UNDERLINE = re.compile(r"^ {0,3}(=+|-+)\s*$")
_NOT_SETEXT_TEXT = re.compile(r"^\s*(?:[#>|]|[-*+]\s|\d+[.)]\s)")


# BP4 (160/640): the finding cap counts findings, and a held finding carried
# its whole destination (target, and again in detail and suggest), so 1,200
# findings of 50 KB links held 610 MiB. Clipped, the cap's ~1 KiB-per-finding
# premise holds; no real link is near this length.
MAX_HELD_TEXT_CHARS = 512


def clip_held(text: str) -> str:
    """`text` cut to `MAX_HELD_TEXT_CHARS`, saying how much was cut."""
    if len(text) <= MAX_HELD_TEXT_CHARS:
        return text
    return f"{text[:MAX_HELD_TEXT_CHARS]}…(+{len(text) - MAX_HELD_TEXT_CHARS} chars)"


@dataclass
class Finding:
    path: str          # the linking Markdown file (repo-relative)
    line: int
    kind: str          # "missing-file" | "missing-anchor" | "outside-root"
    target: str        # the raw link destination, as written, clipped
    detail: str        # human hint at what's missing, clipped
    suggest: str = ""  # a computed replacement path, or "" when none is certain

    def __post_init__(self) -> None:
        self.target = clip_held(self.target)
        self.detail = clip_held(self.detail)
        self.suggest = clip_held(self.suggest)


def slugify(heading: str) -> str:
    """GitHub's heading-anchor slug: strip inline formatting, lowercase, drop
    punctuation (keeping word chars, spaces, hyphens), spaces→hyphens. Good
    enough for the ATX headings atelier writes; deliberately not a full CommonMark
    renderer (an exotic heading that mis-slugs costs one `linkscan:allow`)."""
    text = heading.strip()
    # Unwrap the commonest inline formatting so `` `foo` `` / `**foo**` /
    # `[foo](x)` slug to their visible text, matching GitHub. Underscores are
    # emphasis only when they flank a word (`_emph_`); a literal `snake_case`
    # keeps its underscores — GitHub's slugs keep them too (`\w` covers `_`).
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"(?<!\w)_+([^_]+?)_+(?!\w)", r"\1", text)
    text = re.sub(r"[*~]", "", text)
    text = text.lower()
    text = re.sub(r"[^\w\s\-]", "", text, flags=re.UNICODE)
    text = text.replace(" ", "-")
    return text


def _content_lines(text: str):
    """Yield (lineno, line) for lines outside fenced code blocks, from an
    in-memory string — the shape direct-string tests and the `heading_slugs`/
    `iter_links` string API use. Real files scanned from disk go through
    `_iter_file_content_lines` instead (020/380), which produces the same
    shape without ever holding the whole file at once."""
    state = Fence()
    for lineno, line in enumerate(text.splitlines(), start=1):
        if state.is_text(line):
            yield lineno, line


# Streaming-read tuning (020/380, reusing 020/370's WINDOWING shape — see
# `tools/secretscan.py`'s identical mechanism). Every constant is a FIXED
# size, independent of the file or tree being scanned: peak memory for
# reading ANY one file is bounded by `LINE_WINDOW_BYTES + LINE_WINDOW_OVERLAP`,
# never by the file's own size. Duplicated here rather than imported because
# each guard's reader carries something different (the window and overlap,
# fenced-code state here) - see `filewalk`'s docstring for what IS shared.
# This tool imports only the stdlib and `filewalk`, `allowmarker`, `report`
# and `estate`
# beside it, so those travel with it (160/730 RT5).
#
# The WINDOW SIZE itself is grounded in THIS tool's own shapes, not copied
# from secretscan's number: secretscan's 4 MiB accounts for a large NAMED
# credential token (a JWT can run to a few KiB, generously multiplied).
# linkscan has no equivalent long-token shape — a link destination, an
# anchor, and a heading are all, by construction, well under a few hundred
# bytes; nothing this tool matches (`_LINK`, `_LINK_DEF`, `_ATX`) is
# open-ended the way a credential is. 256 KiB is already 1000x more
# generous than any real line this format produces. It also keeps the
# per-window footprint small enough that an adversarial file with MANY
# overlong lines does not compound allocator overhead across windows —
# measured while building this fix: a 4 MiB window showed ~76 MB of growth
# between an 8 MiB and a 32 MiB single-line file (repeated large
# allocations retaining fragmented heap, not a single unbounded hold); a
# 256 KiB window showed ~1 MB of growth over the same comparison.
READ_CHUNK_BYTES = 1 * 1024 * 1024        # raw bytes read from disk at a time
LINE_WINDOW_BYTES = 256 * 1024            # a physical line longer than this
                                          # is scanned in WINDOWS instead
LINE_WINDOW_OVERLAP = 4 * 1024            # carried from one window into the
                                          # next so a match straddling the
                                          # cut is still whole in one of them
# Every line end `str.splitlines()` honours, `\r\n` as one, so a file read
# from disk splits as `_content_lines` splits a string. The reader split on
# `\n` alone, so a lone-CR file was one line and one allow marker on it
# exempted the whole file (BP2, 160/640).
_LINE_END = re.compile("\r\n|[\n\r\x0b\x0c\x1c\x1d\x1e\x85\u2028\u2029]")


def _iter_file_content_lines(path: Path):
    """Yield (lineno, line) for lines outside fenced code blocks: the windows
    of `_iter_file_content_windows` without their offsets."""
    for lineno, line, _base in _iter_file_content_windows(path):
        yield lineno, line


def _iter_file_content_windows(path: Path):
    """Yield (lineno, line, base) for lines outside fenced code blocks, where
    `base` is where this text starts in its physical line (0 but for the
    second and later windows of an over-long line; 160/370 BL3), reading
    `path` in fixed-size chunks so peak memory is bounded by a constant
    regardless of the file's total size or its longest line (020/380;
    mirrors secretscan's 020/370 fix). Replaces the old whole-file
    `read_text()` -> `text.splitlines()`, which held the file's content and
    its full line list at once — unbounded for a large enough single file.

    Lines end where `str.splitlines()` ends them (`_LINE_END`), as
    `_content_lines` does on a string (BP2).

    STATED RESIDUAL: a physical line longer than `LINE_WINDOW_BYTES` is
    scanned in overlapping windows, and a link/anchor destination over
    `LINE_WINDOW_OVERLAP` long, or one whose syntax straddles a window cut
    beyond the overlap, could be missed — the same trade secretscan's reader
    makes. Code-span state is carried from one window to the next
    (`_iter_links_from_lines`, BP3), so a cut inside a span no longer blanks
    the links after it; a code span longer than the overlap that crosses a
    window end is the residual there. Every window is still scanned as
    content (or as fenced, per `fence.Fence`).

    Fence transitions are evaluated only on a physical line's FIRST window —
    see `tools/fence.py` for why that misses nothing."""
    state = Fence()
    decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")
    lineno = 1
    pending = ""
    first_window_of_line = True
    base = 0

    def drain(final: bool):
        # Yield every whole line in `pending` and drop it. Walk an offset
        # forward and cut `pending` once: the old per-line
        # `pending = pending[nl + 1:]` re-copied the remainder for every
        # line, quadratic in lines-per-chunk (110/120). A `\r` at the very
        # end waits for the next chunk unless `final`: it may be half of
        # a `\r\n`.
        nonlocal pending, lineno, first_window_of_line, base
        start = 0
        while True:
            m = _LINE_END.search(pending, start)
            if m is None:
                break
            if (not final and m.end() == len(pending)
                    and pending[m.start()] == "\r"):
                break
            line = pending[start:m.start()]
            start = m.end()
            is_content = (state.is_text(line) if first_window_of_line
                         else not state.open)
            if is_content:
                yield lineno, line, base
            lineno += 1
            first_window_of_line = True
            base = 0
        if start:
            pending = pending[start:]

    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(READ_CHUNK_BYTES)
            if not chunk:
                break
            pending += decoder.decode(chunk)
            yield from drain(False)
            if len(pending) >= LINE_WINDOW_BYTES:
                is_content = (state.is_text(pending) if first_window_of_line
                             else not state.open)
                if is_content:
                    yield lineno, pending, base
                # The next window opens with this one's last OVERLAP chars.
                base += len(pending) - LINE_WINDOW_OVERLAP
                pending = pending[-LINE_WINDOW_OVERLAP:]
                first_window_of_line = False
        pending += decoder.decode(b"", final=True)
        yield from drain(True)
        if pending:
            is_content = (state.is_text(pending) if first_window_of_line
                         else not state.open)
            if is_content:
                yield lineno, pending, base


def _heading_slugs_from_lines(lines) -> set[str]:
    """Shared engine behind `heading_slugs` (in-memory text) and
    `heading_slugs_from_path` (streaming, real files — 020/380). `lines` is
    any iterable of (lineno, line) already filtered to exclude fenced code —
    the shape both `_content_lines` and `_iter_file_content_lines` produce —
    so the two entry points can never drift apart. Every anchor GitHub would
    mint for these headings — ATX (`#`) and setext (a paragraph line
    underlined with `===`/`---`) — including the `-1`, `-2` disambiguation
    suffixes for repeated headings."""
    slugs: set[str] = set()
    counts: dict[str, int] = {}

    def add(heading: str) -> None:
        base = slugify(heading)
        n = counts.get(base, 0)
        counts[base] = n + 1
        slugs.add(base if n == 0 else f"{base}-{n}")

    prev_text: str | None = None   # candidate setext heading text
    prev_lineno = -2
    for lineno, line in lines:
        m = _ATX.match(line)
        if m:
            add(m.group(2))
            prev_text = None
            continue
        if _SETEXT_UNDERLINE.match(line) and prev_text is not None \
                and prev_lineno == lineno - 1:
            add(prev_text)
            prev_text = None
            continue
        stripped = line.strip()
        if stripped and not _SETEXT_UNDERLINE.match(line) \
                and not _NOT_SETEXT_TEXT.match(line):
            prev_text, prev_lineno = stripped, lineno
        else:
            prev_text = None
    return slugs


def heading_slugs(text: str) -> set[str]:
    """`_heading_slugs_from_lines` over an in-memory string. Kept for direct
    string tests and small callers; real files on disk use
    `heading_slugs_from_path` so a large one is never held whole."""
    return _heading_slugs_from_lines(_content_lines(text))


def heading_slugs_from_path(path: Path) -> set[str]:
    """Streaming sibling of `heading_slugs`, for real files on disk — peak
    memory bounded by `_iter_file_content_lines` regardless of the file's
    size (020/380)."""
    return _heading_slugs_from_lines(_iter_file_content_lines(path))


def _strip_inline_code(line: str) -> str:
    """Blank out inline `code spans` so a link-shaped example inside them isn't
    read as a live link. Backtick runs must match in length (CommonMark)."""
    return _strip_inline_code_from(line, None)[0]


def _strip_inline_code_from(line: str, settle: "int | None"
                            ) -> tuple[str, int]:
    """`_strip_inline_code`, also returning the first token boundary at or
    after `settle` (`len(line)` if none): the point from which the next
    window of an over-long line, which repeats this window's last
    `LINE_WINDOW_OVERLAP` characters, can strip afresh and agree with this
    one about everything before it (BP3, 160/640). Length is preserved, so
    offsets in the stripped text are offsets in `line`.

    110/120: text between backticks is copied as one slice rather than one
    character at a time (a per-character Python loop over a 200 KB line, for
    every line of a 500 MB file, was most of the run time), and a backtick
    run length with no later occurrence is remembered so a line of many
    unmatched runs does not rescan to its end for each. Output is unchanged."""
    n = len(line)
    if "`" not in line:
        return line, (n if settle is None else min(max(settle, 0), n))
    out: list[str] = []
    i = 0
    resume = n
    no_close: set[str] = set()      # tick runs known to have no later match
    while i < n:
        if settle is not None and resume == n and i >= settle:
            resume = i
        tick = line.find("`", i)
        if settle is not None and resume == n and \
                i < settle < (n if tick == -1 else tick):
            resume = settle         # inside plain text: any point is a boundary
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
    return "".join(out), resume


# 110/120 — the streaming caller needs an allow-marker scope only for the line
# being scanned, so `prune_allow` keeps the map from growing with the file.
_ALLOW_PRUNE_AT = 64


# What a marker's scope may name (160/480 AM10).
FINDING_KINDS = frozenset({"missing-file", "missing-anchor", "outside-root"})


def _iter_links_from_lines(lines, allow_by_line: dict[int, str] | None = None,
                           prune_allow: bool = False, on_marker=None,
                           with_offsets: bool = False):
    """Shared engine behind `iter_links` (in-memory text) and
    `iter_links_from_path` (streaming, real files — 020/380). `lines` is any
    iterable of (lineno, line) already filtered to exclude fenced code.

    A definition line yields its destination and nothing else: the same line
    cannot also hold an inline link, and checking it here means every usage
    form of that label is covered by one finding, reported where the fix
    belongs.

    With `with_offsets`, `lines` carries `(lineno, line, base)` and each item
    is `(lineno, dest, base, start)`, `start` the destination's offset in
    the whole physical line (160/370 BL3)."""
    carry = None    # (lineno, next base, stripped text from there) — BP3
    for item in lines:
        lineno, line = item[0], item[1]
        base = item[2] if with_offsets else 0
        scope = parse_allow(line)
        if on_marker is not None and scope is not None:
            on_marker(scope, lineno, line)
        if scope is not None and allow_by_line is not None:
            if prune_allow and len(allow_by_line) >= _ALLOW_PRUNE_AT:
                for k in [k for k in allow_by_line if k < lineno]:
                    del allow_by_line[k]
            allow_by_line[lineno] = scope
        if carry is not None and carry[0] == lineno and carry[1] == base:
            # A later window of an over-long line: the previous window
            # already judged its first stretch, with the code spans that
            # opened before the cut; strip afresh only after that (BP3).
            prefix = carry[2]
            rest, resume = _strip_inline_code_from(
                line[len(prefix):], len(line) - LINE_WINDOW_OVERLAP - len(prefix))
            stripped, resume = prefix + rest, resume + len(prefix)
        else:
            stripped, resume = _strip_inline_code_from(
                line, len(line) - LINE_WINDOW_OVERLAP)
        carry = None
        if with_offsets and len(line) >= LINE_WINDOW_BYTES:
            settle = len(line) - LINE_WINDOW_OVERLAP
            carry = (lineno, base + settle, stripped[settle:max(resume, settle)])
        definition = _LINK_DEF.match(stripped)
        if definition:
            dest = definition.group(2).strip()
            if dest.startswith("<") and dest.endswith(">"):
                dest = dest[1:-1].strip()
            yield ((lineno, dest, base, base + definition.start(2))
                   if with_offsets else (lineno, dest))
            continue
        for m in _LINK.finditer(stripped):
            dest = m.group(1).strip()
            if dest.startswith("<") and dest.endswith(">"):
                dest = dest[1:-1].strip()
            yield ((lineno, dest, base, base + m.start(1))
                   if with_offsets else (lineno, dest))


def iter_links(text: str, allow_by_line: dict[int, str] | None = None):
    """Yield (lineno, raw_destination) for every link destination in a Markdown
    file — inline `](dest)` and reference definitions `[label]: dest` alike —
    skipping fenced and inline code. Allow-markered lines are still yielded: the
    finding is formed first and subtracted afterwards (`method/GUARDS.md`,
    rule b), so the exemption can be counted. Scopes are recorded into
    `allow_by_line` for the caller to apply.

    Operates on an in-memory string — kept for direct string tests and small
    callers. Real files on disk use `iter_links_from_path` (020/380) so a
    large one is never held whole."""
    yield from _iter_links_from_lines(_content_lines(text), allow_by_line)


def iter_links_from_path(path: Path, allow_by_line: dict[int, str] | None = None,
                         prune_allow: bool = False, on_marker=None):
    """Streaming sibling of `iter_links`, for real files on disk — peak
    memory bounded by `_iter_file_content_lines` regardless of the file's
    size (020/380).

    160/370 BL3: two windows of an over-long line share `LINE_WINDOW_OVERLAP`
    characters, so a link in that stretch was yielded, and reported, twice.
    Each link is placed by its offset in the physical line and yielded once;
    only offsets the next window can still repeat are kept."""
    seen_line, seen = None, set()
    for lineno, dest, base, start in _iter_links_from_lines(
            _iter_file_content_windows(path), allow_by_line, prune_allow,
            on_marker, with_offsets=True):
        if lineno != seen_line:
            seen_line, seen = lineno, set()
        elif base:
            seen = {p for p in seen if p >= base}
        if start in seen:
            continue
        seen.add(start)
        yield lineno, dest


def is_external(dest: str) -> bool:
    return bool(_SCHEME.match(dest))


def split_target(dest: str) -> tuple[str, str]:
    """(path, anchor) for a link destination. A leading `#` means same-file."""
    path, _, anchor = dest.partition("#")
    return unquote(path), anchor


def resolve(md_file: Path, root: Path, path: str) -> Path:
    """Resolve a link's path part to a filesystem path: root-relative for a
    leading `/` (GitHub resolves those against the repository root), else
    relative to the linking file's directory."""
    if path.startswith("/"):
        return (root / path.lstrip("/"))
    return (md_file.parent / path)


# 110/120 — `_suggest` only ever asks "is there EXACTLY one carrier of this
# basename?", so a third path can never change an answer. Keeping two stores
# the same verdicts in constant space per name instead of one Path per file
# in the tree.
_MAX_INDEXED_PER_NAME = 2


def _build_basename_index(root: Path) -> dict[str, list[Path]]:
    """Every file/dir basename anywhere under `root` (excluding any path with
    a dot-prefixed component — `.git`, `.github` and friends are not link
    targets, matching the old filter exactly) mapped to the path(s) that
    carry it.

    Built ONCE per scan and reused for every broken link's suggestion
    (020/380). The old code called `root.rglob(name)` — a fresh whole-tree
    walk — for EVERY unresolved link, which made a tree with many broken
    links quadratic in tree size (measured: 3,000 files with one broken link
    each took ~18s; the same shape at 20,000 files did not finish in three
    minutes). Dot-directories are pruned from the walk itself rather than
    filtered from the result, since a match inside one would be discarded
    below anyway — free, not just equivalent."""
    index: dict[str, list[Path]] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for d in dirnames:
            hits = index.setdefault(d, [])
            if len(hits) < _MAX_INDEXED_PER_NAME:
                hits.append(Path(dirpath) / d)
        for name in filenames:
            if name.startswith("."):
                continue
            hits = index.setdefault(name, [])
            if len(hits) < _MAX_INDEXED_PER_NAME:
                hits.append(Path(dirpath) / name)
    return index


class _BasenameIndex:
    """Lazy holder for `_build_basename_index`'s result — built on the FIRST
    suggestion a scan actually needs, never for a clean tree, and reused for
    every suggestion after that within the same `scan_paths` call."""

    def __init__(self, root: Path):
        self._root = root
        self._index: dict[str, list[Path]] | None = None

    def matches(self, name: str) -> list[Path]:
        if self._index is None:
            self._index = _build_basename_index(self._root)
        return self._index.get(name, [])


def _suggest(md_file: Path, root: Path, path: str,
            basename_index: "_BasenameIndex | None" = None) -> str:
    """A replacement path for a link that didn't resolve, or "" if none is
    certain. Suggestions are advisory text only — they never change a verdict
    or an exit code, and nothing rewrites a file.

    Two tiers, both requiring a *unique* answer, because a confident wrong
    suggestion costs more than none at all:

    1. The path resolves from the **repository root**. This is the commonest
       break by a wide margin: a root-relative path written inside a file two
       levels down (`tools/x.py` in `docs/method/`) resolves to
       `docs/method/tools/x.py` and 404s, when the writer meant the repo root.
       The correct target is fully computable, so compute it.
    2. Exactly **one** file anywhere under the root carries that basename —
       the moved-or-renamed case. Two or more matches means guessing which,
       so it stays silent.

    `basename_index` (020/380) makes tier 2 a lookup into a tree-wide index
    built once, rather than a fresh `root.rglob(name)` walk per call — see
    `_build_basename_index`. `None` is accepted for direct callers/tests that
    want the tier-2 walk done on the spot instead."""
    if not path or path.startswith("/"):
        return ""            # already root-relative: tier 1 IS the written form
    # Tier 1 — did they mean it relative to the repo root?
    from_root = root / path
    if from_root.exists():
        rel = os.path.relpath(from_root.resolve(), start=md_file.parent.resolve())
        return rel if rel != path else ""
    # Tier 2 — a unique basename match elsewhere in the tree.
    name = PurePosixPath(path).name
    if not name or name in (".", ".."):
        return ""
    if basename_index is not None:
        matches = basename_index.matches(name)
    else:
        matches = []
        for cand in root.rglob(name):
            if any(part.startswith(".") for part in cand.relative_to(root).parts):
                continue     # .git, .github and friends are not link targets
            matches.append(cand)
    if len(matches) != 1:
        return ""            # 0: no candidate. 2+: ambiguous — say nothing.
    rel = os.path.relpath(matches[0].resolve(), start=md_file.parent.resolve())
    return rel if rel != path else ""


def _within_root(target: Path, root: Path) -> bool:
    """A link that resolves *above* the scan root exists on this disk but not
    on GitHub — nothing above the repository root is servable."""
    try:
        target.resolve().relative_to(root.resolve())
    except ValueError:
        return False
    except OSError:
        return True    # can't tell — don't invent a break
    return True


def _case_mismatch(target: Path, root: Path,
                   listdir_cache: dict[Path, list[str]] | None = None) -> str | None:
    """On a case-insensitive filesystem (macOS APFS) `exists()` says yes to a
    wrongly-cased link that a case-sensitive host (GitHub) 404s. Walk the
    on-disk names and return the true casing of the first mismatched component,
    or None if the link's casing is exact. Unicode-normalisation-only
    differences (APFS stores NFD; links are usually NFC) are NOT mismatches.

    `listdir_cache` (020/380) makes repeat calls into the SAME directory
    (the common case — many links across a tree resolve into the same
    handful of directories) an O(1) lookup after the first `os.listdir`,
    instead of re-reading it from scratch every time. Without it, N links
    into one M-entry directory cost O(N*M) directory reads — measured: 3,000
    markdown files linking into one shared directory took ~18s; the tally
    scales quadratically with file count from there. `None` is accepted for
    direct callers/tests that want the uncached behaviour."""
    try:
        rel = target.resolve().relative_to(root.resolve())
    except (OSError, ValueError):
        return None
    cur = root.resolve()
    nfc = unicodedata.normalize
    for part in rel.parts:
        try:
            if listdir_cache is not None:
                names = listdir_cache.get(cur)
                if names is None:
                    names = os.listdir(cur)
                    listdir_cache[cur] = names
            else:
                names = os.listdir(cur)
        except OSError:
            return None
        if part in names or nfc("NFD", part) in names or nfc("NFC", part) in names:
            cur = cur / part
            continue
        want = nfc("NFC", part).casefold()
        for name in names:
            if nfc("NFC", name).casefold() == want:
                return name
        return None    # exists() said yes but we can't identify why — don't flag
    return None


def _check_anchor(rel: str, lineno: int, dest: str, anchor: str,
                  slugs: set[str], where: str):
    """GitHub fragment matching is exact, so the anchor must equal a minted
    slug verbatim. If a lenient (re-slugged) match exists, the heading is there
    but the anchor as written won't reach it — say so, with the fix."""
    frag = unquote(anchor)
    if frag in slugs:
        return None
    lenient = slugify(frag)
    if lenient in slugs:
        return Finding(rel, lineno, "missing-anchor", dest,
                       f"heading exists but anchors match exactly — write '#{lenient}'")
    return Finding(rel, lineno, "missing-anchor", dest,
                   f"no heading '#{anchor}' {where}")


# Bound on the shared link-resolution memo (entries, one per distinct
# (directory, link path)); past it new links are resolved but not remembered.
_MAX_RESOLVE_MEMO = 50_000


def _resolve_link(md_file: Path, root: Path, path: str,
                  listdir_cache: dict[Path, list[str]],
                  basename_index: "_BasenameIndex | None") -> list:
    """Everything about a link's PATH part that does not depend on the line
    it sits on: existence, root containment, case, the suggestion and the
    printable target. Returns `["fail", kind, detail, suggest]` or
    `["ok", target, anchorable, resolved_key_or_None]`. Pure in the
    filesystem, which does not change during a run, so the caller memoises
    it (110/120: a 500 MB file's 235k links did ~2M `lstat`s resolving the
    same few paths over and over)."""
    target = resolve(md_file, root, path)
    if not target.exists():
        # `320/180`: a link leaving the repo reads the same from a worktree as
        # from the main checkout (exists, outside the root), so an allow
        # marker scoped to `outside-root` holds in both, and a repo in a group
        # folder gets the same verdict through the layout setting (`320/660`).
        if any(p.exists() for p in estate.landings(root, target)):
            return ["fail", "outside-root",
                    "resolves outside the repo root — a reader "
                    "on GitHub gets a 404",
                    _suggest(md_file, root, path, basename_index)]
        return ["fail", "missing-file", f"{_rel(target, root)} does not exist",
                _suggest(md_file, root, path, basename_index)]
    if not _within_root(target, root):
        return ["fail", "outside-root",
                "resolves outside the repo root — a reader "
                "on GitHub gets a 404",
                _suggest(md_file, root, path, basename_index)]
    wrong = _case_mismatch(target, root, listdir_cache)
    if wrong is not None:
        return ["fail", "missing-file",
                f"case mismatch — on-disk name is '{wrong}' "
                "(a case-sensitive host 404s)", ""]
    anchorable = target.is_file() and target.suffix.lower() in MARKDOWN_SUFFIXES
    return ["ok", target, anchorable, None]


def check_file(md_file: Path, root: Path,
               slug_cache: dict[Path, set[str]],
               listdir_cache: dict[Path, list[str]],
               basename_index: "_BasenameIndex | None",
               tally: "Tally | None" = None,
               resolve_memo: "dict[tuple[Path, str], list] | None" = None
               ) -> list[Finding]:
    """Scans `md_file` from disk via the streaming readers (020/380) —
    peak memory for this file is bounded regardless of its size, never a
    whole-file `read_text()` held alongside its own line list. `own_slugs`
    is computed lazily, and only via a SECOND bounded pass over the same
    file (`heading_slugs_from_path`), so the common case (no same-file
    anchor in the file) never pays for it at all.

    110/120: findings are subtracted (allow-marker, rule b) and capped as
    each link streams past, so the held list is bounded by
    `MAX_MATERIALIZED_FINDINGS` however many links a file carries; the
    marker scope for a line is known before that line's links are yielded,
    so the verdict is the one the old end-of-file pass reached, with one
    exception (BP5, 160/640): on a line long enough to be windowed, a marker
    that first appears in a later window than the link is not yet known when
    the link is judged, so it does not exempt it (a marker in the same or an
    earlier window still does).
    Path resolution is memoised per (directory, path) in `resolve_memo`, up
    to `_MAX_RESOLVE_MEMO` entries."""
    rel = _rel(md_file, root)
    if tally is not None:
        tally.files_opened += 1
    own_slugs: set[str] | None = None
    findings: list[Finding] = []
    allow_by_line: dict[int, str] = {}
    if resolve_memo is None:
        resolve_memo = {}
    here = md_file.parent

    def emit(f: Finding) -> None:
        # SUBTRACT SECOND (rule b): the finding is fully formed, so an
        # exemption is counted rather than vanishing at extraction time.
        scope = allow_by_line.get(f.line)
        if scope is not None and scope in ("", f.kind):
            if tally is not None:
                tally.note_marker(f.kind)
            return
        if tally is not None and not tally.take_finding_slot():
            return
        findings.append(f)

    def on_marker(scope: str, lineno: int, line: str) -> None:
        # Called for every counted marker, the unscoped form included.
        if tally is None:
            return
        allowmarker.record_marker_deferment(
            tally.marker_deferments, ALLOW_RX, line, rel, lineno)
        if scope and allowmarker.names_no_rule(scope, FINDING_KINDS):
            tally.note_unknown_scope()

    for lineno, dest in iter_links_from_path(md_file, allow_by_line,
                                             prune_allow=True,
                                             on_marker=on_marker):
        if not dest or is_external(dest):
            continue
        if tally is not None:
            tally.links_checked += 1
        path, anchor = split_target(dest)

        if path == "":
            # Same-file anchor. `#` alone (top-of-page) always resolves.
            if not anchor or _LINE_ANCHOR.match(anchor):
                continue
            if own_slugs is None:
                own_slugs = heading_slugs_from_path(md_file)
            f = _check_anchor(rel, lineno, dest, anchor, own_slugs, "in this file")
            if f:
                emit(f)
            continue

        memo_key = (here, path)
        res = resolve_memo.get(memo_key)
        if res is None:
            res = _resolve_link(md_file, root, path, listdir_cache, basename_index)
            if len(resolve_memo) < _MAX_RESOLVE_MEMO:
                resolve_memo[memo_key] = res
        if res[0] == "fail":
            emit(Finding(rel, lineno, res[1], dest, res[2], res[3]))
            continue

        # Path resolves. Validate a Markdown anchor if one was given.
        target = res[1]
        if anchor and not _LINE_ANCHOR.match(anchor) and res[2]:
            key = res[3]
            if key is None:
                key = res[3] = target.resolve()
            if key not in slug_cache:
                slug_cache[key] = heading_slugs_from_path(target)
            f = _check_anchor(rel, lineno, dest, anchor, slug_cache[key],
                              f"in {_rel(target, root)}")
            if f:
                emit(f)
    return findings


def _rel(p: Path, root: Path) -> str:
    try:
        return str(p.resolve().relative_to(root.resolve()))
    except ValueError:
        return str(p)


IgnoreFileError = allowmarker.IgnoreFileError


IGNORE_FILE = ".linkscanignore"


def load_ignore_globs(root: Path) -> list[str]:
    """Globs from `.linkscanignore`, each of which MUST carry a stated reason.
    Single-sourced (115/080 part 2) in `tools/allowmarker.py`; this
    scanner supplies only its own ignore-file name."""
    return allowmarker.load_ignore_globs(root, IGNORE_FILE)


def _ignored(rel: str, globs: list[str]) -> bool:
    return allowmarker.ignored(rel, globs)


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
    slug_cache: dict[Path, set[str]] = {}
    listdir_cache: dict[Path, list[str]] = {}
    basename_index = _BasenameIndex(root)
    resolve_memo: dict[tuple[Path, str], list] = {}
    findings: list[Finding] = []
    for md in iter_markdown(paths, root, globs, tally):
        findings.extend(check_file(md, root, slug_cache, listdir_cache,
                                   basename_index, tally, resolve_memo))
    return findings


def render_human(findings: list[Finding], tally: "Tally | None" = None) -> str:
    # 110/120 — the TRUE total lives on the tally: findings past the cap were
    # counted, never built, so `len(findings)` alone under-reports exactly on
    # the runs the cap exists for.
    over_cap = tally.findings_over_cap if tally is not None else 0
    if not findings and not over_cap:
        out = report.pass_head(
            "linkscan", "every internal link resolves.",
            tally.accepted_parts() if tally is not None else [])
        return out + ("\n" + tally.summary() + "\n" + tally.deferment_report()
                      + "\n" + tally.coverage()
                      if tally is not None else "")
    lines = [report.findings_head("linkscan", len(findings) + over_cap,
                                  noun="broken internal link(s)", tail=".\n")]
    for f in sorted(findings, key=lambda x: (x.path, x.line)):
        lines.append(report.with_id(
            f"  {f.path}:{f.line}  [{f.kind}] {f.target} → {f.detail}",
            "linkscan", f.kind))
        if f.suggest:
            lines.append(f"      ↳ did you mean: {f.suggest}")
    if over_cap:
        lines.append(report.over_cap_line(over_cap, MAX_MATERIALIZED_FINDINGS,
                                          noun="broken link(s)"))
    if tally is not None:
        lines.append("")
        lines.append(tally.summary())
        lines.append(tally.deferment_report())
        lines.append(tally.coverage())
    lines.append("\n  A real break: fix the path/anchor (or the moved/renamed target).")
    lines.append(f"  A deliberate dangling pointer: append '<!-- {ALLOW_MARKER}: <reason> -->'")
    lines.append(f"  to the line (or '{ALLOW_MARKER}:<kind>: <reason>' for just one of")
    lines.append("  missing-file/missing-anchor/outside-root), or add a path glob to")
    lines.append("  .linkscanignore. A marker with no reason exempts nothing.")
    return "\n".join(lines)


def _main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="linkscan",
        description="Check that internal Markdown links (paths + anchors) resolve.")
    ap.add_argument("paths", nargs="*",
                    help="files/dirs to scan (default: whole repo)")
    ap.add_argument("--root", default=".",
                    help="repo root for root-relative (/…) links and .linkscanignore")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--selftest", action="store_true",
                    help="run built-in checks and exit")
    args = ap.parse_args(argv)

    if args.selftest:
        return _selftest()

    root = Path(args.root).resolve()
    rc = report.refuse_missing_root("linkscan", root, args.root)
    if rc is not None:
        return rc
    # A RELATIVE target resolves against --root, never the caller's cwd:
    # mixing the two reads one repo's file under another repo's rules,
    # and neither half of the output says so (roadmap 010/110).
    targets = report.resolve_targets(root, args.paths or [str(root)])
    rc = report.refuse_escaping_targets("linkscan", root, args.paths)
    if rc is not None:
        return rc
    rc = report.refuse_missing_paths("linkscan", targets)
    if rc is not None:
        return rc
    tally = Tally()
    try:
        findings = scan_paths(targets, root, tally)
    except OSError as e:
        return report.cannot_read("linkscan", e)

    tally.deferments = allowmarker.read_ignore_deferments(root, IGNORE_FILE)
    total = len(findings) + tally.findings_over_cap
    if args.json:
        payload = {
            "clean": not total,
            # 020/040: beside `clean`, which keeps its meaning.
            **report.verdict_fields(total, tally.accepted_parts()),
            "findings": report.finding_dicts("linkscan", findings,
                                             lambda f: f.kind),
            "findings_over_cap": tally.findings_over_cap,
            "suppressed": {
                "by_allow_marker": tally.marker_total,
                "by_allow_marker_rule": tally.by_marker,
                "markers_naming_no_rule": tally.unknown_scope_markers,
                "files_by_ignore_glob": tally.files_by_glob,
            },
            "deferments": allowmarker.deferments_dict(
                tally.deferments + tally.marker_deferments),
            "coverage": report.coverage_dict(
                tally.files_opened, tally.links_checked,
                unit_key="links_checked"),
        }
        print(json.dumps(payload, indent=2))
    else:
        print(render_human(findings, tally))

    return report.exit_code(total)


def _selftest() -> int:
    """Minimal smoke test so `linkscan --selftest` proves the engine on any box,
    even where the unittest file isn't shipped. Builds a tiny doc tree in a temp
    dir and asserts the four core behaviours."""
    import tempfile

    tmp = Path(tempfile.mkdtemp(prefix="linkscan-self-"))
    (tmp / "target.md").write_text("# Real Heading\n\nbody\n")
    (tmp / "index.md").write_text(
        "# Top\n\n"
        "## A Section\n"
        "[ok file](target.md)\n"                       # resolves
        "[ok anchor](target.md#real-heading)\n"        # slug matches
        "[ok same](#a-section)\n"                       # same-file anchor
        "[ok external](https://example.com/x)\n"       # skipped
        "[ok line](target.md#L5)\n"                     # line ref, skipped
        "`[not a link](nope.md)`\n"                     # inline code, skipped
        "[bad file](missing.md)\n"                      # BREAK 1
        "[bad anchor](target.md#ghost)\n"              # BREAK 2
        "[bad same](#no-such)\n"                         # BREAK 3
        "[bad case](#A-Section)\n"                       # BREAK 4 — exact match only
        "```\n[fenced](also-missing.md)\n```\n"        # fenced, skipped
        # Reference style, checked at the definition. The usages above the
        # definitions are deliberately present and deliberately NOT what is
        # matched — one finding per definition, not per usage.
        "a [full][r-ok], a [collapsed][], a shortcut, an ![image][r-bad]\n"
        "[r-ok]: target.md\n"                           # resolves
        "[collapsed]: target.md \"titled\"\n"          # resolves, with a title
        "[r-ext]: https://example.com/y\n"             # external, skipped
        "[r-bad]: ghost.md\n"                           # BREAK 5
        "[^1]: a footnote, not a link definition\n"    # skipped: footnote
        "[prose]: this is not a definition at all\n"   # skipped: unquoted tail
    )
    findings = scan_paths([tmp], tmp)
    kinds = sorted((f.kind, f.target) for f in findings)
    expected = sorted([
        ("missing-file", "missing.md"),
        ("missing-anchor", "target.md#ghost"),
        ("missing-anchor", "#no-such"),
        ("missing-anchor", "#A-Section"),
        ("missing-file", "ghost.md"),
    ])
    ok = kinds == expected
    if not ok:
        print(f"FAIL: got {kinds}, expected {expected}")
    # slug edge cases
    for heading, want in [("Hello World", "hello-world"),
                          ("`code` & punct!", "code--punct"),
                          ("A—B", "ab"),
                          ("snake_case stays", "snake_case-stays")]:
        got = slugify(heading)
        if got != want:
            print(f"FAIL slug: {heading!r} → {got!r}, expected {want!r}")
            ok = False
    print("selftest OK" if ok else "selftest FAILED")
    import shutil
    shutil.rmtree(tmp, ignore_errors=True)
    return 0 if ok else 1



def main(argv: list[str] | None = None) -> int:
    """Exit 2 on an ignore file that grants an exemption with no reason.

    A broken scan is not a pass (the house exit-code contract), and an
    unexplained exemption makes the scan's own scope untrustworthy."""
    return report.guarded_main("linkscan", _main, argv, (IgnoreFileError,))

if __name__ == "__main__":
    sys.exit(main())
