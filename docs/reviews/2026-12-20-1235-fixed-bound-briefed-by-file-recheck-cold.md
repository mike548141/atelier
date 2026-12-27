# Cold re-check — `pointerscan` asks for a recognised fixed bound, and finds a briefed pass by its file (`160/2130`, for `160/1930` and `160/2080`)

**Status: ACT 1 SAVED 2026-12-27 UTC — the pass is running under the weekly review drain, on
Fable 5.2. The reviewer's own findings are below the divider: 1 MAJOR, 6 MINOR, 2 LOW; verdict
so far, Not ready to use (`FQ1`). Act 2 (the reconcile and the final verdict) is not yet
written, and the held sibling is not yet folded in. Was QUEUED 2026-12-20 UTC.**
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

---

## Verdict, act 1 — the reviewer's own findings, written before any deferred reading

Written 2026-12-27 UTC, at HEAD `68fc70d4`. Nothing on the *Deferred reading* list was opened
before this section was saved: no session log, no prior verdict, no delta commit's message body,
no item under `docs/roadmap/160-doctrine-review-owed/` beyond its title, neither of the two named
items beyond its first line, and not the held sibling, which was never on a path I was given.
What I did meet, each item small, is under *What I met that I should say*.

**Verdict so far: Not ready to use, for one MAJOR (`FQ1`), on the `MB1` half only.** The bound leg
now warns by default, and every counter-example the tests carry is warned. A clean reading is
still not evidence of a fixed bound: a delta that only starts, written in ordinary words one
step from the tests' own cases, reads as bounded. The `BV1` half is sound with findings: checked
against an independent join over the board's history, it reads every briefed pass as briefed
and every unbriefed one as unbriefed.
Tally: **1 MAJOR, 6 MINOR, 2 LOW**. The final word and each finding's class are act 2's.

### Provenance (rule 4, V7)

- **Reviewer:** a fresh session started for this pass alone. The model I find myself running as
  is `claude-fable-5-2` (Fable 5.2), the review tier, checked before any reading.
- **Spawned by** the per-pass orchestrator, headless Opus 5.5 session `cf92519a`, itself started
  for this pass by drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. The orchestrator is
  off-tier for review, disclosed: it holds the context partition and commits the records, forms
  no finding and writes no severity. Nothing it sent me asks a question about the delta or
  points at where a risk lives; its spawn prompt is quoted whole below so a reader can check.
- **Barred set, as the orchestrator chose it:** the brief-writer `4b11d85a`, its starter
  `5ec7b52c`, queue run `4817868d` with its worker `qr-4817-pointer` and every session it
  started or instructed. The orchestrator read `200/060`'s claim for session ids only; it named a
  worktree of queue run `4817868d` and no other session, so nothing was added. I was started or
  instructed by none of them, and I am not one of the first-pass orchestrators (`5c06674e`,
  `4bca2ae0`) or their reviewers.
- **The principal's approval:** given as part of the weekly review drain, Mon 2026-12-28 about
  00:10 NZDT (2026-12-27 about 11:10 UTC), by typing the review run command with no further
  words, as the spawn prompt records it.
- **Contact:** none from any author session. No message reached me between the spawn prompt and
  the saving of this act.
