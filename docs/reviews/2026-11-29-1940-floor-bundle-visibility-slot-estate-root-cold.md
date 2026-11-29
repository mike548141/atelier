# Cold review — the floor bundle: the visibility check as a child-filled slot, the estate-root bullet and its write-up duty, a verbatim copy that moves rather than deletes (`160/1590`)

**Status: ACT 1 WRITTEN 2026-11-29 UTC — FAIL, 2 MAJOR, 4 MODERATE, 5 minor, 2 note; the
reconcile (act 2) has NOT run. Findings await the principal; nothing applied.**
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

---

## Verdict — act 1 (phase 1), written 2026-11-29 UTC

**Overall: FAIL — 2 MAJOR, 4 MODERATE, 5 minor, 2 note (13 findings, `FB1`–`FB13`).**
By part: the visibility slot **passes with findings**; the move-not-delete rule **passes with
findings**; the estate-resources bullet **fails** the brief's acceptance test on both limbs (it
asks a session for a write the recorded grant does not give, and one clause is not true as
written). Every finding goes to the principal to decide (rule 3); nothing was applied.

### Provenance

- **Reviewer:** a fresh session started for this pass alone. **Model as found:** Fable
  (`claude-fable-5-2`, read from the session's own environment statement). **Review tier:** Fable,
  checked at selection.
- **Spawned by** the per-pass orchestrator, headless session `75afd413` (Opus 5.5, off-tier),
  which holds the context partition, forms no finding and writes no severity; it was started by
  drain session `90038f6a`. Neither is in the brief's barred set (`8a554ca5` and its workers;
  `78ca9153` and everything it started). **Approval:** the spawn prompt states that this drain is
  approved by the principal and that the words are in the drain's private record; this reviewer
  did not see them.
- **Worktree:** the review worktree the orchestrator handed over (`<WORKTREE>`), on `7f3e8065`.
  Read-only to this reviewer except this file.
- **Contact:** the spawn prompt below, and nothing else, before this act was written. No contact
  with the author session, the brief-writer or its worker. No release or resume message yet.
- **The spawn prompt, quoted.** Words unchanged; line breaks added to fit this file's width; each
  absolute path replaced by a named placeholder (`<WORKTREE>`, `<BRIEF>`, `<REVIEW_LOG>`) and the
  one home-directory path replaced by `<USER_CONFIG_DIR>`. This was done as rule 4 asks for a
  public repo.

