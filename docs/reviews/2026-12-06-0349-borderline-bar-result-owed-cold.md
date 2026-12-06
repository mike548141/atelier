# Cold review — a borderline result on the review bar counts as owed (`160/2030`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2030-rule-4-cold-pass-queued-borderline-bar-result.md`
**Status:** QUEUED, 2026-12-06 — briefed, not started; waiting on the principal's approval of
the review tier. No pass has run.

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