- **Worktree:** `<WORKTREE>`, read-only to me except this file. **Review log:** `<REVIEW_LOG>`.
- **Paths replaced.** This repo is public, so in the spawn prompt below each absolute path is
  replaced by a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`), and the same is done wherever
  this verdict names a path outside the repo. The prompt is otherwise word for word, re-wrapped
  to this file's width.

**The spawn prompt, as received:**

> You are the cold reviewer for one review pass in the `atelier` repo (PUBLIC,
> `mike548141/atelier`).
>
> WHO YOU ARE AND WHAT YOU REVIEW
> - Item: `atelier:160/1930` in the drain's queue; the brief's board pointer is `160/2130` (one
>   re-check pass owed by `160/1930` and `160/2080`).
> - Worktree: `<WORKTREE>` (in your verdict write it as `<WORKTREE>`). Use absolute paths and `git
>   -C "<path>"` everywhere; never `cd` (where the brief's re-run lines say `cd tools`, run the
>   equivalent with absolute paths, e.g. `python3 -m unittest` with the tools directory on the path
>   or a subshell `( cd ... )` is not allowed — use `git -C`/absolute paths, or `python3 -m
>   unittest discover -s "<WORKTREE>/tools" -p 'test_pointerscan.py'` style invocations).
>   Double-quote every path in a shell command: a path may hold a space.
> - Brief: `<WORKTREE>/docs/reviews/2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md`.
>   Read it in full first and follow it, with `docs/method/REVIEW.md` for the verdict shape.
>
> START-UP READING
> - Skip the repo's session-log step (`docs/sessions/`), whatever CLAUDE.md's read order says: the
>   log is on the barred list (REVIEW.md rule 2), and the brief says so too. Honour every other bar
>   the brief's *Deferred reading* section lists until act 2 is released.
>
> PROVENANCE (put this in your verdict's provenance)
> - Review tier: Fable (the newest version), checked at selection.
> - You were spawned by the per-pass orchestrator, headless Opus 5.5 session cf92519a, which was
>   started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The orchestrator
>   holds the context partition, forms no finding and writes no severity. It is off-tier for
>   review.
> - Barred set: the brief-writer `4b11d85a`, its starter `5ec7b52c`, queue run `4817868d` with its
>   worker `qr-4817-pointer` and every session it started or instructed. You were not started or
>   instructed by any of them. Barred-set choice: the orchestrator read `200/060`'s claim for
>   session ids only, as the brief asks; it names worktree `atelier-qr-4817-checklist` (queue run
>   `4817868d`'s, already barred) and no other session, so nothing was added. You are a fresh
>   spawn, not one of the first-pass orchestrators (`5c06674e`, `4bca2ae0`) or their reviewers.
> - The principal approved this pass as part of the weekly review drain, on Mon 2026-12-28 ~00:10
>   NZDT, by typing the review run command with no further words, his standing form for ordering
>   the weekly drain.
> - Quote this spawn prompt in the verdict's provenance (verbatim, or as an attached section), plus
>   the release message and any resume message, so a reader can check the orchestrator formed no
>   finding (REVIEW.md rule 4). Because the repo is public, replace each absolute path with a named
>   placeholder (`<WORKTREE>`, `<REVIEW_LOG>`, `<HELD_COPY>`) and say in the verdict that you did.
>
> THE MODEL YOU RUN AS
> - State in the verdict's provenance the model you find yourself running as (its exact id as you
>   see it). If it is not Fable, stop at once, review nothing, and tell the orchestrator.
>
> THE PARTITION
> - The brief's held-back sibling was removed on purpose. Never look for it in git history, other
>   checkouts, scratchpads or temp directories. It will be released to you by message after act 1
>   is committed.
>
> THE REVIEW LOG
> - Keep a running log at `<REVIEW_LOG>` (write it as `<REVIEW_LOG>` in the verdict). It starts
>   empty: create it. Record each check and its result, with the exact command or file and line;
>   each candidate finding with its evidence and the criterion that decides it; each point checked
>   and not raised. Enough for a third party to re-run the method and reach the same verdict. No
>   secrets or live captures in it. Keep the wording to checks and evidence.
> - Until act 2 is saved, no other session reads, edits or comments on the log or steers the
>   review. At the fold the orchestrator appends it verbatim to the review and deletes the file. If
>   you are ever revived, read your own log first.
>
> WHAT YOU MAY WRITE
> - The review log, and otherwise only the brief file: act 1 below a `---` divider, an updated
>   Status line, the file's own column width (≤ 100), absolute dates from `date -u`, NZ English.
>   Synthetic probes and scratch copies go under your own scratchpad directory, deleted when you
>   finish.
>
> LIVE SYSTEMS
> - Read-only reads only, as the review needs them. A verb of unsure effect counts as a write. No
>   live write of any kind (no push, no GitHub write, nothing to any child repo): a check that
>   needs one is NOT RUN, with the reason. Allowlist fields before printing any provider read, and
>   leave no captures in scratch.
>
> LOAD
> - Several passes run at once on this machine. Run any test suite under `nice -n 10`, one suite at
>   a time, single process (no parallel runners), with a long timeout, and prefer the targeted
>   tests a finding needs over the whole suite. Check `uptime` first.
>
> THE WHOLE REVIEW
> - Do every part the brief and REVIEW.md ask for, in full, in both acts: each file read whole
>   where the brief says to read it, each re-run line run. Nothing skipped, sampled or cut short to
>   finish sooner. A part that truly cannot be done is named NOT DONE, with the reason, beside the
>   verdict.
>
> WHAT YOU MUST NOT DO
> - Commit or push (the orchestrator commits); open GUI apps; print a secret or personal data;
>   write to a live system.
>
> PUBLIC REPO
> - Refer to orchestrators by session id only. Never write a private repo's name or path, a child
>   repo's name, an estate fact, or a home path (use the placeholders above).
>
> HOW TO FINISH
> - Act 1: write your findings (`FQ1`…, each with evidence and a counselled fix, plus your method
>   record) below a `---` divider in the brief, update its Status line, then reply with the verdict
>   so far, the tally, the brief's path, and the words "ACT 1 SAVED". Then wait: the orchestrator
>   commits act 1 and sends you a release message with the held sibling's path.
> - Act 2 (only after that release): open the barred items and the released sibling, reconcile as
>   the brief's Process step 3 says, give the final verdict (Sound / Sound with findings / Not
>   ready to use) with each finding's class, and reply with the verdict, the tally and "ACT 2
>   SAVED". Do not fold the sibling into the file yourself: the orchestrator folds it verbatim at
>   the end.
>

### Scope, and what I read

- **Delta:** `6cae78d1` (`tools/reviewscan.py`, `tools/test_reviewscan.py`), `39c5dde3`
  (`tools/pointerscan.py`, `tools/test_pointerscan.py`, `tools/README.md`, `docs/method/REVIEW.md`
  rule 4, `CHANGELOG.md`), `f8f1da65` (the *One list, assembled* paragraph of `REVIEW.md` only).
  `e74a8b8a` is board files only. All four are ancestors of my HEAD. Each was read body-free with
  `coldsweep --commit ... --path ...`; no plain `git show` printed a message body.
- **Judged at HEAD, attributed by `git blame`.** The lines I judge in `pointerscan.py` (694-842,
  1307-1325, 1373-1415, 1505-1546, 1662-1674), `REVIEW.md` (241-242, 464-472) and
  `tools/README.md` (2119-2140, 2164-2170) are still the delta's.
- **Later commits met on the delta's files.** `pointerscan.py` and its tests: `929654d8`,
  `f6110509`, `1462c502` (the three the brief names), then `8d3faaac` and `3cc1bbc5`, which
  landed after the brief. None edits a function the delta wrote. `8d3faaac` widened `_LANDED`,
  which the bound leg consults, so the leg skips a few more pointers now (121 flagged of the same
  976 historical texts at HEAD, 130 with the scanner as it stood at `39c5dde3`).
  `reviewscan.py`: eight later commits, of which `d81e905e` and `90074fc8` rewrote
  `_header_block` (a fenced example is skipped) and `board_values` (a value wrapped under a bare
  `Board:` is read; both readers now share `_board_values`). They strengthen claim 7's "one
  reading" and undo nothing.
- **Read whole:** this brief; `docs/method/REVIEW.md`; `tools/pointerscan.py` bar its specimen
  block; the header-reading code of `tools/reviewscan.py`; `tools/README.md` § *pointerscan* and
  § *checklist*; the changelog entry; the mirror surfaces listed under V3.
- **A correction to the brief's account:** it says `39c5dde3` also edits board files. It does not
  (`coldsweep` reported none touched; the stat lists five files, none on the board).

### My load-bearing assumptions (lens 1), named before the brief's

- **L1.** A token is a bound only if it is the delta's *upper end*. Finding one in the clause is
  not the same thing. Attacked: `FQ1`, `FQ2`.
- **L2.** The leg can find the delta of every pointer that queues a review, and a pointer it
  cannot read is not a review. Attacked: `FQ3`.
- **L3.** The clause the leg cuts out ends where the delta ends. Attacked: `FQ4`.
- **L4.** The evidence offered for the fix measures the side the fix can fail on. The failure
  the fix answers is a miss (a moving delta read as clean), so the evidence that matters is
  what the leg *accepts*, not what it flags. Attacked: `FQ5`.
- **L5.** "Briefed" can be read from what a pointer links to. Attacked: `FQ6`.
- **L6.** The tests would red if the recognisers were wrong. Attacked: `FQ7`.

### Findings

Severity is mine. Each finding's class (issue, or which kind of risk) is named in act 2, as the
brief's Process step 4 asks; where a probe shows the failure happening I say so here, because
`REVIEW.md` § *When a finding is fixed before use* turns on it. Every probe value is synthetic.

#### FQ1 — MAJOR — a delta that only starts still reads as bounded, in ordinary spellings

**What I found.** `fixed_bound` (`pointerscan.py` 789-805) asks whether the delta clause holds a
token of a recognised kind. Whether that token is the upper end it asks only of a hash, and
there only by refusing eleven words. Three of its four recognisers accept a start:

- **hash.** A hash is refused only when one of eleven words stands *directly* before it
  (`_NOT_A_BOUND`, 764-766, anchored with `$` on the 30 characters before the hash). Any other
  word between, or any other way of saying "start", passes. Of 25 start-only spellings I tried,
  22 read as bounded, among them "every commit on `main` after commit `a1cc5f2d`", "since commit
  `a1cc5f2d`", "after the landing commit `a1cc5f2d`", "starting at `a1cc5f2d`", "`a1cc5f2d` and
  later", "`a1cc5f2d^..`", "`a1cc5f2d^..upstream/main`", "after: `a1cc5f2d`" and "every commit
  after (and not including) `a1cc5f2d`". The first is the tests' own counter-example with the one
  word "commit" added.
- **event.** `_EVENT_BOUND` (756-758) has no start guard at all, and its verb list holds actions
  that recur. All 12 I tried read as bounded: "every commit on `main` after the commit that
  closes `160/1880`", "every commit since the commit that lands this pointer", "from the commit
  that lands this pointer onwards", "any commit that changes `tools/widget.py`", "every later
  commit that changes these paths", "all commits that fix the widget, on `main`", "every future
  commit that makes a change here".
- **dated.** `_DATED_BOUND` (759-762) is tested before the hash loop and has no start guard. All
  9 I tried read as bounded: "everything landed since 2026-10-03", "every commit merged after
  2026-10-03", "every commit since merge `a1cc5f2d`", "after merge a1cc5f2d", "the merge of the
  `qr-widget` branch when it lands, expected 2026-12-30".

**Why it matters.** This is the failure the brief names as the fix's worst: a form recognised as
fixed that is not, behind a check whose claim is that unknown forms are warned. Four places now make
that claim: `tools/README.md` 2124-2126 ("The check names no list of moving spellings ... so a
spelling it has never seen is warned, not passed"), `pointerscan.py` 699-700 ("An unknown spelling
now fails towards the warning, not towards quiet"), the changelog ("A bound that is a ref, a branch,
only a start ("after `<sha>`") or missing is now warned") and rule 4 itself (`REVIEW.md` 241-242: a
delta "with no upper end, which `pointerscan` flags"). The list of moving spellings has not gone; it
has moved inside, as `_NOT_A_BOUND`'s list of start words, and a start word it does not know reads
as a lawful pointer. An author who runs `pointerscan` on the pointer it writes, as rule 4 tells it
to, and sees no warning, has been told more than the check knows.

**The verb list is wider than its evidence.** The comment at 702-703 says each recognised form was
"measured on the board's own pointers". Over every pointer text in the board's history at `39c5dde3`
(976 by my count, `FQ5`), eight of the list's eighteen verb stems never occur as an event in any
delta clause: introduce, write, complete, finish, change, fix, merge, make. Six of them occur in no
pointer body at all. Those eight include the ones that describe a continuing action, and deleting
them (with three more) leaves every test green (`FQ7`). The same file holds the opposite standard
for its steering phrases (384-387: "an unfired pattern is an ungrounded claim about what goes
wrong").

**How far it has bitten.** No queued pointer at HEAD has a start word before its accepted event
(29 queued; 24 accepted by event, 1 by a hash that is a real commit, 2 warned, 2 not read:
`FQ3`). In history, by a crude word test, 73 accepted open texts hold a start word and no end
phrase in their delta clause (50 accepted by event, 14 by date, 9 by hash). They are
160-section texts I may not read until act 2, so whether any is a true miss is reconciled
there. The demonstration here is by constructed case.

**Counselled fix.** Make "upper end" a structural test, not a second word list:

1. Where the clause holds a start (after, since, from, onwards, later or newer than, every, any
   or all commits), require an explicit end beside it: `..<hash>`, "up to and including <hash or
   event>", "through" or "until" one. Apply it to all three recognisers, not only to hashes.
2. Accept an event only with its object (this pointer, item or file, or a board ref), and only
   for the verbs the board has used for a once-only act. Drop the eight stems with no instance.
3. Test the dated form after the hash loop, and refuse it after "since", "after" or "from".
4. Give every accepted form a start-only twin in the tests (`FQ7`).
5. Until then, say in rule 4 and the README what the check does: it warns when it recognises no
   bound, and a start-only delta in words it does not know can still pass.

The plainer alternative is to recognise only what rule 4 and `CONCURRENCY.md` teach (a hash
range, "up to and including ...", "the commit that closes `NNN/NNN`" standing alone) and warn on
everything else, with the allow-marker for the rest. The check is warn-only, so the cost of a
false warning is one line.

#### FQ2 — MINOR — a hex token that is no commit counts as the bound

`fixed_bound`'s hash loop takes any 7-40 character hex token with a digit in it. Only four words
before it mark it as an id (session, worker, run, claim). Read as bounded, on a delta that is
otherwise only a start: "queued by `9b4a8f8f`", "(transcript id `9b4a8f8f`)", "(session id
`9b4a8f8f`)", a session UUID, the second of "sessions `1111aaaa` and `9b4a8f8f`", "issue 1234567",
"worktree `wt-9b4a8f8f`", "branch `fix-9b4a8f8`", "`refs/heads/9b4a8f8f`", "build 20261214",
"`#c0ffee1`" (11 of 12 tried). The tests pin two id spellings, "claim" and "session"
(`test_a_session_or_claim_id_is_not_a_bound`). The README's "a branch or worktree name" is warned
only when the name holds no hex. At HEAD the one pointer accepted by hash (`160/1610`) names a real
commit. **Counselled fix:** where git can be reached (the tool already calls it for the bar gate),
ask `git cat-file -e <hex>^{commit}` and count only a commit; where it cannot, say the hash was not
checked. Require an introducer ("commit", "commits", "merge", "up to and including") rather than
refusing four words.

