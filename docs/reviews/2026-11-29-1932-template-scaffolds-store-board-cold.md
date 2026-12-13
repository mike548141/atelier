# Cold review — the repo template scaffolds the per-item board (`160/1690`)

**Status: ACT 1 WRITTEN 2026-12-13 UTC — phase-1 findings below the divider; provisional
FAIL (1 MAJOR, 2 MINOR, 4 LOW); act 2 (the reconcile) has not run.**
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

---

# Verdict — act 1 (phase 1, written before any deferred reading)

**Provisional verdict: FAIL** — 1 MAJOR, 2 MINOR, 4 LOW. Written 2026-12-13 UTC.

The new-repo half of the delta passed every probe: a repo scaffolded by the skill's own steps
is green on the board check and on both floor planes with no hand edit, commits through the
hooks, and the tests pin the mechanical claims. The verdict rests on TS1 alone: the standardise
text can be followed, as written, into replacing a one-file board with the starter index, and
nothing mechanical stands in the way. The findings are the principal's to decide (rule 3);
nothing was applied.

## Provenance (V7)

- **Reviewer:** a fresh session started for this pass alone, running as model id
  `claude-fable-5-2` (Fable, the principal-named review tier, checked at selection).
- **Spawned by** headless orchestrator session `a55c596c-7d59-41e5-a2ef-3b6f9223a727`
  (Opus 5.5), itself started by drain session `88e24f68-e97d-4145-82fa-e8ed10d5d730` (Opus 5.5).
  Both are rule-4 off-tier orchestrators: they hold the context partition, form no finding and
  write no severity. The drain session wrote no brief and no delta.
