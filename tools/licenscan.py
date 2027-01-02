#!/usr/bin/env python3
"""licenscan — the third pre-publish gate: is this repo safe to publish under ONE
coherent licence?

leakscan stops personal and estate data that no reasoned marker covers;
secretscan keeps credentials out. Both guard *content*. licenscan guards a
different publish trap: a repo whose licence story is inconsistent or
incompatible — publish it and you either grant the wrong rights, grant none (no
LICENSE ⇒ all-rights-reserved by default), or relicense someone else's copyleft
code you had no right to relicense. The three together are
the pre-publish triad: no unexcused personal data · no secrets · no licence surprise.

Unlike the other two this is a *pre-publish* check by purpose — a private repo
can carry licence mess harmlessly; it only bites at the public boundary
(AUTONOMY: making a repo public is a floor action, and this is part of the
scrub that floor implies). The floor registry makes it opt-in: it runs on the
pre-commit hook and CI only for a repo that declares a `licence` in
`.atelier-floor.json`, and is skipped on both planes for one that does not.

Three checks, in rising specificity:

  1. LICENSE present and recognised. A repo about to go public with no LICENSE
     file defaults to "all rights reserved" — the opposite of what an open repo
     intends. A LICENSE we can't name is still a LICENSE: it is read as a
     DECLARED custom licence (proprietary, or an explicit SPDX `LicenseRef-`
     id), which means check 2 can't run against it but check 3 still does.

  2. Every licence DECLARATION agrees with LICENSE. Metadata that names a licence
     — pyproject.toml, package.json, Cargo.toml, *.gemspec, setup.cfg, a README
     shields.io badge — must name the same SPDX licence the LICENSE file is. A
     repo that says Apache-2.0 in LICENSE and MIT in pyproject contradicts itself.

  3. No incompatible foreign SPDX header. A source file carrying an
     `SPDX-License-Identifier` header differing from the repo licence is either a
     vendored-in file (needs attention) or a poison pill: copyleft (GPL/AGPL/
     LGPL/MPL) code cannot be relicensed under a permissive repo licence.

The compatibility judgement is deliberately CONSERVATIVE — it flags for a human,
it is not legal advice. It does not encode the deep cases (e.g. the
Apache-2.0/GPLv2 patent-clause incompatibility); it encodes the one that bites in
practice: copyleft-into-permissive is a block, permissive-into-permissive and
anything-into-copyleft is a warn (inconsistency worth a look, not a stopper).

TWO RESPONSES, NOT ONE — the warn is real (115/290, ruled 2026-10-16: "Make the
warning real"). Every finding carries a `response`, derived from its severity:

  * BLOCK — `high` severity: no LICENSE, a declaration that contradicts it, an
    incompatible (copyleft-into-permissive) header, a failed `--expect`. These
    blocked before this tier existed and still do, with the same finding.
  * ADVISORY — `medium` severity: a permissive header differing from a
    permissive repo licence, a LICENSE or declaration the scan cannot read as a
    known SPDX id. REPORTED in full, in a block of its own, and the exit code
    stays 0. Until 2026-10-16 the text called these a "warn" while the code
    counted every one toward exit 1, so a "warn" blocked a publish.

An advisory finding nobody reads is cover, not coverage, so it ships the way
secretscan's does (`secretscan.py`, § TWO RESPONSES): the line
`licenscan advisory: N finding(s)` is printed on EVERY run, zero included, and
`tools/floor.py`'s board reads it into a `🟡 N advisory finding(s)` count from
THIS run's output — no state file, nothing to go stale. A severity this tool
does not know as advisory blocks: the tier is opt-IN, never a default.

What it structurally CANNOT see (review B3 — a clean scan means "no known shape
matched", not "licence-safe"): a vendored file carrying the traditional PROSE
licence header with no `SPDX-License-Identifier` tag — the commonest real-world
copyleft shape — is invisible to check 3; the human pre-publish scrub owns that
case. Dual-licence expressions (`MIT OR Apache-2.0`) and `LicenseRef-` custom
ids *in a metadata declaration* degrade conservatively to an advisory
unknown-declaration finding (reported, never a silent pass). Under a custom repo licence the only
per-file judgement made is the copyleft one: a permissive foreign header is left
unremarked, because "differs from the repo licence" is unanswerable when the
repo licence has no name to differ from. A legitimately bundled copyleft
component (the NOTICE case) will block — the allow-marker / .licenscanignore
hatch, with its reason recorded, is the sanctioned way to express "bundled, not
relicensed".

Exit codes (fail-safe — anything but a verifiable scan with nothing BLOCKING is
non-zero):
  0  clean, or advisory findings only (they are REPORTED, never a gate)
  1  blocking findings (blocks a publish)
  2  usage / config error (a scan that couldn't run is NOT a pass)

Zero third-party dependencies; stdlib only.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
from dataclasses import dataclass, asdict, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import filewalk  # noqa: E402
import allowmarker  # noqa: E402
import report  # noqa: E402

# A line carrying this marker is intentionally exempt (e.g. a documented example
# header in test data, or a deliberately dual-licensed file). Keep the reason on
# the same line.
ALLOW_MARKER = "licenscan:allow"

# GUARDS.md rule (c): a marker only counts with a colon and a non-empty reason,
# so prose that merely mentions the marker text exempts nothing. Tightened
# 2026-08-05 — a bare marker used to exempt on a substring match.
ALLOW_RX = allowmarker.marker_rx(ALLOW_MARKER, scope="one", group="kind")


def parse_allow(text: str) -> str | None:
    """The scope of the allow-marker, or None if there is no reasoned one.

    `""` means every declaration on the line. A marker with no reason
    returns None — a mention, not an exemption."""
    return allowmarker.scope_of(ALLOW_RX, text, "kind")


# Every kind of finding this scanner makes. A marker scoped to one of these
# (`licenscan:allow:mismatch: <reason>`) exempts that kind only, so a marker
# written for a permissive mismatch does not also cover a copyleft header that
# turns `incompatible` later (115/080; AM4). The unscoped form, and a scope
# naming none of these, still exempt every kind on the line, as they always
# did — `allowmarker.covers`.
FINDING_KINDS = frozenset({"no-license", "unknown-license", "mismatch",
                           "incompatible", "unknown-declaration",
                           "expect-mismatch"})
# The two no marker reaches (160/750 MK2): `no-license` has no line to carry
# one, and `expect-mismatch` is the caller's own `--expect` against LICENSE.
# Their IDs are printed with `no marker`.
UNMARKABLE_KINDS = frozenset({"no-license", "expect-mismatch"})


SKIP_DIR_NAMES = {".git", "node_modules", "__pycache__", ".venv", "venv",
                  ".mypy_cache", ".ruff_cache", ".pytest_cache", "dist",
                  "build", ".idea", ".vscode"}

# Filenames that carry the canonical licence text.
LICENSE_FILENAMES = ("LICENSE", "LICENSE.txt", "LICENSE.md", "LICENCE",
                     "LICENCE.txt", "LICENCE.md", "COPYING", "COPYING.txt")

# Stand-in id for a LICENSE that is present and deliberate but not a listed SPDX
# licence — proprietary/all-rights-reserved, or a house-custom text. SPDX's own
# spelling for "not on the list" is a LicenseRef- id, so we borrow it rather than
# invent a word. It is a DECLARED licence: we cannot say WHICH licence it is, but
# we can still say it is not the copyleft licence a vendored file carries.
CUSTOM_LICENSE = "LicenseRef-UNRECOGNISED"

# An explicit SPDX LicenseRef- id written into the LICENSE body. That is a
# deliberate custom declaration, not a failure to recognise, so it draws no
# unknown-license finding of its own.
# The trailing class stops at an alphanumeric so a sentence-final full stop
# ("...under LicenseRef-Acme-EULA.") doesn't become part of the id.
_LICENSEREF_ID = re.compile(r"(?i)\b(LicenseRef-[A-Za-z0-9.\-]*[A-Za-z0-9])")

# ---- SPDX classification -------------------------------------------------------
# The three families that decide compatibility. Permissive code flows anywhere;
# copyleft code cannot be relicensed under a permissive repo licence.
PERMISSIVE = frozenset({
    "Apache-2.0", "MIT", "BSD-2-Clause", "BSD-3-Clause", "ISC",
    "Unlicense", "BSL-1.0", "0BSD", "Zlib", "CC0-1.0",
})
WEAK_COPYLEFT = frozenset({"MPL-2.0", "LGPL-2.1", "LGPL-3.0", "EPL-2.0"})
STRONG_COPYLEFT = frozenset({"GPL-2.0", "GPL-3.0", "AGPL-3.0"})
COPYLEFT = WEAK_COPYLEFT | STRONG_COPYLEFT
KNOWN_SPDX = PERMISSIVE | COPYLEFT


def family(spdx: str) -> str:
    if spdx in PERMISSIVE:
        return "permissive"
    if spdx in WEAK_COPYLEFT:
        return "weak-copyleft"
    if spdx in STRONG_COPYLEFT:
        return "strong-copyleft"
    return "unknown"


# Signature phrases that identify a full LICENSE body → SPDX id, tried after
# `_TITLES` below. Ordered: the more specific string first (AGPL/LGPL contain
# "GENERAL PUBLIC LICENSE", so they must be tested before GPL; BSD-3 before
# BSD-2 since 3-clause is 2-clause + a clause). All matched case-insensitively against whitespace-collapsed text.
_TEXT_SIGNATURES: list[tuple[str, tuple[str, ...]]] = [
    ("AGPL-3.0", ("gnu affero general public license", "version 3")),
    ("LGPL-3.0", ("gnu lesser general public license", "version 3")),
    ("LGPL-2.1", ("gnu lesser general public license", "version 2.1")),
    ("GPL-3.0", ("gnu general public license", "version 3")),
    ("GPL-2.0", ("gnu general public license", "version 2")),
    ("Apache-2.0", ("apache license", "version 2.0")),
    ("MPL-2.0", ("mozilla public license version 2.0",)),
    ("EPL-2.0", ("eclipse public license - v 2.0",)),
    ("BSL-1.0", ("boost software license",)),
    ("BSD-3-Clause", ("redistribution and use in source and binary forms",
                      "neither the name")),
    ("BSD-2-Clause", ("redistribution and use in source and binary forms",)),
    # ISC is 0BSD plus a notice-retention condition, and both open with the
    # same grant sentence: ISC is told apart by that condition, and 0BSD is
    # tested after it (320/890: a 0BSD body read as ISC).
    ("ISC", ("permission to use, copy, modify, and/or distribute this software",
             "provided that the above copyright notice and this permission "
             "notice appear in all copies")),
    ("MIT", ("permission is hereby granted, free of charge, to any person "
             "obtaining a copy",)),
    ("Unlicense", ("this is free and unencumbered software released into the "
                   "public domain",)),
    # The full stop ends 0BSD's sentence: without it this needle also took any
    # ISC-style grant going on to a condition (160/1730 LC2).
    ("0BSD", ("permission to use, copy, modify, and/or distribute this software "
              "for any purpose with or without fee is hereby granted.",)),
    # The middle phrase is what keeps off the licences that share the other two
    # and REQUIRE the acknowledgment (160/1730 LC6).
    ("Zlib", ("provided 'as-is', without any express or implied warranty",
              "appreciated but is not required",
              "altered source versions must be plainly marked as such")),
    # Public-domain dedications (320/890). The CC0 legal code names itself in
    # its title line; the Unlicense is matched above.
    ("CC0-1.0", ("cc0 1.0 universal",)),
]


# 160/1730 LC1: the copyleft texts NAME one another (GPL-3.0 the Affero licence;
# MPL-2.0 and EPL-2.0 the GNU ones), so phrases found anywhere read three of
# them as a licence they merely mention. A title is the name with its version
# straight after it: only spaces or heading markup between, where every one of
# those mentions has a comma or other words. Titles are tried first, in the
# table's order; a text with none (a how-to-apply notice) falls to the phrases.
# Copyleft only, so a title can never turn a copyleft reading permissive.
_SEP = r"[ #*_=\-]*"
_TITLES: list[tuple[str, "re.Pattern[str]"]] = [
    (spdx, re.compile(re.escape(name) + _SEP + re.escape(version)))
    for spdx, name, version in (
        ("AGPL-3.0", "gnu affero general public license", "version 3"),
        ("LGPL-3.0", "gnu lesser general public license", "version 3"),
        ("LGPL-2.1", "gnu lesser general public license", "version 2.1"),
        ("GPL-3.0", "gnu general public license", "version 3"),
        ("GPL-2.0", "gnu general public license", "version 2"),
        ("MPL-2.0", "mozilla public license", "version 2.0"),
        ("EPL-2.0", "eclipse public license", "v 2.0"),
    )
]


_APACHE_TITLE = re.compile("apache license" + _SEP + "version 2.0")


def identify_license_text(text: str) -> str | None:
    """Best-effort SPDX id for a full licence body, or None if unrecognised."""
    hay = re.sub(r"\s+", " ", text).lower()
    # MPL and EPL sit below Apache in the table, and an Apache file may name
    # either for a bundled part: after an Apache title, theirs is a mention.
    apache = _APACHE_TITLE.search(hay)
    for spdx, title in _TITLES:
        m = title.search(hay)
        if m and not (apache and apache.start() < m.start()
                      and spdx in ("MPL-2.0", "EPL-2.0")):
            return spdx
    for spdx, needles in _TEXT_SIGNATURES:
        if all(n in hay for n in needles):
            return spdx
    return None


# SPDX ids people actually write in metadata, normalised to our canonical form.
# Covers the common aliases (apache 2.0 spellings, "gplv3", classifier strings).
_SPDX_ALIASES = {
    "apache-2.0": "Apache-2.0", "apache 2.0": "Apache-2.0",
    "apache license 2.0": "Apache-2.0", "asl 2.0": "Apache-2.0",
    "apache-2": "Apache-2.0",
    "mit": "MIT", "mit license": "MIT", "expat": "MIT",
    "bsd-3-clause": "BSD-3-Clause", "bsd-3": "BSD-3-Clause",
    "bsd 3-clause": "BSD-3-Clause", "new bsd": "BSD-3-Clause",
    "bsd-2-clause": "BSD-2-Clause", "bsd-2": "BSD-2-Clause",
    "simplified bsd": "BSD-2-Clause",
    "isc": "ISC", "unlicense": "Unlicense", "the unlicense": "Unlicense",
    "bsl-1.0": "BSL-1.0", "boost": "BSL-1.0",
    "0bsd": "0BSD", "zlib": "Zlib",
    "cc0-1.0": "CC0-1.0", "cc0": "CC0-1.0", "cc0 1.0": "CC0-1.0",
    "cc0 1.0 universal": "CC0-1.0",
    # SPDX's full name, and the two ways a shields.io badge writes the id or
    # its short form (`_` is a space, `--` a hyphen): 160/1730 LC7.
    "creative commons zero v1.0 universal": "CC0-1.0",
    "cc0_1.0": "CC0-1.0", "cc0--1.0": "CC0-1.0",
    "mpl-2.0": "MPL-2.0", "mpl 2.0": "MPL-2.0", "mozilla public license 2.0": "MPL-2.0",
    "epl-2.0": "EPL-2.0",
    # No -only/-or-later entries here: normalise_spdx strips those suffixes
    # (and a trailing `+`) BEFORE this lookup, so such keys are unreachable
    # dead entries (LC4, ruled 2026-08-06 — five were removed).
    "lgpl-3.0": "LGPL-3.0", "lgplv3": "LGPL-3.0",
    "lgpl-2.1": "LGPL-2.1", "lgplv2.1": "LGPL-2.1",
    "gpl-3.0": "GPL-3.0",
    "gplv3": "GPL-3.0", "gpl3": "GPL-3.0",
    "gpl-2.0": "GPL-2.0", "gplv2": "GPL-2.0",
    "agpl-3.0": "AGPL-3.0", "agplv3": "AGPL-3.0",
}


# PyPI trove classifiers — the `License :: OSI Approved :: <name>` strings a
# Python package declares in `classifiers`. This is a small, published, stable
# set, and it is the CORRECT way for a Python package to name its licence, so
# reading one as an unrecognised declaration blocked repos that had done the
# right thing (evidence 2026-07-25: "Apache Software License" IS Apache-2.0).
# Only the unambiguous entries appear here. A family name covering several
# versions — "BSD License", the unversioned "GNU General Public License (GPL)",
# "GNU Library or Lesser General Public License (LGPL)" — is absent ON PURPOSE
# so it falls through to the unknown-declaration advisory rather than being
# guessed a version. Reported, never a silent pass, though it does not block. Entries whose SPDX id is outside our
# family tables (MPL-1.1, LGPL-2.0) are likewise absent: mapping to an id the
# compatibility check cannot classify would buy nothing.
_TROVE_CLASSIFIERS = {
    "apache software license": "Apache-2.0",
    "mit license": "MIT",
    "isc license (iscl)": "ISC",
    "mozilla public license 2.0 (mpl 2.0)": "MPL-2.0",
    "eclipse public license 2.0 (epl-2.0)": "EPL-2.0",
    "boost software license 1.0 (bsl-1.0)": "BSL-1.0",
    "zlib/libpng license": "Zlib",
    "the unlicense (unlicense)": "Unlicense",
    # Not under "OSI Approved", so its prefix is not stripped above (320/890).
    "license :: cc0 1.0 universal (cc0 1.0) public domain dedication": "CC0-1.0",
    "gnu general public license v2 (gplv2)": "GPL-2.0",
    "gnu general public license v2 or later (gplv2+)": "GPL-2.0",
    "gnu general public license v3 (gplv3)": "GPL-3.0",
    "gnu general public license v3 or later (gplv3+)": "GPL-3.0",
    "gnu lesser general public license v3 (lgplv3)": "LGPL-3.0",
    "gnu lesser general public license v3 or later (lgplv3+)": "LGPL-3.0",
    "gnu affero general public license v3": "AGPL-3.0",
    "gnu affero general public license v3 or later (agplv3+)": "AGPL-3.0",
}


def normalise_spdx(raw: str) -> str | None:
    """A metadata licence string → canonical SPDX id, or None if unrecognised.
    Strips the OSI classifier prefix and common decoration first."""
    s = re.sub(r"\s+", " ", raw.strip().strip("\"'").lower())
    s = s.replace("license :: osi approved ::", "").strip()
    # A trove classifier is a licence NAME, not an SPDX id — resolve it before
    # the generic decoration-stripping below reduces "Apache Software License"
    # to the unrecognised "apache software".
    if s in _TROVE_CLASSIFIERS:
        return _TROVE_CLASSIFIERS[s]
    s = re.sub(r"\s+license$", "", s).strip()
    # Modern SPDX writes GPL-family ids with an -only/-or-later suffix (and the
    # deprecated `GPL-2.0+` form). Our family tables key on the base id, and
    # only/or-later never changes the copyleft family — so strip the suffix
    # rather than alias every combination. Review B2: without this, a
    # `GPL-2.0-only` header mis-tiered from a high/incompatible BLOCK to a
    # medium unknown-declaration warn.
    s = re.sub(r"-(?:only|or-later)$", "", s).rstrip("+")
    if s in _SPDX_ALIASES:
        return _SPDX_ALIASES[s]
    # a bare canonical id written exactly (case-insensitive) still resolves
    for spdx in KNOWN_SPDX:
        if s == spdx.lower():
            return spdx
    return None


# ---- declaration extractors ----------------------------------------------------
# Each returns the raw licence string(s) a metadata file declares. Kept simple and
# forgiving — we want the common shapes, not a TOML/JSON parser per ecosystem.

_PYPROJECT_LICENSE = re.compile(
    r"""(?im)^\s*license\s*=\s*(?:\{[^}]*?(?:text|expression)\s*=\s*)?["']([^"']+)["']""")
# The OSI classifiers (the name is captured), and CC0's, which is not under
# "OSI Approved" and is captured whole to meet `_TROVE_CLASSIFIERS`.
_PYPROJECT_CLASSIFIER = re.compile(
    r"""(?im)["']\s*(?:License\s*::\s*OSI Approved\s*::\s*"""
    r"""|(?=License\s*::\s*CC0 ))([^"']+?)["']""")
