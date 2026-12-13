# Cold review — a borderline result on the review bar counts as owed (`160/2030`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2030-rule-4-cold-pass-queued-borderline-bar-result.md`
**Status:** ACT 1 WRITTEN, 2026-12-13 — PASS-WITH-FINDINGS, 0 MAJOR, 4 MODERATE, 4 minor, 1 note
(`BO1`–`BO9`), below the divider. Act 2 (the reconcile against the held sibling) has not run.

Briefed 2026-12-06 UTC by a headless Opus 5.5 brief-writer (transcript `8d34a400`), started by a
fleet health sweep (orchestrator session `5ceec9c9`), writing this brief only. Fable-gated: it
runs only in a drain the principal approves.

**Pass type:** doctrine cold pass, per `docs/method/REVIEW.md` rule 4: a change to when a pass is
owed. One paragraph decides, for every session in every adopting repo, which way a bar check
falls when it cannot settle, and so how much review budget the bar lets through.
Self-authored doctrine: findings are recorded and the principal rules on them (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Where it can run:** any checkout of this repo. No live system is read or written.
**Size of this pass:** small: one paragraph of eleven lines in `REVIEW.md` and a six-line
`CHANGELOG.md` entry, but read against the whole of § *Whether work earns a review at all* and
every text that restates the bar. It is never thinned to fit a budget.
**Finding prefix:** `BO` (`BO1`, `BO2`, …).
**Runs beside:** `160/1880`, the briefed and unrun pass on the bar itself
(`2026-11-29-1933-review-bar-and-fix-before-use-cold.md`). A drain may run the two together;
this pass keeps its own verdict and its own prefix.

## Spawn provenance

- **Author of the work under review:** queue run `3649656e` (Opus 5.5, principal-opened by
  `/atelier:work run`) wrote and landed the paragraph inline (`7f144324`, 2026-12-05) and queued
  this pass without taking it. The item it closes, `460/090`, was filed as a hand-up from
  another repo's drain session, whose bar check is the paragraph's grounding.
- **Who wrote this brief:** headless brief-writer `8d34a400` (Opus 5.5), started by the fleet
  health sweep's orchestrator `5ceec9c9`. Neither wrote any part of the subject. **Off-tier for
  review, disclosed: the brief-writer forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing. This brief was written under the rule it
  briefs: the sweep's brief-writing method (`skills/fleet/brief-prompt.md` step 2) says a
  borderline result is owed. Weigh the brief as evidence of the rule in use, not neutral ground.
- **Barred from running or orchestrating this pass:** `3649656e`, its workers and everything it
  started or instructed; the drain session whose bar check is the grounding (`90038f6a`) and
  whatever filed its hand-up; `8d34a400` (this brief's writer) and `5ceec9c9`, which started it,
  with every brief-writer that sweep started.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its
  orchestrator: the item number, a quotation of the item's first line, the house rules for
  writing a brief and where the held sibling goes. It carried no framing of the subject. No
  author session contacted the brief-writer.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): the
  queue pointer `160/2030` whole (its questions for the pass, moved into the held sibling, not
  repeated here); the intent record `460/090` whole (the authors' bar answers and account are
  held back; the principal's words and pick quoted below come from it and from `REVIEW.md`);
  the landing commit read body-free with `coldsweep`; the queue pointer `160/1880` and the first
  60 lines of its brief, and one recent brief, for house form. Its harness also loaded user-level
  and repo instruction files, which hold private context this brief does not carry. Everything
  evaluative it formed is in the held sibling.

## The acceptance test

The principal's words, verbatim, as `REVIEW.md` and the intent record quote them, said of a
brief that a bar check had called "borderline but leans fail":

- 2026-11-30 (his local date), during a weekly drain: *"if its borderline between it meets the
  bar to need a review or not, then run the review"*.
- 💬 His **answer** (a pick from options, so an answer, not a ruling), 2026-12-05, on the one
  reading the paragraph adds beyond those words, that a borderline change may join the
  subject's open pass instead of running its own: *"Keep it (Recommended)"*; the option text he
  picked: *"It matches the existing one-review-per-subject rule, so a borderline change doesn't
  open a second Fable review on the same thing."*

And the words that commissioned the bar this paragraph tips, 2026-11-24, as `REVIEW.md` quotes
them: *"We need to set a clearer bar or definition that work must meet before a fable review is
ordered, I am seeing work that simply should not qualify and I dont know if that is a weak
doctrine or sessions ignoring the doctrine"*.

Judge the paragraph against both sets of words at once: it must make a borderline check run the
pass, as he said, without undoing the bar he commissioned to keep work that "simply should not
qualify" out. A paragraph that keeps his words and reaches past them, or stops short of them, is
a finding.

## What the work is

One commit on `main`, read body-free:

| Commit | Subject | In scope |
|---|---|---|
| `7f144324` | `review: a borderline result on the bar counts as owed (460/090)` | `docs/method/REVIEW.md` (one paragraph, after *The principal's order outranks the test*), `CHANGELOG.md` (one entry) |

First confirm the tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 7f144324 HEAD || echo MISSING
python3 tools/coldsweep.py --root . --commit 7f144324
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff,
and reading is atomic (rule 1). `coldsweep` leaves the board store and the session log out by
default; do not name the queue pointer or the intent record with `--path`. When briefed (at
`d6548244`), `REVIEW.md` had no commit after `7f144324`; `CHANGELOG.md` had later entries by
other work. Judge the paragraph as it stands at your HEAD, in its section, read whole.

**What it was built against.** `REVIEW.md` § *Whether work earns a review at all*: the three
questions, the never-a-pass-of-its-own list, the both-ways test for a narrowing, *One open pass
per subject* and *The principal's order outranks the test*, all themselves under the unrun
`160/1880` pass. This pass reviews the new paragraph and how it sits with them, not those
parts afresh (that is `160/1880`'s work); a defect the paragraph inherits from them, or
creates in them, is in scope.

## The claims the work makes

Extracted from the paragraph and the changelog entry, not evaluated. They are the author's
claims to test, not settled scope. Name your own load-bearing assumptions first (lens 1).

- Where the bar's answers cannot settle whether a pass is owed, the pass is owed.
- An owed borderline change runs its own pass or joins the subject's open pass.
- "Cannot settle" covers a third answer that may or may not hold, and a narrowing whose ways
  of being wrong the session cannot call loud or silent.
- Only a clear fail, defined as a third answer that names what catches the failure, is
  recorded as `review: not warranted` or sent back as not owed.
- The principal's words are quoted; the grounding is a check that, left to itself, leaned
  towards not owed (`460/090`).
- The changelog entry says the same, and names this pass as `160/2030`, beside the briefed
  `160/1880`.

## Scope

The widest the work admits: intent, the decision, its assumptions, the text, and its effect on
the sessions that apply the bar. The lenses organise it; they do not bound it. Anything not
named a non-goal is in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the rest of § *Whether work earns a review at all* and § *When a finding is
fixed before use*, which `160/1880` reviews, except where this paragraph changes how they read
or contradicts them; the fleet commands' own design (`/atelier:fleet`), except as a place the
rule is restated.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Among the places to look: that "cannot settle" is a state a session can recognise in itself
   and will not reach for whenever it would rather not decide; that defining the clear fail
   positively (naming what catches the failure) leaves the never list and the both-ways test
   still deciding something; that the default-to-owed direction is the right one under a weekly
   review budget the principal has said is being eaten; that joining an open pass is a real
   alternative when the open pass is already briefed and its delta pinned.
2. **Correctness & quality.** Does the paragraph do what it says, and only that? Take the 42
   passes the section's own grounding sorted (`460/010` step 1: 35 met, 4 failed, 3 could not
   say) and the dequeue round's judged list under `460/040` (of 45 owed passes, 8 failed the
   bar, 6 folded, 2 could not be told), and say how each failed or undecided case would fall
   under the text as it now stands: does the borderline rule change any result beyond the
   undecided ones? Construct at least two cases each way: a change the
   paragraph makes owed that the bar meant to keep out, and a change with a genuine doubt that
   the paragraph still lets a session decline. Check every term against its use elsewhere in
   the section: "the answers", "a clear fail", "sent back as not owed", "joins the subject's
   open pass". Check the date and the attribution of the quoted words against the house
   conventions (`docs/method/CONVENTIONS.md`).
3. **Completeness / harvest.** Every other text that restates the bar or says when a pass is
   owed (V3, V4, V5), among them `skills/review/brief.md` § *First: does the work even earn a
   review?* (a stamped copy that may compress `REVIEW.md` and never contradict it),
   `skills/review/plan.md` step 1, `skills/fleet/briefs.md` § *The bar is the writer's to
   apply*, `skills/fleet/brief-prompt.md` step 2, `tools/test_subject_skills.py` (which pins
   some of that wording), `tools/pointerscan.py` (which reads `review: not warranted`), the
   `CHANGELOG.md` entries that name the bar, and `ECONOMICS.md`. Find any that should carry the
   rule and do not, or carry it in different words. Whether any gate or test would notice the
   paragraph being reverted or contradicted. Whether the paragraph's own landing kept
   § *One open pass per subject* (it opened this pointer beside `160/1880`).
4. **Security & privacy**, mandatory. This repo is public. The paragraph quotes the principal's
   words and grounds itself on a check made in another repo: confirm the paragraph, the
   changelog entry and the commit subject name no private repo, host, client, person or estate
   fact (`docs/PERSONAL-DATA.md`; `PROPAGATION.md` § *The route*, rule 2). At design altitude:
   whether a rule that defaults uncertain cases to owed opens or closes any path round the
   review gate (a session talking a pass out of being owed, or into one), and the budget
   exposure it creates. `/security-review` reads a pending diff and excludes markdown, so a
   clean run over this delta is definitionally empty: discharge it in one line with grounds and
   do this lens by hand. Never run it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The subject is doctrine text with no recorded proof of its own; these lines
reproduce the floor it sits on. The brief-writer ran each once, 2026-12-06 03:46–03:48 UTC at
`d6548244`, load average about 7 on 12 cores, from the repo root. Check `uptime` first: other
sessions run on this machine.

```
python3 tools/floor.py --plane ci --root .
cd tools && python3 -m unittest test_pointerscan test_subject_skills
```

Observed: the floor exited 0 (21 of 22 listed checks run, advisory and report-only findings
only) in 64 s on Python 3.14.6; the two test modules ran 178 tests in 39.6 s, OK.

**Live reads:** none; the subject touches no live system. **Live writes:** none, NOT RUN and not
owed.

## House rules for this run

- **Live systems:** none read, none written. No push beyond the orchestrator's own landing of
  the records, no write to GitHub.
- **Never print a secret** or any personal data; this repo is PUBLIC. Quote no secret, email
  address, home path, private repo name or estate fact.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside
  your worktree and scratchpad.
- One heavy process at a time, foreground, with a long timeout.
- This pass is pending while you run it: anything you write to a pointer or a commit subject
  before act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English.
- Review deep, not fast: a finding needs a probe, a constructed case or a re-derived count
  behind it, and says whether it is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a
  finding is fixed before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever
your spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway,
disclose what. Do not run `ccopen` at start-up: it prints session-file names.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every
prior verdict and brief in `docs/reviews/` other than this file (the `160/1880` brief included:
it carries its own writer's framing of the bar), every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (the queue pointer carries the author's
questions for the pass), the message bodies of `7f144324` and of the board commits that filed,
claimed and annotated `460/090` (`2333dd9a`, `0f5ca4d2`, `5f7692a7`), and beyond its first line:

- `docs/roadmap/460-the-bar-before-a-fable-review-is-ordered-mike-comm/090-a-borderline-result-on-the-bar-means-the-pass-runs.md`

(the intent record, carrying the author's account and bar answers; the principal's words and
pick that bear on this pass are quoted above). The other `460` items are the earlier bar's
records and are open to you. The board index, `docs/ROADMAP.md`, lists items by title; read no
further in it than a title. Do not read the authoring session's transcript.

**This brief's held sibling is not in the tree.** Its file name is
`2026-12-06-0349-borderline-bar-result-owed-cold.deferred.md`. Whoever orchestrates the pass
holds it outside the repo and every worktree and releases it to you only after your act 1 is
committed; by count it holds 2 questions, 7 facts of the author's account, 3 measured facts and
6 observations of the brief-writer's. Never look for it in git history, other checkouts,
scratchpads or temporary directories. Run by hand with no orchestrator, you open it yourself, as
a deliberate second act, after act 1 is committed, and disclose when.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/460-the-bar-before-a-fable-review-is-ordered-mike-comm/090-a-borderline-result-on-the-bar-means-the-pass-runs.md \
  --also-exclude docs/ROADMAP.md \
  "borderline|cannot settle|clear fail|not warranted|sent back"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first: the re-run lines. Work the lenses and your own
assumptions. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier and the model you find yourself running as, any orchestrator with
its spawn prompt, what you read, the UTC day, the HEAD you pinned), per-lens answers, the
sorting of the grounding's cases and your constructed cases with how each falls, V1–V7 each
answered or discharged with grounds, each load-bearing assumption damaged or confirmed with its
probe, findings with stable IDs (prefix `BO`), severities (MAJOR / MODERATE / minor / note) and
the *reproduced* / *risk* label, an overall PASS / PASS-WITH-FINDINGS / FAIL line with counts
and the MAJOR count first, a re-run ledger, the method record `REVIEW.md` § *The lifecycle*
requires, and a follow-up checklist. Then STOP: act 1 is committed, unrevised, **before** the
sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen `7f144324`'s body. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions,
the author's account and the brief-writer's observations, any finding formed at reconcile
marked as such with a `BO` id after your last, and the overall line restated, MAJOR count
first. Never revise act-1 text. Then the sibling is folded in below the reconcile, minus
anything private it names (it says what).

Record every finding and apply none: this is self-authored doctrine, so the principal rules on
each after a plain-language account (rule 3). Counsel per finding is welcome, labelled as
counsel and kept beneath it. Under the overall verdict, say plainly in three lines, for the
principal deciding whether to keep the paragraph: whether it makes a borderline check run the
pass, as he said; whether it lets through work the bar was written to keep out; and whether any
text that restates the bar now disagrees with it.

---

## Verdict — act 1 (cold, written before the held sibling was released)

**PASS-WITH-FINDINGS: 0 MAJOR, 4 MODERATE, 4 minor, 1 note** (`BO1`–`BO9`).

For the principal, in three lines:

- **Does it make a borderline check run the pass, as he said?** Yes. A check that cannot be
  settled now counts as owed, and the fleet brief-writers and the plan follow it.
- **Does it let through work the bar was written to keep out?** In constructed cases, yes: it
  defines the one allowed "no" so narrowly that a change nobody can say anything about, and a
  wording correction, both read as owed if the paragraph is taken at its word (`BO1`, `BO2`),
  and "cannot settle" needs no reason written down (`BO3`). No real instance was found.
- **Does any text that restates the bar now disagree with it?** Yes. The same section's "No
  answer to the third, no pass" and its never list disagree with the paragraph's "Only"; three
  other texts restate the bar without the new rule; two skill files state it in wider words
  than the source (`BO1`, `BO2`, `BO4`).

### Provenance (V7)

- **Reviewer:** a fresh session started for this pass alone, running as model
  `claude-fable-5-2`, the review tier. UTC day 2026-12-13. HEAD pinned at
  `8c68e24d4e43d1762c0dcdea0accfedf187c3247` (detached; it includes the orchestrator's claim
  commit). Review worktree: the pass's own worktree, named `atelier-160-2030-0337`; tree clean
  at start, and this file is the only tracked file written.
- **Spawned by** headless orchestrator session `01cdca7e` (Opus 5.5), itself started by drain
  session `0c4e71bc` (Opus 5.5). Both are off-tier for review and disclosed as such: they hold
  the context partition and commit the records, form no finding and write no severity. The
  spawn prompt says `0c4e71bc` wrote no brief and no delta and started no brief-writer, and that
  no barred session (`3649656e`, `90038f6a`, `8d34a400`, `5ceec9c9`, or anything they started)
  started or instructed this pass. I cannot verify that from inside the pass; it is the
  orchestrator's statement.
- **The spawn prompt, in substance** (the orchestrator holds the verbatim text; it names a
  machine-local log path, so it is summarised here): the item and worktree; read the brief in
  full and follow it; state tier, model and spawn chain; the held sibling is outside the repo
  and is released by message after act 1 is committed; write only this file and a review log;
  no commit, no push; public-repo rules; no live writes; run suites at low priority, one at a
  time; keep a running log; end act 1 and wait. It carried no framing of the subject and no
  view on any finding. **Barred-set choice:** the brief's list, repeated unchanged. **Release
  message:** not yet received when this act was written.
- **Approval, as the spawn prompt gives it:** the principal's drain order of 2026-12-13, quoted
  there as: *"If we have a working and safe path to use API and/or batch API, there are any
  reviews that are suitable without reducing the integrity or quality of reviews. You can do
  those reviews using Batch and API from now for at least 100 dollars of API credit"*. This
  pass ran on that lane.
- **What I read:** this brief; `REVIEW.md` lines 440–870; the delta through `coldsweep`
  (body-free); the texts listed in the method record below; the `460` records `README`, `010`
  and `040` whole and `090` to its first line; `210/820` lines 1–40; file names only under
  `docs/roadmap/160-doctrine-review-owed/`; commit subjects and dates only. I skipped the
  session-log step and did not run `ccopen`.
- **Exposure, disclosed:** `460/010` names and links a session file (not opened). Commit
  subjects I listed include those of `2333dd9a` (filing `460/090`) and `d42bee29`; no barred
  body was read. My harness loaded user-level and repo instruction files that hold private
  context, including dated records of the principal's drain orders; no finding rests on them,
  and where one could have (`BO6`) I re-derived the fact from public commit times.

### The floor, reproduced

| Line | Result here | Brief-writer's |
|---|---|---|
| `floor.py --plane ci --root .` | exit 0; 21 of 22 checks run; advisory only (secretscan 73, leakscan 3); 97 s | exit 0; 21 of 22; 64 s |
| `unittest test_pointerscan test_subject_skills` | 178 tests, 39.5 s, OK | 178 tests, 39.6 s, OK |

Interpreter here `/usr/bin/python3` 3.9.6, run under `nice -n 10`; the brief-writer used
Python 3.14.6. Load average about 7 at start.

### My load-bearing assumptions, named first, each with its probe

| # | Assumption the paragraph rests on | Result | Probe |
|---|---|---|---|
| A1 | "Cannot settle" is a state a session can recognise and will not reach for to avoid deciding | **Damaged** (`BO3`) | The text gives no test and asks for no line in the record; `pointerscan` passes any third answer |
| A2 | Defining the clear fail as "names what catches the failure" leaves the rest of the section deciding something | **Damaged** (`BO1`, `BO2`) | Read against `REVIEW.md:691` and `:696-701`; grounding cases 991, 1470, 1750 |
| A3 | Owed is the right default under a tight review budget | **Confirmed as his choice**, with the exposure in lens 4 | His words say it; the 45-pass round had 2 undecided, so the measured rate is small |
| A4 | Joining an open pass is a real alternative | **Confirmed in part** (`BO9`) | Real only while the open pass has no brief (`REVIEW.md:744-750`); the paragraph does not say so |
| A5 | His words, said of a written brief checked during a drain, carry to an author's check at landing | **Not settled by the text** (`BO7`) | His sentence is general in form; the paragraph applies it to both without saying that is a reading |
| A6 | Every text that restates the bar carries the rule | **Damaged** (`BO4`) | Grep of the restatements |
| A7 | Something would notice the rule being removed or contradicted | **Damaged** (`BO5`) | Scratch-copy probe |

### Lens 1 — approach and assumptions

The direction is his: *"if its borderline between it meets the bar to need a review or not, then
run the review"*. The paragraph delivers that sentence. Its weakness is in the two things it adds
around it. First, it does not stop at "a doubt runs"; it says **only** one shape of "no" exists,
and that shape is narrower than the section's own (`BO1`, `BO2`). Second, it names the doubtful
state without giving it a test or asking that the doubt be written down (`BO3`). The diagnosis
behind the bar (`460/010`) was that queuing needed no grounds while declining did, so queuing was
the easy path; the bar made both need grounds (`REVIEW.md:691-694`). A borderline call that
needs no grounds reopens that easy path by a side door.

### Lens 2 — correctness: the grounding's cases under the text as it stands

`460/010` step 1 (42 passes: 35 met, 4 failed, 3 could not say) and `460/040` (45 owed: 8 failed,
6 folded, 2 could not be told, 29 kept). I could read the two records and the items' titles, not
the items, so each line below is how the *recorded* judgement falls, not a fresh judgement.

| Case (from the records) | Recorded result | Under the paragraph, read with the section | Changed? |
|---|---|---|---|
| 985, 987, 992: loud fixes or output shape to tested tools, grounds were reach only | failed | Clear fail **if the checker names the catcher** (the tests); the records' own answers named none | No, given a checker who names it |
| 991: "the record gives reach only" | failed in `010`, can't tell in `040` | Not a clear fail (nothing names a catcher), so owed; `REVIEW.md:680-682` and `:691` say reach is no answer and no answer is no pass | **The two rules disagree** (`BO1`) |
| 1470: a copy-sync to reviewed text | failed (never list) | The never list says `not warranted`; the paragraph's "Only" does not cover it, since a sync names no catcher | **Disagree on the letter** (`BO2`) |
| 1750: factual corrections and an output line | failed (never list) | Same as 1470 | **Disagree on the letter** (`BO2`) |
| 1530, 1550: tightenings that red on misuse | could not say in `010`, failed in `040` | The both-ways test now asks the not-holding way too; the records judged only the too-tight way, so today these read "cannot call", owed | **Possibly**, and they were dropped on his pick |
| 1840: a re-check after a pass with no MAJOR | failed (re-check rule) | Not owed under `REVIEW.md:833-847`, a ground the paragraph's "Only" does not list | **Disagree on the letter** (`BO2`) |
| 1730 | could not say in `010`, kept in `040` | Owed | No |
| 1760 | can't tell in `040` | Owed by the both-ways test (`REVIEW.md:727-732`) | No |
| The 6 folds | joined another pass | "joins the subject's open pass" | No |
| The 35 that met, the 29 kept | owed | Owed | No |

So the rule changes no result among the clear cases **provided the reader takes the never list
and "No answer, no pass" as still standing**. Taken at its word ("Only a clear fail, a third
answer that names what catches the failure"), it changes 991, 1470, 1750 and 1840, four of the
cases those two rounds failed or could not decide.

**Constructed cases: made owed, though the bar meant to keep them out.**

- **C1, the empty answer.** A change to a reviewed tool; the author can say neither why the
  floor would miss its worst failure nor what would catch it. `REVIEW.md:691`: no pass. The
  paragraph: not a clear fail, so owed. This is the commissioning diagnosis' own case ("A
  pointer that cannot answer the last part does not queue", `460/010` step 2).
- **C2, the unsure correction.** A reworded sentence in a skill; the session is unsure whether
  it "adds or changes a rule". The never list turns on exactly that. The paragraph's heading
  says a borderline result is owed, so the session queues. `460/010` found three passes that
  met the bar "only because a correction counted as doctrine text"; this is the same door.

**Constructed cases: a real doubt, still declined.**

- **C3, the named but untested catcher.** The author writes `review: not warranted — the unit
  tests cover it` without checking that any test takes the failing path. That is "a third
  answer that names what catches the failure": a clear fail by form. The definition turns on
  naming a catcher, not on the catcher working, and `pointerscan` checks only that grounds
  exist (`REVIEW.md:688-689`).
- **C4, the doubt outside the third answer.** The doubt is in question 1 (does anything rest
  on this?) or in whether the tool is "already-reviewed". The paragraph's two examples are
  both about the third answer and a narrowing; a session can hold that "the answers" settle
  it and decline.

**Terms.** "The answers": used at `REVIEW.md:753` for all three; here the examples concern only
the third. "A clear fail": new in `REVIEW.md`, defined here; the two skill files define it
wider (`BO2`). "Sent back as not owed": used nowhere else in `REVIEW.md` (`BO8`). "Joins the
subject's open pass": `BO9`. **Date and attribution:** `BO6`, `BO7`.

### Lens 3 — completeness

| Text | Carries the rule? |
|---|---|
| `skills/fleet/briefs.md:76-78` | Yes, in wider words: clear fail is "a third answer that names what catches the failure **or a change on the never-a-pass-of-its-own list**" |
| `skills/fleet/brief-prompt.md:20`, skip (d) | Yes, same wider definition; "A borderline result is owed: write the brief." |
| `skills/review/plan.md:71-74`, `:126-129` | Yes for the sent-back half ("a clear fail of REVIEW.md's bar") |
| `tools/test_subject_skills.py:361-379` | Pins the wording of the three files above; nothing in `REVIEW.md` |
| `skills/review/brief.md:43-52` | **No.** "with no answer to the last, no pass is owed … If it doesn't earn one, say so and stop" |
| `docs/method/CONCURRENCY.md:1171-1177` | **No.** The queue-run orchestrator's bar check: "with no answer to the third it writes `review: not warranted`" |
| `docs/method/ECONOMICS.md:384-387` | **No.** "No answer to the last, no pass" |
| `tools/pointerscan.py`, `tools/README.md:1920` | Not needed: they check that a line exists, not which way it falls |
| `CHANGELOG.md:170-174` | Yes; repeats the "Only" of `BO2` and the date of `BO6` |

A revert would go unnoticed (`BO5`). **The landing and *One open pass per subject*:** `160/1880`
was briefed (its brief is dated 2026-11-29), so a new pointer is the rule's first exception
(`REVIEW.md:748-749`) and the changelog names the open pass. Whether the pointer itself names
`160/1880`, as the exception requires, is in a file barred until act 2: **checked there.**

### Lens 4 — security and privacy

- **Privacy: sound.** Read by hand: the paragraph, the changelog entry and the commit subject
  name no repo, host, client, person or estate fact. The grounding is given by class ("a brief
  checked against this bar") and by a board id. The floor's `leakscan`, `namescan`, `pdlistscan`
  and `attribscan` are clean at HEAD.
- **`/security-review`: discharged.** It reads a pending diff and excludes markdown; the delta
  is two markdown files, already landed, so a run is empty by construction. Not run, and never
  with this brief dirty.
- **Round the gate.** *Out of a pass:* C3, a named catcher nobody checked; the rule does not
  close this, and the pre-existing gate never did. *Into a pass:* C1 and C2, by calling the
  check borderline; before this paragraph an empty third answer meant no pass. A pass talked
  into existence costs review budget, is visible in the plan before it runs, and harms nothing
  else; a pass talked out of existence is the silent one. So the rule's direction fails safe
  for safety and unsafe for budget.
- **Budget exposure.** Measured base rate: 3 of 42 undecided in the first sort, 2 of 45 in the
  second, so about 5 to 7% of checks, if sessions call "borderline" as sparingly as those two
  judged rounds did. Nothing holds them to that (`BO3`). One mitigation exists outside the
  paragraph: an owed pass waits for a drain he orders, and the plan lists it first.

### The standing checklist

- **V1, no claim stronger than its evidence:** the changelog's "Only a clear fail is recorded
  as `review: not warranted`" is stronger than the section (`BO2`). "The principal's words … are
  quoted" holds. The quoted phrase "borderline but leans fail" is from a record barred until
  act 2: **checked there.**
- **V2, re-run every recorded proof:** the subject records none; the floor lines were re-run
  (table above).
- **V3, swept to every mirror:** not fully (`BO4`).
- **V4, one fact, one home:** the clear-fail definition has two wordings (`BO2`); "sent back"
  is defined in a skill and used in the source (`BO8`).
- **V5, no internal contradiction:** two, inside the section (`BO1`, `BO2`). Cross-reference:
  `460/090` exists and its title states the rule it is cited for; its body is barred until act 2.
- **V6, security and privacy:** lens 4.
- **V7, spawn provenance:** stated in the brief and above. Both orchestrators are off-tier and
  disclosed; the verbatim spawn prompt and the release message are theirs to add at the fold.

### Findings

**BO1 — MODERATE — reproduced on the text, its effect a risk. The paragraph's one allowed "no"
contradicts "No answer to the third, no pass".** `REVIEW.md:691` says a record with no answer to
the third question carries `not warranted`; `ECONOMICS.md:386`, `CONCURRENCY.md:1173-1174` and
`skills/review/brief.md:45-46` repeat it. `REVIEW.md:759-761` says only "a third answer that
names what catches the failure" is declined. A record that has neither (case C1; the recorded
state of 991) is not owed by the first and owed by the second. That middle is not "borderline
between it meets the bar … or not": nothing has been offered for it meeting the bar. So the
paragraph reaches past his words, and it moves the burden the bar placed on queuing back onto
declining.
*Counsel:* say what separates "no answer" from "an answer that may or may not hold", and keep
the first as no pass; or put the choice to him, since it decides which way the bar leans.

**BO2 — MODERATE — reproduced. "Only a clear fail, a third answer that names what catches the
failure" leaves out the section's other grounds for no pass, and the copies disagree with the
source.** The never list (`REVIEW.md:696-701`: a correction that adds no rule, a sync to a
reviewed source) carries `not warranted` on grounds that name no catcher; so does a narrowing
loud both ways (`:725`) and a re-check not owed (`:833-847`). `briefs.md:77-78` and
`brief-prompt.md:20` saw this and added "or a change on the never-a-pass-of-its-own list"; the
source and the changelog did not. Cases 1470, 1750 and 1840 fall in the gap. A stamped or
compressed copy may not say more than its source (the brief's lens 3; V4).
*Counsel:* bring the source up to the copies' wording, and name the other standing grounds.

**BO3 — MODERATE — risk. "Cannot settle" has no test, no required record, and an open scope.**
The paragraph does not ask the session to write what it could not settle or why, so the call
cannot be checked afterwards and costs nothing to make; `pointerscan` passes any third answer.
"That covers" does not say whether its two examples are the whole of it. It is unclear whether
a doubt about never-list membership (C2), about "already-reviewed", or about questions 1 and 2
(C4) is a borderline result. Both directions are open: C1 and C2 in, C3 and C4 out. No instance
is recorded; the evidence that would raise this is a queued pointer whose third answer states a
doubt and nothing else, or a drain plan whose owed list grows on such pointers.
*Counsel:* have the record name the doubt in a line, as declining names its grounds.

**BO4 — MODERATE — reproduced. Three texts that restate the bar do not carry the rule.**
`skills/review/brief.md:43-52`, `CONCURRENCY.md:1171-1177` and `ECONOMICS.md:384-387` each say
no answer to the last means no pass, with nothing on a result that cannot be settled. The
second is the queue-run orchestrator's own instruction for its bar check at landing, and the
first is what `/atelier:review brief` loads, so the two places a check is most often made
still state the bar without its tie-break; only the fleet brief-writer's path has it (V3).

**BO5 — minor — reproduced. Nothing notices the paragraph being removed or contradicted.** In a
scratch copy of HEAD I reversed the `REVIEW.md` hunk: `test_subject_skills` ran 47 tests OK and
`stampscan` exited 0. The tests pin the rule's wording in the three skill files, which would
then cite a rule their source no longer holds.

**BO6 — minor — reproduced. The date of his words is his local date, unlabelled.**
`REVIEW.md:761`, `CHANGELOG.md:173` and `briefs.md:80` say 2026-11-30. Commit times put the bar
check at 2026-11-29T21:17Z (`d42bee29`) and the filing of `460/090` at 2026-11-29T23:14Z
(`2333dd9a`), so his words fall on 2026-11-29 UTC. `CONVENTIONS.md` row *Time*: UTC at rest,
local labelled where doubtable; the same section labels a neighbouring ruling "2026-11-15 UTC".

**BO7 — minor — reproduced. The paragraph does not separate his words from the session's
reading of them.** His sentence covers "run the review". Three things beside it are the
session's: the join alternative, the definition of a clear fail, and carrying words said of a
written brief in a drain to an author's check at landing (A5). The brief quotes his answer of
2026-12-05 on the join (*"Keep it (Recommended)"*, an answer to offered options); `REVIEW.md`
does not record it, though the section's house form does so elsewhere (`:605-607`, `:802-803`).

**BO8 — minor — reproduced. "Sent back as not owed" is used in the source and defined only in
skills.** `grep` finds the phrase once in `docs/method/` (`REVIEW.md:761`). Who sends back, the
line it writes, that the pointer stays until the principal rules: all of it lives in
`plan.md:71-74` and `briefs.md:78-83`. The method file names a mechanism it does not hold or
point to (V4).

**BO9 — note — reproduced, inherited. "The subject's open pass" has two meanings in the
section.** `REVIEW.md:700-701` lets a change join "where one is unrun"; `:744-750` allows
joining only where the open pass has "no brief yet", a briefed one taking a new pointer. The
paragraph adds a third use without choosing. This is `160/1880`'s text; noted here because the
paragraph's "it runs, or … joins" offers the join without the condition.

### Method record

- **Order:** the brief; the delta, body-free; the section whole; the floor and the tests; the
  brief's sweep; each restating text; the open `460` records for the grounding; commit times
  for the date; one scratch probe. Assumptions were named before the mirrors were read.
- **Left out, and why:** the items under `160/` beyond their titles and the intent record
  beyond its first line (barred), so the grounding's cases are sorted on the records'
  judgements, not re-judged; the rest of the section as a subject in itself (`160/1880`'s
  pass); no live system (none needed).
- **Every command and line range,** with what each returned, is in the review log, appended
  verbatim at the fold. No tool call was refused in act 1.

### Re-run ledger

| Check | Command | Result |
|---|---|---|
| Delta present | `git merge-base --is-ancestor 7f144324 HEAD` | true |
| Delta read | `tools/coldsweep.py --root . --commit 7f144324` | 2 files, body not printed |
| Floor | `floor.py --plane ci --root .` | exit 0, 21 of 22 |
| Tests | `unittest test_pointerscan test_subject_skills` | 178 OK |
| Sweep | the brief's `coldsweep` line | 116 hits, 876 files |
| Revert probe | scratch copy, `patch -R`, `unittest test_subject_skills`, `stampscan` | 47 OK; exit 0 (`BO5`) |
| Date | `TZ=UTC git log` on subjects | 2026-11-29T21:17Z and T23:14Z (`BO6`) |
| Live reads, live writes | none | NOT RUN, none owed |

### Follow-up checklist (for the principal's rulings; nothing applied)

- [ ] `BO1`: rule whether "no answer to the third" stays no pass beside the borderline rule.
- [ ] `BO2`: one definition of a clear fail, the same in the source and the two skill files.
- [ ] `BO3`: whether a borderline call must be written down with its doubt; its scope.
- [ ] `BO4`: carry the rule to `skills/review/brief.md`, `CONCURRENCY.md` and `ECONOMICS.md`.
- [ ] `BO5`: a test or stamp that ties the skill wording to the source.
- [ ] `BO6`: the date, in UTC or labelled local, in the three places.
- [ ] `BO7`: mark the readings as readings and record his answer on the join.
- [ ] `BO8`, `BO9`: define "sent back" where it is used; settle "open pass" (with `160/1880`).
- [ ] Act 2: the pointer naming `160/1880`; the quoted phrase "borderline but leans fail".
