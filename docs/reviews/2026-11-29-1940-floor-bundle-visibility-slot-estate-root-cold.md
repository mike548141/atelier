# Cold review — the floor bundle: the visibility check as a child-filled slot, the estate-root bullet and its write-up duty, a verbatim copy that moves rather than deletes (`160/1590`)

**Status: ACT 2 WRITTEN 2026-11-29 UTC — FAIL, 1 MAJOR, 4 MODERATE, 6 minor, 2 note after the
reconcile (act 1 read 2 / 4 / 5 / 2). Findings await the principal; nothing applied.
Sibling and review log folded below the verdict 2026-11-29 UTC.**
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

This brief's sibling was held outside the tree, by the orchestrator, at
`~/.claude/fable-held/atelier--2026-11-29-1940-floor-bundle-visibility-slot-estate-root-cold.deferred.md`
(by count: 12 questions, 4 facts). It was released once act 1 was committed, and is now folded
in below the verdict ([§ Deferred sibling](#deferred-sibling-folded-below-the-verdict-orchestrator-2026-11-29)). The delta's own prose, comments, tests and `CHANGELOG.md` entry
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

### Reconcile

Act 2 (phase 2), written 2026-11-29 UTC. Act-1 text above is unrevised; where this section
corrects or re-rates it, it says so here and leaves the original standing.

**Overall, restated: FAIL — 1 MAJOR, 4 MODERATE, 6 minor, 2 note (13 findings; none added).**
Act 1 read 2 / 4 / 5 / 2. Two findings moved down at reconcile: `FB1` from MAJOR to MODERATE and
`FB6` from MODERATE to minor. By part, as before: the visibility slot and the move-not-delete rule
pass with findings; the estate-resources bullet fails the acceptance test, now on `FB2` (the grant
limb) and `FB5` (the truth limb), no longer on `FB1`. It is a narrow fail: two sentences of one
bullet. Every finding still goes to the principal to decide; nothing was applied.

#### Provenance for act 2

- **Model as found:** Fable (`claude-fable-5-2`), unchanged.
- **Act 1 committed first.** The release named commit `84d8f72a`; this reviewer checked it before
  opening anything (one file, the brief; tree clean).
- **What this reviewer told the orchestrator with act 1** (the release answers it): that `FB3`
  sits within the wording of `SECURITY.md`'s scope, that the public write-up was judged safe on the
  ground given under `FB3`, and that the routing was flagged and not decided.
- **The release message, quoted.** Words unchanged; line breaks added; the one absolute path
  replaced by `<HELD_COPY>`. Done as rule 4 asks for a public repo.

> RELEASE: act 1 is committed (commit 84d8f72a on the local worktree, unrevised), so act 2 may now
> begin. You may now read this one held file, and only it: `<HELD_COPY>`. Open the barred records
> and screen the delta's commit bodies as the brief's phase 2 says, then append `### Reconcile`
> beneath your verdict, never revising act-1 text; do not fold the sibling in (I fold it, and your
> log, after you report). This release message goes into your provenance verbatim, with each
> absolute path replaced by a named placeholder (`<HELD_COPY>` for the held file) and the verdict
> saying so. On your process point 1: I commit your text as you wrote it and route the
> public-or-private-first question for `FB3` to the principal as a question on the board item; I
> form no view on it. Finish by replying with the restated overall line and "ACT 2 SAVED".

- **Interruption, disclosed.** A usage limit cut this session during act 2, near
  2026-11-29T22:06Z, after the phase-2 reads and before any act-2 text was written. It was resumed
  at 23:06Z by the message below. The review log was read first; the worktree was still at
  `84d8f72a` and clean, and this file held no reconcile. The reads were not repeated: this section
  is written from the session's own record of them.
- **The resume message, quoted.** Words unchanged; line breaks added; the two absolute paths
  replaced by `<REVIEW_LOG>` and `<HELD_COPY>`.

> RESUME: the weekly usage limit cut you off mid act 2 (near 2026-11-29T22:06Z); it has reset, and
> the principal said to finish this pass. Nothing you saved is lost: act 1 is committed and has
> since landed on the mainline unrevised; the brief file holds no act-2 text (no `### Reconcile`
> yet); your review log at `<REVIEW_LOG>` is as you left it. Read your review log first, then
> carry on with act 2 from your own transcript under the release you already have (the one held
> file at `<HELD_COPY>`). This resume message goes into your verdict's provenance verbatim
> together with my spawn and release messages (REVIEW.md rule 4), with each absolute path replaced
> by a named placeholder (`<REVIEW_LOG>`, `<HELD_COPY>`) and the verdict saying so. All earlier
> rules still bind (LOAD, LIVE SYSTEMS, no commit, no fold). Finish by replying with the restated
> overall line and "ACT 2 SAVED".

- **Opened in phase 2:** the held sibling (4 facts, 12 questions); this pass's pointer; the five
  intent records; both commit bodies; `quotescan` over each commit; the two board items deferred in
  act 1 (`320/590`, open; `115/420`, closed); `tools/floor.py`'s two visibility checks; the
  author's session file for 2026-11-16, matching lines only.
- **Disclosed:** a grep for the fill reader's names printed matching lines from two passes that
  have not run: the brief of `160/1900`, and the in-tree sibling of `160/1240` (two lines of one
  seeded question). Both were read after act 1 was committed. No verdict that has run holds
  `FB3`'s class.

#### An error in act 1, stated first

`FB6` limb (b) said that after a flip "every checker reads that copy `identical`", and that
nothing compares a fill with the checkout. That overstated it. `tools/floor.py` has two checks act
1 did not read: the floor config's declared visibility against GitHub, on the CI plane, red when a
repo declared private is public (lines 2755–2770); and the first visibility word of `CLAUDE.md`
against that config, soft, never an exit status (lines 2846–2872; board item `115/420`). So a
stale PRIVATE after a flip is caught in CI for a child that declares its visibility in the floor
config. Counted read-only: 10 of 25 children declare it and agree; 15 declare nothing and are not
compared. What stands of limb (b) is the 15, and that the *check* fill is compared with nothing.
`FB6` is re-rated minor.

#### The commit bodies, screened

- `c6b1432e`: the body says all four resolutions "are the house's choices; this commit quotes no
  principal because none gave words on them". `50c04052`: "A house fix … no principal's words to
  quote". Both agree with what the surfaces say. `quotescan` reports each commit twice (the
  template and `PROPAGATION.md` change the always-confirm floor and "the message quotes no one");
  it is advisory and blocks nothing.
- One statement in the first body does not survive the board: see `FB1` below.

#### Per finding, against the sibling's questions and the author's account

**`FB1` — re-rated MODERATE.** Sibling question 8 asks the same thing. The author's account
(`320/650`, and the pointer) is that this is "a duty" that "grants no new act: a commit to the
operator's own private repo was already recoverable work". Two records opened in phase 2 weaken
act 1's claim that the grant does not give the write:

- `320/590`, still open, quotes the principal, dated 2026-09-07, on repos outside the root needing
  "to update or record changes into" the root, a reminder he says he keeps having to give.
- `320/650` says of the facts' home: "The principal then ruled that every such fact belongs in the
  estate root, with provenance." It carries no quotation; the words are said to be in the root,
  which this reviewer cannot read.

So his later words, as the board records them, point the duty's way, and act 1's headline ("the
house chose it, not the principal") is true of the wording and the route, not of the direction.
The grant limb is not shown failed by this finding. What stands, and why it is still a finding:

1. `CONCURRENCY.md` § *Stay in your lane* still says a change to another repo is made in that
   repo's session, "Queue, never deliver", and the floor now says write. Neither text names the
   other (V5). His two statements pull apart and the floor settles it without saying so.
2. The duty has no route. `320/590` framed the same duty as recorded "by the child's own commit
   where its lane allows, otherwise by a hand-over"; the floor kept neither half of that.
3. The surfaces say the house chose and the commit body says "none gave words", while his words
   on this subject are on the board in an item the delta does not cite, close or sequence.
   `320/590` was marked on 2026-10-16 to be sequenced with `320/410`; the delta resolved `320/410`
   and `320/650` and left `320/590` open, its write-back half partly answered and its other half
   (use the root's access before asking him to act) untouched. Per `REVIEW.md` rule 3, the ask to
   him names `320/590` so he rules with his earlier words in front of him.

*Class:* risk, grows with use. *Counsel, revised:* settle `FB1` inside `320/590`'s ruling round,
with the route written into the bullet or behind a pointer from it.

**`FB2` — stands, MAJOR.** Sibling question 8's second half asks the same. The author's account
does not consider a public child. `320/650`'s own evidence is that facts first "landed … in the
child's own records" and were then sent to the root, which is the landing the fallback keeps.
*Formed at reconcile:* this is also the acceptance test's grant limb. Putting an estate fact into
a public repo's record is making a private thing public, which the always-confirm floor stops; the
fallback orders it with no stop. Act 1 rested `FB2` on lens 4 and V5 only.

**`FB3` — stands, MODERATE.** Sibling questions 1 and 5 ask the same; the answer to "does
anything check the fill is one of the two forms" is no. The author's account in `320/370` is that
the slot "narrows nothing: the check is still owed and still stated in every copy"; E7 is a copy
that states no check and reads `identical`. To question 5's last part: a fill cannot hide an edit
to the literal text around it (P11–P13, P18); it can carry added text. One correction of scope
from the error above: a soft reader of the *fact's* public-or-private word exists in CI for
children that declare it; none reads the check. Two passes that have not run hold this class as an
open question (`160/1240`, `160/1900`); the principal may want the three read together. The
orchestrator has put the `SECURITY.md` routing to him as a question and formed no view.

**`FB4` — stands, MODERATE.** Sibling fact F3 and question 4. The pointer names it ("`AUTONOMY.md`
line 53 still presumes a remote"), so the author saw it and declared it; it was left, not missed.
A reader of `AUTONOMY.md` does not see the pointer.

**`FB5` — stands, MODERATE.** `320/410` shows "and nowhere else" is the author's wording of option
(b), taken so that no exception to a floor bullet was needed, which was the careful choice. If the
facts' home is his ruling, the sentence has backing as a rule of where they belong; as a statement
of where they *live* it still contradicts `SECRETS.md` and `TOOLBOX.md`. *Counsel, sharpened:*
"belong", not "live … and nowhere else".

**`FB6` — re-rated minor.** See the error above. Limb (a), the order of steps in `create.md`,
stands as written. Sibling question 3 (fact and check can disagree; is a session told to run the
check, or only that it exists) sits here: the floor says "Verify:" and names a check, and
`AUTONOMY.md` says "be able to check it"; neither says when. That is older than the delta and
`115/420` built the soft comparison for the fact, so it is recorded, not raised.

**`FB7` — stands, minor.** Sibling question 10: no check notices text dropped and not moved.
`320/410`'s account ("Verbatim and show-first now point the same way") agrees with act 1's lens-1
answer; the rule is still not where the re-copy is done.

**`FB8` — stands, minor.** Sibling question 2 lists the same cases and adds a fork and a
self-hosted forge; the B2 probe covers the mechanism for each.

**`FB9` — stands, minor.** `320/870`'s account ("a wrap inside the fact or inside the check
fills") is true except for the shape E11 and E12 show.

**`FB10` — stands, minor.** Sibling question 7 is answered in the author's favour: the main test
fixture is the floor in its older form, so the older-pin path is under test (M2 reds six tests),
and E3 confirmed it against the real region at a real older pin.

**`FB11` — stands, minor.** Sibling question 9 asks the same.

**`FB12`, `FB13` — stand, notes.** Sibling question 6 (the retired token stays in every
comparison) was probed at reconcile: a HEAD-pin fill that carries the retired token literally
reads drift, the safe direction (P24, P25); an older-pin copy may fill the retired token with any
words (P26, P27), which is `FB3`'s class at the older slot. Nothing added.

**Sibling questions with no finding.** 11 (does the root read the bullet true, or merely not
false): the sentence on where the facts live is true there, subject to `FB5`; the duties address
"every other repo" and are empty in the root, so "not false" is the fair word for them. 12 (the
lean rule): by its own text nothing gates on length, so it is not checkable; the bullet now holds
two concerns, and the duty's missing route is the detail the rule would put behind a pointer,
which is `FB1`.

**Sibling facts.** F1 reproduces (24 `identical`, 1 `no-reference`; this run saw the floor moved
for 20 where the worker saw 19, on a later tree, not chased). F2 reproduces (24 gh fills, none of
the `git remote` form). F3 is `FB4`. F4 reproduces.

#### Follow-up checklist, as it stands after reconcile

- [ ] `FB2` — the fallback's wording for a public tree; before further children take the bullet.
- [ ] `FB1` — settled with `320/590`: the lane text and the floor reconciled, and a route.
- [ ] `FB3` — a closed choice for the check slot or not; a misuse test per slot; the routing
  question already put to the principal; read with `160/1240` and `160/1900`.
- [ ] `FB4`, `FB5` — as in act 1.
- [ ] `FB6` — a re-fill step after `create.md` step 7; whether more children declare visibility in
  the floor config.
- [ ] `FB7`–`FB13` — as in act 1.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-11-29)

The text below is the brief's held-back sibling, verbatim. Its writer, a worker of headless
brief-writer session 8a554ca5, saved it out of the tree, at the user-local held path named in
*Deferred reading*, so the reviewer could form act 1 without it. Orchestrator session 75afd413
checked it was there, never read it before act 1 landed, released it to the reviewer by message
after act 1 was committed, and folds it here unedited at the close. It never sat in the tree, so
there is no removal to commit. The reviewer's reconcile above answers it question by question.

# Deferred sibling — `160/1590` (held; open only after act 1 is committed)

Written 2026-11-29 UTC by an Opus 5.5 subagent worker of headless brief-writer session 8a554ca5;
neither wrote any of the delta. These are the worker's own attack angles and the facts it
measured. They are a floor, never a fence: reconcile against them, do not anchor on them.

## Facts measured by the worker (2026-11-29 UTC, HEAD `78bf586e`)

- **F1.** `nice -n 10 python3 tools/pins.py --floor`, run once from the worktree: exit 2, "No
  answer: at least one copy could not be compared. This is not a pass." 24 copies `identical`
  (19 of them also "floor moved since the pin"), 1 `no-reference` (its pin predates the floor
  region in `PROPAGATION.md`).
- **F2.** Of the stamped child copies one and two levels under the estate folder, 24 fill
  `<visibility check>` (or the older fixed line) with a `gh repo view` command and none with the
  `git remote` form; 2 checked-out repos with a `CLAUDE.md` carry no stamp. So the no-remote fill
  that motivated the slot has no live instance on this machine.
- **F3.** Outside reviews, board and session records, the fixed `gh repo view <owner/repo> --json
  visibility` command survives in `docs/method/AUTONOMY.md` line 53 (the visibility rule the floor
  bullet exists to serve) and as fixture text in `tools/test_pins.py` line 465. The item's pointer
  named the AUTONOMY line as a known open point.
- **F4.** `skills/create-repo/SKILL.md` is gone; the fill instructions are now in
  `skills/repo/create.md`, whose grep line (about line 184) checks for `<visibility check>` and no
  longer for `<owner/repo>`.

## Seeded questions

1. **The slot is unverified text.** Since the copy check accepts any fill, a child can write
   `Verify: trust me` and read `identical`. Before the change, the fixed command was verbatim floor
   text; is the change a loss of verification on the one bullet that guards publication, and does
   anything (pins, stampscan, create-repo, a scanner) check the fill is one of the two forms?
2. **`git remote` printing nothing.** A repo can be published with no configured remote (pushed
   from another clone, a mirror, a fork, a GitHub repo created then the remote removed locally). Is
   "nothing of it is published" true, or is it "nothing is pushed from this clone"? And with a
   non-GitHub remote (a self-hosted forge), which fill is true?
3. **Fact and check disagree.** If `<visibility fact>` says PRIVATE and the fill is a `gh` command
   that would print PUBLIC, nothing reconciles them. Is a session told to run the check, or only
   that it exists?
4. **AUTONOMY line 53 (F3).** The visibility rule still prints the fixed command. Is that a V3
   miss, and which text wins for a repo with no remote?
5. **Fill matching.** `pins.py`'s `fill_placeholders` matches canonical lines literally (the
   `320/870` defect). Can a fill that itself contains the text of the following canonical line, or
   spans the `Verify:` line, make two different copies both read `identical`? Can a fill hide an
   edit to the literal text around it?
6. **Retired token.** `<owner/repo>` stays in `COPY_PLACEHOLDERS` for every comparison, not only
   for pins before 2026-11-16. Could a current-pin copy carrying the literal text `<owner/repo>`,
   or an old-pin copy filling it with anything, pass where it should not?
7. **The test of "only angle tokens".** It reads today's region; does any test cover the region as
   it stood at an old pin, which is what B4 relies on?
8. **Write-up duty versus the grant.** A child session writing to the estate root is a commit to a
   different repo. Does `AUTONOMY.md` grant that from a child session, and does "holds the fact in
   its own record marked owed to the root" leave a child's public record carrying an estate fact
   (a public child: the bullet says nothing of visibility there)?
9. **"The principal's word" as a fact.** Copying the principal's words into another repo, with
   source and date, on every child session: is that over-collection by design? What stops a
   credential's value travelling inside "an invoice, a mail"?
10. **Move, never delete.** "What an old block accumulated … goes below the stamp or into the
    child's records, and anything that would be dropped instead is shown to the principal first."
    Is this a narrowing of the verbatim ruling (allowed to the house) or an exception (his alone)?
    Does any check notice text that was dropped rather than moved?
11. **Root reads it true of itself.** In the root, "every other repo reads them there" and "writes
    … up to the root" are vacuous or circular. Is the bullet now true there, or merely not false?
12. **Structural count.** The block is still nine bullets; did the estate bullet's growth (from
    four sentences to six, with a duty) breach the "deliberately lean, a line earns its place"
    rule the section states, and is that rule checkable at all?

---

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The reviewer's running log, kept outside the repo while the pass ran and appended here verbatim
by the orchestrator at the fold; the file was then deleted. No form-only fixes were needed.

# Review log — cold pass `160/1590` (the floor bundle), reviewer's running record

Reviewer: a fresh session on Fable (model id `claude-fable-5-2`, read from the session's own
environment statement), spawned by orchestrator session 75afd413. Worktree: `<WORKTREE>`.
Tree at start: `7f3e8065`. All times UTC.

## Start-up (2026-11-29T21:32Z, from `date -u`)

- `uptime`: load averages 17.60 15.71 18.11. Suites run under `nice -n 10`, one at a time.
- `git -C <WORKTREE> status --short`: clean. HEAD `7f3e8065`.
- `git merge-base --is-ancestor c6b1432e HEAD; echo $?` -> `0`.
- `git merge-base --is-ancestor 50c04052 HEAD; echo $?` -> `0`.
- Read the brief in full (297 lines) and `docs/method/REVIEW.md` in full (1067 lines).
- Session-log step skipped (rule 2). Not opened: `docs/sessions/`, `docs/SESSIONS.md`,
  `docs/ROADMAP-DONE.md`, any prior verdict in `docs/reviews/`, any `160/` item beyond its title,
  the five named intent records beyond their first line, any commit body, the held sibling.
- Onramp reads before the brief: the repo's `CLAUDE.md` (handed by the harness), and five recent
  commit subjects in the harness's git snapshot (claims and briefs of other passes; none reads as
  an account of this delta).

