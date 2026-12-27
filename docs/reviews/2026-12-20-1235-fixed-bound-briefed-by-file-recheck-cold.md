# Cold re-check — `pointerscan` asks for a recognised fixed bound, and finds a briefed pass by its file (`160/2130`, for `160/1930` and `160/2080`)

**Status: REVIEWED 2026-12-27 UTC — Not ready to use, for one MAJOR (`FQ1`): 1 MAJOR, 6 MINOR,
2 LOW. Acts 1 and 2 are below the divider; the tally is unchanged at reconcile and no finding
was formed there. The `BV1` fix is sound with findings. The nine findings await the principal's
decision (rule 3); nothing is applied. The held sibling and the reviewer's log were folded
below the verdict by the orchestrator on 2026-12-27 UTC. Was QUEUED 2026-12-20 UTC.**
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
was kept outside the tree and released once the findings were committed; it is now folded below
the verdict, under *Deferred sibling, folded below the verdict*. The delta's own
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

---

## Verdict, act 2 — the reconcile and the final verdict

Written 2026-12-27 UTC, after act 1 was committed and landed on `main` as `afed45eb` (`git log`
shows it as my worktree's HEAD, and the tree was clean when this act began). Nothing above this
heading is revised; one statement of act 1 is corrected here, under *Corrections*.

**Final verdict: Not ready to use, for one MAJOR (`FQ1`).** What is not to be relied on is the
bound leg's silence: a quiet `pointerscan` is not yet evidence that a pointer's delta is fixed,
though rule 4, the README and the fix's own bar statement now treat it as that. Its warnings are
sound, and it is better than what it replaced. The `BV1` half is sound with findings.
**Tally unchanged: 1 MAJOR, 6 MINOR, 2 LOW.** No finding was formed at reconcile. Four are
sharpened by what the barred records hold (`FQ1`, `FQ3`, `FQ5`, `FQ9`), and two are tied to open
findings of the first passes (`FQ7`, `FQ9`). The findings are the principal's to decide (rule 3);
nothing is applied.

### Provenance of act 2

- The only message between the acts is the orchestrator's release message, quoted next. It is
  process only: a commit, a path, what may now be read, the deliverable. It asks nothing about
  the delta and sets no limit on length or time.
- No contact with any author session, brief-writer or earlier reviewer, in either act.
- **Paths replaced:** the held file's absolute path is written `<HELD_COPY>`; the lines are
  re-wrapped; no other word is changed.

> Act 1 is committed and landed on main as afed45eb; act 2 is released. You may now read the one
> held file: <HELD_COPY> (write it as <HELD_COPY> in the verdict), and the items the brief barred
> until phase 2. Reconcile as the brief's Process step 3 says, give the final verdict with each
> finding's class in the brief file, and reply "ACT 2 SAVED". Do not fold the sibling into the
> file: the orchestrator folds it verbatim. This release message goes into your provenance
> verbatim, with each absolute path replaced by its named placeholder.

### What act 2 read, in this order

The barred items first, the sibling last, as Process step 3 asks.

1. The three items: `160/2130` (34 lines), `160/1930` (99), `160/2080` (116), each whole.
2. The first pass on the bound leg, `2026-11-29-1930-pointer-bound-no-symbolic-ref-cold.md`:
   whole, 1,097 lines (brief, both acts, folded sibling, log).
3. The second full pass on the review bar, 2,675 lines, in
   `2026-12-13-0557-review-bar-and-fix-before-use-second-full-cold.md`: lines 1 to 1,918 whole,
   which is the brief, both acts, the 35-row merged list and the folded sibling. Of its reviewer's
   log (1,919 to 2,675) I read the sections on the live board, the as-landed replay, regex cost and
   the mutation run (2,043 to 2,102, 2,161 to 2,169, 2,339 to 2,346). The other 680 lines of that
   log are **not read**: they are the working record behind findings on the review bar's doctrine,
   which this re-check does not judge, and the verdict they support was read whole.
4. The message bodies of `6cae78d1`, `39c5dde3`, `e74a8b8a` and `f8f1da65`.
5. The intent records `320/420` (74 lines) and `200/060` (36), each whole.
6. The fix session's log, `2026-12-14-1011-queue-run-accepted-fixes-and-findings-sorted.md`,
   whole (78 lines); and lines 150 to 162 and 258 to 274 of
   `2026-07-22-1036-invariant-candidates.md`, the record the widening paragraph cites.
7. Board text act 1 could not read: the delta clause of each of the 29 queued pointers; items
   `160/2250`, `160/2260` and `160/2270` whole; the first lines of `160/1760`, `160/1780` and
   `160/2090`; and from the board's history, the clauses the census had singled out (below).
8. Last, the held sibling at `<HELD_COPY>`, whole (75 lines).

Not opened: any other prior verdict, any other session log, the archive section, and the other
`160` items beyond the clauses named in 7.

### What the barred records add

- **`MB1`'s counsel was narrower than the fix.** The first verdict counselled reading for "a hash
  range, a list of hashes, or a commit named by what it does to the board ... and warn when it
  finds none". The fix also recognises a single hash, a dated landing and eighteen verb stems.
  The board's history needed some of that (200 of the accepted open texts are dated landings),
  and the item says four false flags were fixed "while iterating", one of them "a verb the form
  list lacked". Each addition came without a test of whether the token is the upper end, and
  those additions are where `FQ1` lives.
- **The author's own bar statement names `FQ1`.** `160/1930` gives the fix's commitment as "every
  child's authors take a quiet `pointerscan` as proof that a review's scope is fixed" and its
  worst failure as "a moving bound read as fixed". So the reliance act 1 inferred is stated.
- **The commit body is candid where the code is not.** `39c5dde3` says "Test fixtures that used
  a delta with no bound as a quiet baseline now carry a lawful one". The specimens' own comments
  still call them recorded (`FQ8` stands, as a slip of the in-file text only).
- **The measurements.** The item splits the 113 as "73 on the split board, 40 in the one-file
  era"; my split is 84 and 46. It adds a third figure, "866 non-landed pointer states", against
  my 914 open texts. Neither the commit body nor the session log gives the method. `FQ5` stands.
- **The record behind the widening paragraph** does propose both layers and "one verification
  pass" (lines 156 and 259 to 270), as the paragraph says. Claim 9 holds whole.
- **Rule 4's `320/420`** reaches the hand-up it names, and the item bears out "four commits past
  the landing".

### `FQ1`, with the board's text open

- **No queued pointer at HEAD is a miss.** I read all 29 delta clauses. The 24 accepted by an
  event and the one accepted by a hash each name a closed set. One carries the recurring shape
  in a widening note ("in the commits that build `210/020`", on `160/2180`); that item's build
  is finished, so nothing has grown.
- **The board's history holds one.** `160/1130`, queued 2026-11-09 and run 2026-11-16, gave its
  delta as "the file at HEAD on `main`, not the redraft commit alone: the ADR was reworked to one
  central file after the redraft (`c687e446` then `7c2beaea`, both 2026-11-09; `160/650`). Read
  the current file." That scope moves by its own words. The leg reads it as bounded, at the fix
  and at HEAD, on a hash named in passing (`kind=hash`, no finding; re-driven in a synthetic
  shell). It is one of the texts the fix was measured on.
- **The rest of what I singled out is sound.** The 73 accepted texts with a start word and no end
  phrase are 22 items, and all but that one are closed forms ("from `8d10487` to the merge that
  landed it on `main` on 2026-10-05"). A seeded sample of 42 more accepted items (14 each by
  date, hash and event) and of 14 flagged ones read as the leg reads them. So "all read as true"
  holds for the flagged side on my sample, and the accepted side is right nearly always on the
  board's own habits of speech. The failure is in what the check promises about speech it has
  not met.
- **Not independent of the brief.** The brief's own body names this failure as the fix's worst,
  and its lens 2 lists "a recurring-action description, a hash in a non-bound role, a clause the
  label cutter misreads", which are the sibling's questions 1, 3 and 5 in short. I read that
  before I probed, so `FQ1`, `FQ2` and `FQ4` land where the brief pointed. Each was measured by
  me. What the brief did not point at: the start used with an event or a date, the unread label
  (`FQ3`), the wrong side of the census (`FQ5`) and the two slow patterns (`FQ9`).

### `FQ3`, with the board's text open

`160/2250`, `160/2260` and `160/2270` are three of a kind: full cold re-runs "at 'high' effort",
each queued on the principal's pick of 2026-12-20, each naming a subject and no delta. `160/2250`
says so: "at the commit the brief pins, not a delta: the earlier verdicts and their fixes are
context for the brief". The leg's one warning among the three is on that sentence. It takes the
words "not a delta:" for the delta label and reports that the text after them names no bound.
The other two never use the word and are not read. So of the leg's three warnings at HEAD, one
comes from a clause that says it is not a delta, and two owed reviews of the same kind pass
unread. The README's ground for the silence, that a queued mark naming no delta "is a wait on
something other than a review", is not true of them: `skills/review/plan.md` also counts a review
as owed when "the principal's words on it" say so. `FQ3` stands at MINOR, now with live
instances.

### The first passes' other findings, where a fix touches one

The brief makes `MB2` to `MB10` and `BV2` to `BV27` non-goals "except where a fix makes one worse
or claims to close one". Checked against both verdicts:

- **`BV14` (merged row 26, not yet ruled), made worse.** It found three quadratic costs in this
  file and a symlink followed on the working-tree plane, and counselled a timing test as the
  recurrence step. The fix adds two more quadratic patterns (`FQ9`). It also carries the slowest
  one it named, `_LINK`, to new ground: `brief_links` now runs it over the whole body of every
  queued pointer whenever a commit adds a pointer, where before it ran over the intent-record
  region of the new pointer alone. Re-driven here on that pass's shape (a body ending in `](a`
  repeated): about 9 s for a 6,000-character body and 36 s for 12,000, on a machine under very
  heavy load; that pass measured 2 s at 6,000 and 23 s at 24,000. `FQ9`'s symlink is that
  pass's (d), reached by a new caller. `FQ9` stays LOW; it now reads as a recurrence.