#### FQ3 — MINOR — a delta under a label the cutter cannot read is not read, and nothing says so

`delta_region` finds the delta by an emphasised label that starts with the word (`_DELTA_EM`,
at most 60 characters long) or by the bare word followed at once by a colon or a backtick
(`_DELTA_PLAIN`). Any other shape returns "no delta line", and the leg is silent whatever the
bound. The same open-ended delta ("`tools/widget.py`: every commit on `main` after `a1cc5f2d`")
is warned under `*Delta, scoped to paths:*` and silent under each of these: the house label
without its asterisks (`Delta, scoped to paths:`), `Delta (scoped to paths):`, `Delta for this
pass:`, `_Delta:_`, `__Delta__:`, "The delta is", an emphasised label longer than 60 characters,
and any label that is not the word (`*Scope, by paths:*`, `*Paths:*`, `*Diff:*`).

The stated ground for not reading such a pointer is that "a queued mark that names no delta is a
wait on something other than a review" (README 2135-2136, from `skills/review/plan.md`). The code
tests something narrower: whether a label parses. At HEAD two of the 29 queued pointers are unread
for this reason, `160/2260` and `160/2270`. Both wear the queued glyph, carry three and four
backticked paths, and by their titles queue a review ("full rerun at high ..."); their sibling
`160/2250`, the same kind of item, is read and warned. In history 43 open pointer texts are unread
(scanner as at the fix). The run's coverage line ("1333 item(s) checked") does not say that the
bound leg read 27 of 29, so its silence on those two reads as a pass (V1). Their text is barred
until act 2, where I confirm what they name. **Counselled fix:** read the unemphasised label and a
longer one; print how many queued pointers the bound leg read and how many it did not, and name them
under `--json`; and where an item wears the queued glyph, names paths and has no readable delta, say
that instead of nothing.

