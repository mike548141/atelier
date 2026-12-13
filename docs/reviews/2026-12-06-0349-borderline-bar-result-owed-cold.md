# Cold review — a borderline result on the review bar counts as owed (`160/2030`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2030-rule-4-cold-pass-queued-borderline-bar-result.md`
**Status:** VERDICT WRITTEN AND FOLDED, 2026-12-13 — PASS-WITH-FINDINGS, 0 MAJOR, 4 MODERATE,
4 minor, 1 note (`BO1`–`BO9`); act 1, the reconcile, the folded sibling and the review log are
below the divider. Nine findings wait on the principal's rulings (rule 3); nothing is applied.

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

### Reconcile

Act 2, written 2026-12-13T03:48Z, after act 1 was committed (`0de09327`) and the orchestrator
released the held sibling by message. Act-1 text above is unrevised. Opened in this act, and not
before: the held sibling; the body of `7f144324`; the queue pointer `160/2030` and the intent
record `460/090`, whole; the bodies of `2333dd9a`, `0f5ca4d2` and `5f7692a7`; and a grep of
the `160/1690` item for one word (no hit). The release message carried the sibling's path, the
act-1 commit and the house rules again, and no view on any finding.

**Overall, restated: PASS-WITH-FINDINGS — 0 MAJOR, 4 MODERATE, 4 minor, 1 note.** No finding
was formed at reconcile; none is withdrawn; two are strengthened (`BO2`, `BO7`).

**Screen of `7f144324`'s body.** It names no person, repo, host or estate fact. It repeats the
local date (`BO6`) and the unqualified "only a clear fail is 'not warranted'" (`BO2`), and says
the new pointer names `160/1880`.

**The two checks act 1 left for this act.**

- *Does the pointer name the open pass?* Yes. `160/2030` has a paragraph headed "Names the open
  pass on the same subject", giving `160/1880` and the reason (briefed, delta pinned). The
  landing kept § *One open pass per subject*. Sound.
- *The quoted phrase "borderline but leans fail".* `460/090` carries it as the checker's own
  description, of one brief in 36 checked before a drain. The paragraph quotes it as the record
  does. Its first source is a session in another repo, which cannot be read from here; the
  claim is no stronger than the record. Sound, to that limit.

**Against the author's two questions.**

