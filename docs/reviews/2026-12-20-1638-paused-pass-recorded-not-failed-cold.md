# Cold pass — a pass the allowance cuts off is recorded as paused (`430/010` part (d)), and the two edited lines above it

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `60e76294`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/430-review-quality-is-never-traded-for-budget-mike-commissioned/010-reinforce-the-rule-in-doctrine-and-guard-it-in-code.md`

**Pass type:** doctrine cold pass, per `docs/method/REVIEW.md` rule 4 (self-authored doctrine,
judged by function: a rule every review drain and every pass orchestrator follows when a usage
limit cuts a pass off). The item's own text asks for it: "This is doctrine about review written
by sessions that run reviews, so its wording earns a rule-4 pass before it binds."
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `RPA` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** small. One 22-line paragraph and two edited lines of the paragraph above
it, in `docs/method/REVIEW.md`, read against about 50 lines of `skills/review/run.md` § *Mode 2*,
the 10-line `skills/review/resume-prompt.md` and the parts of `instruments/ccfleet` that keep a
pass's claim, worktree and log.

**Why it earns a review.** The paragraph tells every session what to do when the weekly
allowance runs out mid-pass, the moment the principal's 2026-10-04 commission was written for.
It says it "is what the review drain already does" and points at the skill for the commands. Its
worst failure is **a rule that claims to restate practice but does not**: either it adds a duty
nothing in the drain performs (so a reader trusts a record that is never written), or it permits
a resume the drain forbids (a different reviewer, a thinned finish), which is the downgrade the
paragraph exists to stop. Both are silent: no test compares doctrine prose with the skill or the
tool, and a pause happens only when a limit hits, a path normal use rarely takes. The two
edited lines above it state what of `430/010` is built; an overclaim there reads as done work.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5) and its workers, which
  landed `3b251fb6` (`method: write five short rules children asked for, test the rebuild
  hint`), per the item's 2026-12-14 note. The orchestrator confirms the author from the item's
  history before spawning, and bars any other session it finds there.
- **Authors of the lines the delta edits:** queue run `78ca9153` (slice 1, the budget paragraph)
  and queue run `08cd3b95` (slice 2, the whole-process list and the line that pointed forward to
  the pause), with their workers.
- **Who wrote this brief:** this brief-writer (transcript id `60e76294`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`60e76294`); queue runs
  `4817868d`, `78ca9153` and `08cd3b95`, every worker they started and everything they started
  or instructed; the session that started this brief-writer (below).
- Started by: 5ec7b52c
- **Not barred, disclosed:** the 2026-12-13 pass on slices 1 and 2 (orchestrator `2d02e212`,
  started by drain session `0c4e71bc`, Fable reviewer). They wrote none of this delta, so rule 4
  does not bar them, but they formed findings on the paragraphs around it. A fresh spawn is the
  default; one of them taking this pass says so in the verdict.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch
  prompt (the item number, the method, landing steps, where the held sibling goes, and one line
  of the item quoted as the words that make the review owed). It carried no framing of the
  delta. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo). The spawn prompt carries no
  cost, budget or time-left words (`skills/review/orchestrator-prompt.md`).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; one earlier fleet brief above its
  verdict divider, for house form; **the item `430/010` whole, including each build session's
  note and its stated reason for not queuing a pass on this part; `160/1490` whole, including
  the 2026-12-13 verdict's summary (finding tags and one-line gists); `160/1630` whole**;
  `REVIEW.md` § *Whether work earns a review at all* and the budget, pause and whole-process
  paragraphs; `skills/review/run.md` § *Mode 2* and its four rules; `resume-prompt.md`; and, by
  a plain `git show` before it read the delta body-free, **the message body of `3b251fb6`** (a
  one-paragraph list of the five rules it writes). It opened no verdict file. Its harness also
  loaded user-level instruction files holding private context this brief does not carry.
  Everything evaluative it formed is in the held sibling.

## The acceptance test

The principal's words, quoted verbatim in the paragraph above the delta (`REVIEW.md`, *Budget
decides how many reviews run and when, never how a review is run*), are the commission. His
2026-10-04 words, as that paragraph quotes them:

> Remember that review work / sessions are never allowed to down grade
> the integrity or quality of the review process to meet a budget.
> Quality is more important than cost.
> If we run out of budget then we will resume the work when the budget
> replenishes

The item's statement of part (d), which is the filing session's reading and not his: "the
resume path: how a pass that stops at the cap is recorded and picked up, so pausing is the easy
route." Judge the work against his words first, then against:

- `REVIEW.md` rule 2 (an earlier reviewer's account is barred to the next reviewer) and rule 4
  (who may run and resume a pass, on which tier);
- `skills/review/run.md` § *Mode 2*, which the delta says it restates, and its heading's gate,
  "on the principal's word only";
- V1 (no claim stronger than its evidence), V3 (a changed rule swept to every mirror site) and
  V4 (one fact, one home) of the standing checklist.

## What the work is

One commit, **`3b251fb6`**, and only its `docs/method/REVIEW.md` hunks: two edited lines of the
budget paragraph (what of `430/010` is built; where the whole-process list sits) and the new
paragraph **A pass the allowance cuts off is recorded as paused, not failed and not finished**,
with its four bullets and closing pointer. The commit's other files carry other rules (in
`CONCURRENCY.md`, `EVIDENCE.md`, `RECORD.md`), a test in `tools/test_board.py` and board files;
they are not this pass's subject.

First confirm your tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 3b251fb6 HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit 3b251fb6 --path docs/method/REVIEW.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: the commit also edits this pass's board item, barred until
phase 2.

**Later commits on the delta path.** `git log --oneline 3b251fb6..HEAD -- docs/method/REVIEW.md
skills/review/run.md skills/review/resume-prompt.md` listed three at `9802c7f2`, the HEAD this
brief was written at: `39c5dde3`, `f8f1da65` and `8e0ae587`, each in `REVIEW.md`. `git log -L`
over the budget, pause and whole-process paragraphs shows none of them touching those lines. They
are out of scope except where they change, undo or contradict a line this delta wrote. Attribute
every line you judge (`git blame`) and say in your scope line which later commits you met.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. Of `430/010`'s guards in code, "only `ccfleet`'s is built"; the wording, the definition and
   the pause are written.
2. A pass the allowance cuts off is "recorded as paused, not failed and not finished", and
   "stopping has to be the easy route, or the thin review becomes it."
3. Each of the four things "is done at the time, since the limit gives no warning."
4. "The reviewer writes as it goes, into its own log and then the brief, so what it had found
   survives the cut."
5. "The claim, the worktree and the log stay. The item gets one dated line: paused, at which
   act, and which reviewer holds it. No verdict is written, and nothing found so far is reported
   as the pass's result."
6. "The same reviewer carries on, from its own transcript and log, once the allowance is back
   and the principal has said to finish what was started. A fresh reviewer, or a lesser model,
   is a new pass and not a resume."
7. "A pass that had formed nothing is released instead: both its claims come off, the board line
   says why, and it goes back in the queue whole."
8. "This is what the review drain already does; `skills/review/run.md` § *Mode 2* holds the
   commands and the edge cases."

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** Claim 8 holds line by line: every duty in the four bullets is performed today by the
  drain skill, the pass or resume prompts, or `ccfleet`, and none of them does something the
  paragraph forbids. Name, for each bullet, the file and line that performs it, or the gap.
- **A2.** "Formed nothing" (claim 7) is the same test as Mode 2's "almost nothing" (no
  `ACT 1 SAVED`, no act 1 in the brief, no candidate finding in the log), and the two cannot be
  read to release a pass the other would resume.
- **A3.** A paused pass is never read as finished, as failed, or as running for ever: the
  review plan, the queue and `ccfleet status` each show it as paused and resumable. Probe with
  the plan's and the queue's reading of a claimed item that carries the dated line the paragraph
  describes.
- **A4.** "A fresh reviewer, or a lesser model, is a new pass" agrees with the rest of
  `REVIEW.md`: the degraded-pass top-up paragraph, rule 2's bar on an earlier reviewer's account,
  and the whole-process list beneath; and it does not leave a pass whose reviewer cannot be
  reached with no route but the principal.
- **A5.** "Once the allowance is back and the principal has said to finish" is the same gate as
  Mode 2's "on the principal's word only", neither wider nor narrower.
- **A6.** Claim 1 is accurate at the delta's commit and at HEAD: what `ccfleet` builds against
  `430/010` (the `told=` reading on a pass's `END` line) exists and is tested, and nothing else
  of the item's guard candidates is built.
- **A7.** The paragraph is the only home of these rules, or its mirrors agree (V3, V4): the
  review skill's compressed lines ("stop at a safe point and record the pause"), `ECONOMICS.md`,
  the child template's `ECONOMICS.md`, and anything the rule reaches in children.

## Scope

The widest the work admits: intent, decisions, assumptions, wording, the skill and tool it says
it restates, and live behaviour where it can be exercised read-only. The lenses organise it; they
do not bound it. Anything not named a non-goal is in scope, and a non-goal that fences off the
risk is a finding.

**Non-goals:** the budget paragraph and the whole-process list beyond the two lines this delta
edits (reviewed on 2026-12-13 under `160/1490`, whose findings await the principal's rulings);
`ccfleet`'s `told=` guard as code (its author recorded it as not warranted, with grounds; read it
only to test claim 1); the commit's rules in other files.

## The four lenses

1. **Approach & assumptions.** Is recording a pause on the item the right way to make stopping
   the easy route, or does it add a manual step at the one moment a session cannot act (the limit
   has hit)? Is "the same reviewer carries on" right when a reviewer's context may be lost?
   Should this be doctrine at all, or is the skill the one home (V4)?
2. **Correctness & quality.** Re-drive claims 1–8 against the files they rest on. For each
   bullet, show where it is done, or show it is not. Read Mode 2 and `resume-prompt.md` for any
   case the paragraph states differently (the pass that had written act 2; the reviewer that
   cannot be reached; a fold).
3. **Completeness / harvest.** What a pause owes that the paragraph leaves out (a resume cut off
   again; a pass paused across a new pointer widening; who may release a pause the principal
   never resumes). Whether the edited forward-pointer line now reads true.
4. **Security & privacy**, mandatory: a doctrine paragraph has no code surface; say so in one
   line with grounds. At design altitude, check whether keeping the claim, worktree and log
   leaves held-back or private material on disk past its use, and whether the dated item line
   could name a reviewer or a path in this public repo. `/security-review` cannot reach markdown;
   weigh a clean pass over it as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-12-20 UTC, at HEAD `9802c7f2`,
from the worktree root unless stated, under `nice`, with Python 3.14.6; its results are in the
held sibling. Read exit codes explicitly, and check `uptime` first.

```
cd instruments && nice -n 10 python3 -m unittest test_ccfleet.ToldWords \
  test_ccfleet.ToldOnTheEndLine test_ccfleet_status.Told; echo "exit=$?"; cd ..