_JSON_LICENSE = re.compile(r'(?im)(?:^|[{,])\s*"license"\s*:\s*"([^"]+)"')
_TOML_LICENSE = re.compile(r"""(?im)^\s*license\s*=\s*["']([^"']+)["']""")
_SETUPCFG_LICENSE = re.compile(r"""(?im)^\s*license\s*=\s*([^\n#]+)""")
_GEMSPEC_LICENSE = re.compile(
    r"""(?im)\.licenses?\s*=\s*(?:\[)?\s*["']([^"']+)["']""")
# A shields.io / img.shields.io licence badge: .../license-<NAME>-...  (README)
_BADGE_LICENSE = re.compile(r"""(?i)/license-([A-Za-z0-9._%+-]+?)(?:-[a-z]+)?\.svg""")
# An inline SPDX header line in any source file.
_SPDX_HEADER = re.compile(r"""SPDX-License-Identifier:\s*([^\s*/#]+)""")  # licenscan:allow: this is the header-detection pattern, not a real header


@dataclass
class Declaration:
    path: str
    line: int
    source: str        # "pyproject" | "package.json" | "badge" | "spdx-header" | ...
    raw: str
    spdx: str | None   # normalised, or None if unrecognised
    # The kind an allow-marker on this line is scoped to, when it names one
    # (`FINDING_KINDS`); None when the line carries no marker. A marker that
    # exempts every kind never reaches here — the declaration is dropped.
    allow: str | None = None