1. *Is "a third answer that may or may not hold" wide enough to make every pass owed, so the
   never list and the both-ways test stop deciding?* Not every pass, but on the paragraph's
   letter the never list does stop deciding: `BO2` shows "Only a clear fail, a third answer
   that names…" leaves the never list no way to record `not warranted`, and `BO3` shows the
   doubtful state has no test and no cost. The both-ways test still decides (act 1, "checked
   and found sound": the clause adds only the cannot-call state). The author's own
   worst-failure answer in `460/090` names this exact outcome, "any doubt makes a pass owed and
   the never list stops deciding"; act 1 reached it independently, and `BO1` adds a case the
   question did not ask about (no answer at all).
2. *Does it keep to his words or reach past them?* It reaches past them in more places than
   the one the author named. The join was put to him and kept (his answer of 2026-12-05,
   confirmed in `460/090` and in `5f7692a7`). Not put to him: the definition of a clear fail
   (`BO1`, `BO2`), the application to a narrowing, and the carry from a written brief in a
   drain to an author's check at landing (`BO7`).

**Per finding, against the account and the brief-writer's observations.**

- **`BO1`**: nothing in the sibling or the records anticipates it. It stands as written. The
  filing in `460/090` asked only that "only a clear fail" be declined and left the wording to
  the building session; the positive definition ("names what catches the failure") is that
  session's, and it is the part that collides with "No answer to the third, no pass".
- **`BO2`**: matches the brief-writer's observation 1. **Strengthened:** the word "only" came
  from the filing itself, so the source's gap is not a slip of drafting alone; the two skill
  files, written later by other work, added the never list that the filing and the source lack.
- **`BO3`**: matches the author's worst-failure answer and question 1. Still a risk: neither
  record shows an instance. The author's floor-miss answer says how one would show: "more
  passes queued over weeks".
- **`BO4`**: observation 2 named `skills/review/brief.md` only and left open whether its
  silence is a compression. Act 1 found it says "no answer to the last, no pass is owed … say
  so and stop", which a session would act on, and found the same in `CONCURRENCY.md` and
  `ECONOMICS.md`. Measured fact 2 (no mention in `skills/review/plan.md`) was true of the word
  "borderline" when briefed; at this HEAD the plan carries the sent-back half, as lens 3 says.
- **`BO5`**: matches observation 5 and the author's floor-miss answer, now with a probe behind
  it.
- **`BO6`**: matches observation 4. `460/090` gives the time as about 10:20 in his local zone,
  labelled, which is about 21:20 UTC on 2026-11-29 and agrees with the commit times act 1 used.
  The intent record labels the zone; the method file, the changelog, one skill file and the
  commit body do not. `2333dd9a`'s own author time is in his local zone too.
- **`BO7`**: **strengthened.** `460/090` instructed: "where it goes beyond his words, put the
  reading to him". One reading was put. Observation 3 names a second, the narrowing clause;
  act 1 named two more. Also: `2333dd9a`'s body says the principal "ruled" that a borderline
  brief is run; `460/090` rightly calls his sentence typed words and his later pick an answer.
  The paragraph itself does not call either a ruling, so this adds no finding.
- **`BO8`, `BO9`**: neither the sibling nor the records touch them. They stand.

**The account's other facts.** Fact 3 (the filing expected the review to fold into `160/1880`;
the author opened a pointer because that pass was briefed) agrees with the pointer and with
lens 3. Facts 4 and 7 agree with the delta and the brief. Measured fact 1 held when briefed; one
commit has touched `REVIEW.md` since (`29e21532`), leaving the paragraph unchanged. Measured
fact 3 was reproduced. Observation 6 (the brief was written under the rule, not decided by it)
I weigh as the brief asks: the bar is clearly met for this pass on its three answers, so the
borderline rule decided nothing here.

**Privacy at reconcile.** The sibling says nothing in it is private; on reading it I agree: it
names no person, repo, host or home path, and may be folded in whole. The records opened in
this act describe the other repo by class only.

**For the principal, unchanged from act 1:** the paragraph makes a borderline check run the
pass, as he said; taken at its word it also makes owed some work the bar was written to keep
out, because of how narrowly it defines a "no" (`BO1`, `BO2`) and because a borderline call
needs no reason (`BO3`); and other texts that state the bar now disagree with it or omit it
(`BO1`, `BO2`, `BO4`).

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-13)

The brief-writer's held-back sibling (2 questions, 7 facts of the author's account, 3 measured
facts, 6 observations), folded here verbatim by headless orchestrator session
01cdca7e-667f-49ab-892a-780e62909790 (Opus 5.5, off-tier; it forms no finding and writes no
severity), started by drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b. The sibling was never
committed to the tree: it was held outside the repo and every worktree from its writing until
the release, and released to the reviewer by message only after act 1 was committed
(`0de09327`); the reconcile above answers it. The orchestrator's spawn prompt and release
message follow the sibling, verbatim, for V7. Refused tool calls: none, the orchestrator's or
the reviewer's (the reviewer's log below records none in either act).

# Held sibling — `2026-12-06-0349-borderline-bar-result-owed-cold.md` (`160/2030`)

Held back from the reviewer until act 1 is committed (`REVIEW.md` rule 1). Written 2026-12-06
UTC by headless brief-writer `8d34a400` (Opus 5.5), started by a fleet health sweep (orchestrator
`5ceec9c9`). Off-tier: none of this is a finding or a severity; it is material for act 2.

**Private, never folded in:** nothing below names a person, a private repo, a host or a home
path. Fold all of it in as it stands.

## Deferred — the author's questions for the pass (2)

From the queue pointer `160/2030`:

1. Does "a third answer that may or may not hold" read as wide enough to make every pass owed,
   so the never list and the both-ways test stop deciding anything?
