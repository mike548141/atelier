# Cold review — `stampscan` reads a child's stamp at the child's pin, and runs warn-only on the floor's CI plane (`160/1900`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1900-rule-4-cold-pass-queued-stampscan-reads-the-childs-pin.md`

**Pass type:** a rule-4 code and doctrine cold pass per `docs/method/REVIEW.md`. The delta wires a
guard into every child's CI and rewrites the doctrine that says what reaches a child's floor copy:
doctrine by function (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Size of this pass:** large: one commit, about 550 added and 77 removed lines across 9 files
(about 270 in `tools/stampscan.py`, 160 in `tools/test_stampscan.py`, 60 in `tools/floor.py`,
the rest workflow, doctrine, skill, README and changelog).
**Why it earns a review:** this is the one check that tells a child its inlined safety floor still
says what atelier's floor said at the child's pin, and the floor-copy rule's blocking date is
2026-12-09. The worst failure is silent: `identical` printed for a copy that differs (a
placeholder fill absorbing a real reword, or the reference read at the wrong commit), or a
no-answer filed as `unverified` and shown under a warn-only line that exits 0, so a child's board
looks the same whether every stamp was verified or none was. The loud failure, a faithful child
blocked by a config error, would show on its next push.

## Spawn provenance

- **Author of the work under review:** session `9c5fa72c` (`atelier-fa`, Opus 5.5,
  principal-opened by `/atelier:work run`, 2026-11-27 UTC) and the Opus worker it dispatched,
  which wrote the code. The author queued this pass and neither briefs nor takes it.
- **Who wrote this brief:** a `claude-opus-5-5` subagent worker of headless brief-writer session
  `8a554ca5`, started 2026-11-29 UTC by the principal's review drain. Neither wrote any of this
  delta; the worker ran no review and used no Fable model. **Off-tier for review, disclosed:** it
  forms no finding and writes no severity; everything evaluative it formed is in the held sibling.
- **Barred from running this pass:** `8a554ca5` and its workers (whoever writes a brief does not
  run it); `9c5fa72c` and everything it started.
- **Contact, disclosed (rule 4):** the worker's only instructions came from its orchestrator: the
  item numbers, the paths of the house-form briefs, the rules of the brief-writing round, one
  correction to how this provenance names the worker, and a process note on running heavy test
  suites one at a time on a loaded machine. None carried a framing of the work. No contact with the
  author session.
- **Approval on the item:** the general Fable hold applies; it runs only on the principal's
  approval, at the next drain by default (`460/060`, as the pointer states). This brief is written
  for the 2026-11-30 drain.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An orchestrator may hold the context partition and commit the records
  off-tier, only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict.
- ⚠️ **Worker's exposure, disclosed:** the queue pointer of `160/1900` whole; the intent record
  `020/110` whole, including its DONE note and its commitment, worst-failure and why-the-floor-
  misses answers (the author's account); the delta read body-free through `coldsweep`; the HEAD
  text of `pins.read_pin`, `pins.fill_placeholders` and the stampscan registry entry; the pointer of
  `160/1240` (title only, to set the overlap) and of `160/1540`, `160/1590` and `160/1920`; the
  house-form briefs named by its orchestrator. It did not open any prior verdict (the 2026-07-26
  `stampscan` cold pass included), any commit body or the session log. The worker also briefed
  `160/1590`, whose subject is the visibility placeholders this check fills.

## The acceptance test

The bar the prior cold pass set for this wiring, as the delta's own docstring and the intent
record's first paragraph state it (ST3): child-side `source=` resolution must be **pin-aware** (a
child at `atelier@<SHA>` may lawfully differ from atelier@main), and `/atelier:repo create` must
know the markers are load-bearing. Any blocking flip is a later ruling of the principal's, after an
advisory soak. The floor-copy rule itself (`PROPAGATION.md` § *One statement, stamped copies* and
the floor boundaries under § *The standard child doctrine block*, *"Floor copy verbatim"*, ruled
2026-09-19) is the standard each `identical` answers to. Judge against those, and against
`REVIEW.md` V1 applied to the scanner's output.

## What the work is

The pointer's bound is every commit on `main` after `868faf8a` up to and including `ebebf653` (the
commit that lands the pointer) on `tools/stampscan.py`, `tools/test_stampscan.py`,
`tools/floor.py`, `tools/test_floor.py`, `.github/workflows/ci.yml`, `skills/repo/create.md`,
`docs/method/PROPAGATION.md`, `tools/README.md`, `CHANGELOG.md`. Three commits in that range touch
those paths:

