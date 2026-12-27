# Cold pass — a pass the allowance cuts off is recorded as paused (`430/010` part (d)), and the two edited lines above it

**Status: RUNNING 2026-12-27 UTC — act 1 (phase 1) written by the reviewer below the divider;
act 2 waits on the orchestrator's release. Provisional verdict: Not ready to use (1 MAJOR, 5
MINOR, 3 NOTE). The principal approved the pass as part of the review drain he ordered on
2026-12-27 UTC; it was queued from 2026-12-20 UTC until then.**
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

---

## Verdict, act 1 (phase 1): the reviewer's own findings

Written 2026-12-27 UTC (`date -u`: 2026-12-27T14:10:16Z when the text was begun), before the held
sibling, the board item's notes, the session log, any prior verdict or the body of `3b251fb6`
was opened. Everything in this act was formed from the delta, the files it says it restates, the
tool, and read-only live reads.

**Provisional verdict: Not ready to use**, for one MAJOR (`RPA1`). Tally: **1 MAJOR, 5 MINOR,
3 NOTE**. The MAJOR is narrow: one sentence of the paragraph describes a record that nothing
writes, and the paragraph's closing claim and the two edited lines above it rest on that
sentence. The three rules that protect a review's quality at a pause (no result from a part-run
pass; the same reviewer or a whole new pass; a pause is neither a failure nor a finish) agree
with what the drain does and can be relied on. The verdict word judges the work, not the review
(`REVIEW.md` § *The lifecycle*, step 3).

### Provenance (rule 4; V7)

- **Reviewer:** a fresh session started for this pass alone. **Model, as I find myself running:**
  `claude-fable-5-2` (the harness names it Fable 5.2). That is the review tier, so I carried on.
- **Spawned by** the per-pass orchestrator, headless session `98e20585` (Opus 5.5, off-tier),
  which was started for this pass by drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. By its
  own statement the orchestrator holds the context partition, commits the records, forms no
  finding and writes no severity; neither it nor the drain session was started or instructed by
  a barred session, and neither wrote the brief or the work.
- **Barred set, as the orchestrator chose it:** the brief's (brief-writer `60e76294`; queue runs
  `4817868d`, `78ca9153`, `08cd3b95`, their workers and everything they started or instructed;
  `5ec7b52c`), plus queue run `7191800f` from the board item's history.