2. Does the paragraph keep to the principal's words, or reach past them (the "or joins the
   subject's open pass" clause is the house's existing rule, not his)?

## Deferred — the author's account (7 facts)

From the intent record `460/090` and the queue pointer:

1. The item was filed as a hand-up from another repo's drain session (2026-11-30 ~10:20 NZDT),
   where one brief of 36 checked against the bar before the drain was judged "borderline but
   leans fail"; the gap named: the section said nothing about a check that cannot decide, and a
   checker left to itself leaned towards not owed.
2. The filing asked that the section say a borderline result counts as owed (the pass runs, or
   joins the subject's open pass), and that only a clear fail is recorded as `review: not
   warranted` or sent back; the exact wording was left to the building session, with any
   reading beyond his words to be put to him.
3. The filing said the review would fold into `160/1880`; because `160/1880` is briefed (its
   delta pinned), the author opened its own pointer, `160/2030`, under § *One open pass per
   subject*.
4. Written inline by queue run `3649656e` (Opus 5.5) on 2026-12-05, placed after *The
   principal's order outranks the test*, with his words quoted.
5. The author names one reading beyond his words: a borderline change may join the subject's
   open pass instead of running its own. It was put to him by a decision device on 2026-12-05;
   his pick, *"Keep it (Recommended)"*, is recorded as an answer, not a ruling.
6. The author's bar answers: **Commitment:** a rule a session follows when it decides whether a
   Fable pass is owed. **Worst failure:** it reads wider than meant, so any doubt makes a pass
   owed and the never list stops deciding, spending review budget on work the bar was written
   to keep out. **Why the floor misses it:** doctrine text; no test reads what a rule means, and
   the failure shows only as more passes queued over weeks.
7. Tier named Fable; pass type doctrine, rule 4; delta scoped to `REVIEW.md` and `CHANGELOG.md`,
   the commit that closes `460/090`; a drain may run it with `160/1880`.

## Deferred — measured facts (3)

Read off the machine by the brief-writer, 2026-12-06 03:45–03:50 UTC at `d6548244`:

1. `git log 7f144324..HEAD -- docs/method/REVIEW.md` is empty: the section is as the commit left
   it.
2. `grep -rn -i borderline` over the tree outside the board, sessions and reviews finds the rule
   restated in `skills/fleet/briefs.md` (§ *The bar is the writer's to apply*: "A borderline
   row is briefed."), `skills/fleet/brief-prompt.md` step 2 ("A borderline result is owed:
   write the brief."), `tools/test_subject_skills.py` (two assertions pinning those two
   sentences) and the `CHANGELOG.md` entry for `/atelier:fleet briefs`; all landed after
   `7f144324` by other work. It finds no mention in `skills/review/brief.md` or
   `skills/review/plan.md`.
3. The floor at `d6548244` (`floor.py --plane ci`) exited 0; `test_pointerscan` and
   `test_subject_skills` ran 178 tests, OK.

## Deferred — the brief-writer's observations (6)

Not findings; places the brief-writer's own reading snagged, for the reviewer to weigh against
its act-1 results.

1. **The clear fail is defined two ways.** `REVIEW.md` says "Only a clear fail, a third answer
   that names what catches the failure"; `skills/fleet/briefs.md` and `brief-prompt.md` say a
   clear fail is that "or a change on the never-a-pass-of-its-own list". Whether the never list
   is a clear-fail route under `REVIEW.md`'s own words, or only by implication from the section
   above, is left for the pass (V3, V5).
2. **The stamped copy is silent.** `skills/review/brief.md` § *First* compresses the bar and
   says nothing about a borderline result; its header says it may compress and never
   contradict. Whether that silence is a compression or a narrowing a session would act on is
   for the pass (V3).
3. **The narrowing clause is an application, not a quotation.** "A narrowing whose ways of being
   wrong the session cannot call loud or silent" applies his words to the both-ways test; the
   author named only the joins-the-open-pass clause as beyond his words.
4. **The date of his words.** The intent record gives his local time (2026-11-30 ~10:20 NZDT),
   which is 2026-11-29 ~21:20 UTC; `REVIEW.md` and the changelog say 2026-11-30.
   `CONVENTIONS.md` puts timestamps at rest in UTC; whether a bare date of a quotation follows
   that is for the pass (V1).
5. **Nothing reads the paragraph.** No test or gate would red if it were reverted or
   contradicted; `pointerscan` checks that the three answers exist, not which way a doubt falls.
   The author's floor-miss answer says the same.
6. **This brief was written under the rule, not decided by it.** The brief-writer found the
   bar clearly met (doctrine text that changes when a pass is owed, all three answers given),
   so the borderline rule did not decide this one; the sweep's method that briefed it carries
   the rule, which is why the brief discloses that it is not neutral ground.

## The orchestrator's spawn prompt and release message (verbatim, for V7)

Copied verbatim from the orchestrator's own calls, with three machine-local paths replaced by
placeholders (`<worktree>`, the pass's worktree; `<review-log>`, the reviewer's log file;
`<held-copy>`, the held sibling's copy outside the repo), because this repo is public. The
barred set given to the reviewer is the brief's own list, unchanged.

Spawn prompt (Agent tool, model `fable`, foreground):

```text
You are the cold reviewer for one review pass. Read this whole prompt, then the brief in full, and follow the brief.

WHO YOU ARE
- Item: atelier:160/2030 (cold pass: "a borderline result on the review bar counts as owed").
- Worktree (absolute; use `git -C "<path>"`, never `cd`; double-quote every path in every shell command, since paths may contain spaces): "<worktree>"
- Brief: "<worktree>/docs/reviews/2026-12-06-0349-borderline-bar-result-owed-cold.md"
- Read the brief in full first and follow it, plus `docs/method/REVIEW.md` for the verdict shape. The brief's barred-reading list and start-up rules bind you (skip the session-log step of the repo read order; do not run `ccopen`).

PROVENANCE (state it in your verdict)
- You run on the Fable review tier, checked at selection. State the exact model id you find yourself running as.
- You were spawned by headless orchestrator session 01cdca7e-667f-49ab-892a-780e62909790 (Opus 5.5), itself started by drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5). Both are rule-4 off-tier orchestrators: they hold the context partition, form no finding and write no severity. Drain session 0c4e71bc wrote no brief and no delta and started no brief-writer.
- You were not started or instructed by any session the brief bars: 3649656e (the author) or anything it started; 90038f6a or whatever filed its hand-up; 8d34a400 (the brief-writer); 5ceec9c9 or any brief-writer it started.
- You run under the principal's drain order of 2026-12-13, verbatim: "If we have a working and safe path to use API and/or batch API, there are any reviews that are suitable without reducing the integrity or quality of reviews. You can do those reviews using Batch and API from now for at least 100 dollars of API credit". This pass runs on the API-credit lane.
- The orchestrator's claim commit is 8c68e24d on main; your HEAD will include it. Pin your HEAD in the verdict.