def _line_at(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def _line_text_at(text: str, pos: int) -> str:
    start = text.rfind("\n", 0, pos) + 1
    end = text.find("\n", pos)
    return text[start:(end if end != -1 else len(text))]


def declarations_in(rel: str, text: str,
                    suppressed: list[int] | None = None,
                    deferments: list | None = None) -> list[Declaration]:
    """Licence declarations a single file makes (not the LICENSE body itself).
    Line numbers come from the match offset, not a re-search for the captured
    text — a captured fragment can recur elsewhere and mislocate the finding.

    `deferments`, when given, collects the `review-by` a counted line marker
    declares (110/060 part 4), where the marker is read; it never changes what
    the marker exempts."""
    out: list[Declaration] = []
    if suppressed is None:
        suppressed = []
    name = rel.rsplit("/", 1)[-1]

    def add(source: str, m: "re.Match[str]", raw: str | None = None):
        pos = m.start()
        line_text = _line_text_at(text, pos)
        scope = parse_allow(line_text)
        if scope is not None and deferments is not None:
            allowmarker.record_marker_deferment(
                deferments, ALLOW_RX, line_text, rel, _line_at(text, pos))
        if allowmarker.is_blanket(scope, FINDING_KINDS):
            suppressed.append(1)
            return
        value = m.group(1) if raw is None else raw
        # A scope naming one kind is applied in `scan_repo`, once the kind
        # this declaration produces is known (find first, subtract second).
        out.append(Declaration(rel, _line_at(text, pos), source, value,
                               normalise_spdx(value), scope))

    if name == "pyproject.toml":
        for m in _PYPROJECT_LICENSE.finditer(text):
            add("pyproject", m)
        for m in _PYPROJECT_CLASSIFIER.finditer(text):
            add("pyproject-classifier", m)
    elif name == "package.json":
        for m in _JSON_LICENSE.finditer(text):
            add("package.json", m)
    elif name in ("Cargo.toml",) or name.endswith(".toml"):
        for m in _TOML_LICENSE.finditer(text):
            add("cargo/toml", m)
    elif name == "setup.cfg":
        for m in _SETUPCFG_LICENSE.finditer(text):
            add("setup.cfg", m)
    elif name.endswith(".gemspec"):
        for m in _GEMSPEC_LICENSE.finditer(text):
            add("gemspec", m)

    if name.lower().startswith("readme"):
        for m in _BADGE_LICENSE.finditer(text):
            add("badge", m, m.group(1).replace("%20", " "))

    for m in _SPDX_HEADER.finditer(text):
        add("spdx-header", m)
    return out


# ---- findings ------------------------------------------------------------------
# The two responses (115/290). `response` is DERIVED from `severity`, so the two
# can never disagree: `medium` is the advisory tier, and anything else — `high`,
# or a severity added later and not yet classified — blocks. Fail-safe: a tier
# is opted into by name, never reached by omission.
RESPONSE_BLOCK = "block"
RESPONSE_ADVISORY = "advisory"
ADVISORY_SEVERITIES = frozenset({"medium"})

# The prefix of the one line that always says how many advisory findings this
# run made. `tools/floor.py`'s `advisory_count_rx` reads it back off the output,
# and `test_floor.py::AdvisoryCountContract` runs the real scanner against that
# pattern.
ADVISORY_COUNT_PREFIX = "licenscan advisory:"


@dataclass
class Finding:
    kind: str          # "no-license" | "unknown-license" | "mismatch" |
                       # "incompatible" | "unknown-declaration" | "expect-mismatch"
    severity: str      # "high" (blocks) | "medium" (advisory)
    message: str
    path: str = ""
    line: int = 0
    # "block" | "advisory", set from `severity` in `__post_init__` and never
    # passed in. A dataclass field (not a property) so `--json` carries it.
    response: str = field(init=False, default=RESPONSE_BLOCK)

    def __post_init__(self) -> None:
        self.response = (RESPONSE_ADVISORY if self.severity in ADVISORY_SEVERITIES
                         else RESPONSE_BLOCK)

    def __setattr__(self, name: str, value: object) -> None:
        # A later change to `severity` re-derives `response`, so the comment
        # above ("can never disagree") holds after construction too, not only
        # at it (160/840 LA8). No code path sets `severity` today.
        object.__setattr__(self, name, value)
        if name == "severity":
            object.__setattr__(
                self, "response",
                RESPONSE_ADVISORY if value in ADVISORY_SEVERITIES
                else RESPONSE_BLOCK)

    @property
    def blocks(self) -> bool:
        return self.response == RESPONSE_BLOCK


def compatibility(repo: str, header: str) -> str:
    """Is a file carrying `header` publishable under repo licence `repo`?
    Returns "ok" | "warn" | "block". Conservative; not legal advice."""
    if header == repo:
        return "ok"
    rf, hf = family(repo), family(header)
    if rf == "permissive" and hf in ("weak-copyleft", "strong-copyleft"):
        return "block"   # cannot relicense copyleft as permissive
    if hf == "unknown" or rf == "unknown":
        return "warn"
    return "warn"        # any other cross-licence mix: inconsistency, human call


@dataclass
class Report:
    repo_license: str | None = None
    repo_license_path: str = ""
    # Set only when a LICENSE exists but is NOT a known SPDX licence: the custom
    # id it names, or CUSTOM_LICENSE. `repo_license is None` alone can't tell
    # "no LICENSE at all" from "a LICENSE we can't name", and those two want
    # opposite treatment downstream.
    repo_license_declared: str | None = None
    findings: list[Finding] = field(default_factory=list)
    # Rule (b): declarations an allow-marker removed, and files an ignore glob
    # skipped. Counted so a clean report cannot look identical to one where
    # everything was exempted.
    suppressed_declarations: int = 0
    files_by_glob: int = 0
    # 020/380: a tracked file read past `MAX_FILE_BYTES` is truncated rather
    # than fully scanned — counted so the cap's cost is visible, never silent
    # (`method/GUARDS.md`, rule b).
    files_truncated: int = 0
    # 115/130 - coverage: text files opened and the lines in them (the LICENSE
    # body included), so a run over an empty or all-ignored tree cannot print
    # the same result as a run over the repo.
    files_opened: int = 0
    lines_read: int = 0
    # 110/060 - the `review-by` dates `.licenscanignore`'s globs declare
    # (`allowmarker.read_ignore_deferments`). A lapsed or unreadable date
    # WARNS and never blocks.
    deferments: list = field(default_factory=list)
    # 110/060 part 4 - the `review-by` dates the line markers declare, filled
    # where each marker is read in `scan_repo`; warn-only, and reported on the
    # same `deferments:` line.
    marker_deferments: list = field(default_factory=list)

    def coverage(self) -> str:
        return report.coverage_line(self.files_opened, self.lines_read)

    def accepted_parts(self) -> list[tuple[int, str]]:
        """What the scan met and then excused by a mechanism the repo wrote
        down (020/040): allow-markers and `.licenscanignore` globs. Not the
        files read truncated past the size cap (a coverage gap, on its own
        count)."""
        return [(self.suppressed_declarations, "declaration(s) by allow-marker"),
                (self.files_by_glob, f"file(s) by {IGNORE_FILE}")]

    def deferment_report(self) -> str:
        return allowmarker.deferment_report(
            IGNORE_FILE, self.deferments + self.marker_deferments)

    @property
    def clean(self) -> bool:
        """Nothing found at ALL, advisory findings included. This is not the
        exit-code question; that is `blocking`."""
        return not self.findings

    @property
    def blocking(self) -> list[Finding]:
        return [f for f in self.findings if f.blocks]

    @property
    def advisory(self) -> list[Finding]:
        return [f for f in self.findings if not f.blocks]


def scan_repo(root: Path, files: list[tuple[str, str]],
              expect: str | None) -> Report:
    """`files` is (relpath, text) for every scanned file. Pure — no I/O — so the
    engine is trivially testable."""
    rep = Report()
    _suppressed: list[int] = []

    # 1. locate + identify the LICENSE body.
    license_bodies = [(rel, txt) for rel, txt in files
                      if rel.rsplit("/", 1)[-1] in LICENSE_FILENAMES]
    if not license_bodies:
        rep.findings.append(Finding(
            "no-license", "high",
            "no LICENSE file found — an open repo with no licence defaults to "
            "all-rights-reserved. Add one before publishing."))
    else:
        rel, txt = license_bodies[0]
        rep.repo_license_path = rel
        rep.repo_license = identify_license_text(txt)
        if rep.repo_license is None:
            # A LICENSE we can't name is still a declaration. Record it as a
            # custom licence so the header checks below still run: the case the
            # old early-stop covered in silence — a proprietary repo about to
            # publish a vendored copyleft file — is the worst one there is.
            m = _LICENSEREF_ID.search(txt)
            rep.repo_license_declared = m.group(1) if m else CUSTOM_LICENSE
            if m is None:
                # GUARDS rule (c): only a REASONED marker retires this warn —
                # a bare marker or a prose mention of the marker text exempts
                # nothing (LC1, ruled 2026-08-06; this site previously keyed
                # on a raw substring). Rule (b): the retirement is tallied,
                # never silent (LC2).
                covering = next(
                    ((n, ln) for n, ln in enumerate(txt.splitlines(), 1)
                     if allowmarker.covers(parse_allow(ln), "unknown-license",
                                           FINDING_KINDS)), None)
                if covering is not None:
                    allowmarker.record_marker_deferment(
                        rep.marker_deferments, ALLOW_RX, covering[1], rel,
                        covering[0])
                    _suppressed.append(1)
                else:
                    rep.findings.append(Finding(
                        "unknown-license", "medium",
                        "LICENSE text not recognised as a known SPDX licence — read "
                        "as a declared custom licence: foreign SPDX headers are still "
                        "checked, declarations can't be verified against it. If that "
                        f"is intended, add '{ALLOW_MARKER}: <reason>' to a line of "
                        "LICENSE, or name an explicit SPDX LicenseRef- id in it.",
                        rel, 1))

    if expect is not None:
        want = normalise_spdx(expect) or expect
        actual = rep.repo_license or rep.repo_license_declared
        if actual is not None and actual != want:
            named = (actual if rep.repo_license is not None
                     else f"not a recognised SPDX licence ({actual})")
            rep.findings.append(Finding(
                "expect-mismatch", "high",
                f"LICENSE is {named} but --expect {want} was asserted.",
                rep.repo_license_path, 1))

    # 2/3. every declaration + header must agree with (or be compatible with) it.
    for rel, txt in files:
        rep.files_opened += 1
        rep.lines_read += txt.count("\n") + (
            1 if txt and not txt.endswith("\n") else 0)
        if rel == rep.repo_license_path:
            continue
        for d in declarations_in(rel, txt, _suppressed, rep.marker_deferments):
            f = _judge(d, rep.repo_license, rep.repo_license_declared)
            # SUBTRACT SECOND: a marker scoped to one kind exempts this
            # declaration only if what it produced is that kind (or nothing —
            # counted, as a marked declaration always was).
            if d.allow is not None and (f is None or f.kind == d.allow):
                _suppressed.append(1)
                continue
            if f is not None:
                rep.findings.append(f)
    rep.suppressed_declarations = len(_suppressed)
    return rep


def _judge(d: Declaration, repo: str | None,
           custom: str | None) -> Finding | None:
    """The finding one declaration produces against the repo licence `repo`
    (or the custom licence `custom` when `repo` has no SPDX name), or None."""
    if d.spdx is None:
        return Finding(
            "unknown-declaration", "medium",
            f"{d.source} declares licence '{d.raw}', not a recognised "
            f"SPDX id — can't verify it.", d.path, d.line)
    if repo is None:
        if custom is None:
            return None  # no LICENSE at all; no-license already flagged
        # The repo licence has no SPDX name, so "does this differ from
        # it" is unanswerable — but the copyleft judgement doesn't need
        # the name. A custom/proprietary licence does not carry GPL/
        # AGPL/LGPL/MPL terms forward, so vendored copyleft under it is
        # the same poison pill as copyleft under a permissive licence.
        if d.source == "spdx-header" and d.spdx in COPYLEFT:
            return Finding(
                "incompatible", "high",
                f"file carries SPDX header {d.spdx} ({family(d.spdx)}) "
                f"but the repo licence is {custom} — copyleft code "
                f"cannot be relicensed under a licence that does not "
                f"carry its terms forward. Bundled deliberately? Say so "
                f"with an allow marker.", d.path, d.line)
        return None
    if d.source == "spdx-header":
        verdict = compatibility(repo, d.spdx)
        if verdict == "block":
            return Finding(
                "incompatible", "high",
                f"file carries SPDX header {d.spdx} ({family(d.spdx)}), "
                f"incompatible with repo licence {repo} — cannot be "
                f"relicensed on publish.", d.path, d.line)
        if verdict == "warn" and d.spdx != repo:
            return Finding(
                "mismatch", "medium",
                f"file SPDX header {d.spdx} differs from repo licence "
                f"{repo} — vendored code needing attention or a stray "
                f"header.", d.path, d.line)
        return None
    if d.spdx != repo:
        return Finding(
            "mismatch", "high",
            f"{d.source} declares {d.spdx} but LICENSE is {repo} — the "
            f"repo contradicts itself.", d.path, d.line)
    return None


# ---- file plumbing (mirrors the sibling scans; kept self-contained) ------------
IgnoreFileError = allowmarker.IgnoreFileError


IGNORE_FILE = ".licenscanignore"


def load_ignore_globs(root: Path) -> list[str]:
    """Globs from `.licenscanignore`, each of which MUST carry a stated reason.
    Single-sourced (115/080 part 2) in `tools/allowmarker.py`; this
    scanner supplies only its own ignore-file name."""
    return allowmarker.load_ignore_globs(root, IGNORE_FILE)


def _ignored(rel: str, globs: list[str]) -> bool:
    return allowmarker.ignored(rel, globs)


def _looks_binary(data: bytes) -> bool:
    return b"\x00" in data[:8192]


def _walk_files(base: Path):
    """Every regular file under `base`, streamed one at a time. Single-sourced
    (115/080 part 1) in `tools/filewalk.py` — see that module's docstring
    for the mechanism and the 020/160 (E9) linked-worktree skip.
    `SKIP_DIR_NAMES` is this scanner's own per-guard parameter, passed in
    rather than shared — here a twelve-name set that additionally prunes
    `dist` and `build`, unlike the ten-name set every sibling scanner uses."""
    return filewalk.walk_files(base, SKIP_DIR_NAMES)


# A single tracked file is capped at this many bytes for scanning purposes
# (020/380): real LICENSE bodies and metadata declarations (pyproject.toml,
# package.json, a README badge line) are KiB-sized, so this is two-plus
# orders of magnitude of headroom, not a realistic ceiling. It bounds the
# pathological case — one huge tracked file — to a fixed read regardless of
# that file's actual size, the same way `_RepoFiles` bounds the tree's total
# size regardless of file COUNT. A capped file's content past the cut is
# simply not read — TRUNCATED, and counted (`Report.files_truncated`), never
# silently mis-scanned as if the file were smaller than it is.
MAX_FILE_BYTES = 8 * 1024 * 1024


def _read_capped(p: Path, truncated: list[int] | None) -> bytes | None:
    """Up to `MAX_FILE_BYTES` of `p`'s content, or None if it can't be read.
    Reads one byte past the cap so truncation can be told apart from a file
    that lands exactly on it, without ever holding more than the cap (+1) in
    memory for this file."""
    try:
        with open(p, "rb") as fh:
            data = fh.read(MAX_FILE_BYTES + 1)
    except OSError:
        return None
    if len(data) > MAX_FILE_BYTES:
        if truncated is not None:
            truncated.append(1)
        data = data[:MAX_FILE_BYTES]
    return data


class _RepoFiles:
    """Every scannable (rel, text) pair under `root` — re-walked from disk on
    EACH iteration, rather than held in memory (020/380).

    `scan_repo` reads `files` TWICE by design — once (a list comprehension)
    to find the LICENSE body, once (a plain loop) to check every other file's
    declarations — and the old `collect_files` built the whole list up front:
    every non-binary tracked file's FULL DECODED TEXT, held simultaneously,
    for the life of the scan. For a real repo that is the tree's entire text
    content in memory at once — the same defect class `secretscan`'s old
    `_walk_files` fixed (there, `Path` objects; here, decoded file bodies,
    which cost far more per entry and do not stop growing at the tree's file
    count).

    Wrapping the walk in an object whose `__iter__` re-walks the tree fresh
    each time it is iterated keeps `scan_repo`'s two-pass algorithm and its
    `files: list[tuple[str, str]]`-shaped call sites (this module's own tests
    included — see `test_licenscan.py`, which passes plain lists and is
    unaffected) working unchanged, while bounding memory to ONE file's
    content at a time regardless of how many files the tree holds or how much
    text is in them. The cost is a second directory walk and a second read
    pass — still linear in bytes read, just twice over — never a second
    CORPUS held in memory."""

    def __init__(self, root: Path, globs: list[str],
                skipped: list[int] | None = None,
                truncated: list[int] | None = None):
        self._root = root
        self._globs = globs
        self._skipped = skipped
        self._truncated = truncated

    def __iter__(self):
        for p in _walk_files(self._root):
            rel = str(p.relative_to(self._root))
            if _ignored(rel, self._globs):
                if self._skipped is not None:
                    self._skipped.append(1)
                continue
            data = _read_capped(p, self._truncated)
            if data is None:
                continue
            if _looks_binary(data):
                continue
            yield rel, data.decode("utf-8", errors="replace")


def collect_files(root: Path, globs: list[str],
                  skipped: list[int] | None = None,
                  truncated: list[int] | None = None) -> "_RepoFiles":
    """Every scannable file under `root`, as a re-iterable of (rel, text)
    pairs — see `_RepoFiles` for why this is no longer a materialised list
    (020/380). Duck-types as the `list[tuple[str, str]]` `scan_repo` expects:
    iterated exactly the way a list would be, just re-walking disk instead of
    replaying a cache."""
    return _RepoFiles(root, globs, skipped, truncated)


def _suppression_line(rep: Report) -> str:
    """Rule (b): known zeros printed, so two runs can be compared."""
    return report.suppressed_line(
        [f"{rep.suppressed_declarations} declaration(s) by allow-marker",
         f"{rep.files_by_glob} file(s) by .licenscanignore",
         f"{rep.files_truncated} file(s) over "
         f"{MAX_FILE_BYTES // (1024 * 1024)} MiB scanned truncated"])


def advisory_count_line(n: int) -> str:
    """The one line that always says how many advisory findings this run made.
    The wording lives in `report.advisory_count_line` (RT6, 160/730), which
    `floor.py`'s `advisory_count_rx` reads back."""
    return report.advisory_count_line("licenscan", n)


def _render_advisory(advisory: list[Finding]) -> list[str]:
    """The advisory detail block. Shares NO wording with the blocking block —
    not the ✗, not "Publish blocked", not the remediation paragraph — so a
    reader skimming two adjacent lists can tell which one stopped the publish
    without reading either closely. It states its own exit-code consequence
    rather than leaving it to be inferred."""
    lines = ["",
             "🟡 ADVISORY FINDINGS — none of these blocked anything.",
             "   Licence friction worth a human look before publishing: a permissive",
             "   header that differs from the repo licence, or a LICENSE or declaration",
             "   this scan cannot read as a known SPDX id. Shown rather than dropped,",
             "   because a mix it cannot judge is not a mix it has cleared."]
    for f in sorted(advisory, key=lambda x: (x.path, x.line)):
        loc = f"{f.path}:{f.line}  " if f.path else ""
        lines.append(report.with_id(
            f"     {loc}[advisory/{f.kind}] {f.message}", "licenscan", f.kind))
    lines.append(f"   Intended? Append '# {ALLOW_MARKER}:<kind>: <reason>' to the line,")
    lines.append("   or add a path glob to .licenscanignore. Not legal advice.")
    return lines


def render_human(rep: Report) -> str:
    blocking, advisory = rep.blocking, rep.advisory
    lic = rep.repo_license or rep.repo_license_declared or "unrecognised"
    lines: list[str] = []
    if not blocking:
        if not advisory:
            lines.append(report.pass_head(
                "licenscan", f"repo licence {lic}, all declarations agree.",
                rep.accepted_parts()))
        else:
            lines.append(report.pass_head(
                "licenscan", f"nothing blocks a publish — repo licence {lic}; "
                             "see the advisory findings below.",
                rep.accepted_parts()))
        # The "all accepted" headline carries no detail, so name the licence
        # here: it is where a person sees a body read wrongly (160/1730 LC11).
        if any(n for n, _ in rep.accepted_parts()):
            lines.append(f"  repo licence {lic}")
        lines.append(_suppression_line(rep))
        lines.append(rep.deferment_report())
        lines.append(rep.coverage())
        lines.append(advisory_count_line(len(advisory)))
        if advisory:
            lines.extend(_render_advisory(advisory))
        return "\n".join(lines)
    lines.append(report.findings_head("licenscan", len(blocking),
                                      tail=f" — repo licence {lic}. Publish blocked.\n"))
    for f in sorted(blocking, key=lambda x: (x.path, x.line)):
        loc = f"  {f.path}:{f.line}  " if f.path else "  "
        lines.append(report.with_id(f"{loc}[{f.severity}/{f.kind}] {f.message}",
                                    "licenscan", f.kind,
                                    marker=f.kind not in UNMARKABLE_KINDS))
    lines.append("")
    lines.append(_suppression_line(rep))
    lines.append(rep.deferment_report())
    lines.append(rep.coverage())
    lines.append(advisory_count_line(len(advisory)))
    lines.append(f"\n  A false positive: append '# {ALLOW_MARKER}: <reason>' to the")
    lines.append("  line, or add a path glob to .licenscanignore. Not legal advice —")
    lines.append("  a conservative flag for a human to resolve before going public.")
    if advisory:
        lines.extend(_render_advisory(advisory))
    return "\n".join(lines)


def _main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="licenscan",
        description="Pre-publish gate: one coherent, compatible licence across the repo.")
    ap.add_argument("root", nargs="?", default=".",
                    help="repo root to scan (default: cwd)")
    ap.add_argument("--expect", default=None, metavar="SPDX",
                    help="assert the repo licence is this SPDX id (e.g. Apache-2.0); "
                         "fail if LICENSE says otherwise (CI use)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--selftest", action="store_true",
                    help="run built-in checks and exit")
    args = ap.parse_args(argv)

    if args.selftest:
        return _selftest()

    root = Path(args.root).resolve()
    if not root.is_dir():
        return report.broken("licenscan", f"not a directory: {root}")

    try:
        globs = load_ignore_globs(root)
    except OSError as e:
        # An unreadable ignore file is a broken scan: exit 2 with a line, not
        # a traceback and Python's 1 (RT4, 160/730).
        return report.cannot_read("licenscan", e)
    _skipped: list[int] = []
    _truncated: list[int] = []
    files = collect_files(root, globs, _skipped, _truncated)
    rep = scan_repo(root, files, args.expect)
    rep.files_by_glob = len(_skipped)
    rep.files_truncated = len(_truncated)
    rep.deferments = allowmarker.read_ignore_deferments(root, IGNORE_FILE)

    blocking, advisory = rep.blocking, rep.advisory
    if args.json:
        print(json.dumps({
            # `clean` keeps its meaning (nothing found at all) and `blocked`
            # tracks the exit code. Two fields, not one redefined, so a
            # consumer written against the old shape cannot start reading a
            # green tick off a run that has advisory findings in it.
            "clean": rep.clean,
            "blocked": bool(blocking),
            # 020/040: beside `clean`, which keeps its meaning.
            **report.verdict_fields(len(blocking), rep.accepted_parts()),
            "counts": {"blocking": len(blocking), "advisory": len(advisory)},
            "repo_license": rep.repo_license,
            "repo_license_declared": rep.repo_license_declared,
            "repo_license_path": rep.repo_license_path,
            "findings": report.finding_dicts("licenscan", rep.findings,
                                             lambda f: f.kind),
            "deferments": allowmarker.deferments_dict(
                rep.deferments + rep.marker_deferments),
            "coverage": report.coverage_dict(rep.files_opened,
                                             rep.lines_read),
        }, indent=2))
    else:
        print(render_human(rep))
    return report.exit_code(len(blocking))