python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1638-paused-pass-recorded-not-failed-cold.md \
  --commit 3b251fb6; echo "exit=$?"
```

The first line re-drives claim 1's built guard. The last is the reviewer's checklist: work
through what it prints.

**Live, read-only:** `instruments/ccfleet status` and the review plan's reading of the queue, to
see how a claimed pass with no verdict is shown. **NOT RUN, and not to be run:** a real
`ccfleet resume`, `pass` or drain; any write to a claim, a worktree or a review log outside your
scratchpad. Say in the verdict what each would have shown and why it was not run.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why. No push,
  no write to GitHub, no write to any child.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Child repos are read-only and reported by count only, never by name or path.
- Never run an installed tool by bare name from `PATH`: run `instruments/<x>` from your worktree.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict and brief in `docs/reviews/` (the 2026-11-29 brief on slices 1 and 2 with its
2026-12-13 verdict, the withdrawn 2026-11-01 design brief on this item, and any brief that names
`3b251fb6`), the message body of `3b251fb6`, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (`160/1490` and `160/1630` included),
and this pass's board item beyond its first two lines, since its notes carry each build
session's account. The principal's commission on that item is quoted in the paragraph above the
delta; you need nothing else from it before phase 2.

The held sibling,
`atelier--2026-12-20-1638-paused-pass-recorded-not-failed-cold.deferred.md`, is kept outside the
tree and released to you once your findings are committed.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/430-review-quality-is-never-traded-for-budget-mike-commissioned \
  "paused|almost nothing|ACT 1 SAVED|FINISH_WORDS|resume"
```

(The two folder exclusions are wider than the files listed above; that is on purpose, as both
folders hold the authors' notes on this work.) `--include-barred` only with disclosure in the
verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor
   and the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered `RPA1`… , each with its evidence and a counselled fix, below a divider in
   this file. Commit them. That commit is the point after which deferred material may be read.
3. Phase 2: open the barred items, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed
   at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3), naming each finding's class as § *When a finding is fixed before
   use* asks. Record your method beside the findings: what you examined, in what order, for which
   check, each with its exact command or file and line and its result, and what you left out and
   why. The findings are the principal's to decide (rule 3).