THE PARTITION
- The brief's held `.deferred.md` sibling is held outside the repo on purpose. Do not look for it in git history, other checkouts, scratchpads, tmp or `~/.claude`. It is released to you by message after act 1 is committed.

WHAT YOU MAY WRITE
- Only two files: the brief file above, and your review log (below).
- In the brief: act 1 below a `---` divider, per the brief's Process section; an updated Status line (never "fold-in owed"); keep the file's own column width (~100), absolute ISO 8601 dates from `date -u`, NZ English. Verbatim quotes may take an allow marker; never alter a quote. Before finishing each act, run the repo's own gates on the brief and fix your own text: e.g. `/usr/bin/python3 "<worktree>/tools/floor.py" --plane commit --root "<worktree>"` style checks, or at least the date, spelling, wrap and link scanners under `tools/` on the brief file (check each tool's `--help`).
- No commit, no push, no edit to any other file. No GUI apps. Use `/usr/bin/python3` (macOS has no `timeout`). Never print a secret or personal data; this repo is PUBLIC. Exercise tools on scratch copies or fixtures, and leave no captures in scratch.

PUBLIC REPO RULES
- Refer to orchestrators by session id only. Never write a session NAME, a private repo's name or path, a home-directory path, or any estate fact in the brief.

LIVE SYSTEMS
- The brief says none are needed. If one is: read-only reads of live systems are allowed as the review needs them (principal, 2026-11-09, verbatim: "reads of live systems is fine as needed, Reviews that need writes should be de-priortised"). A read means nothing on the target changes; if a verb's effect is unsure, treat it as a write. NO live writes of any kind; a check that would need one is marked NOT RUN with the reason. Allowlist fields before printing; never dump a user, key or certificate object raw.