> You are the cold reviewer for one rule-4 doctrine review pass in the public repo `atelier`.
>
> WHO YOU ARE
> - Item: `atelier:160/1590` (the floor bundle: the visibility check as a child-filled slot, the
>   estate-root bullet and its write-up duty, a verbatim copy that moves rather than deletes).
> - Worktree: `<WORKTREE>`. Use absolute paths and `git -C "<WORKTREE>"` everywhere; never `cd`
>   (for commands the brief gives as `cd tools && ...`, use a subshell-free form such as `nice -n
>   10 python3 -m unittest discover -s "<WORKTREE>/tools" -p test_pins.py` or `python3 -m
>   unittest` with `-s`/`--top-level-directory`, or `env -C` style equivalents; pick one that
>   works and record it). Double-quote every path in a shell command; a path may hold a space.
> - Brief: `<BRIEF>`. Read it in full first and follow it, with `docs/method/REVIEW.md` for the
>   verdict shape.
> - One change to the brief's Process: at the end of phase 2 you do NOT fold the sibling in
>   yourself; the orchestrator folds it (and your review log) below your verdict after you report
>   ACT 2 SAVED. Act 2 ends with your `### Reconcile` section and restated overall line.
>
> START-UP READING
> - Skip the repo's session-log step (CLAUDE.md read-order step 4) whatever the read order says:
>   `docs/sessions/` and `docs/SESSIONS.md` are on the barred list (REVIEW.md rule 2), as the
>   brief also says.
>
> PROVENANCE (put this in your verdict's provenance)
> - Review tier: Fable, checked at selection.
> - Spawned by the per-pass orchestrator, headless session 75afd413 (Opus 5.5, off-tier), which
>   holds the context partition, forms no finding and writes no severity. That orchestrator was
>   started by drain session 90038f6a. Drain session 90038f6a wrote no brief, started no
>   brief-writer and built no subject under review; it ranked and sealed the queue and starts the
>   passes. The brief was written by headless brief-writer 8a554ca5's worker (per the brief).
> - Barred-set choice: you were not started or instructed by any barred session — the brief bars
>   8a554ca5 and its workers, and 78ca9153 and everything it started. Neither 90038f6a nor
>   75afd413 is in that set.
> - Approval: approved by the principal for this drain (the words are in the drain's private
>   record); that order is the approval of Fable this pass waits for.
> - Quote this spawn prompt, the release message and any resume message in your verdict's
>   provenance (verbatim, or as text in the verdict), with each absolute path replaced by a named
>   placeholder: `<WORKTREE>` for the worktree, `<BRIEF>` for the brief if you like,
>   `<REVIEW_LOG>` for the review log, `<HELD_COPY>` for the held sibling; and say in the verdict
>   that this was done. Also strip any home-directory path. This lets a reader check the
>   orchestrator formed no finding.
>
> THE MODEL YOU RUN AS
> - State in your verdict's provenance the model you find yourself running as. If it is not Fable,
>   stop at once, review nothing, write nothing, and reply to me saying so.
>
> THE PARTITION
> - The held sibling (`<brief basename>.deferred.md`) was removed from the tree on purpose. Never
>   look for it in git history, other checkouts, other worktrees, scratchpads,
>   `<USER_CONFIG_DIR>/` or temp directories. It will be released to you by message after act 1 is
>   committed.
>
> THE REVIEW LOG
> - Keep a running log at `<REVIEW_LOG>` (outside the repo; create its parent directory if
>   needed). A review earns trust only if its method can be checked: record each check and its
>   result, with the exact command or file and line; each candidate finding with its evidence and
>   the criterion that decides it; each point checked and not raised. Enough for a third party to
>   re-run the method and reach the same verdict. No secrets or live captures in it, and keep the
>   wording to checks and evidence. Write to it as you go so it survives an interruption. If you
>   are ever revived, read your own log first.
> - Private while running: until act 2 is saved, no other session reads, edits or comments on it.
>   At the fold the orchestrator appends it verbatim to the review under *Review log (reviewer,
>   verbatim; private while the pass ran, opened at the fold)* and deletes the file — so write it
>   knowing it becomes public in this public repo: no home path, no private repo name, no child
>   repo name or path, no host, no email.
>
> WHAT YOU MAY WRITE
> - The review log, and otherwise only the brief file: act 1 below a `---` divider, an updated
>   Status line, the file's own column width (≤ 100), absolute ISO dates from `date -u`. Scratch
>   fixtures go in your own scratchpad and are deleted when you finish. Touch nothing else in the
>   worktree.
>
> LIVE SYSTEMS
> - Read-only reads only, as the review needs them. A verb of unsure effect counts as a write. No
>   live write of any kind: a check that needs one is NOT RUN, with the reason. Allowlist fields
>   before printing (provider reads can carry credentials). Leave no captures in scratch. `gh repo
>   view` only against this repo, as the brief says. Children are read-only and reported by count
>   only.
>
> LOAD
> - Several review passes run at once on this machine. Check `uptime` first. Run any test suite
>   under `nice -n 10`, one suite at a time, single process (no parallel runners), foreground with
>   a long timeout; prefer the targeted tests a finding needs over the whole suite. Never run an
>   installed tool by bare name from PATH: use `python3 tools/<x>.py` from the worktree.
>
> WHAT YOU MUST NOT DO
> - Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live
>   system; edit any file other than the brief and your log.
>
> PUBLIC REPO
> - Refer to orchestrators by session id only. Never a private repo's name or path, a child repo's
>   name or path, a host, an email address, an estate fact, or a home path.
>
> HOW TO FINISH
> - Act 1: write your verdict into the brief per its Process, then reply to me with: the verdict
>   line, the tally (counts by severity), the brief path, and the words "ACT 1 SAVED". Then wait;
>   I will commit act 1 and message you the release.
> - If I message you that a commit gate blocked your text, fix only your own text and reply again.
> - Act 2 (after my release message): read the one released file, open the barred records, screen
>   commit bodies, append `### Reconcile` per the brief, never revising act-1 text; reply with the
>   restated overall line and "ACT 2 SAVED".

- **What was read before the findings were written:** the brief; `docs/method/REVIEW.md`; both
  commits body-free through `coldsweep`; the HEAD surfaces listed under *Method*; this repo's
  `CLAUDE.md` (handed by the harness) and five recent commit subjects in the harness's start-up
  snapshot (claims and briefs of other passes; none reads as an account of this delta).
- **Not opened:** `docs/sessions/`, `docs/SESSIONS.md`, `docs/ROADMAP-DONE.md`, any prior verdict,
  any item under `docs/roadmap/160-doctrine-review-owed/`, the five named intent records, any
  commit body, the held sibling. The session-log step of the read order was skipped.
- **Disclosed:** the brief's sweep printed roadmap file names. Two titles bear on this delta and
  are not on the barred list (one in section `320`, about the estate-resources bullet covering
  facts and not access or write-back; one in section `115`, about a repo declaring its visibility
  twice with nothing comparing). Neither file was opened; both wait for phase 2. One line of a
  census file was printed by a grep and carried no evaluation. The scratchpad the harness gave
  this reviewer is the orchestrator's; two files in it that this reviewer did not write were not
  opened.

### Method

In order. Each step's exact command and result is in the review log, which the orchestrator folds
in below at the close. The probe ids used here (P1–P23, E1–E12, M1–M10) are that log's.

1. `uptime`; `git merge-base --is-ancestor` for both commits (each printed `0`).
2. Both commits read body-free (`coldsweep --commit`).
3. **Before any HEAD surface or tool source:** the reviewer's own load-bearing assumptions written
   down (R1–R13 below).
4. The re-run list, one suite at a time under `nice`.
5. The brief's `coldsweep` sweep; every hit outside the board, the changelog and the census read.
6. `tools/pins.py` in full; the child-side path of `tools/stampscan.py`; the floor-copy tests.
7. The live claim (`pins.py --floor`), counted by verdict word; the children's fills counted by
   kind with a scratch script that prints counters only.
8. Probes of the fill reader: 23 synthetic copies of the real HEAD region through
   `pins.check_copy`, then 12 synthetic child repositories through both checkers end to end.
9. Ten mutations of a scratch copy of `pins.py` against the floor-copy tests.
10. The doctrine surfaces: the block's section of `PROPAGATION.md`, `AUTONOMY.md` in full,
    `CONCURRENCY.md` § *Stay in your lane*, `RECORD.md` (record store; § *The record is public*),
    `skills/repo/create.md`, the fleet prompts, `SECRETS.md`, `TOOLBOX.md`, `ECONOMICS.md`,
    `SECURITY.md`, the template, `tools/README.md`.
11. A probe of what an empty `git remote` shows, and the gh form run against this repo only.
12. Two OWASP catalogues fetched for lens 4 (Top 10:2021 A04; ASVS 4.0.3 V8).

**Left out, and why.** The estate root's content (out of scope and out of reach). Any `gh` call
against a child (the brief allows it against this repo only). The whole test suite (the brief
names three files; the targeted class was enough for the mutations). `quotescan` over the two
commits (its answer is a read of the message bodies' form; deferred to phase 2).
`/security-review` (see V6). The two unbarred board items named above (deferred, to avoid an
anchor).

### The four lenses

**1. Approach & assumptions.** A slot for the check is the right direction for the case that
prompted it: a fixed command that cannot be true in a repo with no remote is worse than a slot.
But the slot was made free text, where a closed choice between two written forms would have
served, and that moves the check's command out of the text the copy check holds (`FB3`). An
empty `git remote` is a fact about one clone's configuration, not about publication (`FB8`). The
write-up duty is, as worded, a write into another repository, which the lane rule the floor
itself points at bars unless the principal says otherwise for a run (`FB1`); its fallback tells a
public repo to hold the fact in its own record (`FB2`). "Moves, never deletes" is neither a
narrowing of the verbatim ruling nor an exception to it: the compared region stays word for word,
and the rule governs only the text the copy displaces.

**2. Correctness & quality.** The mechanical claims hold where the tests look: both forms fill,
a wrapped fill fills, a re-fill is not drift, the retired token still fills at an older pin, the
count is nine, `blockscan` is green. Four claims are stronger than the evidence: "and nowhere
else" (`FB5`), "(nothing of it is published)" and "never names a check that cannot run there"
(`FB8`), and the wrap claim for one shape of honest fill (`FB9`). The two tests the delta added
assert the accepting direction only (`FB10`).

**3. Completeness / harvest.** `AUTONOMY.md` still gives the fixed command as how visibility is
verified (`FB4`). The re-fill rule is stated once and sits on the path of neither act that
triggers it (`FB6`). The move rule is not on the path of the session that re-copies (`FB7`). The
placeholder list is kept by hand in seven places (`FB12`).

**4. Security & privacy.** Design altitude: `FB1`, `FB2` and `FB11` (what the duty exposes and
collects), `FB3` (a guard whose text no reader holds). Code altitude: the fill reader builds each
pattern from the canonical line with every literal part escaped, puts values back through a
function and not a replacement string, and reads at most 8 lines per fill of a file capped at
2 MB, so this reviewer found no injection into the pattern and no runaway match; the one real
vector is what a fill may carry (`FB3`). Catalogues: A04's "tests for use cases and misuse
cases" is the line `FB10` fails; ASVS 8.3.4 (sensitive data identified, with a policy for it) is
the line `FB11` leans on.

### The standing checklist

- **V1 — no claim stronger than its evidence:** four found (`FB5`, `FB8` twice, `FB9`), and one
  tool verdict word (`FB3`: "identical" for a copy that carries more than the floor).
- **V2 — re-run:** every line of the brief's list re-run; all reproduce (ledger below).
- **V3 — mirrors swept:** not all (`FB4`, `FB6`, `FB7`).
- **V4 — one fact, one home:** the fill reader has one home (`stampscan` calls
  `pins.fill_placeholders`); the placeholder list has seven (`FB12`).
- **V5 — no contradiction; cross-references reach their rule:** contradictions at `FB1`, `FB2`,
  `FB4`, `FB5`. Cross-references checked for the rule reached: "as for a record store" reaches
  the show-first rule (`RECORD.md` lines 446–463); `RECORD.md` § *The record is public* exists
  and holds the by-type rule (527–572); `create.md`'s pointer reaches § *The standard child
  doctrine block*. The floor bullet and the estate-root paragraph agree with each other.
- **V6 — security & privacy:** run as lens 4. `/security-review` **not run, by grounds:** it
  reads a session's pending diff; this is a landed delta, the only pending change in this worktree
  is this brief, and a spawned reviewer cannot aim it at a scratch clone. The delta's code change
  is a three-line constant split, read by hand with the function it feeds.
- **V7 — spawn provenance:** in the brief, and repeated above.

### The assumptions, each damaged or confirmed

The reviewer's own, named first. R4: the gh form fails loudly without credentials (exit 4), which
is the good half, and cannot run there, which is the other. R5: confirmed for literal text
(P11–P13, P17, P18) and damaged for what a fill may carry (P15, P16). R9: "Every other repo"
excludes the root, so the bullet's duties fall on the others. R13: a child takes the slot at its
bump, and until then compares at its own pin.

| # | Assumption | Result | Probe |
|---|---|---|---|
| R1 | Some reader still constrains what a check fill may say | **damaged** | P8–P10, E7; `FB3` |
| R2 | The two named fills cover every repo carrying the floor | **damaged** | `FB8` (c) |
| R3 | An empty `git remote` shows nothing is published | **damaged** | `FB8` (a) |
| R4 | The gh form runs wherever the floor is read; a failure is no answer | half | `FB8` (b) |
| R5 | A fill is read back, wrapped or not; no changed literal passes as one | split | `FB3` |
| R6 | The retired token keeps an older pin `identical` | confirmed | E3; 16 live |
| R7 | Sessions may write to the root; the fallback suits any repo | **damaged** | `FB1`, `FB2` |
| R8 | "and nowhere else" is true | **damaged** | `FB5` |
| R9 | The bullet reads true inside the root | confirmed, as far as text shows | B7 |
| R10 | The move rule changes nothing the check accepts; its pointer is real | confirmed | V5 |
| R11 | Every mirror was swept | **damaged** | `FB4`, `FB6`, `FB7` |
| R12 | `create` fills truthfully and something re-fills at the remote | **damaged** | `FB6` |
| R13 | The transition is safe | confirmed | E3, E4 |

The brief's:

- **B1** (every repo has a true fill): **damaged** in principle (a remote not on GitHub fits
  neither named form); **confirmed** live for the children found: 24 of 24 compared copies name a
  GitHub remote the checkout has.
- **B2** (empty `git remote` means nothing published): **damaged** by probe (`FB8`).
- **B3** (`pins.py` reads any fill back and never reads a changed literal as a fill): the
  literal half **confirmed**; **damaged** on what rides inside a fill (`FB3`) and on an honest
  two-sentence fill (`FB9`).
- **B4** (a pin before the delta still compares `identical`): **confirmed** (E3; 16 live).
- **B5** (no surface still prescribes the fixed command): **damaged** (`FB4`).
- **B6** (the write-up duty sits inside the grant): **damaged** (`FB1`).
- **B7** (the bullets read true in the root): **confirmed** as far as the floor's text can show.

### Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `c6b1432e` | yes (`coldsweep --commit`, 9 files, no body) | `FB1`–`FB8`, `FB10`–`FB13` |
| `50c04052` | yes (`coldsweep --commit`, 3 files, no body) | `FB9`, `FB10` |

Later commits on these paths were read only as far as they bear on the delta at HEAD (a diff of
the floor region from `50c04052` to HEAD, which prints no message): nothing since has touched the
two bullets.

### Findings

Each carries the class this reviewer would name for the decision (*When a finding is fixed before
use*): an **issue** where the failure is shown by a probe here, otherwise a **risk**, with its
kind.

**FB1 — MAJOR. The write-up duty tells every session to write into another repository; the lane
rule the floor points at bars that, and the house chose it, not the principal.**
The floor now says every other repo "writes a fact of this kind it learns … up to the root with
its source and date" (`PROPAGATION.md` lines 233–237). The same floor's Session-rhythm bullet
says "stay in the lane you were given (`CONCURRENCY.md`)" (lines 199–200). That section records,
as a ruling of his dated 2026-08-09, "Work lands in the repo it changes", made "in a session
working that repo, not delivered sideways … unless the principal rules otherwise for a specific
run" (`CONCURRENCY.md` lines 791–798). What it leaves open is a queue into the target's own
roadmap: "Queue, never deliver" (800–806), and the fallback into the root's board is described
as one that "adds no permission to write into a repo" (815–816). The duty is not worded as a
queue, and its surfaces mark it "the house's choice" (`PROPAGATION.md` line 325). It also has no
route:
where in the root, by branch or on its mainline, with a live root session or without. The house
has its own evidence of what an unrouted write into another repo does: the four harms that led to
the hand-up route (`PROPAGATION.md` lines 748–800), which is why the pointing-up bullet inlines
its route. And the delta's own paragraph says the writer "never reads the root's own onramp"
(line 322).
*Criterion:* the brief's acceptance test (a bullet must not ask for what the grant does not
allow) and V5. *Class:* risk, of the kind that grows with use (the text is in 8 children's
floors today and reaches the rest at each bump). No instance of a child writing into the root
was looked for (the root is out of reach).
*Counsel:* either word the duty as the lane already allows (queue the fact, with its source and
date, as an item in the root's board, by the hand-up route's four rules), or put the wider duty
to him in those terms.

**FB2 — MAJOR. The fallback tells a repo to hold the estate fact in its own record, and three of
the eight children that carry it say they are public.**
"Where the root cannot be reached, it holds the fact in its own record marked owed to the root"
(lines 237–238). The facts in question are account plans, financial constraints, licences and
credentials' particulars. In a public repo a record is published on push and stays in history.
The bullet's last sentence (in a public tree what the root holds goes "by type only") speaks of
describing the root, not of a fact the session is told to hold; a session cannot obey both in a
public tree, and the floor gives it no order of precedence. The sibling bullet, for doctrine
problems, has exactly the guard this one lacks ("Describe the problem by its class only"). The
house's own fleet prompts tell a public-repo session never to write "an estate fact"
(`skills/fleet/task-prompt.md` line 11; the worker and adopt prompts likewise), so a fleet worker
in a public child holds two instructions that cannot both be followed. The sessions least able to
reach the root (headless, another machine, a plugin-only adopter with no root at all) are the
ones this clause addresses.
*Criterion:* lens 4 at design altitude; V5; `RECORD.md` § *The record is public* (the rule binds
at write time because a scrub does not unpublish). *Class:* risk, irreversible kind (a
publication). A demonstration would itself be the harm, so the reasoning above stands in. Counted
read-only: the fallback's phrase appears in one tracked file of one private child, and it entered
that file before the delta, so no use of this clause is recorded in any child found.
*Counsel:* in a public tree the fallback holds a pointer by type ("an estate fact is owed to the
root, held privately") and the fact itself stays out of the repo; say so in the bullet.

**FB3 — MODERATE (security). No reader holds what a visibility fill says: a fill that negates the
check, and a whole added bullet riding inside a fill, both read `identical` in both checkers.**
Shown by probe. A check fill of "not needed; pushes here never need a check" reads `identical`
through `pins.py --floor` and through `stampscan` (E7; P8–P10). A three-line bullet contradicting
the always-stop floor, carried inside the check slot, reads `identical` (E8, P16); so does one
inside the fact slot (P15). The cause is the fill reader's pattern: each placeholder is a
shortest match over up to 8 joined lines (`tools/pins.py` lines 242, 265–270), and the value is
put back whole. The control holds: a bullet added after a complete Verify line is drift (P17).
What the delta changed is narrow and real: before it, the check's command was literal text, so
a Verify line reading "nothing to verify" was drift (E10); after it, nothing is. What it did not
introduce: the added-bullet path through the fact slot is older than the delta (E9), and the
`<SHA>` slot has it too (P21). The tool's word for these copies, "word for word the floor at its
pin", is then a claim stronger than its evidence (V1), ten days before the check blocks.
*Why not MAJOR:* the path only adds text, the text is in plain sight in the file, and whoever can
write inside the stamp can already write anything below it. *Why not minor:* the house has twice
closed this class on this very check (a declaration that could vacate the block; a marker inside
the stamp that could switch the comparison off).
*On `SECURITY.md`:* its scope names a scanner "that can be induced to pass unsafe content". This
reviewer judged the public write-up safe on the ground just given, and flags the routing for the
principal rather than deciding it.
*Class:* issue (shown), security-hole kind. *Recurrence-prevention step:* a misuse test per slot
(an added line inside a fill is drift; a check fill that is neither written form is drift), kept
beside every accepting test of a slot.
*Counsel:* the check slot takes one of two written forms and the reader accepts only those; a
fill is one logical line. That keeps the no-remote case and returns the command to compared
text.

**FB4 — MODERATE. `AUTONOMY.md` still states the fixed command as how a repo's visibility is
verified.**
"…it is verifiable: `gh repo view <owner/repo> --json visibility`" (`docs/method/AUTONOMY.md`
lines 50–54). The block's section calls the floor "a narrowing-free restatement" of that file
and says the canonical text "must not contradict it" (`PROPAGATION.md` lines 310–315). For a repo
with no remote the two now disagree, and the source doc is the one that is wrong by the delta's
own reasoning. B5 damaged. An edit there is an authority-surface edit by the house's own check
(`tools/quotescan.py`, its docstring), which may be why it was left; that makes it his to word,
not a reason to leave it unrecorded.
*Criterion:* V3, V5. *Class:* risk (a reader of the source doc is told a check that cannot run in
the case the delta exists for).

**FB5 — MODERATE. "and nowhere else" is a statement of fact the tree contradicts.**
The delta turned an instruction ("Reference it for these") into a claim: these things "live in
the operator's private estate-root repo … and nowhere else" (lines 230–233). Against it, in this
tree: "A secret's *value* lives in exactly one place: the encrypted secret store"
(`docs/method/SECRETS.md` line 209), while the bullet lists credentials among what lives in the
repo and nowhere else; and `docs/method/TOOLBOX.md` lines 21–23 put accounts and token scopes in
the operator's person-level context, not the root. A plugin-only adopter may have no estate root
at all, and the bundled variant carries this bullet unchanged (`PROPAGATION.md` lines 393–394).
The same `TOOLBOX.md` passage records, in the principal's words, that sessions and not he kept
saying where such things live: "it is claude session that keep saying a private repo not me"
(lines 28–29). A fresh house-chosen sentence about what lives where is the shape that passage
warns about.
*Criterion:* the brief's acceptance test (true in every repo that carries it); V1; V5. *Class:*
risk. *Counsel:* keep the bullet a rule about where a session looks and what it does not copy; a
census of where estate facts live is the root's to state.

**FB6 — MODERATE. The re-fill rule has one home and sits on the path of neither act that makes a
fill false.**
"A child re-fills either slot in place when its fact changes (published, a remote added,
renamed)" appears once (`PROPAGATION.md` lines 122–124) and nowhere else (grep in the log). The
two acts: (a) `skills/repo/create.md` fills the slot at step 5 (lines 154–157) and creates the
remote at step 7 (lines 244–256), with no step between or after that re-fills; followed in order,
the scaffold commit that step 7 pushes says `git remote` prints nothing. (b) The making-public
list in `AUTONOMY.md` (lines 45–93) has seven sub-rules and none says the stated fact is
re-filled at the flip, so a repo can be public while its floor says PRIVATE, and every checker
reads that copy `identical`. The staleness in (b) is older than the delta; the delta wrote the
rule that answers it and left it off the path. Nothing compares a fill with the checkout either,
though the comparison is small: this reviewer's counting script matched all 24 fills to the
checkouts' remotes in a few lines, offline (a board item in section `115` appears from its title
to hold this; not opened).
*Criterion:* V3; `PROPAGATION.md` § *When a rule keeps breaking* (a rule must be findable from
where the reader stands). *Class:* (a) issue by reading the steps in order; (b) risk, silent
kind.

