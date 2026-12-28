#!/usr/bin/env python3
"""floor — ONE list of which policy checks run, for every repo and every caller.

WHY THIS FILE EXISTS (the bug it closes, 2026-07-25)
----------------------------------------------------
atelier's scanners were already one-source: a child vendors no scanner code, and
CI fetches `atelier@main` at run time. But the *list of which scanners run* was
copied into every child — 247 lines of `floor.yml` per repo, plus four hard-coded
`run_scan` lines in each clone's pre-commit hook. Code was shared; **policy was
vendored**.

The consequence, measured across the estate on 2026-07-25: of 13 children, 12
carried a `floor.yml` frozen at scaffold time and therefore ran **none** of the
five guards added since — sizescan, datescan, wrapscan, spellscan, reviewscan.
One of those five (sizescan's harvest-integrity gate) had been live in atelier
since 2026-07-22, built after a real incident, and had never executed anywhere
but atelier. When it was finally pointed at one child it found exactly the seven
buried items that child had just spent a session reconstructing by hand.

Nobody was careless. The mechanism simply had no way to reach a repo that had
already been scaffolded, and "remember to update the children" is not a
mechanism. So the fix is not a reminder — it is to leave nothing in the child to
update. This module is the list; the child holds a caller that names no scanner
at all.

That is `PROPAGATION.md`'s own **thin anchor, fat pointer** applied to the
enforcement layer, where it had only ever been applied to doctrine prose. The
same file's closing clause warns "do not mistake the anchor for the enforcement";
the enforcement was the half that got vendored.

THE PLANES — the same policy, two honestly different covers
------------------------------------------------------------
A scanner is not invoked identically everywhere, and pretending otherwise would
be the wrong kind of uniformity:

  hook  a pre-commit gate on a real machine. Boundary scanners read only the
        STAGED diff so the commit hot path stays fast, and leakscan runs with
        --require-terms, so its cover is FULL or the commit does not happen.
        That flag is what makes this paragraph a fact: until it was added, a
        clone with no term list silently got the CI-grade cover described
        below while every artefact here claimed otherwise, and the floor still
        printed a green tick (ADR 0008 cold pass, EP3). A machine can hold the
        list; that is exactly what distinguishes this plane from the next.
  ci    a backstop on a runner nobody configured. Reads the whole TREE (the
        scanners read files, not the log, and a rename breaks a link outside the
        diff). leakscan runs STRUCTURAL-ONLY here and always will: its literal
        person/estate term list is machine-local by design and must never enter
        a repo or a runner (`SECRETS.md`). A degraded, *declared* CI cover is the
        honest answer; the full cover lives on the hook. Declared in prose is
        not enough on its own, so the result also renders 🟡 partial here
        rather than ✅ — identical output for materially different cover is the
        claim, not the check (`Scanner.full_cover_flag`).

  msg   the commit-message plane (`.githooks/commit-msg`, `320/810`). Runs only
        the checks that declare a `msg` template, handing each the message file
        git has just written; nothing else reads it. The pre-commit gate cannot
        do this job: git runs `pre-commit` before the message exists. On CI the
        same checks read the pushed range through their own `ci` template, and
        those findings only report, because a pushed message cannot be fixed
        without rewriting history.

Both planes read this one registry, so a scanner added here reaches every child's
hook and every child's CI at once, with no child edit. A commit-msg hook is a
file each clone installs (`commit_msg_hook_note`, below).

FOUR STATES, NOT TWO — what a green tick is allowed to mean
------------------------------------------------------------
The board draws a line between four materially different things, on every
plane and in `--json` and `--list` alike (three ruled 2026-08-04; the fourth
added 2026-11-28, board 115/550 item 1, the principal's pick "Add the label"):

  ✅ enforced   the check ran and its findings BLOCK. A green tick here is a
                gate that held.
  👁️ warn-only  the check ran, reported, and can never block on what it finds —
                the PARENT's own warn-first wiring, in the registry, for every
                repo. Not a child's decision and not a softening: there is no
                stricter form to soften to.
  ⚠️ advisory   the check runs and reports because THIS CHILD declared it so,
                with a reason and a review date. A blocking check, softened
                here, on the record, until a stated date.
  ⏳ warns until <date>
                the check ran and reports, and cannot block YET: the scanner
                itself is in a dated warning period, for every repo, and blocks
                from that date. The date is read from the scanner's own
                constant (`Scanner.warn_until` names it), never typed twice, so
                the board flips to `✅ enforced` on the day the scanner does.

Until this landed, warn-only entries rendered `✅ enforced` — the same tick a
blocking scanner earns — while printing findings nobody had to act on. That is
EP3's "identical output for materially different cover" one surface over: the
board claimed gate cover the registry never gave it. The state is DERIVED from
the registry entry (`Scanner.warns_only`), never from a list of names beside it,
because a list is the vendored-policy shape this whole file exists to end.
The dated state was missing the same way: `attribscan`, `pdlistscan`,
`namescan` and `quotescan` each carry a date in the scanner, before which a
finding reports and exits 0, and the board printed them `✅ enforced` (the
validators census, 2026-11-23, defect 1).

Read the marks precisely — two of them are about findings that do not block, and
they are not the same fact:

  🟡 secretscan  enforced   (🟡 21 advisory finding(s) — reported, not blocking)
        a BLOCKING check that also reported findings it deliberately passed on
        (E6b; licenscan does the same with its `medium` findings, 115/290,
        leakscan with the hits of rules that are off, and datescan with the
        dating on blockquoted lines, both 115/090).
        This check still gates; these particular findings did not.
  👁️ pathscan    warn-only  (warn-only wiring — reports findings, can never
                             block this build)
        a check that gates NOTHING, whatever it finds, on any repo.

NOTHING IS SILENTLY ABSENT
--------------------------
The old opt-out was "delete the run_scan line" — invisible the moment it was
done, and indistinguishable from a line that was never added. Here a child that
does not enforce a check must SAY SO, in a committed file
(`.atelier-floor.json`), in one of exactly two declared states:

  advisory   the check runs and reports, but does not block. For a repo
             RE-BASELINING onto a newly-adopted hygiene check — the first red is
             the signal, and this is how you keep the signal while you work
             through it. Tracked debt, not a hole — and it states BOTH what the
             debt is and when it comes due:

               "advisory": {
                 "wrapscan": {"why": "adopting the check; 60 findings to
                                      clear", "review-by": "YYYY-MM-DD",
                              "kind": "default"}
               }

             `kind` is optional and says who may move the date (GUARDS.md
             § Who may move a deferment's date): "mandate" (the principal set
             the date for the whole fleet; a child may only tighten it) or
             "default" (a seed; a child may set another). An unlabelled date
             reads as a mandate until the principal says otherwise, so the
             stricter reading holds in the meantime (160/450, DK1, DK11).

             Both `why` and `review-by` are required (C1, ruled 2026-07-28). Until C1 the key
             was a bare list of scanner names carrying neither, so nothing
             distinguished three-days-into-a-cleanup from softened-and-forgotten
             — the exact decay ADR 0008 exists to end, and `disabled` (the
             HARDER opt-out) had demanded a reason all along. A passed
             `review-by` goes red on the floor line AND on the fleet board,
             both saying how many days it has stood, and blocks NOTHING: a
             commit failing on a date set months earlier is how a forcing
             function becomes a --no-verify habit.
  disabled   the check does not run. A deliberate, reviewable choice on the
             record, with a stated reason and, like an advisory, an end date:

               "disabled": {
                 "spellscan": {"why": "no prose to check", "review-by": "YYYY-MM-DD"}
               }

             The bare string (`"spellscan": "no prose to check"`) still parses.
             A missing or passed `review-by` WARNS on the floor line and the
             fleet board and never changes the exit status (320/800: warn-first,
             so no repo goes red; turning it into a block is owed, with a date
             and a fleet probe). The bar on `disabled` board-design checks
             below is separate and unchanged.

VISIBILITY (260/050)
--------------------
A repo declares what it is, `"visibility": "public"` or `"private"`, and the CI
plane (inside Actions only; the hook never touches the network) asks GitHub
what it is NOW. Declared private and GitHub says public is a LIVE BREACH and
the one red here, with a loud alert. Declared public and GitHub says private,
GitHub unreadable, and nothing declared are all 🟡 and never block, so no repo
goes red the day the key exists. It detects and alerts; it cannot stop a flip.
The line says whether GitHub answered live or the event payload stood in for
it. A public declaration also switches on the checks that read it (`pdlistscan`,
`namescan`); tightening the advisory hatches, licenscan and publishscan by it is
not built. The daily external check is `390/020`'s, not built here.

A repo also states its visibility in `CLAUDE.md`, which a session reads first.
The CI plane compares that line with the declared `visibility` (`visibility-
declared`, 115/420): soft, no network, never an exit status. A line it cannot
read is reported as not compared, never as agreement.

`floorfleet.py` reads those declarations across the estate and shows them, so
"this repo is not enforcing X" is a visible board state rather than an absence
nobody can see. **A guard that is off and known is a decision; a guard that is
off and unseen is the failure this file exists to end.**

One key here is the board's alone (320/1010). `ci-off` records that a repo's
CI is off by the principal's ruling, with the ruling's date, a review date and
the not-running states it covers:

  "ci-off": {"why": "<quote or cite the ruling>", "ruled": "YYYY-MM-DD",
             "review-by": "YYYY-MM-DD", "covers": ["actions-off", "no-runs"]}

This file changes nothing on it, since no check runs differently; `floorfleet.py`
reads it and shows the repo as `ruled-off` rather than red until the review
date. Its RULED OFF section is the manual.

Two more keys change how much a check COVERS without removing it — `scope`
(where it looks) and `flags` (how it runs). Neither is an opt-out, so neither
has the two states above; but on a check that may never be softened, both state
a reason, in the same object spelling `advisory` uses:

  "scope": {"leakscan": {"paths": ["src"], "why": "only src/ is shareable"}}
  "flags": {"leakscan": {"args": ["--disable", "ipv4"], "why": "IPs are
                          content in a networking repo"}}

Reason required because the effect is the same as a partial disable and the
route is quieter: `flags` refuses the mode-changing arguments and the ones that
change what a check reads, and any abbreviation argparse would expand to one,
by blocklist (`FORBIDDEN_FLAGS`;
a `scope` path may not start with `-` either), and a blocklist underblocks — a rule switched off by name,
or a positional matching no staged path, shrinks cover without touching it
(ADR 0008 cold pass, EP1; `scope` ruled 2026-07-28, `flags` 2026-08-04). On a
SOFTENABLE check both keys stay reason-free: narrowing a prose check to the
doctrine surface is an ordinary layout fact, and demanding a sentence for it
would make the rule ceremony, so there the object carries `paths` (or `args`)
alone. The bare-list spellings of all three keys, which could carry no reason
at all, were a C1 transition and are retired (C1 phase 2, 020/070): each is now
a config error that names the object spelling.

Which checks may be softened is NOT the child's call: a scanner is softenable
exactly when its registry entry carries an advisory form (`advisory=`
non-None). At HEAD that excludes the boundary scanners (secretscan, leakscan,
conflictscan),
the integrity scanners (linkscan, reviewscan, board) and licenscan — a
burned secret, a leaked personal fact, a committed conflict marker and a
broken link are not re-baselining problems. The boundary exception is
publishscan: it IS softenable, as an adoption aid (children already track the
file it looks for, and a blocking check landing by propagation would red their
next commit), not as a severity tier. Asking for an
advisory state a scanner does not offer is an error, not a silent downgrade.
(This paragraph's earlier only-prose-hygiene list went stale when sizescan
and publishscan gained forms; the registry, not prose, is the authority —
AP2, ruled 2026-08-23.)

`impact` says what a credential of this repo's opens (E6d, `020/140`):

  "impact": {"secretscan": {"mesh_join_code": "estate"}}

`secretscan` reads it, and blocks on a finding beside a key named `estate` that it
would only report beside any other. It can raise a response and never lower one, so
it takes no `why` and no end date. This file reads it through the same function
(`impact.load`), so a bad one is a config error here as it is there, and the floor
line and `--declarations` count the names at each level without printing one. The
schema, and why a public repo may write class words only, is `impact.py`.

THE REPO-LOCAL SEAM — a child may ADD a check, never soften one
----------------------------------------------------------------
Everything above is subtraction: a child says which of atelier's checks it is
not enforcing. There was no addition. A repo with a rule of its own — one that
is genuinely repo-specific and could never be fleet-wide — had nowhere to put
it, because the tracked pre-commit hook is deliberately scanner-agnostic and
this registry is deliberately shared.

The worked case that forced this (`ros`, 2026-07-26): a tripwire whose blocklist
names the estate's own tokens. That list can never live in a shared repo, so the
check can never be a `SCANNERS` line — and with no seam, the repo's only options
were to keep a bespoke hook (falling out of propagation entirely, which is the
defect this whole file exists to end) or to lose the check. Both are worse than
the check running from a declaration the fleet board can see.

So `local` in `.atelier-floor.json` declares checks the CHILD owns:

  "local": {
    "tripwire": {
      "run": "tools/tripwire.py",        (required) repo-relative, inside the repo
      "why": "estate tokens never enter a commit",   (required) one line
      "planes": ["hook"],                 default both — hook-only is legitimate
      "args": ["--staged", "--root", "{root}"],      same templates as above
      "scope": ["src"],                   default the whole repo
      "declares": {...}                   optional: what the check answers to
    }
  }

`declares` takes the five fields a registry entry's `Declares` takes (`rule`,
`grounding`, `purpose_gap`, `window`, `posture`, with `posture_cost` and
`reviewed`); its schema is the design note
`docs/decisions/2026-11-09-1334-check-declaration-standard.md`. It is reported by
`--declarations` and never blocks: a malformed one reads as missing.

Three properties make this an extension point rather than a hole:

  it only ADDS      a local name that collides with a registered scanner is a
                    hard config error. The seam cannot replace, shadow or
                    weaken a fleet check — PROPAGATION's narrow-not-contradict,
                    applied to enforcement.
  it fails CLOSED   a declared check whose script is missing BLOCKS, exactly as
                    a missing shared scanner does. Declaring a check you do not
                    ship is not a way to look guarded.
  it is VISIBLE     local checks are in `--list`, in `--json`, in the render, and
                    on `floorfleet`'s board. A repo's own rules are estate-legible
                    even though their CODE is not shared.

Softening works through the same two spellings as everything else: name a local
check in `advisory` or `disabled` and it reads identically on the board. One
honest difference — a shared scanner's advisory state swaps in that scanner's
own `--warn` form, so its OUTPUT says warning; the floor cannot know a local
check's flags, so advisory there is a floor-level downgrade and the check's own
output will still read as a failure. It does not block; it just still looks
alarming. If that matters, give the check a quieter form and declare it in
`args`.

What this seam is NOT: a way to run arbitrary work in the commit path of a repo
you do not control. `run` must resolve inside the repo being scanned, and it is
invoked directly — never through a shell. It is the child's own code, in the
child's own hook and the child's own CI, which is code both already run.

`checklist`, THE SAME SEAM FOR A REVIEWER (200/080). A rule that needs judgement
has no script to run, so a child declares it as a line its reviewers work
through beside the shared V1-V7 (`REVIEW.md` § *The standing checklist*):

  "checklist": {
    "users-repository": {
      "rule": "writes to `users` go through the repository",   (required)
      "why": "two bypasses skipped the audit trail",            (required)
      "paths": ["src/**/*.go"],           default every change
      "exempt": ["src/migrations/"]       default nothing
    }
  }

No floor check runs these. This file only parses the block, so a malformed one
blocks at commit like any other bad declaration, and `checklist.py` prints it.
It only ADDS: a name that is a V-number is a config error.

FAIL CLOSED
-----------
A gate whose whole job is to block bad commits must not pass silently when its
scanner is missing — that defeats it exactly when it matters most (a child with
no scanners of its own). A missing scanner BLOCKS, with the remedy printed. So
does an unparseable config, an unknown scanner name, and an advisory request for
a scanner that has no advisory form.

WHAT THIS CANNOT SEE — read before trusting a clean run
--------------------------------------------------------
- It runs the scanners; it does not improve them. Every structural blind spot in
  `tools/README.md` ("What these scans cannot see") applies unchanged, and a
  green floor still means "no known shape matched", never "safe to publish".
- It proves the checks ran HERE, in this invocation. Whether a given child's CI
  is wired to call it at all is a different question, and deliberately a
  different tool's job — `floorfleet.py`. This file cannot detect its own
  absence.
- signscan is NOT in this registry. It needs a trust list resolved from the
  child's own atelier pin (never floating main — a floated trust root would let
  anyone with write to atelier mint trust for every child, 2026-07-12 review G7)
  plus a second GitHub-API plane for web-flow commits. It is not a tree scanner
  and forcing it into this shape would misrepresent what it does, so it stays as
  explicit steps in the reusable workflow.
- licenscan is a PUBLISH gate, not an always-on floor: with no LICENSE it
  hard-fails ("all-rights-reserved"), which is right before going public and
  wrong for a private pre-licence repo. It runs only when a child declares the
  licence it expects.

Usage:
  floor.py --plane hook --root <repo>    the pre-commit gate (staged, full cover)
  floor.py --plane ci   --root <repo>    the CI backstop (whole tree)
  floor.py --plane msg  --root <repo> --message-file <f>  the commit-message gate
  floor.py --list                        show the registry and exit
  floor.py --declarations                every check's declaration, field by field
  floor.py --selftest                    prove the logic offline, then exit
"""

from __future__ import annotations

import argparse
import ast
import datetime
import json
import os
import re
import subprocess
import sys
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Literal

CONFIG_NAME = ".atelier-floor.json"
# The two kinds of date GUARDS.md names (§ Who may move a deferment's date).
DATE_KINDS = ("mandate", "default")
# What a repo may declare about itself (260/050). Two values: GitHub's third,
# "internal", is a private-side state, and a repo that is not on GitHub
# publicly or privately has nothing to declare.
VISIBILITIES = ("public", "private")
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# THE BARRED ADVISORY (160/790 HX1, ruled by the principal 2026-11-09: "Bar it",
# and one child to convert). sizescan's cold-content gate is what enforces the board's
# design (the main board a short list of work and its state, the detail of each
# item in a file of its own, never one flat running log). Its ruling was "never
# allow it", and the floor's report-only form was a lane round it that the
# ruling's briefing had not named. A check named here may not be declared
# `advisory` from the date given, however the declaration is spelled and
# however it is reasoned and dated: the config is a ConfigError, so the floor
# blocks and says why. Before that date the declaration still works and the
# check's line carries the date (`Result.barred_from`), so a child that has one
# is told before it turns red, not on the day. One constant compared with the
# UTC clock, with no flag, environment variable or config key that moves it (the
# shape of `leakscan`'s `SHORT_DIGEST_UNTIL`). Once the date has passed and
# no child declares one, the grace path (`Result.barred_from` and its note) can
# go; the bar stays.
ADVISORY_BARRED_FROM: dict[str, datetime.date] = {
    "sizescan": datetime.date(2026, 12, 9),
}
# THE BARRED DISABLE (160/340, the principal, 2026-11-09, asked whether the
# report-only bar should reach the full-off lane too: "Bar both"). `disabled`
# was left open at first, as the lane every check with no advisory form has.
# For this check it is the same lane round the same ruling ("never allow it"):
# a repo that switches the board-design check off keeps a flat running log with
# nothing printing at all. So from the same date, with the same treatment (the
# date named on the check's line, the fleet board and `--json` before it, then a
# ConfigError), a repo may not list a check named here under `disabled`. A repo
# with no board has nothing for the check to read and needs no entry. A
# separate table on purpose, not an alias of the one above, so moving one date
# is a visible edit that the tests then make the author look at.
DISABLED_BARRED_FROM: dict[str, datetime.date] = {
    "sizescan": datetime.date(2026, 12, 9),
}
# C0 controls, DEL, and the C1 range. Config-authored text reaches a terminal
# verbatim, so these are stripped at the parse seam — see `strip_controls`.
# C1 included per FR3 (ruled 2026-08-23): U+009B is a one-character CSI alias
# xterm-lineage terminals honour even in UTF-8 mode, so a C0-only strip left
# the exact repaint C1F3 closed reachable through one byte.
CONTROL_CHARS_RE = re.compile(r"[\x00-\x1f\x7f-\x9f\u2028\u2029]")
# The bidi override and isolate set (U+202A-202E, U+2066-2069), which can
# visually reorder a printed line. ESCAPED to a visible `<U+XXXX>`, not dropped
# (Mike's pick, 2026-11-09, from options offered, board item 020/350): unlike a
# control character these have a legitimate use in right-to-left text, so a
# reader should see that one was there rather than have it vanish, and the
# spoof is defeated either way. Joiners and zero-width spaces (U+200B-200D,
# U+2060, U+FEFF) are left alone: they are ordinary in Indic, Arabic and emoji
# text and reorder nothing. The marks U+200E/F and U+061C are likewise left.
BIDI_CHARS_RE = re.compile(r"[\u202a-\u202e\u2066-\u2069]")

# Arguments whose presence in a plane's template means the check REPORTS its
# findings and never blocks on them. `--warn` is the estate-wide spelling: every
# scanner that has one prints "(--warn: advisory only — not blocking this
# build.)" and returns 0 on findings. Read off the argv rather than declared
# beside it, so a future registry line wired warn-first renders as warn-only
# with no second edit — and cannot be wired warn-first while the board goes on
# printing a green enforcement tick (`Scanner.warns_only`).
WARN_MODE_FLAGS = ("--warn",)

# Placeholders resolved per invocation: {root} = the repo being scanned,
# {docs} = its records tree (configurable — not every child keeps records in
# docs/), {licence} = the SPDX id a publish-ready repo asserts.


@dataclass(frozen=True)
class Advisory:
    """A softened check, with the two facts that stop it becoming permanent.

    `advisory` used to be a bare list of scanner names, carrying no reason and
    no review date — so nothing distinguished "we are three days into adopting
    this check" from "someone softened it and left". `disabled`, the *harder*
    and more visible opt-out, has always required a stated reason; the softer
    one required nothing, which is backwards (Track C, C1, ruled 2026-07-28).

    The bare list parsed through a transition, rendering 🟡 every run so the
    estate could migrate without a flag day. C1 phase 2 (020/070) retired it
    once no child carried it: `_load_advisory` now refuses it with the object
    spelling in the message, so a declaration is held to the full rule or not
    accepted — there is no half-migrated state to reason about."""
    why: str = ""
    review_by: str | None = None  # ISO 8601 date, per CONVENTIONS.md
    # Who may move the date: "mandate" (tighten only), "default" (any move), or
    # None, unlabelled, which reads as a mandate (GUARDS.md, 160/450). Optional
    # so no declaration in the field goes red the day the key lands.
    kind: str | None = None

    def expired(self, today: str) -> bool:
        """Has the review date passed? String comparison is exact for ISO 8601
        dates and needs no timezone reasoning — the format is validated at parse
        precisely so this stays true."""
        return self.review_by is not None and self.review_by < today


@dataclass(frozen=True)
class Scope:
    """WHERE a check looks in this repo, and — for a check that may not be
    softened — WHY it was narrowed.

    Narrowing a boundary or integrity scanner reduces cover on exactly the
    checks a child may never soften, so it states its reason the same way a
    disabled check does (A1 option (b), deferred out of the A1 ruling into C1
    and ruled there, 2026-07-28). No `review-by`: unlike an advisory, a narrowed
    scope is a permanent structural fact about a repo — its shareable subtree is
    smaller than its tree — not dated debt waiting to be cleared."""
    paths: tuple[str, ...] = ()
    why: str = ""


@dataclass(frozen=True)
class Flags:
    """HOW a check runs in this repo, and — for a check that may not be
    softened — WHY it was tuned.

    `scope`'s twin, and deliberately the same shape. The cold pass counselled
    the reason on *both* keys (ADR 0008 cold pass, EP1 counsel (b), ruled
    2026-08-04): either one can shrink a boundary check's real cover without
    ever appearing as `disabled` — `scope` by pointing it at less tree, `flags`
    by turning rules off or appending a positional that matches nothing. The
    `scope` half landed with C1 (2026-07-28); this is the half that did not.

    Also like `scope`, and unlike an advisory: no `review-by`. A repo whose
    subject matter makes a rule a false positive — the networking case, where
    IP and MAC shapes are legitimate content — is stating a permanent fact
    about itself, not dated debt waiting to be cleared."""
    args: tuple[str, ...] = ()
    why: str = ""


@dataclass(frozen=True)
class Unmet:
    """A field the check cannot honestly meet yet. Stating it is what the
    standard asks for (`GUARDS.md` § What every check declares): a reviewer
    can argue with a stated gap and cannot argue with a blank."""
    reason: str          # required, non-empty: why it is unmet
    owed: str = ""       # the board item that would close it, if any


@dataclass(frozen=True)
class Grounding:
    incident: str        # a board item, a verdict path, or "injected: <class>"
    replay: "str | Unmet"  # "tools/test_x.py::Class.test_name" or "…::test_name"


@dataclass(frozen=True)
class Window:
    hook: str                # what the hook plane reads, in words
    ci: str                  # what the CI plane reads, in words
    licensing_context: str   # the facts that would make a match acceptable
    fits: Literal["inside", "outside-directive", "outside-warn-only",
                  "outside-widened"]


@dataclass(frozen=True)
class Declares:
    """What a check states about itself (`115/120`, the design note
    `docs/decisions/2026-11-09-1334-check-declaration-standard.md`).

    REPORTED, NEVER ENFORCED: a missing or `Unmet` field marks the check on
    `--list`, `--declarations`, the CI line and the `--json` key, and no exit
    code on any plane reads any of it. Going red would be a separate decision
    of the principal's, with its own date and fleet probe.

    The citation grammar for `rule` (each string one of): `docs/method/<f>.md
    § Heading` or `docs/build/<f>.md § Heading`, a path under `docs/decisions/`,
    `ADR 0008`, or `board 320/200`. `docs/build/` is added to the note's
    grammar because `REPO-STANDARD.md`, where the personal-data rule lives, is
    there. Prose is not a citation: a restated rule is what this retires."""
    rule: "tuple[str, ...] | Unmet"
    grounding: "tuple[Grounding, ...] | Unmet"
    purpose_gap: "str | Unmet"  # one sentence, a need of the rule
    window: "Window | Unmet"
    posture: "Literal['cheap-failure', 'forbids-the-act'] | Unmet"
    posture_cost: str = ""      # the recovery built, or the freedom given up
    reviewed: str = ""          # the verdict that read the rule against the check