- **`23af6cd4`** — `stampscan: read a child's stamp at the child's pin, and wire it warn-only
  (020/110)`. All nine paths. This is the delta.
- **`c2c772f2`** (`/atelier:repo hook`, `115/540`) and **`365d1782`** (`leakscan`, `020/040`),
  same author session, touch only `CHANGELOG.md` and `tools/README.md` for other tools. Out of
  scope except as they bear on this delta.

Confirm the tree holds the bound before any reading (must print `0`):

```
git merge-base --is-ancestor ebebf653 HEAD; echo $?
```

Read the delta body-free:

```
python3 tools/coldsweep.py --root . --commit 23af6cd4
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). The commit touches no board file; `ebebf653` is board only (the pointer and another
item), so do not read it.

**What has moved on these paths since, read off the tree at `78bf586e`:** `git log --format='%h %ad
%s' --date=iso ebebf653..HEAD -- tools/stampscan.py tools/test_stampscan.py tools/floor.py
tools/test_floor.py .github/workflows/ci.yml skills/repo/create.md docs/method/PROPAGATION.md`.
Two bear on this delta: `3d5f09d5` (line-marker review-by dates read in `stampscan` among others,
`110/060`) and `6ff96d9f` (`tools/floor.py`'s fourth render state, pass `160/1920`). Read them
body-free, only as far as they bear on this delta at HEAD.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (atelier's
`CLAUDE.md` step 4); the log is on rule 2's barred list.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- The pin-aware read applies "only when `source=` is NOT in the scanned tree, the tree is a git
  repository, and that repository is not the atelier checkout itself (same git common dir, so an
  atelier worktree counts as atelier)"; inside atelier and in a plain directory, nothing changes.
- The canonical text is "read from the atelier checkout AT THE CHILD'S OWN PIN, `git show
  <pin>:<source>`, the pin being the first `atelier@<sha>` in the child's CLAUDE.md … Never
  atelier's HEAD".
- The placeholders are "read out of the child's own lines and put back into the reference first
  (`pins.fill_placeholders`) … so a compliant copy compares identical and anything else is drift".
- "The source path is confined exactly as before (ST4)."
- A question the run cannot answer is `unverified`: "never clean, exit 2 without `--warn`, 0 with
  it, and never enough for `--require-stamps` or `--require-floor-stamp`"; a source absent from the
  child and from atelier at a pin it holds stays `missing-source`, a config error.
- In CI, "the reusable workflow already checks atelier out with full history (for signscan's pin),
  so every pin resolves there".
- CI plane only, because the whole-tree walk "took up to 14 s on the largest children measured";
  the floor lists it `skipped` on the hook plane, never absent.
- Measured: "all 25 stamped children measured on 2026-11-27 exited 2" before; after, "the same 25
  then read `identical`, and every child exited 0"; `pins.py --floor` agrees.
- `PROPAGATION.md`: since 2026-11-27, `stampscan` runs "in the child's own CI, warn-only … so it
  reports a copy that differs and blocks nothing"; the parent-only bullet now reads *Parent-only
  until 2026-11-27*.
- `skills/repo/create.md`: the marker lines "are load-bearing scaffold content"; `stampscan
  --require-floor-stamp --root . CLAUDE.md` proves the copy.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

Every surface the delta changed, at HEAD, and every surface that states what checks a child's floor
copy (V3): `PROPAGATION.md`, `tools/README.md` (`stampscan` and `pins.py` sections), the stampscan
and pins docstrings, `tools/floor.py`'s registry entry, `.github/workflows/floor.yml` (the reusable
workflow the children call) and the template workflows, `skills/repo/create.md`, the fleet skill's
sweep prompt. The children's CI as far as it can be read read-only (report by count only, never by
name or path).

**Non-goals:** the blocking flip and `320/130`'s cover-switch shapes (the principal's later
rulings); `160/1240`'s subject, which shares some paths and is briefed separately; `160/1920`'s
render state and `160/1590`'s visibility slots, except as each bears on this delta at HEAD. The
2026-07-26 cold pass's other findings are not reopened here; whether this delta meets its ST3 bar
is in scope.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   "the first `atelier@<sha>` in CLAUDE.md" the child's pin in every child? Is "the checkout this
   scanner ships in" the right atelier to read from, on a child's machine and in CI? Is
   `unverified`, exit 0 under `--warn`, a soak that can teach anyone anything, given the floor
   renders the line `👁️ warn-only` either way? Is a whole-tree walk the right scope for a block that
   lives in one file?
2. **Correctness & quality.** Re-drive every claim above with scratch fixtures: a child whose
   CLAUDE.md names an older `atelier@<sha>` in prose above the pin; a pin abbreviated to 7
   characters that is ambiguous; a child that is a worktree of a fork of atelier; a source with
   `..` or a symlink; a region renamed in the child; a fill that spans lines or contains the next
   canonical line's text; a pin the CI checkout lacks because `atelier-ref` is itself pinned.
   Record each overclaim against the text that makes it. Mutate `pin_context`, `resolve_at_pin` and
   `_evaluate_pinned` in a scratch copy to find tests that stay green on a broken delta.
3. **Completeness / harvest.** Every place that says what checks a child's copy (V3), including
   `pins.py`'s own docstring and its 2026-12-09 blocking date; one home for the pin-reading rule and
   for the placeholder list (V4); no contradiction between the scanner's exit-code table, the
   registry comment, README and `PROPAGATION.md` (V5). Did the retired `ci.yml` step's scope
   (`--root . .`) survive the move to the registry's `{scope}`, or did atelier's own coverage
   change?
4. **Security & privacy**, mandatory. At design altitude: a child's text chooses which atelier
   commit its copy is judged against (the pin), and which lines count as its fills; can a child
   (or anything that writes a child's CLAUDE.md) choose a reference that makes a weakened floor read
   `identical`? At code altitude: arguments built from child-controlled text passed to `git -C …
   show <pin>:<rel>` and `cat-file -e <pin>^{commit}` (argument injection, CWE-88; path traversal,
   CWE-22, against ST4's confinement); regexes compiled from canonical text and run over child text
   (ReDoS, CWE-1333, with `(.+?)` under DOTALL over up to eight lines). Check them against an open
   catalogue (OWASP ASVS V5, V12). `/security-review` reads a session's pending diff, not this
   delta: reproduce `23af6cd4` in a scratch clone to aim it at `tools/stampscan.py`, or discharge it
   by grounds and read by hand. Never run it with this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **D1.** The pin `pins.read_pin` returns is the commit the child's floor copy was taken from.
- **D2.** `fill_placeholders` absorbs only what a child legitimately fills; no reworded or added
  literal text in the floor survives as a "fill" and compares `identical`.
- **D3.** In a child's CI, the atelier checkout `stampscan` reads from holds the child's pin.
- **D4.** No child-controlled value reaches git as an option, and no source escapes the tree it is
  read from.
- **D5.** Inside atelier (main checkout or any worktree) the scanner behaves exactly as before.
- **D6.** "25 of 25 `identical`" is reproduced, and a deliberately broken child copy reds.

## Re-run obligation

Re-run, do not read. The worker ran each line below once, 2026-11-29 UTC, at `78bf586e`, from the
worktree root unless stated, under `nice`, one process at a time (Python 3.14.6). Read exit codes
explicitly. Check `uptime` first and `pgrep -fl unittest`: the machine's load average ran between 70
and 230 while these ran, and `test_floor` and `test_stampscan` are slow under load.

```
cd tools && nice -n 10 python3 -m unittest test_stampscan
```
Observed: `Ran 139 tests`, `OK`, exit 0 (about 47 s).

```
cd tools && nice -n 10 python3 -m unittest test_stampscan.ChildPinResolution
```
Observed: `Ran 14 tests`, `OK`.

```
cd tools && nice -n 10 python3 -m unittest test_floor
```
Observed: `Ran 294 tests`, `OK`, exit 0, in about 1,164 s under load (a run already in flight
from this worktree, by a sibling worker of the same brief-writer session; this worker waited for
it rather than start a second copy, and read its result file).

```
nice -n 10 python3 tools/stampscan.py --root . docs/build/templates/CLAUDE.md
```
Observed: exit 0, `1 stamped block(s) verified`, `[identical] matches canonical region 'floor'
(110 lines)` (inside atelier, so the pin path is not taken).

**The live claim, re-derive read-only.** Run `nice -n 10 python3 tools/stampscan.py --warn --json
--root <child> <child>` once per stamped child, from your worktree, and record counts only: how many
children, how many `identical`, `drift`, `unverified`, config errors, and the exit codes; never a
repo name, path or finding text. Then, in a scratch clone of one child, reword one literal floor
line and confirm it reds. The worker did not run these; the `pins.py --floor` counts it took for
`160/1590` are held in that pass's sibling, not this one.

## House rules for this run

- **Live systems:** read-only reads only; no live writes. No push, no write to GitHub, no network
  service changed. No fetch into any child or atelier checkout; a pin the checkout lacks is a
  result, not something to fix.
- **Never print a secret** or any personal data. Children are read-only and reported by count only,
  never by name, path or content. Probes use scratch copies and synthetic fixtures under your
  scratchpad, deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file. Other
  sessions may be live on this machine: touch nothing outside your worktree and scratchpad.
- One heavy process at a time, foreground, with a long timeout, under `nice -n 10`. Before a heavy
  suite, check `pgrep -fl unittest` for a copy already running from your worktree. Never run an
  installed tool by bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write to a commit subject before phase 2
  names the sibling by file and count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, private repo name, host or path.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every prior
verdict in `docs/reviews/` (the 2026-07-26 `stampscan` cold pass the delta's docstring names
included), every item under `docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's
pointer `1900` included), every commit's message body, and this intent record beyond its first
paragraph, because its DONE note carries the author's conclusions and measurements:

