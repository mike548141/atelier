# Cold review — the repo template scaffolds the per-item board (`160/1690`)

**Status: REVIEW RAN 2026-12-13 UTC — FAIL (1 MAJOR, 2 MINOR, 5 LOW), final after the
reconcile; the findings await the principal's decision (rule 3), nothing applied.**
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

The held sibling, `atelier--2026-11-29-1932-template-scaffolds-store-board-cold.deferred.md`, was
kept outside the tree by the orchestrator and released once the findings were committed; it is
now folded below the verdict ([the folded sibling](#deferred-sibling-folded-below-the-verdict-orchestrator-2026-12-13)).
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

# Verdict — act 2 (the reconcile)

**Final verdict: FAIL** — 1 MAJOR, 2 MINOR, 5 LOW. Written 2026-12-13 UTC, after act 1 was
committed (`df5eba57`). The provisional verdict stands. One finding was added at reconcile
(TS8, LOW) and one note was added to TS4; no act-1 finding changed severity or was withdrawn.

## Provenance of act 2

**The release message, verbatim, the held copy's path replaced by `<HELD_COPY>`:**

> Act 1 is committed and pushed: commit df5eba57 on main (the board index was also rebuilt in
> 8eda8e59; that was the staleness you flagged, caused by two drain claims rebasing together,
> not by this delta). Act 2 may now begin. You may now read the intent records the brief names
> (010/240 and 010/260), the brief's other phase-2 material, and this one released file, the
> held deferred sibling: `<HELD_COPY>` . Reconcile per the brief's Process step 3 (for each
> seeded question, whether your findings already answer it; any new finding marked as formed
> at reconcile), finalise the verdict, tally and Status line in the brief, keep appending to
> your review log, re-run the brief's gates on your own text, and end with "ACT 2 SAVED". Do
> not paste the sibling into the brief; the orchestrator folds it. Same rules as before: write
> only the brief and your log, no commit or push, public-repo wording.

It carries process only. Before reading anything deferred I confirmed the commit: the review
worktree's HEAD is `df5eba57`, tree clean. I then read, in this order: the intent records
`010/240` and `010/260` whole, then the released sibling whole. I did not open the session
log, the pointer `160/1690`, any prior verdict or the delta commit's message body: the
reconcile did not need them.

## The intent records

`010/240`'s DONE note describes the delta as the brief's claims do; it adds nothing my
findings rest on and withdraws nothing. Two things worth saying against it:

- Its "Owed" line asked for "the store form (… one starter section, and the index generated
  by `board.py`)", and that is what was built. The sweep's "empty store" for the same case
  (TS4) is therefore a second definition from the same day, not a misreading by the author.
- It predates the bar's three questions (2026-11-24), so it carries no `Worst failure:` line.
  The standardise path, where TS1 sits, is described in one sentence and listed among what
  was done, with no test named for it. That matches what mutation m7 showed.

`010/260` is the follow-up on `RECORD.md`'s wording; it rides on another pass and changes
nothing here.

## The seeded questions

1. **The test is not the claim.** Answered in act 1, in the delta's favour: a real scaffold
   (a git repository, the hooks, both floor planes, the first commit on the staged plane) is
   green with no hand edit (claim 1 under *Found sound*; probes A, G, H). One `pathscan`
   warning lands on the legend (TS7).
2. **The placeholders.** Partly answered: no scanner misbehaves (floor green as shipped), and
   TS4 says the placeholder passes everything unreplaced. The rendering point I had not
   written down: in the index, the link text `<the first real task>` is read by a markdown
   renderer as an unknown tag, so the one item an unfilled scaffold lists may show as an
   empty link. I did not render it (no renderer was run; reasoning from the markdown rule).
   **Added to TS4 at reconcile**; severity unchanged.
3. **The committed index goes stale silently?** Answered as a non-finding in act 1 (lens 1):
   the template is guarded by the equality test; a child whose index was built by an older
   generator is the generator's and the floating floor's subject (`160/1670`), and that
   failure is loud. Neither the legend nor the standard states it; I leave it there.
4. **The bare-word command.** Answered (mirror sites): two spellings, both run, and
   `tools/board.py` 708–717 records why the index keeps the bare word. Not raised.