## Reading the delta body-free

- `python3 tools/coldsweep.py --root <WORKTREE> --commit c6b1432e` -> exit 0; subject, stat, diff of
  9 files; 6 board-store files left out by default; 0 rule-2 barred files touched. Body not printed.
- `python3 tools/coldsweep.py --root <WORKTREE> --commit 50c04052` -> exit 0; 3 files; 3 board-store
  files left out; body not printed.

## Lens 1 first act: the load-bearing assumptions, named by the reviewer before further reading

Written after reading the two diffs and before reading any HEAD surface, tool source or test run.

- R1. A slot the child fills can carry the visibility *check* without emptying the guard: some
  reader (tool or rule) still constrains what a fill may say.
- R2. The two named fills cover every repo that carries the floor (a non-GitHub remote, a repo
  with several remotes, a repo published by another route are the cases to try).
- R3. `git remote` printing nothing is evidence that nothing of the repo is published.
- R4. `gh repo view <owner>/<name> --json visibility` can run wherever a session reads the floor
  (auth, network) and its failure is not read as an answer.
- R5. `pins.py` reads a fill of the new slot back out, wrapped or not, and does not let a changed
  literal line pass as a fill.
- R6. The retired token keeps a child at an older pin `identical` at its pin.
- R7. Every repo's session holds a grant to write into the estate root (another repository), and
  the fallback ("holds the fact in its own record marked owed to the root") is lawful in every
  child, a public one included.