- `docs/roadmap/020-policy-as-code-programme-five-tracks-mik/110-d2-residue-stampscan-registry-wiring-stays-bar.md`

This brief's sibling is held outside the tree, by the orchestrator, at
`~/.claude/fable-held/atelier--2026-11-29-1957-stampscan-reads-the-childs-pin-cold.deferred.md` (by
count: 11 questions, 3 facts). It is released to you once your act 1 is committed; fold it in below
the verdict at the close. The delta's own docstrings, comments, tests, README and `CHANGELOG.md`
entry carry the author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/020-policy-as-code-programme-five-tracks-mik/110-d2-residue-stampscan-registry-wiring-stays-bar.md \
  "read_pin|fill_placeholders|pin_context|UNVERIFIED|unverified|CI_ONLY|stamp:begin"
```

The held sibling sits outside the tree, so no `--also-exclude` reaches it; do not open that path
before release. `--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, D1–D6 and
the re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier, any orchestrator with its spawn prompt and release message quoted with
absolute paths replaced by named placeholders, what you read, the UTC day), per-lens answers, V1–V7
each answered or discharged with grounds, each assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `FP`:
`FP1`, `FP2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. Record your
method beside them (`REVIEW.md` § *The lifecycle*): what you examined, in what order, for which
check, each with its exact command or file and line and its result, and what you left out and why.
Then STOP: act 1 is committed, unrevised, **before** the sibling is released. Edit no other file.

**Phase 2 (act 2).** Receive the sibling and open the barred records; screen the delta's commit
body; append `### Reconcile` beneath your verdict, with per-finding notes against the sibling's
questions and the author's account, any finding formed at reconcile marked as such, and the overall
line restated. Never revise act-1 text. Then fold the sibling in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.
