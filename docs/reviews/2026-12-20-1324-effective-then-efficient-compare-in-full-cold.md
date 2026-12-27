# Cold pass — the right model is effective first, then efficient (`440/010`), and a check compares in full (`350/010`) (`160/2110`)

**Status: ACT 1 SAVED 2026-12-27T22:39Z — Sound with findings (0 MAJOR · 10 MINOR · 3 NOTE),
phase 1 of a Fable cold pass under an off-tier orchestrator, disclosed in the verdict's
provenance. Act 2 (reconcile against the barred items and the held sibling) not yet run. Nothing
applied: the findings are the principal's to decide. Queued 2026-12-20 UTC.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `4571bcb5`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2110-rule-4-cold-pass-queued-effective-then-efficient-and-compare-in-full.md`

**Pass type:** doctrine cold pass, per `docs/method/REVIEW.md` rule 4. Two rules land in one
commit: a rewrite of how every session picks a model (`ECONOMICS.md` § *Match the model to the
job*) and a new how-we-build rule for any check that decides something (`PRINCIPLES.md` §5,
*Compare in full*). Doctrine by function (rule 3): the findings are the principal's to decide.
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `EF` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** small to medium. One doctrine commit: about 74 changed lines in
`ECONOMICS.md`, 19 added in `PRINCIPLES.md`, 4 to 11 in each of `EVIDENCE.md`,
`DATA-PROTECTION.md`, the `ECONOMICS.md` template, `README.md`, `docs/method/README.md` and
`CHANGELOG.md`. The weight is in judgement, not volume: both rules bind every child.

**Why it earns a review.** Both rules are text a session obeys with no machine behind it, and
both fail silent.
- *Effective, then efficient* is the test every model pick in every child is made by. Its worst
  failure is a pick justified by a whole-job saving nobody measured (a dearer model, chosen on
  a sentence), or a weak model passed as effective because the rule's "evidence that they do
  that kind well" can be read loosely. Overspend looks like ordinary use, and a weak pick looks
  like a finished job until its output is relied on.
- *Compare in full* is the rule every check that authorises a deletion, an overwrite or a
  publication is judged by. Its worst failure is a check trusted as exact when it is not, or a
  rule worded so strictly (or so widely) that it is ignored. A weakened check prints the same
  tick as an exact one, and the rule itself says no scanner enforces it: a reader is the only
  net.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrator) and its
  Opus 5.5 worker `qr-4817-econ`, which wrote the delta (`e6033354`) and landed the pointer
  (`3a6da9af`), per the pointer's own text.
- **Who wrote this brief:** this brief-writer (transcript id `4571bcb5`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`4571bcb5`); queue run
  `4817868d`, its worker `qr-4817-econ` and everything it started or instructed; the session
  that started this brief-writer (below).
- Started by: 5ec7b52c
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch
  prompt (the item number, the method, landing steps, where the held sibling goes, and the
  pointer's first line, quoted as the words that make the review owed). It carried no framing
  of the delta beyond that. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; `REVIEW.md` rule 2 and § *Whether
  work earns a review at all*; the newest brief in `docs/reviews/` above its verdict divider,
  for house form; **the pointer `160/2110` whole, and the items `350/010` and `440/010` whole,
  including the builder's 2026-12-14 notes (what was written where, the sweep's eleven hits and
  what it cleared) and each item's three bar answers**; the two section READMEs (`350`, `440`);
  the first 30 lines of `350/020`; the delta read body-free through `coldsweep --commit`; the
  commit subjects and stats on the delta paths; one live run of the re-run lines below. It
  opened no verdict file and no delta commit's message body. Its harness also loaded user-level
  instruction files holding private context this brief does not carry. Everything evaluative
  it formed is in the held sibling.

## The acceptance test

Two commissions, each in the principal's words. Judge the work against them, not against the
builder's account.

- **`440`, 2026-11-12, verbatim** (from `docs/roadmap/440-economics-effective-then-efficient-mike-commissioned/README.md`):
  *"I need to update the doctrine economics to take Claude budgets vs actual expenditure over
  and above plan costs into account more. This principle is still the same, we use the right
  model for the job and to be right the model must be effective which means capable of
  understanding and delivering the quality required that the specific job requires. There is
  a big difference between capabilities to do research, to develop code, to test code, to
  provide insights, and to write great papers (advice, reports, presentations etc). Secondly
  to be right it must be the most efficient model for the job, and that does not always mean
  the cheapest per token which is where we need to consider are we using Claude's weekly
  budget, platform API and other things that cost real money over and above my Claude plan at
  the time. That includes costs outside Claude like GitHub actions minutes etc. Sometimes a
  "more expensive" model like fable will deliver a job cheaper and to the same or better
  quality than "cheaper" models like opus, sonnet, and haiku."*
  His earlier ruling the new text must stay consistent with, 2026-09-19, as `ECONOMICS.md`
  quotes it: *"the cheapest model that can do a good job is the one that should be used for
  every job including orchestration."*
- **`350`, 2026-08-23, verbatim** (from `docs/roadmap/350-verification-must-be-exact-not-probable-mike-comm/README.md`),
  on a data-integrity check that compared the first 16 hex characters of a SHA-256 and was then
  defended by odds: *"assumptions like '64 bits is still far past accidental collision on
  manifests this size' are not acceptable when we are talking about potential for data loss…
  I need you to understand that I consider that unacceptable in all future endeavours."*
  The `350` README around his words is the filing session's framing (written before the build,
  so it is intent, not the builder's account): read it whole as what the rule was built
  against, and judge whether the rule keeps or widens it.