- **`MB7` and `BV16`, repeated.** The first passes found 16 and 15 behaviour-changing edits that
  left the tests green and counselled one case per list entry. The fix's new lists repeat the
  class: 12 of 22 here (`FQ7`). Three passes on this file have now said it.
- **`MB2`,** the mixed bound: documented by the fix as a known gap, not made worse, and wider than
  its example (`FQ4`).
- **`MB4`,** two homes for the bound's form: eased. The check now accepts the form
  `CONCURRENCY.md` teaches; rule 4 still names one.
- **`MB5`, `MB6`, `MB9`, `MB10`, `BV23` and the rest:** untouched by the fix, and none claimed
  closed. `MB9` (a landed stamp skips the leg) is the point act 1 checked and did not raise.

### Corrections to act 1

- **`FQ6`, third bullet.** Act 1 said re-queuing a landed item "needs a mistake to occur",
  because the board legend rules it out. `REVIEW.md` § *When a finding is fixed before use* puts
  a re-check "on the subject's one open pointer", which `MB9` reads as the same item; the two
  texts differ. It matters less than it looks: a re-queued item that carries its first pass's
  RAN stamp is taken out of the open set by that stamp before the brief is looked for. The stale
  link bites only where no stamp was written. Severity unchanged.
- **"Seven items ... act 2 reads them."** Read. `160/1460`'s linked brief has the word "verdict"
  in its title, which my test took for a verdict heading; the other six were passes mid-run, act
  1 saved and the glyph still on. Each was rightly briefed. A4 holds on the whole record.
- **The three items that have left the warned list** since the brief-writer's run (`160/1760`,
  `160/1780`, `160/2090`) did so because their passes ran; none is now read as bounded. The
  README item at line 98 left it when `8d3faaac` widened the landed stamp.

### The sibling's seeded questions

1. **Recurring-action events.** Answered by `FQ1`. Its two examples re-driven: "the commits that
   change `x.py`" and "the commits that fix `MB1` and `BV1`" are each silent. So `160/2130`'s own
   head would pass without its tail. Its tail is what bounds it.
2. **Plural events with no end.** "The commits that apply the rulings" is silent. `FQ1`.
3. **Hash roles.** Five of its six cases are silent: "authored by `4817868d`", "the orchestrator
   `5c06674e`", "PR head `abc1234`", "base `abc1234`, and later commits", "commit `abc1234` and
   everything after it". "From `a` through to the tip" is warned. `FQ1` and `FQ2`.
4. **Does documenting `MB2` meet V1?** In the README the gap stands two sentences below the
   property it limits, which is honest there. Rule 4 carries the property and not the gap. And
   the gap is wider than stated (`FQ4`). Answered by `FQ1`'s fifth counsel and `FQ4`.
5. **The label cutter.** A bold word inside the clause does not cut it. A bold `**note:**` does,
   and warns a bounded delta (the safe side). A bound continued on a sub-bullet is read. Later
   text brings a "fixed form" in (`FQ4`). Of the four false flags the item says were fixed while
   iterating, the title's "delta" has a test; the verb list, the bold run and the emphasis run
   have none that survives mutation (`FQ7`).
6. **A stale brief on a re-queued item.** Yes, it reads as briefed (`FQ6`), within the limit the
   correction above gives.
7. **Withdrawn and draft briefs.** Both count. The test is `/reviews/` anywhere in the linked
   path, so a file under `withdrawn/` or `drafts/` briefs the item its `Board:` line names
   (probed for `withdrawn/`, read from the code for `drafts/`). `FQ6`.
8. **Fallback marks.** A historic "Briefed 2026-11-29 ... for the first pass" briefs a later
   queued pass. "Brief written? no." is a mark. "The brief is not yet written" and "Brief: to be
   written" are rightly none. `FQ6`.
9. **Measurements not shipped.** `FQ5`.
10. **The pointer's path list omits two files its commits change.** No leg compares a pointer's
    paths with the commits it names, and the delta does not claim one. `CHANGELOG.md` is dropped
    by the scanner as a shared surface in any case. The brief caught the omission by hand. Not a
    finding on the delta; noted for whoever rules on the pointer grammar.
11. **Who detects a local line that loosens a shared one?** The reviewer. No tool does, and
    `tools/README.md` says so in terms; the printed list carries the notice. The paragraph states
    a rule for the reader, not a promise of a check. Not raised.
12. **Was the re-check owed under the section's classes?** The reviewers classed both MAJORs:
    `MB1` as "shown by constructed cases and one live instance ... the silent one", `BV1` as
    "MAJOR, issue". No decision classed either: the items record his answer of 2026-12-14, which
    accepts the recommendation on each and names no class. So this pass ran on the reviewers'
    classing and the board's queuing, not on a classed decision.

The sibling's re-run results agree with mine in kind. Its 256 tests are 268 at my HEAD (later
commits added tests); its six bound warnings are three now, for the reasons under *Corrections*.

### Each finding's class

As `REVIEW.md` § *When a finding is fixed before use* defines them: an issue has its failure
shown happening, by a command, a red test or a live instance. One caution from the second
verdict applies to my own classing: for a finding about text the defect can be shown while the
harm is not (`BV6`, not yet ruled), so `FQ5` and `FQ8` could fairly be called risks.

- **`FQ1`, MAJOR: issue, of the silent kind** (a check that reads green while not checking).
  Shown by command on constructed cases, and by one clause from the board's own history.