@dataclass(frozen=True)
class Scanner:
    """One check, and exactly how each plane invokes it.

    `hook`/`ci`/`msg` are argument templates; a None plane means the check does
    not run there at all. `msg` is absent by default: only a check written to
    read a commit message declares it. `{msgfile}` in a `msg` template is the
    message file git passed the hook. `advisory` is the argument form that
    reports without blocking —
    None means this check may not be softened (see the module docstring: boundary
    and integrity checks have no advisory form, by design, with one exception:
    publishscan, a boundary check, carries one as an ADOPTION AID — a child
    declares it while it cleans up a file it has not yet been told about — not
    as a severity tier; its registry entry says why).

    That is a different thing from a check's OWN advisory findings
    (`advisory_count`, below): secretscan, licenscan and leakscan have no
    advisory FORM a child may select, and still report some findings without
    blocking. datescan has both: an advisory form, and (115/090) findings it
    reports without blocking in its enforced form.

    `{scope}` is the tree the check reads. `default_scope` says what that is when
    the child declares nothing: the whole repo, or its records subtree.
    """

    name: str
    hook: list[str] | None
    ci: list[str] | None
    advisory: list[str] | None
    why: str
    default_scope: str = "root"  # "root" | "docs"
    opt_in: bool = False  # runs only when the child's config asks for it
    # Set only for a check the CHILD declares (see THE REPO-LOCAL SEAM). The
    # repo-relative path to its script — resolved against the repo being scanned,
    # never against atelier's tools dir, which is the whole point.
    run: str | None = None
    # A local check carries its own scope inline rather than through the shared
    # `scope` map: the child is declaring the check and where it looks in one
    # place, and there is no fleet-wide default to override.
    scope_paths: tuple[str, ...] = ()
    # This check reports findings it deliberately does NOT block on, and states
    # how many on a line this file reads back (`advisory_count_rx`). Set for a
    # check whose advisory findings must reach the board rather than scroll past
    # in its own output — E6b's third consumer leg, ruled 2026-08-04: the count
    # is persistent and cannot quietly vanish. It comes from THIS run's output,
    # never from a stored number, so there is no state file to go stale and
    # nothing to forget to update.
    advisory_count: bool = False
    # The flag that makes this check's cover COMPLETE, for a check whose cover
    # depends on an input the repo does not carry. A plane whose template omits
    # it still passes, but it passes on less — so the result renders as partial
    # rather than as a plain green tick. Without this the two-plane design was
    # asserted and never shown: a structural-only leakscan rendered `✅
    # enforced`, identical to a full-cover one (ADR 0008 cold pass, EP3).
    full_cover_flag: str | None = None
    # This check has NO blocking form at all: its registry argv IS its warn
    # form and it exits 0 whatever it finds. Set only where there is no flag in
    # the argv to read it off — harvestscan and pointerscan were BUILT warn-only
    # (an ungrounded similarity threshold; judgement-adjacent prose), so their
    # templates carry nothing to derive from. The declaration is not
    # free-floating: `_selftest` and `test_floor.py` pin it against the
    # registry's own statement of the same fact — a check with no blocking form
    # declares `advisory` identical to its `hook` form, which is exactly how
    # both entries already said it in prose. Declared and derived must agree, in
    # both directions, or the selftest fails.
    warn_only: bool = False
    # The NAME of a module-level date constant in this check's own script
    # (`ATTRIBUTION_WARN_UNTIL`), for a check in a dated warning period: before
    # that UTC date a finding reports and exits 0, from it the same finding
    # blocks. The name, never the date: the floor reads the date out of the
    # scanner (`warning_period_end`), so the board and the scanner cannot
    # disagree about when the gate starts (115/550 item 1). It applies on every
    # plane whose own form is not already warn-only, and it is the fourth render
    # state (`in_warning_period`), separate from `warn_only` because a dated
    # check has a blocking form and will use it. Fleet checks only.
    warn_until: str | None = None
    # Argument template on the commit-message plane; None for nearly every
    # check. See the class docstring. Keyword-only in practice, so the
    # registry's existing positional entries need no edit.
    msg: list[str] | None = None
    # The advisory form on the CI plane, where it differs from `advisory`: a
    # form that reads the staged diff reads nothing on CI, whose index is HEAD
    # (160/1330 AT4). None means `advisory` serves both planes.
    advisory_ci: list[str] | None = None
    # What this check states about itself (`Declares`, above). None is
    # *missing*: the state a child's `local` check is in until it declares.
    declares: "Declares | None" = None

    @property
    def is_local(self) -> bool:
        return self.run is not None

    def template(self, plane: str) -> list[str] | None:
        """This check's argument template on `plane`, or None."""
        return {"hook": self.hook, "ci": self.ci, MSG_PLANE: self.msg}.get(plane)

    def warns_only(self, plane: str) -> bool:
        """Can this check's FINDINGS block, on this plane?

        The third render state (ruled 2026-08-04). A check wired warn-first
        exits 0 on every finding it reports, so it rendered `✅ enforced` —
        the same green tick a blocking scanner earns — while printing findings
        nobody had to act on. That is EP3's "identical output for materially
        different cover", one surface over: the board was claiming gate cover
        it did not have.

        Derived, never listed. A hand-maintained set of names would drift the
        first time a registry line changed and nothing would say so, which is
        the vendored-policy shape this whole file exists to end. Two honest
        sources, both ON the entry: the flag in the plane's own argv (so
        wiring `--warn` into a registry line cannot leave the board claiming
        the check gates), and `warn_only` for the checks that carry no flag
        because they have no blocking form to switch off.

        What this does NOT say: that the check can never fail. `--warn` is
        about FINDINGS. An environment error, a missing tree, an unparseable
        input still exit non-zero and still block — see `Result.failed`, which
        is deliberately unchanged by this state. A warn-only check that
        returns non-zero has failed for a reason its warn flag was never
        about."""
        argv = self.template(plane)
        if argv is None:
            return False
        return self.warn_only or any(f in argv for f in WARN_MODE_FLAGS)


# THE FOURTH RENDER STATE (115/550 item 1). The plan's word for a check in a
# dated warning period; the board prints it as "warns until <date>".
WARNS_UNTIL = "warns-until"


def _utc_date() -> datetime.date:
    """Today in UTC, as every scanner's own `_utc_today` reads it."""
    return datetime.datetime.now(datetime.timezone.utc).date()


def _is_date_ctor(func: ast.expr) -> bool:
    """`datetime.date` or a bare `date`, the two spellings tools/ uses."""
    if isinstance(func, ast.Attribute):
        return (func.attr == "date" and isinstance(func.value, ast.Name)
                and func.value.id == "datetime")
    return isinstance(func, ast.Name) and func.id == "date"


def read_date_constant(path: Path, const: str) -> datetime.date | None:
    """The value of module-level `const = datetime.date(Y, M, D)` in `path`,
    read from the source and never imported, so a scanner's import-time code
    does not run inside the floor. None when the file is unreadable or the
    constant is missing or not spelled as three integer literals: the caller
    treats that as "cannot say when the gate starts", never as "gates now"."""
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, ValueError):
        return None
    for node in tree.body:
        if isinstance(node, ast.Assign):
            targets, value = node.targets, node.value
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            targets, value = [node.target], node.value
        else:
            continue
        if not any(isinstance(t, ast.Name) and t.id == const for t in targets):
            continue
        if (isinstance(value, ast.Call) and _is_date_ctor(value.func)
                and len(value.args) == 3 and not value.keywords
                and all(isinstance(a, ast.Constant) and type(a.value) is int
                        for a in value.args)):
            try:
                return datetime.date(*(a.value for a in value.args))
            except ValueError:
                return None
        return None
    return None


def warning_period_end(s: Scanner, tools: Path | None = None
                       ) -> datetime.date | None:
    """The date `s` starts to block, read from its own script in `tools`
    (default: the tools dir this file is in). None if it declares none, or if
    the constant cannot be read."""
    if not s.warn_until or s.is_local:
        return None
    base = tools if tools is not None else Path(__file__).resolve().parent
    return read_date_constant(base / f"{s.name}.py", s.warn_until)


def in_warning_period(s: Scanner, plane: str,
                      today: datetime.date | None = None,
                      tools: Path | None = None) -> bool:
    """Is `s` still inside its dated warning period on `plane`? Strictly before
    the date, in UTC, as the scanners compare it. A plane whose form is already
    warn-only stays warn-only: the date never gates a form that carries
    `--warn`. A declared constant that cannot be read counts as inside the
    period, so a broken read can never put the green tick back."""
    if not s.warn_until or s.template(plane) is None or s.warns_only(plane):
        return False
    end = warning_period_end(s, tools)
    if end is None:
        return True
    return (today or _utc_date()) < end


# The board item the registry's Unmet fields are owed by, and the three Unmet
# values that recur. Frozen, so sharing one instance across entries is safe.
_OWED = "115/120"
_GAP_UNSTATED = Unmet("no statement of what the rule needs that the check "
                      "does not measure", _OWED)
_WINDOW_UNSTATED = Unmet("planes readable from the registry argv and comments; "
                         "licensing context not stated", _OWED)
_POSTURE_UNDECLARED = Unmet("undeclared: neither cheap-failure nor "
                            "forbids-the-act is stated", _OWED)
# Settled 2026-11-12: a reasoned allow-marker brings the licensing context inside
# the evidence window (`GUARDS.md` § Before building a check). So these windows
# wait on no question any more, only on someone writing the `fits` answer: that
# the rule needs this context, the marker supplies it, and the corpus shows how
# often one is needed.
_MARKER_COUNTS = ("a reasoned allow-marker brings that context inside the "
                  "window (GUARDS.md, Before building a check); the fits "
                  "answer is still to be written")

