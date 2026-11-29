# Cold review — the floor bundle: the visibility check as a child-filled slot, the estate-root bullet and its write-up duty, a verbatim copy that moves rather than deletes (`160/1590`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1590-rule-4-cold-pass-queued-floor-bundle-visibility-slot-estate-root.md`

**Pass type:** a rule-4 doctrine cold pass per `docs/method/REVIEW.md`. Two of the floor region's
nine bullets change, and the floor is copied verbatim into every child's `CLAUDE.md`; the change
also moves the copy check in `tools/pins.py` (a guard, doctrine by function, rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Size of this pass:** medium: two commits, about 130 changed lines across 9 files, two thirds
doctrine prose, the rest a placeholder table and 30 lines of tests.

## Spawn provenance

- **Author of the work under review:** queue run `78ca9153` (Opus 5.5, principal-opened,
  2026-11-16 UTC) and the worker it dispatched, which wrote both commits. The author queued this
  pass and neither briefs nor takes it.
- **Who wrote this brief:** a `claude-opus-5-5` subagent worker of headless brief-writer session
  `8a554ca5`, started 2026-11-29 UTC by the principal's review drain. Neither wrote any of this
  delta; the worker ran no review and used no Fable model. **Off-tier for review, disclosed:** it
  forms no finding and writes no severity; everything evaluative it formed is in the held sibling.
- **Barred from running this pass:** `8a554ca5` and its workers (whoever writes a brief does not
  run it); `78ca9153` and everything it started.
- **Contact, disclosed (rule 4):** the worker's only instructions came from its orchestrator: the
  item numbers, the paths of the house-form briefs, the rules of the brief-writing round, and one
  correction to how this provenance names the worker. None carried a framing of the work. No
  contact with the author session.
- **Approval on the item:** the principal, 2026-11-17 UTC, his pick verbatim *"API credit if
  parity"*, so a pass that cannot reach laptop parity on that lane waits for his weekly drain;
  this brief is written for that drain.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An orchestrator may hold the context partition and commit the records
  off-tier, only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict.
- ⚠️ **Worker's exposure, disclosed:** the queue pointer of `160/1590` whole; the five intent
  records named in *Deferred reading* in part (their opening paragraphs and the lines naming who
  chose each resolution), including the authors' resolution notes; both commits body-free through
  `coldsweep`; the HEAD text of the floor region and `docs/method/AUTONOMY.md` lines 50–54; the
  house-form briefs named by its orchestrator; the queue pointers of `160/1540`, `160/1900` and
  `160/1920` (to set non-goals). It did not open any prior verdict, any commit body or the session
  log. The worker also briefed `160/1540` in this round, which shares the floor region.

## The acceptance test

The floor binds where nothing else of the child is read, so each bullet must be true in every repo
that carries it, the estate root included, and must not ask a session for what its grant does not
allow. The principal's rulings that bind here, as quoted on the surfaces: *"Floor copy verbatim"*
(2026-09-19, quoted in `PROPAGATION.md` and the intent records); the floor-copy check is
report-only until 2026-12-09 and blocking from then (his words of 2026-11-09, quoted in
`tools/README.md` under `pins.py`). Every resolution in this delta is marked on its surfaces as
**the house's choice, not the principal's**: test each against those rulings, and treat any that
amounts to an exception to a floor bullet as a finding (only he grants one).

## What the work is

- **`c6b1432e`** — `propagation: the floor bundle — visibility slot, estate root bullet, copy
  moves not deletes (320/370)`. `docs/method/PROPAGATION.md`, `docs/build/templates/CLAUDE.md`,
  `skills/create-repo/SKILL.md`, `tools/pins.py`, `tools/test_pins.py`, `tools/test_templates.py`,
  `tools/blockscan.py`, `tools/README.md`, `CHANGELOG.md`.
- **`50c04052`** — `propagation: the floor's visibility check goes on its own line (320/870)`.
  `docs/method/PROPAGATION.md`, `docs/build/templates/CLAUDE.md`, `tools/test_pins.py`.

Confirm the tree holds both before any reading (each must print `0`):

```
git merge-base --is-ancestor c6b1432e HEAD; echo $?
git merge-base --is-ancestor 50c04052 HEAD; echo $?
```

Read each body-free:

```
python3 tools/coldsweep.py --root . --commit c6b1432e
python3 tools/coldsweep.py --root . --commit 50c04052
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). With no `--path`, `coldsweep` leaves out the board files these commits also touched (the
intent records and this pointer), which is what you want.

**What has moved on these paths since, read off the tree at `78bf586e`.**
`git log --format='%h %ad %s' --date=iso 50c04052..HEAD -- docs/method/PROPAGATION.md
docs/build/templates/CLAUDE.md skills/repo/create.md tools/pins.py tools/test_pins.py
tools/test_templates.py tools/blockscan.py` named 13 commits. Read each body-free, only as far as it
bears on this delta at HEAD. Two you must know: `skills/create-repo/SKILL.md` no longer exists (the
`/atelier:` rename, `0c67dc0f`, moved it to `skills/repo/create.md`; judge the moved copy), and
`23af6cd4` (`020/110`, pass `160/1900`) changed how `stampscan` reads a child's copy at its pin,
which bears on whether the slot fills are read back correctly by both checkers.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (atelier's
`CLAUDE.md` step 4); the log is on rule 2's barred list.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- `<visibility check>` "is the check that answers the question in that repo": `gh repo view
  <owner>/<name> --json visibility` with a GitHub remote; with none, `git remote` printing nothing
  ("nothing of it is published"), "so the copy never names a check that cannot run there".
- "A child re-fills either slot in place when its fact changes … the floor-copy check reads each
  fill out of the copy, so a re-fill is not drift."
- `pins.py` "still fills the retired token for a child pinned before today"; the test
  `test_the_four_placeholders_are_the_only_angle_tokens_in_the_real_floor_region` guards against a
  fifth placeholder.
- With "Verify: <visibility check>." on its own line, "a fact that runs long wraps inside its slot
  and both slots still fill".
- The estate-resources bullet "states where the facts live rather than telling a repo to reference
  another, so the root reads it true of itself".
- The write-up duty: every other repo "writes a fact of this kind it learns (an invoice, a mail, a
  provider's page, the principal's word; never a secret's value) up to the root with its source and
  date; where the root cannot be reached, it holds the fact in its own record marked owed to the
  root".
- "Taking the verbatim copy moves a child's own text, never deletes it … anything that would be
  dropped instead is shown to the principal first, as for a record store."
- The structural rule's count, **nine** bullets, is unchanged; `blockscan`'s docstring names the
  renamed bullet among the three it does not map.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

Every surface that states either visibility slot, the visibility check, the estate-resources rule
or the move-not-delete rule, at HEAD: the floor region and § *The standard child doctrine block*,
the paragraph on the estate root under it, the template, `skills/repo/create.md`, `tools/pins.py`
and its README section, `docs/method/AUTONOMY.md`'s visibility rule (lines 50–54 at `78bf586e`
still print `gh repo view <owner/repo> --json visibility`), and the children's stamped copies as far
as you can read them read-only (report by count only, never by name or path).

**Non-goals:** the floor's *Source & drift* bullet (pass `160/1540`); `stampscan`'s pin-aware read
and its CI wiring (pass `160/1900`) and `tools/floor.py`'s render states (pass `160/1920`), except
as each bears on this delta at HEAD. The estate root's own content is out of scope and out of
reach: it is a private repo, and nothing about it is quoted in a public record.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Is a child-filled slot the right answer for a fact the verbatim floor carries, or does it move a
   per-repo fact out of the copy check's sight? Is `git remote` printing nothing a check of
   visibility, or of one configuration? Is the write-up duty a duty within the agent's existing
   grant, or a write to another repo that the grant does not cover (`docs/method/AUTONOMY.md`)? Is
   "move, never delete" a narrowing of the verbatim ruling or an exception to it?
2. **Correctness & quality.** Re-drive the claims above against `tools/pins.py` and `stampscan`
   with scratch fixtures: fills that wrap, fills that contain the literal text of the next line,
   fills left unfilled, a child at a pin before 2026-11-16, a fill that is not a check at all.
   Record each overclaim against the text that makes it, including claims the tests do not pin.
   Mutate a scratch copy of `pins.py` to find tests that stay green on a broken fill.
3. **Completeness / harvest.** Every surface that states the visibility verification (V3: the
   AUTONOMY line above is one; find the rest); one home for the list of placeholders (V4: the
   template comment, `PROPAGATION.md`, `skills/repo/create.md`, `pins.py`, `test_pins.py` and
   `test_templates.py` each carry one); no contradiction between the floor bullet and the paragraph
   on the estate root (V5).
4. **Security & privacy**, mandatory. At design altitude: the visibility check is the guard before
   publication (a push to a public repo is publication); a slot whose fill the copy check accepts
   whatever it says is a guard whose text no tool verifies. The write-up duty tells every child
   session to copy facts, including "the principal's word", into another repository: weigh
   over-collection and purpose limitation (OWASP ASVS V8 data protection, or the Top 10's A01/A04
   framing) and what stops a secret's value travelling with "its source". At code altitude: how
   `pins.py` matches a fill (regex built from canonical lines) and whether a crafted fill can make
   a drifted copy read `identical`. `/security-review` reads a session's pending diff, not this
   delta: reproduce the two commits' diffs in a scratch clone to aim it at `tools/pins.py`, or
   discharge it by grounds and read by hand. A clean pass over markdown is definitionally empty;
   weigh it as nothing. Never run it with this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **B1.** Every repo that carries the floor has a true fill for `<visibility check>`: one of the
  two named forms, or another check that can run there and answers the question.
- **B2.** `git remote` printing nothing means nothing of the repo is published.
- **B3.** `pins.py` reads any fill of either slot back out of a child's copy, wrapped or not, and
  never reads a changed literal line as a fill.
- **B4.** A child pinned before 2026-11-16 still compares `identical` at its own pin through the
  retired `<owner/repo>` token.
- **B5.** No surface at HEAD outside the delta still prescribes the fixed `gh repo view
  <owner/repo>` command as the floor's check.
- **B6.** The write-up duty sits inside the agent's grant in every child, the root's write included.
- **B7.** The floor bullets read true in the estate root itself (as far as the floor's text, not
  the root's content, can show it).

## Re-run obligation

Re-run, do not read. The worker ran each line below once, 2026-11-29 UTC, at `78bf586e`, from the
worktree root unless stated, under `nice`, one process at a time (Python 3.14.6). Read exit codes
explicitly. Check `uptime` first: the machine's load average was above 40 when these ran, and
`test_pins` and `test_blockscan` are slow under load.

```
cd tools && nice -n 10 python3 -m unittest test_pins
```
Observed: `Ran 43 tests`, `OK` (about 111 s; it prints fixture reports to its output, which are
not failures).

```
cd tools && nice -n 10 python3 -m unittest test_templates
```
Observed: `Ran 58 tests`, `OK`.

```
cd tools && nice -n 10 python3 -m unittest test_blockscan
```
Observed: `Ran 58 tests`, `OK` (about 81 s).

```
nice -n 10 python3 tools/stampscan.py --root . docs/build/templates/CLAUDE.md
```
Observed: exit 0, `[identical] matches canonical region 'floor' (110 lines)`.

**The live claim, re-derive read-only.** Run `nice -n 10 python3 tools/pins.py --floor` once from
your worktree (offline; it reads the children's checkouts and writes nothing) and record its exit
code and the count of each verdict word only, never a repo name or path. The worker ran it once;
its counts are held in the sibling. Count, by kind only, what the children's copies fill
`<visibility check>` with.

## House rules for this run

- **Live systems:** read-only reads only; no live writes. No push, no write to GitHub, no network
  service changed. `gh repo view`, if you run it to test a fill, is a read; run it only against
  this repo.
- **Never print a secret** or any personal data. Children and the estate root are read-only and
  reported by count only, never by name, path or content. Probes use scratch copies and synthetic
  fixtures under your scratchpad, deleted when you finish.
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
title (this pass's pointer `1590` included), every commit's message body, and these intent records
beyond their first line, because their resolution notes carry the author's conclusions:

- `docs/roadmap/320-child-filed-findings-via-pointing-up/370-a-declared-placeholder-in-the-floor-has-no-admissible-fill-for-a-repo-with-no-remote.md`
- `docs/roadmap/320-child-filed-findings-via-pointing-up/620-a-childs-own-visibility-fact-sits-inside-the-verbatim-floor.md`
- `docs/roadmap/320-child-filed-findings-via-pointing-up/410-the-estate-root-cannot-write-the-canonical-floors-estate-resources-bullet.md`
- `docs/roadmap/320-child-filed-findings-via-pointing-up/650-an-estate-fact-learned-in-a-child-has-no-rule-to-travel-up.md`
- `docs/roadmap/320-child-filed-findings-via-pointing-up/870-hand-up-a-wrapped-visibility-bullet-fails-the-floor-copy-check.md`

This brief's sibling is held outside the tree, by the orchestrator, at
`~/.claude/fable-held/atelier--2026-11-29-1940-floor-bundle-visibility-slot-estate-root-cold.deferred.md`
(by count: 12 questions, 4 facts). It is released to you once your act 1 is committed; fold it in
below the verdict at the close. The delta's own prose, comments, tests and `CHANGELOG.md` entry
carry the author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/370-a-declared-placeholder-in-the-floor-has-no-admissible-fill-for-a-repo-with-no-remote.md \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/620-a-childs-own-visibility-fact-sits-inside-the-verbatim-floor.md \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/410-the-estate-root-cannot-write-the-canonical-floors-estate-resources-bullet.md \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/650-an-estate-fact-learned-in-a-child-has-no-rule-to-travel-up.md \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/870-hand-up-a-wrapped-visibility-bullet-fails-the-floor-copy-check.md \
  "visibility check|owner/repo|estate.root|owed to the root|gh repo view"
```

The held sibling sits outside the tree, so no `--also-exclude` reaches it; do not open that path
before release. `--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, B1–B7 and
the re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier, any orchestrator with its spawn prompt and release message quoted with
absolute paths replaced by named placeholders, what you read, the UTC day), per-lens answers, V1–V7
each answered or discharged with grounds, each assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `FB`:
`FB1`, `FB2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. Record your
method beside them (`REVIEW.md` § *The lifecycle*): what you examined, in what order, for which
check, each with its exact command or file and line and its result, and what you left out and why.
Then STOP: act 1 is committed, unrevised, **before** the sibling is released. Edit no other file.

**Phase 2 (act 2).** Receive the sibling and open the barred records; screen the delta's commit
bodies; append `### Reconcile` beneath your verdict, with per-finding notes against the sibling's
questions and the author's account, any finding formed at reconcile marked as such, and the overall
line restated. Never revise act-1 text. Then fold the sibling in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.
