# Cold review — the board index becomes a summary table and the unfinished items only (`160/1670`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1670-rule-4-cold-pass-queued-index-summary-and-open-only.md`

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4. `tools/board.py`
is a generator every child runs from atelier `main` behind a check that blocks, and the legend
in `docs/roadmap/README.md` and `docs/method/RECORD.md` § *The roadmap* tell every session what
the index it reads at open means: doctrine by function (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Finding prefix:** `BI` (the queue pointer's pick).
**Size of this pass:** medium. One commit: about 200 lines changed in `tools/board.py`, 215
added to `tools/test_board.py`, some 40 lines of legend, doctrine, README and changelog, and the
regenerated index.

**Why it earns a review.** The index is the first thing every session in every repo with a
split board reads, and it now hides finished items. The worst failure is **an owed item that
vanishes from the index** (a state the predicate reads as finished when it is not, so a session
opens believing nothing is owed there) or a summary count that disagrees with the item files,
so the review queue or the waiting-on-the-principal count is read wrong. The second is the
rollout: a grace that accepts something other than this board's own previous form (a stale
index passed as current), or that ends on a different day on one plane than the other, so a
child's commit and its CI disagree, or every child goes red on a day nobody expected.

## Spawn provenance

- **Author of the work under review:** a worker of an orchestrated run (Opus 5.5,
  principal-opened, 2026-11-20 UTC), per the queue pointer; the item it closes, `010/210`, was
  filed by session `19378351`. Neither record names the run's own session id. The authoring
  run queued this pass and does not take it or brief it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, which the principal's review drain started on 2026-11-29; the session handed it
  the item numbers and the method and committed what it wrote. It wrote no part of the delta. **Off-tier for review, disclosed: the
  brief-writer forms no finding and writes no severity**, ran no review, used no Fable model,
  and stops after writing.
- **Barred from running or orchestrating this pass:** `8a554ca5` (whoever writes a brief does
  not run it); session `19378351`; the orchestrated run that built the delta and everything it
  started or instructed.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction was its launch brief: the
  item numbers, the method, the header shape, the landing steps and where the held sibling goes.
  It carried no framing of the delta. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch brief; `CLAUDE.md`; `docs/method/REVIEW.md` lines 25–315; the review skill's
  `brief.md`; the brief parts of two earlier briefs for house form; the queue pointer `160/1670`
  whole; the intent records `010/210` whole, **including its DONE note (the author's account of
  what was built and probed)**, and `010/250` whole; the delta read body-free through
  `coldsweep --commit`; `tools/board.py` at HEAD around the archive rule and the CLI; the head of
  the generated index; commit subjects. A grep for these item numbers under `docs/reviews/` hit
  one line each in two other passes' files; it read only those lines. It did not open any
  verdict or the delta commit's message body. Its harness also loaded user-level and repo
  instruction files, which hold private context this brief does not carry. Everything
  evaluative it formed is in the held sibling.

## The acceptance test

- **The principal's pick**, 2026-11-20, from offered options (an answer, not a ruling in his
  words): *"Summary + open only (Recommended)"*: a table of sections at the top (open, claimed,
  waiting on him, review-queued counts per section), then only the unfinished items; an
  all-done section takes one line. His earlier agreement the same day, verbatim: *"yes I
  agree"*, to finished themes dropping out of what sessions read, item files untouched. The
  sections-only index he floated was not taken.
- **The rollout constraint** the intent record names as owed: a change that does not turn every
  child's `board` check red the day the generator changes (children run atelier's tools from
  `main`).
- `docs/roadmap/README.md` (the legend: the tri-state, `⏳` as the review queue, "the queue is
  the count of `⏳` state lines"), `docs/method/RECORD.md` § *The roadmap*, and REVIEW.md V1: a
  generated summary may not state a count more strongly than the item files hold.

## What the work is

- **`ddc868ff`** — `board: index shows a section summary and only unfinished items`.

Delta paths: `tools/board.py`, `tools/test_board.py`, `tools/README.md`,
`docs/roadmap/README.md` (the new index paragraph and the review-queue sentence),
`docs/method/RECORD.md` (§ *The roadmap*), `CHANGELOG.md` (the entry dated 2026-11-20, *the
board index shows what is owed*), and the regenerated `docs/ROADMAP.md`.

First confirm your tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor ddc868ff HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit ddc868ff --path tools/board.py \
  --path tools/test_board.py --path tools/README.md --path docs/roadmap/README.md \
  --path docs/method/RECORD.md --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). `docs/roadmap/README.md` is a board-store file; `--path` shows it because it is the