- **Barred-set choice (the orchestrator's, as told to me):** the brief bars `8a554ca5` and its
  workers (the brief-writer) and `19378351`, its workers and everything it started or
  instructed (the author). Neither orchestrator is either, and I was not started or instructed
  by a barred session. I cannot check that from inside the pass; it is the orchestrator's
  statement.
- **Authority:** the principal's drain order of 2026-12-13, as quoted in the spawn prompt
  below. Board claim: commit `026ed7b2`.
- **Contact:** none from any author or brief-writer session. The only instruction I received
  is the spawn prompt.
- **Review worktree:** `<WORKTREE>`, HEAD `026ed7b2`, read-only to me except this file.
  Review log: `<REVIEW_LOG>`.
- **Partition:** the deferred sibling was not in the tree and I did not look for it. I opened
  no path the brief bars. I read atelier's `docs/roadmap/README.md` (the full legend, which the
  acceptance test names; a board-store file, not barred) and one hunk of it through
  `coldsweep --commit 149966bd --path docs/roadmap/README.md`. Titles of board items appeared
  in two outputs (the file-name list of the brief's sweep, and two summary-table rows of
  atelier's index in a scratch diff); I opened none of those items.
- **Scope pin:** the delta `8fcc5ee7`, judged at HEAD `026ed7b2`. Later commits met, by blame
  on the lines judged: `b68cf410` (session-log retirement; `create.md` 280–283,
  `REPO-STANDARD.md` 167), `10b32435` and `0c67dc0f` (the skill's move and path renames).
  The template's board files are byte-for-byte as the delta left them.

**The spawn prompt, verbatim, absolute paths replaced by `<WORKTREE>` and `<REVIEW_LOG>`:**

> You are the cold REVIEWER for one rule-4 review pass in the atelier repo: board item
> `atelier:160/1690` (the repo template scaffolds the per-item board).
>
> WHO AND WHERE
> - Worktree (your review tree; read-only to you except the brief file): `<WORKTREE>`. Use
>   absolute paths and `git -C "<WORKTREE>"` everywhere; never `cd` in a persistent way (a
>   subshell `( cd "<path>/tools" && ... )` for the brief's test lines is fine). Double-quote
>   every path in every shell command.
> - Brief: `<WORKTREE>/docs/reviews/2026-11-29-1932-template-scaffolds-store-board-cold.md`.
>   Read it in full first and follow it: its acceptance test, scope, four lenses, V1–V7,
>   re-run obligation, house rules, deferred-reading bars and process. Read
>   `docs/method/REVIEW.md` for the verdict shape and rules. Skip the session-log step of the
>   repo's read order (`docs/sessions/` is barred until act 2).
>
> PROVENANCE (state it in your verdict)
> - You run on Fable, the principal-named review tier, checked at selection. State in the
>   verdict the exact model id you run as.
> - You were spawned by headless orchestrator session a55c596c-7d59-41e5-a2ef-3b6f9223a727
>   (Opus 5.5), itself started by drain session 88e24f68-e97d-4145-82fa-e8ed10d5d730
>   (Opus 5.5). Both are rule-4 off-tier orchestrators: they hold the context partition, form
>   no finding and write no severity. Drain session 88e24f68 wrote no brief and no delta. The
>   orchestrator's barred-set choice: the brief bars `8a554ca5` and its workers (the
>   brief-writer) and `19378351`, its workers and everything it started or instructed (the
>   author); neither the orchestrator nor the drain session is either, and you were not
>   started or instructed by any barred session.
> - You run under the principal's drain order of 2026-12-13, verbatim: "If we have a working
>   and safe path to use API and/or batch API, there are any reviews that are suitable without
>   reducing the integrity or quality of reviews. You can do those reviews using Batch and API
>   from now for at least 100 dollars of API credit". The board claim is commit `026ed7b2` on
>   main.
>
> THE PARTITION
> - The brief's deferred sibling was removed from the tree on purpose and is held elsewhere.
>   Do not look for it in git history, other checkouts, scratchpads, tmp or `~/.claude`. It is
>   released to you by message only after your act 1 is committed by the orchestrator.
>   Everything else the brief bars until phase 2 stays unread until then.
>
> WHAT YOU MAY WRITE
> - Only two files: (1) the brief file above; (2) your review log at `<REVIEW_LOG>`.
> - In the brief: act 1 below a `---` divider; update the Status line (never "fold-in owed").
>   Keep the file's own column width (prose wrapped at ≤ 100 columns), absolute ISO 8601 dates
>   only from `date -u`, NZ English. Verbatim source text that trips a date gate takes a
>   `datescan:allow` marker. Before finishing each act, run the repo's own gates on the brief
>   from the worktree, e.g. `/usr/bin/python3 "<WORKTREE>/tools/datescan.py" --help` to find
>   the form, plus wrapscan/spellscan/linkscan if present in `tools/`, and fix your own text.
> - Scratch scaffolds and probes go under a scratch directory you create (e.g. `mktemp -d`),
>   with a fictional identity, deleted when you finish. Leave no captures in scratch.
>
> WHAT YOU MUST NOT DO
> - No commit, no push, no write to GitHub, no write to any other repo or child, no new repo
>   anywhere but your scratch directory. No GUI apps. Use `/usr/bin/python3` where a plain
>   interpreter is needed (macOS has no `timeout`); never run an installed tool by bare name
>   from PATH — use `python3 tools/<x>.py` from the worktree. Never print a secret or personal
>   data.
> - LIVE SYSTEMS: read-only reads of live systems are allowed as the review needs them (the
>   principal, 2026-11-09, verbatim: "reads of live systems is fine as needed, Reviews that
>   need writes should be de-priortised"). A read means nothing on the target changes; if a
>   verb's effect is unsure, treat it as a write. NO live writes of any kind; a check that
>   would need one is marked NOT RUN with the reason. Allowlist fields before printing,
>   because provider reads can carry credentials; never dump a user, key or certificate object
>   raw.
> - LOAD: several passes run at once on a 16 GB laptop; keep it from crashing. Check `uptime`
>   first. Run any test suite under `nice -n 10`, one suite at a time, single process (no
>   xdist, `-n auto` or parallel runners), foreground with a long timeout. Prefer the targeted
>   tests a finding needs over the whole suite, while still running the brief's re-run lines.
> - PUBLIC REPO: atelier is public. Refer to orchestrators by session id only. Never write a
>   session name, a private repo's name or path, an estate fact, an email address, or any path
>   under the user's home that names a private repo. Use path placeholders (e.g. `<worktree>`,
>   `<scratch>`) in the brief.
>
> REFUSED TOOL CALLS: if a tool call is refused by a hook or a settings deny rule, do not
> stop; rephrase the call or mark that check NOT RUN with the reason, and note every refusal
> in your review log (the tool, what it was for, what you did instead).
>
> REVIEW LOG (the principal, 2026-11-16: a review's work must be open and checkable once it is
> complete). Keep a running work log at `<REVIEW_LOG>`. Commands, files and evidence only. As
> you work, append: each step you took (the command run, or the file and line range read) and
> what it showed; each candidate finding with that evidence and the rule or requirement it
> breaks; each item you checked and found sound, with that evidence; what you left out and
> why. Enough detail that someone else could repeat the steps. It is the audit trail of the
> review and what you read first if you are interrupted; the verdict itself goes only in the
> brief. No secrets or live captures in it. The partition holds: act 1 entries are written
> before the sibling is released. It is private while the pass runs and is appended verbatim
> to the brief at the fold, so the same public-repo rules apply to its text.
>
> HOW TO FINISH
> - Act 1: write your phase-1 findings (`TS1`, `TS2`, …, each with evidence and a counselled
>   fix), your method, and a provisional verdict (PASS, PASS-WITH-FINDINGS or FAIL) with a
>   severity tally into the brief below the divider. End your reply with exactly: the verdict,
>   the tally, the brief path, then the line "ACT 1 SAVED". Then stop and wait; the
>   orchestrator commits act 1 and messages you the held sibling's path.
> - Act 2 (only after that message): read the intent records and then that one released file,
>   reconcile per the brief's Process step 3 (for each seeded question, whether your findings
>   already answer it; any new finding marked as formed at reconcile), finalise the verdict
>   and tally in the brief, and end your reply with "ACT 2 SAVED". The orchestrator folds the
>   sibling itself; do not paste it.

The prompt carries process only: paths, tools, the barred set, the shape of the deliverable
and the release timing. It asks nothing about the delta and points at no risk.

## My load-bearing assumptions, named first (lens 1)

Named before working the lenses, each then tested:

- **A1.** A board check that is green in a copy of `docs/` (what the test does) is green in a
  real scaffold: a git repository, with the skill's renames, the hooks and the whole floor.
  *Held* (probes A, G, H and both floor planes).
- **A2.** The rebuild command printed in the child is the same whichever copy of the tool
  builds the index, so the shipped index and a scaffolder's rebuild agree. *Held* (probe D;
  `rebuild_cmd`, `tools/board.py` 667–728, answers from the tree being written).