# The registry. Adding a line here is how a new policy reaches the whole estate.
SCANNERS: tuple[Scanner, ...] = (
    Scanner(
        "secretscan",
        hook=["--staged", "--root", "{root}", "{scope}"],
        ci=["--root", "{root}", "{scope}"],
        advisory=None,  # a burned secret is burned whatever the repo's visibility
        why="no plaintext credential enters git history",
        # NOT a softening, and the distinction matters: `advisory=None` above
        # still says a child may never soften this check. What this adds is the
        # scanner's OWN second response — findings it reports and passes on —
        # surfaced on the board so widening detection cannot buy coverage that
        # nobody ever reads (E6b, and EI1's "an advisory finding nobody reads is
        # cover, not coverage").
        advisory_count=True,
        declares=Declares(
            rule=("docs/method/SECRETS.md § The boundary's posture — over-flag, "
                  "because detection enables everything",),
            grounding=(Grounding(
                "docs/reviews/2026-07-28-1220-secretscan-fragment-cold.md",
                "tools/test_secretscan.py::BlindSpots2026_07_28."
                "test_prefixed_env_var_flagged"),),
            purpose_gap="the rule is to find every credential so none reaches "
                        "an insecure place; the check reads vendor shapes, "
                        "credential-named keys and mixed-class entropy, so a "
                        "single-case or short secret under a key that does not "
                        "say so is at most an advisory line and never a block",
            window=Window(
                hook="the added lines of the staged diff, and the staged copy "
                     "of the file where a public PEM block's span needs its "
                     "header",
                ci="every line of the tree under the scope",
                licensing_context="that the value is a placeholder, an "
                                  "indirection, a public key or a documented "
                                  "example: the first three read from the line "
                                  "itself, the last as the reason on a "
                                  "reasoned allow-marker; a whole-file ignore "
                                  "glob reads nothing of the line, and the "
                                  "exempt-private-key advisory still looks "
                                  "inside it",
                fits="inside"),
            posture="forbids-the-act",
            posture_cost="a commit holding a credential-shaped value is "
                         "refused unless the line carries a reasoned "
                         "allow-marker; the recovery (rotate, re-mint) is the "
                         "SECRETS doctrine's and this check does not build it",
        ),
    ),
    Scanner(
        "leakscan",
        # --require-terms is what makes "the full cover lives on the hook" a
        # fact rather than a claim. Without it a clone with no machine-local
        # term list silently degraded to a structural-only scan and still
        # rendered `✅ enforced` — CI-grade cover from the plane the design
        # says carries the personal-data boundary. It fails closed with the
        # remedy leakscan already prints; the term list lives in ~/.claude/,
        # outside every repo, so this costs one onboarding step and nothing in
        # CI, which runs the ci template below.
        hook=["--staged", "--root", "{root}", "--require-terms", "{scope}"],
        ci=["--root", "{root}", "{scope}"],  # structural-only: no --require-terms
        advisory=None,  # the personal-data boundary is not a re-baselining matter
        why="the shape of personal/estate data is caught before it is committed",
        full_cover_flag="--require-terms",
        # 115/090: rules that are off (a rule this child names in `flags`
        # `--disable`, and a rule withdrawn for noise) report without
        # blocking, and that count reaches the board. NOT a softening:
        # `advisory=None` above still says a child may never soften this
        # check, and nothing that blocked stops blocking.
        advisory_count=True,
        declares=Declares(
            rule=("docs/build/REPO-STANDARD.md § Repo-craft conventions",),
            grounding=(Grounding(
                "board 320/240",
                "tools/test_leakscan.py::PluralInflection."
                "test_plural_possessive_matches"),),
            purpose_gap="the rule is that personal data is held only for a "
                        "recorded purpose; the check reads shapes and listed "
                        "terms, not purpose, so a person described in "
                        "paraphrase passes",
            window=Window(
                hook="the added lines of the staged diff, each path, and the "
                     "machine-local term list (--require-terms refuses to run "
                     "without it)",
                ci="every line and path of the tree under the scope, without "
                   "the term list, which lives outside every repo",
                licensing_context="that the datum is held for a recorded "
                                  "purpose, read as the reason on a reasoned "
                                  "allow-marker; in a public repo the "
                                  "principal's grant in the closed list is "
                                  "also needed, and a marker is not that "
                                  "grant, so leakscan cannot see it "
                                  "(pdlistscan reads the list)",
                fits="outside-widened"),
            posture="forbids-the-act",
            posture_cost="a line carrying a personal-data shape or a listed "
                         "term is refused without a reasoned allow-marker; a "
                         "published datum cannot be recalled, so there is no "
                         "recovery to build, and a repo whose content is "
                         "legitimately of that shape (a network inventory) "
                         "states so in its flags",
        ),
    ),
    Scanner(
        "conflictscan",
        # STAGED on the hook (the added-lines diff, matching secretscan's/
        # leakscan's own hot-path shape) — a conflict marker committed by a
        # bad merge is new content in the commit that introduces it. WHOLE
        # TREE on CI, the backstop for a marker this machine's hook never
        # saw (roadmap 320/200: the incident this scanner exists to close
        # was found a day later by an unrelated edit, not by any hook).
        hook=["--staged", "--root", "{root}", "{scope}"],
        ci=["--root", "{root}", "{scope}"],
        advisory=None,  # a committed conflict marker is never right, at any repo's stage of cleanup
        why="no unresolved merge-conflict marker reaches git history",
        # Like secretscan and licenscan, NOT a softening: `advisory=None` above
        # still says a child may never soften the conflict-marker check. This
        # is conflictscan's own second response (320/490): a finding it reports
        # without blocking reaches the board as a count rather than scrolling
        # past in its own output. The write tool's markup saved into a file
        # was one until 2026-11-29 and blocks now (320/780).
        advisory_count=True,
        declares=Declares(
            rule=("board 320/200",),
            grounding=(
                Grounding("board 320/200",
                          "tools/test_conflictscan.py::RecordsIndexIncident."
                          "test_the_whole_tree_plane_refuses_it"),
                Grounding("board 320/200",
                          "tools/test_conflictscan.py::RecordsIndexIncident."
                          "test_the_staged_plane_refuses_it"),
            ),
            purpose_gap="the rule is that no broken merge reaches history; the "
                        "check proves a conflict marker is absent, not that "
                        "the merge was resolved correctly, so one resolved by "
                        "keeping both sides or the wrong side passes",
            window=Window(
                hook="the added lines of the staged diff",
                ci="every text file of the tree under the scope",
                licensing_context="that the marker is quoted, as in "
                                  "documentation about merge conflicts: an "
                                  "inline code span reads as a mention, and a "
                                  "reasoned allow-marker or an ignore line "
                                  "with its reason carries the rest",
                fits="inside"),
            posture="forbids-the-act",
            posture_cost="a commit holding an unresolved conflict marker is "
                         "refused and the check has no advisory form; a "
                         "document that quotes the markers needs a reasoned "
                         "marker, and an opener left unclosed makes every "
                         "later separator in that file a finding",
        ),
    ),
    Scanner(
        "linkscan",
        hook=["--root", "{root}", "{scope}"],  # whole tree: a rename breaks links
        ci=["--root", "{root}", "{scope}"],    # outside the diff that caused it
        advisory=None,
        why="internal links resolve — thin anchor, fat pointer needs live pointers",
        declares=Declares(
            rule=Unmet("no doctrine text states that internal links must "
                       "resolve: PROPAGATION.md § The mechanism describes the "
                       "thin anchor and the fat pointer and never says a "
                       "pointer must land, so the rule is written only in "
                       "linkscan's docstring and tools/README.md, neither a "
                       "citation the grammar knows", _OWED),
            grounding=(Grounding(
                "board 020/320",
                "tools/test_linkscan.py::ReferenceDefinitions."
                "test_broken_definition_is_found"),),
            purpose_gap="the rule needs a pointer to land on what the writer "
                        "meant; the check proves the target file and anchor "
                        "exist, so a link that resolves to the wrong place "
                        "passes, and an undefined reference label is never "
                        "seen",
            window=Window(
                hook="every Markdown file of the working tree on disk, not the "
                     "index, so a link to an untracked file resolves here and "
                     "not in CI",
                ci="every Markdown file of the CI checkout",
                licensing_context="that a dangling pointer is deliberate: a "
                                  "link in a code span or fence is an example, "
                                  "and a reasoned allow-marker or an ignore "
                                  "line with its reason carries the rest",
                fits="inside"),
            posture="forbids-the-act",
            posture_cost="a commit and a CI run with a broken internal link "
                         "are refused, and the hook reads the whole tree, so "
                         "a peer's rename can block an unrelated commit; a "
                         "deliberately dangling pointer needs a reasoned "
                         "marker",
        ),
    ),
    Scanner(
        "reviewscan",
        # `--staged` on the hook plane only (320/600): the index copy of each
        # decision record / brief the commit touches, judged whole. Both of
        # its checks are properties of a whole file, so the unit is the file
        # the commit touches, not the line it adds. CI keeps the whole tree.
        hook=["--staged", "--root", "{root}", "{scope}"],
        ci=["--root", "{root}", "{scope}"],
        advisory=None,  # REVIEW.md: omission IS the bug, so it cannot be advisory
        why="a decision record states its review judgement, and a review "
            "brief keeps deferred material in a sibling file",
        declares=Declares(
            rule=("docs/method/REVIEW.md § Review the design, not only the "
                  "build — the earliest review is the cheapest",
                  "docs/method/REVIEW.md § Independence is more than fresh "
                  "context",
                  "docs/decisions/"
                  "2026-07-18-0820-review-the-design-not-only-the-build.md",),
            grounding=(
                Grounding("docs/reviews/2026-07-19-0407-review-trigger-"
                          "sizescan-combined-cold.md",
                          "tools/test_reviewscan.py::LineTest."
                          "test_absence_and_lookalikes_fail"),
                Grounding("docs/reviews/2026-07-21-2158-review-scope-security-"
                          "lens4-cold.md",
                          "tools/test_reviewscan.py::DeferralPlacementTest."
                          "test_deferred_section_with_no_verdict_fails"),
            ),
            purpose_gap="the rule needs an honest review judgement; the check "
                        "proves the line exists, and whether its grounds are "
                        "honest is a reviewer's call",
            window=Window(
                hook="the staged copy of each decision record and review brief "
                     "the commit touches, judged whole",
                ci="every decision record and review brief in the tree",
                licensing_context="that omitting the line or keeping deferred "
                                  "material in the brief is a stated "
                                  "exception: a reviewscan:allow marker with "
                                  "its reason, read from the file itself",
                fits="inside"),
            posture="forbids-the-act",
            posture_cost="a decision record without a review line, and a "
                         "brief carrying a deferred section before any "
                         "verdict, are refused and the check has no advisory "
                         "form; the cost is one line, and the line may say "
                         "that no review is warranted",
        ),
    ),
    Scanner(
        "publishscan",
        # No {scope}: this scanner's unit is the repo's TRACKED SET, not a path
        # list. Narrowing it by directory would be the fail-open the whole
        # ADR 0008 programme exists to end — a check that runs, exits 0, and
        # covers nothing, here by pointing away from the one file that matters.
        hook=["--staged", "--root", "{root}"],
        ci=["--root", "{root}"],
        # Advisory IS offered, unlike its sibling boundary checks, and for a
        # reason that is about adoption rather than severity: eleven children
        # track the allowlist today, and a blocking check landing by
        # propagation would red their next commit for a file they have not yet
        # been told about. A child declares it advisory while it cleans up,
        # with a `why` and a `review-by` like any other advisory declaration.
        advisory=["--warn", "--root", "{root}"],
        why="no file whose publication weakens the repo is tracked — keys, "
            "environment files, logs, dumps, caches and an agent's "
            "unprompted-command allowlist",
        declares=Declares(
            rule=("docs/method/TOOLBOX.md § The command allowlist is part of "
                  "this",
                  "docs/build/REPO-STANDARD.md § The standard file set",),
            grounding=(Grounding(
                "injected: a tracked agent command allowlist (the shape of "
                "rpi F1, whose record is the 260 section README, not a board "
                "item or a verdict)",
                "tools/test_publishscan.py::PatternTest."
                "test_the_grounded_pattern_reds"),),
            purpose_gap="the rule is that no file whose publication weakens "
                        "the repo is tracked; the check knows only listed "
                        "path shapes, so a novel file mapping the repo's "
                        "defences passes",
            window=Window(
                hook="the paths this commit adds, never their contents",
                ci="every tracked path in the checkout, never contents "
                   "(--history, opt-in, adds every path ever added on a "
                   "pushed ref)",
                licensing_context="that the path is a template seed or a "
                                  "deliberate publication: a seed is excluded "
                                  "by shape, a deliberate one is a glob line "
                                  "with its reason in .publishscanignore",
                fits="inside"),
            posture="forbids-the-act",
            posture_cost="a tracked path in the denylist is refused on both "
                         "planes without a reasoned ignore line; a published "
                         "path cannot be unpublished, so prevention is the "
                         "only form, and the allowlist stops being a shared "
                         "reviewable record (TOOLBOX.md names that cost)",
        ),
    ),
    Scanner(
        "sizescan",
        # `--staged` on the hook plane only (320/600): the index copy of each
        # roadmap or archive store the commit touches, judged whole (cold
        # content and live state are properties of a whole file). CI keeps the
        # whole tree. The advisory form drops --check and stays whole-tree,
        # and is BARRED from 2026-12-09 (`ADVISORY_BARRED_FROM`, 160/790 HX1):
        # this check enforces the board's design, which the principal ruled
        # "never allow" a flat running log in, so a report-only lane round it
        # is the one thing it must not offer. The form stays until then so a
        # child that declared it is told, not surprised. After the date
        # delete the form (`advisory=None`) and the grace note, and the
        # forbid-the-act declaration below is the whole of it. The full-off
        # lane, `disabled`, is barred from the same date (160/340,
        # `DISABLED_BARRED_FROM`) for the same reason.
        hook=["--check", "--staged", "--root", "{root}", "{scope}"],
        ci=["--check", "--root", "{root}", "{scope}"],
        advisory=["--root", "{root}", "{scope}"],  # drop --check
        why="current-truth files stay honest; archive stores hold no live "
            "state; no repo's board is a flat running log (the finished "
            "items go to the archive store), and neither a report-only "
            "switch nor an off switch may be used to keep one",
        declares=Declares(
            rule=("docs/method/RECORD.md § The roadmap — one file per item, a "
                  "generated index",
                  "docs/method/GUARDS.md § Acceptance and deferment are "
                  "different things",),
            grounding=(
                Grounding("docs/roadmap/990-done-before-the-split/"
                          "0100-harvest-integrity-invariant-no-live-checkbox-"
                          "i.md",
                          "tools/test_sizescan.py::HarvestIntegrity."
                          "test_live_parent_over_done_children_gates_on_"
                          "parent"),
                Grounding("injected: a completed item on the hot-path roadmap "
                          "(the three-thousand-line roadmap RECORD.md names is "
                          "a sibling's, with no record in this tree)",
                          "tools/test_sizescan.py::ExitContract."
                          "test_check_gates_on_cold_content"),
            ),
            purpose_gap="the rule wants cold content off the hot path; a "
                        "completed item is the only form a machine can name, "
                        "so prose-shaped cold content is detected by nothing",
            window=Window(
                hook="the staged copy of each roadmap or archive store the "
                     "commit touches, judged whole",
                ci="every roadmap and archive store in the tree",
                licensing_context="for cold content none: it is ruled never "
                                  "allowed, and no marker or glob exempts it; "
                                  "for harvest integrity, that a live marker "
                                  "in an archive store is deliberate, as a "
                                  "reasoned header marker",
                fits="inside"),
            posture="forbids-the-act",
            posture_cost="a repo may not keep a flat running log or switch "
                         "the gate off (from 2026-12-09); the remedy is the "
                         "lossless move of finished items to the archive store",
        ),
    ),
    Scanner(
        "board",
        # The split board's one derived file (ADR 2026-08-15): ROADMAP.md is
        # generated from docs/roadmap/, and a committed derived file that can
        # drift from its source is this programme's organising defect — so the
        # check blocks, and the remedy is free at exactly the moment it fires
        # (`board.py rebuild`, stage, retry — the tool's own printed remedy
        # keeps the bare word verbatim; see board.py's `rebuild_cmd`
        # docstring). Repos without a docs/roadmap/ directory are out of
        # scope and pass with that said, not silently.
        #
        # `--check` is a FLAG, not the bare `check` word this used to render:
        # `board.py`'s `action` was the only bare positional-with-`choices`
        # anywhere in this registry, ahead of `paths` in its own signature, so
        # THIS line's own rendered argv (`{scope}` trailing `--root`) bound the
        # scope to `action` and aborted with exit 2 the moment the leading
        # word was ever dropped — reproduced at HEAD 2026-08-17 (roadmap
        # 010/090). `board.py` still accepts the bare word for every OTHER
        # caller pinned to it, but this registry line is the one that must
        # never again pattern-match a neighbour's positional shape.
        #
        # `--staged` at the HOOK, plain at CI (010/020, landed 2026-09-20,
        # BS1's fund). The hook's question is what THIS COMMIT is about to
        # make true, so it reads the git INDEX on both sides — closing the two
        # slips BS1 probed live: an index rebuilt but never staged, and a
        # rebuild that read a sibling's dirty item line off the worktree and
        # baked it in. CI keeps the worktree form because a CI checkout already
        # IS the committed tree, so `--staged` would answer a question CI
        # cannot ask. Safe to put in the registry rather than atelier-only:
        # children do not vendor these tools (ADR 0008) — the hook resolves
        # board.py and floor.py from the SAME atelier checkout, so the flag and
        # the code that understands it can never skew apart, which is what made
        # a previous registry wiring unsafe (2026-09-19, blockscan).
        hook=["--check", "--staged", "--root", "{root}", "{scope}"],
        ci=["--check", "--root", "{root}", "{scope}"],
        advisory=None,  # a stale index is a wrong board; there is no soft form
        why="the generated roadmap index never drifts from its item files",
        # NOT a softening (`advisory=None` above stands): the count is the
        # grace period's notice (010/170), 1 on a run that accepted an old-form
        # index and 0 otherwise, so the one signal that used to survive a green
        # summary is no longer only the CHANGELOG (160/970, PP5). It goes when
        # the grace does, with `board.py`'s LEGACY block.
        advisory_count=True,
        declares=Declares(
            rule=("docs/decisions/2026-08-15-0610-board-store-per-item-files.md",),
            grounding=(Grounding(
                "board 010/020",
                "tools/test_board.py::StagedPlane."
                "test_slip_a_is_caught_on_the_staged_plane"),),
            purpose_gap="the rule is that the index never drifts from the item "
                        "files; the check proves the index is the rebuild of "
                        "them, not that the items are true, so a box ticked "
                        "without the work, or a claim nobody holds, rebuilds "
                        "into a current index",
            window=Window(
                hook="the staged copy of the item files and of the index, read "
                     "by git show, so an unstaged edit changes nothing",
                ci="the item files and the index in the CI checkout",
                licensing_context="none: no exception exists, and a stale "
                                  "index is never right; the one accepted "
                                  "state is an old-form index inside its "
                                  "dated grace, which is counted",
                fits="inside"),
            posture="forbids-the-act",
            posture_cost="a commit whose index is stale against its item "
                         "files is refused and the index cannot be hand "
                         "edited; the remedy is one rebuild command at the "
                         "moment the check fires",
        ),
    ),
    Scanner(
        "datescan",
        # `--staged` on the hook plane only (320/600): see wrapscan below.
        hook=["--staged", "--root", "{root}", "{scope}"],
        ci=["--root", "{root}", "{scope}"],
        advisory=["--warn", "--root", "{root}", "{scope}"],
        why="records date in absolute UTC: no relative-time word where a date "
            "is meant (a bare 'today' with no date cue passes by design)",
        default_scope="docs",
        # 115/090: the dating on a blockquoted (`>`) line, which never blocks,
        # reports instead of passing unseen, and that count reaches the board.
        # Nothing that blocked stops blocking.
        advisory_count=True,
        declares=Declares(
            rule=("docs/method/RECORD.md § Absolute dating, everywhere in the "
                  "record",
                  "docs/method/CONVENTIONS.md § The declared defaults",),
            grounding=(Grounding(
                "injected: a relative-time word in a dated record (the "
                "occurrences S3 cites are undated or locally stamped records, "
                "which the check cannot see)",
                "tools/test_datescan.py::RelativeTimeWords."
                "test_yesterday_flagged"),),
            purpose_gap="the rule also wants every date to be the UTC one "
                        "stamped from date -u and a dated maintenance edit to "
                        "carry its date; the check reads relative-time words "
                        "and date shapes, so a valid ISO date taken from NZ "
                        "local time, the miss the rule was grounded in, and an "
                        "undated edit both pass",
            window=Window(
                hook="the staged copy of each Markdown file, read whole for "
                     "fence context, findings kept on the added lines",
                ci="every Markdown file under the scope, whole tree",
                licensing_context="that the word is a mention and not a use: "
                                  "a quoted span, a code span or a quoted "
                                  "external text, read from the line, and a "
                                  "reasoned allow-marker for the rest; the "
                                  "maintenance-edit clause stays directive, "
                                  "because its licence is the edit's intent, "
                                  "which a text scanner cannot see",
                fits="inside"),
            posture="forbids-the-act",
            posture_cost="a relative-time word, a non-ISO date or an "
                         "impossible ISO date in a Markdown record is refused; "
                         "prose about relative time without quotes needs a "
                         "reasoned marker, and a blockquoted line never "
                         "blocks, so a house callout is reported and not "
                         "gated",
        ),
    ),
    Scanner(
        "wrapscan",
        # `--staged` on the hook plane only (320/600): the hook asks what THIS
        # commit is about to make true, which is the index, not the disk. A
        # working-tree read let one writer's unstaged draft block another's
        # commit and let a staged defect pass once its disk copy was fixed. CI
        # keeps the whole-tree form: its checkout already IS the committed tree.
        # The advisory form stays whole-tree (`--warn`), as it can never block.
        hook=["--staged", "--root", "{root}", "{scope}"],
        ci=["--root", "{root}", "{scope}"],
        advisory=["--warn", "--root", "{root}", "{scope}"],
        why="doctrine prose stays within its column budget",
        default_scope="docs",
        declares=Declares(
            rule=Unmet("no doctrine text states the house column width: it is "
                       "written only in wrapscan's docstring and in the S1 "
                       "candidate of docs/sessions/2026-07-22-1036-invariant-"
                       "candidates.md, neither a citation the grammar knows",
                       _OWED),
            grounding=(
                Grounding("docs/reviews/2026-07-21-2158-review-scope-security-"
                          "lens4-cold.md",
                          "tools/test_wrapscan.py::ShippedWrapClass."
                          "test_a_ninety_column_prose_line_is_flagged"),
                Grounding("docs/reviews/2026-07-22-0244-sl-application-cold.md",
                          "tools/test_wrapscan.py::ShippedWrapClass."
                          "test_a_122_column_prose_line_is_flagged"),
                Grounding("docs/reviews/2026-07-22-0257-interruption-"
                          "resilience-cold.md",
                          "tools/test_wrapscan.py::ShippedWrapClass."
                          "test_two_lines_over_in_one_file_are_both_flagged"),
            ),
            purpose_gap="the rule is wrap hygiene in prose docs, and the check "
                        "measures width only: a ragged wrap or a short stub "
                        "line, which the first of the three shippings also "
                        "left, passes, and a line of wide characters under-"
                        "counts its rendered columns",
            window=Window(
                hook="the staged copy of each Markdown file, read whole for "
                     "fence context, findings kept on the added lines",
                ci="every Markdown file under the scope, whole tree",
                licensing_context="that the overflow is unavoidable: a single "
                                  "unbreakable token, a table row, a heading, "
                                  "a reference definition and fenced or "
                                  "indented code are read from the line, and a "
                                  "reasoned allow-marker or an ignore line "
                                  "carries the rest",
                fits="inside"),
            posture="forbids-the-act",
            posture_cost="a prose line of 86 or more columns on the doctrine "
                         "surface is refused on both planes; the fix is a "
                         "rewrap, and the record stores are outside the scope "
                         "so their one-line-per-entry format is left alone",
        ),
    ),
    Scanner(
        "spellscan",
        # `--staged` on the hook plane only (320/600): the hook asks what THIS
        # commit is about to make true, which is the index, not the disk. A
        # working-tree read let one writer's unstaged draft block another's
        # commit and let a staged defect pass once its disk copy was fixed. CI
        # keeps the whole-tree form: its checkout already IS the committed tree.
        # The advisory form stays whole-tree (`--warn`), as it can never block.
        hook=["--staged", "--root", "{root}", "{scope}"],
        ci=["--root", "{root}", "{scope}"],
        advisory=["--warn", "--root", "{root}", "{scope}"],
        why="NZ-English spelling across the doc surface",
        default_scope="docs",
        declares=Declares(
            rule=("docs/method/CONVENTIONS.md § The declared defaults",),
            grounding=(
                Grounding("docs/reviews/2026-07-10-atelier-foundation.md",
                          "tools/test_spellscan.py::RecordedUsSpellings."
                          "test_q6_synthesize_is_flagged_with_the_nz_spelling"),
                Grounding("docs/reviews/2026-07-22-1021-secrets-access-cold-"
                          "pass.md",
                          "tools/test_spellscan.py::RecordedUsSpellings."
                          "test_sa9_artifact_is_flagged_with_the_nz_spelling"),
            ),
            purpose_gap="the convention is NZ English with macrons, and the "
                        "check reads spelling alternations only, so a missing "
                        "macron passes",
            window=Window(
                hook="the staged copy of each Markdown file, read whole for "
                     "fence context, findings kept on the added lines",
                ci="every Markdown file under the scope, whole tree",
                licensing_context="that the word is a term of art or a mention: "
                                  "a code span, a URL or path, a quoted span, "
                                  "a blockquote and the listed phrases such as "
                                  "an upload-artifact step are read from the "
                                  "line, and a reasoned allow-marker or an "
                                  "ignore line carries the rest",
                fits="inside"),
            posture="forbids-the-act",
            posture_cost="a US spelling with an unambiguous NZ form in a "
                         "Markdown file is refused on both planes; a "
                         "third-party term goes in a code span or carries a "
                         "reasoned marker, and the frozen record stores are "
                         "netted by an ignore file",
        ),
    ),
    Scanner(
        "harvestscan",
        # SCOPED, and the scope is the whole reason this is here at all. Its
        # unscoped form fired on one roadmap commit in four and was shelved on
        # its author's own counsel; its cold pass measured the variant the
        # shelving never did and the principal overturned the verdict on that
        # measurement (HV1, 2026-07-29). `--only-bulk-deletes` is the ruling:
        # 6 in-scope commits in the whole history, 3 warns, all justified.
        # `--staged` is the plane — the index is what the commit is about to be.
        hook=["--staged", "--only-bulk-deletes", "--root", "{root}"],
        # CI compares HEAD against its parent: the working tree IS HEAD there,
        # so `--against HEAD^` asks the same question the hook asks of the index.
        ci=["--against", "HEAD^", "--only-bulk-deletes", "--root", "{root}"],
        # Its one form is warn-only — it never returns non-zero on a finding,
        # because its similarity threshold is honestly ungrounded and a check
        # that cannot ground its constant may not red a build. Declaring the
        # advisory form identical to the enforced one says that here rather
        # than leaving the registry implying a block it will never make.
        advisory=["--staged", "--only-bulk-deletes", "--root", "{root}"],
        why="a roadmap item removed in a bulk deletion arrived somewhere",
        # …and now the board says it too. The line above stated the fact in a
        # comment while the render printed `✅ enforced` beside it, which is
        # the gap between a registry that knows and a reader who is told.
        # There is no `--warn` in the argv to derive this from: harvestscan has
        # no blocking form at all, so the flag was never needed.
        warn_only=True,
        declares=Declares(
            rule=("docs/method/RECORD.md § The roadmap — one file per item, a "
                  "generated index",
                  "docs/method/AUTONOMY.md § Before you destroy or overwrite"),
            grounding=(Grounding(
                "docs/reviews/2026-07-29-1306-b4-harvestscan-cold.md",
                "tools/test_harvestscan.py::RemovedSectionsIncident."
                "test_the_one_lost_item_is_reported_and_the_commit_is_in_"
                "scope"),),
            purpose_gap="the rule wants the principal shown what goes before "
                        "a block leaves a record store, in the roadmap, "
                        "session files, ADRs and reviews alike; the check "
                        "reads only the roadmap, and sees that a removed "
                        "item has no similar survivor, never whether anyone "
                        "was shown the deletion",
            window=Window(
                hook="the index against HEAD, on a net-bulk-delete roadmap "
                     "commit",
                ci="HEAD against its parent, on the same scope",
                licensing_context="that a removed item arrived somewhere, "
                                  "read by a similarity threshold that is "
                                  "honestly ungrounded",
                fits="outside-warn-only"),
            posture="cheap-failure",
            posture_cost="warn-only: a lost item is reported at the commit "
                         "and never blocked, and git keeps the text, so the "
                         "recovery is a revert; a retitled or re-homed item "
                         "can raise a false alarm",
        ),
    ),
    Scanner(
        "pointerscan",
        hook=["--root", "{root}", "{scope}"],
        ci=["--root", "{root}", "{scope}"],
        # Warn-only for the same reason: both detectors read judgement-adjacent
        # text, and the honest posture is to warn at the moment the fix is free
        # — a pointer is fixable in the commit that writes it.
        advisory=["--root", "{root}", "{scope}"],
        why="a queued-review pointer stays refs-only and stays true",
        default_scope="docs",
        warn_only=True,  # same as harvestscan: no blocking form, no flag to read
        declares=Declares(
            rule=("docs/method/REVIEW.md § Independence is more than fresh "
                  "context",),
            grounding=(Grounding(
                "injected: a queued-review pointer seeding the reviewer's "
                "question",
                "tools/test_pointerscan.py::GrammarTest."
                "test_the_live_specimen_is_flagged"),),
            purpose_gap="the rule wants a pointer to steer nothing; the check "
                        "reads wording (a question mark, a list of steering "
                        "phrases, an unbounded delta), so a pointer that "
                        "steers in plain statements passes, and the truth of "
                        "its cycle and queue state rests on the board legend, "
                        "not on the cited text",
            window=Window(
                hook="the working tree's roadmap files",
                ci="the same files in the CI checkout",
                licensing_context="whether a phrase in a pointer steers the "
                                  "pass, judgement-adjacent text the check "
                                  "cannot rule on",
                fits="outside-warn-only"),
            posture="cheap-failure",
            posture_cost="warn-only: a steering pointer still lands, and "
                         "the author is the one reader who can fix it for "
                         "free in the commit that writes it",
        ),
    ),
    Scanner(
        "pathscan",
        # PS5 — the registry promotion (D1, ruled FUND THE RESCOPE 2026-08-04;
        # the rescope landed 2026-08-05). Until this line, pathscan ran from a
        # bespoke step in atelier's OWN ci.yml and reached no child: a check
        # wired into the parent's workflow and nowhere else is the vendored-
        # policy shape ADR 0008 exists to end, one level up. One registry entry
        # retires that step, and the check arrives in every child's hook and
        # every child's CI on their next push, with no child edit. That is the
        # point of the promotion and it should be read as its cost too: eleven
        # children get a new line of output they did not ask for. Warn-only is
        # what makes that affordable.
        #
        # WHOLE TREE ON BOTH PLANES, like linkscan and for the same reason: a
        # rename breaks a NAMED path outside the diff that caused it, so the
        # staged set is the wrong question here.
        hook=["--warn", "--root", "{root}", "{scope}"],
        ci=["--warn", "--root", "{root}", "{scope}"],
        # `--warn` is in the template, not beside it. THE FLIP TO BLOCKING IS A
        # SEPARATE RULING (D1's own words) and this line must not be mistaken
        # for it — dropping `--warn` here is the whole flip, on every repo at
        # once, which is precisely why it is one visible argument rather than a
        # property somewhere else. `warns_only` reads it back off the argv, so
        # the board cannot go on printing an enforcement tick over it.
        advisory=["--warn", "--root", "{root}", "{scope}"],
        why="a repo path named in prose or a backtick span still resolves",
        # The records tree, matching its sibling prose checks — and matching
        # the review's own scope finding, which named records OUT: they name
        # the tree as it stood when they were written and can never come clean
        # without markers that would falsify the record. Since FR2 (ruled
        # 2026-08-23) the TOOL excludes records by default (its
        # RECORDS_GLOBS), so this docs scope is records-safe on a scaffolded
        # child — the default the registry hands out no longer contradicts
        # the rationale above. A repo whose gateable surface is narrower
        # declares it in `.atelier-floor.json`, exactly as it already does
        # for wrapscan and spellscan; `--include-records` widens per run.
        default_scope="docs",
        declares=Declares(
            rule=Unmet("no doctrine text states that a named path must "
                       "resolve: the rule is written only in pathscan's "
                       "docstring and in S2 of docs/sessions/2026-07-22-1036-"
                       "invariant-candidates.md, and the one doctrine "
                       "mention (REVIEW.md, the V5 check) names pathscan as "
                       "the file-exists floor under a stricter rule. S2 also "
                       "exempts inline-code examples, while the check reads "
                       "single backtick spans as live claims", _OWED),
            grounding=(
                Grounding(
                    "docs/reviews/2026-07-10-atelier-foundation.md",
                    "tools/test_pathscan.py::RecordedMissingPaths."
                    "test_h2_a_listed_directory_that_does_not_exist_is_"
                    "flagged"),
                Grounding(
                    "docs/reviews/2026-07-10-post-method-review-batch.md",
                    "tools/test_pathscan.py::RecordedMissingPaths."
                    "test_b14_a_pointer_at_a_map_the_repo_does_not_hold_is_"
                    "flagged"),
            ),
            purpose_gap="the rule wants a named path to be the one meant; the "
                        "check proves it exists somewhere, so a wrong "
                        "reference masked by a same-named file passes, and "
                        "a bare top-level directory outside its known list "
                        "(post-method B11, `templates/`) is never read as a "
                        "path at all",
            window=Window(
                hook="every Markdown file in scope on disk, the working "
                     "tree and not the index",
                ci="the same files in the CI checkout",
                licensing_context="a reasoned pathscan:allow marker on the "
                                  "line (a path in an external repo, a path "
                                  "gitignored by design), and a declared "
                                  "resolution root, both in the file or the "
                                  "repo's own config",
                fits="inside"),
            posture="cheap-failure",
            posture_cost="warn-only: a dangling named path still commits "
                         "and the fix is one edit to the line",
        ),
    ),
    Scanner(
        "stampscan",
        # 020/110 — the registry promotion ST3 barred (2026-07-26 cold pass).
        # Until this line stampscan ran as a bespoke `--warn` step in atelier's
        # own ci.yml and reached no child, because a child's stamp names
        # `source=docs/method/PROPAGATION.md`, which exists only in atelier:
        # all 25 stamped children measured on 2026-11-27 exited 2. The scanner
        # now reads such a source from the atelier checkout AT THE CHILD'S OWN
        # PIN (the review's sharpening: pin-aware, never atelier@main), with the
        # child's placeholder fills put back; the same 25 then read
        # `identical`, and every child exited 0.
        #
        # CI PLANE ONLY (`CI_ONLY`). A stamped floor sits in CLAUDE.md at the
        # repo root, so the scope is the whole tree, and that walk took up to
        # 14 s on the largest children measured: too slow for every commit
        # during a soak. The
        # reusable workflow already checks atelier out with full history (for
        # signscan's pin), so every pin resolves there; a hook-plane line is
        # one more template, later.
        #
        # `--warn` is in the template: drift and an unverified stamp (no pin, a
        # pin the checkout lacks) are reported and never block. A config error
        # (a stamp pointing nowhere, malformed markers) still exits 2, as on
        # every warn-only check (`Result.failed`). THE FLIP TO BLOCKING IS A
        # SEPARATE RULING after an advisory soak, the wrapscan/datescan
        # precedent; it is this one argument (plus `--require-floor-stamp`
        # if he wants an unstamped floor to fail too).
        hook=None,
        ci=["--warn", "--root", "{root}", "{scope}"],
        advisory=["--warn", "--root", "{root}", "{scope}"],
        why="an inlined copy still equals its canonical parent, read at the "
            "repo's own atelier pin",
        declares=Declares(
            rule=("docs/method/PROPAGATION.md § One statement, stamped copies "
                  "— never three originals",),
            grounding=(Grounding(
                "board 320/160",
                "tools/test_stampscan.py::ChildPinResolution."
                "test_stale_pin_compares_against_the_pin_not_head"),),
            purpose_gap="the rule wants every copy to say what its original "
                        "says; the check compares only blocks that carry stamp "
                        "markers, so an unstamped copy is invisible to it",
            window=Window(
                hook="not run on this plane",
                ci="every Markdown file in the CI checkout, each stamp against "
                   "its source in the tree or, for a child, in atelier at the "
                   "child's pin",
                licensing_context="a declared narrow= on a non-floor region, "
                                  "or an allow-marker on one",
                fits="outside-warn-only"),
            posture=_POSTURE_UNDECLARED,
        ),
    ),
    Scanner(
        "indexscan",
        # 200/010, option C as ruled: one generic check that a hand-maintained
        # index names every entry of the directory it maps (the UNLISTED
        # direction; listed-but-missing stays linkscan's and pathscan's), and
        # that no dated index line predates the file it links (the date rule,
        # `320/430`: the `why` below is what `--list` and a CI annotation print,
        # so it names both).
        # ADOPTED PER INDEX — an index with no `indexscan:maps` declaration is
        # never read as one, so this line reaches every child on its next run
        # and checks nothing there until the child declares an index
        # (`test_indexscan.py` pins the undeclared-repo pass at exit 0). Not
        # the registry's `opt_in`, which stays False: that word means a check
        # a repo turns on in its floor file, and this one is on everywhere
        # (IX8 (e), 160/700). One exception to "checks nothing": a line that
        # starts like a declaration must parse, or the scan exits 2 and blocks
        # (IX10).
        # Whole tree on both planes, like linkscan: the file that goes
        # unlisted is in the diff, the index that should name it often is not.
        # WARN-ONLY, adoption-first: `--warn` sits in the template exactly as
        # pathscan's does, so the flip to blocking is one visible argument and
        # a separate ruling, never a side effect.
        hook=["--warn", "--root", "{root}", "{scope}"],
        ci=["--warn", "--root", "{root}", "{scope}"],
        advisory=["--warn", "--root", "{root}", "{scope}"],
        why="a hand-maintained index names every file in the directory it "
            "maps, and no dated line predates the file it links",
        # Fourth requirement (GUARDS.md, declared in `posture` below): MAKES
        # THE FAILURE CHEAP. An unlisted file still commits; the guard names
        # the drift when the fix is one line.
        declares=Declares(
            rule=("board 200/010",),
            grounding=(
                Grounding(
                    "board 200/010",
                    "tools/test_indexscan.py::Unlisted."
                    "test_an_unlisted_file_is_a_finding_and_a_linked_one_is_"
                    "not"),
                Grounding(
                    "board 320/430",
                    "tools/test_indexscan.py::DateRule."
                    "test_a_line_dated_before_its_file_is_flagged"),
            ),
            purpose_gap="whether a file belongs in the index is the "
                        "index-keeper's call; the check sees presence and "
                        "date only",
            window=Window(
                hook="every Markdown file in scope on disk, the working "
                     "tree and not the index, for the indexes that declare "
                     "a mapped directory",
                ci="the same files in the CI checkout",
                licensing_context="a reasoned indexscan:allow marker in the "
                                  "index, naming one entry and giving the "
                                  "reason it is left out, and the "
                                  "declaration's own exclude= and before=",
                fits="inside"),
            posture="cheap-failure",
            posture_cost="an unlisted file still commits; the fix is one line",
        ),
    ),
    Scanner(
        "attribscan",
        # 320/100, slice 2 of 320/810 (the principal, 2026-11-09: "all six,
        # warnings at first and then move to blocking action"). Reads ADDED
        # lines only on both planes, the hook against the index and CI over the
        # whole push (`--range pushed`, the message plane's convention, so a
        # push of three commits is not judged by its tip alone, 160/1330 AT5;
        # `HEAD^` where no base is known): a record's old `ruled` cannot
        # be fixed without rewriting the record, so history is measured
        # (`attribscan` with no plane flag, exit 0), never gated. The warning
        # period is ON THE DATE in attribscan (`ATTRIBUTION_WARN_UNTIL`), so
        # the flip is the constant's and needs no edit here, and `--warn` stays
        # out of the templates: `warns_only` then says what is true, that the
        # check will gate on its date. Its count of warnings reaches the board
        # through `advisory_count`, not the tick alone. `warn_until` names the
        # constant, so the board prints "warns until <date>" read from the
        # scanner, and `✅ enforced` from the day it blocks (115/550 item 1).
        hook=["--staged", "--root", "{root}", "{scope}"],
        ci=["--range", "pushed", "--root", "{root}", "{scope}"],
        # A child may soften it for adoption, with a why and a review-by, like
        # the other judgement-adjacent prose checks. A floor-level softening
        # selects `advisory` on the hook plane and `advisory_ci` on CI, which
        # reads the push as the enforced form does (160/1330 AT4: a `--staged`
        # form on CI read an empty diff and said nothing).
        advisory=["--warn", "--staged", "--root", "{root}", "{scope}"],
        advisory_ci=["--warn", "--range", "pushed", "--root", "{root}", "{scope}"],
        why="an attribution to the principal carries a quotation of him, a "
            "citation of where he said it, or says it is an agent's decision",
        default_scope="docs",
        advisory_count=True,
        warn_until="ATTRIBUTION_WARN_UNTIL",
        declares=Declares(
            rule=Unmet("names board 320/100, no passage of a rule", _OWED),
            grounding=Unmet("320/100's incident class is named; no test "
                            "names an incident", _OWED),
            purpose_gap="the rule wants an attribution to be true; the check "
                        "reads its form, and a quotation can be invented",
            window=Unmet("reads added lines only; " + _MARKER_COUNTS, _OWED),
            posture=_POSTURE_UNDECLARED,
        ),
    ),
    Scanner(
        "pdlistscan",
        # 160/630, slice 3 of 320/810 (the principal, 2026-11-09: "all six,
        # warnings at first and then move to blocking action"). Reads the repo's
        # declared visibility itself (260/050): only `"visibility": "public"` is
        # in scope, so a private child's many markers never reach it and this
        # line costs that child one "not in scope" line. Whole tree on both
        # planes: a marker or listed string is a property of what is tracked, and
        # a file named by the list can change without the diff saying so. On the
        # hook `--staged` reads each file as the commit will hold it (160/1340
        # PN13). The warning period is the date in pdlistscan (`PERSONAL_DATA_WARN_UNTIL`),
        # so `--warn` stays out of these templates, as in attribscan, and
        # `warn_until` names it for the board.
        hook=["--staged", "--root", "{root}"],
        ci=["--root", "{root}"],
        advisory=["--warn", "--root", "{root}"],
        why="in a public repo, personal data stands only where the closed "
            "list names it, and a marker is not a grant",
        advisory_count=True,
        warn_until="PERSONAL_DATA_WARN_UNTIL",
        declares=Declares(
            rule=("docs/build/REPO-STANDARD.md § Repo-craft conventions",),
            grounding=Unmet("160/630 named; no test names the incident",
                            _OWED),
            purpose_gap="the purpose test wants each exception justified by "
                        "the work; the check reads where a string stands and "
                        "never whether the list's reason is good",
            window=Window(
                hook="every tracked file and the closed list, as staged",
                ci="the same, whole tree, as checked out",
                licensing_context="a list entry naming the place, which is a "
                                  "file the check reads",
                fits="inside"),
            posture=_POSTURE_UNDECLARED,
        ),
    ),
    Scanner(
        "sweepscan",
        # 320/060, slice 4 of 320/810 (the principal, 2026-11-09: "all six,
        # warnings at first and then move to blocking action"). HOOK ONLY: the
        # signal is git's GIT_INDEX_FILE, which exists only while a commit is
        # being made, so there is nothing for CI to read. The plan lists it as
        # skipped on that plane rather than pass over it in silence.
        # WARN-ONLY WITH NO DATE, on purpose, and that is a finding: measured
        # over session transcripts it fires on most commits (see the scanner's
        # docstring), so a date would turn noise into a gate. `warn_only` and
        # `advisory` == `hook` say so in the registry's own shape.
        hook=["--root", "{root}"],
        ci=None,
        advisory=["--root", "{root}"],
        why="where sibling worktrees exist, a commit names its files or "
            "declares the whole index",
        advisory_count=True,
        warn_only=True,
        declares=Declares(
            rule=("docs/method/CONCURRENCY.md § The trigger — assume you are "
                  "not the only session",),
            grounding=Unmet("320/060 named; no test names the incident",
                            _OWED),
            purpose_gap="the rule wants a commit to carry only paths its "
                        "author chose; the check sees the commit's form, and "
                        "a named foreign path still lands",
            window=Window(
                hook="the name of git's index file and the worktree list",
                ci="not run: the signal exists only inside a commit",
                licensing_context="that the session meant the whole index, "
                                  "stated by ATELIER_WHOLE_INDEX in the "
                                  "commit's environment",
                fits="outside-warn-only"),
            posture=_POSTURE_UNDECLARED,
        ),
    ),
    Scanner(
        "namescan",
        # 160/360 NP2, slice 5 of 320/810 (the principal, 2026-11-09: "all six,
        # warnings at first and then move to blocking action"). The commit-message
        # plane: this commit's title and branch name, in a repo that declares
        # itself public (260/050), with leakscan's term list and engine. CI
        # reads the pushed range and only reports, so it carries `--warn`; it
        # holds no term list, so there it sees structural shapes, not names; the
        # hook plane has no template because it runs one hook later, from
        # commit-msg. The warning period is the date in namescan
        # (`NAME_WARN_UNTIL`), so `--warn` stays out of the msg template, and
        # `warn_until` names it for the board. Not read anywhere (160/1410
        # NS2): pull-request titles, refs named at push or renamed later, and
        # rebase or cherry-pick replays, which run no commit-msg hook.
        hook=None,
        msg=["--message-file", "{msgfile}", "--root", "{root}",
             "--require-terms"],
        ci=["--warn", "--range", "pushed", "--root", "{root}"],
        advisory=["--warn", "--message-file", "{msgfile}", "--root", "{root}"],
        why="in a public repo, no private name in a branch name or commit title",
        advisory_count=True,
        warn_until="NAME_WARN_UNTIL",
        declares=Declares(
            rule=("docs/method/PROPAGATION.md § The route",),
            grounding=Unmet("160/360's head-ref incidents are named; no test "
                            "names one", _OWED),
            purpose_gap=_GAP_UNSTATED,
            window=Unmet("reads leakscan's terms over titles and branch "
                         "names; " + _MARKER_COUNTS, _OWED),
            posture=_POSTURE_UNDECLARED,
        ),
    ),
    Scanner(
        "quotescan",
        # 160/900 QK1's second counsel, slice 6 of 320/810 (the principal,
        # 2026-11-09: "all six, warnings at first and then move to blocking
        # action"). A commit touching his prompt carries a quotation of him. The
        # commit-message plane, because the say-so lives in the message; CI reads
        # the pushed range and only reports. The warning period is the date in
        # quotescan (`QUOTE_WARN_UNTIL`), so `--warn` stays out of the msg template,
        # and `warn_until` names it for the board.
        # 115/110 added the authority surfaces (AUTONOMY.md, the floor region and
        # its stamped copies in CLAUDE.md, a settings file's `permissions`): the
        # same evidence, reported as advisory findings on every plane and every
        # date, never blocking, because the principal edits them himself. No new
        # entry: same planes, reader and marker, only the paths and severity.
        hook=None,
        msg=["--message-file", "{msgfile}", "--root", "{root}"],
        ci=["--warn", "--range", "pushed", "--root", "{root}"],
        advisory=["--warn", "--message-file", "{msgfile}", "--root", "{root}"],
        why="a commit touching the principal's prompt, or the agent's grant of "
            "authority, carries a quotation in the form of his words",
        advisory_count=True,
        warn_until="QUOTE_WARN_UNTIL",
        declares=Declares(
            rule=Unmet("the prompt slice names board 160/900 finding QK1, no "
                       "passage of a rule; the authority slice (115/110) backs "
                       "AUTONOMY.md § Always confirm, widening your own "
                       "authority, which cited alone would read as covering "
                       "both", _OWED),
            grounding=Unmet("160/900's finding and 115/110's enforcement map "
                            "are named; neither is an incident a test replays",
                            _OWED),
            purpose_gap="the rule wants his say-so on a change to his prompt "
                        "or to the agent's grant; the check reads the form of "
                        "a quotation and cannot tell whose it is, and an "
                        "unstamped floor copy or a widening through any "
                        "settings key but permissions is invisible to it",
            window=Unmet("reads the message, the guarded paths, the floor "
                         "region and stamps, and the permissions key; "
                         + _MARKER_COUNTS, _OWED),
            posture=_POSTURE_UNDECLARED,
        ),
    ),
    Scanner(
        "licenscan",
        hook=["--expect", "{licence}", "{scope}"],
        ci=["--expect", "{licence}", "{scope}"],
        advisory=None,
        why="the declared licence is the one actually asserted",
        opt_in=True,  # only with a declared `licence` — see the docstring
        # Like secretscan, NOT a softening: `advisory=None` above still says a
        # child may never soften this check. What this adds is licenscan's own
        # second response (115/290, ruled 2026-10-16: "Make the warning real"):
        # its `medium` findings are reported and never block, and the count
        # reaches the board rather than scrolling past in its own output.
        advisory_count=True,
        declares=Declares(
            rule=("ADR 0004",),
            grounding=(Grounding(
                "docs/reviews/2026-07-10-post-method-review-batch.md",
                "tools/test_licenscan.py::Normalise."
                "test_only_suffix_header_still_blocks"),),
            purpose_gap="the rule wants a repo safe to publish under one "
                        "licence; the check reads SPDX tags, and a vendored "
                        "file with a prose licence header is invisible to it",
            window=Window(
                hook="every file under the scope in the working tree, for a "
                     "repo that declares a licence",
                ci="the same files in the CI checkout, for the same repos",
                licensing_context="that a copyleft or differing header is a "
                                  "bundled component, not relicensed code: "
                                  "the reason on a reasoned allow-marker or "
                                  "an ignore line",
                fits="inside"),
            posture="forbids-the-act",
            posture_cost="a repo that declares a licence may not carry no "
                         "LICENSE, a contradicting declaration or a copyleft "
                         "header in a permissive repo without a reasoned "
                         "hatch; a repo that declares none gives up nothing "
                         "(opt-in)",
        ),
    ),
)