delta (disclose that you read it, as `coldsweep` asks). The commit also edits the generated
index and three board items (`010/210`, `010/250`, this pass's pointer): leave them out; the
index you can regenerate and read at HEAD.

**Later commits on the delta paths.** `git log --oneline ddc868ff..HEAD -- tools/board.py
tools/test_board.py` lists `1448f835` and `1c74f0d4` (the archive section's done items are
neither listed nor counted; a trailing claim is projected). Both are in `160/1680`'s delta, not
this one: read them only as far as they change what this delta claims at HEAD, attribute every
line you judge with `git blame`, and say in your scope line which you met. The other paths have
later commits too (run the same `git log` over `tools/README.md docs/roadmap/README.md
docs/method/RECORD.md`); a later commit is out of scope except where it changes, undoes or
contradicts a line this delta wrote. At `78bf586e` the HEAD this brief was written at.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. "Unfinished" is "a marker that is not `[x]`, or a `⏳` anywhere on the state line", so "a
   `[x]` line still carrying `⏳` stays listed and counted".
2. The four summary columns count open `[ ]`, claimed `[~]`, `🎯` on the state line and `⏳` on
   the state line, the glyphs "read off the state line, code spans excluded" (a backticked glyph
   is a mention), and "🎯 and ⏳ … overlap Open and Claimed". The total row sums the sections.
3. A section with nothing owed "keeps its table row alone, marked `✅`", and no heading below.
   A section with no README has no link to break.
4. Table cells are safe: links flattened, brackets and pipes as character references ("a bare
   `|` splits the cell").
5. "Every line here is a table row (wrapscan exempts those) or kept inside 85 columns by hand,
   so the summary passes the prose gates in a repo with no ignore file."
6. The index "never writes `[x]`, so `sizescan`'s cold-content gate … can never fire on a
   generated line".
7. The grace: `--check` "accepts an index that matches the PREVIOUS renderer
   (`build_index(full=True)`)" for this board, "until 2026-12-04, the first day it is refused",
   prints ⚠️ with the date and the rebuild command, and passes; it holds on the staged plane;
   `--rebuild` always writes the new form; the clock is the UTC date.
8. The `LEGACY` comment is the full removal list for `010/250`.
9. The legend's new sentence: the review queue is "the index's `⏳ Review` total".
10. The changelog tells children to run `board.py --rebuild`, "the command your index's preamble
    names".

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
live behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the archive-section rule and `archivecut` (`160/1680`), except as they change a
claim above at HEAD; the removal of the grace itself (`010/250`, not yet built); the rest of
`board.py`'s check (number collisions, scope, planes) except as this delta touches it.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself first. Is "a marker
   other than `[x]`, or `⏳` on the state line" the right definition of what a session must see?
   Is equality with this board's own full rendering the right test for "the previous form", and
   the right one when the board has moved since the child last rebuilt? Is a 14-day grace, ending
   on a UTC date, the right rollout for children whose CI and hooks read different clocks?
2. **Correctness & quality.** Re-drive every claim above with a scratch board: each marker and
   glyph combination, glyphs in code spans and on a second physical line, a marker the legend
   does not name, sections with no README, titles carrying `|`, backticks or links. Check the
   counts in this repo's index at HEAD against the item files by your own script, not the
   generator. Drive the grace on both planes on either side of the date, and a full form that is
   one item stale.
3. **Completeness / harvest.** Every reader of the index (the intent record names its own list;
   find the rest yourself with `coldsweep`), every surface that states the legend or the queue
   count (V3), one home for the grace date and the removal list (V4), and tests that stay green
   on a broken delta (mutate a scratch copy).
4. **Security & privacy**, mandatory: at design altitude, whether the summary or the
   rendering exposes anything an item file did not already (the index is published in every
   public child); at code altitude, text from an item file or a section README steering the
   rendering (table-cell and link injection, markdown that a renderer turns into a live link),
   checked against an open catalogue (OWASP ASVS V5, output encoding). Aim `/security-review`
   at `tools/board.py` only from a clean tree, as *House rules* says; weigh a clean pass over
   markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at HEAD
`78bf586e`, from the worktree root (the test line from `tools/`), under `nice`, with Python
3.14.6 on `PATH`; its results are in the held sibling. Read exit codes explicitly. Check `uptime`
first; run one heavy process at a time.

```
cd tools && nice -n 10 python3 -m unittest test_board; cd ..
nice -n 10 python3 tools/board.py --selftest; echo "exit=$?"
nice -n 10 python3 tools/board.py --check; echo "exit=$?"
nice -n 10 python3 tools/board.py --check --staged; echo "exit=$?"
```

**The measurements in the intent record and changelog** ("816 lines to 470", "17 of 46 sections
collapse") are claims as of 2026-11-20: re-derive them from `ddc868ff` and its parent
(`git show ddc868ff^:docs/ROADMAP.md | wc -l` prints file content only, never a message body),
and say what they are at your HEAD. **The child probe** ("all twenty children with a split board
pass on both planes under the grace, and the five largest fail on the end date") is a live claim
the brief-writer did not run: re-run it read-only if child checkouts are on your machine, with a
`today` override in a scratch harness, never by moving a clock or writing to a child; report
counts only, never a child's name or path. If you cannot, say so with grounds.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why. No push,
  no write to GitHub, no write to any child.
- **Never print a secret** or any personal data. Probes use scratch boards under your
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
these two intent records beyond their first line, since `010/210` carries the author's account
of what was built and probed:

- `docs/roadmap/010-board-store-migration-per-item-files-mik/210-the-index-lists-every-finished-item.md`
- `docs/roadmap/010-board-store-migration-per-item-files-mik/250-remove-the-full-form-index-grace-after-its-date.md`

The held sibling, `atelier--2026-11-29-1925-board-index-summary-open-only-cold.deferred.md`, is
kept outside the tree by the orchestrator and released to you once your findings are committed.
The principal's words quoted above are the acceptance test, not deferred material. The delta's
own docstring, comments, README and changelog lines carry the author's account of why; they are
the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/210-the-index-lists-every-finished-item.md \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/250-remove-the-full-form-index-grace-after-its-date.md \
  "ROADMAP.md|is_unfinished|FULL_FORM|⏳ Review"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor
   and the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered `BI1`, `BI2`, …, each with its evidence and a counselled fix, below a
   divider in this file. Commit them. That commit is the point after which deferred material
   may be read.
3. Phase 2: open the intent records, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed
   at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **PASS**, **PASS-WITH-FINDINGS** or **FAIL**, and record your method beside the
   findings: what you examined, in what order, for which check, each with its exact command or
   file and line and its result, and what you left out and why (`REVIEW.md` § *The lifecycle*).
   The findings are the principal's to decide (rule 3).