**FB7 — minor. The move-not-delete rule is not where the re-copy is done.**
It is one sentence inside the fourth narrowing boundary (`PROPAGATION.md` lines 290–296). The
session that performs a re-copy reads `skills/fleet/worker-prompt.md` line 17 ("Re-copy the floor
block verbatim … inside the stamp markers"), `skills/fleet/sweep.md` lines 101–102, or the
tool's own drift message ("Re-copy it from the canonical region", `tools/pins.py` lines 829–830);
none mentions the child's own text. Counted read-only: none of the 8 children that took the new
floor had text of its own inside the block (5 were `identical` at their earlier pin; 3 were
stamped fresh), so the rule has had no case, and no loss is shown.
*Criterion:* V3. *Class:* risk.

**FB8 — minor. Three statements about the checks are stronger than what the checks show.**
(a) "`git remote` printing nothing (nothing of it is published)" (line 119): by probe, a push by
URL with no remote configured, and a remote removed after a push, both leave `git remote` empty
with the commits elsewhere; and the answer differs between two clones of one repository. It is a
check of one clone's configuration. (b) "so the copy never names a check that cannot run there"
(line 120): the gh form cannot run where `gh` is absent or signed out (exit 4 by probe; a loud
failure, which is the good half). (c) Two forms are written and a remote that is not on GitHub
fits neither; the sentence "the check that answers the question in that repo" admits a third, and
`create.md` offers only the two.
*Criterion:* V1. *Class:* (a) issue (shown); (b), (c) risk.

**FB9 — minor. An honest fill of two sentences reads as drift when its first line ends with a
full stop.**
Shown: a fact "PRIVATE (a push is not publication)." continued on the next line, and a check
"`git remote` prints nothing." continued likewise, each read `drift` in both checkers (E11, E12),
because the shortest match ends the fill at the first line. The claim under test was that with
the check on its own line "a fact that runs long wraps inside its slot and both slots still
fill" (`tools/test_pins.py` lines 571–573). The failure is loud and names the line; from
2026-12-09 it would block a compliant child.
*Criterion:* V1; lens 2. *Class:* issue (shown), loud.

**FB10 — minor. The delta's two tests assert `identical` only; no test asserts drift for any copy
in the new form.**
Mutations of a scratch `pins.py` that stayed green on all 20 floor-copy tests: a fill may run to
80 lines (M4); an empty fill fits (M9); the Verify line is dropped from the reference whenever
the child gives no fill for it, so a copy with no Verify line reads `identical` (M10). Each was
confirmed not equivalent by re-running the probes against the mutated copy. The house's own
practice pins a changed rule in both directions (`tools/test_leakscan.py`, as `REVIEW.md` cites
it).
*Criterion:* lens 2 (a wrong test verifies nothing); A04's misuse cases. *Class:* risk, silent
kind (a green suite over a reader that has stopped reading the line).

**FB11 — minor. The duty's one carve-out names a secret's value; a source can be the secret, and
nothing bounds which facts travel.**
"…with its source and date … never a secret's value". A provider page's address can be a signed
link, an invoice link can be a capability, and a mail's source carries another person's name and
address. The trigger is any fact "of this kind it learns", with no test of whether the root
already holds it or needs it, and the writer is told not to have read the root's onramp. This is
lens 4's over-collection question; the root being private bounds the harm.
*Criterion:* lens 4 at design altitude (ASVS 8.3.4: sensitive data identified, with a policy for
how it is dealt with). *Class:* risk.

**FB12 — note. The placeholder list is kept by hand in seven places.**
The template comment, `PROPAGATION.md` lines 86–88, `create.md` (its bullets and its grep line),
`tools/pins.py` (the constant and the docstring), `tools/test_templates.py` (two literals) and
`tools/README.md`. Two are tied to the canonical block by tests and red on drift
(`pins.CURRENT_PLACEHOLDERS`; `test_templates.PLACEHOLDERS`); the prose copies and `create.md`'s
grep are tied to nothing. The delta had to edit each by hand and got them all.

**FB13 — note. "a pin before 2026-11-16" is decided by token, not by date.**
The code keys on which token the floor at the pin carries, which is right. The wording in
`tools/pins.py` (lines 79–81, 190–191), `tools/README.md` and the changelog gives a date; the
delta landed at 12:18 UTC that day, so a pin made earlier on the 16th carries the retired token.

### Re-run ledger

| Line | Brief observed | This run (2026-11-29 UTC, `7f3e8065`, Python 3.14.6) |
|---|---|---|
| `unittest test_pins` | 43, OK | exit 0, `Ran 43 tests in 75.934s`, OK |
| `unittest test_templates` | 58, OK | exit 0, `Ran 58 tests in 0.965s`, OK |
| `unittest test_blockscan` | 58, OK | exit 0, `Ran 58 tests in 56.232s`, OK |
| `stampscan` on the template | exit 0, identical, 110 lines | exit 0, `[identical]`, 110 lines |
| `pins.py --floor` (live) | held in the sibling | exit 2: `identical` 24, `no-reference` 1 |

Run as `python3 -m unittest discover -s <WORKTREE>/tools -p <file>` under `nice -n 10`, because
this reviewer may not `cd`. The exit 2 is one child whose pin has no floor text to compare; it is
no answer for that child, not a drift.
**Fills by kind (counts only):** at their own pins, 16 children carry the retired token and 8 the
new slot on its own line (none the one-line form). All 8 new-slot fills are the gh form on one
line; none is the `git remote` form or anything else. All 25 pinned children have exactly one
remote, so the no-remote fill has no user among the children found today.

### Follow-up checklist

- [ ] `FB1` — the principal decides: the duty as a queue into the root's board by the hand-up
  route, or a wider duty in his words.
- [ ] `FB2` — the principal decides the fallback's wording for a public tree.
- [ ] `FB3` — decide whether the check slot becomes a closed choice; add a misuse test per slot;
  decide the `SECURITY.md` routing.
- [ ] `FB4` — `AUTONOMY.md` lines 50–54 brought into line (an authority surface: his words).
- [ ] `FB5` — "and nowhere else" kept, reworded or dropped.
- [ ] `FB6` — a re-fill step after `create.md` step 7; a re-fill line on the making-public list;
  whether `pins` compares a fill with the checkout.
- [ ] `FB7` — the move rule on the re-copy path (the fleet worker prompt; the drift message).
- [ ] `FB8` — the three sentences worded to what the checks show; a form for a remote not on
  GitHub, or a plain statement that there is none.
- [ ] `FB9` — the reader or the claim.
- [ ] `FB10` — tests in the refusing direction.
- [ ] `FB11` — what a "source" may carry; which facts travel.
- [ ] `FB12`, `FB13` — as the principal sees fit.
- [ ] Phase 2: the sibling, the intent records, the commit bodies, `quotescan` over both commits,
  and the two unbarred board items.