# Flags a child may NOT add through `flags`. Each would change what a check
# MEANS rather than where it looks — and would do it invisibly, which is the one
# thing this design refuses. Softening has exactly one declared spelling
# (`advisory`), and it is validated against the scanner's own advisory form.
#
# `--binary-entries` (leakscan, G3) is a listing mode that prints manifest
# lines and exits 0 without scanning anything. Passed through `flags` it would
# turn the CI plane's personal-data boundary into a guaranteed pass. On the
# hook plane leakscan refuses it beside `--staged`, but the CI plane carries
# no such pairing. `--value-entries` (secretscan, 320/140) is the same: it prints
# `.secretscanvalues` lines and exits 0 whatever it found.
#
# `--root`, `--terms` and `--staged` (160/980 GM8) are the other kind: they do
# not change the mode but WHAT the check reads. Every template already passes
# `--root`, and a repeated store option keeps the LAST value in argparse, so a
# child's `--root`/`--terms` displaced the template's and `--staged` on the CI
# plane turned the run into a diff scan; each happened to gate more, never
# less, but nothing in the design promised that. A child's `flags` tune a
# check, they do not re-aim it.
#
# `--messages` (320/550) is the same kind as `--binary-entries`: leakscan reads
# the log, reports and exits 0, so through `flags` it would be a guaranteed pass
# over the boundary. `--message-file` and `--range` are the re-aiming kind: a
# message check reads the message it is handed and no other.
FORBIDDEN_FLAGS = {"--warn", "--check", "--selftest", "--json", "--binary-entries",
                   "--root", "--terms", "--staged", "--messages", "--message-file",
                   "--range", "--value-entries"}


def forbidden_flags(args: list[str]) -> list[str]:
    """The arguments in `args` that ARE, or that argparse would expand to, a
    `FORBIDDEN_FLAGS` member. Every scanner parses with argparse's default
    `allow_abbrev=True`, so an exact-match test let `--binary` (or `--self`,
    `--war`) through as the very mode it forbids — and leakscan's listing
    mode or `--selftest` exits 0 without scanning. That would also be the
    route around the G3 adoption grace's cut-off: the grace has no flag, so
    the only way to skip the gate it ends is a mode that never runs it. A
    `--name=value` spelling is judged by its name. No legitimate flag of any
    atelier scanner is a strict prefix of a forbidden one (checked when this
    was written), so the prefix test refuses nothing real. `-h` and `--help`
    (and its prefixes) are judged too: a check handed one prints its usage,
    reads nothing and exits 0 (160/1390 MP2)."""
    bad = []
    for a in args:
        name = a.split("=", 1)[0]
        if name == "-h" or (len(name) > 2 and name.startswith("--")
                            and any(f.startswith(name)
                                    for f in (*FORBIDDEN_FLAGS, "--help"))):
            bad.append(a)
    return bad

BY_NAME = {s.name: s for s in SCANNERS}


def advisory_form(scanner: Scanner, plane: str) -> list[str] | None:
    """The argv a child's advisory declaration selects on `plane`: the entry's
    `advisory_ci` on CI where it has one (160/1330 AT4), else `advisory`."""
    if plane == "ci" and scanner.advisory_ci is not None:
        return scanner.advisory_ci
    return scanner.advisory
# A check named here reads a signal that exists only inside a commit, so it has
# no CI form by design. Named, not inferred from a None, so a dropped `ci=` on
# any other entry still fails the selftest.
HOOK_ONLY = frozenset({"sweepscan"})
# The mirror: a check named here has no hook form, by design and on the record.
# stampscan walks the whole tree (a stamped floor sits in CLAUDE.md at the root)
# and took up to 14 s on the largest children measured on 2026-11-27, against 5
# to 6 s for linkscan's whole-tree walk on the same repos: CI only for its
# advisory soak (020/110). Named for the same reason HOOK_ONLY is.
CI_ONLY = frozenset({"stampscan"})
# The checks that declare a `msg` template. Named so a test notices if a new
# entry starts reading messages without saying so.
MSG_CHECKS = frozenset({"namescan", "quotescan"})

# THE ADVISORY-COUNT CONTRACT (E6b, third consumer leg).
#
# A scanner with `advisory_count=True` prints exactly one line per run stating
# how many findings it reported without blocking — INCLUDING when that number is
# zero. This reads it back off the run's own output.
#
# Why a printed line rather than an import: floor.py runs the scanners as
# subprocesses so a child repo can point at any tools dir, and a scanner needs
# nothing from floor.py. (The scanners are not each copyable ALONE any more -
# they share `filewalk`, `allowmarker` and `report` from this directory, all
# stdlib-only - so the reason is the direction of the dependency, not
# isolation: 160/730 RT5.) Coupling them by import would add one for a single
# integer. The cost of the looser coupling is that wording drift breaks the
# read silently — so it does
# not get to be silent: the scanner prints its known zero, a missing line is
# recorded as `advisory=-1` ("declared a count, produced none") rather than as 0,
# and `test_floor.py::AdvisoryCountContract` runs the real scanner and matches
# this pattern against its real output, from both sides, on every push.
#
# SCANNER-SPECIFIC AND WHOLE-LINE (115/320). The captured output is already one
# scanner's own, so another scanner's count cannot arrive in it. But a scanner's
# own findings print text the scanner does not control: a finding line carries
# the flagged PATH, and a file named `advisory: 77 finding(s).txt` made the old
# unanchored `advisory: N finding(s)` pattern read 77 off a blocking finding
# line, ahead of the real count line below it. So the pattern names the scanner
# and must be the whole line, in the scanner's own wording (the
# `<name> advisory: N finding(s) — reported, not blocking.` line the
# count-carriers build with `report.advisory_count_line`): a finding line continues past
# `finding(s)` with `:LINE  [kind]`, and never matches.
def advisory_count_rx(name: str) -> "re.Pattern[str]":
    return re.compile(
        rf"^[ \t]*{re.escape(name)} advisory:[ \t]*(\d+)[ \t]+finding\(s\)"
        r" — reported, not blocking\.[ \t]*$", re.MULTILINE)


def _read_advisory_count(output: str, name: str) -> int:
    """The count the scanner `name` reported on this run, or -1 unless exactly
    one contract line was there.

    Every count-carrier prints its line once. The last-match rule this replaced
    rested on the count being printed after every finding line, and the writers
    print their advisory list AFTER it: a committed name holding a newline and
    the line's wording forged a second line beneath the real one, and the board
    read that silent 0 (160/860 AV1 = 160/840 LA2 = 160/988 DQ4). Two lines are
    not a count, so they read as -1: the board's 🔴, never a number."""
    found = advisory_count_rx(name).findall(output)
    return int(found[0]) if len(found) == 1 else -1


class ConfigError(RuntimeError):
    """A child's floor config is unusable. Fail closed — never scan on a guess."""


PLANES = ("hook", "ci")
# The commit-message plane stands beside the two tree planes and is deliberately
# not one of `PLANES`: that tuple is what a child's `local` check may declare,
# and a local check has no message file to be handed.
MSG_PLANE = "msg"
# Every key a `local.<name>` declaration may carry. Kept beside the parser that
# reads them so adding a key here and reading it there stay one edit apart —
# a key added to the parser but not to this set would be rejected as unknown,
# which fails in the safe direction (loudly, at parse time).
LOCAL_KEYS = frozenset({"run", "why", "planes", "args", "scope", "declares"})
CHECKLIST_KEYS = frozenset({"rule", "why", "paths", "exempt"})
# Every V-number, not only today's seven: a child's `V8` would collide with the
# next shared line the day it lands.
SHARED_LINE_NAME = re.compile(r"\W*v\W*\d", re.IGNORECASE)


def _inside(root: Path, candidate: Path) -> bool:
    """Is `candidate` the root itself or a path beneath it, after symlinks?

    Both sides resolved, then compared as paths rather than strings —
    `commonpath` treats components as components, so `/x/repo2` is not inside
    `/x/repo` however the prefixes read."""
    try:
        r, c = root.resolve(), candidate.resolve()
        return os.path.commonpath([r, c]) == str(r)
    except (OSError, ValueError):
        # ValueError: different drives/roots — genuinely not inside. OSError: a
        # broken or looping symlink. Neither is a tree this repo can vouch for.
        return False


def _today() -> str:
    """Today, as an ISO 8601 date in UTC. UTC because the estate's records are
    stamped that way (`CONVENTIONS.md`) and because a review date that flips a
    day early or late depending on the committer's timezone would make the
    board disagree with itself across machines."""
    return datetime.datetime.now(datetime.timezone.utc).date().isoformat()


def advisory_barred(name: str, today: str | None = None) -> bool:
    """True when `name` may no longer be declared `advisory`: it is in
    `ADVISORY_BARRED_FROM` and the UTC date is on or after its date. `today` is
    an ISO date for tests; nothing a child can write reaches it."""
    return _barred_on(ADVISORY_BARRED_FROM, name, today)


def disabled_barred(name: str, today: str | None = None) -> bool:
    """True when `name` may no longer be listed under `disabled`: it is in
    `DISABLED_BARRED_FROM` and the UTC date is on or after its date. `today` is
    an ISO date for tests; nothing a child can write reaches it."""
    return _barred_on(DISABLED_BARRED_FROM, name, today)


def _barred_on(table: dict[str, datetime.date], name: str,
               today: str | None) -> bool:
    barred = table.get(name)
    if barred is None:
        return False
    return datetime.date.fromisoformat(today or _today()) >= barred


def _days_over(review_by: str, today: str) -> str:
    """How long an expired advisory has been standing, in words.

    Wording is deliberately identical to `floorfleet._days_over`: the floor
    line and the fleet board describe the same declaration, and two spellings
    of the same age would read as two different facts. (Kept as a twin rather
    than a shared import because the board reads child configs directly and
    does not otherwise depend on this module; if a third caller appears, hoist
    it.)"""
    try:
        days = (datetime.date.fromisoformat(today)
                - datetime.date.fromisoformat(review_by)).days
    except ValueError:
        return "date unreadable"
    if days < 1:
        return "today"
    if days == 1:
        return "1 day over"
    return f"{days} days over"


def strip_controls(value: object) -> object:
    """Remove control characters (C0, DEL, C1 and the two Unicode line and
    paragraph separators) from every string in a parsed
    config document — keys and values, at any depth. Bidi override and isolate
    characters are not removed but ESCAPED to a visible `<U+XXXX>` (see
    `BIDI_CHARS_RE`; 020/350).

    A child's `.atelier-floor.json` is text an operator READS: the `why` on an
    advisory, the reason on a disabled check, a local check's description, all
    print straight to a terminal from here and from the fleet board. A hostile
    or careless child could embed ANSI escape sequences in any of them and
    repaint, clear or spoof the surrounding output — a green tick over a red
    result is one `\\x1b[` away. Stripping at the parse seam closes the whole
    class at once, including the fields that predate it (`disabled` reasons
    always printed raw), rather than per field as each new one is noticed
    (C1 cold pass, C1F3, ruled STRIP C0 CONTROLS AT PARSE 2026-07-28).

    Dropped, not escaped: these characters have no legitimate place in a path,
    a scanner name or a one-line reason, so there is nothing to preserve. It
    also means `_wc`'s newline encoding below can no longer be reached from a
    config string — belt and braces, deliberately kept.

    PUBLIC because `floorfleet` calls it. The C1F3 ruling named "both floor and
    board", and the board reads the same child `.atelier-floor.json` through
    its own tolerant parsers — so it prints the same child-authored strings to
    the same terminal, and had none of this. A second copy of the sanitiser
    over there would be exactly the per-surface list this function exists
    instead of: one of the two would gain a case and the other would not, and
    nothing would say which. One seam, two callers."""
    if isinstance(value, str):
        return BIDI_CHARS_RE.sub(
            lambda m: f"<U+{ord(m.group()):04X}>",
            CONTROL_CHARS_RE.sub("", value))
    if isinstance(value, dict):
        # Two keys that differ only by control characters would silently
        # collapse to one entry, the other dropped — the quiet meaning-change
        # this module refuses everywhere else. Loud instead (FR4, ruled
        # 2026-08-23). ValueError so the board's tolerant reader survives it;
        # Config.load re-raises it as ConfigError on the floor plane.
        out: dict = {}
        for k, v in value.items():
            sk = strip_controls(k)
            if sk in out:
                raise ValueError(
                    f"two config keys collapse to {sk!r} once control "
                    "characters are stripped — refusing the silent merge")
            out[sk] = strip_controls(v)
        return out
    if isinstance(value, list):
        return [strip_controls(v) for v in value]
    return value


def _load_disabled(raw: object) -> tuple[dict[str, str], dict[str, str]]:
    """Parse `disabled`: name -> reason, and name -> review-by where declared.

    Two spellings, as `advisory` had during C1. The legacy bare string is a
    reason with no end date; the object form is `{"why": ..., "review-by": ...}`. A
    missing date is NOT an error (320/800: warn-first, no repo goes red the day
    this lands); a date that is present must be a real ISO 8601 one, as for an
    advisory, because a malformed date is a typo to be told about, not debt."""
    if isinstance(raw, list):
        raise ConfigError(
            f"{CONFIG_NAME}: `disabled` must be an object of "
            '{"scanner": "why"} — a disabled check states its reason'
        )
    if not isinstance(raw, dict):
        raise ConfigError(f"{CONFIG_NAME}: `disabled` must be an object")
    reasons: dict[str, str] = {}
    dates: dict[str, str] = {}
    for name, decl in raw.items():
        if not isinstance(decl, dict):
            reasons[name] = str(decl)
            continue
        unknown = sorted(set(decl) - {"why", "review-by"})
        if unknown:
            raise ConfigError(
                f"{CONFIG_NAME}: `disabled.{name}` has unknown "
                f"key(s): {', '.join(unknown)} (allowed: 'why', 'review-by')"
            )
        reasons[name] = str(decl.get("why", "") or "")
        review_by = decl.get("review-by")
        if review_by:
            review_by = str(review_by)
            if not ISO_DATE_RE.match(review_by):
                raise ConfigError(
                    f"{CONFIG_NAME}: `disabled.{name}.review-by` must be an "
                    f"ISO 8601 date (YYYY-MM-DD), got {review_by!r}"
                )
            try:
                datetime.date.fromisoformat(review_by)
            except ValueError:
                raise ConfigError(
                    f"{CONFIG_NAME}: `disabled.{name}.review-by` is not a "
                    f"real date: {review_by!r}"
                ) from None
            dates[name] = review_by
    return reasons, dates


def _load_advisory(raw: object) -> dict[str, Advisory]:
    """Parse `advisory`: one spelling, the object.

      {"wrapscan": {"why": "...", "review-by": "YYYY-MM-DD"}}   the rule
      ["wrapscan"]                       retired — a config error (C1 phase 2)

    The bare list parsed through the C1 transition so the schema could land
    without breaking every child's CI on the same afternoon (children fetch
    atelier@main at run time, so a hard error here is a flag day for the whole
    estate). It was a transition, not a dialect: phase 2 (020/070) removed it
    after a sweep found no child still carrying it, and the refusal names the
    spelling that replaces it, because the remedy is one edit."""
    if raw is None:
        return {}
    if isinstance(raw, (list, tuple)):
        raise ConfigError(
            f"{CONFIG_NAME}: `advisory` is a bare list of names, the spelling "
            "retired in C1 phase 2 — it carries no reason and no end date. "
            "Declare each softened check as an object: "
            '{"advisory": {"<scanner>": {"why": "...", '
            '"review-by": "YYYY-MM-DD"}}}'
        )
    if not isinstance(raw, dict):
        raise ConfigError(
            f"{CONFIG_NAME}: `advisory` must be an object of "
            '{"scanner": {"why": ..., "review-by": ...}}'
        )

    out: dict[str, Advisory] = {}
    for name, decl in raw.items():
        name = str(name)
        if isinstance(decl, str):
            # The near-miss worth naming: a reason with no date reads like the
            # full spelling and is not. Say which half is missing.
            raise ConfigError(
                f"{CONFIG_NAME}: `advisory.{name}` is a bare reason — it also "
                'needs a review date: {"why": ..., "review-by": "YYYY-MM-DD"}'
            )
        if not isinstance(decl, dict):
            raise ConfigError(
                f"{CONFIG_NAME}: `advisory.{name}` must be an object with "
                "`why` and `review-by`"
            )
        why = str(decl.get("why", "") or "").strip()
        if not why:
            raise ConfigError(
                f"{CONFIG_NAME}: `advisory.{name}` needs a `why` — a softened "
                "check nobody can state the point of is one nobody will "
                "re-enable, and it prints on the fleet board with nothing "
                "beside it"
            )
        review_by = decl.get("review-by")
        if not review_by:
            raise ConfigError(
                f"{CONFIG_NAME}: `advisory.{name}` needs a `review-by` date — "
                "an advisory with no end is the 'honour it manually' failure "
                "wearing a new hat, which is the decay this rule exists to end"
            )
        review_by = str(review_by)
        if not ISO_DATE_RE.match(review_by):
            raise ConfigError(
                f"{CONFIG_NAME}: `advisory.{name}.review-by` must be an ISO "
                f"8601 date (YYYY-MM-DD), got {review_by!r}"
            )
        try:
            datetime.date.fromisoformat(review_by)
        except ValueError as e:
            raise ConfigError(
                f"{CONFIG_NAME}: `advisory.{name}.review-by` is not a real "
                f"date: {review_by!r}"
            ) from e
        unknown = sorted(set(decl) - {"why", "review-by", "kind"})
        if unknown:
            # Same call as the local seam's key check (LS4): a key read past in
            # silence is a declaration the writer believes is doing something.
            raise ConfigError(
                f"{CONFIG_NAME}: `advisory.{name}` has unknown "
                f"{', '.join(repr(k) for k in unknown)} (known: 'why', "
                "'review-by', 'kind')"
            )
        kind = decl.get("kind")
        if kind is not None and kind not in DATE_KINDS:
            raise ConfigError(
                f"{CONFIG_NAME}: `advisory.{name}.kind` must be one of "
                f"{', '.join(repr(k) for k in DATE_KINDS)}, got {kind!r}"
            )
        out[name] = Advisory(why=why, review_by=review_by, kind=kind)
    return out


def _load_scope(raw: object) -> dict[str, Scope]:
    """Parse `scope`: one spelling, the object.

      {"wrapscan": {"paths": ["docs"]}}                         softenable
      {"leakscan": {"paths": ["tiki/"], "why": "..."}}          boundary
      {"wrapscan": ["docs"]}             retired — a config error (C1 phase 2)

    The bare list could never state a reason, so it was refused on a boundary
    check first (bite-now, 2026-08-09) and kept parsing on a softenable one
    until C1 phase 2 (020/070) retired it everywhere. The refusal names the
    object spelling, since the remedy is one edit.

    The `why` is required only for a scanner with no advisory form; a softenable
    check's scope is an ordinary layout fact (A1(b), ruled 2026-07-28). That
    condition cannot be checked here — the registry lookup lives on Config — so
    it is enforced in `Config.validate`."""
    if raw is None:
        return {}
    if not isinstance(raw, dict):
        raise ConfigError(f"{CONFIG_NAME}: `scope` must be an object")

    out: dict[str, Scope] = {}
    for name, decl in raw.items():
        name = str(name)
        if isinstance(decl, (str, list, tuple)):
            raise ConfigError(
                f"{CONFIG_NAME}: `scope.{name}` is a bare path list, the "
                "spelling retired in C1 phase 2. Write it as "
                f'`"{name}": {{"paths": [...]}}`, with a `"why"` beside '
                f"`paths` if {name} is a boundary or integrity check that may "
                "never be softened"
            )
        if not isinstance(decl, dict):
            raise ConfigError(
                f"{CONFIG_NAME}: `scope.{name}` must be an object with `paths` "
                "(and `why`, on a check that may never be softened)"
            )
        raw_paths = decl.get("paths", [])
        if isinstance(raw_paths, str):
            raw_paths = [raw_paths]
        paths = tuple(str(p) for p in (raw_paths or ()))
        if not paths:
            raise ConfigError(
                f"{CONFIG_NAME}: `scope.{name}.paths` is empty — an override "
                "that narrows a check to nothing is a silent hole, not a scope"
            )
        unknown = sorted(set(decl) - {"paths", "why"})
        if unknown:
            raise ConfigError(
                f"{CONFIG_NAME}: `scope.{name}` has unknown "
                f"{', '.join(repr(k) for k in unknown)} (known: 'paths', 'why')"
            )
        out[name] = Scope(paths=paths,
                          why=str(decl.get("why", "") or "").strip())
    return out


def _load_flags(raw: object) -> dict[str, Flags]:
    """Parse `flags`: one spelling, the object, on the same terms as `scope`.

      {"datescan": {"args": ["--some-tuning"]}}                  softenable
      {"leakscan": {"args": ["--disable", "ipv4"], "why": "..."}}    boundary
      {"datescan": ["--some-tuning"]}    retired — a config error (C1 phase 2)

    As with `scope`, the bare list was refused on a boundary check first
    (bite-now, 2026-08-09) and retired everywhere by C1 phase 2 (020/070).

    `args` rather than `flags` for the inner key: it is the word the local seam
    already uses for exactly this thing (`local.<name>.args`), and
    `flags.leakscan.flags` would read as a typo. As with `scope`, the `why` is
    required only for a scanner with no advisory form, and that condition needs
    the registry lookup — so it is enforced in `Config.validate` (EP1(b), ruled
    2026-08-04)."""
    if raw is None:
        return {}
    if not isinstance(raw, dict):
        raise ConfigError(f"{CONFIG_NAME}: `flags` must be an object")

    out: dict[str, Flags] = {}
    for name, decl in raw.items():
        name = str(name)
        if isinstance(decl, (str, list, tuple)):
            raise ConfigError(
                f"{CONFIG_NAME}: `flags.{name}` is a bare argument list, the "
                "spelling retired in C1 phase 2. Write it as "
                f'`"{name}": {{"args": [...]}}`, with a `"why"` beside '
                f"`args` if {name} is a boundary or integrity check that may "
                "never be softened"
            )
        if not isinstance(decl, dict):
            raise ConfigError(
                f"{CONFIG_NAME}: `flags.{name}` must be an object with `args` "
                "(and `why`, on a check that may never be softened)"
            )
        raw_args = decl.get("args", [])
        if isinstance(raw_args, str):
            raw_args = [raw_args]
        args = tuple(str(a) for a in (raw_args or ()))
        if not args:
            raise ConfigError(
                f"{CONFIG_NAME}: `flags.{name}.args` is empty — a declaration "
                "with no arguments in it tunes nothing, and reads as though it "
                "did"
            )
        unknown = sorted(set(decl) - {"args", "why"})
        if unknown:
            raise ConfigError(
                f"{CONFIG_NAME}: `flags.{name}` has unknown "
                f"{', '.join(repr(k) for k in unknown)} (known: 'args', 'why')"
            )
        out[name] = Flags(args=args,
                          why=str(decl.get("why", "") or "").strip())
    return out


