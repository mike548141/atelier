# Cold re-check — `pointerscan` asks for a recognised fixed bound, and finds a briefed pass by its file (`160/2130`, for `160/1930` and `160/2080`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `4b11d85a`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2130-rule-4-re-check-queued-a-fixed-bound-and-a-briefed-pass-are-read-as-facts.md`

**Pass type:** code and doctrine cold re-check, per `docs/method/REVIEW.md` rule 4 and
§ *When a finding is fixed before use, and when fixes earn a re-check* ("one pass, scoped to the
fixes, on the subject's one open pointer"). The open pointer is `160/2130`; it carries the
re-check owed by both `160/1930` (fix of `MB1`) and `160/2080` (fix of `BV1`, the earlier pass's
`RB1`). Both fixes change a check every author of a queued pointer is steered by, and one changes
a sentence of rule 4: doctrine by function (rule 3).
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `FQ` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** medium. Two fix commits: about 250 lines of new logic in
`tools/pointerscan.py` with about 250 of tests, 36 lines in `tools/reviewscan.py` with 27 of
tests, 3 lines of `REVIEW.md`, 36 of README, 17 of changelog; plus one 9-line `REVIEW.md`
paragraph from the widening.

**Why it earns a review.** Both fixes answer a MAJOR whose failure is silent: a check that reads
clean while not checking. The `MB1` fix turns `pointerscan`'s bound leg from "flag the moving
spellings I know" to "warn unless I see a fixed one". Its worst failure is **a form it
recognises as fixed that is not**, so a moving delta passes clean again, now behind a check whose
whole claim is that unknown forms are warned. A taker then reviews commits the author never
queued, possibly its own. The `BV1` fix decides "briefed" from a review file's `Board:` line. Its
worst failure is **a briefed pass read as unbriefed, or an unbriefed one read as briefed**. The
first steers an author to widen a pointer whose brief has already pinned its delta, so the
change is never reviewed. Both checks only warn, and a wrong answer leaves a tidy board. The
tests pin only the cases the builder wrote.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrator) and its
  Sonnet 5.5 worker `qr-4817-pointer`, which built both fixes (`6cae78d1`, `39c5dde3`) and
  landed the pointer (`e74a8b8a`). The widening paragraph (`f8f1da65`) was built under `200/060`
  by the same queue run, `4817868d`, with an Opus 5.5 worker (per `160/2190`'s pointer, which
  that run authored). The orchestrator confirms this from the `200/060` claim before spawning,
  and bars any other session it finds there.
- **Who wrote this brief:** this brief-writer (transcript id `4b11d85a`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`4b11d85a`); queue run
  `4817868d`, its worker `qr-4817-pointer` and everything it started or instructed; the session
  that started this brief-writer (below).