- **`FQ2`, MINOR: issue, silent kind.** Constructed cases; the `160/1130` clause is also one.
- **`FQ3`, MINOR: issue, silent kind.** Live: two owed reviews unread, one warned on a misread.
- **`FQ4`, MINOR: issue, silent kind.** Constructed cases.
- **`FQ5`, MINOR: issue** on the record (figures that do not re-derive). No harm of the five
  kinds.
- **`FQ6`, MINOR: issue by constructed case only.** Its worst direction would be silent; none has
  occurred in 18,063 recorded states.
- **`FQ7`, MINOR: issue** (edits that leave the suite green, each shown). A test gap.
- **`FQ8`, LOW: issue** on the text.
- **`FQ9`, LOW: issue, security** (availability; the symlink leaks one bit). Timed and probed.
  Recurrence step, as `BV14` already counselled: a timing test for every pattern this file
  applies to pointer text, and a reader that refuses to leave the repo.

### Whether the chain stops, and whether the count is falling

- **It does not stop here.** This re-check returns a MAJOR of a counted kind, so under the
  section a re-check of `FQ1`'s fix is owed: one pass, scoped to that fix.
- **The count.** The two first passes fed this pointer one MAJOR each (`MB1`, `BV1`). This pass
  returns one. Over the pointer that is two, then one: falling. On the bound leg alone it is
  one, then one, and the one is the same failure in narrower form. On the briefed check it is
  one, then none, and that half is closed.
- **For him.** Read by subject, the bound leg's count has not fallen, and the section says that
  is where to stop and ask. A second list-shaped fix would earn the same kind of finding from a
  fourth pass. What would end it is the structural turn in `FQ1`'s counsel (a start demands an
  end, or recognise only the forms the doctrine teaches and warn on the rest), landed with a
  twin test for every form and the census kept as a script. Whether that fix then needs a pass
  of its own, or closes by lifecycle step 5 with each fix exercised, is his to say.
- **In the meantime** the check can be used as a warning. What should not be used is its
  silence, and one sentence in rule 4 and in the README would say so until the fix lands
  (`FQ1`, fifth counsel).

### Method and what was left out, act 2

1. `git log -3` and `git status --short`: act 1 is `afed45eb`, tree clean.
2. Read the items, the two verdicts, the commit bodies, the intent records and the session
   passages listed above, then the sibling.
3. Scripts, each in the review log with its result: the state of the three items that left the
   warned list; every queued pointer's delta clause; the 73 start-word texts and a seeded sample
   of 42 accepted and 14 flagged historical clauses (seed 20261227); the `160/1130` clause
   through the HEAD scanner; the sibling's exact cases for questions 1, 2, 3, 5 and 8; the seven
   items from act 1's join history; `brief_links` on the earlier pass's slow shape.
4. Scratch: **not deleted.** Two attempts to remove my scratch files were refused by the
   harness's permission rule, and I did not work round it. They are left in the session
   scratchpad, which the orchestrator's session shares, for the orchestrator to remove: the
   probe and census scripts, scratch copies of `tools/` at two commits, the mutation copy, a
   synthetic symlink tree, and pickles of board text read from this public repo. They hold no
   secret and no live capture.

**Not done:** the unread 680 lines of the second verdict's log, for the reason given; no test
suite was re-run in act 2 (the machine's load average passed 300 while other passes ran, and
nothing in the reconcile needed one); `/security-review`, as in act 1; the scratch clean-up,
as step 4 says. Nothing else is owed by this pass. The orchestrator folds the sibling and the
review log below.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The text below is the brief's `.deferred.md` sibling, verbatim, as the brief-writer wrote it. The
orchestrator (headless session `cf92519a`, started by drain session
`6c31d9bd-5900-4cce-9a86-bbf09fc0defb`; off-tier, forms no finding) held it user-local, outside the
repo and every worktree, while the pass ran; it was never committed. It was released to the
reviewer only after act 1 was committed and landed (`afed45eb`), and is folded here at the close so
the questions and facts the reconcile answers sit beside it. Nothing in it is a finding; the
verdict and reconcile above are the reviewer's.

# Deferred — seeded questions for the `160/2130` re-check (fixed bound, briefed by file)

Held back from `2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md` under the rule-1
split. Written by this brief-writer (transcript id `4b11d85a`, Opus 5.5, off-tier: these are
questions and observations, not findings; no severity is meant). Open only after the phase-1
findings are committed; then fold below the verdict, verbatim, and delete this file.

## The brief-writer's re-run results (2026-12-20 UTC, HEAD `6aadf82c`, Python 3.14.6, niced)

- `cd tools && python3 -m unittest test_pointerscan test_reviewscan`: `Ran 256 tests in
  114.393s`, `OK`.
- `python3 tools/pointerscan.py --selftest`: `pointerscan selftest: ok (0 failure(s))`.
- `python3 tools/pointerscan.py`: exit 0; coverage `1044 roadmap file(s) opened · 1328 item(s)
  checked`; 10 `grammar` and 23 `state` warnings. The "no recognised fixed bound" leg named six:
  `160/1760`, `160/1770`, `160/2090`, `160/2250` and the review-owed `README.md` at lines 98 and
  130. The fix note's list of 2026-12-14 had `160/1780` (by citation) where today has `160/2250`;
  `1780` no longer warns, `2250` is newer than the fix. Worth confirming why `1780` dropped out
  (its pointer reworded, or the leg now reads it as bounded).
- `checklist.py` with the brief and the four commits: exit 0, 117 lines, "7 shared · 0 of 0
  local · 4 section(s) from the brief".
- `160/2130`'s own pointer does not warn on either the bound leg or the citation-alone leg.

## Seeded questions

1. **Recurring-action events.** `_EVENT_BOUND` accepts "commit(s)/merge(s) … that|which <verb>"
   for a verb list that includes `change`, `make`, `fix`, `add`, `move`, `build`, `bring`. The
   docstring calls these "which happens once". "The commits that change `x.py`" or "the commits
   that fix `MB1`" is a description any later commit can satisfy. Is that a moving bound now
   accepted as fixed, the exact failure `MB1` named, moved to the fixed side? `160/2130`'s own
   delta is "the commits that fix `MB1` and `BV1`, up to and including the commit that lands
   this pointer": does its upper bound hold only because of the self-referential tail, and would
   the head alone pass?
2. **Plural events with no end.** Does "the commits that apply the rulings" (no "up to") read as
   fixed? Several such commits can land after the pointer.
3. **Hash leg roles.** The hash leg skips a hash preceded within 30 characters by after / since
   / from / between / past / beyond / following / session / worker / run / claim. Probe a hash
   in other non-bound roles inside the delta clause: "authored by `4817868d`", "the
   orchestrator `5c06674e`", "PR head `abc1234`", "base `abc1234`, and later commits", "commit
   `abc1234` and everything after it", "from `a` through to the tip" (a "from" hash with no
   upper bound in hex at all).
4. **Mixed bound (`MB2`) now documented as a known gap.** Does documenting it in the README meet
   V1 for a check whose stated property is "a spelling it has never seen is warned"? Is the gap
   wider since the fixed side grew (any recognised event word anywhere in the clause silences
   the clause)?
5. **Label cutter.** `_DELTA_STOP` ends the clause at the next `*Label:*` run of ≤ 60 characters.
   Does a bold phrase inside the delta clause, or a clause continued on a later bullet, cut the
   bound out of the region (a false warn) or bring a fixed form from the next part in (a false
   pass)? The fix note says four false flags of this family were fixed while iterating. Are
   they all tested?
6. **Stale brief on a re-queued item.** `briefed_by` counts a linked `docs/reviews/` file whose
   `Board:` line names the item. When a second pass is queued on an item that already links its
   first pass's brief (the shape `MB9` names), the old brief names the item and so reads as
   briefing the new pass. Is the new pass then called briefed when it is not? (Item `160/1930`
   itself carries "Review: brief [..]" for its finished first pass; here the re-check went to a
   new item, `160/2130`, but nothing forces that.)