def _reject_escaping_scope(where: str, path: str) -> None:
    """Refuse a scope path that names somewhere other than this repo's tree.

    The lexical half of the membership rule — absolute paths and `..` — held
    against a string, before any file system is consulted. `local.run` has had
    exactly this check since the local seam landed; fleet `scope` had neither
    this nor the resolved half, which is the asymmetry TA1 named inside a
    single diff. The resolved half lives at the run guard, where a root to
    resolve against exists."""
    # A scope path renders as a positional, and a positional that starts with
    # `-` is parsed by the scanner as an OPTION: `--binary` would be leakscan's
    # listing mode, which exits 0 without scanning — `flags`' refusal, walked
    # around by the other key (found building the G3 grace, 2026-10-18). A real
    # directory with a leading dash is spelled `./-name`.
    if path.startswith("-"):
        raise ConfigError(
            f"{CONFIG_NAME}: `{where}` path {path!r} starts with '-', so the "
            "check would read it as an option, not a path. Spell a directory "
            "with a leading dash as './-name'."
        )
    p = PurePosixPath(path)
    if p.is_absolute() or ".." in p.parts:
        raise ConfigError(
            f"{CONFIG_NAME}: `{where}` must be a path INSIDE the repo, got "
            f"{path!r}. A scope that names another tree does not narrow the "
            "check, it points it somewhere else — and on the hook plane it "
            "matches nothing at all, which exits 0 and reads as a clean pass."
        )


def _load_declares(raw: object) -> "Declares | None":
    """A child's `local.<name>.declares`, or None if it is malformed.

    Reported as *missing*, never a `ConfigError`, for any shape error here: a
    warn-first field must not be able to fail the floor closed (the design
    note, *How a miss is reported*). The `local` block's strict key checking
    stops at this key's door on purpose."""
    def unmet(v: object) -> "Unmet | None":
        if isinstance(v, dict) and set(v) <= {"unmet", "owed"} \
                and isinstance(v.get("unmet"), str) and v["unmet"].strip():
            owed = v.get("owed", "")
            if not isinstance(owed, str):
                raise ValueError("owed")
            return Unmet(v["unmet"], owed)
        return None

    def text_or_unmet(v: object) -> "str | Unmet":
        u = unmet(v)
        if u is not None:
            return u
        if isinstance(v, str) and v.strip():
            return v
        raise ValueError("expected text or an unmet object")

    try:
        if not isinstance(raw, dict) or set(raw) - {
                "rule", "grounding", "purpose_gap", "window", "posture",
                "posture_cost", "reviewed"}:
            return None
        rule = unmet(raw.get("rule"))
        if rule is None:
            if not isinstance(raw["rule"], list) or not raw["rule"] or not all(
                    isinstance(x, str) and x.strip() for x in raw["rule"]):
                return None
            rule = tuple(raw["rule"])
        grounding = unmet(raw.get("grounding"))
        if grounding is None:
            items = raw["grounding"]
            if not isinstance(items, list) or not items:
                return None
            grounding = tuple(
                Grounding(i["incident"], text_or_unmet(i["replay"]))
                for i in items
                if isinstance(i, dict) and set(i) == {"incident", "replay"}
                and isinstance(i["incident"], str))
            if len(grounding) != len(items):
                return None
        window = unmet(raw.get("window"))
        if window is None:
            w = raw["window"]
            if not isinstance(w, dict) or set(w) != {
                    "hook", "ci", "licensing_context", "fits"} \
                    or w["fits"] not in WINDOW_FITS \
                    or not all(isinstance(v, str) for v in w.values()):
                return None
            window = Window(w["hook"], w["ci"], w["licensing_context"], w["fits"])
        posture = unmet(raw.get("posture"))
        if posture is None:
            if raw["posture"] not in POSTURES:
                return None
            posture = raw["posture"]
        posture_cost = raw.get("posture_cost", "")
        reviewed = raw.get("reviewed", "")
        if not isinstance(posture_cost, str) or not isinstance(reviewed, str):
            return None
        return Declares(rule, grounding, text_or_unmet(raw.get("purpose_gap")),
                        window, posture, posture_cost, reviewed)
    except (KeyError, TypeError, ValueError):
        return None


def _load_local(raw: object) -> tuple[Scanner, ...]:
    """Parse the `local` block into Scanners — the child's own checks.

    Every rejection here is deliberate: a malformed local declaration must not
    become "no check", because the repo declaring it believes it is covered."""
    if isinstance(raw, list):
        raise ConfigError(
            f'{CONFIG_NAME}: `local` must be an object of {{"name": {{...}}}} — '
            "a check is named so it can be softened, disabled and read off the "
            "fleet board by that name"
        )
    if not isinstance(raw, dict):
        raise ConfigError(f"{CONFIG_NAME}: `local` must be an object")

    out: list[Scanner] = []
    for name, decl in raw.items():
        if name in BY_NAME:
            raise ConfigError(
                f"{CONFIG_NAME}: `local.{name}` collides with atelier's own "
                f"{name} — the local seam ADDS checks, it never replaces one. "
                "To vary a fleet check use `scope`/`flags`, or declare it "
                "`advisory`/`disabled` with a reason."
            )
        if not isinstance(decl, dict):
            raise ConfigError(
                f"{CONFIG_NAME}: `local.{name}` must be an object with at least "
                "`run` and `why`"
            )

        # Unknown keys were read past in silence, which relaxed this file's own
        # "a config cannot quietly mean less than it says" invariant exactly
        # where it is enforced for top-level scanner names. The cost is not
        # cosmetic: a `planes` typo leaves the default in place, so a tripwire
        # meant for the hook alone also runs on CI, and an `args` typo silently
        # drops the arguments so the check runs against nothing (local seam cold
        # pass, LS4). Same fail-closed shape as an unknown scanner name.
        unknown_keys = sorted(set(decl) - LOCAL_KEYS)
        if unknown_keys:
            raise ConfigError(
                f"{CONFIG_NAME}: `local.{name}` has unknown "
                f"{', '.join(repr(k) for k in unknown_keys)} "
                f"(known: {', '.join(sorted(LOCAL_KEYS))}). A typo here changes "
                "which planes run or drops the check's arguments, silently."
            )

        run = str(decl.get("run", "") or "").strip()
        why = str(decl.get("why", "") or "").strip()
        if not run:
            raise ConfigError(f"{CONFIG_NAME}: `local.{name}` needs a `run` path")
        if not why:
            # Same rule as a reasoned disable, for the same reason: a check
            # nobody can state the point of is one nobody will maintain, and it
            # prints on the board with nothing beside it.
            raise ConfigError(
                f"{CONFIG_NAME}: `local.{name}` needs a `why` — one line on what "
                "it protects, printed by --list and on the fleet board"
            )
        run_path = PurePosixPath(run)
        if run_path.is_absolute() or ".." in run_path.parts:
            raise ConfigError(
                f"{CONFIG_NAME}: `local.{name}.run` must be a path INSIDE the "
                f"repo, got {run!r}. The seam runs the repo's own committed "
                "code; anything else is not the repo's floor."
            )

        planes = decl.get("planes", list(PLANES)) or []
        if isinstance(planes, str):
            planes = [planes]
        planes = [str(p) for p in planes]
        unknown = [p for p in planes if p not in PLANES]
        if unknown:
            raise ConfigError(
                f"{CONFIG_NAME}: `local.{name}.planes` has unknown "
                f"{', '.join(unknown)} (known: {', '.join(PLANES)})"
            )
        if not planes:
            raise ConfigError(
                f"{CONFIG_NAME}: `local.{name}.planes` is empty — a check that "
                "runs on no plane is a declaration with nothing behind it"
            )

        raw_args = decl.get("args", []) or []
        if isinstance(raw_args, str):
            raw_args = [raw_args]
        args = [str(a) for a in raw_args]

        raw_scope = decl.get("scope", []) or []
        if isinstance(raw_scope, str):
            raw_scope = [raw_scope]
        scope = tuple(str(s) for s in raw_scope)
        if "scope" in decl and not scope:
            raise ConfigError(
                f"{CONFIG_NAME}: `local.{name}.scope` is empty — narrowing a "
                "check to nothing is a silent hole, not a scope"
            )

        out.append(Scanner(
            name=name,
            hook=args if "hook" in planes else None,
            ci=args if "ci" in planes else None,
            # A local check is softenable, and its advisory form is its ONLY
            # form: the floor cannot know this check's flags, so `advisory`
            # downgrades the RESULT rather than the invocation. Stated in the
            # module docstring, because the difference from a fleet scanner's
            # `--warn` is visible in the check's own output.
            advisory=args,
            why=why,
            run=run,
            scope_paths=scope,
            declares=_load_declares(decl.get("declares")),
        ))
    return tuple(out)


@dataclass(frozen=True)
class ReviewLine:
    """One line a child adds to the reviewer's standing checklist."""
    name: str
    rule: str
    why: str
    paths: tuple[str, ...] = ()     # empty: every change
    exempt: tuple[str, ...] = ()


def _load_checklist(raw: object) -> tuple[ReviewLine, ...]:
    """Parse the `checklist` block. Strict for `_load_local`'s reason: a line
    that fails to load must never read as a line nobody declared."""
    if not isinstance(raw, dict):
        raise ConfigError(
            f'{CONFIG_NAME}: `checklist` must be an object of {{"name": {{...}}}}')
    out: list[ReviewLine] = []
    for name, decl in raw.items():
        where = f"`checklist.{name}`"
        if not name.strip():
            raise ConfigError(f"{CONFIG_NAME}: a `checklist` line needs a name")
        if SHARED_LINE_NAME.match(name):
            raise ConfigError(
                f"{CONFIG_NAME}: {where} takes a shared line's number. The "
                "block ADDS lines, it never replaces one: give it a name of "
                "its own. A tighter form of a shared line is a line beside it.")
        if not isinstance(decl, dict):
            raise ConfigError(
                f"{CONFIG_NAME}: {where} must be an object with `rule` and `why`")
        unknown = sorted(set(decl) - CHECKLIST_KEYS)
        if unknown:
            raise ConfigError(
                f"{CONFIG_NAME}: {where} has unknown "
                f"{', '.join(repr(k) for k in unknown)} "
                f"(known: {', '.join(sorted(CHECKLIST_KEYS))})")
        for key in ("rule", "why"):
            if not isinstance(decl.get(key), str) or not decl[key].strip():
                raise ConfigError(f"{CONFIG_NAME}: {where} needs a `{key}`, one line of text")
        globs: dict[str, tuple[str, ...]] = {}
        for key in ("paths", "exempt"):
            value = decl.get(key, [])
            value = [value] if isinstance(value, str) else value
            if key in decl and not value:
                raise ConfigError(
                    f"{CONFIG_NAME}: {where}.{key} is empty; leave the key out "
                    "to mean " + ("every change" if key == "paths" else "no exemption"))
            if not isinstance(value, list):
                raise ConfigError(f"{CONFIG_NAME}: {where}.{key} must be a list of path globs")
            for g in value:
                # Each refused shape matches no repo-relative path, ever, so the
                # line (or its exemption) would silently never apply.
                if (not isinstance(g, str) or not g.strip() or g != g.strip()
                        or g.startswith(("/", "!", "./")) or ".." in g.split("/")):
                    raise ConfigError(
                        f"{CONFIG_NAME}: {where}.{key} has {g!r}; write each glob "
                        "as a path from the repo root, with no leading `/`, `./` "
                        "or `!` and no `..`")
            globs[key] = tuple(value)
        out.append(ReviewLine(name=name, rule=decl["rule"].strip(),
                              why=decl["why"].strip(), **globs))
    return tuple(out)


def _load_impact(root: Path) -> dict[str, dict[str, int]]:
    """The `impact` block, judged by the function `secretscan` judges it with
    (`impact.load`), so the two cannot disagree about a good one."""
    import impact  # beside this file, as `allowmarker` is
    try:
        declared = impact.load(root)
    except impact.ImpactError as e:
        raise ConfigError(str(e)) from e
    return {guard: got.counts() for guard, got in declared.items() if got}


def impact_note(counts: dict[str, int]) -> str:
    """How the floor line and `--declarations` say it; empty for none."""
    import impact
    return (f"impact declared by key name: {impact.summary(counts)}"
            if counts else "")


@dataclass
class Config:
    docs: str = "docs"
    licence: str | None = None
    # "public" or "private": what this repo says it is, checked against GitHub
    # on the CI plane (260/050). None is undeclared, which warns and never
    # blocks, so no repo goes red the day the key exists.
    visibility: str | None = None
    advisory: dict[str, Advisory] = field(default_factory=dict)
    disabled: dict[str, str] = field(default_factory=dict)  # name -> reason
    # name -> ISO review-by date, for a `disabled` entry that declares one. A
    # parallel map so `disabled` keeps its shape (name -> reason) for every
    # reader of it; an entry with no date here is the legacy bare string or an
    # object that left it out, and warns (320/800).
    disabled_review_by: dict[str, str] = field(default_factory=dict)
    # Per-scanner overrides of WHERE a check looks. atelier itself needs this
    # (its prose checks are scoped to the doctrine surface, not all of docs/) and
    # so does any repo whose shareable subtree is narrower than its whole tree —
    # a networking repo scanning only the part that can go public, say. Modelling
    # it as config rather than special-casing the parent is what lets atelier run
    # the SAME floor it ships: a parent with its own private list would be the
    # two-lists bug all over again, one level up.
    #
    # A narrowed scope reduces cover, so it is read out estate-wide on the
    # `floorfleet` board and in its --json (the 🔎 line). Say it here only
    # because it is true here: this comment previously claimed estate-wide
    # visibility that `floorfleet` did not implement, which is the honesty
    # defect the apex forbids and was the reason a shrunken scope went
    # unreported (ADR 0008 cold pass, EP1/EP2).
    scope: dict[str, Scope] = field(default_factory=dict)
    # Per-scanner extra arguments — for a check that needs tuning to a repo's
    # subject matter rather than its layout. A networking repo disabling
    # leakscan's IP/MAC rules is the worked case: those shapes are legitimate
    # CONTENT there, not leaked estate data. This genuinely weakens a check,
    # which is why it lives in a committed file and is read out estate-wide by
    # `floorfleet` (the 🔧 line) — declared and visible, never quietly applied.
    # `tools/test_floorfleet.py` pins both lines, so the claim stays checkable
    # rather than becoming true once and drifting back.
    #
    # And on a check that may NEVER be softened it states a reason, exactly as
    # `scope` does and for the same reason — both keys reduce real cover on the
    # checks a child may not turn off (EP1(b), ruled 2026-08-04).
    flags: dict[str, Flags] = field(default_factory=dict)
    # Checks the CHILD declares and ships — see THE REPO-LOCAL SEAM. Held as
    # Scanners so every stage below (plan, scope, render, run) treats them
    # identically to a fleet check; the only thing that differs is where the
    # script is found.
    local: tuple[Scanner, ...] = ()
    # Lines the child adds to its reviewers' checklist. No check reads them;
    # `checklist.py` prints them.
    checklist: tuple[ReviewLine, ...] = ()
    # Guard name -> how many key names the repo declares at each impact level
    # (E6d), for a guard with a declaration and no other. Counts and not names:
    # the scanner reads the names itself, and nothing here needs them.
    impact: dict[str, dict[str, int]] = field(default_factory=dict)

    def __post_init__(self) -> None:
        """Accept the shorthand shapes a caller naturally reaches for, and hold
        exactly one shape internally.

        `Config(advisory=["wrapscan"], scope={"leakscan": ("tiki/",)})` is what
        every construction site in the selftest and the tests already says, and
        what a reader writes without thinking. Normalising here means the rest
        of this module — plan, subtrees, render, validate — sees `Advisory` and
        `Scope` and never a union, which is the property that makes the C1
        fields safe to reason about. The JSON loaders stay the strict door:
        they are where a REPO's declaration is judged, and they reject what
        this accepts, because a config file is a claim and a keyword argument
        is just a shorthand."""
        if isinstance(self.advisory, (list, tuple, set)):
            self.advisory = {str(n): Advisory() for n in self.advisory}
        else:
            self.advisory = {
                str(n): (v if isinstance(v, Advisory) else Advisory())
                for n, v in dict(self.advisory).items()}
        normalised: dict[str, Scope] = {}
        for name, value in dict(self.scope).items():
            if isinstance(value, Scope):
                normalised[str(name)] = value
            elif isinstance(value, str):
                normalised[str(name)] = Scope(paths=(value,))
            else:
                normalised[str(name)] = Scope(
                    paths=tuple(str(p) for p in (value or ())))
        self.scope = normalised
        flagged: dict[str, Flags] = {}
        for name, value in dict(self.flags).items():
            if isinstance(value, Flags):
                flagged[str(name)] = value
            elif isinstance(value, str):
                flagged[str(name)] = Flags(args=(value,))
            else:
                flagged[str(name)] = Flags(
                    args=tuple(str(a) for a in (value or ())))
        self.flags = flagged

    def scanner(self, name: str) -> Scanner | None:
        """The registered scanner or the child's local check of that name. One
        lookup, so no stage can accidentally honour only half the floor."""
        found = BY_NAME.get(name)
        if found is not None:
            return found
        return next((s for s in self.local if s.name == name), None)

    @staticmethod
    def load(root: Path) -> "Config":
        """Read `.atelier-floor.json` if present. Absent = full enforcement, which
        is the right default: a repo that has declared nothing has opted out of
        nothing."""
        path = root / CONFIG_NAME
        if not path.is_file():
            return Config()
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            raise ConfigError(f"{CONFIG_NAME} is unreadable: {e}") from e
        # ONE seam for the whole document (C1F3). Every string below — reasons,
        # `why` lines, scanner names, scope paths, local check descriptions —
        # reaches an operator's terminal, and a per-field strip is a list that
        # goes stale the next time a field is added.
        try:
            raw = strip_controls(raw)
        except ValueError as e:
            raise ConfigError(f"{CONFIG_NAME}: {e}") from e
        if not isinstance(raw, dict):
            raise ConfigError(f"{CONFIG_NAME} must be a JSON object")

        docs = raw.get("docs", "docs")
        licence = raw.get("licence") or None
        visibility = raw.get("visibility")
        if visibility is not None and visibility not in VISIBILITIES:
            raise ConfigError(
                f"{CONFIG_NAME}: `visibility` must be one of "
                f"{', '.join(repr(v) for v in VISIBILITIES)}, got "
                f"{visibility!r}"
            )
        advisory = _load_advisory(raw.get("advisory", {}))

        # `disabled` takes {name: reason} or {name: {why, review-by}}. A bare
        # list is refused rather than accepted with an empty reason: the reason
        # is the whole point of making an opt-out visible, so a reasonless one
        # is a config bug, not a default.
        disabled, disabled_review_by = _load_disabled(
            raw.get("disabled", {}) or {})

        cfg = Config(docs=docs, licence=licence, visibility=visibility,
                     advisory=advisory, disabled=disabled,
                     disabled_review_by=disabled_review_by,
                     scope=_load_scope(raw.get("scope", {})),
                     flags=_load_flags(raw.get("flags", {})),
                     local=_load_local(raw.get("local", {}) or {}),
                     checklist=_load_checklist(raw.get("checklist", {})),
                     impact=_load_impact(root))
        cfg.validate()
        return cfg

    def validate(self) -> None:
        """Reject a config that does not mean what it says. Every one of these is
        a block, not a warning — a floor that quietly ignores half its config is
        worse than no config, because it reads as covered."""
        local_names = {s.name for s in self.local}
        known = {*BY_NAME, *local_names}
        for name in (*self.advisory, *self.disabled, *self.scope, *self.flags):
            if name not in known:
                raise ConfigError(
                    f"{CONFIG_NAME}: unknown scanner {name!r} "
                    f"(known: {', '.join(sorted(known))})"
                )
        # `scope`/`flags` tune a check the child did NOT write, so they exist to
        # bend a fleet scanner to a repo. A local check's scope and arguments are
        # declared where the check is — one fact, one home. Accepting both spellings
        # would mean two places to read before you know what a check actually ran.
        for key, block in (("scope", self.scope), ("flags", self.flags)):
            for name in block:
                if name in local_names:
                    raise ConfigError(
                        f"{CONFIG_NAME}: `{key}.{name}` names a local check — "
                        f"declare it in `local.{name}.{'scope' if key == 'scope' else 'args'}` "
                        "instead, where the check itself is defined"
                    )
        # A scope path must name a tree INSIDE this repo, and this is the lexical
        # half of that — the same check `local.run` already carries, for the same
        # reason. Without it a declared path that merely EXISTS passes the run
        # guard: `/etc` renders to a staged prefix matching nothing and a scan
        # that matches nothing exits 0, so a boundary check reads ✅ while
        # covering none of the diff (Track A application cold pass, TA1, ruled
        # (a) 2026-07-28). Checked here rather than at the guard so it blocks on
        # every plane and for softenable scanners too — the guard is reached only
        # by checks that have no advisory form.
        for name, sc in self.scope.items():
            # A check that reads a commit message reads no tree: its templates
            # carry no `{scope}`, so a scope here could only skip it, as "no
            # <path> tree in this repo", over a message nobody read (160/1390
            # MP3).
            if name in MSG_CHECKS:
                raise ConfigError(
                    f"{CONFIG_NAME}: `scope.{name}` is refused — {name} reads "
                    "a commit message, not a tree, so a scope cannot narrow "
                    "it, only skip it. Remove the entry; to soften the check, "
                    "declare it `advisory`.")
            for p in sc.paths:
                _reject_escaping_scope(f"scope.{name}", p)
            # A1(b): narrowing a check that may NEVER be softened states why.
            # Only checkable here, where the registry lookup lives. (The bare
            # list, which could carry no `why`, bit here first — Mike ruled
            # bite-now, 2026-08-09 — and is now refused at parse everywhere,
            # C1 phase 2. What reaches this line is an object, or the keyword
            # shorthand a caller in Python builds.)
            scanner = self.scanner(name)
            if (not sc.why
                    and scanner is not None and scanner.advisory is None):
                raise ConfigError(
                    f"{CONFIG_NAME}: `scope.{name}` needs a `why` — {name} is a "
                    "boundary or integrity check that may never be softened, so "
                    "narrowing where it looks is a cover decision on the record, "
                    "not a layout detail. Write it as "
                    f'`"{name}": {{"paths": [...], "why": "..."}}`.'
                )
        # Both spellings, because both feed `subtrees` and render identically.
        for scanner in self.local:
            for p in scanner.scope_paths:
                _reject_escaping_scope(f"local.{scanner.name}.scope", p)
        for name in self.advisory:
            if name in self.disabled:
                raise ConfigError(
                    f"{CONFIG_NAME}: {name!r} is both advisory and disabled — pick one"
                )
            if self.scanner(name).advisory is None:
                raise ConfigError(
                    f"{CONFIG_NAME}: {name!r} has no advisory form and may not be "
                    "softened — it is a boundary or integrity check. Fix the "
                    "finding, or disable it deliberately with a stated reason."
                )
            if advisory_barred(name):
                raise ConfigError(
                    f"{CONFIG_NAME}: {name!r} may no longer be declared "
                    f"advisory — barred from "
                    f"{ADVISORY_BARRED_FROM[name].isoformat()} (the principal's "
                    "ruling, 2026-11-09). It enforces the board's design, the "
                    "main board a short list with each item's detail in its "
                    "own file, and a report-only form lets a flat running log "
                    "stand. Remove the `advisory` entry and convert the board: "
                    "harvest the completed items to the archive store, or "
                    "split the roadmap into one file per item. `disabled` "
                    "is barred from the same date, so it is no way round."
                )
        for name, reason in self.disabled.items():
            if not reason.strip():
                raise ConfigError(
                    f"{CONFIG_NAME}: disabling {name!r} needs a stated reason"
                )
            if disabled_barred(name):
                raise ConfigError(
                    f"{CONFIG_NAME}: {name!r} may no longer be disabled — "
                    f"barred from {DISABLED_BARRED_FROM[name].isoformat()} "
                    "(the principal's ruling, 2026-11-09). It enforces the "
                    "board's design, the main board a short list with each "
                    "item's detail in its own file, and switching it off "
                    "lets a flat running log stand with nothing printed. "
                    "Remove the `disabled` entry and convert the board: "
                    "harvest the completed items to the archive store, or "
                    "split the roadmap into one file per item. A repo with "
                    "no board needs no entry, because the check passes on "
                    "an empty tree."
                )
        # A flag that changes what a check MEANS is not a scoping decision, and
        # must not be reachable by this route: `--warn` here would be a silent
        # advisory downgrade that bypasses every guard on `advisory` above.
        for name, fl in self.flags.items():
            bad = sorted(forbidden_flags(fl.args))
            if bad:
                raise ConfigError(
                    f"{CONFIG_NAME}: `flags.{name}` may not contain "
                    f"{', '.join(bad)} — that changes what the check means, not "
                    "where it looks. To soften a check, declare it `advisory`."
                )
            # EP1(b), ruled 2026-08-04 — the twin of the `scope` rule above, and
            # the half C1 did not carry. `FORBIDDEN_FLAGS` is a blocklist, so it
            # stops the arguments we know weaken a check and nothing else:
            # a rule switched off by name, or a positional matching no staged
            # path, shrinks cover without touching it. On a check that may never
            # be softened that is a cover decision, so it goes on the record the
            # way a disabled one does. (The bare list, which could carry no
            # `why`, bit here first — bite-now, 2026-08-09 — and is now refused
            # at parse everywhere, C1 phase 2.)
            scanner = self.scanner(name)
            if (not fl.why
                    and scanner is not None and scanner.advisory is None):
                raise ConfigError(
                    f"{CONFIG_NAME}: `flags.{name}` needs a `why` — {name} is a "
                    "boundary or integrity check that may never be softened, so "
                    "tuning how it runs is a cover decision on the record, not a "
                    "layout detail. Write it as "
                    f'`"{name}": {{"args": [...], "why": "..."}}`.'
                )


# The all-zero deferment summary (`allowmarker.deferment_summary` of nothing),
# spelled once here so a Result that never read an ignore file says the same.
DEFERMENTS_NONE = {"dated": 0, "lapsed": 0, "malformed": 0,
                   "longest_days_over": 0, "next_review_by": ""}