- Started by: 5ec7b52c
- **Not barred, disclosed:** the two first-pass orchestrators (`5c06674e`, `4bca2ae0`) and their
  Fable reviewers wrote none of the fixes. Rule 4 does not bar them, but they saw the
  findings this re-check judges. A fresh spawn is the default; one of them taking the pass says
  so in the verdict.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch
  prompt (the item number, the method, landing steps, where the held sibling goes, and the words
  that make the review owed, quoted from the item's fix note). It carried no framing of the
  delta beyond that quote. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; `REVIEW.md` § *When a finding is
  fixed before use* and the *One list, assembled* paragraph; the earlier brief
  `2026-11-29-1930-pointer-bound-no-symbolic-ref-cold.md` above its verdict divider, for house
  form; **the items `160/1930` and `160/2080` whole, including each first pass's verdict summary
  (finding tags and one-line gists, `MB1`–`MB10`, `BV1`), the principal's answer, the fix notes
  with the builder's measurements, and each item's bar statement**; `160/2130` and `160/2190`
  whole; the first five lines of `200/060`; the delta read body-free through `coldsweep
  --commit`; the commit subjects and stats on the delta paths; one live run of the re-run lines
  below. It opened no verdict file and no delta commit's message body. Its harness also loaded
  user-level instruction files holding private context this brief does not carry. Everything
  evaluative it formed is in the held sibling.

## The acceptance test

No record the brief-writer read carries a ruling of the principal's on these fixes. What he gave
is an **answer**, not a ruling: on 2026-12-14 (NZDT) he accepted Claude's recommendation on each
MAJOR, in his words *"please be clear that this is the princiapl accepting your recommendation,
not a ruling I've made"*, with the reservation that he had seen one line per finding and not the
findings themselves. Judge the work against:

- `MB1`, as accepted (summarised, not quoted from the verdict): the bound leg should warn when it
  finds no recognised fixed bound, in place of knowing a list of moving spellings.
- `BV1`, as accepted: the second-pass check should recognise a briefed pass by every mark in use,
  not only the words "brief written".
- `REVIEW.md` rule 4 as a whole, and § *When a finding is fixed before use* for what a re-check
  is scoped to and what closes the chain.
- `tools/README.md` § *pointerscan* and `reviewscan`, and each scanner's docstring: what each
  leg promises and its warn-only status. V1: a check's green may not be stronger than what it
  examined.

## What the work is

The pointer names its delta as the paths `tools/pointerscan.py`, `tools/reviewscan.py`,
`tools/test_pointerscan.py`, `tools/README.md` and `docs/method/REVIEW.md` rule 4, over "the
commits that fix `MB1` and `BV1`, up to and including the commit that lands this pointer". It
was widened in the same item to `REVIEW.md`'s *One list, assembled* paragraph, "in the commit
that closes `200/060`". Resolved by the brief-writer:

- **`6cae78d1`** — `reviewscan: one reading of a review file's header, and the Board values from
  it` (`tools/reviewscan.py`, `tools/test_reviewscan.py`).
- **`39c5dde3`** — `pointerscan: warn when a delta has no recognised fixed bound, and find a brief
  by its file` (`tools/pointerscan.py`, `tools/test_pointerscan.py`, `tools/README.md`,
  `docs/method/REVIEW.md`, `CHANGELOG.md`).
- **`e74a8b8a`** — the commit that lands the pointer; board files only, so nothing in it is delta.
- **`f8f1da65`** — the widening: the `REVIEW.md` *One list, assembled* paragraph only. The rest
  of that commit (`tools/checklist.py`, `tools/floor.py`, the skill) is `160/2190`'s subject,
  not this pass's.

`tools/test_reviewscan.py` and `CHANGELOG.md` are not in the pointer's path list, but the fix
commits change them. They are the fixes' tests and account, so read them as part of the delta.

First confirm your tree holds the delta, then read it body-free:

```
for c in 6cae78d1 39c5dde3 e74a8b8a f8f1da65; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
python3 tools/coldsweep.py --root . --commit 6cae78d1 --path tools/reviewscan.py \
  --path tools/test_reviewscan.py
python3 tools/coldsweep.py --root . --commit 39c5dde3 --path docs/method/REVIEW.md \
  --path tools/README.md --path tools/pointerscan.py --path tools/test_pointerscan.py \
  --path CHANGELOG.md
python3 tools/coldsweep.py --root . --commit f8f1da65 --path docs/method/REVIEW.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: `39c5dde3` and `f8f1da65` also edit board files that are barred
until phase 2.

**Later commits on the delta paths.** `git log --oneline e74a8b8a..HEAD -- tools/pointerscan.py
tools/reviewscan.py tools/test_pointerscan.py tools/test_reviewscan.py` listed three at
`6aadf82c`, the HEAD this brief was written at: `929654d8` (both scanners print "all accepted"
apart from "clean", `020/040`), `f6110509` and `1462c502` (state-line counts for the fleet
sweep). A hunk-header read showed none of them editing `fixed_bound`, `unbounded_delta`,
`delta_region`, `briefed_by`, `brief_links`, `_BRIEF_MARKS`, `_EVENT_BOUND` or `board_values*`.
They are out of scope except where they change, undo or contradict a line this delta wrote.
Attribute every line you judge (`git blame`) and say in your scope line which later commits you
met.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. Rule 4 now reads that a delta written as a symbolic ref "or with no upper end" is flagged:
   `pointerscan` "warns when a delta carries no recognised fixed bound".
2. The leg "names no list of moving spellings: it asks whether the delta clause (from its
   `*Delta:*` label to the next labelled part) holds a fixed one, so a spelling it has never
   seen is warned, not passed."
3. Recognised as fixed: a hash range `a..b`; a commit or merge hash that is not only a start
   (not after "after", "since", "from" or "between", and not a session or claim id); a commit
   named by what it does to the board ("the commit that lands this pointer", "the commit that
   closes `NNN/NNN`", "the commits that apply, add, record, ..."), "which happens once"; and a
   dated landing, "the weakest form".
4. A delta of paths alone is warned; a pointer with no delta line is not read by this leg,
   "because a queued mark that names no delta is a wait on something other than a review"; a
   pointer whose verdict has landed is not flagged.
5. The known gap, stated: a recognised bound beside a moving one reads as bounded (`MB2`, not
   yet ruled).
6. `delta_paths` "finds the delta by its label, not the first use of the word".
7. A pass is briefed "by the fact, not the words": a linked file under `docs/reviews/` whose
   header `Board:` line names the item (the join `reviewscan.board_values_of` reads, "reused,
   not copied"), else a mark in use ("Brief written", "Briefed <date>", "*Brief:* written",
   "Review: brief [..]"). "No brief written", a claim to write one and "briefed by the next
   session" are not marks; a linked file whose header names another item is not the brief.
8. The changelog's measurements: on the board's 917 pointer texts the leg flags 113, "all read as
   true"; on the 30 queued pointers that day, four, and two old items in the review-owed README.
   The briefed check, replayed over the 131 commits since it landed, falls from 15 flags to 5,
   "the 10 it dropped all named a sibling that already had a brief; the 5 kept are true". Both
   remain warn-only.
9. The widening paragraph: `tools/checklist.py` prints the shared lines, a repo's own and the
   brief's as one list; a repo's line "may add or tighten, never loosen: a line whose words
   contradict a shared one does not bind, and is itself a finding."

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** Every form `fixed_bound` accepts names one commit, or a closed set of commits, that
  cannot grow after the pointer lands.
- **A2.** The delta clause `delta_region` cuts out is the whole delta and nothing else, for every
  labelled and unlabelled pointer shape on the board (bold and italic labels, a label wrapped
  across a line, a clause carrying an inline code span or a link).
- **A3.** A hash the leg counts as an upper bound is a commit of this repo acting as an upper
  bound, never a lower bound, an id or an unrelated hex token.
- **A4.** "Briefed" as `briefed_by` reads it holds exactly when the queued pass has a brief that
  pins its delta. A file naming the item in its `Board:` line is that brief, and no other file is.
- **A5.** `board_values_of` reads the same header `reviewscan`'s own warning reads, on every
  header typography in `docs/reviews/`.
- **A6.** The tests red when the logic they cover is broken (mutate a scratch copy).
- **A7.** The measured numbers in claim 8 re-derive on your tree, and "all read as true" holds
  for a sample you draw yourself.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
live behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the first passes' other findings (`MB2`–`MB10`, `BV2`–`BV27`), which were not put
to the principal and are not fixed here, except where a fix makes one worse or claims to close
one; `tools/checklist.py` and the rest of `f8f1da65` (`160/2190`); `pointerscan`'s other
detectors and legs, except where the fixes share their parse.

## The four lenses

1. **Approach & assumptions.** Is "warn unless a fixed bound is recognised" the turn the accepted
   recommendation asked for, or does the recognised set carry a new list of spellings, now on
   the fixed side? Is the first-pass MAJOR closed, in the terms
   § *When a finding is fixed before use* uses to close a chain? For `BV1`: is a `Board:` line the
   right fact for "briefed", across a pointer re-queued on the same item, a withdrawn brief, a
   draft, and a brief that names two items?
2. **Correctness & quality.** Re-drive claims 2–7 with synthetic pointers in a scratch tree:
   every counter-example the first verdict named, the self-referential forms, a recurring-action
   description, a hash in a non-bound role, a clause the label cutter misreads. For the briefed
   check: each mark, each non-mark, a stale brief link left from an earlier pass on the item.
3. **Completeness / harvest.** Every surface that teaches the pointer grammar or "briefed" (the
   skills, the fleet brief prompt, `CONCURRENCY.md`, the board legend, templates) agrees with the
   new readings (V3). One home for the recognised forms (V4: docstring, README, `--help`,
   changelog, rule 4). Claim 8's measurements re-derived on your tree. Whether the fix's census
   could have been run by the check itself, and whether it was.
4. **Security & privacy**, mandatory: at design altitude, whether a form the leg wrongly accepts
   lets a session review (and so launder) its own work, the independence rule 4 protects; at
   code altitude, the new regexes on hostile or very long pointer text (catastrophic
   backtracking, the class OWASP calls ReDoS), checked against an open catalogue, and the
   `_link_paths` path handling (a link climbing out of the repo, a symlink). Aim
   `/security-review` at the two scanners only from a clean tree, as *House rules* says; weigh a
   clean pass over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-12-20 UTC, at HEAD
`6aadf82c`, from the worktree root (the test line from `tools/`), under `nice`, with Python
3.14.6 on `PATH`; its results are in the held sibling. Read exit codes explicitly. Check `uptime`
first; run one heavy process at a time. The two test modules took nearly two minutes on a loaded
machine: give every line a long timeout.

```
cd tools && nice -n 10 python3 -m unittest test_pointerscan test_reviewscan; echo "exit=$?"; cd ..
nice -n 10 python3 tools/pointerscan.py --selftest; echo "exit=$?"
nice -n 10 python3 tools/pointerscan.py; echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md \
  --commit 6cae78d1 --commit 39c5dde3 --commit e74a8b8a --commit f8f1da65; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints.

**The measurements** in claim 8 are claims as of 2026-12-14: re-derive the open-pointer count at
your HEAD from the third line's output (count the "no recognised fixed bound" warnings, and say
which items they name and how many items the run checked). Re-deriving the 917-text census and
the 131-commit replay needs the method the builder used, which the delta does not ship: say
whether you could reproduce them, and how.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why. No push,
  no write to GitHub, no write to any child.