7. **Withdrawn and draft briefs.** Does a link to `docs/reviews/withdrawn/…` or
   `docs/reviews/drafts/…` whose `Board:` line names the item count as briefed?
8. **Fallback marks.** "Briefed <date>" and "Brief written" are matched anywhere in the item
   body. Does a historic line ("briefed 2026-11-29 … for the first pass") satisfy a later queued
   pass? `(?<!\bno )` guards "no brief written", but what about "brief not yet written", "brief:
   to be written", or "Brief written? no"?
9. **Measurements not shipped.** The 917-text census and the 131-commit replay have no script in
   the delta. Claim 8 ("all read as true", "the 5 kept are true") is the builder's reading. V1/V2:
   can it be reproduced, and if not, should the changelog carry it as a fact?
10. **Path list vs commits.** The pointer's path list omits `CHANGELOG.md` and
    `tools/test_reviewscan.py`, which the fix commits change. Does the leg's own reading of
    "paths and bound" treat that as a defect?
11. **The widening paragraph.** "A line whose words contradict a shared one does not bind, and
    is itself a finding": who detects the contradiction, and does any tool? If none, is the
    sentence a promise no check keeps (V1)? (The script itself is `160/2190`'s.)
12. **Is the re-check owed under the section's classes?** § *When a finding is fixed before use*
    owes a re-check only for a MAJOR fixed as an issue or one of the five risk kinds. The
    `160/1930` and `160/2080` items record the principal's answer to the recommendation, not a
    classed decision. Say whether `MB1` and `BV1` were classed, and as what. If they were never
    classed, the verdict should say this pass ran on the board's queuing alone.

---

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The reviewer's running log, appended verbatim by the orchestrator at the fold; the file it was
kept in, outside the repo, is deleted. No form-only fix was needed.

# Review log — atelier 160/1930 (pointer 160/2130), cold re-check, prefix FQ

Reviewer model as seen: claude-fable-5-2 (Fable 5.2). Worktree: <WORKTREE>. Log: <REVIEW_LOG>.
Started 2026-12-27T21:06Z (date -u). HEAD 68fc70d4. uptime load 6.37 8.93 10.25 at start.

## Act 1 — checks in order

1. Brief read whole: docs/reviews/2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md
   (328 lines). Session log skipped (rule 2). Held sibling not sought.
2. Delta in tree: `git -C <WORKTREE> merge-base --is-ancestor <c> HEAD` for 6cae78d1, 39c5dde3,
   e74a8b8a, f8f1da65 -> exit 0 each. HEAD pinned 68fc70d4152614904251da9b37925c22e7c20ba3.
   Python 3.14.6.
3. docs/method/REVIEW.md read whole (1139 lines) for rule 1-4, the lenses, V1-V7, the lifecycle,
   and "When a finding is fixed before use".
4. Delta read body-free: `python3 <WORKTREE>/tools/coldsweep.py --root <WORKTREE> --commit <sha>
   --path ...` for 6cae78d1 (reviewscan.py, test_reviewscan.py), 39c5dde3 (REVIEW.md, README.md,
   CHANGELOG.md, pointerscan.py, test_pointerscan.py; three calls), f8f1da65 (REVIEW.md). Each
   exit 0, "message body not printed". No plain `git show` used.
5. Later commits on the delta paths (`git -C <WORKTREE> log --format='%h %ad %s' e74a8b8a..HEAD
   -- <file>`), subjects only: pointerscan.py + test: 929654d8, f6110509, 1462c502, 8d3faaac,
   3cc1bbc5. reviewscan.py: 929654d8, 7729d5f9, 80de5e3d, 91107404, b869be7c, d81e905e, 8f1b44a4,
   90074fc8. The brief listed three (it was written at 6aadf82c); the rest landed after it.
   Disclosure: commit SUBJECTS of ~75 later commits on tools/README.md and REVIEW.md were printed
   by the first, wider log call; subjects only, no body.
6. tools/pointerscan.py read at HEAD: lines 1-1100 and 1099-1748, 1840-2165 (whole file bar the
   specimen block 1748-1840). tools/reviewscan.py lines 120-180, 236-275, 366-460 at HEAD.
   reviewscan header code at HEAD is attributed by blame to 6cae78d1 (delta) plus d81e905e and
   90074fc8 (later: fence skip, wrapped/bare Board value, `_board_values` shared by both readers).
7. Re-run line 1 (run as `nice -n 10 python3 -m unittest discover -s <WORKTREE>/tools -t
   <WORKTREE>/tools -p 'test_pointerscan.py'`, then the same for test_reviewscan.py; one at a
   time; uptime load 7.51 before): test_pointerscan 181 tests OK in 70.9s exit 0;
   test_reviewscan 87 tests OK in 15.7s exit 0.
   Slip, disclosed: the first command line also held a no-op subshell `( cd <WORKTREE>/tools; true )`
   against the spawn prompt's no-`cd` rule. It changed no state; not repeated.
8. Re-run line 2: `nice -n 10 python3 <WORKTREE>/tools/pointerscan.py --selftest` -> "selftest: ok
   (0 failure(s))" exit 0.
9. Re-run line 3: `nice -n 10 python3 <WORKTREE>/tools/pointerscan.py --root <WORKTREE>` -> exit 0.
   27 findings (4 grammar, 0 cycle, 23 queue state, 0 bar). coverage: 1049 roadmap files opened,
   1333 items checked. "no recognised fixed bound" warnings: 3 -> 160/1770 (which also carries the
   citation-alone warning), 160/2250, and the 160 section README line 130. "names a moving bound":
   0. bar check: 0 new queued passes against HEAD.
10. Re-run line 4: `python3 <WORKTREE>/tools/checklist.py --root <WORKTREE> --brief <brief>
    --commit 6cae78d1 --commit 39c5dde3 --commit e74a8b8a --commit f8f1da65` -> exit 0; "7 shared,
    0 of 0 local, 4 sections from the brief". Worked through below (V1-V7, claims 1-9, A1-A7).
11. Scratch probes live under the session scratchpad (deleted at the end). All values synthetic
    (`a1cc5f2d`, `9b4a8f8f`, `tools/widget.py`), driven through `pointerscan.parse_items`,
    `delta_region`, `fixed_bound`, `moving_bound_findings`, `scan_text` imported from
    <WORKTREE>/tools at HEAD.
12. PROBE 1 (`probe1.py`), the tests' own BASE pointer with BOUND replaced. Result = SILENT
    (no finding) / general (the "no recognised fixed bound" warning):
    A. a start-only hash under a start word not on `_NOT_A_BOUND`'s list: SILENT kind=hash for
       "every commit on `main` after commit `a1cc5f2d`", "since commit `..`", "from commit `..`",
       "after the landing commit `..`", "after its base `..`", "starting at `..`", "newer than `..`",
       "later than `..`", "on top of `..`", "base `..`, on `main`", "`..` and later", "`..` and
       every commit after it", "`..` and its descendants", "descendants of `..`", "`a1cc5f2d^..`",
       "`a1cc5f2d^..upstream/main`", "`a1cc5f2d~1..`", "`..`+", "after (and not including) `..`",
       "after: `..`", "after the squash `..`", "since the last pass (`..`)". 22 of 25 SILENT.
       Warned: "starting from `..`", "after<NBSP>`..`", "after `..` (the merge of PR #12)".
    B. an event used as a START, or an event that recurs: SILENT kind=event for all 12, e.g.
       "every commit on `main` after the commit that closes `160/1880`", "every commit since the
       commit that lands this pointer", "from the commit that lands this pointer onwards",
       "every later commit that changes these paths", "any commit that changes `tools/widget.py`",
       "all commits that fix the widget, on `main`", "every future commit that makes a change here".
    C. a date or merge used as a START, or beside an open delta: SILENT kind=dated for all 9, e.g.
       "everything landed since 2026-10-03", "every commit merged after 2026-10-03", "every commit
       since merge `a1cc5f2d`", "after merge a1cc5f2d", "the merge of the `qr-widget` branch when
       it lands, expected 2026-12-30".
    D. a hex token that is no commit: SILENT kind=hash for 11 of 12: "queued by `9b4a8f8f`",
       "(transcript id `..`)", "(session id `..`)", a UUID, "sessions `1111aaaa` and `9b4a8f8f`",
       "issue 1234567", "worktree `wt-9b4a8f8f`", "branch `fix-9b4a8f8`", "`refs/heads/9b4a8f8f`",
       "build 20261214", "`#c0ffee1`". Warned: a hex inside a file name.
    E. the documented gap (MB2): SILENT, as documented.
    F. controls behave as the tests say (range and self-bound silent; "after `..`" warned).
    Criterion: tools/README.md and tools/pointerscan.py claim "a spelling it has never seen is
    warned, not passed" and "names no list of moving spellings"; brief A1, A3. -> FQ1, FQ4.
13. CENSUS 1 (`census1.py`, flags only, no body text printed): at HEAD 37 pointers, 29 queued and
    not landed. `fixed_bound` kind: event 24, hash 1, None 2 (160/1770, 160/2250: the two warned),
    NO-REGION 2 (160/2260, 160/2270: not read by the leg). No live pointer has a start word
    before its accepted event; the one accepted hash (160/1610) resolves to a commit object.
    Event verbs first matched: closes/close 12, lands 6, builds/build 5, adds 2, fix 1.
14. CENSUS 2 (`census2.py`, flags only): 160/2260 and 160/2270 are queued (`[ ]` + glyph), carry
    3 and 4 backticked paths, and the word "delta" nowhere; titles (file names) "full rerun at high
    publishscan" and "full rerun at high floorfleet ruled off". Their sibling 160/2250 ("full
    rerun at high ccfleet modelguard subject skills") has a delta region and is warned. Text of the
    three items is barred until act 2. -> FQ2 (live part to confirm at reconcile).
15. PROBE 2 (`probe2.py`):
    a. the same open-ended delta ("`tools/widget.py`: every commit on `main` after `a1cc5f2d`.")
       under 26 label spellings. WARNED under `*Delta, scoped to paths:*`, `**Delta:**`, `Delta:`,
       `Delta —`, `Delta -`, `*Delta*`, `Deltas:`, `*Deltas, by path:*`, `*delta:*`, `*DELTA:*`.
       SILENT kind=NO-REGION under plain `Delta, scoped to paths:`, `Delta (scoped to paths):`,
       `Delta for this pass:`, `_Delta:_`, `__Delta__:`, `The delta is`, an emphasised label longer
       than 60 characters, and every label that is not the word (`*Scope, by paths:*`, `*Paths:*`,
       `*Change:*`, `*Diff:*`, `*Subject:*`, `*What changed:*`).
    b. a paths-only delta followed by other text before the next EMPHASISED `Label:`. SILENT in
       10 of 13: "Tier: the review tier. Queued 2026-12-14 by the commit that lands this pointer."
       (event); "**Brief written 2026-11-27 UTC.** The fixes merged on 2026-11-26." (dated);
       "📝 Brief written 2026-11-29 by session abc (commit `9b4a8f8f`)." (hash); "**Why**: the first
       pass closed 2026-11-20 with a MAJOR." (dated); a sub-bullet "- Paused 2026-12-20 at act 1;
       the worktree is at `9b4a8f8f`." (hash). WARNED only where an emphasised label with the colon
       inside the emphasis (`*Intent record:*`, `**Why:**`, `*Tier:*`) stood between.
    c. a real range past an early stop: "the intent record's own file: `a..b`" WARNED (the words
       "intent record" end the clause): a false warning, the safe side.
    d. a bold title starting with the word ("**Delta re-check queued: ...**") is taken as the
       label; a note between it and the real `*Delta, scoped to paths:*` supplied an event: SILENT.
    Criterion: brief A2; README "from its `*Delta:*` label to the next labelled part". -> FQ2, FQ3.
16. HISTORY CENSUS (`hist.py`, `hist2.py`, `hist3.py`, `hist4.py`; counts only): every version of
    every roadmap file reachable from 39c5dde3 (`git log --raw --no-abbrev -z`, 4761 blob
    versions, 36479 item instances) -> 976 distinct item bodies that `is_pointer` accepts.
    With the scanner as of 39c5dde3 (`git archive 39c5dde3 tools` into scratch): 130 flagged by the
    bound leg, 846 silent. With the scanner at HEAD: 121 flagged. Variants tried (split board only
    792/84; without section READMEs 780/77; monolith only 184/46; 160 section only 743/60): none
    gives the changelog's 917 texts / 113 flagged. NOT REPRODUCED; the method is not in the delta.
    Open (not landed) texts by accepted kind at 39c5dde3: event 447, dated 200, hash 90, range 4;
    None 130 (warned); NO-REGION 43 (not read).
    Event verbs matched anywhere in any delta region of the 976: closes 212, lands 105, close 92,
    landed 31, adds 30, applies 20, builds 16, land 9, brings 5, records 4, queued 4, moves 3,
    extends 3, add 3, build 2. Stems on `_VERB` never matched in any pointer body in that history:
    introduce, write/wrote, complete, finish, change, fix, merge, make/made (8 of 18 stems).
    Flag-derived suspects among accepted open texts, for reading at reconcile: hash with a start
    word within 45 chars before it: 2; event after a start word: 0; dated with a start word: 0.
    Criterion: changelog claim 8; the comment at `fixed_bound` "each measured on the board's own
    pointers". -> FQ5 (measurement), FQ1 (verb list).
    Note: 39c5dde3 touches no board file (`git show --stat --format='%h %s'`); the brief says it
    does. e74a8b8a is board files only, as the brief says.
17. CENSUS 3 (`census3.py`, flags only): 332 files under docs/reviews; 89 carry a header Board value,
    all of the `path .md` shape (none by board ref, none `none`), 243 carry none (older files);
    6 under withdrawn/. No two board items share a file name, and none is a substring of another.
    Of the 29 queued, not-landed pointers: 26 `briefed_by`=file (each links exactly one review file
    whose Board value names it, no verdict heading, Status reads queued; each also carries a mark),
    3 None (160/2250, 2260, 2270: no link, no mark, and no review file names them). The forward
    reading and the reverse join agree on 29 of 29. Not raised: A4 holds on the live board.
18. CENSUS 4 (`census4.py`): `board_values_of(text[:16384])`, `board_values_of(text)` and
    `board_values(_iter_file_lines(path))` agree on 332 of 332 files; `header_warnings` agrees with
    them on all; of the 89 files in the header check's scope none lacks a Board value; no header
    line that looks like a Board field goes unread. Not raised: A5 holds at HEAD.
    Disclosure: this script printed three 50-character fragments of header-block prose (one from
    this brief, two from other review files) while listing unread Board-like lines; none concerns
    this delta. At HEAD `header_warnings` and `board_values` both read through `_board_values`
    (later commits d81e905e, 90074fc8); at 6cae78d1 they shared `_header_block` and `BOARD_LINE`.
19. PROBE 3 (`probe3.py`, `briefed_by` and `open_unbriefed` with a dict-backed reader):
    file route, read as briefed when it should not be: a queued pointer linking an EARLIER pass's
    file on the same item (verdict heading, Status accepted); a WITHDRAWN pass's file; a Board
    line naming `1020-open.md` or `300-x/020-open.md` for item `020-open.md` (the join is
    `Path(rel).name in value`). Read as unbriefed when a brief exists: the pointer does not link
    it; names it as a code-span path; links it from the repo root or one level short; the Board
    line names the item by ref; the Board line sits past line 60 or under the first `##`.
    mark route: read as briefed: "no  brief written" (two spaces), "No *brief* written", "not yet a
    brief written", "without a brief written", a sibling's "brief written", "the first pass's
    brief [here](..)", "Not briefed 2026-12-20", "To be briefed 2026-12-30", "Brief written ..;
    withdrawn ..", "Brief: [draft](..)". Read as unbriefed: "The brief has been written", "Brief
    landed 2026-12-01", "BRIEFED, not run", "Brief — written 2026-12-01". Controls correct.
    Criterion: brief A4; the docstring "the queue finds a brief by its files, never by words on
    the board". -> FQ6.
20. REPLAY (`replay.py`, `replay2.py`): the bar gate's second-pointer check replayed in process
    over the 302 non-merge commits in 27254070..39c5dde3^ that touch the board (27254070 is the
    first commit carrying the words "opens a second pass", by `git log -S`), plane = the commit's
    tree, base = its first parent. 24 commits add 26 new queued passes. Scanner as of 6cae78d1^:
    17 second-pass flags. Scanner as of 39c5dde3: 5. The 5 kept (new -> sibling): 160/1900 ->
    1540, 1910 -> 1520, 1920 -> 1570, 1930 -> 1460, 1950 -> 1680; at each of those commits no
    review file's Board value named the sibling. The 12 dropped each named a sibling that, at that
    commit, linked a review file whose Board value named it and that had no verdict heading.
    Changelog says 131 commits, 15 -> 5, 10 dropped. The 5 and both "true" statements re-derive;
    the 131 and the 15 do not (302 commits and 17 here; commit sets tried by `rev-list --count`:
    446 all, 333 board, 142 touching the 160 section). -> FQ5; not raised for the substance.
21. JOIN HISTORY (`joinhist.py`): 509 first-parent commits 27254070..HEAD touching docs/reviews or
    the board; 18063 queued-pointer states. A brief file existed (Board names the item, no verdict
    heading, not withdrawn) while `briefed_by` returned None: 0 states. `briefed_by`=file only
    through a file already carrying a verdict heading: 7 items (160/1460 for 64 commits; 1540,
    1590, 1620, 1760, 2090, 2190 for 1-6), to read at reconcile (a pass running or landed keeps
    its brief, so these may all be true). Not raised: the worst direction (briefed read as
    unbriefed) has no recorded instance.
22. MUTATION (`mutate.py`): <WORKTREE>/tools copied to scratch; one edit to the copy's
    pointerscan.py per run; `nice -n 10 python3 -m unittest discover -s <scratch>/mut/tools -t
    <scratch>/mut/tools -p test_pointerscan.py` plus `--selftest`. One process at a time; load
    9-31 during the runs. M0 control: OK (skipped=1 in the copy).
    KILLED (a test reds): M1 `_NOT_A_BOUND` loses "between" (1 failure); M6 hash loop ignores
    `_NOT_A_BOUND` (22 failures, selftest red); M6b hash loop ignores `_LOWER_END_AFTER` (16,
    selftest red); M8b no clause stop at all (1); M9 no Board join (1 error); M11 `_BRIEF_MARKS`
    loses the no/not lookbehinds (errors in test_the_opposite_words_are_not_marks).
    SURVIVED (all 181 tests and the selftest stay green):
    M2 `_NOT_A_BOUND` loses "past|beyond|following";
    M3 `_VERB` loses introduce, write/wrote, complete, finish, extend, bring/brought, move, change,
       fix, merge, make/made (11 stems at once);
    M4 `_DATED_BOUND` loses "merged|closed|applied";
    M5 `_LOWER_END_AFTER` loses "onwards|forwards";
    M7 `delta_region` without `_DELTA_STOP`; M8 `delta_region` without the `_INTENT_LABEL` stop
       (each stop alone satisfies the one test; neither is pinned for itself);
    M10 `briefed_by` joins on the full path only (the basename leg is untested);
    M12 `_BRIEF_MARKS` loses the bare "brief [" alternative; M12b loses "review: brief [" (each
       covers the other's one test).
    Criterion: brief A6. -> FQ7.
23. PROBE 4 (`probe4.py`, a scratch tree with a symlink): `_link_paths` refuses a lexical climb out
    of the repo, an absolute path, a URL, a non-`.md` target, and a path through a symlinked
    directory outside `reviews/`. A symlink AT `docs/reviews/b.md` pointing outside the repo is
    followed by the working-tree reader (`_read_worktree` -> `read_text`), and its Board value is
    honoured (`briefed_by`=file). Nothing of the file is printed; the outcome is one bit. The
    `--staged` plane reads blobs and cannot follow it. `briefed_by` reads the whole linked file
    and then slices `[:BRIEF_HEAD_BYTES]`, so the cap does not bound the read. -> FQ9.
24. PROBE 5 (`probe5.py`): claim 6 holds where an emphasised label exists (a title's "the delta of
    `x`" no longer supplies paths). `delta_paths` still runs to the `Intent record` label or the
    END of the item, so a path named in a later labelled part ("*Why it is separate:* the open pass
    on `tools/b.py` is briefed") is read as a delta path, while `delta_region` stops at the next
    emphasised label: one clause, two ends. With plain labels a title's "(delta: `tools/old.py`)"
    is still taken as the label. -> FQ4.
25. Claim 9 (`f8f1da65`, the *One list, assembled* paragraph): re-run line 4 printed the shared
    lines, "None declared", and four sections of the brief as one list. Synthetic probe in
    scratch (`.atelier-floor.json` with one `checklist` line whose words loosen V2): the list
    prints it under "These add to the shared lines or tighten them. One whose words loosen a
    shared line does not bind: run the shared line as written, and report the local one."; a line
    named `V2` -> "takes a shared line's number", exit 2, no list. The paragraph's sentences match
    the tool. Not raised. Its last sentence cites "the record" (a session file): barred until act 2.
26. Mirror sweep (V3): the brief's coldsweep line (70 hits, exit 0) and a second coldsweep for
    "upper bound|symbolic ref|moving bound|paths and bound|..HEAD|up to and including the
    commit|unbriefed|no brief yet|is briefed|Delta, scoped|pins its delta" with the brief's three
    `--also-exclude`s. Surfaces read: docs/method/CONCURRENCY.md 1210-1234 (the orchestrator's
    pointer: "by path and by the item the work closes", agrees with the event form);
    docs/roadmap/README.md 60-100 (board legend: refs only, no word on the bound);
    docs/build/templates/docs/roadmap/README.md 28-40 (no word on the delta); skills/review/plan.md
    55-75 ("a `⏳` that names no delta (a wait on something other than a review)", the source of
    the no-delta-line decision); skills/review/brief.md (one mention of the item: the `Board:`
    header line, item 6; nothing tells the writer to link the brief from the item);
    skills/fleet/brief-prompt.md step 4 ("Point the item at the brief (its review line: brief
    written, path, waiting on approval)"). "paths and bound" occurs once in REVIEW.md, at line 777
    (§ One open pass per subject), not in rule 4, which README 2134 and pointerscan.py 730 cite.
27. FQ prefix: `grep -rlE '\bFQ[0-9]+\b' docs tools skills instruments CHANGELOG.md` names one
    file, this brief. Free. (A names-only grep over barred directories; no content printed.)
28. Specimens: pointerscan.py 1756-1838. Four recorded specimens (`_SPEC_INSTANCE_3_CLEAN`, "the
    corpus's own model of a compliant pointer"; `_SPEC_PASS_TYPE`; `_SPEC_FURTHER_PASS`;
    `_SPEC_UNMARKED`) and eleven older tests had "the commit that closes `999/001`" added by
    39c5dde3 so they stay silent under the new leg. -> FQ8.
29. MUTATION, third batch (same harness): KILLED: M13 `_open_siblings` ignores the reader (3
    failures); M17 `_DATED_BOUND` loses "landed with this pointer" (2, selftest red); M18 the dated
    form dropped (4, selftest red); M19 `_EVENT_BOUND` accepts any verb (1:
    test_a_citation_is_not_a_bound). SURVIVED: M14 `_delta_label` without `_DELTA_PLAIN` (a plain
    `Delta:` no longer read by the leg); M15 `delta_paths` back on the first bare use of the word
    (claim 6 undone; the one `delta_paths` test, line 1731, is 27254070's and does not cover it);
    M16 `_DATED_BOUND` without its "merge <hex>" alternative. Totals for pointerscan.py: 22
    edits, 10 killed, 12 survived.
    reviewscan.py (`mutate_rs.py`, test_reviewscan.py after each): R1 no 60-line limit: killed;
    R2 no stop at the first `##`: killed (2); R4 no fence skip: killed; R3 only the first `Board:`
    line counts: SURVIVED (test_reviewscan and test_pointerscan both green). -> FQ7.
30. TIMING (`redos.py`, `nice -n 10`, synthetic text, perf_counter): `_DELTA_PLAIN.search` on
    "delta" + N spaces + "x": N=2000 0.043 s, 8000 0.618 s, 32000 9.892 s. `scan_text` on one item
    "- <glyph> **Review queued.** delta" + N spaces + "x": 0.047 s, 0.754 s, 12.646 s.
    `_DATED_BOUND.search` on "landed" + N spaces + "thix": 0.020 s, 0.314 s, 5.386 s, and 92.668 s
    at N=128000. Quadratic (x4 in N, about x16 in time). Linear to N=128000 (<= 0.12 s):
    `_DELTA_EM`, `_DELTA_STOP`, `_EVENT_BOUND` (four shapes), `_DATED_BOUND` on repeated "landed"
    with no date, `_BRIEF_MARKS` (three shapes), `_LINK` (two shapes, pre-delta), `fixed_bound`'s
    hash loop on repeated start-only hashes, `delta_region`, `moving_bound_findings`.
    Catalogue: OWASP "Regular expression Denial of Service - ReDoS" (community.owasp.org, fetched
    2026-12-27 by WebFetch, no project detail sent): an evil regex is grouping with repetition
    holding repetition or overlapping alternation. None of the delta's patterns has that shape;
    the two slow ones are adjacent optional white-space quantifiers (`\s*[..]*\s*` at 733;
    `\s+(?:with|in|by)?\s*` at 762). -> FQ9.
31. Fix-day flags (`atfix_flags.py`): scanner at 39c5dde3 over the tree at 39c5dde3: 41 pointers,
    33 queued and not landed, 6 bound-leg flags: 160/1760, 160/1770, 160/1780, 160/2090 (queued)
    and the 160 README lines 98 and 130. Matches the changelog's "four ... and two"; its "30
    queued" is 33 by my filter. At HEAD 160/1770 and README 130 still stand.
32. Edited specimens: `git diff 39c5dde3^ 39c5dde3 -- tools/test_pointerscan.py | grep -c
    '^+.*999/001'` = 16 (older tests' pointer texts); the same on pointerscan.py = 4 specimens
    (plus one selftest probe line). Comment lines 1741 and 1764-1765 unchanged. -> FQ8.
33. skills/review/brief.md: `grep -n -i "board|roadmap|queue pointer|review line|status"` -> the
    only instruction about the board item is item 6 (the `Board:` and `Status:` header lines,
    147-148). No step links the brief from the item. -> FQ6.
34. Read-only checks on the brief after writing act 1: `reviewscan --root <WORKTREE>` clean, exit
    0 (331 files); `datescan` on the brief clean, exit 0 (980 lines); `wrapscan` reads nothing
    there (docs/reviews is in its ignore file).

## Candidate findings at the end of act 1, with the criterion that decides each

- FQ1 MAJOR. Evidence: item 12 A-C, 13, 16 (verbs), 22 (M2-M5). Criterion: the delta's own
  claim (README 2124-2126, pointerscan.py 699-700, REVIEW.md 241-242) and brief A1/A3; V1.
- FQ2 MINOR. Evidence: item 12 D. Criterion: brief A3.
- FQ3 MINOR. Evidence: items 14, 15a, 16 (43 open texts unread), 29 (M14). Criterion: brief A2;
  README 2134-2136; V1 (coverage line).
- FQ4 MINOR. Evidence: items 15b, 15d, 24, 22 (M7, M8). Criterion: brief A2; README 2125.
- FQ5 MINOR. Evidence: items 16, 20, 31. Criterion: V1, V2; changelog claim 8.
- FQ6 MINOR. Evidence: items 17, 19, 21, 33, 22 (M10). Criterion: brief A4; docstring 1519-1520.
- FQ7 MINOR. Evidence: items 22, 29. Criterion: brief A6.
- FQ8 LOW. Evidence: items 26 (the "paths and bound" citation), 28, 32, 16. Criterion: V1, V5.
- FQ9 LOW. Evidence: items 23, 30. Criterion: lens 4; V6.
Not raised, with evidence: A5 (item 18); A4 on the record (items 17, 21); claim 9 (item 25); the
substance of the replay claim (item 20); the 4 + 2 count (item 31); V3 mirrors (item 26).

## Act 1 saved

Act 1 written into the brief below a `---` divider, Status line updated, 2026-12-27T22:01Z (date -u).
Verdict so far: Not ready to use (FQ1). Tally 1 MAJOR, 6 MINOR, 2 LOW. Waiting for the
orchestrator's commit and release message. No barred item, prior verdict, session log, commit
message body or sibling opened to this point.

## Act 2 — reconcile

35. Release message received from the orchestrator (quoted in the verdict's provenance): act 1
    committed and landed on main as afed45eb; the held sibling released at <HELD_COPY>; the
    barred items opened from here on. Order followed: the barred items first, then the sibling
    (the brief's Process step 3).
36. `git log --format='%h %s' -3` -> afed45eb "reviews: act 1 of the 160/2130 cold pass, before the
    held sibling opens" is HEAD; `git status --short` empty. Act 1 is committed as written.
37. Read whole: 160/2130 (34 lines), 160/1930 (99), 160/2080 (116). First passes' tallies: 160/1930
    PASS-WITH-FINDINGS, 1 MAJOR (MB1), 7 MINOR, 2 NOTE; 160/2080 PASS-WITH-FINDINGS, 1 MAJOR (BV1)
    of 27, 35 merged rows. Both items record the principal's answer of 2026-12-14 (accepting the
    recommendation, "not a ruling") and name no class for either MAJOR. 160/1930 holds the fix
    note's figures: 917 texts, 113 flagged ("73 on the split board, 40 in the one-file era"), four
    false flags fixed while iterating; and the bar statement for the MB1 fix ("every child's
    authors take a quiet `pointerscan` as proof that a review's scope is fixed"). 160/2080 holds
    "866 non-landed pointer states", 131 commits, 15 -> 5.
38. Read whole: docs/reviews/2026-11-29-1930-pointer-bound-no-symbolic-ref-cold.md (1097 lines).
    MB1's counsel: recognise "a hash range, a list of hashes, or a commit named by what it does to
    the board" and warn otherwise. MB7: 16 behaviour-changing mutations survive. MB9: a landed
    stamp skips the leg. MB5, MB6, MB10 untouched by this delta.
39. docs/reviews/2026-12-13-0557-review-bar-and-fix-before-use-second-full-cold.md (2675 lines):
    read lines 1-1918 (brief, acts 1 and 2, the 35-row merged list, the folded sibling) and, of
    the review log, 2043-2102, 2161-2169, 2339-2346. NOT READ: the other 680 lines of that log.
    BV1's counsel: "Reading the fact is safer than reading a phrase: the drain's own queue finds a
    brief by its files, never by words on the board ... Keep the phrase as a fallback." BV14
    (minor, security; merged row 26): `_LINK`, `_PLACEHOLDER` and `_labelled` quadratic; a symlink
    followed on the working-tree plane; counsel: a timing test. BV16: 15 of 34 mutations survive.
    BV6: issue and risk are hard to apply to findings on text.
40. Commit bodies read (`git log -1 --format=%B`): 6cae78d1, 39c5dde3, e74a8b8a, f8f1da65. 39c5dde3:
    "Test fixtures that used a delta with no bound as a quiet baseline now carry a lawful one";
    "On the 917 pointer texts ... the new flags 113, each read as true"; no method given.
41. Read whole: 320/420 (74 lines; the hand-up; "the bound had grown four commits past the
    landing") and 200/060 (36). Read whole: docs/sessions/2026-12-14-1011-queue-run-accepted-fixes-
    and-findings-sorted.md (78 lines; one table row on the two fixes, no census method).
    docs/sessions/2026-07-22-1036-invariant-candidates.md lines 150-162, 258-274: "both layers"
    (259) and "One verification pass" (265-270): the widening paragraph's last sentence holds.
42. Read whole: the held sibling at <HELD_COPY> (75 lines): the brief-writer's re-run results and
    12 seeded questions.
43. `act2_a.py`: 160/1760, 160/1780, 160/2090 at HEAD: each `[ ]` with the decision flag, not a
    pointer by `is_pointer`, landed stamp "PASS RAN 2026-12-27 / 2026-12-20 / 2026-12-20". They left
    the warned list because their passes ran. README line 98: `_LANDED` now matches "CYCLE CLOSED"
    (8d3faaac). README line 130 still warned.
44. `act2_b.py`: the delta clause of each of the 29 queued pointers printed and read. 24 by event
    and 1 by hash, each a closed set as written. 160/2180's widening note: "in the commits that
    build `210/020`" (210/020: "Built 2026-12-14 and off"; later commits citing it are board and
    review records). 160/2250's region is ": the earlier verdicts and their fixes are context for
    the brief, not the subject." taken from the sentence "at the commit the brief pins, not a
    delta: ..." (`_DELTA_PLAIN` on "delta:"). 160/2260 and 160/2270: no word "delta"; each a full
    cold re-run queued on the principal's pick of 2026-12-20, "Needs a brief". -> FQ3 confirmed live.
45. `act2_c.py` (history, scanner as at 39c5dde3): the 73 accepted open texts with a start word and
    no end phrase are 22 items. Read each context: closed forms ("from `x` to `y`", "from `x` to
    the merge that landed it on `main` on <date>", prose "from PR #96") except 160/1130.
    160/1130's clause, in history from 7d25cfbc (2026-11-09) until its pass ran 2026-11-16: "the
    file at HEAD on `main`, not the redraft commit alone: the ADR was reworked to one central file
    after the redraft (`c687e446` then `7c2beaea`, both 2026-11-09; `160/650`). Read the current
    file." Re-driven through the HEAD scanner in a synthetic shell: kind=hash, findings [], named
    refs []. A moving scope by its own words, read as bounded. -> FQ1 (an instance from the board's
    history), FQ2, FQ5.
46. `act2_d.py` (seed 20261227): 14 accepted items each by date, hash and event (of 53, 17 and 127
    item files), and 14 flagged items of 26: every accepted one names a landing, a commit or an
    event as its bound; every flagged one is a worktree or branch landing, a citation, a paths-only
    delta or a prose line. "All read as true" holds on this sample for the flagged side.
47. `act2_f.py`, the sibling's exact cases. Q1/Q2: "the commits that fix `MB1` and `BV1`", "the
    commits that apply the rulings", "the commits that change `x.py`" -> SILENT event. Q3:
    "authored by `4817868d`", "the orchestrator `5c06674e`", "PR head `abc1234`", "base `abc1234`,
    and later commits", "commit `abc1234` and everything after it" -> SILENT hash; "from
    `a1cc5f2d` through to the tip" -> WARNED. Q5: "**every** commit up to and including `<sha>`"
    SILENT hash (right); "after `<sha>` **note:** up to and including `<sha>`" WARNED (a false
    warning); a bound continued on a sub-bullet SILENT hash (right). Q8: "Briefed 2026-11-29 by a
    writer, for the first pass, which ran and was withdrawn." -> mark; "Brief written? no." ->
    mark; "The brief is not yet written.", "Brief: to be written.", "brief not yet written" -> None.
    `ls docs/reviews`: `drafts/` (1 file) and `withdrawn/` exist.
48. `act2_g.py`: the seven items from item 21. 160/1460's linked file is a brief whose title holds
    the word "verdict" (Status "BRIEF ONLY"); the other six linked files carried "Verdict - act 1"
    with the item claimed or its glyph still on (passes mid-run). All rightly briefed.
49. `brief_links` and `open_unbriefed` on a body ending in "](a" x n (the shape BV14 timed), under
    `nice -n 10`, uptime load 313 at the time: n=1000 (3,113 chars) 2.2 s; n=2000 (6,113) 9.0 s;
    n=4000 (12,113) 38.0 s and 35.8 s. Quadratic; inflated by load (BV14: 2.1 s at n=2000).
    `brief_links` runs `_LINK` over the whole body of every queued pointer in `_open_siblings`;
    `intent_links` ran it over the intent-record region of new pointers. -> FQ9 sharpened.
50. Act 2 appended to the brief below a second `---`; Status line updated. `git diff` on the brief:
    266 insertions, 4 deletions, the deletions being the old Status line only (act 1 text is
    untouched). `reviewscan --root <WORKTREE>` clean; `datescan` on the brief clean.
    Final: Not ready to use (FQ1). 1 MAJOR, 6 MINOR, 2 LOW, unchanged; no finding formed at
    reconcile; FQ1, FQ3, FQ5, FQ9 sharpened; FQ7 and FQ9 tied to MB7/BV16 and BV14. Classes: FQ1
    issue, silent; FQ2-FQ4 issue, silent; FQ5 issue (record); FQ6 issue by constructed case only;
    FQ7 issue (test gap); FQ8 issue (text); FQ9 issue, security. MAJOR count: MB1 and BV1 in, FQ1
    out (2 -> 1 over the pointer; 1 -> 1 on the bound leg; 1 -> 0 on the briefed check).
51. Scratch clean-up: NOT DONE. Two shell calls that would have removed the reviewer's scratch
    files were refused by the harness's permission rule (the first a recursive remove over the
    scratchpad, the second a loop of `rm -f` over the reviewer's own named files). Not worked
    round. A listing showed two files in the scratchpad the reviewer did not create (`c1.log`,
    `c2.log`), so the scratchpad is shared with the orchestrator's session and the first call was
    rightly refused. The reviewer's files are left for the orchestrator: act1_*.md, act2.md,
    act2_*.py, act2_b.out, atfix_flags.py, census1-4.py, hist*.py, hist_*.pkl, suspects.pkl,
    joinhist.py, mutate.py, mutate_rs.py, mut3.out, probe1-5.py, ps.out, ps.err, redos.py,
    replay.py, replay2.py, replay_*.json, rewrap.py, spawn_raw.txt, spawn_quoted.txt, sweep1.out,
    sweep2.out, and the directories at_fix/, at_pre/, mut/, ck/, sym/. Contents: synthetic probes,
    copies of this public repo's tools and board text; no secret, no live capture.
    Refused tool calls, both acts: those two. One WebFetch returned a redirect and was repeated
    at the new host. No commit was made by the reviewer.
52. Act 2 saved 2026-12-27 UTC (`date -u` at 22:13Z when drafted). `git status --short`: only the
    brief is modified.