@dataclass
class Result:
    name: str
    state: str  # enforced | warn-only | warns-until | advisory | disabled | skipped
    rc: int
    reason: str = ""
    local: bool = False  # declared by this repo, not inherited from the fleet
    # Why this pass covers less than the check's full form, when it does. A
    # partial pass is still a pass and still blocks on what it did check — but
    # it must not render as a plain green tick, because a reader who cannot
    # tell full cover from partial has been told the check ran, not what it
    # checked (ADR 0008 cold pass, EP3).
    partial: str = ""
    # C1: a softened check carries its reason and its review date wherever it
    # is reported, and says when that date has passed. An expired advisory
    # NEVER blocks — a commit failing on a date somebody set months earlier is
    # how a forcing function turns into a --no-verify habit — so this is a
    # reporting state only: red on the floor line and on the board, and nowhere
    # in the exit code (ruled 2026-07-28). (A `legacy` field once marked the
    # pre-C1 bare-list spelling; C1 phase 2 refused that spelling at parse and
    # removed the field, 020/070.)
    review_by: str = ""
    expired: bool = False
    # How long an expired advisory has been standing, in words ("3 days over"),
    # empty while it is live. "Expired" alone reads the same on day one and day
    # two hundred, and it is the second that means the declaration was
    # abandoned — so the count belongs on the commit-time line too, not only on
    # a board somebody has to go and look at (C1 cold pass, C1F2, ruled
    # 2026-07-28). Always present, empty when there is nothing to say, so a
    # --json consumer's field set stays comparable run to run.
    days_over: str = ""
    # A `disabled` check with no end date declared (the legacy bare string, or
    # an object that left `review-by` out). A warning, never a block (320/800).
    # Always present so a --json consumer's field set stays comparable.
    undated: bool = False
    # How many findings this check REPORTED without blocking on them (E6b).
    # Always present and always an integer, so a --json consumer's field set
    # stays comparable run to run — and so does the board line. -1 is the one
    # value that is not a count: it means the check declares an advisory count
    # and this run could not read one, which is a drift defect in the contract
    # between the two files, never a zero. Silence and zero must not look alike;
    # that is the whole reason the scanner prints its known zero.
    advisory: int = 0
    # The date's kind as declared ("mandate", "default", or "" unlabelled), and
    # a note when the commit being made moves a mandate's (or an unlabelled)
    # date LATER than HEAD had it. Always present, empty when there is nothing
    # to say, so a --json consumer's field set stays comparable (160/450).
    kind: str = ""
    date_note: str = ""
    # The date from which this check's `advisory` (or `disabled`) lane is barred,
    # when the check is in `ADVISORY_BARRED_FROM` (`DISABLED_BARRED_FROM`) and
    # the child has declared it that way. Empty otherwise. Always present, so a --json consumer's field set stays
    # comparable run to run. A report, never a block: the block is the config
    # error from that date.
    barred_from: str = ""
    # Did the scanner actually execute on this run (115/130)? True only on the
    # one path that invoked it, and only when it did not exit 2, the shared code
    # for "the scan could not run"; a disabled, skipped, missing, unexecutable or
    # scope-refused check is False whatever its state says. This is what the
    # floor's own `coverage:` line counts, and it is per result so a --json
    # consumer can tell which checks were the ones that ran. Always present.
    ran: bool = False
    # The `review-by` dates written in this check's ignore file(s) (110/060 part
    # 2), as `allowmarker.deferment_summary` reads them: dated, lapsed,
    # malformed, longest_days_over, next_review_by. Always present with known
    # zeros, so a --json consumer's field set stays comparable run to run. A
    # lapsed or unreadable date renders 🟡 and moves NO exit status: red is a
    # later slice's, and children run this floor at @main.
    deferments: dict = field(default_factory=lambda: dict(DEFERMENTS_NONE))
    # The date a `warns-until` check starts to block, ISO, as read from the
    # scanner's own constant this run; "" for every other state, and "" too
    # when the constant could not be read (the board says so). Always present,
    # so a --json consumer's field set stays comparable (115/550 item 1).
    warns_until: str = ""
    # The impact this repo declares to this check (E6d): key names per level, or
    # {} for none. It raises some findings from reported to blocking and never
    # the reverse, so it is a note and moves no mark.
    impact: dict = field(default_factory=dict)

    @property
    def failed(self) -> bool:
        """`warn-only` is here on purpose, and it is the one line in this delta
        that changes NOTHING about what blocks.

        A warn-only check's flag is about its FINDINGS: it reports them and
        returns 0. A non-zero exit from one therefore means something else
        entirely went wrong — an unreadable tree, a missing input, a config
        error `--warn` was never asked to downgrade — and that has always
        blocked, because these checks used to carry the `enforced` state. A
        render distinction that quietly turned an environment error into a
        pass would be a softening nobody ruled, hidden inside a fix for
        overstated cover. So the state is a render fact; the exit code is
        untouched. `warns-until` is the same: its date is about findings,
        and a broken scan blocks before the date as after it."""
        return (self.state in ("enforced", "warn-only", WARNS_UNTIL)
                and self.rc != 0)


def _wc(text: str) -> str:
    """Encode a value for interpolation into a GitHub Actions `::` workflow
    command.

    Actions parses its log commands line by line, so a newline inside an
    interpolated value ENDS the command and lets whatever follows be read as a
    fresh one. Before the repo-local seam this channel only ever carried
    hardcoded registry strings; the seam feeds it child-authored `name`/`why`
    text, and on a repo whose CI runs against pull requests that text can come
    from a contributor — a `why` carrying a newline plus `::error::` injects a
    spoofed annotation into the base repo's log (local seam cold pass, LS1).

    `%25` goes first or it would re-encode the escapes produced after it. This
    is GitHub's own documented mitigation for the workflow-command-injection
    class, so it belongs at the point of interpolation rather than in a
    validator someone can forget to call."""
    return (text.replace("%", "%25")
                .replace("\r", "%0D")
                .replace("\n", "%0A"))


def resolve_tools_dir(explicit: str | None) -> Path:
    """Where atelier's scanners live. Env wins (so a test or CI run can redirect
    without touching a repo's config), then the baked git config, then this
    file's own directory — which is the answer inside atelier itself."""
    for candidate in (
        explicit,
        os.environ.get("ATELIER_TOOLS"),
        _git_config("hooks.atelierTools"),
    ):
        if candidate:
            return Path(candidate).expanduser()
    return Path(__file__).resolve().parent


def _git_config(key: str) -> str | None:
    try:
        out = subprocess.run(
            ["git", "config", "--get", key],
            capture_output=True, text=True, check=False,
        )
        return out.stdout.strip() or None
    except OSError:
        return None


def subtrees(root: Path, cfg: Config, name: str) -> list[str]:
    """The paths a check reads in this repo: the scanner's own `scope` override
    if it declared one, else its registered default — the whole repo, or the
    repo's records tree."""
    override = cfg.scope.get(name)
    if override and override.paths:
        return list(override.paths)
    scanner = cfg.scanner(name)
    if scanner is not None and scanner.scope_paths:
        return list(scanner.scope_paths)
    if scanner is not None and scanner.default_scope == "docs":
        return [cfg.docs]
    return ["."]


def _render(args: list[str], root: Path, cfg: Config,
            name: str | None = None,
            trees: list[str] | None = None,
            msgfile: str = "") -> list[str]:
    """Resolve an argument template against a repo. `{scope}` expands to EVERY
    path the check reads — which is why this returns a list rather than mapping
    arg-for-arg. A child's extra `flags` are appended LAST. Appending does not
    by itself stop a flag displacing the template's (a repeated store option
    keeps the last value in argparse); what stops that is `FORBIDDEN_FLAGS`,
    which refuses `--root`, `--terms` and `--staged` at config load, so a
    child's flags can add to the template's arguments but not re-aim them."""
    paths = trees if trees is not None else subtrees(root, cfg, name or "")

    # STAGED MODE TAKES REPO-RELATIVE PATHS, and this is a genuine sharp edge.
    # secretscan/leakscan filter the staged diff against git's own path list,
    # which is always repo-relative. An absolute path matched nothing at all —
    # and a scan that matches nothing exits 0, so the failure looks exactly like
    # a clean pass. Caught here by the planted-secret tests in test_precommit.py,
    # which is the only reason it is not shipping: the first draft of this
    # function rendered absolute paths for both planes and every boundary check
    # silently passed. Since 115/360 and 160/950 the guards no longer rely on
    # this render alone: they refuse an absolute path, and refuse a positional
    # git does not know (a case or Unicode variant included), so a bare "." now
    # means the whole diff. The render still drops it: no positional is the
    # plainest spelling of "the whole staged set".
    if "--staged" in args:
        scoped = [p.strip("/") for p in paths if p not in (".", "")]
    else:
        scoped = [str((root / p).resolve()) for p in paths] or [str(root)]

    out: list[str] = []
    for a in args:
        if a == "{scope}":
            out.extend(scoped)  # empty in staged mode = the whole staged diff
            continue
        out.append(a.format(root=str(root),
                            scope=scoped[0] if scoped else str(root),
                            licence=cfg.licence or "",
                            msgfile=msgfile))
    extra = cfg.flags.get(name or "")
    if extra is not None:
        out.extend(extra.args)
    return out


def _interpreter(path: Path) -> list[str]:
    """How to invoke a check. atelier's scanners are Python and are run with the
    SAME interpreter this file is running under — never a bare `python` off the
    PATH. A local check may be anything the repo ships, so a non-`.py` script is
    executed directly and carries its own shebang. Never through a shell: an
    argument is an argument, not something a repo's filename can turn into one."""
    if path.suffix == ".py":
        return [sys.executable]
    return []


def plan(plane: str, cfg: Config, today: datetime.date | None = None,
         tools: Path | None = None) -> list[tuple[Scanner, str]]:
    """Decide what runs, in what state, before running anything. Kept separate
    from execution so `--list` and the selftest can prove the decision without
    invoking a single scanner. `today` (UTC) and `tools` (where the scanners'
    own dates are read) serve the dated state; both default to the real
    ones."""
    out: list[tuple[Scanner, str]] = []
    # Fleet checks first, then the child's own — the floor a repo inherits is
    # read before the floor it adds, in the output as in the doctrine.
    for s in (*SCANNERS, *cfg.local):
        args = s.template(plane)
        if args is None:
            # The msg plane runs only the checks written for it, and a
            # msg-plane check (no hook template of its own) does not list on
            # the hook plane: it runs one hook later on the same commit.
            if plane == MSG_PLANE or (plane == "hook" and s.msg is not None):
                continue
            # A check may legitimately be hook-only — the ros tripwire's
            # blocklist is machine/repo-local, the same shape as leakscan's term
            # list, and `sweepscan` reads a signal that exists only inside a
            # commit. It still LISTS on the other plane, saying it did not run
            # there: a check absent from CI must not read as a check that passed.
            # A declared disable outranks the off-plane skip (FR6, ruled
            # 2026-08-23): nothing runs either way, but the board line names
            # the stronger of the two true facts.
            out.append((s, "disabled" if s.name in cfg.disabled
                        else "skipped"))
            continue
        if s.name in cfg.disabled:
            out.append((s, "disabled"))
        elif s.opt_in and not cfg.licence:
            out.append((s, "skipped"))
        elif s.name in cfg.advisory:
            # Deliberately ABOVE warn-only, even though a child softening a
            # check that never blocked changes nothing about the exit code.
            # The state names what actually RAN, and an advisory declaration
            # does select the advisory argv — harvestscan's differs from its
            # ci form, so this is not always a no-op. Reporting the child's
            # own declaration is also the more informative of the two facts:
            # the registry's warn-only wiring is visible from `--list` on any
            # repo, and this declaration is visible nowhere else.
            out.append((s, "advisory"))
        elif s.warns_only(plane):
            out.append((s, "warn-only"))
        elif in_warning_period(s, plane, today, tools):
            # Below warn-only on purpose: a plane whose form already carries
            # `--warn` can never block, date or no date, and says so.
            out.append((s, WARNS_UNTIL))
        else:
            out.append((s, "enforced"))
    return out


REPO_SLUG_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Refuses a redirect: urllib would send the token on to its target."""

    def redirect_request(self, *args, **kwargs):
        return None


def _github_get(url: str, token: str | None) -> dict:
    """GET one JSON document from api.github.com. The URL is built by the
    caller from a validated slug, and a redirect is refused when a token
    travels, so the token only ever goes to that host."""
    headers = {"Accept": "application/vnd.github+json",
               "User-Agent": "atelier-floor"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    opener = urllib.request.build_opener(*([_NoRedirect] if token else []))
    with opener.open(req, timeout=10) as resp:  # https only
        return json.loads(resp.read().decode("utf-8"))


def github_visibility(env: dict | None = None,
                      get=_github_get) -> tuple[str | None, str]:
    """(answer, source): "public" or "private", or None when it cannot be
    learned; and "live" for the API or "payload" for the event that started the
    run. The live answer wins, because a re-run of an old workflow replays the
    payload from when it first ran, and the whole point is the state NOW. The
    payload is the fallback for an API that will not say: without a token it
    answers nothing for a private repo. "internal" is a private-side state."""
    env = os.environ if env is None else env
    slug = env.get("GITHUB_REPOSITORY", "")
    if REPO_SLUG_RE.match(slug):  # a malformed slug never reaches the network
        try:
            doc = get(f"https://api.github.com/repos/{slug}",
                      env.get("GITHUB_TOKEN") or None)
            if isinstance(doc.get("private"), bool):
                return ("private" if doc["private"] else "public"), "live"
        except (OSError, ValueError, AttributeError):
            pass
    try:
        event = json.loads(Path(env.get("GITHUB_EVENT_PATH", "")).read_text(
            encoding="utf-8"))
        flag = event["repository"]["private"]
        if isinstance(flag, bool):
            return ("private" if flag else "public"), "payload"
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return None, ""


def check_visibility(cfg: Config, actual: str | None,
                     source: str = "live") -> Result:
    """The CI plane's visibility line (260/050). Declared against GitHub:

      declared private, GitHub public   RED. A live breach; the build fails
                                        loudly, and says what to do first.
      declared public, GitHub private   a finding (🟡), not red: the declaration
                                        is stale, nothing is exposed.
      cannot read GitHub                🟡: not checked, never red. A network
                                        fault must not fail every build.
      nothing declared                  🟡: say so, never red.

    An answer from the event payload is named as one: it is the state when the
    run's event fired, not now.

    This is a detect-and-alert guard, which GUARDS.md's fourth requirement
    calls making the failure cheap: it cannot stop a flip, and it shortens the
    time one goes unseen to the next CI run. Whether a daily external check is
    also needed is `390/020`'s, not a second one built here."""
    declared = cfg.visibility
    if declared is None:
        return Result("visibility", "enforced", 0, partial=(
            'no `visibility` declared in .atelier-floor.json — add "public" '
            'or "private" so the floor can check it against GitHub'))
    if actual is None:
        return Result("visibility", "enforced", 0, partial=(
            f"declared {declared}, but GitHub's answer could not be read — "
            "not checked this run"))
    if declared == actual:
        return Result("visibility", "enforced", 0,
                      reason=f"declared {declared}, GitHub agrees" + (
                          "" if source == "live" else
                          " (as of the event that started this run: GitHub "
                          "did not answer a live read)"))
    if declared == "private":
        return Result("visibility", "enforced", 1, reason=(
            "LIVE BREACH: this repo is declared PRIVATE and GitHub says it is "
            "PUBLIC — everything in it, history included, is readable by "
            "anyone. Make it private again first, then rotate anything in "
            "its history that was a secret, then correct whichever side was "
            "wrong"))
    return Result("visibility", "enforced", 0, partial=(
        "declared public, GitHub says private — a stale declaration, nothing "
        "is exposed; correct `visibility` in .atelier-floor.json"))


# The visibility a repo's CLAUDE.md declares (115/420). A session reads the
# CLAUDE.md line first and `.atelier-floor.json` is the one CI checks against
# GitHub, so a disagreement leaves the session trusting an unchecked line. The
# label is bold prose (`**Visibility:** PRIVATE`, `**Repo visibility:** **PUBLIC**`,
# `**Visibility: PUBLIC**`) and the value is the first public/private word
# within a few words of it. The parse is deliberately narrow: a line it cannot
# read with confidence is "unreadable", never a guess, because a comparison
# that reads green while not comparing is the worst failure this check has.
_CLAUDE_VIS_LABEL_RE = re.compile(
    r"\*\*[^*\n]{0,40}?visibility[ \t]*:", re.IGNORECASE)
_CLAUDE_VIS_WORD_RE = re.compile(r"\b(public|private)\b(-\w)?", re.IGNORECASE)
_CLAUDE_VIS_WINDOW = 80    # characters after the label the value may sit in
_CLAUDE_VIS_MAX_WORDS = 6  # words that may come between the label and it
_CLAUDE_VIS_MAX_BYTES = 1_000_000


def claude_md_visibility(root: Path) -> tuple[str | None, str]:
    """(value, why) for the repo's root CLAUDE.md. `value` is "public" or
    "private" when the first visibility declaration reads cleanly, else None
    and `why` is one of "no-file", "no-declaration", "unreadable". Only the
    FIRST declaration is read, so a later line cannot rescue an unreadable
    first one. Never echoes repo text."""
    path = root / "CLAUDE.md"
    try:
        if not path.is_file():
            return None, "no-file"
        text = path.read_bytes()[:_CLAUDE_VIS_MAX_BYTES].decode(
            "utf-8", errors="replace")
    except OSError:
        return None, "unreadable"
    m = _CLAUDE_VIS_LABEL_RE.search(text)
    if not m:
        return None, "no-declaration"
    tail = text[m.end():m.end() + _CLAUDE_VIS_WINDOW]
    # The value sits on the label's own line or its wrapped continuation: never
    # past a blank line, a new block (heading, list item, table row) or a second
    # label, so the first declaration cannot borrow a later one's word.
    tail = re.split(r"\n[ \t]*(?:\n|[#>|*+-]|\d+[.)] )", tail, maxsplit=1)[0]
    nxt = _CLAUDE_VIS_LABEL_RE.search(tail)
    if nxt:
        tail = tail[:nxt.start()]
    w = _CLAUDE_VIS_WORD_RE.search(tail)
    if not w or w.group(2):  # nothing near the label, or "public-facing"
        return None, "unreadable"
    before = tail[:w.start()]
    if len(re.findall(r"[A-Za-z0-9]+", before)) > _CLAUDE_VIS_MAX_WORDS:
        return None, "unreadable"
    if re.search(r"\b(not|non|never|un|no longer)[\s-]*$", before, re.IGNORECASE):
        return None, "unreadable"  # "not public" is not "private"
    return w.group(1).lower(), ""


def check_visibility_declarations(root: Path, cfg: Config) -> Result:
    """The two declarations against each other (115/420). Needs no network, so
    it runs on the CI plane wherever it runs, not only inside Actions. Soft
    throughout: a disagreement, a missing file and an unreadable line are all
    🟡 and rc 0, because which of the two is canonical is the principal's open
    question and a blocker built before that is ruled would pick one. It is
    green only when both sides were read and say the same thing."""
    name = "visibility-declared"
    if cfg.visibility is None:
        return Result(name, "enforced", 0, partial=(
            "not compared: no `visibility` in .atelier-floor.json"))
    value, why = claude_md_visibility(root)
    if value is None:
        what = {"no-file": "there is no CLAUDE.md at the root",
                "no-declaration": "CLAUDE.md has no `**Visibility:**` line",
                }.get(why, "CLAUDE.md's visibility line could not be read "
                           "as public or private")
        return Result(name, "enforced", 0, partial=(
            f"not compared: {what}; .atelier-floor.json says {cfg.visibility}"))
    if value == cfg.visibility:
        return Result(name, "enforced", 0, reason=(
            f"CLAUDE.md and .atelier-floor.json both say {value}"))
    return Result(name, "enforced", 0, partial=(
        f"CLAUDE.md says {value} but .atelier-floor.json says "
        f"{cfg.visibility}: one is wrong, and a session reads CLAUDE.md "
        "first; correct whichever is stale"))


def moved_later(root: Path, cfg: Config) -> dict[str, str]:
    """Advisories whose `review-by` this tree moves LATER than HEAD had it, on
    a date that is a mandate or unlabelled (160/450, DK2). A mandate's date may
    be tightened and never extended, and nothing else sees the move: the file
    validates as well-formed either way. The old label decides, so relabelling
    a mandate `default` in the same edit does not escape. A report, never a
    block: an unreadable HEAD (no repo, no commit, no such file, an old
    spelling) yields nothing rather than an error."""
    try:
        out = subprocess.run(
            ["git", "-C", str(root), "show", f"HEAD:{CONFIG_NAME}"],
            capture_output=True, text=True, check=False)
    except OSError:
        return {}
    if out.returncode != 0:
        return {}
    try:
        old = _load_advisory(json.loads(out.stdout).get("advisory", {}))
    except (ValueError, AttributeError, ConfigError):
        return {}
    notes: dict[str, str] = {}
    for name, new in cfg.advisory.items():
        prev = old.get(name)
        if not (prev and prev.review_by and new.review_by):
            continue
        if new.review_by > prev.review_by and prev.kind != "default":
            held = prev.kind or "unlabelled, read as a mandate"
            notes[name] = (f"review-by moved later, {prev.review_by} to "
                           f"{new.review_by} — the date was a {held}: a "
                           "child may tighten it, not extend it")
    return notes


def commit_msg_hook_note(root: Path) -> str:
    """The sentence a clone with no commit-msg hook is told, or "" when it has
    one. A hook is per-clone and travels with nothing, so this is how a clone
    that predates it finds out: in a line on each of its commits until the
    hook is installed (160/1390 MP9).
    Nothing reaches into a clone to install it (`320/810`)."""
    if not any(s.msg is not None for s in SCANNERS):
        return ""
    out = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--git-path", "hooks/commit-msg"],
        capture_output=True, text=True, check=False)
    if out.returncode != 0:
        return ""
    hook = root / out.stdout.strip()
    if hook.is_file() and os.access(hook, os.X_OK):
        return ""
    return ("this clone has no commit-msg hook, so the commit-message checks "
            "did not run. Copy atelier's tools/commit-msg.sample there "
            f"({hook}) and chmod +x it")


def _deferments_for(name: str, root: Path, today: str) -> dict:
    """The deferment summary for check `name` over `root`'s ignore file(s). The
    parser lives beside the scanners (`allowmarker`, stdlib only, like `report`),
    so it is imported here at the point of use; a tools dir without it, or any
    read trouble, reads as no deferments, because this line is a report and the
    scanner itself says so when its own file is unreadable."""
    try:
        import allowmarker
        return allowmarker.deferment_summary_for(
            name, lambda fn: (root / fn).read_text(encoding="utf-8",
                                                   errors="replace")
            if (root / fn).is_file() else None, today)
    except (ImportError, OSError, ValueError):
        return {**DEFERMENTS_NONE}


