# Cold review — a pointer's upper bound is the commit that lands it, and `pointerscan` flags a symbolic one (`160/1930`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1930-rule-4-cold-pass-queued-pointer-bound-names-no-symbolic-ref.md`

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4: a sentence in
rule 4 that every author of a queued pointer obeys, and a grammar check every queued pointer
meets. Both are doctrine by function (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Finding prefix:** none set by the pointer; take one with no collision under `docs/reviews/`
or `docs/roadmap/` (`MB` was free when this brief was written) and say so in the verdict.
**Size of this pass:** small. Two commits: a 9-line rewording of rule 4, about 80 lines added to
`tools/pointerscan.py`, 92 lines of tests, 6 lines of README and 10 of changelog.

**Why it earns a review.** A queued pointer's delta is what a later, independent session
reviews; rule 4 exists so that session never reviews its own commits. The worst failure is **a
symbolic or otherwise moving bound the check calls clean**, so a taker reads a delta that has
grown past the landing, possibly over commits it wrote itself, with a green scanner behind it.
The second is the opposite: the new "lawful form" is itself ambiguous (which commit "lands" a
pointer that was later widened?), so the rule moves the drift from the ref to the sentence
while the check reads it as settled. The check is warn-only and its tests pin only the forms
the builder thought of; a pointer that wrongly passes reads the same as one that rightly does.

## Spawn provenance

- **Author of the work under review:** session `4c77ea94` (`atelier-73`, Opus 5.5),
  principal-opened by `/atelier:work run`, and the Sonnet worker it dispatched, which wrote the
  change (per the queue pointer). The finding it answers was handed up from a public child by
  a 2026-09-20 rule-4 pass; part (a) of it was applied by queue run `d0ca5d24` on 2026-11-09 and
  is not this delta. The authoring session queued this pass and neither briefs nor takes it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, which the principal's review drain started on 2026-11-29; the session handed it
  the item numbers and the method and commits what it wrote. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `8a554ca5` and its workers (whoever writes
  a brief does not run it); `4c77ea94`, its worker and everything it started or instructed.
- **Contact, disclosed (rule 4):** the worker's only instruction came from `8a554ca5`: its launch
  brief (item numbers, the method, the header shape, landing steps, where the held sibling goes)
  and one later message correcting how this provenance line names the writer. Neither carried
  any framing of the delta. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch brief; `CLAUDE.md`; `docs/method/REVIEW.md` lines 25–315 (which include the delta's
  rule-4 sentence); the review skill's `brief.md`; the brief parts of two earlier briefs for
  house form; the queue pointer `160/1930` whole; the intent record `320/420` whole, **including
  both DONE notes and the review-owed note (the author's account of what was built, the measured
  "flags 0 open pointers", and its own worst-failure statement)**; the delta read body-free
  through `coldsweep --commit`; a grep for symbolic bounds across `skills/`, `docs/method/`,
  `docs/build/` and `instruments/`; commit subjects. It did not open any verdict or a delta
  commit's message body. Its harness also loaded user-level and repo instruction files, which
  hold private context this brief does not carry. Everything evaluative it formed is in the
  held sibling.

## The acceptance test

No record the brief-writer read carries a ruling of the principal's on this change. Judge it
against:

- The defect the hand-up names (summarised, not quoted, to keep the author's framing out of the
  ask): a pointer written in the landing commit cannot name that commit's SHA, so it names a
  symbolic upper bound that moves after landing, and the grammar check called such a pointer
  current. Its proposed fix (b) is that the pointer spells the upper bound self-referentially,
  "mechanically resolvable", and the check reds a symbolic ref. Whether the delta's form is the
  one proposed, and whether the check is the strength proposed, are yours to test.
- `REVIEW.md` rule 4 as a whole: landing = queuing in the same commit; the several-commit
  series rule; the taker's pin of a moving bound (part (a), retained); the pointer as a ceiling
  (refs only, no evaluative account).
- `tools/README.md` § *pointerscan* and the scanner's own docstring: what each detector promises
  and its warn-only status. REVIEW.md V1: a check's green may not be stronger than what it
  examined.

## What the work is

The pointer names its delta as every commit on `main` after `3899e84a` up to and including the
commit that lands the pointer, on the paths `docs/method/REVIEW.md`, `tools/pointerscan.py`,
`tools/test_pointerscan.py`, `tools/README.md`, `CHANGELOG.md`. That commit is `880e68c1`. In
the range:

- **`865b430d`** — `pointerscan: flag a queued pointer whose delta's upper bound is a symbolic
  ref` (`REVIEW.md`, `tools/README.md`, `tools/pointerscan.py`, `tools/test_pointerscan.py`;
  it also edits the board index and the intent record).
- **`880e68c1`** — `board 320/420, 160/1930: review owed on the bound rule; changelog` (the
  `CHANGELOG.md` entry dated 2026-11-28; the rest is board).
- `639cee87` is in the range and touches only the board (a claim on another item): not delta.

First confirm your tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 880e68c1 HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit 865b430d --path docs/method/REVIEW.md \
  --path tools/README.md --path tools/pointerscan.py --path tools/test_pointerscan.py
python3 tools/coldsweep.py --root . --commit 880e68c1 --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: both commits edit board files (the intent record, this pointer,
the index) that are barred until phase 2.

**Later commits on the delta paths.** `git log --oneline 880e68c1..HEAD -- tools/pointerscan.py
tools/test_pointerscan.py docs/method/REVIEW.md` listed one, `8888bcc6` (line-marker review-by
dates in four scanners, `pointerscan` among them), at `78bf586e`, the HEAD this brief was written
at. It is out of scope except where it changes, undoes or contradicts a line this delta wrote
(the allow-marker path the delta's `test_a_scoped_marker_exempts_it` exercises is the obvious
place). Later commits on `tools/README.md` and `CHANGELOG.md` are out of scope on the same terms.
Attribute every line you judge (`git blame`) and say in your scope line which later commits you
met.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. Rule 4: "the author spells the upper bound self-referentially — 'up to and including the
   commit that lands this pointer' — and never as a symbolic ref (`..HEAD`, `..main`), which
   `pointerscan` flags." The taker's pin of a moving bound stays.
2. The check fires on an upper bound that is `..HEAD`, `...HEAD`, `..main`, `..origin/main`,
   `..origin/HEAD`, `..HEAD~N`, `..HEAD^`, and "up to / through / until <ref>" or "to HEAD" in
   words; "A hex SHA never matches (the ref names are literal), and the lookahead stops
   `..main.py` or `..HEAD/x` reading as one."
3. "Bare 'to main' is not matched (prose says 'merged to main'); 'to HEAD' is."
4. "A sentence that also writes the self-referential form … is the lawful spelling and is not
   flagged, so a pointer that explains the form beside the ref stays silent"; a ref in a later
   sentence is still flagged.
5. "A pointer whose pass has already returned a verdict is history, not a queued bound", and is
   not flagged; nor is a `[x]` item; a scoped allow-marker exempts it.
6. It is a leg of the `grammar` detector, so "the kinds other tools pin stay three"; it stays
   warn-only and the `--json` output stays machine-readable.
7. The changelog: "On atelier's tree it flags no open pointer"; "Adopter action. None."

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
live behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** part (a) of `320/420` (the taker's pin, landed 2026-11-09 by another run) except
as this delta rewords it; `pointerscan`'s other detectors and legs, except as the new leg shares
their parse (`_SENTENCE_END`, `_LANDED`, `strip_code`, the allow-marker path).

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself first. Is the
   self-referential sentence actually resolvable to one commit by a later taker, mechanically,
   in every case rule 4 allows (a pointer widened in a later commit, a several-commit series, a
   pointer moved between files, a squash)? Does any tool resolve it, or is "mechanically
   resolvable" left to the reader? Is a warn-only check the right strength for a rule whose
   breach defeats rule 4's spawn criterion?
2. **Correctness & quality.** Re-drive every claim above with synthetic pointers: other ref
   names a repo uses for its default branch, remote-tracking names, reflog and `@{u}` forms,
   tags, a ref wrapped across a line break, inside a markdown link, after a sentence break the
   splitter does not see, the self-referential form placed in the same sentence as a real
   symbolic bound. Find the false negatives and the false positives on ordinary prose.
3. **Completeness / harvest.** Every surface that teaches authors to write a pointer (skills,
   prompts, templates, the board legend) carries the new form and none still teaches `..HEAD`
   (V3); one home for the list of flagged forms (V4: docstring, README, `--help` text,
   changelog); the "flags 0 open pointers" measurement re-derived on your tree, open and
   closed pointers both; tests that stay green on a broken regex (mutate a scratch copy).
4. **Security & privacy**, mandatory: at design altitude, whether a moving bound the check
   misses lets a session review (and so launder) its own work, which is the independence
   rule 4 protects; at code altitude, the regexes' behaviour on hostile or very long pointer
   text (catastrophic backtracking, the class OWASP calls ReDoS), checked against an open
   catalogue. Aim `/security-review` at `tools/pointerscan.py` only from a clean tree, as
   *House rules* says; weigh a clean pass over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at HEAD
`78bf586e`, from the worktree root (the test line from `tools/`), under `nice`, with Python
3.14.6 on `PATH`; its results are in the held sibling. Read exit codes explicitly. Check
`uptime` first; run one heavy process at a time. The test module took nearly six minutes on a
loaded machine when the brief-writer ran it: give every line a long timeout.

```
cd tools && nice -n 10 python3 -m unittest test_pointerscan; cd ..
nice -n 10 python3 tools/pointerscan.py --selftest; echo "exit=$?"
nice -n 10 python3 tools/pointerscan.py; echo "exit=$?"
```

**The measurement** "on atelier's tree it flags no open pointer" is a claim as of 2026-11-28:
re-derive it at your HEAD from the third line's output (count the moving-bound findings), and
say how many pointers it read.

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
prior verdict in `docs/reviews/` (the 2026-09-20 pass that raised the hand-up among them), both
delta commits' message bodies, every item under `docs/roadmap/160-doctrine-review-owed/` beyond
its title (this pass's pointer included), and the intent record beyond its first line, since its
DONE and review-owed notes carry the author's account:

- `docs/roadmap/320-child-filed-findings-via-pointing-up/420-a-queued-review-pointer-may-name-a-moving-bound.md`

The held sibling, `atelier--2026-11-29-1930-pointer-bound-no-symbolic-ref-cold.deferred.md`, is
kept outside the tree by the orchestrator and released to you once your findings are committed.
The delta's own docstring, comments, README and changelog lines carry the author's account of
why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/420-a-queued-review-pointer-may-name-a-moving-bound.md \
  "\.\.HEAD|lands this pointer|moving bound|_SELF_BOUND"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor
   and the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered with your prefix, each with its evidence and a counselled fix, below a
   divider in this file. Commit them. That commit is the point after which deferred material
   may be read.
3. Phase 2: open the intent record, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed
   at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **PASS**, **PASS-WITH-FINDINGS** or **FAIL**, and record your method beside the
   findings: what you examined, in what order, for which check, each with its exact command or
   file and line and its result, and what you left out and why (`REVIEW.md` § *The lifecycle*).
   The findings are the principal's to decide (rule 3).