#### FQ4 — MINOR — the clause runs on past the delta, so text after it can supply the bound

The clause ends at the words "intent record" or at the next *emphasised* label with its colon
inside the emphasis (`_DELTA_STOP`, 750). Anything else after the delta is read as part of it: a
plain `Tier:` line, a brief note, a `**Why**:` with the colon outside, a sub-bullet (an item's
sub-bullets are folded into one line before the leg sees them). A paths-only delta, which the
leg says it warns, read as bounded in 10 of 13 such cases: "Tier: the review tier. Queued
2026-12-14 by the commit that lands this pointer." (event); "**Brief written 2026-11-27 UTC.**
The fixes merged on 2026-11-26." (dated); "📝 Brief written 2026-11-29 by session abc (commit
`9b4a8f8f`)." (hash); a sub-bullet "- Paused 2026-12-20 at act 1; the worktree is at
`9b4a8f8f`." (hash). The one test of this (`test_a_bound_after_the_delta_clause_does_not_count`)
puts the note after `*Intent record:*`, where both stops fire; remove either stop and the suite
stays green (`FQ7`).

This widens the gap the README files as known (`MB2`, "a recognised bound beside a moving one"):
the "recognised bound" can be any date, hash or event in the item's later notes, and a pointer
gathers such notes as it is claimed, briefed and paused. A bold title that begins with the word
("**Delta re-check queued: ...**") is also taken for the label. And `delta_paths` ends the same
clause somewhere else (the intent label or the end of the item), so a path named in a later part
is read as a delta path: one clause, two ends, though `_delta_label`'s docstring calls it "the
one reading".
**Counselled fix:** end the clause at the first label of any typography (a capitalised word or
two and a colon, emphasised or not), at a sub-bullet, and at the sentence that follows the last
path or bound; keep sub-bullet boundaries through `parse_items` so the leg can see them; give
`delta_paths` the same end.