- **Approval:** the principal approved this pass as part of the review drain he ordered on
  2026-12-27 UTC (the orchestrator's words are in the spawn prompt below). The board claim is
  commit `173554d4`.
- **Not one of the 2026-12-13 pass's sessions:** I am neither `2d02e212`, `0c4e71bc` nor that
  pass's reviewer; this is the fresh spawn the brief calls the default.
- **My review worktree** is named `atelier-430-010-1342` (its path is `<WORKTREE>` below). It was
  read-only to me except for this file. HEAD pinned at
  `173554d4cf2282bdafc0ed00a221db0ee2ed5802`.
- **What the orchestrator told me:** its spawn prompt, whole and verbatim, with the barred-set
  choice inside it. **Each absolute path is replaced by a named placeholder** (`<WORKTREE>`,
  `<BRIEF>`, `<REVIEW_LOG>`) because this repo is public; nothing else is changed. It carries no
  question about the delta, no pointer to where a risk lives and no request about a finding. The
  release message is added in act 2.

~~~text
You are the cold reviewer for one review pass: board item `atelier:430/010`, part (d), the paused-pass paragraph in `docs/method/REVIEW.md`.

**Who you are and where.** Your worktree is `<WORKTREE>` (a public repo, `mike548141/atelier`). Use absolute paths and `git -C "<WORKTREE>"` everywhere; never `cd` (where the brief's own command lines use `cd` or relative paths, run the equivalent with absolute paths, e.g. `--root "<worktree>"`, or a subshell `( cd "<path>" && ... )` if a tool needs its cwd). Double-quote every path you put in a shell command. Your brief is `<BRIEF>`. Read the brief in full first and follow it, with `docs/method/REVIEW.md` for the verdict shape. The brief's Status line still says the pass waits on the principal's approval of the review tier; that approval has now been given (below), so update the Status line as you work.

**Start-up reading.** Skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read order says: the log is on the barred list (REVIEW.md rule 2), and the brief says so too. Honour every other bar in the brief's *Deferred reading* section until act 2 is released.

**Provenance (put this in the verdict's provenance).** Review tier: Fable, the newest version, checked at selection. You were spawned by the per-pass orchestrator, headless session 98e20585 (Opus 5.5, off-tier), which was started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The orchestrator holds the context partition, commits the records, forms no finding and writes no severity. Barred set, as the orchestrator chose it: the brief's barred sessions (brief-writer 60e76294; queue runs 4817868d, 78ca9153, 08cd3b95, every worker they started and everything they started or instructed; 5ec7b52c, which started the brief-writer), plus, from the board item's history, queue run 7191800f, which built the `ccfleet` guard that claim 1 rests on. Neither the orchestrator nor the drain session was started or instructed by any barred session, and neither wrote the brief or the work under review. The principal approved this pass as part of the weekly review drain he ordered on Mon 2026-12-28 at about 00:10 NZDT. The board claim landed as commit `173554d4`. Quote in the verdict's provenance what the orchestrator told you: this spawn prompt, the barred-set choice above, the act 2 release message and any resume message, verbatim or as an attached file (REVIEW.md rule 4), so a reader can check that the orchestrator formed no finding. This repo is public: when quoting them, replace each absolute path with a named placeholder (`<WORKTREE>` for the worktree, `<REVIEW_LOG>` for the review log, `<HELD_COPY>` for the held sibling's copy, `<BRIEF>` if you prefer for the brief), and say in the verdict that this was done.

**The model you run as.** State in the verdict's provenance the model you find yourself running as (its exact id). If that is not Fable, stop at once, review nothing, and say so in your reply to the orchestrator.

**The partition.** The brief's held-back sibling was removed from the tree on purpose. Never look for it in git history, other checkouts, scratchpads, temp directories or anywhere else. It will be released to you by message after act 1 is committed.

**The review log.** A review earns trust only if its method can be checked, so keep a running log at `<REVIEW_LOG>` (one path per pass, outside the repo, so it survives a reboot; create the file and its directory if needed). Record in it: each check and its result, with the exact command or file and line; each candidate finding with its evidence and the criterion that decides it; each point checked and not raised. Enough for a third party to re-run the method and reach the same verdict. No secrets or live captures in it. Keep its wording to checks and evidence. It is a fresh log for a fresh pass. Write as you go, not at the end.

**Private while running, open once done.** Until act 2 is saved, no other session reads, edits or comments on the log or steers the review, except on the principal's order or to stop harm. At the fold the orchestrator appends it verbatim to the review under *Review log (reviewer, verbatim; private while the pass ran, opened at the fold)* and deletes the file. If you are ever revived mid-pass, read your own log first.

**What you may write.** The review log, and otherwise only the brief file: act 1 below a `---` divider, an updated Status line, keeping the file's own column width (prose wrapped at ≤ 100 columns), absolute ISO 8601 dates from `date -u`, NZ English. Nothing else in the repo.

**Live systems.** Read-only reads as the review needs them. A verb of unsure effect counts as a write. No live write of any kind: a check that needs one is NOT RUN, with the reason (the brief already names a real `ccfleet resume`, `pass` or drain as NOT RUN). Allowlist fields before printing, because provider reads can carry credentials, and leave no captures in scratch. Run installed tools as `instruments/<x>` from your worktree, never by bare name from PATH.

**Load.** Several passes run at once on this machine and it is heavily loaded. Check `uptime` first. Run any test suite under `nice -n 10`, one suite at a time, single process (no parallel runners), and prefer the targeted tests a finding needs over a whole suite. Slow is fine; do not skip anything because it is slow.

**The whole review.** Every part the brief and REVIEW.md ask for is done in full, in both acts: each file read whole where the brief says to read it, each re-run line run, all four lenses, the standing checklist V1–V7, each load-bearing assumption A1–A7 probed. No part is skipped, sampled or cut short to finish sooner. A part that truly cannot be done is named NOT DONE, with the reason, beside the verdict, never left for a reader to infer.

**What you must not do.** Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live system.

**Public repo.** Refer to orchestrators by session id only; never write a private repo's name or path, an estate fact, a child repo's name, or a home path (see Provenance for the messages you quote).

**Two acts, and how to finish each.**
- Act 1 (the brief's phase 1): your findings (`RPA1`…, after confirming the prefix is free), each with evidence and a counselled fix, your method record and a provisional verdict, written into the brief file below a `---` divider. Then reply to the orchestrator with: the verdict, the tally (by severity), the brief path, and the words "ACT 1 SAVED". Then stop and wait; the orchestrator commits act 1 and sends you the release.
- Act 2 (phase 2, only after the release message): open the barred items and the released held copy (only that one file outside the tree), reconcile per the brief, add any finding formed at reconcile, and close with Sound / Sound with findings / Not ready to use per REVIEW.md, naming each finding's class. Do not fold the sibling's text yourself; the orchestrator folds it verbatim below the verdict. End your reply with the final verdict, tally, path, and "ACT 2 SAVED".

If a pre-commit gate refuses your act 1 text, the orchestrator will message you to fix your own wording; verbatim quotes may be allow-marked but never edited.
~~~

**Reviewer's exposure before act 1 was written, disclosed.** The harness loaded the repo's
`CLAUDE.md` and user-level instruction files holding private context this verdict does not
carry, and a start-of-session snapshot of five recent commit subjects (none on this delta). Of
material that reads as an author's account I met four things, none on the brief's barred list:
the subject line of `3b251fb6`; `CHANGELOG.md` 1035–1038, the delta's own changelog line, read
after my candidate findings were logged; and two board items found by sweep and read whole,
`320/1160` and `320/1080`, each closed with a note by queue run `7191800f` about a neighbouring
change. One count-only `git grep` for the finding prefix touched barred paths and returned a
session file's name with a count; I opened nothing there. No `--include-barred` sweep was run.

### Scope, and the tree I judged

- **Delta:** `3b251fb6`, `docs/method/REVIEW.md` hunks only (22 insertions, 3 deletions), read
  with `tools/coldsweep.py --commit 3b251fb6 --path docs/method/REVIEW.md`. At HEAD the delta is
  lines 1020, 1040–1041 and 1043–1060.
- **Attribution:** `git blame -s -L 1018,1062` gives every one of those lines to `3b251fb6`.
- **Later commits met on the delta path:** `39c5dde3`, `f8f1da65`, `8e0ae587`, all elsewhere in
  `REVIEW.md`; none changes, undoes or contradicts a delta line. No commit since `3b251fb6`
  touches `skills/review/run.md` or `resume-prompt.md`.
- **Finding prefix:** `RPA` is free. `git grep -c -E 'RPA[0-9]'` over `docs/reviews`,
  `docs/roadmap`, `docs/sessions`, `CHANGELOG.md` and `docs/ROADMAP.md` names this brief alone.

### My own load-bearing assumptions (lens 1), named from the delta alone

Named before I read the skill or the tool; each is answered in the findings or the non-findings.

1. "Done at the time" needs someone able to act at the time. → `RPA1`, `RPA3`.
2. A cut-off reviewer's transcript can be resumed, on the same model. → holds; three resumes
   have run and ended DONE (method, check 16).
3. "Which reviewer holds it" on a public board is an id and nothing private. → lens 4.
4. Somebody other than the reviewer can tell that a pass "had formed nothing", although the log
   is private while the pass runs. → `RPA6`; lens 4.
5. The reader knows which two claims "both its claims" are. → `RPA6`.
6. Each bullet has a line somewhere that performs it. → the table below; `RPA1`, `RPA2`.
7. "The principal has said to finish" is one gate, the same as Mode 2's. → `RPA5`.
8. One guard in code, and no other. → `RPA8`.
9. The log lives where a reboot does not clear it. → holds (`instruments/ccfleet` 4231–4246: one
   path per repo and item under the kit directory; this pass's log is outside every repo).
10. The orchestrator and the drain session, cut by the same limit, need no rule of their own.
    → `RPA3`.

### The four bullets against what performs them (A1, claim 8)

| The paragraph's duty | What performs it today | Result |
|---|---|---|
| 1. The reviewer writes as it goes, log then brief | `skills/review/orchestrator-prompt.md` 62–72 (a running log, one path per pass, outside the repo), 79–81, 101–102 | held |
| 2a. The claim, the worktree and the log stay | `orchestrator-prompt.md:34`; `skills/review/run.md` 201–205; `instruments/ccfleet` `ended_hooks` 4210–4228 and `resume` 4379–4384; test `test_a_cut_off_pass_keeps_its_claim_and_its_worktree` | held, tested |
| 2b. The item gets one dated line: paused, which act, which reviewer | nothing, in any file | **gap: `RPA1`** |
| 2c. No verdict is written; nothing found so far is reported as the result | `ccfleet` `harvest` 1727–1780 never counts a cut-off pass as clean; no line tells the orchestrator what its `VERDICT:` line says at a cut | **partly: `RPA2`** |
| 3a. The same reviewer carries on, from its transcript and log | `run.md` 322–328; `skills/review/resume-prompt.md:4`; `ccfleet` `resume` 4312–4385 | held; run three times live |
| 3b. Once the allowance is back and the principal has said to finish | `run.md` 299 and 351–356; `resume-prompt.md:1` | held; worded wider here: `RPA5` |
| 3c. A fresh reviewer, or a lesser model, is a new pass | `run.md` 336–338 says neither is ever handed the pass | **differs: `RPA4`** |
| 4. A pass that formed nothing is released: both claims off, the line says why, back in the queue | `run.md` 301–321; `ccfleet` `set_aside_stale_log` 4249–4260; one real instance on the board (`320/1080`) | held; the test is worded differently: `RPA6` |

Does the drain do anything the paragraph forbids? Two things come close. A pass whose act 2 is
already written is finished by a fold run by another session (`run.md` 338–349): no review work
is left, so "the same reviewer carries on" is not broken. And one real cut-off reported act 1's
verdict word and tally: `RPA2`.

### Findings

Each is the principal's to decide (rule 3); nothing is applied by this pass. Classes are
provisional until act 2 (`REVIEW.md` § *When a finding is fixed before use*).

#### `RPA1` (MAJOR) — the item's dated "paused" line is written by nothing

**What the paragraph says.** `REVIEW.md` 1050–1052: "The item gets one dated line: paused, at
which act, and which reviewer holds it." Line 1059: "This is what the review drain already
does". Its heading says the pass "is recorded as paused". Lines 1020 and 1040–1041, edited by the
same delta, move the pause from owed to written: before, "how a paused pass is recorded and
picked up, and what a guard can enforce, remain owed"; after, only "what a guard can enforce
remains partly owed".

**Evidence.**

1. *No file performs it.* At a usage limit the orchestrator is told to "stop at once, leave the
   claim and the worktree as they are" and put "at act N" and the reviewer's agent id "in NOTES"
   of its final output (`orchestrator-prompt.md:34`): a line in a result file under the drain's
   kit directory, outside every repo. `run.md` Mode 1 step 4 (193–205) keeps the claim, worktree
   and log and writes nothing to the item; § *Close* step 4 (410–418) leaves a `[~]` item as it
   is when its pass "is held for Mode 2"; `resume-prompt.md:10` says the same as the pass prompt.
   A sweep for the word (`coldsweep -i '\bpaus(e|es|ed|ing)\b'`, 30 hits) finds it as a state of
   a review pass only in `REVIEW.md`, `ECONOMICS.md:433`, `skills/review/brief.md:71`, a census
   row and the delta's changelog line: nowhere in `run.md`, the three prompts, `plan.md`, the man
   page, or `tools/board.py`, and in `instruments/ccfleet` only of the governor (92, 2715).
2. *The tool writes no board.* `ccfleet` keeps the claim, writes a result file and an `END` line,
   and calls `queue.ended` (4210–4228). It has no "paused" class: `status` shows a cut-off pass
   under "ended with no result" or "to look at", and only inside its window (4856–4897,
   5021–5053).
3. *Live, two of two.* The drain kit's `END` lines show two passes that ended
   `BUDGET EXHAUSTED`, both in one private child, cut at 2026-12-13T21:51:07Z (the day before
   this delta landed) and at 2026-12-20T20:33:42Z (six days after). Each was resumed the same day
   and ended DONE. In that child's history, each board item has no commit between its claim and
   its fold, and no added line matching "paus": the state went `[~] ⏳` to `[ ] 🎯` with nothing
   between. The act and the agent id were recorded, in the kit-local result file's NOTES.
4. *Nothing could read the line if it were written as described.* Probe, in scratch: a synthetic
   board with a claimed item, a second carrying the paragraph's dated line in its body, and a
   third carrying the existing claim-line breadcrumb (`docs/roadmap/README.md` 40–43;
   `CONCURRENCY.md` 914–917). `tools/board.py --rebuild` renders the first two identically,
   `- [~] ⏳ (claimed 2026-12-27-1400, wt: …)`, and only the third shows anything:
   `- [~] ⏳ (claimed 2026-12-27, wt: probe-c · at: paused at …)`. Live, `ccfleet plan --json`
   lists 62 briefed and 63 owed reviews and omits both atelier items claimed at this moment
   (this pass and a sibling's): its rows carry no claim or pause field, so a paused pass and a
   running one are the same absence. `run.md` 313–315 says so of a claim left on the board:
   "every later plan reads the review as running and never offers it." The one other reader, a
   fleet sweep, tells a kept pass by its worktree and the queue's claim
   (`skills/fleet/worker-prompt.md:14`), never by a line on the item.
5. *The cost of a board claim that says the wrong thing is on record.* `320/1080`: two passes cut
   by a limit were released in the queue but kept `[~]` on the board, "so the adopter's queue
   read both as claimed for a week and the next plan could not offer two owed passes".

**Why it is the MAJOR.** It is the failure the brief names as the worst: a duty nothing performs,
so a reader trusts a record that is never written. It is also the one place the principal's
"we will resume the work" depends on memory: the list of passes waiting on his word exists only
in the queue's private claims and a kit directory. The house rule is that doctrine is "extracted
from real, decided practice — never invented to fill a heading" (`00-APEX.md`); this sentence was
written as practice and is not. Two child repos already carry "recorded as paused" onward in a
pin-bump summary (count only).

**Counselled fix (two honest routes; his choice).**
- *Build it, where something can still act.* The drain session writes it when it reads each
  result (`run.md` Mode 1 step 4), or the orchestrator does in its usage-limit rule when it is
  still able to write (it was, both times: `RPA3`). Use the shape the board already has and the
  index already shows: extend the claim line in place, `· at: paused <date>, act N, reviewer
  <agent id>`, ids only in a public repo. Have `/atelier:review plan` list held passes as
  "paused, waiting on his word". Then the sentence is true.
- *Or strike it and say what is true:* the pause is recorded by the kept claim and by the pass's
  result (`RESULT: BUDGET EXHAUSTED`, the act and the agent id in its NOTES); the board shows such
  a pass as claimed.
- Either way, until it is built: put "how a pause is recorded" back among what is owed on lines
  1020 and 1040–1041, and narrow line 1059 to the bullets the drain does perform.

**Class (provisional):** an issue. The failure is shown happening, by sweep and by two live
instances. It is also of the silent kind: the board reads the same either way.

#### `RPA2` (MINOR) — nothing stops a part-run pass's findings being reported as its result

**Evidence.** The pass prompt's final output is `VERDICT: <verdict + tally, or n/a>`
(`orchestrator-prompt.md` 104–110); its usage-limit rule (line 34) and `resume-prompt.md:10` say
what to keep and what RESULT to give, not what the `VERDICT:` line holds. Live: of the two
`BUDGET EXHAUSTED` results in the drain kit, the 2026-12-13 one wrote `n/a`; the 2026-12-20 one,
cut at act 2, wrote a verdict word and a full tally by severity, marked "act 1 only" (read by me
to classify it, not copied here). `ccfleet` reads only the RESULT word, so neither was *counted*
as a finished pass (`harvest` 1727–1780; the re-run tests pass). The paragraph's "No verdict is
written" also sits oddly beside a pass cut after act 1, whose brief file already holds a
provisional verdict.

**Why it matters.** A part-run pass's tally in a result line is what a status update or a close
report copies. The label was honest this time; nothing makes it so.

**Counselled fix.** In both prompts: at `BUDGET EXHAUSTED` the `VERDICT:` line is `n/a` and
`RULINGS OWED:` is none. In the paragraph: "No verdict is written at the pause; an act 1 already
in the brief is provisional and is not reported."

**Class (provisional):** an issue (one live instance), low harm.

#### `RPA3` (MINOR) — "each is done at the time" is untrue of two of the four

**Evidence.** Lines 1045–1046 say of all four things that "each is done at the time, since the
limit gives no warning". Bullet 3 says itself that it happens "once the allowance is back".
Bullet 4's release sits under Mode 2's heading, "after the reset, on the principal's word only"
(`run.md` 299), and needs the reviewer's transcript read first (301). For bullet 2's item line:
when the account's limit is reached "every session stops at once … and none of them can notice
when the budget comes back" (`instruments/cclimitwatch` 4–6; `210/670` measured ten such stops,
"all headless passes"), so no session can write anything at the time. When the limit is the
review tier's own, an off-tier orchestrator can: both live `BUDGET EXHAUSTED` ends have `rc=0`
and a shaped final output.

**Why it matters.** The sentence is the paragraph's reason for its design, and it tells a
stopped session to do things it cannot.

**Counselled fix.** "The first two are in place before the cut, because the limit gives no
warning; the last two happen once the allowance is back." Any record that needs a hand at the
cut names whose hand (`RPA1`).

**Class (provisional):** a risk (wording; no failure shown beyond `RPA1`'s).

#### `RPA4` (MINOR) — "a lesser model is a new pass", and the unreachable reviewer unsaid

**Evidence.** Line 1054–1055: "A fresh reviewer, or a lesser model, is a new pass and not a
resume." A lesser model is never a pass of any kind: rule 4, 271–273 ("A session that cannot
honour the bar **stops**"), and the list twenty lines below, 1074–1076. Mode 2 is stricter than
the sentence on both halves: "If the reviewer cannot be reached, the pass reports FAILED; it is
never handed to a replacement reviewer or a lesser model, and the claim, worktree and log stay
for the principal's word" (`run.md` 336–338), and a pass holding an act 1 or any candidate
finding "is never un-claimed and its log never withdrawn" (305–307). A new pass over a paused one
that holds findings is, in `REVIEW.md`'s own terms, a pass "abandoned half-finished": withdrawn
under a banner naming who rejected it, its findings dying with it (619–633). The sentence names
the new pass and none of that. It agrees with the top-up paragraph (650–671: a top-up reads an
earlier *verdict*, and a paused pass has none) and with rule 2 (`ccfleet` sets a stale log aside
when a new pass takes the claim, 4249–4260).

**Why it matters.** The reviewer that cannot be reached is the likeliest hard case of a pause,
and the one where a session is tempted to substitute. Read alone, the sentence offers a route
(start it as a new pass) that Mode 2 closes to everyone but the principal.

**Counselled fix.** "A lesser model is never a pass. A fresh reviewer is a new, whole pass, and it
replaces a paused one only on the principal's word: the paused pass is then withdrawn (*A pass
that is not accepted is withdrawn*), and its log and act 1 are never handed on (rule 2). A pass
whose reviewer cannot be reached reports FAILED and waits for him."

**Class (provisional):** a risk.

#### `RPA5` (MINOR) — the resume gate is worded wider than Mode 2's

**Evidence.** The paragraph: "once the allowance is back and the principal has said to finish
what was started". Mode 2: the word is "from his words for this reset", given on each call and
never kept standing, because "a kept value fills every later prompt as if he had said it again"
(`run.md` 351–356); the example config keeps none and the test that says so passes
(`test_the_example_keeps_no_standing_finish_word`). The paragraph has no "for that reset", and
sits 26 lines under his own standing sentence, "If we run out of budget then we will resume the
work when the budget replenishes" (1027–1028), which a reader can fairly take as the word
already given. The same file says approval is "a separate setting" (269–270) and the skill calls
tier approval "the adopter's setting" (`run.md` 33–39); here a gate is stated for every adopter
with nothing of his quoted for it. The gate is not narrower than Mode 2's in any case I could
construct.

**Counselled fix.** "…and the principal has said, for that reset, to finish what was started (a
standing word does not count)." Then either quote the words of his the gate rests on, or mark it
as the adopter's setting, as tier approval is.

**Class (provisional):** a risk.

#### `RPA6` (MINOR) — two homes for one rule, neither stamped, already differing

**Evidence.** `REVIEW.md` 1043–1060 and `run.md` 299–359 each state the pause rules in their own
words. `PROPAGATION.md` 1199–1216: independent statements of one rule are the defect; a copy is
legitimate only when "marked as a copy, naming its canonical source". The paragraph says Mode 2
"holds the commands and the edge cases", which names a neighbour, not which of the two governs.
The differences found in one pass: the item line (`RPA1`); the lesser model (`RPA4`); the gate
(`RPA5`); and two more.
- *"Formed nothing" against "almost nothing"* (A2). Mode 2's test is three-part: no
  `ACT 1 SAVED` in the transcript, no act 1 in the brief, and a log that "holds no candidate
  finding, only the opening reads" (`run.md` 301–307). Constructed case: a reviewer cut after
  its re-run lines and a dozen logged checks, with nothing yet raised. It has "formed nothing",
  so the paragraph releases it; its log holds more than the opening reads, so Mode 2 does not
  call it "almost nothing". The other way: a finding formed in the transcript and not yet in the
  log has been "formed", yet passes all three of Mode 2's parts. The two tests can release a
  pass the other would resume. The cost is budget and lost checks, not quality.
- *"Both its claims"* is defined only in `run.md` 309–315 (the queue's claim and the board's
  claim line). A reader of `REVIEW.md` alone, or an adopter with no queue, cannot tell which two.

**Counselled fix.** Pick the home. My counsel: `REVIEW.md` keeps the three rules that define a
downgrade at a pause and is canonical for them; Mode 2 is the procedure and cites it; the
paragraph borrows Mode 2's release test by reference instead of restating it, and says "every
claim it holds (in a drain, the queue's and the board's)".

**Class (provisional):** a risk.

#### `RPA7` (NOTE) — the paragraph covers a drain's pass only

Line 1037–1040: "the session facing an empty allowance stops at a safe point and records the
pause … defined next, after how a pause is recorded". `skills/review/brief.md` 70–71 sends a
brief-writer to the same paragraph. What follows speaks of "the claim, the worktree and the
log" and "both its claims": a drain's nouns. A brief-writer the limit cuts off, and a pass run by
hand (`brief.md` 151–196 names no claim pair, log path or limit handling), find no "how" there.
**Counsel:** one sentence sending every other session to `CONCURRENCY.md` § *Surviving an
interrupted session* (the claim-line breadcrumb) and to `AUTONOMY.md`'s "Name it … keep what a
resume needs: the item, the agent, how far it got" (237–241).

#### `RPA8` (NOTE) — "only `ccfleet`'s is built" names no guard

Line 1020. What exists: the `told=` reading (`instruments/ccfleet` 133–142, 1805–1909), present
and tested at the delta's commit and at HEAD (11 tests, OK). It "changes no exit code, RESULT or
end: a thing to look at". Two tests also pin the prompt's wording of the rule
(`tools/test_subject_skills.py` 609 and 680; the first dates from `c787a391`, before the delta)
and are not counted. The line is not an overclaim on what I can see; it is unspecific where one
clause would do. **Counsel:** "only `ccfleet`'s `told=` reading is built; it names a pass and
refuses none". Whether the item's own list of candidates agrees with "only" is an act 2 check.

#### `RPA9` (NOTE) — two cases a pause can meet that neither home covers

- *A newer review-tier model is released while a pass is paused.* Rule 4 (259–268) says reviews
  run on "the newest model there is"; the paragraph says the same reviewer carries on. Tier is
  "checked at selection", and a resume is not a selection, so the likeliest reading is that the
  old reviewer finishes; nothing says so.
- *A pause nobody ends.* The claim, worktree, held sibling and log wait "for the principal's
  word" with no line that asks him for it: the drain's rule 1 puts owed asks on the item, and a
  paused pass gets none (`RPA1`).

**Counsel:** a line each, or a recorded decision to leave them until one happens.

### The brief's assumptions, one by one

- **A1** — fails in one duty and is thin in another: the table above; `RPA1`, `RPA2`.
- **A2** — fails as worded: the two tests can part (`RPA6`); harm is cost, not quality.
- **A3** — fails. The board index, the plan and `ccfleet status` each read a paused pass as a
  running one or not at all (`RPA1`, evidence 2 and 4). It is not read as finished or as failed:
  `harvest` never reads a cut-off pass as clean, and the re-run tests hold that.
- **A4** — holds against the top-up paragraph and rule 2; does not hold against the tier's stop
  clause; and Mode 2 does leave the unreachable reviewer with no route but the principal, by
  design, which the paragraph does not say (`RPA4`).
- **A5** — the same gate in intent, wider in words (`RPA5`).
- **A6** — holds on everything visible before act 2 (`RPA8`); the item's candidate list is
  checked in act 2.
- **A7** — the mirrors agree and none contradicts: `ECONOMICS.md` 168–183 and 429–437,
  `brief.md` 67–74, the child template's `ECONOMICS.md` 52–55, `AUTONOMY.md` 237–241, the
  changelog line, and two of thirty child repos (count only) that carry a one-line summary. But
  the paragraph is not the only home (`RPA6`), and the copies carry `RPA1`'s claim onward.

### The eight claims

1. "Only `ccfleet`'s is built": true on what I can see; unspecific (`RPA8`).
2. "Recorded as paused, not failed and not finished": not failed and not finished hold in the
   tool; "recorded as paused" does not hold anywhere a repo reader can see (`RPA1`). "Stopping
   has to be the easy route" holds, and for a better reason than the paragraph gives: a stopped
   session has to do nothing, because the launcher keeps the claim, the worktree and the log on
   any unclean end.
3. "Each … is done at the time": untrue of bullets 3 and 4 (`RPA3`).
4. "The reviewer writes as it goes": performed by the pass prompt. Holds.
5. Claim, worktree and log stay: holds, tested. The dated line: `RPA1`. No result reported:
   `RPA2`.
6. The same reviewer carries on: holds, and has run three times. The gate: `RPA5`. The new-pass
   sentence: `RPA4`.
7. Release of a pass that formed nothing: holds as practice (`320/1080`); the test's wording
   differs (`RPA6`).
8. "This is what the review drain already does": true of five duties in the table, untrue of
   one, thin in one (`RPA1`, `RPA2`).

### The four lenses

1. **Approach and assumptions.** Recording a pause on the item is the right instinct (the board
   is the one durable record every session and the principal read) and the wrong mechanism as
   written: it is the only one of the paragraph's steps that needs a hand at the cut, and it has
   none. What makes stopping easy today is that it asks nothing of the stopped session. "The same
   reviewer carries on" is right, and is real: the reviewer is its transcript and its log, and
   both survive. Where they do not, the pass fails and waits for the principal, which the
   paragraph should say. Should this be doctrine at all? Yes for the three rules that say what a
   downgrade is at a pause; the mechanics belong to the skill (`RPA6`).
2. **Correctness and quality.** The table and claims above. Mode 2 cases the paragraph states
   differently: the pass with act 2 written (a fold; not contradicted); the unreachable reviewer
   (`RPA4`); the release test (`RPA6`).
3. **Completeness.** A resume cut off again is covered (`resume-prompt.md:10`: stop, keep, report
   `BUDGET EXHAUSTED`). A change to the subject while a pass is paused is covered by *One open
   pass per subject* (a briefed pass pins its delta, so the change opens a new pointer). Not
   covered: `RPA7`, `RPA9`. The edited forward pointer reads true as to order and over-promises
   as to reach (`RPA7`).
4. **Security and privacy.** A doctrine paragraph has no code surface: nothing parses input,
   holds a secret or grants access. `/security-review` cannot read markdown, and the only
   pending change in my tree is this brief, which that scanner must never be run over; it was
   not run, and a clean pass would have weighed as nothing. At design altitude: the kept
   worktree, held sibling and log stay user-local, outside every repo, and are published only at
   the fold, as for any pass; a pause adds time on disk, not reach, though nothing bounds that
   time (`RPA9`). The log stays "private while running" through a pause, and Mode 2's release
   test needs it read; Mode 2 runs on the principal's word, which is the exception the privacy
   rule allows. The dated line, if built, must name the reviewer by agent or session id only in a
   public repo, never a worktree or log path (folded into `RPA1`'s fix). No finding of its own.

### The standing checklist

- **V1** — `RPA1` (a record claimed that nothing writes), `RPA2`, and line 1059's "already does".
- **V2** — the delta records no "live-proven" line; its two claims of fact about practice
  (claims 1 and 8) were re-driven, not read: the brief's test line, six further targeted tests,
  the per-bullet table, and live counts.
- **V3** — swept (A7 above): no mirror contradicts the paragraph.
- **V4** — `RPA6`.
- **V5** — `RPA3`, `RPA4`. Cross-references, each checked for the rule it reaches:
  `skills/review/run.md` § *Mode 2* exists at line 299 and holds the resume command, the release
  test, the two claims, the unreachable reviewer and the fold; `430/010` resolves to the board
  item (first two lines read only).
- **V6** — lens 4 above: discharged with grounds; no finding.
- **V7** — the brief states its spawn provenance (lines 32–73); this verdict repeats it above,
  with the orchestrator's spawn prompt verbatim.

### Points checked and not raised

- The census row REV40 ("The doc says the guards are unbuilt") and a guard-board row in
  `300/020` ("undecided … none chosen") are older than the delta and now out of date: dated
  records, not mirrors that bind.
- "At which act": `REVIEW.md` says "phases" in the list beneath and "second act" in rule 1; the
  prompts say "act". Two words for one thing, no contradiction.
- The fold of a pass whose act 2 is written is run by a session that is not the reviewer: no
  review work is left, so it is not a different reviewer finishing a review.
- A fleet sweep does not reclaim a paused pass's worktree or claim: `worker-prompt.md:14` and
  `sweep.md` 55–66 except "a review drain's kept pass" and a queue claim kept for resume.
- The resumed reviewer's model is checked: `run.md` 329–333 reads the resume's `models=`.
- The log path survives a reboot and is shared by a pass and its resume
  (`test_a_pass_and_its_resume_share_one_review_log_path` passes).

### Re-run lines, and what was not run

| Line | Result |
|---|---|
| `git merge-base --is-ancestor 3b251fb6 HEAD` | exit 0 |
| `coldsweep --commit 3b251fb6 --path docs/method/REVIEW.md` | exit 0; body not printed |
| `nice -n 10 python3 -m unittest test_ccfleet.ToldWords test_ccfleet.ToldOnTheEndLine test_ccfleet_status.Told` (from `instruments/`) | 11 tests, OK, exit 0 |
| `nice -n 10 python3 tools/checklist.py --root <WORKTREE> --brief <BRIEF> --commit 3b251fb6` | exit 0; 7 shared lines, none local; worked through above |
| the brief's `coldsweep` line with its two `--also-exclude` | exit 0; 491 hits over 949 files |
| six further targeted `test_ccfleet` tests (kept claim and worktree, shared log path, resume after the reset, resume's release, no standing finish word, which command fills what) | 6 tests, OK, exit 0 |
| `instruments/ccfleet status --json` (live, read-only) | rc 0; no paused class; this pass not shown |
| `instruments/ccfleet plan --json` (live, read-only) | rc 0; 62 briefed, 63 owed; claimed items absent |

- **NOT RUN: a real `ccfleet resume`, `pass` or drain.** Each is a live write (a session
  started, a claim taken or released). A resume would have shown the same reviewer continued and
  whether any line reaches the item; I read that instead from the `END` lines of three past
  resumes and two past cut-offs and from the items' histories.
- **NOT RUN: writing a paused line to a real board item** to see the queue's reading of it. It is
  a write to a live board. In its place: the scratch probe of `tools/board.py`, the live plan's
  reading of two claimed items, and the reference queue's code
  (`instruments/fixtures/review_queue_reference.py` 138–139: a claimed item is dropped, whatever
  its text says).
- **NOT RUN: `/security-review`**, for the grounds in lens 4.
- **NOT DONE: the adopter's own queue program was not read.** It lives in a private config
  outside this repo. Its reading of a claimed item was observed through `ccfleet plan --json`
  only, so "claimed items are absent because they are claimed" rests on two items and on
  `run.md` 313–315, not on its code.
- **NOT DONE: `docs/ROADMAP.md` was read for this item's rows only**, not whole: it is the
  generated index of every item, and nothing else in it bears on the delta.
- Load: `uptime` before each suite (27.4, then 16.2). Every suite ran alone, single process,
  under `nice -n 10`. `ccfleet status` keeps its own reading caches in the user's config
  directory by design; no claim, queue, worktree, board or other pass's log was written or
  opened. Child repos were read with `git grep` and `git log` only and are reported by count.
  My scratch probe was removed.

### Method, in order

1. `uptime`; `git status` (clean); HEAD pinned; the brief read whole.
2. `merge-base` check; the delta read body-free; my own assumptions written to the log.
3. `REVIEW.md` read whole (1139 lines).
4. `run.md` (448), `resume-prompt.md`, `orchestrator-prompt.md`, `fold-prompt.md`, `SKILL.md`,
   `plan.md` read whole.
5. The brief's sweep; a second sweep for the word "pause" as a pass state.
6. The first candidate findings logged, before any tool code was read.
7. `ccfleet` read where it keeps a pass's claim, worktree and log, resumes, and reports status;
   the `told=` reading; its tests found.
8. The two re-run lines; `git blame` of the delta lines.
9. `CONCURRENCY.md` on release, orphan claims and interrupted sessions; the roadmap README's
   claim grammar; `AUTONOMY.md` on limits; `ECONOMICS.md`, `brief.md`, the child template and
   the census row as mirrors; `PROPAGATION.md` on stamped copies.
10. Live reads: `ccfleet status`, `ccfleet plan`, each with fields allowlisted.
11. The scratch probe of the board index, then removed.
12. Board items `210/670`, `320/1160`, `320/1080` read whole; `cclimitwatch`'s header.
13. Child repos counted for copies of the wording.
14. The fleet sweep's rule for a kept pass.
15. Six targeted tests.
16. The drain kit's `END` lines counted by result; the two cut-offs traced through their items'
    histories and their result files' final-output lines, by class.
17. The finding prefix checked; `CHANGELOG.md` 1035–1038 read last; `00-APEX.md` and `README.md`
    read; open pull requests listed.
18. This act written; its wording checked with the floor's scanners before it was reported.

The running log holds each of these with its exact command and result; the orchestrator appends
it verbatim at the fold.

### Phase 2, not yet opened

The held sibling, the board item beyond its first two lines, `docs/sessions/`, every prior
verdict and brief, the `160` items beyond their titles and the body of `3b251fb6` are unread.
Three checks wait for them: whether the item's list of guard candidates agrees with "only
`ccfleet`'s is built" (`RPA8`); whether any item in the two excluded folders has ever carried a
"paused" line (`RPA1`); and the reconcile against the sibling's questions.