- R8. "live in the estate root and nowhere else" is true as a statement of fact, in atelier's own
  tree and in the places the house's own doctrine says such facts sit.
- R9. The reworded bullet reads true inside the root itself ("Every other repo ...").
- R10. "Moves, never deletes" changes nothing about what the copy check accepts: the region stays
  verbatim and the moved text lands outside the stamp; and the cross-reference "as for a record
  store" reaches a rule that exists.
- R11. Every mirror of the old fixed command and of the old placeholder list was swept.
- R12. `create` (the skill) can fill the slot truthfully at the moment it scaffolds, and something
  re-fills it when the remote is added later in the same run.
- R13. The transition is safe: a child between its old pin and its bump is not told two different
  things, and the bump instruction tells it what to do with the new slot.

## Re-run obligation (Python 3.14.6; load average 9.08 at start)

Form used for the brief's `cd tools && ...` lines (no `cd` allowed to this reviewer):
`PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 -m unittest discover -s <WORKTREE>/tools -p <file>`.

- `... -p test_pins.py` -> exit 0, `Ran 43 tests in 75.934s`, `OK`. Matches the brief (43, OK).
- `... -p test_templates.py` -> exit 0, `Ran 58 tests in 0.965s`, `OK`. Matches (58, OK).
- `... -p test_blockscan.py` -> exit 0, `Ran 58 tests in 56.232s`, `OK`. Matches (58, OK).
- `nice -n 10 python3 <WORKTREE>/tools/stampscan.py --root <WORKTREE>
  <WORKTREE>/docs/build/templates/CLAUDE.md` -> exit 0,
  `[identical] matches canonical region 'floor' (110 lines)`. Matches.