- **A3.** The scaffolder is standing in the new repo when it runs the step-4 commands.
  *Not guaranteed by the text* (TS5).
- **A4.** The two standardise cases, "no `docs/roadmap/`" and "a one-file board", are
  disjoint. *False* (TS1).
- **A5.** The place a one-file board is sent to tells its reader how to convert it.
  *False* (TS2).
- **A6.** A short child-facing legend stays true as atelier's full legend changes.
  *Already false once* (TS3).
- **A7.** `hooks.atelierTools` cannot be set by someone who only controls tracked content.
  *Held* (lens 4 below).

## Findings

Severity is mine; class (issue or risk) is offered for the decision, per `REVIEW.md` § *When a
finding is fixed before use*.

### TS1 — MAJOR — the two standardise cases overlap; the first replaces a one-file board

**Where.** `skills/repo/create.md` 275–279 and `docs/build/REPO-STANDARD.md` step 3 of
*Process — standardise an existing repo* (both `8fcc5ee7`).

**What.** The skill says: "If the repo has no `docs/roadmap/`, seed the store form from the
templates (as in step 4) rather than a one-file `ROADMAP.md`. If it has a **one-file board**
(a monolithic `ROADMAP.md` of entries), do not rewrite it or re-type its items". The standard
says the same in one sentence: "a repo with no `docs/roadmap/` gets the store form from the
template (its `README.md`, one starter section, then `board.py --rebuild`); a repo on the
retired one-file board … is **not rewritten here**". A repo on the one-file board has, by
definition, no `docs/roadmap/`. So the first case is literally true of exactly the repo the
second case protects, and "as in step 4" ends in `board.py --rebuild`, which writes
`docs/ROADMAP.md`: the one-file board itself.