- **The house frame:** `docs/method/00-APEX.md` (never a claim stronger than its evidence);
  `AUTONOMY.md` § *Always confirm* (spend beyond the plan stays the principal's); `REVIEW.md`
  (review runs on the tier he names). V1: no sentence in the delta may claim more than the
  repo has measured.

No record the brief-writer read carries a ruling of the principal's on the delta's wording. The
delta itself labels which parts are his words and which are "the repo's reading": test that
labelling.

## What the work is

The pointer names its delta as the paths `docs/method/ECONOMICS.md`, `docs/method/PRINCIPLES.md`
§5, `docs/method/EVIDENCE.md` §14, `docs/method/DATA-PROTECTION.md`,
`docs/build/templates/docs/ECONOMICS.md`, `README.md`, `docs/method/README.md` and `CHANGELOG.md`,
over "the commits that close `350/010`, up to and including the commit that lands this pointer".
Resolved by the brief-writer:

- **`e6033354`** — `method: pick a model effective then efficient; compare in full`: every
  delta path above. It also edits the `350/010` and `440/010` items (board files, barred until
  phase 2; not delta).
- **`3a6da9af`** — the commit that lands the pointer; board files only, so nothing in it is
  delta.

First confirm your tree holds the delta, then read it body-free:

```
for c in e6033354 3a6da9af; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
python3 tools/coldsweep.py --root . --commit e6033354 --path docs/method/ECONOMICS.md \
  --path docs/method/PRINCIPLES.md --path docs/method/EVIDENCE.md \
  --path docs/method/DATA-PROTECTION.md --path docs/build/templates/docs/ECONOMICS.md \
  --path README.md --path docs/method/README.md --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: `e6033354` also edits the two intent items, which are barred
until phase 2.

**Later commits on the delta paths.** `git log --oneline 3a6da9af..HEAD -- docs/method/ECONOMICS.md
docs/method/PRINCIPLES.md docs/method/EVIDENCE.md docs/method/DATA-PROTECTION.md
docs/build/templates/docs/ECONOMICS.md` listed one at `5d06c853`, the HEAD this brief was
written at: `3b251fb6`, which adds two paragraphs to `EVIDENCE.md` (in §9 and §18)
and touches neither §14 nor any line this delta wrote. `README.md`, `docs/method/README.md` and
`CHANGELOG.md` have many later commits. All later commits are out of scope except where they
change, undo or contradict a line this delta wrote: attribute every line you judge (`git
blame`) and say in your scope line which later commits you met.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. The right model is "effective first, then efficient", asked in that order: (1) can it
   understand this kind of job and deliver the quality this job needs; (2) of those that pass,
   which costs least for the whole job.
2. "Doing one kind well is not evidence for another"; a model that fails question 1 "is out,
   whatever it costs".
3. The whole-job count runs "to the accepted result, retries, rework and review included,
   across everything that costs real money", naming the weekly budget, platform API and CI
   minutes.
4. "Unmeasured here: this repo has not run one job on two models and compared cost and
   quality." The principal's "sometimes a more expensive model … will deliver a job cheaper"
   is "a reason to ask question 2 of the whole job, not evidence for picking the dearer model".
5. *In the moment*: name the kind of work; keep the models with evidence they do it well, "or
   whose failure a gate would catch"; read what each would draw on now; take the least for the
   whole job; say which tier you took; record a hand-up or a redo. The choice is the
   principal's where he has named the tier, where the pick spends beyond the plan, or where a
   self-check guard trips. "His words are quoted; the whole-job count and this paragraph are
   the repo's reading."
6. The 2026-09-19 ruling "is the same rule as the two questions above (the repo's reading)":
   "can do a good job" is the first question and "cheapest" the second, "for the whole job and
   never per token".
7. CI minutes "are part of the same choice as the model": "a cheaper model that takes more
   pushes to go green has spent those runs too".
8. § *One doctrine, tiered authority* no longer says a dearer model "is often the cheaper way";
   it points up to § *Match the model to the job*.
9. The template's paragraph carries the rule to children; the changelog's adopter action tells
   them to copy it and to "look at your own checks for a shortened value that reaches a
   comparison, starting with any that authorises a deletion".
10. *Compare in full*: a check that decides something compares the whole value, "never a digest
    cut to a prefix, a sample standing for the set, or size and time standing for content";
    shorten for display only, after the comparison.
11. Where the failure would be irreversible ("a deletion, an overwrite, a publication") the
    check is exact, and "long odds are not an answer: a probability is a model, and the check
    owes evidence".
12. A residual that cannot be removed "is printed in the check's own output"; a cheaper check
    "names what it compared".
13. Scope: "self-inflicted weakening": "SHA-256 is itself probabilistic, and using all of it is
    enough".
14. "No scanner: whether a shortened value reaches a comparison takes a reader."
15. Provenance: the principal's words "are about data loss; the wider rule is the repo's
    reading".
16. `EVIDENCE.md` §14 and `DATA-PROTECTION.md` (irreversible act: corroborate, "comparing them
    in full") point to the rule and agree with it.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** The two questions, as written, are what the principal's `440` words say, and the
  delta's labels ("his words" against "the repo's reading") are placed where his words stop.
- **A2.** The 2026-09-19 ruling and the two questions are one rule, not two that can pull
  apart on a real pick (find a pick where "cheapest that can do a good job" and "effective,
  then least for the whole job" give different answers, or show none exists).
- **A3.** A session can follow *In the moment* with what it has at the moment of picking: the
  evidence question 1 asks for exists somewhere it can read, and "what each would draw on now"
  can be read off something real. Name where, or show it cannot.
- **A4.** "Or whose failure a gate would catch" does not readmit, through question 1, the
  per-token pick the commission rejects.
- **A5.** Every other place in the house that tells a session how to pick a model now agrees
  with the two questions (V3): sweep for it, do not trust the delta's list of edited files.
- **A6.** *Compare in full* is strict enough to have stopped the case it was written from, and
  not so wide that it binds every display truncation, every sampled report or every
  size-and-time cache, so that it will be ignored (the commission's own warning about rules
  that pretend probability away).
- **A7.** "Irreversible (a deletion, an overwrite, a publication)" names the class the
  principal's words cover ("potential for data loss"), and the rule's widening beyond data
  loss is labelled as the repo's, as claim 15 says.
- **A8.** "No scanner … takes a reader" leaves a reader who will in fact meet the rule when it
  matters: name which surface (a review checklist line, a template, the onramp) puts the rule
  in front of whoever writes or reviews a deciding check, here and in a child.
- **A9.** "Unmeasured here" (claim 4) is true at your HEAD, and nothing else in the house
  states the dearer-is-cheaper claim as settled.

## Scope

The widest the work admits: intent, decisions, assumptions, design and docs (this delta has no
code and no tests), and the real-world behaviour of a session obeying the text. The lenses
organise it; they do not bound it. Anything not named a non-goal is in scope, and a non-goal
that fences off the risk is a finding.

**Non-goals:** the code fixes filed from `350/010`'s sweep as `350/020` (their own changes and
any pass on them), except where the delta's wording claims something about them; `440/010`'s
part (d), the measured two-model comparison, which the delta says is not done; the person-local
mapping of which model clears which bar, which lives outside this repo by design. Whether the
sweep behind `350/010` was complete is not in the pointer's delta: say in your scope line
whether leaving it out hides a risk the rule depends on.

## The four lenses

1. **Approach & assumptions.** Is "effective, then efficient for the whole job" the right
   reading of the `440` commission, and is the whole-job count something a session can
   actually make, or a sentence that justifies any pick after the fact? Does folding the
   2026-09-19 ruling into the two questions change what that ruling says? Is *Compare in full*
   the right rule for the `350` case, in the right place (a how-we-build principle, not a safety
   floor), and is "takes a reader" an honest answer or a gap?
2. **Correctness & quality.** Work claims 1–16 against the delta and the house: each quoted
   phrase matches its source verbatim (the two READMEs, the 2026-09-19 ruling where it is
   recorded); each label is placed right; no sentence claims a measurement the repo lacks (V1).
   Re-drive *In the moment* on two or three concrete picks you construct (a doctrine edit, a
   bulk mechanical change, a research read) and say where it decides and where it does not.
   Re-drive *Compare in full* on concrete checks: a short git SHA used as identity, an mtime
   cache, a `head -n` sample in a report, a display-only short digest; say which the rule
   forbids, which it allows, and whether a reader could tell from the text alone.
3. **Completeness / harvest.** Every mirror site (V3): the template against its parent, both
   READMEs' summaries, the changelog's adopter action, and every other doctrine, skill, prompt,
   template or tool docstring that tells a session how to pick a model or how to compare.
   Start from `git grep -n -i "cheapest model\|cheapest per token\|cheapest-drawing\|most
   capable\|compare in full\|prefix of\|spot check" -- . ':!docs/sessions' ':!docs/reviews'
   ':!docs/roadmap'` and widen it. One home for each rule (V4). What the `440` filing listed as
   owed (the wording and its home; what "effective" is per kind of work; what "efficient"
   counts; how a session decides in the moment) against what landed: name any part not
   delivered and whether the delta says so. No internal contradiction (V5) between the new
   § *Match the model to the job* and the rest of `ECONOMICS.md` (the billing states, the
   self-check, § *Cost is the lowest precedence*, § *One doctrine, tiered authority*).
4. **Security & privacy**, mandatory. Design altitude: *Compare in full* is itself a security
   rule (a weakened integrity or publication check is how private data or a tampered file gets
   through); judge whether its wording covers the integrity checks a supply-chain or
   publication gate relies on (signature trust lists, pins, digests), checked against an open
   catalogue (OWASP Top 10 A08, *Software and Data Integrity Failures*). The economics rule:
   whether "effective" can be satisfied by a model that has not shown it handles private data
   or secrets safely, where the job touches them. Privacy of the text: the delta and the
   provenance sentences quote the principal and describe a child's incident; confirm nothing
   names a private repo, host or person beyond `docs/PERSONAL-DATA.md`'s closed list. There is
   no code in the delta: `/security-review` cannot reach it, and a clean run over markdown
   weighs as nothing; discharge it in one line with those grounds.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The delta records no live proof of its own: its one empirical sentence is
"Unmeasured here" (claim 4), which you confirm or damage at your HEAD (A9). The brief-writer
ran each line below once, on 2026-12-20 UTC, at HEAD `5d06c853`, from the worktree root, with
Python 3.14.6 on `PATH`; its results are in the held sibling. Read exit codes explicitly. Check
`uptime` first; run one heavy process at a time.

```
for c in e6033354 3a6da9af; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
nice -n 10 python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1324-effective-then-efficient-compare-in-full-cold.md \
  --commit e6033354 --commit 3a6da9af; echo "exit=$?"
```

The second line is the reviewer's checklist: work through what it prints.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why. No push,
  no write to GitHub, no write to any child.
- **Never print a secret** or any personal data. Probes (constructed picks, sample checks) live
  under your scratchpad, deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Child repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by
  bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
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
prior verdict in `docs/reviews/`, every delta commit's message body, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer included), and
these beyond their first line, since their notes carry the builder's account (what it wrote
where, its sweep, its bar answers):

- `docs/roadmap/350-verification-must-be-exact-not-probable-mike-comm/010-decide-the-rule-then-sweep-for-discounted-checks.md`
- `docs/roadmap/350-verification-must-be-exact-not-probable-mike-comm/020-fix-the-checks-that-compare-less-than-they-claim.md`
- `docs/roadmap/440-economics-effective-then-efficient-mike-commissioned/010-update-economics-effective-then-efficient-and-count-real-spend.md`

The two section READMEs (`350`, `440`) are not barred: they are the commissions, quoted above.
The held sibling, `atelier--2026-12-20-1324-effective-then-efficient-compare-in-full-cold.deferred.md`,
is kept outside the tree and released to you once your findings are committed. The delta's own
text, including its labels and the changelog's account, is the delta, and reading it is never
barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/350-verification-must-be-exact-not-probable-mike-comm/010-decide-the-rule-then-sweep-for-discounted-checks.md \
  --also-exclude docs/roadmap/350-verification-must-be-exact-not-probable-mike-comm/020-fix-the-checks-that-compare-less-than-they-claim.md \
  --also-exclude docs/roadmap/440-economics-effective-then-efficient-mike-commissioned/010-update-economics-effective-then-efficient-and-count-real-spend.md \
  "cheapest model|effective first|whole job|Compare in full|cut to a prefix"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, run the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered `EF1`… , each with its evidence and a counselled fix, below a divider in
   this file. Commit them. That commit is the point after which deferred material may be read.
3. Phase 2: open the barred items, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed
   at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3). Record your method beside the findings: what you examined, in
   what order, for which check, each with its exact command or file and line and its result,
   and what you left out and why. The findings are the principal's to decide (rule 3), after
   the plain-language account the apex requires.

---

# Verdict — act 1 (phase 1: the reviewer's own findings, before any deferred reading)

**Sound with findings — 0 MAJOR · 10 MINOR · 3 NOTE.** Written 2026-12-27T22:39Z at HEAD
`e5850279`. Both rules are sound to rely on as they stand. Ten findings want a decision, one of
them (`EF1`) shown by a probe. The findings are the principal's to decide (rule 3); nothing was
applied.

In plain words:

- **The model rule** says the right thing in the right order, quotes him exactly, and is honest
  that nobody has measured the dearer-is-cheaper claim. Its weak point is the paragraph that says
  how to decide in the moment: three of its inputs have nowhere a session can read them, so a
  session will still decide much as it did before.
- **The compare rule** would have stopped the case it was written from. Its weak points are its
  edges: its first sentence says "never" and its fourth allows the same thing with a label; the
  cheaper-check allowance is not fenced off from the irreversible case; and the house's own
  publication gate does not keep it yet.

## Provenance (rule 4, V7)

- **Review tier:** Fable, the newest version, checked at selection by the orchestrator. **The
  model I find myself running as:** Fable 5.2, id `claude-fable-5-2`, as my harness states it.
- **Spawned by** the per-pass orchestrator, headless Opus 5.5 session `5c35de00`: off-tier,
  holding the context partition and committing the records, forming no finding and writing no
  severity. It was started for this pass by drain session
  `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`.
- **Barred set, as the orchestrator gave it:** the brief bars the brief-writer `4571bcb5`, queue
  run `4817868d`, its worker `qr-4817-econ` and everything it started or instructed, and the
  brief-writer's starter `5ec7b52c`. Neither the orchestrator nor the drain session is any of
  those, and neither wrote the brief or the delta. I was not started or instructed by a barred
  session. This is what I was told; I have no means of checking session ancestry myself.
- **On record about the drain session** (a fact the orchestrator was given, not one it formed):
  it wrote no brief, started no brief-writer and built none of the work under review; on
  2026-12-27 UTC it reworded the Status line of four briefs of 2026-12-20 from waiting to not run
  yet, and changed nothing else in them.
- **Approval:** the principal approved this drain on Mon 2026-12-28 about 00:10 NZDT by typing
  the review run command with no further words, and at about 10:55 NZDT added "Keep pushing".
  That is the approval of the review tier this brief waited on.
- **What the orchestrator told me** is quoted whole in *Attachment A* below (the spawn prompt,
  which holds the barred-set choice). **Each absolute path in it is replaced by a named
  placeholder** (`<WORKTREE>`, `<REVIEW_LOG>`), and it is re-wrapped to this file's width; no
  word is changed. No resume message was sent in act 1. The act-2 release message will be quoted
  in act 2.
- **Contact:** no author session, and no session other than the orchestrator, contacted me.
- **Review worktree:** `<WORKTREE>`, the drain's worktree `atelier-160-2110-2207`, detached at
  `e5850279`. I wrote only this file and my review log.
- **Exposure before and during act 1, disclosed.** Before the brief: the repo's `CLAUDE.md`; a
  five-line commit list (the drain's own claim and review commits); user-level instruction files
  my harness loaded, holding private context this record does not carry. I skipped the
  session-log step and the open-PR step. During act 1, material that reads as an author's
  account, none of it about this delta's wording: `CHANGELOG.md` 1198–1206 and `tools/README.md`
  455–470 (the `350/020` fix to `leakscan`, met while probing `EF1`); comments in
  `tools/leakscan.py`; the first line only of `350/010`, `350/020` and `440/010`; two
  instrument items (`210/420`, `210/770`); one-line census rows and board titles in sweep
  output. The brief's own provenance paragraph mentions the size of the builder's sweep; I ran
  my own probe and relied on no figure of the builder's. One count-only search (`git grep -l`)
  touched the barred stores to confirm the `EF` prefix is free and printed file names only. No
  `--include-barred` sweep was run. The held sibling and every barred item stayed unopened.

## Scope

The delta is `e6033354` on the eight named paths, read body-free. `3a6da9af` is board files
only. Later commits met on the delta paths: `3b251fb6`, `0cd95a22`, `f6f8542e`, `709f6767`,
`ec21255d`, `45260e49`, `6b4a6c13`, `fa156ad5`, `2ed4539e`, `5a2cf580`, `401bc669`, `777eed27`,
`c4be9baf`, `9154e9c0`, `58719233`. Every line judged was attributed with `git blame`. None of
those commits undoes a line the delta wrote; `777eed27`, `6b4a6c13` and `45260e49` changed lines
the delta had only re-flowed; `709f6767` rewrote the neighbouring hash bullet (bears on `EF3`).
One commit outside the delta paths contradicts a delta line and is in scope on that ground
alone: `6f7f893f` (`tools/leakscan.py`, `EF1`).

**The non-goal on the `350/010` sweep does hide a risk, and I say which.** The rule's wording
does not depend on that sweep. The house's claim to keep its own rule does. My probes met three
places where a house tool decides on less than the whole at HEAD: `leakscan`'s short-digest
window (`EF1`: labelled and dated), `ccarchive`'s skip by modification time (labelled), and
`ccclose`'s match of a claim to a session by 8 characters (not labelled; read, not adjudicated).
Whether every such place was found is `350/020`'s and any pass on it, not this pass's.

**Not done, and why:** the archive `docs/roadmap/990-done-before-the-split/` was not searched
for a measured two-model run (barred until act 2; `A9` is confirmed for the rest of the tree and
finished in act 2). `/security-review` was not run: the delta is markdown only, which that
scanner excludes, so a clean pass would weigh as nothing. The OWASP 2021 page returned only a
redirect notice; the 2025 page and two CWE pages were read through the harness's fetch tool,
which returns its own rendering, not a byte copy. No child repo was opened (count: 0). No live
system was written to; the only outside reads were those public pages. The whole test suite was
not run: the delta has no code and no tests, and each tool I needed ran alone under `nice`.

## Re-runs

- `git merge-base --is-ancestor` for `e6033354` and `3a6da9af` → `exit=0`, `exit=0`.
- `tools/checklist.py --brief … --commit e6033354 --commit 3a6da9af` → `exit=0`; 7 shared lines,
  0 local ("None declared"), 4 sections from the brief.
- `tools/coldsweep.py --commit e6033354 --path` ×8 → `exit=0`; 8 files, +110 −31; message body
  not printed.
- The brief's sweep with its four `--also-exclude` paths → `exit=0`; 53 hits over 954 files,
  1198 files excluded as barred.
- **Finding prefix `EF`: confirmed free.** A file-names-only search of `docs/reviews`,
  `docs/roadmap`, `docs/sessions` and `docs/ROADMAP.md` for an `EF<digit>` token found this
  brief and no other file.

`uptime` at start: load averages 232, 273, 155; later 612. Every tool ran alone, under `nice`.

## My own load-bearing assumptions, named first (lens 1)

- **M1.** A session can obtain each input *In the moment* names. Damaged → `EF5`.
- **M2.** The whole-job count cannot carry a dearer pick with nothing behind it. Damaged in
  part → `EF6`.
- **M3.** The new block and the paragraphs left standing give one answer. Damaged → `EF8`.
- **M4.** *Compare in full* has one reading at an irreversible act. Damaged → `EF2`.
- **M5.** The house's own deciding checks keep the rule as worded. Damaged, by probe → `EF1`,
  `EF3`.
- **M6.** Whoever writes or reviews a deciding check will meet the rule. Damaged → `EF4`.
- **M7.** Every quotation is verbatim and every label sits where his words stop. Holds.

## The brief's assumptions

- **A1 holds.** All five quotations in the new block and the one in the principle match their
  source character for character; no unquoted sentence is passed as his (`EF13`, a note).
- **A2 holds as a labelled reading.** The two rules part only where "cheapest" is read per
  draw, and his 2026-11-12 words ("This principle is still the same"; "does not always mean the
  cheapest per token") retire that reading. The per-draw wording still stands in three
  sentences (`EF8`).
- **A3 damaged.** No register or index of which model does which kind well; one recorded class
  in the tree; no named place for a hand-up or redo; no instrument reads the weekly meter
  (`EF5`).
- **A4 holds in part.** The clause admits a model with no evidence; it is needed, or nothing
  untried could be tried; it is worded as a pass, not a trial (`EF7`).
- **A5 holds, with a gap.** Twelve sites outside `ECONOMICS.md` and its template tell a session
  how to pick; none contradicts the two questions; none carries "whole job" (`EF8`).
- **A6: the strict side holds, the wide side is damaged.** The rule would have stopped the
  16-character case. Its first sentence is wider than the house keeps (`EF2`, `EF3`).
- **A7: the label holds; the widening is not kept.** The label is there. The widening to
  publication is not kept by the house's own publication gate (`EF1`).
- **A8 damaged.** No checklist line, skill, template or onramp carries the rule (`EF4`).
- **A9 holds for the tree outside the barred archive.** No run of one job on two models found;
  no other sentence states the claim as settled. The archive check is owed in act 2.

## Findings

Each carries the class I would recommend under `REVIEW.md` § *When a finding is fixed before
use*: an **issue** is shown happening; a **risk** is not.

### `EF1` — MINOR · issue (shown) — the house's publication gate does not keep the exact tier

**Evidence.** `PRINCIPLES.md` 279–281 (delta): "Where the failure would be irreversible (a
deletion, an overwrite, a publication), the check is exact". `tools/leakscan.py` 1412–1418 at
HEAD: a manifest entry shorter than 64 characters matches by `startswith` until
`SHORT_DIGEST_UNTIL`, 2027-03-15 (line 1358), with 16 characters the floor (1312). The comment
at 1355–1357, `tools/README.md` 461–466 and `CHANGELOG.md` 1201–1206 each say the date is "a
run's choice … not the principal's". The lines are `6f7f893f`, about seventy minutes after the
delta. Probe, in a scratch directory with constructed bytes: a tracked binary and a manifest
line holding the first 16 characters of its SHA-256 → `leakscan` **exit 0**, with "WARNING ONLY
until 2027-03-15". Control: same file, empty manifest → **exit 1**, `binary-unlisted`. atelier's
own manifest holds two entries, both whole; a child's may not.

**Why it matters.** Sixteen characters of a SHA-256 is the very comparison the commission was
about, and the reason the window is harmless is the reason he ruled out: the odds. His words
cover data loss; publication is the repo's own widening. So the repo wrote a tier and, about an hour
later, did not keep it, on a date it says is not his. The warning does name what was compared,
so nothing is hidden. The rule has no sentence for a dated exception, and the residual here can
be removed today (the gate already prints the whole digest to paste).

**Counselled fix.** Put two questions to him: does a publication belong in the exact tier, and
does the window to 2027-03-15 stand. If the tier stays: either the window ends now, or the rule
gains one sentence saying a dated exception to the exact tier is the principal's to grant and is
printed by the check each run. The code is `350/020`'s, not this pass's.

### `EF2` — MINOR · risk (irreversible kind) — the cheaper-check clause is not fenced off

**Evidence.** Lines 279–285. After "the check is exact" comes "A residual that cannot be removed
is printed in the check's own output …; so a check that must be cheaper names what it compared".
"So" makes the cheaper check an instance of a residual that *cannot* be removed, and nothing
limits it to acts that can be undone. "Must" has no test and is judged by the check's author.
The filing set two tests the rule does not carry (the `350` README): "remove it, if removing it
is possible at all" and "If exactness is genuinely impossible" (53–58), and that the exact
option was free (32–36). The precedence ladder puts protecting data first and cost last
(`PRINCIPLES.md` 704–719).

**Why it matters.** On the commission's own kind of job (tens of terabytes), a session can read
the text as: a full re-hash is slow, so the check must be cheaper, so it prints "size and time
match", and the deletion is authorised on that. Held at MINOR because the bold sentence stands
unqualified, the label still reaches the person deciding, and destructive data acts are
always-confirm (`DATA-PROTECTION.md` 63–71).

**Counselled fix.** Split the sentence. At an irreversible act the only residual allowed is one
no amount of work removes, and cost is never the reason. "A check that must be cheaper" applies
only where the failure can be undone, and says what it compared. Add the filing's test: where
the whole comparison costs the same, there is nothing to weigh.

### `EF3` — MINOR · risk — "never" in sentence one, allowed with a label in sentence four

**Evidence.** Line 276–279: "compare the whole value, never a digest cut to a prefix, a sample
standing for the set, or size and time standing for content". Line 284–285 then allows a size
and time comparison that names itself. `instruments/ccarchive` 259–260 skips a file on
modification time alone and line 3621 prints "unchanged by modification time (not content;
--audit compares the bytes)": the house keeps the fourth sentence, not the first. Four checks
driven through the text: a display-only short digest is plainly allowed; a short commit id, a
modification-time cache and a sampled report cannot be classed from the text alone. A short id
handed to git is resolved in full or refused as ambiguous; the same id compared as text is a
cut comparison; the rule does not tell them apart. The house names commits by 7 or 8 characters
and sessions by 8, in this brief's barred set among other places, and `instruments/ccclose`
1529–1542 decides whose claim a board line is by that 8-character match. The neighbouring hash
bullet (line 257, `709f6767`) treats a cut digest as a matter of strength, not a ban.
`DATA-PROTECTION.md` 35–37 calls its own rule "Narrow on purpose" in the sentence that points
here.

**Why it matters.** The filing warned that a rule which pretends too much "will be ignored the
first time it collides with reality" (`350` README 40–43). A first sentence the house does not
keep teaches readers that the rule's "never" is negotiable, including where it is not.

**Counselled fix.** Say what the house keeps, as three plain rules: a shortening made for
display never reaches a comparison; at an irreversible act the comparison is whole; elsewhere a
lesser comparison is allowed only when its output says what it compared. Say what "decides
something" covers, and name the lookup case (a short id given to a resolver that refuses an
ambiguous match is not a comparison). Decide whether 8-character session ids are inside the rule.

### `EF4` — MINOR · risk (silent kind) — "takes a reader", and no reader is named

**Evidence.** Line 287. The rule or a pointer to it stands in `PRINCIPLES.md`,
`DATA-PROTECTION.md` 34–35, `EVIDENCE.md` 270–272 and the changelog. It is in no skill, no
template, not in `REVIEW.md`'s lens 4 or standing checklist. The house has a home built for
this: `tools/README.md` 3546–3547, "A rule that needs a reviewer's judgement goes in `checklist`
instead", and `checklist.py` printed "None declared" for this repo on this pass. The adopter
action (`CHANGELOG.md` 1299–1301) names one of the rule's three weakenings, "a shortened value".

**Why it matters.** A weakened check prints the same tick as a whole one. With no scanner and no
named reader, the rule is met only by someone who already knows to look for it.

**Counselled fix.** Add one `checklist` line to `.atelier-floor.json`, scoped to `tools/**` and
`instruments/**`, so `checklist.py` hands it to the reviewer of any change to a check. Name that
line in the rule in place of "takes a reader". Widen the adopter action to all three weakenings
and tell adopters to add the same line.

### `EF5` — MINOR · risk — *In the moment* asks for evidence and a record with no home

**Evidence.** `ECONOMICS.md` 37–41: "keep the models with evidence that they do that kind well …
Record a hand-up or a redo: it is the evidence the next pick needs." The text does not say what
counts as evidence or where it is read. The tree holds one recorded class (372–384: the mid tier
on well-floored builds of known patterns, four runs). The hand-up rule records to "session log /
queue" (319–320), which has no index by model or kind. The footer's list of what is person-local
(515–520) does not include which model does which kind. For "read what each would draw on now",
`skills/fleet/plan.md` 111–113 says "no instrument reads the plan's weekly meter". Driven on
three picks: a bulk mechanical change is decided; a doctrine edit is decided only by the older
sections; a research read is not decided.

**Why it matters.** This is the brief's first worst case: "evidence" read loosely. With no store
to read, the evidence a session uses is its own belief about a model, and the record it is told
to leave is one the next session cannot find. `PRINCIPLES.md` §11 met the same shape and fixed
it with a register: "Without the register, *watch the field* names nobody who watches."

**Counselled fix.** In the paragraph, name what counts (the standard already at 366–370: a
trial's floor evidence, a recorded hand-up or redo, a dated ruling), where it is read (the
trials recorded in this file; the person-local seat mapping, added to the footer's list), and
the one place a hand-up or redo is recorded. Say where "what each would draw on" is read from,
and that the weekly meter is not machine-readable today.

### `EF6` — MINOR · risk — the whole-job count needs no stated basis and has no default

**Evidence.** Question 1 asks for evidence; question 2 (24–29) and *In the moment* ask only
"take the least for the whole job; say which tier you took, and go". Lines 33–35 rightly bar
citing his sentence as evidence for the dearer model; they do not bar a session's own forecast
of retries. What bounds a dearer pick: guard 1 of the self-check (162–165, a premium-draw model
doing a *build*) and the spend floor. What does not: a dearer plan-included pick for work that
is not a build (his other kinds: research, insights, papers), and a pick made for an agent
(`tools/modelguard.py` checks only that a model is named). The default sits in the older text
only, 308–312: "the cheaper model that passes the test wins".

**Why it matters.** The brief's other worst case: a dearer model chosen on a sentence. The count
cannot be computed beforehand (nothing measured; three meters in three units), so it is a
forecast, and an unstated forecast can justify any pick after the fact.

**Counselled fix.** One sentence: with nothing recorded for this kind of work, the
cheaper-drawing model that passes question 1 is taken; a pick that goes dearer on whole-job
grounds names the record it rests on, in the line that states the tier.

### `EF7` — MINOR · risk — the gate clause passes question 1 with no evidence of effect

**Evidence.** Line 37–39: "or whose failure a gate would catch". Question 1 itself says a model
that fails "is out, whatever it costs" (22–23). The house's own trial found the limit of the
clause: "The discriminator is floor density, not nominal class", and the one failure was a novel
mechanism whose floor was thin (378–384). A gate catches what it tests for.

**Why it matters.** A floor of some kind exists for most work here, so the clause is the common
route through question 1. It does not bring back the per-token pick his words reject, except for
gated work with nothing measured, where a failure is caught. It is needed: without it no untried
model could be tried.

**Counselled fix.** Word it as a trial: a model with no record for the kind may be tried where a
gate would catch its failure and the floor is dense for that item; the result is recorded and
becomes the evidence. Point at 366–384, not only at the section head.

### `EF8` — MINOR · risk — "cheapest" is still defined per draw, beside "never per token"

**Evidence.** Delta, 87–88: "'cheapest' is the second, for the whole job and never per token".
Standing, same file: 67 "the cheapest-drawing tier that genuinely does it"; 92 "cheapest-drawing
tier that genuinely does the building" (in the paragraph that tells a session to pick without
asking); 289–293 "'Cheapest' is judged against the marginal token's billing state and draw-down
rate … Read the billing state first, then pick the tier within it". Two orders of work for one
decision (billing state first; effective first). Two lists of what overrides a session's pick,
41–44 and 95–98, that do not match: the per-run override is missing from the first, and "The
only things" in the second leaves out the first's items. Outside the file, twelve sites say
"cheapest … that does the job well" and none says "whole job"; one of them is the sentence a
session is shown at the pick, `tools/modelguard.py` 273–277.

**Why it matters.** The delta's point is that cheapest does not mean cheapest per token. A
session that reads the standing default, or the guard's message, still gets the old wording.

**Counselled fix.** Reword 67 and 92 so they survive the whole-job count; at 289–293 say that
billing state and draw rate price each token and the count runs over everything the whole job
takes; make one list of what overrides the default. Decide whether `modelguard`'s message should
say "for the whole job".

### `EF9` — MINOR · risk — *In the moment* names the kind of work, not its stakes (lens 4)

**Evidence.** Lines 18–23 and 37–41 name kind and quality. `AUTONOMY.md` 267–287 sets live-system
authority as "a second axis"; `skills/fleet/sweep.md` 134–135 puts "anything near secrets" on a
named model; `ECONOMICS.md` 63–65 says "risk assigns" the seats. Both README summaries dropped
"by risk" in this delta. The only pointer from the new paragraph to the risk frame hangs off the
gate clause.

**Why it matters.** The brief's lens-4 question: can "effective" be met by a model that has not
shown it handles private data or secrets safely? As worded, yes. Other sections hold the line
and cost stays the lowest precedence (507–511), so this is a gap in the paragraph a session
reads at the pick, not a hole in the doctrine.

**Counselled fix.** Step 1 becomes "name the kind of work and its stakes (`AUTONOMY.md` § *Who
acts*; *One doctrine, tiered authority*)". Restore "by risk" or its equivalent in the two
summaries.

### `EF10` — MINOR · risk — the commission's first sentence is unquoted, its ask a list

**Evidence.** His first sentence (`440` README 5–6): "I need to update the doctrine economics to
take Claude budgets vs actual expenditure over and above plan costs into account more." The
delta quotes five other passages and not this one. What it adds on the point: the list in
question 2, "read what each would draw on now", and the spend-beyond-the-plan stop. Line 25–26
introduces his list as "everything that costs real money", while line 52 says plan-included use
costs "no marginal dollars": his sentence sets the weekly budget beside the things that cost
money beyond the plan, not among them. Nothing says how a share of the weekly allowance compares
with dollars or with metered CI minutes. An open board item (`210/770`, his words 2026-12-01)
records that the house's spend instrument does not yet show real spend.

**Why it matters.** "Least for the whole job" needs one scale, and there are three. In practice
the spend floor sends dollars to him and leaves the rest to judgement, which may be all he
wants; the text does not say so, and the sentence that states his purpose is the one left out.

**Counselled fix.** Quote the first sentence at the head of the section. Ask him what "more"
should change in a pick. Correct "everything that costs real money" to name both: what draws the
plan's allowance, and what costs money beyond it.

### `EF11` — NOTE — the short copies omit the allowance; a withdrawn claim goes unrecorded

The template (7–10) and the changelog (1293–1295) list "API spend and CI minutes" and not the
weekly allowance the parent quotes. The delta removed "a dearer model … is often the cheaper way
to get it done" from § *One doctrine, tiered authority*, a good change under V1, and the
changelog entry does not say a stated claim was withdrawn. Fix: add the allowance to both lists;
add one changelog line.

### `EF12` — NOTE — three small wordings

"Hand-up" in the new paragraph means a model handing work up a tier; elsewhere in the house it
means a child's report (`CLAUDE.md` step 6). "A digest cut to a prefix" names the prefix only; a
short key id is the tail of a fingerprint (the catalogue's class is CWE-187, *Partial String
Comparison*). "No scanner" gives no measurement where the sibling hash bullet gives its own, and
`leakscan` does already see one member of the class (`binary-short-digest`). Fix: "a model's
hand-up"; "a digest cut short"; say what was tried.

### `EF13` — NOTE — the label names two of the repo's readings and leaves two unlabelled

Line 44–45 labels "the whole-job count and this paragraph" as the repo's reading. "So doing one
kind well is not evidence for another" (22) and the "Unmeasured here" stance (33–35) are also
the repo's and carry no label. Harmless, because quotation marks delimit his words throughout.
Fix: "everything outside the quotation marks is the repo's reading".

## The four lenses

1. **Approach and assumptions.** "Effective, then efficient for the whole job" is the right
   reading of the commission: the order is his ("Secondly"), and so is "deliver a job cheaper".
   The whole-job count is a forecast, not something a session can compute (`EF6`). Folding the
   2026-09-19 ruling in changes its "cheapest" from per draw to whole job, which his own later
   words do; the label is honest (`EF8` for the leftovers). *Compare in full* is the right rule
   in the right place: beside the hash rule as the filing asked, with a pointer at the act, and
   not a safety-floor rule because the floor already stops the destructive act. "Takes a
   reader" is honest about the scanner and a gap about the reader (`EF4`).
2. **Correctness and quality.** Claims 1–16 below. Every quotation is verbatim. No sentence
   claims a measurement the repo lacks; the delta withdrew one that did.
3. **Completeness.** Mirrors: template, both summaries and the changelog agree with the parent
   (`EF11`). One home each. Against what the brief lists as owed by the `440` filing: the
   wording and its home are delivered; what "effective" is per kind of work is his sentence and
   one inference, with no word that the rest is undelivered or where it lives (`EF5`); what
   "efficient" counts is a list (`EF10`); how a session decides is a paragraph whose inputs lack
   homes (`EF5`); the measured comparison is not done and the delta says so.
4. **Security and privacy.** `EF1`, `EF2`, `EF9`. Against OWASP Top 10 2025 A08 (*Software or
   Data Integrity Failures*: "verify the software or data is from the expected source and has
   not been altered"): "not altered" is this rule (digests by name, pins and trust lists by
   "the whole value"); "expected source" is the neighbouring hash bullet (257–258); a check
   that is missing altogether is outside this rule's stated scope and is
   `DATA-PROTECTION.md`'s. Privacy of the text: `leakscan` and `secretscan` over the eight delta
   paths and the two commission READMEs both exit 0; the delta names no host, repo or person
   beyond the principal's first name in one attribution line, the house's standing form. The
   `350` README, which is not delta, names the repo its finding came from, as other board
   records do; the delta does not repeat it. `/security-review`: not run, discharged above.

## Claims 1–16

- **1, 2, 3.** Present as worded (10–29). Claim 2's inference is unlabelled (`EF13`); claim 3's
  list mixes meters (`EF10`).
- **4.** Holds outside the barred archive; the archive is owed in act 2.
- **5.** Present; its inputs lack homes (`EF5`), a basis (`EF6`), a tighter gate clause (`EF7`)
  and the stakes (`EF9`).
- **6.** Holds as a labelled reading; per-draw wording remains (`EF8`).
- **7.** Holds; conditional, and it measures nothing.
- **8.** Verified in the diff; the changelog is silent on the withdrawal (`EF11`).
- **9.** The template carries the rule compressed; the adopter action covers one weakening of
  three (`EF4`).
- **10.** Present; the first sentence against the fourth (`EF3`).
- **11.** Present; not kept by the house's publication gate (`EF1`); the cheaper clause (`EF2`).
- **12.** Present; the house's two examples conform (the `leakscan` warning, the `ccarchive`
  line).
- **13.** Holds; it is the filing's own line.
- **14.** Consistent with a probe (62 candidate lines, a reader needed for each); no reader is
  named (`EF4`).
- **15.** Holds; the label is at 292–294.
- **16.** Holds; both pointers reach the rule and agree with it.

## Standing checklist

- **V1.** No sentence in the delta claims a measurement. "It is the evidence the next pick
  needs" promises a record nobody can find (`EF5`).
- **V2.** The delta records no "verified" or "live-proven" claim. Its one empirical sentence,
  "Unmeasured here", holds outside the barred archive.
- **V3.** Mirrors of the delta agree. Twelve other sites carry the older wording (`EF8`).
- **V4.** One home each; the template names its canonical source; `stampscan` exit 0.
- **V5.** Cross-references, by the rule reached: *One doctrine, tiered authority* → the
  catchable-failure rule (293–296); `AUTONOMY.md` § *Always confirm*, Spend → 149–150, "anything
  that costs money or metered usage beyond the plan"; "a guard in the self-check" → 160–168;
  § *Match the model to the job* → the whole-job count; `PRINCIPLES.md` §5 → 276. `pathscan` on
  the seven markdown files exit 0. Contradictions: `EF1`, `EF3`, `EF8`.
- **V6.** Lens 4 above.
- **V7.** Provenance stated in the brief and above.

## Method record

Order of work: model check and `uptime`; the brief whole; `REVIEW.md` whole; the re-run lines;
the delta body-free; `ECONOMICS.md`, `PRINCIPLES.md`, `DATA-PROTECTION.md`, the template and the
two commission READMEs whole; my own assumptions; then quotation check (a scratch script),
`git blame` on every judged line, six `coldsweep` runs under the brief's barred set, three
constructed picks, four constructed checks, the `leakscan` probe with its control, the catalogue
reads, and the floor tools over the delta files. Each check, with its exact command or file and
line and its result, and each point checked and not raised, is in my review log, which the
orchestrator appends below at the fold. The probe directory is deleted; the sweep wrapper and
the quotation script stay in my scratchpad for act 2 and are deleted when the pass ends.

## Follow-up checklist (for the decision; nothing applied)

- [ ] `EF1` — his word on publication in the exact tier, and on the 2027-03-15 window
- [ ] `EF2` — fence the cheaper-check clause off from the irreversible case
- [ ] `EF3` — restate the first sentence as what the house keeps; define "decides something"
- [ ] `EF4` — a `checklist` line; widen the adopter action
- [ ] `EF5` — name what counts as evidence, where it is read, where a hand-up is recorded
- [ ] `EF6` — state the default and the burden for a dearer pick
- [ ] `EF7` — word the gate clause as a trial
- [ ] `EF8` — three sentences, one list, and the guard's message
- [ ] `EF9` — stakes in step 1; "by risk" in the summaries
- [ ] `EF10` — quote his first sentence; ask what "more" should change
- [ ] `EF11`–`EF13` — notes

## Act 2 — reconcile

Not yet run. The barred items and the held sibling are unopened.

## Attachment A — the orchestrator's spawn prompt (verbatim; paths replaced; re-wrapped)

> You are the cold reviewer for one rule-4 review pass in the atelier repo.
>
> WHO YOU ARE AND WHAT YOU REVIEW
> - Item: `atelier:160/2110`, a doctrine cold pass: "the right model is effective first, then
>   efficient (`440/010`), and a check compares in full (`350/010`)".
> - Worktree (your review worktree; read-only to you except the brief file): `<WORKTREE>`. Use
>   absolute paths and `git -C "<path>"` everywhere; never `cd`. Double-quote every path you put
>   in a shell command (a path may hold a space).
> - Brief:
>   `<WORKTREE>/docs/reviews/2026-12-20-1324-effective-then-efficient-compare-in-full-cold.md`.
>   Read the brief in full first and follow it, with `docs/method/REVIEW.md` for the verdict
>   shape (lifecycle, rules 1–4, the standing checklist V1–V7).
>
> START-UP READING
> - Skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read
>   order says: the log is on REVIEW.md rule 2's barred list, and the brief says so too. Equally
>   skip CLAUDE.md's step 6 (open hand-up PRs): it is a write and a child's account. Honour every
>   other bar in the brief's "Deferred reading" section until act 2.
>
> PROVENANCE (put this in the verdict's provenance)
> - Review tier: Fable, the newest version, checked at selection by the orchestrator.
> - You were spawned by the per-pass orchestrator, headless Opus 5.5 session 5c35de00, an
>   off-tier rule-4 orchestrator that holds the context partition, commits the records, forms no
>   finding and writes no severity. It was started for this pass by drain session
>   6c31d9bd-5900-4cce-9a86-bbf09fc0defb.
> - Barred-set choice: the brief bars the brief-writer `4571bcb5`, queue run `4817868d`, its
>   worker `qr-4817-econ` and everything it started or instructed, and the brief-writer's starter
>   `5ec7b52c`. Neither the orchestrator nor the drain session is any of those, and neither wrote
>   the brief or the delta. You were not started or instructed by any barred session.
> - On record about the drain session (a fact the orchestrator was given, not one it formed):
>   drain session 6c31d9bd wrote no brief, started no brief-writer and built none of the work
>   under review; on 2026-12-27 UTC it reworded the Status line of four briefs of 2026-12-20 from
>   waiting to not run yet, and changed nothing else in them.
> - Approval: the principal approved this drain on Mon 2026-12-28 ~00:10 NZDT by typing the
>   review run command with no further words (his standing form for ordering the weekly drain),
>   and at ~10:55 NZDT added "Keep pushing". That is the approval of the review tier the brief
>   waits on.
> - Quote in the verdict's provenance what the orchestrator told you: this spawn prompt, the
>   barred-set choice above, the act-2 release message and any resume message, verbatim (or as
>   an attached section), per REVIEW.md rule 4, so a reader can check the orchestrator formed no
>   finding. This repo is PUBLIC: in those quotes replace each absolute path with a named
>   placeholder: `<WORKTREE>` for the worktree, `<REVIEW_LOG>` for the review log, `<HELD_COPY>`
>   for the held sibling's path. Say in the verdict that you did so. No home path appears
>   anywhere in what you write to the brief.
> - The model you run as: state in the verdict's provenance the exact model you find yourself
>   running as. If it is not Fable, stop at once, review nothing, write nothing, and tell me so
>   in your reply.
>
> THE PARTITION
> - The brief's deferred sibling was removed from the tree on purpose and is held outside it.
>   Never look for it in git history, other checkouts, scratchpads or temp directories. I will
>   release its path to you after act 1 is committed.
>
> THE REVIEW LOG
> - A review earns trust only if its method can be checked, so keep a running log at
>   `<REVIEW_LOG>` (one path for this pass, outside the repo so it survives a reboot). Record
>   each check and its result, with the exact command or file and line; each candidate finding
>   with its evidence and the criterion that decides it; each point checked and not raised.
>   Write enough for a third party to re-run the method and reach the same verdict. No secrets
>   or live captures in it. Keep the wording to checks and evidence.
> - It is private while the pass runs: until act 2 is saved, no other session reads, edits or
>   comments on it or steers the review, short of the principal's order or a harm to stop. At
>   the fold I will append it verbatim to the review under "Review log (reviewer, verbatim;
>   private while the pass ran, opened at the fold)" and delete the file. If you are revived,
>   read your own log first. Because it is appended to a PUBLIC repo, write it as you would the
>   verdict: no home paths (use the placeholders), no secrets, no personal data, no child repo
>   names.
>
> WHAT YOU MAY WRITE
> - The review log, and otherwise only the brief file: act 1 below a `---` divider, an updated
>   Status line, at the file's own column width (≤ 100), absolute ISO 8601 dates from `date -u`,
>   NZ English. Probes go in your own scratchpad and are deleted when you finish.
>
> LIVE SYSTEMS
> - Read-only reads only, as the review needs them. A verb of unsure effect counts as a write.
>   No live write of any kind: a check that needs one is NOT RUN, with the reason. Allowlist
>   fields before printing anything a provider returns, because provider reads can carry
>   credentials. Leave no captures in scratch.
>
> LOAD
> - Several passes run at once on this machine. Run any test suite or heavy tool under
>   `nice -n 10`, one at a time, single process (no parallel runners), foreground with a long
>   timeout, and prefer the targeted tests a finding needs over the whole suite. Check `uptime`
>   first, as the brief says.
>
> THE WHOLE REVIEW
> - Do every part the brief and REVIEW.md ask for, in full, in both acts: read each file whole
>   where the brief says to read it, and run each re-run line. Skip, sample or cut short nothing
>   to finish sooner. If a part truly cannot be done, name it NOT DONE, with the reason, beside
>   the verdict. Never leave it for a reader to infer.
>
> WHAT YOU MUST NOT DO
> - Commit or push (I commit your act 1 and the fold); open GUI apps; print a secret; write to a
>   live system or any child repo.
>
> PUBLIC REPO
> - Refer to orchestrators by session id only. Never write a private repo's name or path, a
>   child's name, an estate fact or a home path.
>
> HOW TO FINISH EACH ACT
> - Act 1 (phase 1 of the brief's Process: re-runs, load-bearing assumptions, four lenses,
>   V1–V7, findings `EF1`… each with evidence and a counselled fix, verdict and tally, method
>   record): save it into the brief below a `---` divider and update the Status line. Then reply
>   to me with the verdict, the tally, the brief path and the words "ACT 1 SAVED". Do not open
>   any barred material or the sibling until I release act 2.
> - Act 2: when I message you the held copy's path, open the barred items and that one file,
>   reconcile, and save act 2 into the brief. Put my release message into the provenance
>   verbatim, with paths replaced by placeholders. Leave folding the sibling's text to me: I
>   fold it verbatim below the verdict. End your reply with "ACT 2 SAVED".