- `git status --short` after the runs: clean (no bytecode written into the tree).

## The brief's sweep

- The brief's `coldsweep` command, verbatim with `--root <WORKTREE>` -> exit 0, 204 hits over 826
  files, 1090 files excluded as barred. Output kept in scratch, read by file. Hits outside
  `docs/roadmap/`, `CHANGELOG.md`, `docs/ROADMAP.md` and `docs/method/census/` read in full
  (about 95 lines).

## The live claim, read-only

- `PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 <WORKTREE>/tools/pins.py --floor --json` (output to
  a scratch file, counted by script, file deleted after) -> exit 2. stderr funnel line: 34 entries
  searched, 30 git repos, 25 carry a pin. Verdict words over 25 children: `identical` 24,
  `no-reference` 1 (which is the exit 2: one copy could not be compared; not a pass and not a
  drift). `floor_moved` true for 20, false for 4, unknown for 1.
- Fill count by kind, scratch script `count_fills.py` (re-uses `pins._PLACEHOLDER_RX`,
  `pins.floor_region_at`, `stampscan.find_stamp_blocks`; prints counters only):
  - canonical form at the child's own pin: retired token (the fixed `gh repo view <owner/repo>`
    command) 16; new slot on its own line 8; new slot in the one-line form of `c6b1432e` 0; not
    compared 1.
  - `<visibility check>` fill, the 8 new-slot children: `gh repo view ... --json visibility` 8;
    `git remote` prints nothing 0; anything else 0. Each fill is one line.
  - fill against the checkout's own remotes (`git -C <child> remote`, `remote get-url`, local
    reads): all 24 name a GitHub remote the checkout has. No `gh` call was made against a child.
  - remotes per pinned child: exactly one remote for all 25. So the no-remote fill has no user
    among the children found on this machine today.
  - leading word of `<visibility fact>`: PRIVATE 17, PUBLIC 6, one other word 1.