**Evidence (constructed case, scratch).** A repo with a four-entry one-file `docs/ROADMAP.md`
and no `docs/roadmap/`:

1. `board.py --check` and `--rebuild`: "not in scope", exit 0, file untouched. Safe so far.
2. Seed `docs/roadmap/` from the template, leaving `ROADMAP.md` alone (the reading that tries
   to honour both sentences). `board.py --check` now exits 1, "stale", and the remedy it
   prints is the rebuild command. The hook plane blocks the commit the same way.
3. `board.py --rebuild`: exit 0, "rebuilt (24 lines)". `grep -c 'real item' docs/ROADMAP.md`
   went from 4 to 0. The check is then green, and so is everything else.

The tool has no guard: it overwrites an index that does not carry its own generated marker.
The sweep's adoption worker is pointed down the same path: `skills/fleet/adopt-prompt.md`
step 3 says "A repo with no board gets the empty store: `docs/roadmap/` with its `README.md`,
and the generated index (`board.py --rebuild`)", and says nothing of a one-file board.

**Why MAJOR.** It is the worst failure this brief names, the delta's own sentence ("An
existing board's items are never overwritten by the template") is the claim it breaks, the
result reads green, and a worker that commits and pushes it has removed a record store's
entries from the tree. `RECORD.md` § *The roadmap* says why recoverable bytes are the wrong
test for that. What limits it: the prohibition stands in the next sentence, so a careful
reader stops; the entries are in git history; `harvestscan` warns (never blocks) on a
shedding of 50 lines or more.

**Class.** Risk, of the silent kind: I showed the mechanism on a constructed repo, not a
session taking the wrong branch. No test covers the text (mutation m7: the standardise
sentence changed to "Overwrite an existing board", whole `test_templates` still OK).

**Counselled fix.** Make the cases disjoint in both homes: "no board at all (neither
`docs/roadmap/` nor a `docs/ROADMAP.md`)" for the seeding case, and say outright that on a
one-file board `board.py --rebuild` is never run and no `docs/roadmap/` is seeded until the
entries have been moved into item files. Say the same in the adoption prompt's step 3. The
mechanical net, a rebuild that refuses to overwrite an index lacking the generated marker
unless told to, belongs to the generator and its own pass (`160/1670`); I counsel it there.

### TS2 — MINOR — "the store conversion (healthy item 6)" reaches a target, not a conversion

**Where.** `skills/repo/create.md` 278–279, `REPO-STANDARD.md` 165–167 and standardise step 3,
and the changelog entry (all `8fcc5ee7`, path renamed by `10b32435`).

**What.** A one-file board "goes to the store conversion (`skills/fleet/sweep.md`, healthy
item 6)" and "its items are not re-typed". The rule reached (V5): item 6 of the sweep states
an end state, "board → per-item files plus the generated index, done items included", and
"Any other one-file list of entries → one file per entry with an index". It names a tool for
the frozen archive and for the session log (`archivecut.py`), and none for a live one-file
board. `ls tools` holds no converter for it, and `tools/README.md` 1432–1433 says only "split
the roadmap into a file per item". So the reader told "not here, not by re-typing" arrives at
a line that says what healthy looks like and must then split the board by hand, which is the
thing it was just told not to do, with TS1's rebuild waiting at the end of it.

**Class.** Risk (a cross-reference that passes a file-exists test and does not hold the rule).

