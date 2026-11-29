# Cold review — the repo template scaffolds the per-item board (`160/1690`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1690-rule-4-cold-pass-queued-template-scaffolds-the-store-board.md`

**Pass type:** doctrine and template cold pass, per `docs/method/REVIEW.md` rule 4. The repo
template, the create skill and `REPO-STANDARD.md` stamp the board's form and its legend into
every new or standardised repo: doctrine by function (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Finding prefix:** `TS` (the queue pointer's pick).
**Size of this pass:** small to medium. One commit: three new template files (the board's
legend, a starter section and a starter item, about 66 lines), a rewritten template index and
session-log template, about 50 lines of standard, skill, README and changelog text, and 87
lines of tests.

**Why it earns a review.** Every repo created or standardised from here starts on what this
template ships and is told what its board means by the child-facing legend. The worst failures:
**a new repo born red or born wrong** (a scaffold that fails `board --check` or the floor until
someone hand-edits it, or a legend that tells the child something the full legend contradicts,
so every adopter learns a wrong rule); **the standardise path overwriting an existing board**
or leaving a one-file board in place while reporting the repo standard; and **a committed index
that goes stale against the starter files with every test still green**, so the first commit
in a new repo fails for a reason nobody can see.

## Spawn provenance

- **Author of the work under review:** a worker of session `19378351` (Opus 5.5,
  principal-opened orchestrated run, 2026-11-20 UTC), per the intent record; `19378351` also
  found and filed the defect. The run queued this pass and does not take it or brief it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, which the principal's review drain started on 2026-11-29; the session handed it
  the item numbers and the method and commits what it wrote. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `8a554ca5` and its workers (whoever writes
  a brief does not run it); `19378351`, its workers and everything it started or instructed.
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
  launch brief; `CLAUDE.md`; `docs/method/REVIEW.md` lines 25–315; the review skill's
  `brief.md`; the brief parts of two earlier briefs for house form; the queue pointer `160/1690`
  whole; the intent record `010/240` whole, **including its DONE note (the author's account of
  what was built, what the tests prove and what was left out)**; the intent records `010/210`
  and `010/250` whole, for an earlier brief; the delta read body-free through `coldsweep
  --commit`; the template's index, `docs/sessions/README.md` and the moved create skill at HEAD;
  commit subjects. It did not open any verdict or the delta commit's message body. Its harness
  also loaded user-level and repo instruction files, which hold private context this brief does
  not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

No record the brief-writer read carries a ruling of the principal's on this template change.
Judge it against:

- The board-store ADR's ruling (the per-item store, 2026-08-15; `docs/decisions/` and
  `docs/method/RECORD.md` § *The roadmap*) and atelier's full legend in
  `docs/roadmap/README.md`, which the child-facing legend must not contradict.
- The index shape the principal picked on 2026-11-20 (an answer, not a ruling in his words),
  verbatim: *"Summary + open only (Recommended)"*, as `tools/board.py` writes it.
- `docs/build/REPO-STANDARD.md` (the new-repo and standardise processes, and the
  stub-don't-fabricate rule) and the create skill's own steps, which the scaffolded repo must
  pass without a hand edit.
- `docs/PERSONAL-DATA.md` and the repo-craft purpose rule: a template copied into any repo,
  public or private, carries no estate's names and no author's facts.

## What the work is

- **`8fcc5ee7`** — `templates: scaffold the per-item board, not the one-file one`.

Delta paths: `docs/build/templates/docs/ROADMAP.md`, `docs/build/templates/docs/roadmap/` (the
legend `README.md`, the starter section `010-now-and-next/README.md` and its starter item),
`docs/build/templates/docs/SESSIONS.md`, `docs/build/templates/docs/ARCHITECTURE.md`,
`docs/build/templates/README.md`, `docs/build/README.md`, `docs/build/REPO-STANDARD.md` (the
`roadmap/` bullet and both processes), `skills/create-repo/SKILL.md` (step 4 and the standardise
section), `tools/test_templates.py` (`TemplateBoardTest`), `CHANGELOG.md` (the entry dated
2026-11-20, *the repo template scaffolds the per-item board*).

First confirm your tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 8fcc5ee7 HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit 8fcc5ee7 --path docs/build --path skills \
  --path tools/test_templates.py --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: the commit also edits the board index and three board items
(`010/240`, `010/260`, this pass's pointer), barred until phase 2. The template's
`docs/roadmap/` is not the board store (`coldsweep` shows it under `--path docs/build`); read it
freely.

**The delta has moved since it landed; judge it at your HEAD.** At `78bf586e`, the HEAD this
brief was written at, `git log --oneline 8fcc5ee7..HEAD -- docs/build/templates skills
docs/build/REPO-STANDARD.md docs/build/README.md tools/test_templates.py` lists nine commits.
Two matter most:

- `b68cf410` retired the one-file session index: the template's `docs/SESSIONS.md` is gone and
  `docs/build/templates/docs/sessions/README.md` stands in its place, and `TemplateBoardTest`
  now asserts the old file's absence. That commit is the subject of pass `160/1680`, not this
  one: judge only whether this delta's template claims still hold beside it.
- `0c67dc0f` moved the create skill: `skills/create-repo/SKILL.md` is now
  `skills/repo/create.md` (`git log --follow -- skills/repo/create.md`). Read the delta's text
  there at HEAD.

Every other later commit is out of scope except where it changes, undoes or contradicts a line
this delta wrote. Attribute every line you judge (`git blame`) and say in your scope line which
later commits you met.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. The template ships the store form, "one starter section and its index, so a new repo is born
   in conformance"; the shipped `docs/ROADMAP.md` is "the index shipped in the template is the
   one `--rebuild` writes for the template's own tree, so a repo scaffolded from it starts
   green".
2. "The template system is a plain file copy, so a generated file travels" (intent record;
   tested as `shutil.copytree` of `docs/` minus `decisions` and `reviews`).
3. The scaffolder "replace[s] the starter item and section title … then **regenerate[s] the
   index — never hand-edit[s] it**"; "a hand-typed one fails the floor's `board` check"; in a
   child "the rebuild command it writes is the portable `ATELIER_TOOLS` form, never your
   absolute path".
4. The child-facing legend states the tri-state, `⏳`, `🎯`, the claim fragment, the index's
   summary shape, numbering, and "There is no archive file to move it to"; the full legend,
   the review-pointer rules and the claim protocol are atelier's.
5. Standardise: a repo with no `docs/roadmap/` gets the store form from the template; a one-file
   board "is **not rewritten here**, and its items are not re-typed", it goes to the store
   conversion (the health sweep's healthy item 6); a frozen archive goes to
   `tools/archivecut.py`; "An existing board's items are never overwritten by the template."
6. "No template names `ROADMAP-DONE.md` as a place to move work."
7. `TemplateBoardTest` pins it: scaffold passes `--check`, shipped index equals a fresh
   rebuild, a hand-edited index fails (the control), the legend names the rebuild command, no
   template names the archive file.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
live behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the session-log retirement (`b68cf410`, pass `160/1680`), except as it bears on
this delta's template claims at HEAD; converting the children already adopted from the old
template (`010/230`'s sweep); the generator itself (pass `160/1670`).

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself first. Is shipping a
   *committed generated file* in a template the right design, against generating it at
   scaffold time? Does "a plain file copy" hold for every route a repo is scaffolded or
   standardised by (the create skill, the health sweep, a by-hand adopter)? Is a starter item
   the scaffolder must replace better than an empty section?
2. **Correctness & quality.** Scaffold a scratch repo by the create skill's own steps at HEAD,
   as an adopter would (fresh `git init`, the floor and hook the skill installs), and run
   `board --check` and the floor with no hand edit; then replace the starter item and title as
   the step says, rebuild, and run them again. Drive the standardise path against a scratch
   repo that already has a board (store form, and one-file form) and see what is touched.
   Re-drive each test's claim by mutating a scratch copy of the template.
3. **Completeness / harvest.** Every sentence of the child-facing legend against atelier's full
   legend and `RECORD.md` (V3, V5); every place that says what the template ships
   (`docs/build/README.md`, the templates README, `REPO-STANDARD.md`, the skill, the changelog;
   V4); every template file that still describes the old board; whether the create skill's
   two commands (`$SRC/tools/board.py` at scaffold time, the `ATELIER_TOOLS` form in the child)
   are both right.
4. **Security & privacy**, mandatory: at design altitude, what a template copied into every
   repo, public or private, carries (author identity, estate names, paths, a command that
   resolves through `git config` to an executable path a repo can set); at code altitude the
   rebuild command's shell expansion (`${ATELIER_TOOLS:-$(git config hooks.atelierTools)}` run
   from a repo whose config a contributor controls), checked against an open catalogue (OWASP
   ASVS V5 and V14, configuration and injection). Aim `/security-review` at
   `tools/test_templates.py` only from a clean tree, as *House rules* says; weigh a clean pass
   over markdown as nothing, and most of this delta is markdown.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at HEAD
`78bf586e`, from the worktree root (the test line from `tools/`), under `nice`, with Python
3.14.6 on `PATH`; its results are in the held sibling. Read exit codes explicitly. Check
`uptime` first; run one heavy process at a time.

```
cd tools && nice -n 10 python3 -m unittest test_templates.TemplateBoardTest; cd ..
cd tools && nice -n 10 python3 -m unittest test_templates; cd ..
nice -n 10 python3 tools/board.py --check --root docs/build/templates; echo "exit=$?"
```

The live claim "a repo scaffolded from the template, by the skill's own steps, passes the board
check and the floor with no hand edit" is not proved by any line above (the test copies `docs/`
only, into a directory that is not a git repository): drive it yourself in a scratch directory,
as *Correctness* says. The brief-writer did not run it.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why. No push,
  no write to GitHub, no write to any child, no new repo created anywhere but your scratchpad.
- **Never print a secret** or any personal data. Scaffolds and probes live under your
  scratchpad, deleted when you finish; a scaffold uses a fictional identity, never the profile.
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
  is PUBLIC: quote no secret, email address, private repo name or path.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/`, the delta commit's message body, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer included), and
these intent records beyond their first line, since `010/240` carries the author's account and
`010/260` is the follow-up it filed:

- `docs/roadmap/010-board-store-migration-per-item-files-mik/240-the-repo-template-still-scaffolds-the-old-board.md`
- `docs/roadmap/010-board-store-migration-per-item-files-mik/260-recordmd-still-names-roadmapdone-as-the-archive.md`

The held sibling, `atelier--2026-11-29-1932-template-scaffolds-store-board-cold.deferred.md`, is
kept outside the tree by the orchestrator and released to you once your findings are committed.
The delta's own template text, skill text, standard, test docstrings and changelog carry the
author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/240-the-repo-template-still-scaffolds-the-old-board.md \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/260-recordmd-still-names-roadmapdone-as-the-archive.md \
  "010-now-and-next|store form|TemplateBoardTest|ATELIER_TOOLS"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor
   and the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered `TS1`, `TS2`, …, each with its evidence and a counselled fix, below a
   divider in this file. Commit them. That commit is the point after which deferred material
   may be read.
3. Phase 2: open the intent records, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed
   at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **PASS**, **PASS-WITH-FINDINGS** or **FAIL**, and record your method beside the
   findings: what you examined, in what order, for which check, each with its exact command or
   file and line and its result, and what you left out and why (`REVIEW.md` § *The lifecycle*).
   The findings are the principal's to decide (rule 3).