5. **Who writes which command.** Answered (claim 3): the skill's parenthetical is accurate.
   The scaffolder types the `$SRC` form; the generator writes the portable form into the
   index (probe D).
6. **Standardise path, existing store.** Act 1 said only prose enforces it (m7, in TS1). The
   wholesale-copy case I had not driven, and drove now: **TS8, formed at reconcile**, below.
7. **Empty store against starter store.** Answered: TS4, and the empty store does pass the
   check.
8. **Legend drift.** Answered: TS3 compared every sentence. The two points the question
   names hold. The target glyph as "an eye-flag, never state" is atelier's own legend's
   wording, and the summary's column counts it without making it state. The claim fragment:
   a probe at reconcile put a claimed item through the generator, and the index line carried
   `(claimed 2026-12-13-0900, wt: my-branch)`, the shape the legend gives.
9. **The session-log template rewritten here and deleted a day later.** A non-goal, checked
   only for residue: `RECORD.md` at `8fcc5ee7` did describe the one-line index (its lines
   54–80), so the rewrite was true when written, and no template at HEAD still refers to that
   shape (`grep` over the templates: no hit).
10. **The session folder's README and its "two-digit counter" line.** Not mine: it is
    `b68cf410`'s text and pass `160/1680`'s subject. It is the class TS7's second bullet is in
    (the source repo's facts reaching a child), and I pass it to that pass without a finding.
11. **The re-pointed sweep path.** Answered: the pointer resolves (`skills/fleet/sweep.md`
    exists, no stale spelling left in either home), and TS2 says what it reaches.
12. **Security.** Answered (lens 4): the same resolution and the same trust as the hook. An
    `include.path` lives in a config file, which a clone does not carry, so it is the local
    user's own setting.

The sibling's re-run results match mine line for line (7 OK, 58 OK, exit 0).

## Finding formed at reconcile

### TS8 — LOW — the "never overwrite" sentence protects item files only

**Where.** `skills/repo/create.md` 283–284 ("Never overwrite an existing board's item files
with the template's starter ones") and the standard's "An existing board's items are never
overwritten by the template" (`8fcc5ee7`).

**What.** Prompted by seeded question 6. A scratch repo already on the store form (its own
legend `README.md`, a section `010-work`, one item), with the template's `docs/roadmap/`
copied over it wholesale: the item file survived, the board check went red on the duplicate
section number (loud), and the repo's own legend was replaced by the template's, heading
`<name>` and all, with nothing reporting it. The sentence names item files, so the legend,
the section READMEs and the index are outside what it forbids. The text does guard the
entrance (the store is seeded only where there is no `docs/roadmap/`), and the adoption
prompt adds "never overwrite the repo's own docs", so this needs a reader to copy where it
was told not to seed.

**Class.** Risk. **Counselled fix.** Widen the sentence to the whole store: "never copy the
template's `docs/roadmap/` or its index over an existing board; add only a file that is
missing".

## Final tally and what the verdict means

| Finding | Severity | Class offered | Formed |
| :-- | :-- | :-- | :-- |
| TS1 | MAJOR | risk, silent kind | act 1 |
| TS2 | MINOR | risk | act 1 |
| TS3 | MINOR | risk, grows with use | act 1 |
| TS4 | LOW | risk | act 1; rendering note at reconcile |
| TS5 | LOW | risk | act 1 |
| TS6 | LOW | issue, loud | act 1 |
| TS7 | LOW | risk, cosmetic | act 1 |
| TS8 | LOW | risk | reconcile |

The new-repo path is sound and can be trusted as built. The FAIL is the standardise text:
TS1, with TS2 and TS8 beside it, all three in the two paragraphs that say what to do with a
repo that already has a board. Until those are decided, the caution that follows from the
evidence is narrow: on a repo with a one-file board, no store is seeded and no rebuild is
run.

**Method, act 2.** Confirmed `df5eba57` at HEAD; read the two intent records and the
sibling; three scratch probes (wholesale copy over a store; a claimed item through the
generator; residue greps for questions 9 and 11); scratch deleted; gates re-run on this
file. Nothing else was opened.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-13)

The brief-writer's held sibling, kept outside the tree for the whole pass (never committed) and
released to the reviewer by message only after act 1 was committed in `df5eba57`. It is folded
here verbatim, unedited, by headless orchestrator session a55c596c-7d59-41e5-a2ef-3b6f9223a727
(Opus 5.5, off-tier; it formed no finding and wrote no severity), started by drain session
88e24f68-e97d-4145-82fa-e8ed10d5d730. Refused tool calls: the reviewer's log records none in
either act; the orchestrator met one, a harness block on a shell command that chained a bare
`sleep` before a status check, and waited on a background loop instead.

# Held sibling — `2026-11-29-1932-template-scaffolds-store-board-cold` (`160/1690`)

Written 2026-11-29 UTC by an Opus 5.5 subagent worker of headless brief-writer session 8a554ca5.
Open only after your phase-1 findings are committed. These are the brief-writer's own attack
angles and observations; they are a floor, never a fence, and carry no severity.

## Re-run results observed at `78bf586e` (2026-11-29 ~19:36 UTC)

- `cd tools && nice -n 10 python3 -m unittest test_templates.TemplateBoardTest` — Ran 7 tests, OK.
- `cd tools && nice -n 10 python3 -m unittest test_templates` — Ran 58 tests, OK.
- `python3 tools/board.py --check --root docs/build/templates` — "board index current", advisory 0,
  exit 0.
- `git merge-base --is-ancestor 8fcc5ee7 HEAD` — exit 0 (the pointer said "on its worktree branch";
  it is on `main` now).
- Not run: the scaffold-by-the-skill's-steps probe (fresh `git init`, hook, floor). No line proves it.

## Seeded questions

1. **The test is not the claim.** `TemplateBoardTest._scaffold` copies `docs/` only, minus
   `decisions` and `reviews`, into a temp directory that is not a git repository, and runs
   `board --check` on the worktree plane. A real scaffold is a git repo with the hook installed:
   does `board --check --staged` pass on the first commit (the index plane reads `git ls-files`)?
   Does the *floor* pass (wrapscan, linkscan, pathscan on the template's legend and index;
   `sizescan`; spellscan on `<name>` placeholders)? The pointer's own "test hardest" asks exactly
   this.
2. **The placeholders.** The starter item is `**<the first real task>**` and the legend is headed
   `# <name> roadmap — the board`. In a scaffold that has not yet replaced them, does any scanner
   (linkscan reading `[<the first real task>](…)`, a markdown renderer reading `<name>` as an HTML
   tag) misbehave? The index link text is `<the first real task>` — on GitHub that renders as an
   empty tag, so the link may be invisible.
3. **The committed index goes stale silently?** `test_shipped_index_equals_a_fresh_rebuild` guards
   the template's tree against the generator *at atelier's HEAD*. A child that copied the template
   last month and runs `board.py` from `main` today is guarded by nothing; is that the <!-- datescan:allow: verbatim text of the brief-writer's folded sibling; never edited -->
   `010/210`-style grace problem again, and is it stated?
4. **The preamble's bare-word command.** The template index preamble says `board.py rebuild` (bare
   word), the legend says `--rebuild`, the skill says `--rebuild`. Both work; V4 says one form.