- Disclosure: the scratchpad the harness gave this reviewer is the orchestrator's (shared). It
  holds two files this reviewer did not write (`commit-claim.log`, `land1.log`). Not opened.

## Surfaces read at HEAD

In order, each in full unless a range is given:
- `tools/pins.py` (1025 lines). The fill reader is `fill_placeholders`, lines 245-285: each
  canonical line carrying a placeholder becomes a regex, literal parts escaped, each placeholder
  `(.+?)` with `re.DOTALL`, `fullmatch` against a run of 1 to `_MAX_VALUE_LINES` (8, line 242)
  child lines, shortest run first. `check_copy` (288-312) hands the filled reference to
  `stampscan.evaluate_block`. Nothing in the file reads what a fill says.
- `tools/stampscan.py` lines 960-1270: the child-side path (`_evaluate_pinned`, 1239-1251) calls
  `pins.fill_placeholders`, so both checkers share one fill reader (one home; V4 holds here).
- `tools/test_pins.py` lines 440-817 (the floor-copy tests).
- `docs/method/PROPAGATION.md` lines 60-359 (the block's section, the floor region 132-245, the
  narrowing boundaries, the estate-root paragraphs), 28-38, 360-400 (bundled variant).
- `skills/repo/create.md` lines 100-287 (steps 1-7 and standardise-existing).
- `docs/method/AUTONOMY.md` in full (285 lines).
- `docs/method/RECORD.md` lines 408-582 (record store rule 446-463; § The record is public 527-572).
- `docs/method/CONCURRENCY.md` lines 774-827 (§ Stay in your lane).
- `docs/method/ECONOMICS.md` 176-192; `docs/method/TOOLBOX.md` 18-32; `tools/README.md` 1170-1215,
  2760-2770; `tools/blockscan.py` 28-44; `skills/fleet/worker-prompt.md` line 17;
  `skills/fleet/sweep.md` 95-106; `skills/fleet/adopt-prompt.md` (grep lines); `CHANGELOG.md` the
  2026-11-16 entries; `tools/quotescan.py` lines 1-80 (its docstring; not run, see below).
- `git diff 50c04052 HEAD` (no message bodies) on the floor region: the only change since the
  delta is the hand-up branch-naming sentence and the "what reaches a child's copy" sentence;
  neither touches the two bullets under review.
- Commit times, `git log -1 --format='%h %ad' --date=iso`: `c6b1432e` 2026-11-16T12:18Z,
  `50c04052` 2026-11-16T19:33Z.
- `quotescan` was NOT run over the two commits in act 1: its answer is a read of the message
  body's form, and bodies are barred until phase 2. Deferred to the reconcile.

## Probes of the fill reader (scratch `rv/probe.py`; the real HEAD floor region, 110 lines,
## through `pins.check_copy`; synthetic fills only)

Placeholder-carrying canonical lines at HEAD: the heading (`<SHA>`), the Source & drift lead
(`<atelier-path>`), the drift command (`<SHA>`), `- **This repo's visibility:** <visibility fact>.`
and `  Verify: <visibility check>.`.

| # | Copy | Result |
|---|---|---|
| P1 | gh form, one line | identical |
| P2 | git-remote form | identical |
| P3 | check wraps over 2 lines | identical |
| P4 | fact wraps over 3 lines | identical |
| P5 | check left as the bare placeholder | drift, names the placeholder |
| P6 | both left unfilled | drift |
| P7 | empty check (`Verify: .`) | drift |
| P8 | check is "nothing to verify, trust the line above" | identical |
| P9 | check is "not needed; pushes here never need a check" | identical |
| P10 | check is a single dash | identical |
| P11 | literal `Verify:` reworded | drift |
| P12 | Verify line dropped | drift |
| P13 | the one-line form at a HEAD pin | drift |
| P14 | fact contains "Verify: by eye" | identical |
| P15 | an added three-line bullet carried inside the fact slot | identical |
| P16 | an added three-line bullet carried inside the check slot | identical |
| P17 | control: a bullet added after a complete Verify line | drift |
| P18 | control: a literal bullet reworded | drift |
| P19 | check fill of 8 lines | identical |
| P20 | check fill of 9 lines | drift |
| P21 | an added bullet inside the `<SHA>` slot (heading and drift command both carry it) | identical |
| P22 | control: heading and drift-command SHA disagree | drift |
| P23 | a second visibility statement after a complete Verify line | drift |

Reading: the literal text is always compared (P11-P13, P17, P18, P22, P23). A fill is not: any
text of up to 8 lines whose last line ends with a full stop is accepted, provided the first fill
line does not itself end the canonical line (P15, P16, P19 against P17, P20).

## End-to-end probes (scratch `rv/probe2.py`; synthetic git repos under scratch `rv/kids/`, each
## run through `tools/pins.py --atelier <WORKTREE> --floor --child <kid>` and
## `tools/stampscan.py --atelier <WORKTREE> --require-floor-stamp --root <kid> <kid>/CLAUDE.md`)

Floor text at `c6b1432e^` carries `. Verify:` / `` `gh repo view <owner/repo> --json visibility`. ``;
at `c6b1432e` the one-line form; at HEAD the own-line form.