def run(plane: str, root: Path, tools: Path, cfg: Config, ci: bool,
        json_mode: bool = False, msg_file: str = "") -> list[Result]:
    """Run the plan. In `--json` mode the scanners' own reports are routed to
    stderr so stdout carries nothing but the JSON document — a caller parsing
    this must not have to strip nine scanners' prose out of it first."""
    child_stdout = sys.stderr if json_mode else None
    # The hosted workflow hands this process a token for the visibility read
    # (160/1180 RNV1). No check needs it, and a repo's own local check is not
    # atelier's code, so in Actions it goes no further than this process.
    child_env = ({k: v for k, v in os.environ.items() if k != "GITHUB_TOKEN"}
                 if ci else None)
    results: list[Result] = []
    later = moved_later(root, cfg) if plane == "hook" else {}
    for scanner, state in plan(plane, cfg, tools=tools):
        if state == "disabled":
            # `local=` here for the same reason the other four branches carry
            # it: without it a --json consumer cannot tell a disabled LOCAL
            # check from a disabled fleet one, and the render drops the `· local`
            # tag that says which repo's decision this was (local seam cold
            # pass, LS5).
            # 320/800: a disabled check declares an end date like an advisory.
            # Missing or passed, it warns and changes no exit status.
            d_by = cfg.disabled_review_by.get(scanner.name, "")
            d_today = _today()
            d_expired = bool(d_by and d_by < d_today)
            results.append(Result(
                scanner.name, state, 0, cfg.disabled[scanner.name],
                local=scanner.is_local,
                review_by=d_by, expired=d_expired,
                days_over=(_days_over(d_by, d_today) if d_expired else ""),
                undated=not d_by,
                barred_from=(DISABLED_BARRED_FROM[scanner.name].isoformat()
                             if scanner.name in DISABLED_BARRED_FROM
                             else "")))
            continue
        if state == "skipped":
            reason = ("no licence declared" if scanner.opt_in
                      else f"not declared on the {plane} plane")
            results.append(Result(scanner.name, state, 0, reason,
                                  local=scanner.is_local))
            continue

        # A local check comes from the repo being scanned; a fleet check comes
        # from atelier's tools dir. That one line is the whole difference.
        path = (root / scanner.run) if scanner.is_local else (tools / f"{scanner.name}.py")
        if not path.is_file():
            # Fail closed, loudly. This is the case the whole design exists for:
            # a child pointed at a tools dir that isn't there must NOT sail past.
            if scanner.is_local:
                print(
                    f"floor: {scanner.name} declares run={scanner.run!r} in "
                    f"{CONFIG_NAME}, and it is not in this repo — BLOCKING "
                    "(fail closed).\n"
                    "  A declared check that is not there must not read as a "
                    "check that passed.\n"
                    "  Ship the script, fix the path, or remove the "
                    f"`local.{scanner.name}` declaration.",
                    file=sys.stderr,
                )
            else:
                print(
                    f"floor: {scanner.name}.py not found under {tools} — BLOCKING "
                    "(fail closed).\n"
                    "  The scanners live in atelier's tools/. Point at them with:\n"
                    "    git config hooks.atelierTools <atelier-path>/tools\n"
                    "  or set ATELIER_TOOLS in the environment.",
                    file=sys.stderr,
                )
            results.append(Result(scanner.name, "enforced", 1, "scanner missing",
                                  local=scanner.is_local))
            continue

        # "`run` must resolve inside the repo" was enforced on the declared
        # STRING only — `..` and absolute paths are refused at parse time — so a
        # committed symlink at the run path whose target sits outside the tree
        # executed out-of-tree code, proved live (local seam cold pass, LS3).
        # The lexical check cannot see that; only the resolved path can. Marginal
        # privilege is bounded, since the config author usually owns the repo,
        # but a stated invariant that holds only against typos and not against
        # the file system is exactly the kind of overstatement the apex forbids.
        if scanner.is_local:
            try:
                real = path.resolve(strict=True)
                inside = real.is_relative_to(root.resolve())
            except (OSError, RuntimeError):
                inside = False  # a broken or looping symlink is not inside either
            if not inside:
                print(
                    f"floor: {scanner.name} → {scanner.run} resolves outside this "
                    "repo — BLOCKING (fail closed).\n"
                    "  The seam runs the repo's OWN committed code. A symlink "
                    "pointing out of the tree\n"
                    "  is not this repo's floor, whatever the declared path "
                    "spells.",
                    file=sys.stderr,
                )
                results.append(Result(scanner.name, "enforced", 1,
                                      "run resolves outside the repo", local=True))
                continue

        # A non-Python check runs on its own shebang, so it needs the execute
        # bit. Without this it raises PermissionError deep inside subprocess and
        # takes the whole floor down with a traceback — a crash reads as broken
        # tooling, not as the config error it actually is.
        if scanner.is_local and path.suffix != ".py" and not os.access(path, os.X_OK):
            print(
                f"floor: {scanner.name} → {scanner.run} is not executable — "
                "BLOCKING (fail closed).\n"
                f"  chmod +x {scanner.run}, or give it a .py suffix to run under "
                "this interpreter.",
                file=sys.stderr,
            )
            results.append(Result(scanner.name, "enforced", 1, "not executable",
                                  local=True))
            continue

        # An advisory declaration selects the advisory argv on the hook and msg
        # planes. A check that reads a message on the CI plane is already
        # report-only there and its advisory form has no message file to read,
        # so it keeps its CI argv.
        if state == "advisory" and not (plane == "ci" and scanner.msg is not None):
            base = advisory_form(scanner, plane)
        else:
            base = scanner.template(plane)

        declared = subtrees(root, cfg, scanner.name)
        # The resolved half of the membership rule (TA1, ruled (a)). The lexical
        # half at `Config.validate` cannot see a symlink: `scope: ["logs"]` where
        # `logs` -> /var/log is a relative, `..`-free path that exists, and would
        # otherwise render as a scanned tree outside the repo. `os.path.commonpath`
        # rather than a string prefix so a sibling named like the root (`../repo2`
        # beside `repo`) cannot pass on spelling alone.
        outside = [p for p in declared if (root / p).exists()
                   and not _inside(root, root / p)]
        if outside:
            print(
                f"floor: {scanner.name} is scoped to "
                f"{', '.join(repr(p) for p in outside)}, which "
                f"{'resolves' if len(outside) == 1 else 'resolve'} OUTSIDE this "
                "repo — BLOCKING (fail closed).\n"
                "  A scope names a subtree of this repo. Pointing a check at "
                "another tree does not narrow it, and on the hook plane it "
                "matches nothing and exits 0 — a green tick over an unscanned "
                "diff.\n"
                f"  Fix the path in {CONFIG_NAME}, or remove the "
                f"`scope.{scanner.name}` entry to scan the whole repo.",
                file=sys.stderr,
            )
            results.append(Result(scanner.name, "enforced", 1, "scope resolves outside the repo",
                                  local=scanner.is_local))
            continue

        missing = [p for p in declared if not (root / p).exists()]
        trees = [p for p in declared if (root / p).exists()]

        # A declared path that does not resolve REDUCES a check's cover, and for
        # a scanner with no advisory form that is precisely the softening the
        # child may never make (`Config.validate`, and the module docstring's
        # boundary/integrity rule). Skipping it instead — the branch below —
        # meant one typo in a `scope` path turned secretscan or leakscan off and
        # the run still exited 0. This is the same call already made for an empty
        # `local.*.scope` ("narrowing a check to nothing is a silent hole, not a
        # scope") and for an absolute path in --staged mode.
        #
        # It is ONE member of that class. The class is "a declared scope that
        # reads something other than the tree it names", and all three of its
        # members block HERE: does not resolve (shut here) / resolves OUTSIDE the
        # repo — `/etc`, `..` (shut lexically at parse by
        # `_reject_escaping_scope`, so it blocks on every plane and for
        # softenable scanners too) / resolves outside via an in-tree symlink
        # (shut by the outside guard above, which resolves both sides). Fleet
        # `scope` now carries BOTH halves of the membership rule, the same
        # lexical half `local.run` has always had — the asymmetry TA1 named is
        # closed, not merely described. Track A application cold pass, TA1,
        # ruled (a) and closed 2026-07-28. Registry defaults for these scanners
        # are the repo root, so only an explicit declaration can reach here.
        #
        # The narrower truth (160/950 QS1): "exists" here is the FILESYSTEM's
        # word, and a case-folding or normalising filesystem says yes to
        # `Docs` where git, which lists `docs`, says no. The existence test
        # alone was therefore not "shut end to end" on the hook plane. The
        # staged guards close that seam themselves: `report.resolve_staged_scope`
        # lets git resolve each positional and refuses one git does not know,
        # so a misspelt-by-case scope blocks (exit 2) instead of reading clean.
        if missing and scanner.advisory is None:
            print(
                f"floor: {scanner.name} is scoped to "
                f"{', '.join(repr(p) for p in missing)}, which "
                f"{'does' if len(missing) == 1 else 'do'} not exist in this repo "
                "— BLOCKING (fail closed).\n"
                f"  {scanner.name} has no advisory form, so a scope that reads "
                "nothing is a silent hole, not a narrower check.\n"
                f"  Fix the path in {CONFIG_NAME}, or remove the "
                f"`scope.{scanner.name}` entry to scan the whole repo.",
                file=sys.stderr,
            )
            results.append(Result(scanner.name, "enforced", 1, "scope resolves to nothing",
                                  local=scanner.is_local))
            continue

        # A check scoped to a subtree has nothing to read in a repo that keeps
        # none. The scanners exit 2 (environment error) on a missing path, which
        # would block every code-only repo — so skip, but SAY SO, and let
        # floorfleet surface it estate-wide. A repo whose records simply live
        # somewhere else sets `docs` (or a per-scanner `scope`); this branch is
        # what makes that misconfiguration visible instead of silently uncovered.
        # Reached only by softenable checks now: the guard above claims the rest.
        if not trees:
            results.append(Result(scanner.name, "skipped", 0,
                                  f"no {', '.join(declared)} tree in this repo",
                                  local=scanner.is_local))
            continue

        argv = [*_interpreter(path), str(path),
                *_render(base, root, cfg, scanner.name, trees, msg_file)]
        # Actions' workflow commands go to the SAME stream the scanners' own
        # prose does (`child_stdout`: stderr under --json, stdout otherwise) —
        # not unconditionally to stdout. Under --json, stdout is reserved for
        # the JSON document by this function's contract above, and grouping
        # markers written there corrupt it for every caller inside Actions
        # (`json.loads` on a `::group::` line). Real CI invokes floor.py without
        # --json, so grouping still renders exactly where it is consumed.
        if ci:
            print(f"::group::{_wc(scanner.name)} ({state})",
                  file=child_stdout, flush=True)
        advisory_findings = 0
        try:
            if scanner.advisory_count:
                # Captured, then written straight through — the output a reader
                # sees is byte-identical to the streamed form, one integer later.
                # Buffering is affordable here and nowhere else: these scanners
                # finish a whole tree in well under a second, so nothing is lost
                # that live streaming was protecting.
                proc = subprocess.run(argv, check=False, stdout=subprocess.PIPE,
                                      text=True, errors="replace", env=child_env)
                rc = proc.returncode
                print(proc.stdout, end="", file=child_stdout, flush=True)
                # Exit 2 is a scan that could not run (160/800 SX2), and a
                # scan that did not run prints no count. Reading one anyway
                # reported "the count contract has drifted", a misdiagnosis
                # beside the real cause, so the count is read only when the
                # scan finished.
                advisory_findings = (
                    0 if rc == 2 else
                    _read_advisory_count(proc.stdout, scanner.name))
            else:
                rc = subprocess.run(argv, check=False, stdout=child_stdout,
                                    env=child_env).returncode
        except OSError as exc:
            # The exec-bit guard above has a sibling: an EXECUTABLE non-Python
            # script with no valid shebang raises Errno 8 here and takes the
            # whole floor down with a traceback — no summary, and any local
            # check after it never runs. That is fail-closed by exit code but
            # not by clean message, which is the very failure the exec-bit
            # guard was written to prevent: a crash reads as broken tooling
            # rather than as the config error it is (local seam cold pass, LS2).
            print(
                f"floor: {scanner.name} → {scanner.run or path.name} could not be "
                f"executed ({exc.strerror or exc}) — BLOCKING (fail closed).\n"
                "  An executable script needs a valid shebang line (e.g. "
                "`#!/usr/bin/env bash`),\n"
                "  or give it a .py suffix to run under this interpreter.",
                file=sys.stderr,
            )
            results.append(Result(scanner.name, "enforced", 1, "not executable",
                                  local=scanner.is_local))
            if ci:
                print("::endgroup::", file=child_stdout, flush=True)
            continue
        if ci:
            print("::endgroup::", file=child_stdout, flush=True)
            # `warn-only` included for the same reason it counts as `failed`:
            # a warn-first check returning non-zero has hit something its warn
            # flag was never about, and that reds the build. An annotation is
            # how a runner reader finds out which step did it.
            if rc != 0 and state in ("enforced", "warn-only", WARNS_UNTIL):
                print(f"::error::{_wc(scanner.name)} failed — {_wc(scanner.why)}",
                      file=child_stdout, flush=True)
        # Read off the argv actually invoked, not off the plane name: the plane
        # does not determine the invocation, a child's config can vary it.
        #
        # What this can and cannot say (TA4). The argv knows what cover was
        # DEMANDED; only the scanner's own output knows what cover it got. On a
        # machine that happens to hold a term list, a --plane ci leakscan run
        # reports "structural + local" while this line used to assert "partial
        # cover" — the delta's own test (identical output for materially
        # different cover) failed in mirror image. Floor cannot read the
        # scanner's answer without capturing child output, and streaming it live
        # is worth more than closing a gap that errs toward claiming LESS. So
        # the line states the invocation, which is always true, instead of
        # asserting a cover level it cannot observe. The 🟡 stays: on a real
        # runner, which holds no list, the reduced cover is real.
        # Cover notes ACCUMULATE — they never displace one another. The two
        # notes below shared this one field through an `elif`, so a check with
        # an absent cover flag AND a shrunken scope reported only the first and
        # dropped the second in silence. Unreachable today (the only scanner
        # with a `full_cover_flag` has no advisory form, so a missing scope
        # blocks at the guard above before it gets here) — but nothing pinned
        # that invariant, and a future softenable scanner with a cover flag
        # would re-open a silent-shrink hole inside the fix built to close one.
        # A joined note cannot decay the way a comment naming the invariant
        # relies on a future reader honouring it (TA-application cold pass,
        # TAA2, ruled JOIN THE NOTES 2026-07-28).
        notes: list[str] = []
        if scanner.full_cover_flag and scanner.full_cover_flag not in argv:
            if plane == "ci":
                # 260/060 (rpi F9): on this plane that is the design, not a
                # defect. The term list is machine-local and a runner never
                # holds it, so the ci plane never passes the flag; the full
                # cover is the hook plane's. Said as a known state, still 🟡
                # (identical output for materially different cover is the
                # claim, EP3), still the invocation and not a cover level
                # (TA4: a machine that holds a list gets more than this).
                notes.append(
                    f"structural-only by design on the ci plane — it never "
                    f"passes {scanner.full_cover_flag} (the term list is "
                    "machine-local, so a runner holds none); full cover is "
                    "the hook plane's")
            else:
                # Any other plane omitting the flag is a gap, not a design.
                notes.append(f"cover not guaranteed — the {plane} plane does "
                             f"not pass {scanner.full_cover_flag}")
        # Scope drift on a SOFTENABLE check (TA3). The blocking guard above
        # covers only checks with no advisory form; a softenable one whose
        # scope has partly stopped resolving just quietly ran on less, with no
        # line anywhere and the board showing the declared scope as if it were
        # the scanned one. It must not block — that is the code-only-repo case
        # the skip branch exists for — but shrunken cover reported as full is
        # the defect this whole track is about, so it renders 🟡 and reaches
        # `--json` and the fleet board by the same route as EP3's.
        if missing:
            notes.append(f"{len(missing)} of {len(declared)} scope paths "
                         f"missing ({', '.join(missing)}) — ran on the rest")
        partial = "; ".join(notes)
        adv = cfg.advisory.get(scanner.name) if state == "advisory" else None
        today = _today()
        expired = bool(adv and adv.expired(today))
        # 110/060 part 2: the review-by dates in this check's ignore file(s).
        # Read off the file the scanner just read, by the one shared parser, so
        # this cannot disagree with the `deferments:` line it printed. A local
        # check has no ignore-file map, so it reads as no deferments.
        deferments = (
            {**DEFERMENTS_NONE} if scanner.is_local else
            _deferments_for(scanner.name, root, today))
        results.append(Result(
            scanner.name, state, rc, local=scanner.is_local, partial=partial,
            ran=rc != 2,
            reason=(adv.why if adv else ""),
            review_by=(adv.review_by or "" if adv else ""),
            expired=expired,
            # Computed here, where `today` is known, so `render` stays a pure
            # function of the results it is handed.
            days_over=(_days_over(adv.review_by or "", today) if expired
                       else ""),
            advisory=advisory_findings,
            kind=(adv.kind or "" if adv else ""),
            date_note=(later.get(scanner.name, "") if adv else ""),
            barred_from=(ADVISORY_BARRED_FROM[scanner.name].isoformat()
                         if adv and scanner.name in ADVISORY_BARRED_FROM
                         else ""),
            deferments=deferments,
            warns_until=_warns_until_iso(scanner, state, tools),
            impact=cfg.impact.get(scanner.name, {}),
        ))
    return results


def _warns_until_iso(scanner: Scanner, state: str, tools: Path | None) -> str:
    """The `Result.warns_until` value: the scanner's date for a check the
    plan put in the dated state; "" otherwise, or when it cannot be read."""
    if state != WARNS_UNTIL:
        return ""
    end = warning_period_end(scanner, tools)
    return end.isoformat() if end else ""


# The note a warn-only line carries, every run. Deliberately shares no wording
# with E6b's advisory-count note above it: that one says "advisory finding(s)"
# and sits on a check whose state is still `enforced`, this one says "warn-only"
# and sits on a check that has no enforcing form. A reader must be able to tell
# "blocking check that also reported findings it passed on" from "check that can
# never block", and two notes both spelled "advisory" would not let them.
WARN_ONLY_NOTE = "warn-only wiring — reports findings, can never block this build"
# The fourth state's note (115/550 item 1). Says what differs from the line
# above: this check HAS a blocking form, and the date in its state column is
# when it starts using it.
WARNS_UNTIL_NOTE = ("dated warning period — reports findings, blocks from "
                    "that date")


def _deferment_problem(summary: dict) -> str:
    import allowmarker  # beside this file, as `report` is
    return allowmarker.deferment_problem(summary)


def render(results: list[Result], plane: str) -> str:
    icon = {"enforced": "✅", "warn-only": "👁️ ", WARNS_UNTIL: "⏳",
            "advisory": "⚠️ ", "disabled": "⏭ ", "skipped": "⏭ "}
    lines = [f"atelier floor — {plane} plane"]
    for r in results:
        # A partial pass gets its own mark. It passed and it blocks, so it is
        # not ❌ — but rendering it ✅ beside a full-cover check is the exact
        # claim EP3 caught: identical output for materially different cover.
        mark = "❌" if r.failed else ("🟡" if r.partial and not r.failed
                                      else icon[r.state])
        # An advisory carries its reason and its end date on the line. Expired
        # is 🔴 and says so — it does not block (a commit failing on a date set
        # months ago is how a forcing function becomes a --no-verify habit), it
        # just stops looking like a decision anyone is still standing behind.
        if r.state == "advisory" and not r.failed and r.expired:
            mark = "🔴"
        # E6b's board leg. A check that REPORTED findings without blocking on
        # them says so here, every run, with the number — because the whole
        # bargain of the advisory tier is that widening detection costs a
        # printed line rather than a blocked commit, and a line nobody sees is
        # not a cost, it is cover (EI1). 🟡 rather than ✅: the check passed and
        # there is something to read, which is what this mark has always meant
        # on this board. The count is read off THIS run, so it cannot drift from
        # what the scanner just printed — and it cannot quietly vanish either:
        # -1 says the count line itself went missing, which is a louder line
        # than any number, and it takes the 🔴 an expired advisory would.
        # Only the marks that mean LESS than these are overridden: ❌ and the
        # expiry 🔴 already say something worse, and keep the line.
        advisory_note = ""
        if r.advisory > 0 and r.state == "advisory":
            # A softened check already passes every finding, so the count is
            # only the scanner's own report-only tier, and 🟡 would hide the
            # softened ⚠️ under the word "advisory" with a second meaning
            # (DQ3, 160/988). Say what the number counts; keep the mark.
            advisory_note = (f"🟡 {r.advisory} on the scanner's own "
                             "report-only list; its softened findings are not "
                             "in this count")
        elif r.advisory > 0:
            advisory_note = (f"🟡 {r.advisory} advisory finding(s) — reported, "
                             "not blocking")
            if mark not in ("❌", "🔴"):
                mark = "🟡"
        elif r.advisory < 0:
            advisory_note = ("🔴 declares an advisory count and did not print "
                             "exactly one — the count contract has drifted, "
                             "not the findings")
            if mark != "❌":
                mark = "🔴"
        # Every note, joined — never one instead of another. `reason` (an
        # advisory's `why`) used to be preferred over `partial` (the cover or
        # scope-drift note), and C1 populates `reason` for EVERY advisory
        # result, so a softened check with a shrinking scope showed the excuse
        # and hid the shrink; the drift note survived only in --json. A
        # softened check whose cover is quietly shrinking is the board's
        # worst-informed case, which is exactly where the note was being
        # dropped (C1 cold pass, C1F1, ruled JOIN THE NOTES 2026-07-28).
        # The third state's own note. It rides in the SAME joined list as every
        # other note (C1F1's rule — notes accumulate, never displace), so a
        # warn-only check with a shrinking scope says both things.
        warn_note = (WARN_ONLY_NOTE
                     if r.state == "warn-only" and not r.failed else "")
        # The fourth state: the date stands in the state column itself, and the
        # note says it is a period that ends. A date that could not be read is
        # 🔴, never a block, and never the green tick.
        state_word = r.state
        if r.state == WARNS_UNTIL:
            state_word = f"warns until {r.warns_until or '?'}"
            if not r.failed:
                warn_note = WARNS_UNTIL_NOTE
                if not r.warns_until:
                    const = getattr(BY_NAME.get(r.name), "warn_until", "")
                    warn_note = (f"🔴 the date in {const or 'its constant'} "
                                 "could not be read from the scanner — not "
                                 "claimed as a gate")
                    mark = "🔴"
        barred_note = (f"🔴 {r.state} barred from {r.barred_from}: from that "
                       "date this declaration is a config error and the floor "
                       "blocks" if r.barred_from else "")
        if barred_note and mark != "❌":
            mark = "🔴"
        # 110/060 part 2: a lapsed or unreadable `review-by` in this check's
        # ignore file(s), worded as one note in the same joined list. Warn-only
        # and 🟡 like the advisory count above: it never overrides ❌ or 🔴, and
        # it moves no exit status. Nothing is printed for a check with none,
        # so a repo without dates renders exactly as before.
        deferment_note = _deferment_problem(r.deferments)
        if deferment_note and mark not in ("❌", "🔴"):
            mark = "🟡"
        said = [s for s in (r.reason, warn_note, r.partial, advisory_note,
                            deferment_note, barred_note, impact_note(r.impact),
                            r.date_note and f"🟡 {r.date_note}") if s]
        note = f"  ({'; '.join(said)})" if said else ""
        # A live date is shown as an advisory's is, beside the note: when the
        # soonest one is due, for the check whose deferments are all current.
        if r.deferments["next_review_by"] and not deferment_note:
            note += (f"  [{r.deferments['dated']} deferment(s), "
                     f"next review by {r.deferments['next_review_by']}]")
        if r.state == "advisory":
            if r.review_by:
                # How long it has stood, not just that it stood too long: the
                # count is what separates "expired on Friday" from "abandoned
                # in March", and it belongs where a commit is being made (C1F2).
                note += (f"  [{r.kind + ', ' if r.kind else ''}"
                         f"review by {r.review_by}"
                         + (f" — PASSED, {r.days_over}]" if r.expired
                            else "]"))
        if r.state == "disabled":
            # 320/800, the twin of the advisory end date above: warn-first, so
            # neither branch touches `failed` or the exit status.
            if r.undated:
                # The mark the fleet board gives the same state (160/1270 DE10).
                if mark != "❌":
                    mark = "🟡"
                note += ("  no end date — a disabled check carries a "
                         "review-by date; warning only")
            elif r.review_by:
                if r.expired and mark != "❌":
                    mark = "🔴"
                note += (f"  [review by {r.review_by}"
                         + (f" — PASSED, {r.days_over}]" if r.expired
                            else "]"))
        # A local check is marked, not segregated: it blocks the same commit as
        # a fleet check, so it belongs in the same list — but a reader must be
        # able to tell which line came from this repo's own decision.
        tag = " · local" if r.local else ""
        lines.append(f"  {mark} {r.name:<11} {state_word}{tag}{note}")
    bad = [r.name for r in results if r.failed]
    if bad:
        lines.append("")
        lines.append(f"BLOCKED by: {', '.join(bad)}")
        broke = [r.name for r in results if r.failed and r.rc == 2]
        if broke:
            lines.append(
                f"{', '.join(broke)}: exit 2 means the scan itself could not "
                "run, not that it found something. Read that\nscanner's "
                "message above; a marker or an ignore glob will not clear it.")
        lines.append(
            "Fix the finding(s) above — remove and ROTATE a real secret, fix a "
            "broken link,\nharvest a stranded item — or exempt a false positive "
            "with the scanner's\n`<name>:allow: <reason>` line marker or a "
            "`.<name>ignore` glob, then retry."
        )
        if "visibility" in bad:
            lines.append("")
            lines.append(
                "🚨 visibility is not a finding to exempt: the repo is "
                "declared private and GitHub\nsays it is public. Make it "
                "private again first; the rest follows (260/050).")
    return "\n".join(lines)


# THE FLOOR'S OWN COVERAGE LINE (115/130). Every tree scanner prints
# `coverage: N file(s) opened · M <unit>` through `report.coverage_line`, and
# floor passes those lines through on its stream. What none of them can say is
# the floor's own half: how many of the checks it planned it actually ran. A
# run where every check was disabled, skipped for a missing tree, or refused
# before it started prints a column of ⏭ marks and exits 0, which reads like a
# clean floor; this line says how many ran, and warns when none did. The unit
# is the check, not the file: summing files across scanners would add unlike
# things and count a file once per check that opened it. Reading each
# scanner's own line back would need floor to capture output it streams live
# (TA4's call, above), so it does not. Informational only: no exit status
# moves.
def coverage_counts(results: list[Result]) -> tuple[int, int]:
    """(checks run, checks listed) over the scanner results of one run. The
    caller passes the plan's results only, never the `commit-msg` or
    `visibility` lines main() appends, which are not checks the plan made."""
    return sum(1 for r in results if r.ran), len(results)


def coverage_summary(results: list[Result]) -> str:
    """The floor's line, in the shared shape every scanner prints."""
    import report  # beside this file, as for every scanner it runs
    ran, listed = coverage_counts(results)
    return report.coverage_line(
        ran, listed, noun="check(s) run", unit="check(s) listed",
        files_what="checks", units_what="checks")


def tree_summary(root: Path, tools: Path) -> str | None:
    """The floor's tree line: the tree it read and the tools that read it, in
    the shared shape (`treeline.py`). None when `ATELIER_NO_TREE_LINE` is set."""
    import treeline  # beside this file, as report is
    return treeline.line(root, tools)


def coverage_json(results: list[Result]) -> dict:
    """The `--json` twin: known zeros kept, one new top-level key."""
    ran, listed = coverage_counts(results)
    return {"checks_run": ran, "checks_listed": listed,
            "scanned_nothing": ran == 0}


# THE DECLARATION READER (115/120, step 0). Reported only: nothing here touches
# an exit code, and the hook plane never calls it, so an unrelated commit pays
# nothing. Per field it says `met`, `resolves`, `unmet` or `missing`, and only a
# machine's half of each: a citation resolving is not a reviewer having read it
# against the check, so `rule` stays `resolves` until `reviewed` names a verdict.
# `met` is what "meets all five" counts. A field that fails the machine's half
# is `unmet` with the reason, rendered the same as a stated `Unmet`.
DECLARES_FIELDS = ("rule", "grounding", "purpose_gap", "window", "posture")
WINDOW_FITS = ("inside", "outside-directive", "outside-warn-only",
               "outside-widened")
POSTURES = ("cheap-failure", "forbids-the-act")
_CITE_SECTION_RX = re.compile(r"^(docs/(?:method|build)/[^§]+\.md) § (.+)$")
_CITE_ADR_RX = re.compile(r"^ADR (\d{4})$")
_CITE_BOARD_RX = re.compile(r"^board (\d{3})/(\d{3})$")
# What `reviewed` must name: a verdict file, checked like a citation (CD1).
_REVIEWED_RX = re.compile(r"^docs/reviews/\S+\.md$")
_CITE_DECISION_RX = re.compile(r"^docs/decisions/\S+$")
# With a class, a method of it; with none, a function of the module, pytest's
# usual form (320/1230), which must start `test` or it is only a helper's name.
_REPLAY_RX = re.compile(r"^(?P<path>[^:]+\.py)::(?:(?P<cls>\w+)\.(?P<test>\w+)"
                        r"|(?P<func>test\w*))$")


def _safe_rel(rel: str, base: Path) -> bool:
    """A cited path stays inside its base, symlinks followed (160/1430 CD4). A
    child's `local` declaration is author-supplied, so this is what stops one
    naming a file outside the repo."""
    p = PurePosixPath(rel)
    return (not p.is_absolute() and ".." not in p.parts
            and _inside(base, base / rel))


def _heading_set(path: Path) -> set[str]:
    """The normalised Markdown headings of a file, fenced code excluded."""
    from fence import Fence  # beside this file, as `report` is
    heads: set[str] = set()
    fence = Fence()
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if fence.is_text(line):
            m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
            if m:
                heads.add(_norm_heading(m.group(1)))
    return heads


def _norm_heading(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", text)).strip().lower()


def _citation_problem(cite: str, base: Path, cache: dict) -> str:
    """Why `cite` does not resolve under `base`, or "" if it does."""
    if (m := _CITE_SECTION_RX.match(cite)):
        rel, heading = m.group(1), m.group(2)
        if not _safe_rel(rel, base):
            return f"{cite}: not a path inside the repo"
        path = base / rel
        if not path.is_file():
            return f"{cite}: no such file"
        heads = cache.setdefault(rel, _heading_set(path))
        if _norm_heading(heading) not in heads:
            return f"{cite}: no such heading"
        return ""
    if (m := _CITE_ADR_RX.match(cite)):
        decisions = base / "docs" / "decisions"
        if any(decisions.glob(f"{m.group(1)}-*.md")):
            return ""
        return f"{cite}: no such ADR"
    if (m := _CITE_BOARD_RX.match(cite)):
        if any((base / "docs" / "roadmap").glob(
                f"{m.group(1)}-*/{m.group(2)}-*.md")):
            return ""
        return f"{cite}: no such board item"
    if _CITE_DECISION_RX.match(cite):
        if _safe_rel(cite, base) and (base / cite).is_file():
            return ""
        return f"{cite}: no such decision record"
    return f"{cite}: not a citation the grammar knows"


def _replay_problem(replay: str, base: Path, cache: dict) -> str:
    """Why `replay` is not a real test, or "" if it is. Read with `ast`:
    no import and no run, so a broken test module is a finding, not a crash."""
    m = _REPLAY_RX.match(replay)
    if not m:
        return f"{replay}: not path::Class.test_name or path::test_name"
    rel = m.group("path")
    if not _safe_rel(rel, base):
        return f"{replay}: not a path inside the repo"
    path = base / rel
    if not path.is_file():
        return f"{replay}: no such test file"
    import ast
    if rel not in cache:
        def functions(node: "ast.Module | ast.ClassDef") -> set[str]:
            return {f.name for f in node.body
                    if isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef))}
        try:
            tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
        except (SyntaxError, ValueError):
            # One bad module is this field's finding, not every field's (CD3).
            return f"{replay}: the test module does not parse"
        # The module's own functions sit under None, where a class name would be.
        cache[rel] = {None: functions(tree), **{
            n.name: functions(n) for n in tree.body if isinstance(n, ast.ClassDef)}}
    if (m.group("test") or m.group("func")) not in cache[rel].get(m.group("cls"), ()):
        return f"{replay}: no such test"
    return ""


