# Cold pass — the right model is effective first, then efficient (`440/010`), and a check compares in full (`350/010`) (`160/2110`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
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