**Counselled fix.** Either write the conversion down once (order of operations: item files
first, each entry moved verbatim with its state line, the old file's remaining prose kept in
a section README, the index rebuilt last, a count of entries before and after) and point both
homes at it, or build the converter beside `archivecut.py` and name it. Until one exists, the
text should say plainly that the conversion is a hand split and give that order.

### TS3 — MINOR — the child legend is an unstamped second home, already drifted

**Where.** `docs/build/templates/docs/roadmap/README.md` (`8fcc5ee7`), against
`docs/roadmap/README.md` (V3, V4).

**What.** The template legend restates atelier's legend in its own words, with no stamp
marker and no test on its meaning. `TemplateBoardTest` checks four tokens and the rebuild
command: mutation m5 deleted the target-glyph bullet and made the `[x]` line say "claimed by
a session", and all seven tests passed. Four days after the delta, atelier's legend gained
the parked status (`dae1786d`, `222aaf8c`, `3386186c`, all 2026-11-24): a line a session must
skip and not re-ask, written only on the principal's word. The template legend does not
carry it (`grep -rni parked docs/build/templates`: no board hit), so a child scaffolded today
is told what five marks mean and not the sixth. Nothing flagged the miss, and nothing would
flag the next.

Sentence by sentence, what the template legend does say agrees with the full legend and with
`RECORD.md` 412–443: the tri-state, the claim fragment, what `⏳` means and what takes it
off, the target glyph as an eye-flag, the index's shape, the flip in the item's own file, the
inline claim. I found no contradiction, only the omission above and the wording in TS7.

**Class.** Risk, of the kind that grows with use: each new repo takes the copy as it stands.

**Counselled fix.** Decide which it is. Either a stamped copy of a marked region of atelier's
legend (so `stampscan` reads it, as it reads the doctrine block), or a deliberately minimal
pointer that carries only what cannot be looked up at the moment of need, with the full
legend's glyph list pinned by a test that reds when atelier's legend gains a mark the
template lacks. And add the parked line now.

### TS4 — LOW — two shapes for "no board"; the starter placeholder passes everything

**What.** For the same case, a repo with no board, the delta's standard and skill say "the
store form from the template (its `README.md`, one starter section…)", while the sweep's
item 6 and the adoption prompt's step 3 (same day, `bd9f6a9b`) say "the empty store
(`docs/roadmap/` with its `README.md`, and the generated index)". The adoption prompt cites
both: step 2 sends its worker to the skill's standardise process, step 3 states the empty
store. Both shapes pass the check (probes: an empty store rebuilds to a totals-only table,
exit 0; a section with no item shows as ✅).

The starter section's cost is its placeholder. The scaffold commits green with nothing
replaced (probe A): the index then lists one open item titled `<the first real task>`, which
any count of open work reads as real. Step 5's placeholder grep does not list it, or `<name>`
in the legend's heading (probe L), so nothing asks the scaffolder to notice.