#### FQ5 — MINOR — the changelog's measurements do not re-derive, and they measure the wrong side

**The numbers.** The method is not in the delta, so I rebuilt one and say what it is.

- *"On the board's 917 pointer texts it flags 113, all read as true."* Every version of every
  roadmap file reachable from `39c5dde3` (4,761 blob versions, 36,479 item instances) holds 976
  distinct item bodies that `is_pointer` accepts. The scanner as it stood at `39c5dde3` flags 130
  of them; at HEAD, 121. Restricting to the split board (792 and 84), dropping section READMEs
  (780 and 77), or taking the 160 section alone (743 and 60) does not give 917 or 113 either.
  Not reproduced.
- *"Replayed over the 131 commits since the check landed, its flags fall from 15 to 5 ... the 10
  it dropped all named a sibling that already had a brief; the 5 kept are true."* Replaying the
  second-pointer check in process over the 302 non-merge commits that touch the board between
  `27254070` (where the check landed) and `39c5dde3`, the scanner before the fix raises 17 flags
  and the scanner at the fix raises 5. The 5 and both statements about them re-derive: at each
  kept flag's commit no review file named the sibling in its `Board:` line; at each of the 12
  dropped, one did, and it had no verdict heading. The 131 and the 15 do not re-derive.
- *"On the 30 queued pointers today, four ... and two old items in the review-owed README."*
  Re-derives: the scanner at `39c5dde3` over that commit's tree flags four queued pointers
  (`160/1760`, `160/1770`, `160/1780`, `160/2090`) and two README items (lines 98 and 130), of 33
  queued by my count where the changelog says 30. At my HEAD: 29 queued and not landed; three
  "no recognised fixed bound" warnings, on `160/1770`, `160/2250` and line 130 of the
  review-owed README; 1,049 roadmap files opened, 1,333 items checked. Two of the six flagged
  at the fix still stand.

**The wrong side.** "All read as true" is a claim about the texts the leg *flags*. The failure
this fix exists to stop is a text it *accepts*. Of the open texts in that history the leg
accepts 741: 447 by an event, 200 by a date, 90 by a hash, and 4 by a hash range, the one form
that is a bound by construction. Nothing in the delta says any of the 741 was read.
`pointerscan.py`'s own docstring (32-34) records an earlier measurement whose "script and the
unit were not kept"; this one repeats that.
**Counselled fix:** keep the census as a script or a test that prints its revision, its unit and
both sides (flagged and accepted, by kind); restate the three numbers from it; and read a sample
of the accepted side, starting with the texts that hold a start word.

#### FQ6 — MINOR — "briefed by the fact" reaches only a linked brief, and the join is loose

On the record this fix works. At HEAD `briefed_by` and an independent reverse join (every file
under `docs/reviews/` whose header `Board:` value names the item) agree on all 29 queued
pointers: 26 briefed, 3 not. Over 509 commits and 18,063 queued-pointer states since the check
landed, no pointer had a brief file while `briefed_by` called it unbriefed. `board_values_of`
agrees with the header check on all 332 review files. What follows is what constructed cases
show beyond that record.

- **Only a linked brief is found.** `briefed_by` (1508-1530) reads the files the pointer links. A
  brief that names the item in its `Board:` line, with no markdown link back from the item and no
  mark on it, is read as unbriefed: also when the item names the brief as a code-span path, links it
  from the repo root, or links it one directory short. That is the direction the brief calls worst
  (the next author is told to widen a pointer whose brief has pinned its delta). The docstring's
  "the queue finds a brief by its files, never by words on the board" (1519-1520) says more than the
  code does. The surface a hand brief-writer follows, `skills/review/brief.md`, asks for the
  `Board:` line (item 6) and nowhere for a link from the item; only the fleet prompt does
  (`skills/fleet/brief-prompt.md` step 4, "brief written, path").
- **The join is a substring test on the file name** (`Path(rel).name in value`, 1526). A `Board:`
  line naming `1020-open.md`, or `020-open.md` in another section, briefs item `020-open.md`. No
  two board items collide today; the full-path half alone passes every test (`FQ7`).
- **The join does not look at what the file is.** A queued pointer that links an earlier pass's
  file on the same item (verdict landed), or a withdrawn pass's file, is briefed. The board
  legend rules out re-queuing a landed item, so the first needs a mistake to occur; the second
  is what `REVIEW.md` says of a withdrawn pass ("the item's `⏳` stands").
- **The marks read too much and too little.** Briefed: "no  brief written" (two spaces), "No
  *brief* written", "without a brief written", a sibling's "brief written" quoted in passing,
  "the first pass's brief [here](..)", "Not briefed 2026-12-20", "To be briefed 2026-12-30".
  Unbriefed: "The brief has been written", "Brief landed 2026-12-01", "BRIEFED, not run".

**Counselled fix:** find the brief from the review store, not from the pointer: read the header
of each file under `docs/reviews/` (the scanner already does, for the header check), match the
`Board:` value's path exactly, skip `withdrawn/` and a file that already carries its verdict,
and keep the link and the marks as the fallback. Add the link step to `skills/review/brief.md`
either way.

#### FQ7 — MINOR — the tests pin the cases the builder wrote, not the lists the code carries

Mutating a scratch copy of `tools/` one edit at a time (181 tests and the selftest each run):