LOAD (the principal's instruction is to keep this laptop from crashing; several passes run at once on 16 GB)
- Check `uptime` first. Run any test suite under `nice -n 10`, one suite at a time, single process (no xdist, `-n auto` or parallel runners), foreground with a long timeout. Prefer the targeted tests a finding needs over the whole suite. The brief's re-run lines become e.g. `nice -n 10 /usr/bin/python3 tools/floor.py --plane ci --root "<worktree>"` and `nice -n 10 /usr/bin/python3 -m unittest test_pointerscan test_subject_skills` run from `<worktree>/tools` (pass the directory without `cd` if you can, e.g. `-s`/discover or `PYTHONPATH`; if the module form needs that cwd, a single `cd "<worktree>/tools" && ...` within one command is acceptable). Note in the ledger the interpreter the brief-writer used (python3 3.14) versus yours.

REVIEW LOG (principal, 2026-11-16: a review's work must be open and checkable once it is complete)
- Keep a running work log at "<review-log>", the one file outside the brief you may write. Commands, files and evidence only. As you work, append: each step you took (the command run, or the file and line range read) and what that showed; each candidate finding with that evidence and the rule or requirement it breaks; each item you checked and found sound, with that evidence. Enough detail that someone else could repeat the steps. It is the audit trail of the review and what you read first if you are interrupted; the verdict itself still goes only in the brief. No secrets or live captures in it. It will be appended verbatim to the public brief at the fold, so keep it public-safe (no home paths beyond what is needed, no private names).
- Note every refused tool call (by a hook or a settings deny rule) in the log: the tool, what it was for, what you did instead. A refusal does not stop the pass: rephrase, or mark the check NOT RUN with the reason.
- The partition holds for the log too: act 1 entries are written before the sibling is released.

HOW TO FINISH
- Act 1: write the verdict into the brief per its Process section, then end your reply with: the verdict line, the tally (MAJOR count first), the brief path, and the exact words "ACT 1 SAVED". Then stop and wait; the orchestrator commits act 1 and then messages you the held sibling's path.
- Act 2 (only after that message): read the released file and the barred records the brief names, append `### Reconcile` per the brief, never revising act-1 text, and end with "ACT 2 SAVED".
- If you hit a usage-limit error, stop and say so plainly.
```

Release message (sent after `0de09327` was pushed):

```text
Act 1 is committed and pushed (0de09327 on main), so act 2 may start. You may now read this one held file: "<held-copy>". Also open the barred records the brief names for act 2, and screen 7f144324's body. Append `### Reconcile` beneath your verdict per the brief's Process section, never revising act-1 text; the orchestrator folds the sibling in afterwards, so do not paste it yourself. Keep appending to your review log. Same rules as before: write only the brief and the log, no commit or push, public-safe text, NZ English, ISO dates, run the date/spelling/wrap/link scanners on the brief before finishing. End with "ACT 2 SAVED".
```

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

No form fixes or placeholders were needed.

# Review log: atelier 160/2030 (prefix BO), act 1

Reviewer model `claude-fable-5-2`. Worktree: the pass's own review worktree, detached at
`8c68e24d`. Interpreter `/usr/bin/python3` 3.9.6 (the brief-writer used python3 3.14.6).
All times UTC, 2026-12-13. No tool call was refused by a hook or a deny rule in act 1.

## Steps

1. `uptime` (load 7.5); `git rev-parse HEAD` = `8c68e24d4e43`; `git status --short` clean.
2. Read the brief whole (283 lines).
3. `git merge-base --is-ancestor 7f144324 HEAD` true. `tools/coldsweep.py --root . --commit
   7f144324`: subject, stat (CHANGELOG.md +6, docs/method/REVIEW.md +11) and diff printed, body
   not printed; 3 board-store files left out. Author date of the commit `2026-12-06T03:03+13:00`,
   that is 2026-12-05 UTC. One later commit touches REVIEW.md (`29e21532`, 2026-12-12, on which
   model a review runs); the paragraph is unchanged at HEAD (REVIEW.md:756-765).
4. Read `docs/method/REVIEW.md` 440-870: the standing checklist, the lifecycle, the whole of
   § *Whether work earns a review at all* (642-772) and § *When a finding is fixed before use*.
5. Floor: `nice -n 10 /usr/bin/python3 tools/floor.py --plane ci --root .` exit 0, 21 checks run
   of 22 listed, 97 s wall; advisory only (secretscan 73, leakscan 3).
6. Tests: `nice -n 10 /usr/bin/python3 -m unittest test_pointerscan test_subject_skills` from
   `tools/`: 178 tests, 39.5 s, OK.
7. The brief's `coldsweep` line with its three `--also-exclude`s and the pattern
   `borderline|cannot settle|clear fail|not warranted|sent back`: 116 hits over 876 files.
8. Read the mirrors: `skills/fleet/briefs.md` 25-40 and 66-83; `skills/fleet/brief-prompt.md`
   line 20 (step 2); `skills/review/plan.md` 55-80 and 120-130; `skills/review/brief.md` 28-75;
   `tools/test_subject_skills.py` 355-382; `docs/method/CONCURRENCY.md` 1168-1178;
   `docs/method/ECONOMICS.md` 380-388; `CHANGELOG.md` 92-110 and 170-174;
   `docs/method/CONVENTIONS.md` rows *Time* and *Date & time format* (57, 59).
9. Read the open `460` records whole: `README.md`, `010`, `040`; `090` first line only. Read
   `210/820` lines 1-40 (open; it restates the rule). In `docs/roadmap/160-…/` read file names
   only (titles) for 985, 987, 991, 992, 1470, 1530, 1550, 1690, 1730, 1750, 1760, 1840, 1880,
   1910, 1940, 2030.
10. `grep -rln "floor misses it|earns a review at all|Whether work earns"` over `*.md`, `*.py`
    for other restatements; `grep -n "dequeued on|sent back|Not owed" docs/method/*.md` (one hit,
    REVIEW.md:761); `grep -rn stamp` over the four skill files (no stamp marker on the bar copy).
11. `TZ=UTC git log --since=2026-11-29 --until=2026-12-01 -i --grep='not owed|borderline|1690|
    1910|1940'`, subjects and dates only: `d42bee29` 2026-11-29T21:17Z (two passes sent back as
    not owed), `2333dd9a` 2026-11-29T23:14Z (460/090 filed), `56adb4ee` 2026-11-30T01:16Z.
12. Probe (scratch copy from `git archive HEAD`, removed afterwards): reversed the REVIEW.md hunk
    of `7f144324` with `patch -R`; `grep -c "borderline result counts"` = 0; `unittest
    test_subject_skills` 47 tests OK; `tools/stampscan.py --root . .` exit 0.

## Candidate findings (evidence; rule broken)

- BO1: REVIEW.md:759-761 defines the only decline as "a third answer that names what catches the
  failure"; REVIEW.md:691 says "No answer to the third, no pass" (also ECONOMICS.md:386,
  CONCURRENCY.md:1173-1174, skills/review/brief.md § First). A record with no answer to the
  third and no named catcher is not owed by 691 and owed by 759. Grounding case: 991 (460/010
  counts it failed on reach alone; 460/040 "can't tell"). V5; the acceptance test (reaching
  past his words: "no answer" is not "borderline").
- BO2: REVIEW.md:759-761 "Only a clear fail, a third answer that names…" against REVIEW.md:696-701
  (never list: "Each carries `not warranted`"), 725 (both loud), 833-847 (re-check not owed);
  briefs.md:77-78 and brief-prompt.md:20 add "or a change on the never-a-pass-of-its-own list",
  which the source lacks. Grounding cases 1470, 1750, 1840. V4, V5.
- BO3: "cannot settle" has no test and no line in the record; "the answers" and "That covers"
  leave the scope open (never-list membership, "already-reviewed", "its tests cover"). Four
  constructed cases in the verdict. Lens 1, lens 4.
- BO4: texts that restate the bar without the rule: skills/review/brief.md § First,
  CONCURRENCY.md:1171-1177, ECONOMICS.md:384-387. V3.
- BO5: step 12's probe: nothing reds when the paragraph is removed. Lens 3.
- BO6: "2026-11-30" (REVIEW.md:761, CHANGELOG.md:173, briefs.md:80) is the local date; step 11
  puts the event on 2026-11-29 UTC. CONVENTIONS.md row *Time*.
- BO7: the paragraph does not mark which parts are his words and which the session's reading,
  and does not carry his 2026-12-05 answer on the join. House form at REVIEW.md:605-607, 802-803.
- BO8: "sent back as not owed" is used once in REVIEW.md and defined only in skills. V4.
- BO9: "the subject's open pass": REVIEW.md:700 "where one is unrun" against 744-746 "no brief
  yet"; inherited, the paragraph adds a third use.

## Checked and found sound

- The delta is in HEAD and unchanged since landing (step 3).
- His words are quoted identically at REVIEW.md:762-764 and in the brief (step 4).
- Privacy: the paragraph, the changelog entry and the commit subject name no repo, host, client
  or person (read by hand; floor's leakscan, namescan, pdlistscan, attribscan clean, step 5).
- The narrowing clause agrees with the both-ways test (REVIEW.md:725-727): it adds only the
  "cannot call" state.
- `460/090` exists and its title matches the rule it is cited for.
- Counts in REVIEW.md:767-772 match `460/010` (35, 4, 3, 13, 8, 14); the brief's 45 = 8 + 6 + 2
  + 29 matches `460/040`.
- The landing opened a new pointer beside a briefed pass, which REVIEW.md:748-749 allows; whether
  the pointer names the open one is barred reading until act 2.

## Act 1 close

13. Appended the act 1 verdict to the brief below a `---` divider and updated its Status line.
14. Ran on the brief: `datescan`, `spellscan`, `wrapscan`, `linkscan`, `reviewscan`, `attribscan`
    (each `--root . <brief>`): all clean. `quotescan` takes no path argument (it reads a pushed
    range), so it was NOT RUN on the file; the floor's own `quotescan` was clean at HEAD (step 5).
15. `git status --short`: the brief is the only modified file. Scratch copy and patch removed.

# Act 2 (after act 1 was committed as `0de09327` and the sibling released by message)

16. `git cat-file -t 0de09327` = commit; HEAD now `0de09327`; tree clean before writing.
17. Read the held sibling whole (2 questions, 7 facts, 3 measured facts, 6 observations).
18. `git log -1 --format=%B 7f144324`: body screened; no private name; repeats the local date
    and "only a clear fail"; says the pointer names 160/1880.
19. Read `160/2030` (the queue pointer) and `460/090` (the intent record) whole. The pointer
    names 160/1880 as the open pass. `460/090` gives the quoted phrase, the time (about 10:20
    local, labelled), the filing's "only a clear fail" wording, the instruction to put readings
    beyond his words to him, the author's three bar answers and his 2026-12-05 answer.
20. Bodies of `2333dd9a`, `0f5ca4d2`, `5f7692a7` read; `grep -n -i borderline` on the `160/1690`
    item: no hit.
21. Reconcile: no new finding, none withdrawn; BO2 and BO7 strengthened; two deferred checks
    closed as sound. Appended `### Reconcile` to the brief and updated its Status line.
22. Ran `datescan`, `spellscan`, `wrapscan`, `linkscan`, `reviewscan`, `attribscan` on the brief.
    No tool call was refused in act 2. First read attempt failed on a shell quoting slip
    (`====` parsed by zsh); re-run with a different separator.