def _selftest() -> int:
    """Prove the engine on any box without the unittest file. Fictional fixtures;
    the licence shapes are the point."""
    apache = ("Apache License\nVersion 2.0, January 2004\n"
              "http://www.apache.org/licenses/")
    mit = ("MIT License\n\nPermission is hereby granted, free of charge, to any "
           "person obtaining a copy of this software")
    gpl3 = "GNU GENERAL PUBLIC LICENSE\nVersion 3, 29 June 2007"
    proprietary = ("Copyright (c) 2026 Fictional Holdings. ALL RIGHTS RESERVED.\n"
                   "No licence to copy, modify or redistribute is granted.")

    checks: list[tuple[str, bool]] = []

    # recognised bodies
    checks.append(("id apache", identify_license_text(apache) == "Apache-2.0"))
    checks.append(("id mit", identify_license_text(mit) == "MIT"))
    checks.append(("id gpl3", identify_license_text(gpl3) == "GPL-3.0"))
    checks.append(("id junk", identify_license_text("hello world") is None))

    # 160/1730 LC4: the bodies that share words with, or name, another licence.
    grant = ("Permission to use, copy, modify, and/or distribute this software "
             "for any purpose with or without fee is hereby granted")
    gnu_mention = ("either the GNU General Public License, Version 2.0, the GNU "
                   "Affero General Public License, Version 3.0")
    for want, body in (
            ("ISC", grant + ", provided that the above copyright notice and "
                    "this permission notice appear in all copies."),
            ("0BSD", grant + "."),
            (None, grant + ", provided that it is not sold."),
            ("Zlib", "This software is provided 'as-is', without any express or "
                     "implied warranty. An acknowledgment would be appreciated "
                     "but is not required. Altered source versions must be "
                     "plainly marked as such."),
            ("CC0-1.0", "Creative Commons Legal Code\n\nCC0 1.0 Universal"),
            ("GPL-3.0", gpl3 + "\n13. Use with the GNU Affero General Public "
                        "License."),
            ("MPL-2.0", "Mozilla Public License Version 2.0\n" + gnu_mention),
            ("EPL-2.0", "Eclipse Public License - v 2.0\n" + gnu_mention)):
        checks.append((f"id {want or 'nothing'}: {body[:24]!r}",
                       identify_license_text(body) == want))

    # normalisation
    checks.append(("norm gplv3", normalise_spdx("GPLv3") == "GPL-3.0"))
    checks.append(("norm classifier",
                   normalise_spdx("License :: OSI Approved :: MIT License") == "MIT"))
    # review B2: modern -only/-or-later/+ forms must resolve to the base id,
    # or a strong-copyleft header mis-tiers from block to unknown-declaration
    checks.append(("norm gpl-2.0-only", normalise_spdx("GPL-2.0-only") == "GPL-2.0"))
    checks.append(("norm agpl-3.0-only", normalise_spdx("AGPL-3.0-only") == "AGPL-3.0"))
    checks.append(("norm gpl-2.0+", normalise_spdx("GPL-2.0+") == "GPL-2.0"))
    only_poison = scan_repo(Path("."), [
        ("LICENSE", apache),
        ("vendor/z.py", "# SPDX-License-Identifier: GPL-2.0-only\n"),  # licenscan:allow: selftest fixture, not a real header
    ], None)
    checks.append(("-only copyleft still blocks",
                   any(f.kind == "incompatible" for f in only_poison.findings)))

    # E2: the OSI trove classifier is the CORRECT declaration for a Python
    # package — it must resolve, and an ambiguous family name must not.
    checks.append(("norm trove apache",
                   normalise_spdx("License :: OSI Approved :: Apache Software "
                                  "License") == "Apache-2.0"))
    checks.append(("norm trove gplv3",
                   normalise_spdx("License :: OSI Approved :: GNU General Public "
                                  "License v3 (GPLv3)") == "GPL-3.0"))
    checks.append(("norm trove bsd stays ambiguous",
                   normalise_spdx("License :: OSI Approved :: BSD License") is None))

    # E1: an unrecognised (proprietary) LICENSE is a DECLARED licence — the
    # header checks must still run under it, which is where the silence hurt.
    prop = scan_repo(Path("."), [
        ("LICENSE", proprietary),
        ("vendor/w.c", "/* SPDX-License-Identifier: GPL-2.0 */\n"),  # licenscan:allow: selftest fixture, not a real header
    ], None)
    checks.append(("proprietary repo still blocks copyleft",
                   any(f.kind == "incompatible" for f in prop.findings)))
    checks.append(("proprietary repo declares a custom licence",
                   prop.repo_license is None
                   and prop.repo_license_declared == CUSTOM_LICENSE))

    # clean repo: apache LICENSE + agreeing pyproject
    clean = scan_repo(Path("."), [
        ("LICENSE", apache),
        ("pyproject.toml", 'license = "Apache-2.0"\n'),
    ], None)
    checks.append(("clean repo", clean.clean))

    # contradiction: apache LICENSE, MIT pyproject
    mism = scan_repo(Path("."), [
        ("LICENSE", apache),
        ("pyproject.toml", 'license = "MIT"\n'),
    ], None)
    checks.append(("declaration mismatch",
                   any(f.kind == "mismatch" and f.severity == "high"
                       for f in mism.findings)))

    # poison pill: permissive repo, GPL header in a file
    poison = scan_repo(Path("."), [
        ("LICENSE", apache),
        ("vendor/x.py", "# SPDX-License-Identifier: GPL-3.0\n"),  # licenscan:allow: selftest fixture, not a real header
    ], None)
    checks.append(("copyleft poison blocks",
                   any(f.kind == "incompatible" for f in poison.findings)))

    # permissive-into-permissive header: a warn, not a block
    mixp = scan_repo(Path("."), [
        ("LICENSE", apache),
        ("vendor/y.py", "// SPDX-License-Identifier: MIT\n"),  # licenscan:allow: selftest fixture, not a real header
    ], None)
    checks.append(("permissive header warns",
                   any(f.kind == "mismatch" and f.severity == "medium"
                       for f in mixp.findings)
                   and not any(f.severity == "high" for f in mixp.findings)))
    # 115/290: a warn REPORTS without blocking; a block still blocks.
    checks.append(("a warn is advisory, not blocking",
                   bool(mixp.advisory) and not mixp.blocking))
    checks.append(("a copyleft poison still blocks",
                   bool(poison.blocking) and not poison.advisory))

    # no LICENSE at all
    none_lic = scan_repo(Path("."), [("pyproject.toml", 'license = "MIT"\n')], None)
    checks.append(("no license flags",
                   any(f.kind == "no-license" for f in none_lic.findings)))

    # --expect assertion
    exp = scan_repo(Path("."), [("LICENSE", apache)], "MIT")
    checks.append(("expect mismatch",
                   any(f.kind == "expect-mismatch" for f in exp.findings)))
    exp_ok = scan_repo(Path("."), [("LICENSE", apache)], "Apache-2.0")
    checks.append(("expect ok", exp_ok.clean))

    ok = True
    for label, passed in checks:
        if not passed:
            print(f"FAIL: {label}")
            ok = False
    print("selftest OK" if ok else "selftest FAILED")
    return 0 if ok else 1



def main(argv: list[str] | None = None) -> int:
    """Exit 2 on an ignore file that grants an exemption with no reason.

    A broken scan is not a pass (the house exit-code contract), and an
    unexplained exemption makes the scan's own scope untrustworthy."""
    return report.guarded_main("licenscan", _main, argv, (IgnoreFileError,))

if __name__ == "__main__":
    sys.exit(main())