- **Red, as it should be:** `_NOT_A_BOUND` loses "between"; the hash loop ignores
  `_NOT_A_BOUND`, or `_LOWER_END_AFTER`; no clause stop at all; the dated form dropped, or its
  "landed with this pointer" half; any verb at all accepted after "that"; no `Board:` join; the
  marks lose their no/not guard; the reader ignored. In `reviewscan`: no 60-line limit, no stop
  at the first `##`, no fence skip.
- **Green, with the logic gone:**
  - `_NOT_A_BOUND` loses "past", "beyond", "following";
  - `_VERB` loses eleven stems at once (introduce, write, complete, finish, extend, bring, move,
    change, fix, merge, make);
  - `_DATED_BOUND` loses "merged", "closed", "applied"; or loses its "merge `<hex>`" half;
  - `_LOWER_END_AFTER` loses "onwards", "forwards";
  - `delta_region` loses `_DELTA_STOP`; or loses the intent-label stop (each covers the other in
    the one test);
  - `_delta_label` loses `_DELTA_PLAIN`, so a plain `Delta:` is no longer read by the leg;
  - `delta_paths` goes back to the first bare use of the word, which undoes claim 6;
  - `briefed_by` joins on the full path only;
  - `_BRIEF_MARKS` loses "brief [", or loses "review: brief [" (each covers the other);
  - `reviewscan` counts only a header's first `Board:` line.

So claim 6 has no test (the test named for it exercises `delta_region`), the plain label has no
positive test, and most of each word list can be deleted or, by the same token, widened without
a test noticing. The selftest's "each recognised fixed bound is silent" covers three forms.
**Counselled fix:** one test per list entry kept, each with its negative twin; a test of
`delta_paths` on the title-then-label shape; a positive test of the plain label.

#### FQ8 — LOW — record and wording slips in the delta

- **Recorded specimens were edited to stay silent.** `39c5dde3` adds "the commit that closes
  `999/001`" to four of the selftest's recorded specimens and to sixteen pointer texts in older
  tests. `_SPEC_INSTANCE_3_CLEAN` is still introduced as "the same pointer after 7ca1f1d
  stripped it ... the corpus's own model of a compliant pointer" (1764-1765), and the block's
  header still says the full versions live in history (1741). They no longer match it, and
  under the new leg the real one is not compliant. Say they are amended, or keep them as
  recorded and assert the one new warning.
- **A cross-reference reaches the wrong rule.** README 2134-2135 and `pointerscan.py` 730 cite
  "`REVIEW.md` rule 4" for "paths and bound". The words occur once in `REVIEW.md`, at 777, in
  § *One open pass per subject*. Rule 4 says "naming the delta and the intent record".
- **"Each measured"** (702-703) is not true of eight verb stems (`FQ1`).

#### FQ9 — LOW — security, code altitude

- **Two of the new patterns are quadratic on a run of white space.** `_DELTA_PLAIN` (733) puts
  two `\s*` either side of an optional class, and `_DATED_BOUND`'s third alternative (762) puts
  `\s+` and `\s*` either side of an optional group. Measured on synthetic text: "delta" then
  32,000 spaces takes 9.9 s in `_DELTA_PLAIN.search` and 12.6 s through `scan_text` for one
  item; "landed" then 32,000 spaces takes 5.4 s in `_DATED_BOUND.search`, and 128,000 takes
  92.7 s. Each fourfold growth costs about sixteenfold. The other new patterns (`_DELTA_EM`,
  `_DELTA_STOP`, `_EVENT_BOUND`, `_BRIEF_MARKS`, the hash loop) stayed linear to 128,000
  characters, and none has the nested repetition OWASP calls an evil regex. So one long line in
  a board file stalls the scanner at the hook and in CI for whoever runs it. The house has met
  the class before and fixed it in other guards. Write the first as one class
  (`[\s:\u2014\u2013-]*`) and the second as `\s+(?:(?:with|in|by)\s+)?this`; pin each with a
  timing test on a long run.
- **A symlink in `docs/reviews/` is followed out of the repo.** `_link_paths` refuses a lexical
  climb, an absolute path and a URL. A link to `docs/reviews/b.md` that is itself a symlink to a
  file outside the repo is read by the working-tree reader, and its `Board:` value is honoured.
  Nothing of the file is printed; what leaks is one bit, and the index plane reads blobs and is
  unaffected. The same reader serves the intent-record links, from before this delta.
- **`BRIEF_HEAD_BYTES` bounds nothing.** `briefed_by` reads the whole linked file and then slices
  the first 16,384 characters, so the cap saves no read; `reviewscan` reads the same header
  through a bounded window. Use `reviewscan`'s reader, and refuse a symlink there.

Severity: low. Recurrence step: the link reader stays inside `--root` after resolving, as
`indexscan` was made to, with a test that plants a symlink.

### The brief's claims and assumptions, answered

1. *Rule 4: "or with no upper end, which `pointerscan` flags".* True of the tested spellings,
   not of the ordinary ones in `FQ1`.
2. *"Names no list of moving spellings ... a spelling it has never seen is warned."* False:
   `_NOT_A_BOUND` is such a list, and the event and dated forms have no start test (`FQ1`).
3. *The recognised forms.* As listed. "Which happens once" fails for the verbs that recur, and a
   hex token that is no commit passes (`FQ1`, `FQ2`).
4. *Paths alone warned; no delta line not read; a landed pointer not flagged.* Each holds for
   the tested shape. Paths alone is silent when later text holds a token (`FQ4`), and "no delta
   line" is in fact "no label the cutter reads" (`FQ3`).
5. *The known gap, `MB2`.* Stated honestly, not made worse by the fix, and wider than its
   example (`FQ4`).