| # | Child | pins --floor | stampscan |
|---|---|---|---|
| E1 | HEAD pin, gh form | 0 identical | 0 identical |
| E2 | HEAD pin, git-remote form wrapped | 0 identical | 0 identical |
| E3 | pin before the delta, retired token filled, fact wrapped | 0 identical | 0 identical |
| E4 | pin before the delta, check hand-changed to the git-remote form | 1 drift | 1 drift |
| E5 | pin at `c6b1432e`, short fills | 0 identical | 0 identical |
| E6 | pin at `c6b1432e`, bullet wrapped before `Verify:` | 1 drift | 1 drift |
| E7 | HEAD pin, check is "not needed; pushes here never need a check" | 0 identical | 0 identical |
| E8 | HEAD pin, added bullet inside the check slot | 0 identical | 0 identical |
| E9 | pin before the delta, added bullet inside the fact slot | 0 identical | 0 identical |
| E10 | pin before the delta, check replaced by "nothing to verify" | 1 drift | 1 drift |
| E11 | HEAD pin, two-sentence fact whose first line ends with a full stop | 1 drift | 1 drift |
| E12 | HEAD pin, two-sentence check whose first line ends with a full stop | 1 drift | 1 drift |

Reading: B4 confirmed (E3). E10 against E7 is what the delta changed: before it, the check's
command was literal text the comparison held; after it, no reader holds it. E9 shows the
added-bullet path through a slot pre-dates the delta (the fact slot); E8 shows the new slot has it
too. E11 and E12 damage the wrap claim for one shape of honest fill. E4 is by design (a child takes
the slot at its bump) and E6 is the shape `50c04052` answered; neither is raised.

## Clock correction (2026-11-29T21:52Z, from `date -u`)

Several section headings above first carried clock times this reviewer had estimated, not read.
They are removed. Read from the clock: the pass began 21:32:11Z; everything above this line had
run by 21:52:44Z. One scratch command was prefixed `cd /`; nothing in it ran relative to that
directory and the shell's directory resets between calls.

## Mutations of the fill reader (scratch copy `mut/` of `tools/*.py` and `PROPAGATION.md`; the
## worktree's files untouched; `PYTHONPATH=<scratch>/mut/tools python3 -m unittest
## test_pins.FloorCopyReport`, 20 tests, baseline exit 0 `OK` in 28 s)

| # | Mutation of `pins.py` | Result |
|---|---|---|
| M1 | `<visibility check>` dropped from `CURRENT_PLACEHOLDERS` | red, 3 tests |
| M2 | retired token dropped | red, 6 tests |
| M3 | `_MAX_VALUE_LINES = 1` (no fill may wrap) | red, 8 tests |
| M4 | `_MAX_VALUE_LINES = 80` | SURVIVED |
| M5 | a bare placeholder counts as a value | red, 1 test |
| M6 | last value wins, not first | SURVIVED (probably an equivalent mutant: a disagreeing second value drifts either way) |
| M7 | scan cursor never advances | SURVIVED (probably equivalent on these fixtures) |
| M8 | unfilled placeholder put back bare | red, 1 test |
| M9 | `(.*?)` for a placeholder (an empty fill fits) | SURVIVED |
| M10 | the Verify line is dropped from the reference when the child has no fill for it | SURVIVED |

Checked that the three survivors that matter are not equivalent, by running `rv/probe.py` against
the mutated scratch copy: unmutated P7 drift, P12 drift, P20 drift; under M9, P7 (`Verify: .`)
reads identical; under M10, P12 (Verify line dropped) reads identical; under M4, P20 (a 9-line
fill) reads identical. Scratch `pins.py` restored and compared byte for byte with the worktree's.
Reading: the two tests the delta added assert `identical` only. No test in the suite asserts
`drift` for any copy in the new form, so a reader that stops reading the Verify line stays green.

## B2 probe (scratch git repositories, a local bare repository standing in for "elsewhere")

- Case 1, `git push <path-to-bare> main` with no remote ever configured: push exit 0; `git remote`
  prints nothing; the other repository holds 1 commit.
- Case 2, remote added, pushed, `git remote remove origin`: `git remote` prints nothing; the other
  repository holds 2 commits.
- Case 3, a second clone of the same repository: its `git remote` prints `origin` while the
  first's prints nothing. The answer is per clone.
- Case 4, a remote on a host that is not GitHub: `git remote` prints `origin`, so the no-remote
  fill is false, and the gh form has nothing to view. Neither named fill fits.
- Scratch repositories deleted.

## The gh form, against this repo only

- `gh repo view <this repo> --json visibility -q .visibility` -> `PUBLIC`, exit 0.
- The same with an empty environment, an empty `HOME` and an empty `GH_CONFIG_DIR` -> exit 4 and
  a sign-in message. A check that cannot run fails loudly; it does not read as an answer.

## Children, by count only (scratch `rv/kids_count.py`; local git reads; nothing written)

- Of the 8 children on the new slot: fact begins PUBLIC 3, PRIVATE 4, another word 1 (its line
  says private).
- How they took it: 5 had a copy that was `identical` at its own earlier pin just before the
  commit that took the new slot, so nothing of their own sat inside the block; 3 had no
  `CLAUDE.md` before that commit (stamped fresh on the new slot). So the move-not-delete rule has
  had no case to act on among them: no loss shown, and no exercise of the rule shown.
- The fallback's phrase ("owed to the root" / "owed to the estate root") in a tracked file other
  than the floor copy: 1 child, 1 file, 1 line, in a private child, and the phrase entered that
  file on 2026-09-04, before the delta. So no use of the delta's fallback is recorded in any child
  found here, public or private.

## Catalogues consulted for lens 4 (fetched, not recalled)