5. **Two commands in the skill.** `python3 "$SRC/tools/board.py" --rebuild` at scaffold time, but the
   index it then writes carries the `ATELIER_TOOLS` form in its preamble because the generator
   writes that string, not because the scaffolder typed it. Is the skill's parenthetical ("in a
   child the rebuild command it writes is the portable `ATELIER_TOOLS` form") accurate about who
   writes what?
6. **Standardise path, existing store.** Claim 5 says "An existing board's items are never
   overwritten by the template." What enforces that — any code, or only prose in the skill and the
   standard? If a standardise run copies the templates tree wholesale (the create skill's copy
   step), a repo whose first section is also `010-…` and whose first item is `010-…` could collide
   on name. Drive it.
7. **Empty store vs starter store.** `skills/fleet/adopt-prompt.md` (healthy item 6, at HEAD) says
   "A repo with no board gets the empty store: `docs/roadmap/` with its `README.md`, and the
   generated index". The template ships one starter section and one starter item. Two definitions
   of what a new board is (V3/V5)? An "empty store" index: does `board --check` pass with no
   section at all?
8. **Legend drift.** The child-facing legend says `🎯` "is an eye-flag, never state: the bracket
   alone is the state". Atelier's full legend and `board.py`'s summary count `🎯` as a column
   ("Waiting"). Not a contradiction necessarily, but compare every sentence. Also: the child legend
   says the claim fragment is `(claimed <date>-<HHMM>, wt: <branch>)`; does `board.py` project
   exactly that shape (`1c74f0d4` changed claim projection after this delta)?