6. *`delta_paths` finds the delta by its label.* Holds where an emphasised label exists; no
   test pins it; it ends the clause elsewhere than `delta_region` does (`FQ4`, `FQ7`).
7. *Briefed by the fact, else by a mark.* Holds on the whole record. "The fact" is reached only
   through the pointer's link (`FQ6`).
8. *The measurements.* The four and two, the 5 kept and both "true" statements re-derive. The
   917, 113, 131 and 15 do not (`FQ5`).
9. *The widening paragraph.* Matches the tool: one list is printed; a local line whose words
   loosen a shared one is printed under the notice that it does not bind and is to be reported;
   a line named for a V-number is refused with exit 2. Not raised. Its closing sentence cites
   "the record", a session file, which is barred until act 2.

- **A1** (every accepted form names a closed set): false, by probe (`FQ1`, `FQ2`).
- **A2** (the clause is the whole delta and nothing else): false both ways, by probe (`FQ3`,
  `FQ4`). A label wrapped across a line, a code span and a link inside the clause are read
  correctly.
- **A3** (an accepted hash is a commit acting as an upper bound): false, by probe (`FQ1`, `FQ2`).
- **A4** ("briefed" holds exactly when a brief pins the delta): holds on 29 of 29 live pointers
  and 18,063 of 18,063 recorded states; false on constructed cases in both directions (`FQ6`).
- **A5** (`board_values_of` reads what the header check reads): holds, 332 of 332 files, no
  header typography unread. Not raised.
- **A6** (the tests red when the logic breaks): they red for the tested cases and stay green for
  most of each list (`FQ7`).
- **A7** (the numbers re-derive): in part (`FQ5`). The sample of "all read as true" is act 2's:
  the flagged and accepted texts are 160-section items, barred until then.

### The four lenses

1. **Approach.** Turning the leg round was the right turn, and it was made: the default is now
   the warning. What was asked for in place of "a list of moving spellings" has a list of start
   words inside it and two recognisers with no start test, so the `MAJOR` it answers is narrowed,
   not closed (`FQ1`). For `BV1` the `Board:` line is the right fact; the code reaches it by the
   pointer's link, which is the one thing about a brief that is words on the board (`FQ6`). A
   pointer re-queued on its own item, a withdrawn brief and a brief naming two items: the first
   two read as briefed, the third briefs both items, which is right.
2. **Correctness.** Re-driven by probe: every counter-example in the tests is warned; the
   self-referential forms are silent; a recurring-action description, a hash in a non-bound role
   and a clause the cutter misreads are each read as bounded or not read (`FQ1`-`FQ4`). Each
   mark and non-mark the delta names behaves as it says; neighbours of each do not (`FQ6`).