**Class.** Risk. **Counselled fix.** One shape, said once, for "no board": I would ship the
starter section for a new repo (a first task usually exists) and the empty store for a
standardised one (stub-don't-fabricate: an invented first item is a fabricated one). Add
`<the first real task>` to the step-5 grep.

### TS5 — LOW — the step-4 commands name no root

**Where.** `skills/repo/create.md` 133–135 (`8fcc5ee7`).

**What.** `python3 "$SRC/tools/board.py" --rebuild` and `--check` take the root from the
current directory's git toplevel. Probe K ran both from a different repo while the scaffold's
index was stale: each printed a ✓ and exit 0, for the other repo, in a line that names no
root; the scaffold was still stale, and the other repo's index had been rewritten. An agent
whose shell does not keep its working directory between calls is the ordinary case of this.
The skill's other commands assume the directory too, but those fail visibly; this one
confirms.

**Class.** Risk (silent, low odds). **Counselled fix.** `--root "$WS/<name>"` on both.

### TS6 — LOW — the standard's new-repo step 3 names a command that cannot resolve there

**Where.** `docs/build/REPO-STANDARD.md` *Process — a new repo* step 3 (`8fcc5ee7`).

**What.** "regenerate the board index (`board.py --rebuild`, command above)". The command
above is the `ATELIER_TOOLS` form. At step 3 of that process neither half of it is set: the
process never bakes `hooks.atelierTools` (the skill does, at its step 6, after its own
step 4), and nothing has exported the variable. Probe F: the command then runs
`python3 /board.py` and exits 2. Loud, and the skill itself uses `$SRC`, so only a by-hand
adopter following the standard meets it.

**Class.** Issue (shown), harmless. **Counselled fix.** Say "from the atelier checkout:
`python3 <atelier-path>/tools/board.py --rebuild --root .`" at that step, or move the
sentence after the hook is wired.

### TS7 — LOW — two wordings in the legend

- *"numbered coordination-free (the next free number in that folder…)"*. The next free
  number is a counter. `tools/board.py`'s `number_collisions` docstring calls it "THE ONE
  SURVIVING COUNTER" and says two sessions allocating from stale views collide in silence,
  which is why the check exists. Atelier's own legend makes no such claim. The parenthesis is
  right and the adjective contradicts it. Counsel: "take the next free number in that folder;
  two sessions can pick the same one, and the `board` check reports it".
- *The closing line* names "its `docs/roadmap/README.md` and `docs/method/RECORD.md`" as
  bare paths. In a child the first is this very file's own path, and the second does not
  exist: `pathscan` reports it (warn-only) in every scaffold, line 57. The template's other
  files spell atelier's files `<atelier-path>/docs/method/…`, which step 5 fills and greps.
  Counsel: the same spelling here.

**Class.** Risk, cosmetic.

## Found sound (non-findings, each with its evidence)

- **Claim 1, born in conformance.** Scratch scaffold by the skill's steps, nothing filled:
  `board.py --check` exit 0; `floor.py --plane hook` exit 0 and `--plane ci` exit 0, board ✅
  on both; the first commit passes the hooks (probe A).
- **Claim 2, a plain copy travels.** The shipped index equals a rebuild in the scaffold (the
  rebuild printed "already current"), and in a copy of `docs/` (test, and mutation m8).
- **Claim 3.** Replace, rebuild, check works three ways (probes B–D); a stale index fails the
  check and the hook blocks the commit (B, H); the index a child writes carries the portable
  command and no absolute path (D, I). Both of the skill's commands are right for their
  moment: `$SRC` at scaffold time, when no config is baked yet, and the portable form in what
  the child commits.
- **Claim 4**, apart from TS3 and TS7: every sentence checked against atelier's legend and
  `RECORD.md`; no contradiction. The legend omits the review tier on `⏳`; the template's
  `docs/reviews/README.md` 19–20 carries it, so I raise nothing.
- **Claim 6.** No template names the archive file (test; mutation m2 reds).
- **Claim 7.** Each mechanical test reds on its mutation (m1–m4, m8) and the control is real.
  The tests run in CI (`.github/workflows/ci.yml` 108). What they do not pin is text (m5, m7),
  raised in TS1 and TS3.
- **Lens 1, a committed generated file in a template.** Sound as built: the skill rebuilds at
  scaffold time anyway, the shipped copy serves a by-hand copy, and the equality test reds
  the moment the generator's output moves. One route no test sees, noted and not raised: a
  bundled-mode scaffold builds its index with the plugin's `board.py`, while the child's CI
  floor runs atelier's current one, so a format change between the two would make a newborn
  repo's first CI run red. That is the generator's and the floating floor's subject
  (`160/1670`), and it would be loud.
- **Mirror sites (V3, V4).** `docs/build/README.md` 27, and under `docs/build/templates/`
  the README (13 and 26), the architecture stub (21) and `CLAUDE.md` (142), and the
  changelog entry: each agrees with what ships. The index spells the command `rebuild` and
  the legend `--rebuild`; both run (probes C, E) and `tools/board.py` 708–717 records why
  the index keeps the bare word.
- **Beside `b68cf410`.** The delta's board claims hold at HEAD with the session folder in
  place; the scaffold's floor is green with `docs/sessions/README.md` and no index file.
- **V1.** No claim in the delta's text is stronger than what I could reproduce, except the
  two in TS1 and TS2. **V2.** Every recorded proof re-run (below). **V5.** One dangling rule,
  TS2. **V7.** Stated above.

## Lens 4 — security and privacy

- **Design altitude.** The three new template files carry no name, address, host, path or
  account: read whole. "The principal" and "atelier" are role and product names. The index a
  child commits names no machine path (probe I); the tools path lives in `.git/config`, which
  git does not transport.
- **The rebuild command's expansion.** `"${ATELIER_TOOLS:-$(git config hooks.atelierTools)}"`
  is quoted, so a path with a space holds (probe J) and nothing in the value is re-parsed by
  the shell. The value comes from the environment or from git config (local, global, system),
  none of which a contributor can set through tracked content or a pull request. It is the
  same resolution, and the same trust, as the hook that already runs on every commit
  (`.githooks/pre-commit`, TRUST NOTE). With both unset it runs `/board.py`, a path only root
  can plant, and fails loudly (probe F). Against OWASP ASVS V5 (command injection) and V14
  (configuration) I find no new surface; the catalogue is cited from knowledge, not fetched.
  The one new thing is that a doc tells sessions to run a command, and the doc itself is
  tracked: the index's copy is generated and checked, the legend's copy is plain text a
  contributor could edit. That is the ordinary doc-tampering class, not a new one.
- **Code altitude.** `tools/test_templates.py`, `TemplateBoardTest`: `subprocess.run` with an
  argv list and `sys.executable`, no shell; `tempfile.mkdtemp` with `addCleanup`; reads only
  the template tree. Nothing to raise.
- **`/security-review`: discharged, not run.** It reads the session's pending diff, and this
  is a landed delta that is mostly markdown; the code-altitude read above was done by hand.

## Method

Order of work, 2026-12-13 UTC; the review log holds every command and result.

1. `uptime` (load about 16); brief read whole; `REVIEW.md` read whole; session-log step skipped.
2. `git merge-base --is-ancestor 8fcc5ee7 HEAD` exit 0; HEAD pinned `026ed7b2`; tree clean.
3. Delta read body-free with the brief's `coldsweep --commit` line (12 files).
4. Re-run lines, from where the brief says, niced, Python 3.14: `TemplateBoardTest` Ran 7 OK;
   `test_templates` Ran 58 OK; `board.py --check --root docs/build/templates` exit 0. Also
   `TemplateBoardTest` under the system Python 3.9: Ran 7 OK.
5. Read at HEAD: the template board files, the skill whole, the standard's file-set bullet and
   both processes, atelier's legend, `RECORD.md` § *The roadmap*, `board.py`'s `rebuild_cmd`,
   `run_check`, `main` and `number_collisions`, the pre-commit hook, the sweep's item 6 and
   the adoption prompt. Blame on every line judged.
6. Scratch scaffold by the skill's steps, fictional identity; probes A–L.
7. Standardise probes: one-file board; store seeded beside it; empty store; empty section.
8. Mutations m0–m8 on a scratch clone.
9. Mirror-site and legend sweeps; the brief's `coldsweep` line, reduced to file names.
10. Scratch deleted; gates run on this file.

**Left out, and why.** The doctrine block's drift check inside the scaffold (it fetches in
the source: a write, NOT RUN). Creating a remote, pushing, and CI at a pushed head (writes,
NOT RUN; the CI floor plane was run locally instead). Bundled, plugin-only mode (not driven:
no plugin install in scratch). The health sweep run end to end against a scratch child (it
launches sessions; its text was read instead). No child repo was opened. `/security-review`
as above.

**Outside this delta, for whoever commits.** At `026ed7b2` atelier's own
`python3 tools/board.py --check` exits 1: the index is stale by one in two summary rows. It
is not this delta's and I changed nothing; the hook will say so at the next commit.
