# Cold review — the floor's fourth render state, "warns until <date>", read from each scanner's own date constant (`160/1920`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1920-rule-4-cold-pass-queued-floor-warns-until-state.md`

**Pass type:** a rule-4 code cold pass per `docs/method/REVIEW.md`. The floor board is what every
child's hook and CI print about which gates hold, so its state column is a guard's account of
itself: doctrine by function (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Size of this pass:** medium: one code commit (about 480 added lines: roughly 210 in
`tools/floor.py`, 260 in `tools/test_floor.py`, 30 in `tools/README.md`) and a 14-line changelog
entry in the pointer's commit.
**Why it earns a review:** `✅ enforced` is read across the estate as "this gate held". The delta
changes when four checks earn that tick, and it does so by reading a date out of each scanner's
source text rather than from the scanner itself. The worst failure is a board that disagrees with
the scanner on the day it matters: `enforced` printed while the scanner still waves findings
through (overstated cover, the defect this delta exists to end), or `warns until` printed after the
scanner blocks. The second worst is a render path that puts a green tick on a check whose date
could not be read. Tests that compare the floor with the scanner's imported constant under a faked
clock would pass on both if the read and the scanner diverged in ways the fixture does not model.

## Spawn provenance

- **Author of the work under review:** session `4c77ea94` (`atelier-73`, Opus 5.5,
  principal-opened by `/atelier:work run`, 2026-11-28 UTC) and the Opus worker it dispatched,
  which wrote the code. The author queued this pass and neither briefs nor takes it. Session
  `a2097e54` (`atelier-b2`) wrote the design question and its options for the principal; queue run
  `608d8123` ran the census that found the defect.
- **Who wrote this brief:** a `claude-opus-5-5` subagent worker of headless brief-writer session
  `8a554ca5`, started 2026-11-29 UTC by the principal's review drain. Neither wrote any of this
  delta; the worker ran no review and used no Fable model. **Off-tier for review, disclosed:** it
  forms no finding and writes no severity; everything evaluative it formed is in the held sibling.
- **Barred from running this pass:** `8a554ca5` and its workers (whoever writes a brief does not
  run it); `4c77ea94` and everything it started; `a2097e54` (it framed the options); `608d8123`
  (it found the defect and checked part of the item).
- **Contact, disclosed (rule 4):** the worker's only instructions came from its orchestrator: the
  item numbers, the paths of the house-form briefs, the rules of the brief-writing round, and one
  correction to how this provenance names the worker. None carried a framing of the work. No
  contact with any author session.
- **Approval on the item:** the general Fable hold applies; it runs only on the principal's
  approval, at the next drain by default (`460/060`, as the pointer states). This brief is written
  for the 2026-11-30 drain.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An orchestrator may hold the context partition and commit the records
  off-tier, only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict.
- ⚠️ **Worker's exposure, disclosed:** the queue pointer of `160/1920` whole; the intent record
  `115/550` whole, including the principal's answer and the author's Progress note with its
  `review: owed` answers (the author's account); the code commit read body-free through
  `coldsweep`, and the changelog hunk of the pointer's commit the same way; the HEAD lines of the
  four scanners' date constants and their comparisons; `floor.py --list` and `--selftest` output;
  the house-form briefs named by its orchestrator; the pointers of `160/1540`, `160/1590` and
  `160/1900`. It did not open any prior verdict, any commit body or the session log.

## The acceptance test

The principal's answer on `115/550` item 1, 2026-11-27 (an answer to options a session wrote, not a
ruling in his words), his pick verbatim: *"Add the label (Recommended)"*; the option he picked read
that the board shows each check as "warns until <date>", the date read from the guard itself so it
cannot drift. The house rule the tick answers to is `floor.py`'s own docstring, *what a green tick
is allowed to mean* (three states ruled 2026-08-04): a tick is a gate that held. Judge the delta
against both, and against `REVIEW.md` V1 applied to the board's output: the board must never state
a gate more strongly than the scanner holds it.

## What the work is

- **`6ff96d9f`** — `floor: render a dated warning period as "warns until <date>", not enforced`.
  `tools/floor.py`, `tools/test_floor.py`, `tools/README.md`.
- **`ecd9bd78`** — `board 115/550, 160/1920: review owed on the warns-until state; changelog`.
  The delta in it is `CHANGELOG.md` only; its board files are the intent record and this pointer.

The pointer's bound is every commit on `main` after `ab8d9313` up to and including `ecd9bd78` on the
four paths. Confirm the tree holds it before any reading (must print `0`):

```
git merge-base --is-ancestor ecd9bd78 HEAD; echo $?
git log --format='%h %ad %s' --date=iso ab8d9313..ecd9bd78 -- tools/floor.py tools/test_floor.py tools/README.md CHANGELOG.md
```

Read body-free:

```
python3 tools/coldsweep.py --root . --commit 6ff96d9f
python3 tools/coldsweep.py --root . --commit ecd9bd78 --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). On `ecd9bd78` always pass `--path CHANGELOG.md`; with no `--path` the board files are left
out anyway, and nothing else is in it.

**What has moved on these paths since, read off the tree at `78bf586e`:** nothing on
`tools/floor.py` or `tools/test_floor.py`; `tools/README.md` and `CHANGELOG.md` carry later entries
for other work (line-marker review-by dates, `110/060`; the bound rule, `320/420`; `titlehook`),
which bear on this delta only where they touch the four scanners' sections or the *Wiring it in*
note. `git log --format='%h %s' ecd9bd78..HEAD -- tools/floor.py tools/test_floor.py tools/README.md`
lists them.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (atelier's
`CLAUDE.md` step 4); the log is on rule 2's barred list.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- The board "flips to `✅ enforced` on the day the scanner does": `in_warning_period` compares
  "strictly before the date, in UTC, as the scanners compare it".
- `read_date_constant` reads a module-level `const = datetime.date(Y, M, D)` "from the source and
  never imported, so a scanner's import-time code does not run inside the floor"; anything else
  returns None.
- "A declared constant that cannot be read counts as inside the period, so a broken read can never
  put the green tick back"; the board renders it 🔴 "warns until ?".
- "A plane whose form already carries `--warn` can never block, date or no date, and says so":
  warn-only outranks the dated state; a child's advisory declaration outranks both.
- "A broken scan blocks before the date as after it": `Result.failed` counts `warns-until` with a
  non-zero exit, and CI annotates it.
- `--list` keeps column 2 one word ("the CI selftest loop splits on it") and appends
  `[until <date>]`; `--json` carries `warns_until` on every result, "" for other states.
- The tripwire: "A test reds on any `*_UNTIL` or `*_FROM` date constant in `tools/` that is neither
  named in `warn_until` nor listed, with why, as not a check's state."
- The four entries: `attribscan` and `pdlistscan` on hook and CI; `namescan` and `quotescan` on the
  msg plane, their CI forms staying warn-only.
- `docs/method/GUARDS.md` "describes no render state" and so was not edited (stated in the intent
  record; test it against the tree).

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

Every consumer of the floor's state at HEAD: the render, `--list`, `--json`, the CI annotation, the
selftest, and anything outside `tools/floor.py` that parses those outputs (the fleet board, the
review and work skills' plans, `ccfleet`, any test that splits `--list`). A child runs this floor
from atelier's checkout through its hooks' tools setting and, in CI, at `atelier-ref` (default
`main`): the date read is always the parent's, never the child's; test whether that is what every
child should see.

**Non-goals:** the four scanners' own warning-period logic and dates, except as the floor reads
them; `stampscan`'s CI-only wiring (pass `160/1900`); `quotescan`'s declarations in the registry
(pass `160/1570`, under its own approval terms, as the pointer says); items 2–8 of `115/550`.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   reading a scanner's source text the right way to learn its date, against importing it, a
   registry field, or asking the scanner (a `--warns-until` flag)? Is one module-level literal the
   only shape a scanner's period can take, now and as scanners change? Is "warns until" the right
   reading for a check whose date was read wrongly but validly?
2. **Correctness & quality.** Re-drive every claim above with scratch copies of the scanners and of
   `floor.py`: a constant assigned twice, annotated, built from an alias (`dt.date`), shadowed by a
   later reassignment or a function the scanner actually uses, set from an environment variable; a
   scanner whose own comparison is `<=`, or local time; the flip day itself in UTC and in NZ time.
   Record each overclaim against the text that makes it. Mutate `in_warning_period`,
   `read_date_constant` and the render to find tests that stay green on a broken delta.
3. **Completeness / harvest.** Every surface that names the floor's states (V3): `floor.py`'s
   docstring, `tools/README.md`, `docs/method/GUARDS.md`, the fleet board, skills that read
   `--json`, the template workflows; one home for each date (V4: the README now prints each
   scanner's date as literal prose beside the constant); no contradiction between docstring, README,
   changelog and behaviour (V5). Is every dated warning period in `tools/` carried, including ones
   not spelled `*_UNTIL`/`*_FROM`?
4. **Security & privacy**, mandatory. At design altitude: the board is a security control's
   self-report (two of the four checks guard personal data in a public repo); overstated cover is
   the exposure. At code altitude: `ast.parse` of a file under a path a git config value names, run
   in every child's hook (resource exhaustion on a crafted or huge file; whether anything executes);
   output a child prints from a scanner's text. Check the likely vectors against an open catalogue
   (OWASP ASVS V5 input handling, V7 logging accuracy; CWE-1188/CWE-693 for a control whose state
   is misreported). `/security-review` reads a session's pending diff, not this delta: reproduce
   `6ff96d9f` in a scratch clone to aim it at `tools/floor.py`, or discharge it by grounds and read
   by hand. Never run it with this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **C1.** For each of the four scanners, the value `read_date_constant` returns equals the date the
  scanner's own gate compares against at run time, on every plane the floor runs it.
- **C2.** The floor's "today" and each scanner's "today" are the same UTC date in every run, so
  there is no window, on the flip day, where the board and the exit code disagree.
- **C3.** No render path, in text, `--list` or `--json`, shows `enforced` or the green tick for a
  dated check whose constant could not be read.
- **C4.** A dated check that exits non-zero for any reason still fails the floor, in every state
  ordering (`advisory`, `warn-only`, `warns-until`).
- **C5.** Every consumer that splits or parses `--list` or `--json` still reads the new state
  correctly.
- **C6.** The tripwire test reds on a new dated warning period added to any scanner without a
  `warn_until`, whatever the constant is called.

## Re-run obligation

Re-run, do not read. The worker ran each line below once, 2026-11-29 UTC, at `78bf586e`, from the
worktree root unless stated, under `nice`, one process at a time (Python 3.14.6). Read exit codes
explicitly. Check `uptime` first: the machine's load average ran between 70 and 230 while these ran,
and `test_floor` is slow under load.

```
nice -n 10 python3 tools/floor.py --selftest
```
Observed: exit 0, `floor selftest: ok (22 scanners, 0 failure(s))`.

```
for p in hook ci msg; do nice -n 10 python3 tools/floor.py --list --plane $p --root .; done
```
Observed for the four: hook `attribscan` and `pdlistscan` `warns-until` (`[until 2027-02-08]`,
`[until 2027-03-08]`); ci the same two `warns-until`, `namescan` and `quotescan` `warn-only`; msg
`namescan` and `quotescan` `warns-until` (`[until 2027-05-03]`, `[until 2027-05-31]`).

```
cd tools && nice -n 10 python3 -m unittest test_floor.FourthRenderStateTest
cd tools && nice -n 10 python3 -m unittest test_floor
```
Observed: `FourthRenderStateTest` `Ran 14 tests`, `OK`; the whole module `Ran 294 tests`, `OK`,
exit 0, in about 1,164 s under that load (the module run was one already in flight from this
worktree, by a sibling worker of the same brief-writer session; this worker waited for it rather
than start a second copy, and read its result file).

**The live proof.** Run the floor's text render once on the hook plane against a scratch child that
has the hook wired (or this worktree), read-only, and record the four lines' marks and state words.
Then, in a scratch copy of `tools/`, move one scanner's constant one day either side of today and
record what the board and the scanner's exit code each say. The worker did not run these.

## House rules for this run

- **Live systems:** read-only reads only; no live writes. No push, no write to GitHub, no network
  service changed. Never edit a real scanner's date: probes use scratch copies.
- **Never print a secret** or any personal data. Children are read-only and reported by count only,
  never by name or path. Probes use scratch copies and synthetic fixtures under your scratchpad,
  deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file. Other
  sessions may be live on this machine: touch nothing outside your worktree and scratchpad.
- One heavy process at a time, foreground, with a long timeout, under `nice -n 10`. Never run an
  installed tool by bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write to a commit subject before phase 2
  names the sibling by file and count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, private repo name, host or path.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every prior
verdict in `docs/reviews/`, every item under `docs/roadmap/160-doctrine-review-owed/` beyond its
title (this pass's pointer `1920` included), every commit's message body, the census record the
defect came from (`docs/method/census/2026-11-23-1836-validators-personal-data-roadmap-summary.md`)
beyond its defect 1, and this intent record beyond its first line, because its Progress notes and
`review:` answers carry the author's conclusions:

- `docs/roadmap/115-guardrail-architecture-mike-commissioned/550-census-slice-8-validator-defects.md`

This brief's sibling is held outside the tree, by the orchestrator, at
`~/.claude/fable-held/atelier--2026-11-29-1953-floor-warns-until-state-cold.deferred.md` (by count:
11 questions, 3 facts). It is released to you once your act 1 is committed; fold it in below the
verdict at the close. The delta's own docstrings, comments, tests, README and `CHANGELOG.md` entry
carry the author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/550-census-slice-8-validator-defects.md \
  --also-exclude docs/method/census/2026-11-23-1836-validators-personal-data-roadmap-summary.md \
  "warns.until|WARN_UNTIL|warn_until|_FROM\b|warns_only"
```

The held sibling sits outside the tree, so no `--also-exclude` reaches it; do not open that path
before release. `--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, C1–C6 and
the re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier, any orchestrator with its spawn prompt and release message quoted with
absolute paths replaced by named placeholders, what you read, the UTC day), per-lens answers, V1–V7
each answered or discharged with grounds, each assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `FW`:
`FW1`, `FW2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. Record your
method beside them (`REVIEW.md` § *The lifecycle*): what you examined, in what order, for which
check, each with its exact command or file and line and its result, and what you left out and why.
Then STOP: act 1 is committed, unrevised, **before** the sibling is released. Edit no other file.

**Phase 2 (act 2).** Receive the sibling and open the barred records; screen the delta's commit
bodies; append `### Reconcile` beneath your verdict, with per-finding notes against the sibling's
questions and the author's account, any finding formed at reconcile marked as such, and the overall
line restated. Never revise act-1 text. Then fold the sibling in below the reconcile.

A guard's account of itself is doctrine by function, so every finding is the principal's to decide
(rule 3): record all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept
beneath it.