9. **The `SESSIONS.md` template rewritten here was deleted a day later** (`b68cf410`), and
   `TemplateBoardTest.test_session_log_template_is_the_index_and_detail_form` changed to assert its
   absence. Was the 8fcc5ee7 session-log rewrite ever true doctrine (RECORD.md at the time), and does
   anything still refer to the one-line-index shape it introduced?
10. **`docs/build/templates/docs/sessions/README.md` at HEAD** says "Some older names carry a
    two-digit counter where the time would be" — atelier's history, copied into a new child where
    it is false. Out of this delta (it is `b68cf410`'s) but a template-copies-author-facts class.
11. **REPO-STANDARD still names `skills/fleet-sweep`** (healthy item 6)? At HEAD the skill is
    `skills/fleet/sweep.md` after `0c67dc0f`; a grep of `REPO-STANDARD.md` and the create skill for
    `skills/fleet-sweep` returned nothing, so it was re-pointed — check the new pointer resolves.
12. **Security:** the rebuild command expands `$(git config hooks.atelierTools)` and executes
    `python3 <that>/board.py`. A cloned repo cannot ship `.git/config`, but an `include.path` or a
    contributor's local config can; is executing a config-named path in every child's doc the
    intended trust boundary, and is it the same one the hook already uses?

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

# Review log — atelier 160/1690 (cold pass, prefix TS)

Reviewer: claude-fable-5-2. Worktree `<worktree>`; HEAD `026ed7b2`. Times UTC.

## Act 1

- 2026-12-13T09:27Z `uptime`: load 15.75 13.97 16.05 (high; one process at a time, niced).
- Read the brief whole (271 lines). Read `docs/method/REVIEW.md` whole (1089 lines).
  Session-log step skipped.
- `git rev-parse HEAD` = `026ed7b2eee3…`; `git status --short` empty (clean).
- `git merge-base --is-ancestor 8fcc5ee7 HEAD` exit=0: delta is in the tree.
- `git log --oneline 8fcc5ee7..HEAD -- docs/build/templates skills docs/build/REPO-STANDARD.md
  docs/build/README.md tools/test_templates.py`: 53 commits now (brief said nine at `78bf586e`).
- `python3 tools/coldsweep.py --root . --commit 8fcc5ee7 --path docs/build --path skills --path
  tools/test_templates.py --path CHANGELOG.md`: 12 files, body not printed; 4 board-store files
  left out by default. Read the diff whole.
- Interpreters: `python3` on PATH is 3.14; `/usr/bin/python3` is 3.9.6.
- Read at HEAD: the template board files (`docs/build/templates/docs/ROADMAP.md`,
  `docs/roadmap/README.md`, `010-now-and-next/README.md`, the starter item), the template
  `docs/sessions/README.md`, template `CLAUDE.md` lines 1–80 and 128–200; `skills/repo/create.md`
  whole (287 lines); `docs/build/REPO-STANDARD.md` lines 60–110, 140–180, 268–349;
  `docs/roadmap/README.md` (atelier's legend, 94 lines; a board-store file, not barred, disclosed);
  `docs/method/RECORD.md` lines 412–500; `tools/board.py` lines 640–732, 745–783, 975–1076,
  1326–1453; `.githooks/pre-commit` lines 1–120; `skills/fleet/sweep.md` lines 28–60;
  `skills/fleet/adopt-prompt.md` lines 15–22; `tools/README.md` lines 1416–1436.
- Re-run lines (python3 = 3.14, niced, from where the brief says):
  `cd tools && python3 -m unittest test_templates.TemplateBoardTest` → Ran 7, OK, exit 0.
  `cd tools && python3 -m unittest test_templates` → Ran 58, OK, exit 0.
  `python3 tools/board.py --check --root docs/build/templates` → index current, exit 0.
  Also `/usr/bin/python3` (3.9.6) on `TemplateBoardTest` → Ran 7, OK.
- Brief's coldsweep with the three `--also-exclude` paths: run, output reduced to file names
  (34 files). Opened from it only delta files, `tools/board.py`, the sweep and adopt prompt.
- Blame: `skills/repo/create.md` 128–138 and 275–278, 284 are `8fcc5ee7`; 279 `10b32435` (path
  rename only); 280–283 `b68cf410`. `REPO-STANDARD.md` 157–165 and 318ff `8fcc5ee7`; 166
  `10b32435`; 167 `b68cf410`. Template board files unchanged since the delta
  (`git diff --stat 8fcc5ee7 HEAD -- <template roadmap + index>` empty).
- `git log -S'PARKED' -- docs/roadmap/README.md`: parked status entered atelier's legend
  2026-11-24 (`dae1786d`, `222aaf8c`, `3386186c`); `grep -rni 'parked' docs/build/templates`:
  no board hit. No `stamp:` marker in the template legend.

### Scratch scaffold (`<scratch>/ws/widget`, identity "Test Person", fictional address)

Steps of `skills/repo/create.md` *Process — a new repo*: `git init`, identity, templates copied
with the skill's renames (python type), three hooks copied, `core.hooksPath`,
`hooks.atelierTools` = `<worktree>/tools`. No placeholder filled.

- As shipped: `board.py --check` exit 0; `--rebuild` "already current".
- `git add -A`; `floor.py --plane hook` exit 0, board ✅; pathscan (warn-only) 10 findings, one on
  the delta: `docs/roadmap/README.md:57` names `docs/method/RECORD.md`, absent in a child.
- `floor.py --plane ci` exit 0, board ✅.
- A: `git commit` through the hooks, nothing filled: exit 0.
- B: starter item edited, no rebuild → `--check` exit 1 (stale).
- C: the legend's own command (`python3 "${ATELIER_TOOLS:-$(git config hooks.atelierTools)}"
  /board.py --rebuild`) → rebuilt, check exit 0.
- D: folder, item file and heading renamed → rebuild exit 0, check exit 0; index names the new
  section and item; banner is the portable form.
- E: the index's bare-word form (`board.py rebuild`) → exit 0.
- F: both halves unset → `can't open file '/board.py'`, exit 2 (loud).
- G/H: commit after rebuild exit 0; a commit that adds an item with no rebuild is BLOCKED by
  board (exit 1).
- I: `git grep` for absolute paths in tracked files: none.
- J: tools path containing a space, via `ATELIER_TOOLS`: rebuild exit 0 (quoting holds).
- K: the skill's step-4 commands (`python3 "$SRC/tools/board.py" --rebuild` / `--check`, no
  `--root`) run with cwd in a different repo (a scratch clone of atelier) while the scaffold's
  index was stale: both exit 0 with a ✓ that names no root; the scaffold itself still exit 1.
  (The clone's index was rewritten: atelier's own index is stale at `026ed7b2`, see below.)
- L: step 5's placeholder grep over the template board files: no hit (exit 1); `<name>` and
  `<the first real task>` are not in that grep's list.

### Standardise probes (`<scratch>/ws/legacy`, `<scratch>/ws/empty`)

- One-file `docs/ROADMAP.md` (4 entries), no `docs/roadmap/`: `--check` and `--rebuild` both
  "not in scope", exit 0, file untouched.
- Then the store form seeded from the template (`docs/roadmap/` only): `--check` exit 1, and
  the printed remedy is the rebuild command; `--rebuild` exit 0 "rebuilt (24 lines)";
  `grep -c 'real item' docs/ROADMAP.md` = 0 (was 4); `git diff --stat` 20 insertions, 7
  deletions. Check then green.
- Empty store (legend README only): rebuild exit 0, a table with only the totals row, check 0.
- Starter item deleted, section kept: rebuild exit 0, the section row marked ✅.

### Mutations (`<scratch>/clone` at `026ed7b2`, `TemplateBoardTest` after each, tree reset)

m0 baseline OK. m1 item title edited → 2 FAIL. m2 archive name added to a template → 1 FAIL.
m3 legend loses the rebuild command → 1 FAIL. m4 section heading changed → 2 FAIL. m5 legend
loses its target-glyph bullet and says `[x]` means claimed → OK (not caught). m7 skill step 4
loses its rebuild command and the standardise text says "Overwrite" → whole `test_templates`
OK (not caught). m8 one blank line appended to the template index → 2 FAIL.

### Outside the delta, noted

- `python3 tools/board.py --check` at `<worktree>` root, HEAD `026ed7b2`: exit 1, index stale
  (two summary rows off by one). Not this delta; reported to the orchestrator. Tree left clean.

### Candidate findings (evidence above)

- TS1 standardise predicates overlap; literal first branch + rebuild replaces a one-file board
  (legacy probe). Breaks the delta's own "is not rewritten here" and REPO-STANDARD claim 5.
- TS2 "store conversion (healthy item 6)" reaches an end state, no procedure, no tool (V5).
- TS3 child legend is an unstamped second home; parked status never reached it; m5 (V3, V4).
- TS4 "empty store" (sweep, adopt prompt) vs "one starter section" (standard, skill); starter
  placeholders pass floor and commit unreplaced (A, L).
- TS5 step-4 commands carry no `--root` (K).
- TS6 REPO-STANDARD new-repo step 3 "command above" cannot resolve at that step (F).
- TS7 legend wording: "coordination-free (the next free number)" against `board.py`
  `number_collisions` docstring; closing line's bare atelier paths (pathscan warn).

### Found sound

Claims 1, 2, 3, 6, 7 (probes A–J, m0–m4, m8, re-run lines); legend sentences on tri-state, ⏳,
🎯, claim fragment, index shape, flip-in-own-file, inline claim against atelier's legend lines
1–94 and RECORD 412–443; lens 4 (I, J, F; hook TRUST NOTE; test code uses argv lists,
`sys.executable`, `mkdtemp` + cleanup, no shell).

### Left out

- `/security-review`: not run; it reads the session's pending diff, not a landed delta.
- The block's drift check in a scaffold (`git fetch` in the source): a write, NOT RUN.
- Remote creation, push, CI at a pushed head: writes, NOT RUN.
- Bundled (plugin-only) mode: not driven; no plugin install in scratch.
- No child repo opened. No barred path opened. Scratch deleted 2026-12-13.
- 2026-12-13, about 09:40Z (time not read from the clock) act 1 written to the brief below the divider; gates on the brief: datescan, wrapscan, spellscan, linkscan, leakscan, secretscan clean; pathscan (warn-only on records) lists quoted paths. Provisional FAIL, 1 MAJOR 2 MINOR 4 LOW. No tool call was refused.

## Act 2

- Release message received; `git rev-parse --short HEAD` = `df5eba57`, tree clean,
  `git log --oneline -3` shows `df5eba57` (act 1) over `8eda8e59` (index rebuild).
- Read whole, in order: intent records `010/240`, `010/260`; then the released sibling
  (12 seeded questions, re-run results). Nothing else deferred was opened.
- Probe Q6 (`<scratch>/st`): store-form repo (own legend, `010-work`, one item), template
  `docs/roadmap/` copied over it. Item file intact; legend first line now the template's
  `# <name> roadmap — the board`; `board.py --check` exit 1 (section number 010 used twice,
  index stale). → TS8 (LOW, formed at reconcile).
- Probe Q8 (`<scratch>/cl`): item `- [~] 🎯 **Claimed thing** (claimed 2026-12-13-0900, wt:
  my-branch)`; rebuilt index line carries the same claim fragment; summary row 0/1/1/0.
- Q9: `git show 8fcc5ee7:docs/method/RECORD.md | grep -n -i 'one line|SESSIONS.md'` → lines
  54–96 describe the one-line index; grep of the templates for that shape at HEAD: only the
  ADR README's unrelated comment.
- Q11: `skills/fleet/sweep.md` exists; `grep fleet-sweep` in the standard and the skill: none.
- Scratch deleted (2026-12-13T09:44Z by `date -u`). No tool call was refused in either act.
- Final: FAIL, 1 MAJOR, 2 MINOR, 5 LOW. Act 2 written to the brief; gates re-run.