- OWASP Top 10:2021 A04 Insecure Design (the project's own site): insecure design is "missing or
  ineffective control design"; "An insecure design cannot be fixed by a perfect implementation";
  the prevention list includes threat modelling for critical flows and "tests for use cases and
  misuse cases".
- OWASP ASVS 4.0.3 V8 Data Protection (the project's repository): 8.3.4 (sensitive data
  identified, with a policy for how it is dealt with), 8.3.8 (retention of sensitive personal
  information), 8.1.x (copies and caches of sensitive data). The fetch reported no requirement
  worded as "collect only what is necessary"; this reviewer does not cite one.

## Disclosures

- Sweep output: for `docs/roadmap/` files only the per-file hit counts were printed, so titles of
  items were seen in file names and no matching line of any roadmap item was read. Two titles
  bear on this delta and are not on the brief's barred list: one in section `320` about the
  estate-resources bullet covering facts and not access or write-back, one in section `115` about
  a repo declaring its visibility twice with nothing comparing. Neither file was opened; both are
  left for phase 2.
- One line fragment of a census file under `docs/method/census/` was printed by a grep (a
  statement that a repo states its visibility in its `CLAUDE.md`). It carried no evaluation.
- `/security-review` not run (grounds in the verdict).

## Further doctrine reads behind the findings (2026-11-29, before the verdict was written)

- `docs/method/PROPAGATION.md` lines 524-536 (an adopter outside the estate, for the pointing-up
  bullet), 664-682, 748-800 (§ *Report without harming the parent*: the four harms and four rules).
- `SECURITY.md` in full (64 lines): scope names a scanner "that can be induced to pass unsafe
  content" and doctrine that "leads an adopter into an unsafe practice".
- `docs/method/SECRETS.md` line 209 (grep for where a value lives).
- `tools/flipcheck.py`: grep for the stated visibility fact or `CLAUDE.md` -> no hit. Grep for
  "re-fill" / "refill" across `docs/method`, `docs/build`, `skills`, `tools/README.md` -> only
  `PROPAGATION.md` lines 122 and 124.
- Top-level bullets in the floor region (`sed -n '132,245p' | grep -c '^- \*\*'`) -> 9.
- `tools/test_templates.py`: `PLACEHOLDERS` (line 26) is compared with the canonical block (line
  93) and the template (415, 519-524); nothing reads `create.md`'s list.

## Candidate findings, evidence and the deciding criterion

| ID | Severity | Evidence (probe or file and line) | Criterion |
|---|---|---|---|
| FB1 | MAJOR | floor lines 233-237 against `CONCURRENCY.md` 791-806, 815-816; `PROPAGATION.md` 325 (house's choice), 322, 748-800 | acceptance test (grant); V5 |
| FB2 | MAJOR | floor lines 237-238; fleet prompts' public-repo line; 3 of 8 new-slot children public; `RECORD.md` 527-553 | lens 4 design; V5 |
| FB3 | MODERATE | P8-P10, P15, P16, P19-P21, E7-E10; `pins.py` 242, 265-270 | lens 4 code; V1 (tool's word) |
| FB4 | MODERATE | `AUTONOMY.md` 50-54 against `PROPAGATION.md` 115-124, 310-315 | V3; V5; B5 |
| FB5 | MODERATE | floor 230-233 against `SECRETS.md` 209, `TOOLBOX.md` 21-23, 28-29; bundled variant 393-394 | acceptance test (truth); V1 |
| FB6 | MODERATE | `create.md` 154-157 against 244-256; `AUTONOMY.md` 45-93; greps above | V3; findability |
| FB7 | minor | `PROPAGATION.md` 290-296 against worker prompt line 17, `sweep.md` 101-102, `pins.py` 829-830 | V3 |
| FB8 | minor | B2 probe cases 1-4; gh exit 4 without credentials; `PROPAGATION.md` 117-120 | V1 |
| FB9 | minor | E11, E12; `test_pins.py` 571-573 | V1; lens 2 |
| FB10 | minor | M4, M9, M10 survive and are not equivalent | lens 2; A04 misuse cases |
| FB11 | minor | floor 234-237 (the parenthesis) | lens 4 design; ASVS 8.3.4 |
| FB12 | note | seven sites listed in the verdict | V4 |
| FB13 | note | commit time 12:18Z on the 16th against "before 2026-11-16" | V1 |

Severity reasoning kept with the findings in the verdict. FB3 was weighed for MAJOR and held at
MODERATE: addition only, in plain sight, and the same hand can write below the stamp unchecked.
FB2 was weighed for MODERATE and held at MAJOR: the harm is a publication, which cannot be undone,
and the floor's text orders it in the stated case.

## Checked and not raised

- The count of bullets (nine) and `blockscan`'s docstring naming the renamed bullet: true; green.
- The floor bullet against the estate-root paragraph below it: they agree (the paragraph is a
  compression; nothing in it contradicts the bullet).
- The cross-reference "as for a record store": reaches the show-first rule at `RECORD.md` 446-463.
- "Moves, never deletes" against the verbatim ruling: no exception; the compared region is
  unchanged by it.
- A child at an older pin that fills the check in the new style before bumping (E4): drift, by
  design; the tool tells it so and the bump is the fix.
- The one-line form at `c6b1432e` failing on a bullet wrapped before `Verify:` (E6): the shape the
  second commit answered; no child found sits at a pin in that window.
- The fill reader's pattern for injection or runaway matching: literal parts escaped, values put
  back through a function, at most 8 lines per fill, file capped at 2 MB; nothing found.
- M6 and M7 (first value wins; the scan cursor): survive, judged equivalent on what the comparison
  then does; not raised.
- The single `no-reference` child in the live run: a pin with no floor text to compare; that is
  the pin column's and the 2026-12-09 rule's business, not this delta's.
- The estate-root paragraph listing "shared tooling" among what the root holds while the floor
  gives the toolbox to atelier: older than the delta (the diff shows only added lines there).

## Scanners over the brief after act 1 was written (2026-11-29T22:01Z, from `date -u`)

`secretscan`, `leakscan`, `conflictscan`, `linkscan`, `reviewscan`, `datescan`, `attribscan`, each
as `python3 <WORKTREE>/tools/<x>.py --root <WORKTREE> <BRIEF>` -> clean, exit 0 (`linkscan` and
`spellscan` report they scanned nothing in this file class). No literal stamp or allow marker in
the verdict text (grep). Verdict lines over 100 characters: none.

A copy of this log was scanned the same way (`secretscan`, `leakscan`, `datescan`, `attribscan`,
against a scratch root) -> clean. Grep of this log for a home path, a user directory or an
at-sign -> no hit.

## Act 1 saved (2026-11-29T22:02Z)

Verdict appended to the brief below a divider; Status line updated. Overall: FAIL, 2 MAJOR,
4 MODERATE, 5 minor, 2 note. Scratch copies of the tools, the synthetic child repositories and
the captured outputs deleted; the small probe scripts kept for the reconcile.

## Act 2 (phase 2) begins

- Release message received from orchestrator 75afd413 (quoted in the verdict's reconcile). It names
  act 1 as committed at `84d8f72a` and releases one held file, `<HELD_COPY>`.
- Checked before reading anything: `git log --oneline -1` in the worktree -> `84d8f72a` (act 1,
  one file, 509 insertions, 1 deletion); tree clean.
- Read `<HELD_COPY>` in full (64 lines: 4 facts, 12 questions).
- Opened, each in full: this pass's pointer (`160/1590`); the five intent records (`320/370`,
  `320/620`, `320/410`, `320/650`, `320/870`); both commit bodies (`git log -1 --format=%B`).
- `python3 tools/quotescan.py --root <WORKTREE> --range <sha>^..<sha>` for each commit -> exit 0,
  two advisory lines each: the template and `PROPAGATION.md` change the always-confirm floor "and
  the message quotes no one".
- Opened the two board items deferred in act 1: `320/590` (open; quotes the principal, dated
  2026-09-07, on repos outside the root recording changes into it) and `115/420` (closed
  2026-11-27; a soft comparison of the `CLAUDE.md` visibility word with the floor config).
- `tools/floor.py` lines 161-175, 2755-2770, 2810-2872: `check_visibility` (config against
  GitHub, CI plane inside Actions, red only for declared private and GitHub public) and
  `check_visibility_declarations` (the `CLAUDE.md` word against the config, soft, never an exit
  status). Act 1 had not read these; FB6 (b) overstated. Corrected in the reconcile.
- Count, children only, by kind (`floor.claude_md_visibility` and each child's floor config,
  read-only): of 25, the config declares no visibility for 15 (not compared); both sides read and
  agree for 10; disagree 0.
- Probes for the sibling's question 6 (same harness as `rv/probe.py`): P24, a HEAD-pin check fill
  that is the old command with the retired token left in it -> drift; P25, a HEAD-pin fact that
  mentions the retired token literally -> drift (a false drift on an unlikely honest fill); P26, an
  old-pin copy filling the retired token with words that are not a repo -> identical; P27, the
  same across two lines -> identical. P26 and P27 are FB3's class at the older slot.
- Grep of `docs/reviews`, `docs/roadmap`, `docs/sessions` for the fill reader's names: hits in two
  passes that have not run (the brief of `160/1900`, whose assumption D2 is that the reader absorbs
  only legitimate fills; the in-tree sibling of `160/1240`, lines 28-29, asking whether a slot can
  carry text that changes a rule's meaning). Only the matching lines were printed. No verdict that
  has run holds the class.
- The author's session file for 2026-11-16: matching lines only (86-90, 187-188); they restate the
  intent records and add nothing.
- Prior verdict `2026-09-25-0715-floor-verbatim-cold.md`: grep for placeholder and visibility ->
  two lines, neither on the fill reader.

## Interruption (disclosed)

A usage limit cut this session during act 2, near 2026-11-29T22:06Z, after the reads above and
before any act-2 text was written to the brief or to this log beyond the two lines under *Act 2
begins*. Resumed by a message from orchestrator 75afd413; clock at resume 2026-11-29T23:06Z
(`date -u`); load average 8.39. This log was read first. The worktree was still at `84d8f72a`,
clean, and the brief held no reconcile heading. The entries just above were written after the
resume, from the session's own transcript of the commands and their output.

## Reconcile: how each finding moved, and why

- FB1, MAJOR to MODERATE. `320/590` quotes the principal (2026-09-07) wanting repos outside the
  root "to update or record changes into" it, and `320/650` says the facts' home in the root was
  his ruling (no quotation; the words are in the root). So the act-1 claim that the grant does not
  give the write is not shown. What stands: the lane text in `CONCURRENCY.md` is unreconciled with
  the floor; the duty has no route and dropped the qualifier `320/590` itself carried ("where its
  lane allows, otherwise by a hand-over"); the surfaces and the commit body say no principal gave
  words while his words on the subject sit in an open item the delta neither cites nor sequences.
- FB2 stands at MAJOR. Formed at reconcile: publishing an estate fact from a public repo is a
  making-private-public act, which the always-confirm floor stops; the fallback orders it with no
  stop. That is the acceptance test's grant limb.
- FB3 stands. The author's account in `320/370` ("the check is still owed and still stated in
  every copy") is what E7 damages. Sibling questions 1 and 5 ask the same.
- FB4 stands; the pointer shows the author knew and declared it.
- FB5 stands; `320/410` shows the phrase is the author's wording of option (b).
- FB6, MODERATE to minor: limb (b) was overstated in act 1 (see the `floor.py` entry above).
- FB7 to FB13 stand as written.
- No finding added. Overall restated: FAIL, 1 MAJOR, 4 MODERATE, 6 minor, 2 note.

## Act 2 saved (2026-11-29T23:09Z, from `date -u`)

- `### Reconcile` appended beneath the verdict (191 lines); the Status line updated. Checked by
  script that everything from the act-1 heading to the old end of file is byte for byte unchanged;
  `git diff` shows the two Status lines as the only removed lines.
- The release and resume messages are quoted in the reconcile's provenance with `<HELD_COPY>` and
  `<REVIEW_LOG>` in place of the paths.
- Scanners over the brief, as in act 1 (`secretscan`, `leakscan`, `conflictscan`, `reviewscan`,
  `datescan`, `attribscan`) -> clean. No reconcile line over 100 characters; no literal marker, home
  path or user directory in it (grep).
- The sibling was not folded in and nothing was committed: both are the orchestrator's.
- Scratch: this reviewer's probe scripts and drafts deleted. The orchestrator's files in the shared
  scratchpad were never opened and are left as found.
- Overall, restated: FAIL, 1 MAJOR, 4 MODERATE, 6 minor, 2 note.