- **Never print a secret** or any personal data. Probes use synthetic pointers under your
  scratchpad, deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Child repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by
  bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- `/security-review` reads the session's pending diff, not this delta. Aim it at the code by
  reproducing the diff in a scratch clone, or discharge it by grounds and do the code-altitude
  read by hand, never with this brief or its sibling dirty.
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
prior verdict in `docs/reviews/` (the two first passes this re-checks among them), every delta
commit's message body, every item under `docs/roadmap/160-doctrine-review-owed/` beyond its
title (this pass's pointer and the two items it re-checks included), and these beyond their
first line, since their notes carry the author's account:

- `docs/roadmap/320-child-filed-findings-via-pointing-up/420-a-queued-review-pointer-may-name-a-moving-bound.md`
- `docs/roadmap/200-anti-slop-invariant-registry-promote-rec/060-two-layer-acceptance-criteria-one-verification.md`

The held sibling, `atelier--2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.deferred.md`,
is kept outside the tree and released to you once your findings are committed. The delta's own
docstrings, comments, README and changelog lines carry the author's account of why; they are the
delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/420-a-queued-review-pointer-may-name-a-moving-bound.md \
  --also-exclude docs/roadmap/200-anti-slop-invariant-registry-promote-rec/060-two-layer-acceptance-criteria-one-verification.md \
  "fixed bound|lands this pointer|briefed_by|board_values_of|Brief written"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor
   and the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered `FQ1`… , each with its evidence and a counselled fix, below a divider in
   this file. Commit them. That commit is the point after which deferred material may be read.
3. Phase 2: open the barred items, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed
   at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3), naming each finding's class (issue, or which kind of risk) as
   § *When a finding is fixed before use* asks. Record your method beside the findings: what you
   examined, in what order, for which check, each with its exact command or file and line and
   its result, and what you left out and why. The findings are the principal's to decide
   (rule 3). Under the same section, the chain stops at a re-check that returns no MAJOR of the
   counted kinds; if that count is not falling, the verdict says so for him.