def _unmet_field(u: Unmet) -> dict:
    return {"state": "unmet",
            "reason": u.reason + (f" (owed: {u.owed})" if u.owed else "")}


def _read_rule(d: "Declares", base: Path, cache: dict) -> dict:
    if isinstance(d.rule, Unmet):
        return _unmet_field(d.rule)
    problems = [p for c in d.rule if (p := _citation_problem(c, base, cache))]
    if not d.rule or problems:
        return {"state": "unmet",
                "reason": "; ".join(problems) or "no citation stated"}
    said = d.reviewed.strip()
    if _REVIEWED_RX.match(said) and _safe_rel(said, base) and (base / said).is_file():
        return {"state": "met", "reason": ""}
    if said:
        return {"state": "resolves",
                "reason": f"the citation resolves; `reviewed` names no verdict "
                          f"file under docs/reviews/: {said!r}"}
    return {"state": "resolves",
            "reason": "the citation resolves; no verdict has read it against "
                      "the check"}


def _read_grounding(d: "Declares", base: Path, cache: dict) -> dict:
    if isinstance(d.grounding, Unmet):
        return _unmet_field(d.grounding)
    problems: list[str] = []
    for g in d.grounding:
        inc = g.incident
        if not inc.startswith("injected: ") and not _CITE_BOARD_RX.match(inc) \
                and not (_safe_rel(inc, base) and (base / inc).is_file()):
            problems.append(f"{inc}: not a board item, a verdict path or "
                            "`injected:`")
        elif _CITE_BOARD_RX.match(inc) and (p := _citation_problem(inc, base,
                                                                  cache)):
            problems.append(p)
        if isinstance(g.replay, Unmet):
            problems.append(_unmet_field(g.replay)["reason"])
        elif (p := _replay_problem(g.replay, base, cache)):
            problems.append(p)
    if not d.grounding or problems:
        return {"state": "unmet",
                "reason": "; ".join(problems) or "no incident stated"}
    return {"state": "met", "reason": ""}


def read_declaration(s: Scanner, base: Path, cache: dict | None = None) -> dict:
    """Per-field state of `s`'s declaration. Never raises: a declaration this
    reader cannot read is reported as missing, the warn-first guarantee."""
    cache = {} if cache is None else cache
    d = s.declares
    fields: dict[str, dict]
    if not isinstance(d, Declares):
        reason = ("not declared, or malformed in " + CONFIG_NAME if s.is_local
                  else "not declared")
        fields = {f: {"state": "missing", "reason": reason}
                  for f in DECLARES_FIELDS}
    else:
        try:
            gap = d.purpose_gap
            fields = {
                "rule": _read_rule(d, base, cache),
                "grounding": _read_grounding(d, base, cache),
                "purpose_gap": (
                    _unmet_field(gap) if isinstance(gap, Unmet) else
                    {"state": "met", "reason": ""}
                    if gap.strip() and gap.strip().lower() != s.why.strip().lower()
                    else {"state": "unmet",
                          "reason": "empty, or only the `why` restated"}),
                "window": (
                    _unmet_field(d.window) if isinstance(d.window, Unmet) else
                    {"state": "met", "reason": ""}
                    if d.window.fits in WINDOW_FITS
                    else {"state": "unmet",
                          "reason": f"fits: {d.window.fits!r} is not one of "
                                    "the four answers"}),
                "posture": (
                    _unmet_field(d.posture) if isinstance(d.posture, Unmet) else
                    {"state": "met", "reason": ""}
                    if d.posture in POSTURES
                    else {"state": "unmet",
                          "reason": f"{d.posture!r} is neither posture"}),
            }
        except Exception as exc:  # a reader bug must never fail the floor
            fields = {f: {"state": "missing",
                          "reason": f"unreadable declaration: {exc}"}
                      for f in DECLARES_FIELDS}
    return {"name": s.name,
            "origin": "local" if s.is_local else "fleet",
            "met": sum(1 for f in fields.values() if f["state"] == "met"),
            "of": len(DECLARES_FIELDS),
            "fields": fields}


def declarations_report(cfg: Config, tools: Path, root: Path) -> dict:
    """Every check's declaration. A fleet check's citations resolve against
    atelier's own tree (the parent of the tools dir) and a local check's
    against the repo that declares it. Field set stable, known zeros included."""
    fleet_cache: dict = {}
    local_cache: dict = {}
    entries = [read_declaration(s, root, local_cache) if s.is_local
               else read_declaration(s, tools.parent, fleet_cache)
               for s in (*SCANNERS, *cfg.local)]
    for e in entries:
        # What the repo at `root` declares TO this check, beside what the check
        # declares about itself (E6d). Not one of the five fields.
        e["impact"] = cfg.impact.get(e["name"], {})
    return {"checks": len(entries),
            "meet_all_five": sum(1 for e in entries if e["met"] == e["of"]),
            "entries": entries}


def declarations_line(report: dict) -> str:
    """The one line the CI plane and the fleet board carry."""
    mark = "✅" if report["meet_all_five"] == report["checks"] else "🟡"
    return (f"{mark} declarations: {report['checks']} checks, "
            f"{report['meet_all_five']} meet all five "
            "(floor.py --declarations)")


def render_declarations(report: dict) -> str:
    """The full table: one block per check, one line per field."""
    mark = {"met": "✅", "resolves": "🔎", "unmet": "🟡", "missing": "🟡"}
    lines = [f"floor declarations — {report['checks']} checks, "
             f"{report['meet_all_five']} meet all five"]
    for e in report["entries"]:
        lines.append("")
        tag = " · local" if e["origin"] == "local" else ""
        lines.append(f"{e['name']}{tag}  decl {e['met']}/{e['of']}")
        for name in DECLARES_FIELDS:
            f = e["fields"][name]
            note = f" — {f['reason']}" if f["reason"] else ""
            lines.append(f"  {mark[f['state']]} {name:<12} {f['state']}{note}")
        if e["impact"]:
            lines.append(f"  🔎 this repo: {impact_note(e['impact'])}")
    return "\n".join(lines)


def _selftest() -> int:
    """Prove the decision logic offline — no scanner is invoked. What matters
    here is that the config cannot quietly mean less than it says."""
    import tempfile

    fails: list[str] = []

    def check(label: str, cond: bool) -> None:
        if not cond:
            fails.append(label)

    # Every registered scanner runs on both planes unless deliberately absent.
    for s in SCANNERS:
        check(f"{s.name} has a hook form",
              s.hook is not None or s.msg is not None or s.name in CI_ONLY)
        check(f"{s.name} has a ci form",
              s.ci is not None or s.name in HOOK_ONLY)
    check("no existing registry entry reads a message by accident",
          all(s.msg is None or s.hook is None for s in SCANNERS))

    # The boundary/integrity checks must have NO advisory form — this is the
    # rule the whole "nothing is silently absent" design rests on.
    # Two hand-kept lists, held equal to the registry: a softened check, and a
    # new check nobody put on either list, both fail here (160/860 AV2, AV8).
    check("the checks that cannot be softened are exactly the seven named",
          {s.name for s in SCANNERS if s.advisory is None}
          == {"secretscan", "leakscan", "conflictscan", "linkscan",
              "reviewscan", "board", "licenscan"})
    check("the checks with an advisory form are exactly those named",
          {s.name for s in SCANNERS if s.advisory is not None}
          == {"publishscan", "sizescan", "datescan", "wrapscan", "spellscan",
              "harvestscan", "pointerscan", "pathscan", "stampscan",
              "indexscan", "attribscan", "pdlistscan", "sweepscan",
              "namescan", "quotescan"})

    # THE THIRD RENDER STATE, and the invariant that keeps it derived rather
    # than declared. A check with no blocking form says so twice — once in the
    # registry shape (its `advisory` form IS its enforced form: softening it
    # changes nothing) and once in the state the board prints. If those two
    # ever disagree, one of them is lying to a reader, so they are pinned to
    # each other in BOTH directions: a new warn-first entry that forgets
    # `warn_only=True` fails here, and so does a `warn_only=True` on an entry
    # that does have a stricter form to fall back to.
    for s in SCANNERS:
        same_form = s.advisory is not None and s.advisory == s.hook
        check(f"{s.name}: warn-only render matches the registry's own shape",
              same_form == s.warns_only("hook"))
    check("a warn flag in the argv is enough on its own",
          BY_NAME["pathscan"].warns_only("ci")
          and not BY_NAME["pathscan"].warn_only)
    check("a check with no warn flag can still be warn-only",
          BY_NAME["harvestscan"].warns_only("ci")
          and "--warn" not in BY_NAME["harvestscan"].ci)
    check("a blocking check is not warn-only on either plane",
          not any(BY_NAME["secretscan"].warns_only(p) for p in PLANES))

    # THE FOURTH STATE (115/550 item 1): each dated check's date is read from
    # its own script, and the plan flips on that date, strictly before, in UTC.
    for s in SCANNERS:
        if not s.warn_until:
            continue
        end = warning_period_end(s)
        check(f"{s.name}: {s.warn_until} reads as a date", end is not None)
        if end is None:
            continue
        for p in PLANES:
            if s.template(p) is None or s.warns_only(p):
                continue
            before = {x.name: st for x, st in plan(
                p, Config(), today=end - datetime.timedelta(days=1))}
            on = {x.name: st for x, st in plan(p, Config(), today=end)}
            check(f"{s.name} warns until its date on {p}",
                  before[s.name] == WARNS_UNTIL)
            check(f"{s.name} is enforced from its date on {p}",
                  on[s.name] == "enforced")
    check("a dated check that errors still blocks",
          Result("attribscan", WARNS_UNTIL, 2).failed)

    default = Config()
    states = {s.name: st for s, st in plan("ci", default)}
    check("default enforces secretscan", states["secretscan"] == "enforced")
    check("default enforces sizescan", states["sizescan"] == "enforced")
    check("licenscan is opt-in", states["licenscan"] == "skipped")
    for name in ("harvestscan", "pointerscan", "pathscan"):
        check(f"{name} plans as warn-only, not as enforced",
              states[name] == "warn-only")

    cfg = Config(advisory=("wrapscan",), disabled={"spellscan": "no prose"})
    states = {s.name: st for s, st in plan("ci", cfg)}
    check("advisory honoured", states["wrapscan"] == "advisory")
    check("disabled honoured", states["spellscan"] == "disabled")
    check("others still enforced", states["secretscan"] == "enforced")

    # Advisory selects the softened argv, and only for the named scanner.
    root = Path("/repo")
    soft = _render(BY_NAME["wrapscan"].advisory, root, cfg)
    check("advisory form warns", "--warn" in soft)
    hard = _render(BY_NAME["wrapscan"].ci, root, cfg)
    check("enforced form does not warn", "--warn" not in hard)
    check("sizescan advisory drops --check",
          "--check" not in _render(BY_NAME["sizescan"].advisory, root, cfg))

    def rejects(label: str, payload: object) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td)
            (p / CONFIG_NAME).write_text(json.dumps(payload), encoding="utf-8")
            try:
                Config.load(p)
            except ConfigError:
                return
            fails.append(f"accepted bad config: {label}")

    # Scope overrides widen a check to several subtrees, and stay local to the
    # scanner that declared one.
    scoped = Config(scope={"wrapscan": ("docs/method", "docs/build")})
    rendered = _render(BY_NAME["wrapscan"].ci, root, scoped, "wrapscan")
    check("override expands to every subtree",
          sum(1 for a in rendered if a.endswith(("method", "build"))) == 2)
    check("override leaves --root intact", "--root" in rendered)
    check("unscoped scanner keeps its own default",
          len(_render(BY_NAME["datescan"].ci, root, scoped, "datescan")) ==
          len(BY_NAME["datescan"].ci))

    # Extra flags append, and cannot displace the template's own arguments —
    # the networking-repo case (leakscan's IP/MAC rules are content there).
    flagged = Config(flags={"leakscan": ("--disable", "ipv4,ipv6,mac-address")})
    argv = _render(BY_NAME["leakscan"].hook, root, flagged, "leakscan")
    check("extra flags appended", argv[-2:] == ["--disable", "ipv4,ipv6,mac-address"])
    check("template args survive extra flags", "--staged" in argv and "--root" in argv)
    check("flags stay local to their scanner",
          "--disable" not in _render(BY_NAME["secretscan"].hook, root,
                                     flagged, "secretscan"))
    # The reasoned spelling renders identically — the `why` is a record, never
    # an argument, so it must never reach the scanner's argv (EP1(b)).
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        (p / CONFIG_NAME).write_text(json.dumps(
            {"flags": {"leakscan": {"args": ["--disable", "ipv4"],
                                    "why": "IPs are content here"}}}),
            encoding="utf-8")
        reasoned = Config.load(p)
    argv = _render(BY_NAME["leakscan"].hook, root, reasoned, "leakscan")
    check("a reasoned flags override still appends its args",
          argv[-2:] == ["--disable", "ipv4"])
    check("a flags reason never reaches the scanner",
          "IPs are content here" not in argv)

    # THE REPO-LOCAL SEAM — it must only ever ADD.
    tripwire = {"local": {"tripwire": {"run": "tools/tripwire.py",
                                       "why": "estate tokens never enter a commit",
                                       "planes": ["hook"]}}}
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        (p / CONFIG_NAME).write_text(json.dumps(tripwire), encoding="utf-8")
        loaded = Config.load(p)
    check("local check parses", len(loaded.local) == 1)
    check("local check is marked local", loaded.local[0].is_local)
    hook_states = {s.name: st for s, st in plan("hook", loaded)}
    ci_states = {s.name: st for s, st in plan("ci", loaded)}
    check("local check enforces on its declared plane",
          hook_states["tripwire"] == "enforced")
    check("off-plane local check still lists, as skipped",
          ci_states["tripwire"] == "skipped")
    check("a local check does not disturb the fleet floor",
          hook_states["secretscan"] == "enforced"
          and len(hook_states) == sum(s.msg is None for s in SCANNERS) + 1)
    check("local scope is read from the declaration",
          subtrees(root, Config(local=(Scanner("x", [], [], [], "w", run="c.py",
                                               scope_paths=("src",)),)), "x") == ["src"])

    # Softening a local check uses the SAME spelling as everything else.
    soft = {"local": tripwire["local"],
            "advisory": {"tripwire": {"why": "w", "review-by": "2999-01-01"}}}
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        (p / CONFIG_NAME).write_text(json.dumps(soft), encoding="utf-8")
        loaded = Config.load(p)
    check("local check can be advisory",
          dict((s.name, st) for s, st in plan("hook", loaded))["tripwire"] == "advisory")

    # The seam's own guards. The first is the load-bearing one: a local check
    # that could take a fleet scanner's name could silently replace it.
    rejects("local shadowing a fleet scanner",
            {"local": {"leakscan": {"run": "x.py", "why": "mine now"}}})
    rejects("local escaping the repo",
            {"local": {"t": {"run": "../../etc/evil.sh", "why": "w"}}})
    rejects("local with an absolute run path",
            {"local": {"t": {"run": "/usr/bin/env", "why": "w"}}})
    rejects("reasonless local", {"local": {"t": {"run": "x.py"}}})
    rejects("runless local", {"local": {"t": {"why": "w"}}})
    rejects("local on an unknown plane",
            {"local": {"t": {"run": "x.py", "why": "w", "planes": ["prod"]}}})
    rejects("local on no plane at all",
            {"local": {"t": {"run": "x.py", "why": "w", "planes": []}}})
    rejects("local as a list", {"local": [{"name": "t"}]})
    rejects("local tuned through the fleet blocks",
            {"local": {"t": {"run": "x.py", "why": "w"}},
             "flags": {"t": {"args": ["--quiet"]}}})

    rejects("unknown scanner", {"disabled": {"nosuchscan": "why"}})
    rejects("empty scope override", {"scope": {"wrapscan": {"paths": []}}})
    # The sharpest one: --warn via `flags` would be an advisory downgrade that
    # bypasses every guard on `advisory`, on a scanner that has no advisory form.
    rejects("softening flag smuggled in",
            {"flags": {"secretscan": {"args": ["--warn"], "why": "w"}}})
    rejects("mode flag smuggled in", {"flags": {"sizescan": {"args": ["--json"]}}})
    # G3: leakscan's listing mode exits 0 without scanning — a reasoned
    # override must not be able to turn the boundary into a listing.
    rejects("listing mode smuggled in",
            {"flags": {"leakscan": {"args": ["--binary-entries"], "why": "w"}}})
    # …and abbreviated, which argparse expands to the same mode. The G3
    # grace has no flag of its own, so this is the only route around its
    # cut-off: a mode that never runs the gate.
    rejects("abbreviated listing mode smuggled in",
            {"flags": {"leakscan": {"args": ["--binary"], "why": "w"}}})
    rejects("abbreviated selftest smuggled in",
            {"flags": {"leakscan": {"args": ["--self"], "why": "w"}}})
    rejects("listing mode smuggled in as a scope path",
            {"scope": {"leakscan": {"paths": ["--binary-entries"], "why": "w"}}})
    # …and the ones that re-aim a check rather than change its mode (GM8).
    for flag in ("--root", "--terms", "--staged", "--ter"):
        rejects(f"{flag} would displace the template's own",
                {"flags": {"leakscan": {"args": [flag, "/dev/null"], "why": "w"}}})
    # EP1(b). The blocklist above stops the known arguments; this is what
    # stops the rest going unremarked on a check nobody may soften.
    rejects("reasonless flags on an unsoftenable check",
            {"flags": {"leakscan": {"args": ["--disable", "ipv4"]}}})
    rejects("empty flags override",
            {"flags": {"leakscan": {"args": [], "why": "w"}}})
    rejects("reasonless disable", {"disabled": {"spellscan": "  "}})
    dated = {"why": "w", "review-by": "2999-01-01"}
    rejects("unsoftenable advisory", {"advisory": {"secretscan": dated}})
    rejects("advisory+disabled", {"advisory": {"wrapscan": dated},
                                  "disabled": {"wrapscan": "x"}})
    # C1 phase 2 (020/070): the bare-list spellings are retired on all three
    # keys, softenable checks included — none of them can carry a reason.
    rejects("retired bare advisory list", {"advisory": ["wrapscan"]})
    rejects("retired bare scope list", {"scope": {"wrapscan": ["docs"]}})
    rejects("retired bare flags list", {"flags": {"datescan": ["--x"]}})
    rejects("disabled as a list", {"disabled": ["spellscan"]})
    rejects("unknown impact level",
            {"impact": {"secretscan": {"join_code": "huge"}}})
    rejects("a host named in a repo not declared private",
            {"impact": {"secretscan": {"examplehost_token": "estate"}}})
    rejects("not an object", [1, 2, 3])

    # Config-authored text cannot carry terminal escapes to an operator's
    # screen (C1F3). Checked here as well as in the suite because the selftest
    # is what a child runs when it doubts its own floor.
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        (p / CONFIG_NAME).write_text(json.dumps(
            {"advisory": {"wrapscan": {"why": "clearing\x1b[2J backlog",
                                       "review-by": "2999-01-01"}},
             "disabled": {"spellscan": "no prose\x07 here"}}), encoding="utf-8")
        loaded = Config.load(p)
    check("escape sequences stripped from a why",
          "\x1b" not in loaded.advisory["wrapscan"].why)
    check("escape sequences stripped from a disabled reason",
          "\x07" not in loaded.disabled["spellscan"])

    # An advisory reason must not displace a cover note on the same line
    # (C1F1): both are true, so both print.
    joined = render([Result("wrapscan", "advisory", 0, reason="clearing backlog",
                            partial="1 of 2 scope paths missing (gone) — ran "
                                    "on the rest",
                            review_by="2999-01-01")], "hook")
    check("an advisory reason does not displace the drift note",
          "clearing backlog" in joined and "scope paths missing" in joined)
    aged = render([Result("wrapscan", "advisory", 0, reason="clearing backlog",
                          review_by="2020-01-01", expired=True,
                          days_over=_days_over("2020-01-01", _today()))], "hook")
    check("an expired advisory says how long it has stood",
          "PASSED," in aged and "over]" in aged)

    # The three states must be DISTINGUISHABLE, not merely different internally.
    board = render([Result("linkscan", "enforced", 0),
                    Result("pathscan", "warn-only", 0),
                    Result("wrapscan", "advisory", 0, reason="re-baselining",
                           review_by="2999-01-01"),
                    Result("secretscan", "enforced", 0, advisory=3)], "hook")
    check("a blocking check still reads as a plain green tick",
          "✅ linkscan    enforced" in board)
    check("a warn-only check does not read as enforced",
          "👁️  pathscan    warn-only" in board and WARN_ONLY_NOTE in board)
    check("a child's advisory declaration stays its own state",
          "⚠️  wrapscan    advisory" in board)
    # The collision E6b's note could have caused: a BLOCKING check reporting
    # findings it passed on must not read like a check that cannot block.
    check("advisory findings on a blocking check are not warn-only",
          "🟡 secretscan  enforced" in board
          and "3 advisory finding(s)" in board)
    check("the two non-blocking notes share no wording",
          "advisory finding" not in WARN_ONLY_NOTE)
    # And the exit code is untouched: warn-only is a render fact, not a
    # softening. An environment error still blocks, exactly as it did when
    # these checks carried the `enforced` state.
    check("a warn-only check that errors still blocks",
          Result("pathscan", "warn-only", 2).failed)
    check("a warn-only check that passes does not",
          not Result("pathscan", "warn-only", 0).failed)

    # A missing config is full enforcement, not an error.
    with tempfile.TemporaryDirectory() as td:
        loaded = Config.load(Path(td))
        check("absent config enforces everything",
              not loaded.disabled and not loaded.advisory)

    for f in fails:
        print(f"floor selftest FAIL: {f}", file=sys.stderr)
    print(f"floor selftest: {'FAILED' if fails else 'ok'} "
          f"({len(SCANNERS)} scanners, {len(fails)} failure(s))")
    return 1 if fails else 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="floor", description=__doc__.split("\n")[0])
    p.add_argument("--plane", choices=("hook", "ci", MSG_PLANE), default="hook",
                   help="hook = staged/full-cover pre-commit; ci = whole-tree "
                        "backstop; msg = the commit-message gate")
    p.add_argument("--message-file", default="", metavar="PATH",
                   help="the commit message, as git passes it to commit-msg "
                        "(required with --plane msg, refused otherwise)")
    p.add_argument("--root", default=".", help="the repo to scan")
    p.add_argument("--tools", help="atelier's tools dir (default: env, git config, then here)")
    p.add_argument("--list", action="store_true", help="show the plan and exit")
    p.add_argument("--declarations", action="store_true",
                   help="print every check's declaration, field by field, and "
                        "exit 0 (reported, never enforced)")
    p.add_argument("--json", action="store_true", help="machine-readable result")
    p.add_argument("--selftest", action="store_true", help="prove the logic offline")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.selftest:
        return _selftest()
    # Refused, not defaulted: a message plane that read nothing would be a
    # green tick over a message nobody looked at.
    if (args.plane == MSG_PLANE) != bool(args.message_file) \
            and not (args.list or args.declarations):
        print("floor: --message-file goes with --plane msg, and is required "
              "there — BLOCKING (fail closed).", file=sys.stderr)
        return 1

    root = Path(args.root).resolve()
    try:
        cfg = Config.load(root)
    except ConfigError as e:
        # Fail closed: an unusable config blocks. A floor that guesses is not a floor.
        print(f"floor: {e}", file=sys.stderr)
        return 1

    tools = resolve_tools_dir(args.tools)
    if args.declarations:
        report = declarations_report(cfg, tools, root)
        print(json.dumps(report, indent=2) if args.json
              else render_declarations(report))
        return 0

    if args.list:
        caches: dict[Path, dict] = {root: {}, tools.parent: {}}
        for s, state in plan(args.plane, cfg, tools=tools):
            origin = "local" if s.is_local else "fleet"
            base = root if s.is_local else tools.parent
            decl = read_declaration(s, base, caches[base])
            # Column 2 stays one word (the CI selftest loop splits on it), so
            # the date goes at the end of the line.
            until = ""
            if state == WARNS_UNTIL:
                end = warning_period_end(s, tools)
                until = f" [until {end.isoformat() if end else '?'}]"
            print(f"{s.name:<11} {state:<9} {origin:<6} "
                  f"decl {decl['met']}/{decl['of']} {s.why}{until}")
        return 0

    ci = args.plane == "ci" and os.environ.get("GITHUB_ACTIONS") == "true"
    results = run(args.plane, root, tools, cfg, ci, json_mode=args.json,
                  msg_file=args.message_file)
    # Snapshot before the two non-check lines below join the list, so the
    # coverage line counts the plan and nothing else (115/130).
    plan_results = list(results)
    if args.plane == "hook":
        # One line, on the plane every existing clone runs on every commit.
        note = commit_msg_hook_note(root)
        if note:
            results.append(Result("commit-msg", "skipped", 0, reason=note))
    if args.plane == "ci":
        # No network, so unlike the line below it runs wherever the CI plane
        # does. The CI plane only: a hook line would add a row to every commit.
        results.append(check_visibility_declarations(root, cfg))
    if ci:
        # Inside Actions only: a local run has no GitHub context to ask, and
        # the hook plane never touches the network.
        vis = check_visibility(
            cfg, *(github_visibility() if cfg.visibility else (None,)))
        results.append(vis)
        if vis.failed:
            print(f"::error title=live breach::{_wc(vis.reason)}",
                  file=sys.stderr if args.json else sys.stdout, flush=True)

    if args.json:
        print(json.dumps({"plane": args.plane, "root": str(root),
                          "results": [r.__dict__ for r in results],
                          "coverage": coverage_json(plan_results),
                          "declarations": declarations_report(cfg, tools, root)},
                         indent=2))
    else:
        print(render(results, args.plane), file=sys.stderr)
        print(coverage_summary(plan_results), file=sys.stderr)
        # Which tree that was, and whose scanners read it (450/010 row 9):
        # `--root` defaults to the cwd, so a drifted shell scans the wrong
        # checkout and still prints green. Informational; never an exit.
        tree = tree_summary(root, tools)
        if tree:
            print(tree, file=sys.stderr)
        if args.plane == "ci":
            print(declarations_line(declarations_report(cfg, tools, root)),
                  file=sys.stderr)
    return 1 if any(r.failed for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