3. **Completeness.** Mirror surfaces under V3 below. The recognised forms have one home
   (`fixed_bound`'s comment, which the module docstring points at); the README repeats them in
   full and the warning, the hint and the changelog in short, without contradiction. The census
   could have been a mode or a test of the check itself, and was not (`FQ5`).
4. **Security and privacy.** Design altitude: a wrongly accepted form removes the warning that
   would stop a later taker reviewing commits past the landing, its own among them. That is the
   independence rule 4 protects, and `FQ1` is the finding. Two things stand behind it: the taker
   is told to pin a moving bound it notices, and a brief pins the delta by hash, as this one
   did. Code altitude is `FQ9`, checked against OWASP's account of regular expression denial of
   service (an "evil regex" is a repeated group holding a repetition or an overlapping
   alternation) and the path-traversal and link-following classes. No personal data or secret
   is read, held or printed by the delta. **`/security-review` is discharged on grounds:** it
   reads the session's pending diff, the delta is landed, and my worktree's only pending change
   is this brief, which the scanner must never be run over; the code-altitude read was done by
   hand.

### The standing checklist

- **V1, no claim stronger than its evidence.** `FQ1` (four places claim an unknown spelling is
  warned), `FQ3` (a coverage line that counts items the leg did not read), `FQ5`, `FQ6` (the
  docstring), `FQ8`.
- **V2, recorded proofs re-run.** All four re-run lines ran, exit 0: `test_pointerscan` 181 tests
  OK, `test_reviewscan` 87 OK, the selftest ok, the scan (27 findings, 3 of them the bound
  leg's), the checklist. The changelog's measurements: `FQ5`.
- **V3, a changed rule swept to its mirrors.** Read: `CONCURRENCY.md` § *Orchestrated queue runs*
  (the pointer "by path and by the item the work closes", agrees with the event form); the board
  legend in `docs/roadmap/README.md` and the child template's (neither teaches the bound);
  `skills/review/plan.md` (the source of "names no delta"); `skills/review/brief.md` and
  `skills/fleet/brief-prompt.md` (`FQ6`: the hand brief-writer's list lacks the link the check
  depends on). No surface contradicts the new sentence of rule 4.
- **V4, one fact, one home.** The forms: one home, as above. Where the delta begins: one reading.
  Where it ends: two (`FQ4`).
- **V5, no internal contradiction.** The "paths and bound" citation reaches `REVIEW.md` and not
  the rule it names (`FQ8`). The README's "a branch or worktree name" is warned unless the name
  holds hex (`FQ2`). Cross-references checked for the rule reached: README's "the join
  `reviewscan` reads" reaches `board_values`, which the header check also reads; rule 4's
  `320/420` is a barred item, checked in act 2.
- **V6, security and privacy.** Lens 4 above; `FQ9`.
- **V7, spawn provenance.** In the brief, and above.

### Checked and not raised

- **The turn itself.** Every counter-example the tests carry is warned at HEAD, the named refs
  are still named in the message, and the general message teaches the lawful form.
- **The leg is no worse than before the fix.** A named ref is still read from the whole body
  before the clause is consulted, so nothing warned before is silent now.
- **False warnings on lawful forms** (the safe side): "the intent record's own file: `a..b`" is
  cut short by the words "intent record" and warned. Not raised; the message says what to write.
- **A5** and the reuse of `reviewscan`'s reading: one reading at HEAD, no drift across 332 files.
- **A4 on the record:** no briefed pass read as unbriefed in 18,063 recorded states. Seven items
  were at some commit read as briefed only through a file that already carried a verdict
  heading (`160/1460` for 64 commits; `160/1540`, `160/1590`, `160/1620`, `160/1760`,
  `160/2090`, `160/2190` for 1 to 6). A pass that is running keeps its brief, so these may all
  be right; act 2 reads them.
- **Claim 9**, the widening paragraph: accurate against the tool.
- **A pointer with a landed stamp is skipped by the leg.** It is then reported by the queue-state
  detector, so it is not silent.
- **An observation, outside the delta.** The scan prints 27 standing findings at HEAD (23 of
  them the unglyphed-title rule). A new pointer's bound warning is one line among them, and two
  of the six this leg raised on the day of the fix have stood for two weeks. The leg is
  warn-only by design; I note only that a warning nobody is routed to is a weak second layer
  behind `FQ1`.

### What I met that I should say

- **Commit subjects.** Listing later commits on the delta's files printed the subject lines of
  about 75 commits, several naming board items and earlier findings by tag. Subjects only; no
  message body was printed. `git show --stat --format='%h %s'` was used on `39c5dde3` and
  `e74a8b8a` for the file list, which prints no body either.
- **Item text read by program, not by me.** The census scripts parsed every roadmap file and
  every historical version of one, the 160 section included, and printed refs, kinds, counts and
  flags, never an item's words. The scan's own output (re-run line 3) prints each flagged
  item's title. One sweep printed the index's title line for `160/1930`.
- **Three header fragments.** One census script printed three 50-character fragments of
  header-block prose, one from this brief and two from other files under `docs/reviews/`, while
  listing lines that look like a `Board:` field. None bears on this delta.
- **A names-only search of barred folders** for the `FQ` prefix: one file uses it, this one. The
  prefix is free.
- **A slip against the spawn prompt:** one command line carried a no-op subshell with `cd` in
  it. It changed nothing and was not repeated; the tests were run by `unittest discover -s`.

### Method record

In order, each with its command or file and its result in the review log (`<REVIEW_LOG>`), which
the orchestrator appends below this verdict word for word:

1. Checked the model, read the brief whole, skipped the session-log step.
2. `git merge-base --is-ancestor` for the four commits (exit 0 each); pinned HEAD.
3. Read `REVIEW.md` whole; read the delta body-free with `coldsweep --commit ... --path ...`.
4. Read `pointerscan.py` and the header code of `reviewscan.py` at HEAD; `git blame` on the
   delta's ranges; listed the later commits per file.
5. Ran the four re-run lines, one process at a time under `nice -n 10`, `uptime` first.
6. Named my assumptions (L1-L6), then drove synthetic probes through the scanner's own
   functions: `probe1.py` (the bound forms), `probe2.py` (labels and the clause's end),
   `probe3.py` (`briefed_by`, file and mark routes), `probe4.py` (links and a symlink),
   `probe5.py` (`delta_paths`), a `checklist.py` probe (claim 9), `redos.py` (timings).
7. Censuses, flags and counts only: queued pointers at HEAD by accepted kind; every pointer text
   in history at `39c5dde3`, with the scanner as it stood there (`git archive 39c5dde3 tools`)
   and at HEAD; review-file headers; `briefed_by` against a reverse join at HEAD and at each of
   509 commits; the second-pointer check replayed over 302 commits before and after the fix.
8. Mutated a scratch copy of `tools/`, 22 edits to `pointerscan.py` and 4 to `reviewscan.py`,
   running the module's tests and the selftest after each.
9. Swept the mirror surfaces with `coldsweep` (the brief's line and one wider pattern, both
   with the brief's three `--also-exclude`s) and read each hit that teaches the pointer grammar
   or "briefed".
10. Checked the regex and path findings against OWASP's page on regular expression denial of
    service (fetched 2026-12-27; no project detail was sent).

### Not done, and why

- **`/security-review`: not run.** Discharged on grounds under lens 4.
- **A reading of the accepted and flagged pointer texts** ("all read as true", and whether any
  of the 73 accepted texts with a start word is a true miss): deferred to act 2, because they
  are 160-section items the brief bars until then.
- **The 917, 113, 131 and 15 were not reproduced.** I could not find the definition that gives
  them; what I ran instead, and its numbers, are in `FQ5`.
- **The whole test suite was not run**, only the two modules the brief names, under the load
  rule. The `--staged` plane was exercised by the delta's own tests, not by a probe of mine.
- **No live system was read or written**, and no child repo was opened (count: 0). None was
  needed.
- **Out of scope, per the brief's non-goals:** `tools/checklist.py` and the rest of `f8f1da65`
  beyond the one paragraph (probed only to test that paragraph's sentences); the first passes'
  other findings; `pointerscan`'s other detectors.

### Verdict so far

**Not ready to use**, for `FQ1`: the bound leg's warnings can be trusted, and its silence cannot
yet be read as "this delta is bounded", which is what rule 4 and the README now say it means.
The `BV1` fix is sound with findings (`FQ6`). **1 MAJOR, 6 MINOR, 2 LOW.** Nothing is applied by
this pass; the findings are the principal's to decide (rule 3). Act 2 reconciles against the
barred items and the held sibling, names each finding's class, and says whether the MAJOR count
is falling.
