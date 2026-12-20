# Cold re-check — how a guard holds its own-work convention (`GW1`), and how a standardise run tells a one-file board from no board (`TS1`) (`160/2100`, for `160/1510` and `160/1690`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `5d650dc6`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2100-rule-4-re-check-queued-own-work-convention-and-the-standardise-cases.md`

**Pass type:** doctrine cold re-check, per `docs/method/REVIEW.md` rule 4 and § *When a finding
is fixed before use, and when fixes earn a re-check*: one pass, scoped to the fixes, on the
subjects' one open pointer. The open pointer is `160/2100`. It carries the re-check owed by
`160/1510` (fix of `GW1`) and `160/1690` (fix of `TS1`). The launch prompt named `160/1510`;
that item's re-check already lives at `160/2100` as one pass with `TS1`. This brief serves that
one pass and does not split it. Both fixes change rules other sessions act on (how a new guard
recognises its own work; how every standardise and adoption run handles a repo's board):
doctrine by function (rule 3).
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `GR` (no `GR1` under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** small to medium. Two fix commits: 25 lines in, 11 out of `GUARDS.md`;
27 in, 10 out of `REPO-STANDARD.md`, about 20 lines across four skill files, 8 of changelog. No
code changed. Most of the cost is the scratch-repo re-drive in lens 2.

**Why it earns a review.** Both fixes answer a MAJOR. `TS1`'s failure is silent and destroys
data: a standardise run that takes a one-file board for "no board" seeds the store, runs
`board.py --rebuild`, and replaces the board's entries with an empty index while every check
reads green. The fix is wording only. No test reads it, `board.py` still overwrites an index
with no marker, and every headless adoption run in the fleet follows it to the letter. Its
worst failure is **an on-disk state the new three-case test sends to the wrong case**, or a
surface that still teaches the old two-case reading. `GW1`'s worst failure is quieter: **a
ranking that names answers a guard cannot have, or that points at text that does not hold
them**, so new guards keep relying on a header comment while the doctrine reads as if it had
fixed that.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrator) and its
  Opus 5.5 worker in worktree `atelier-qr-4817-docs`, which built both fixes (`a8dbe7b4`,
  `e120bc41`) and landed the pointer (`3c8bcc72`). The text each fix amends was written by
  queue run `78ca9153` and its worker (`GUARDS.md` subsection, `160/1510`), and by an
  orchestrated run's worker on 2026-11-20 (the standardise text, `160/1690`). Neither of those
  wrote the fixes, but both are authors of the surrounding text.
- **Who wrote this brief:** this brief-writer (transcript id `5d650dc6`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`5d650dc6`); queue run
  `4817868d`, its worker `qr-4817-docs` and everything it started or instructed; queue run
  `78ca9153` and its worker; the session that started this brief-writer (below).
- Started by: 5ec7b52c
- **Not barred, disclosed:** the first-pass orchestrators (`568dba15` for `160/1510`,
  `a55c596c` for `160/1690`), the drain sessions that started them, and their Fable reviewers
  wrote none of the fixes. Rule 4 does not bar them, but they formed or held the findings this
  re-check judges. A fresh spawn is the default; one of them taking the pass says so in the
  verdict.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch
  prompt (the item number, the method, landing steps, where the held sibling goes, and the words
  that make the review owed, quoted from `160/1510`'s fix note). It carried no framing of the
  delta beyond that quote. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; the opening of `REVIEW.md`
  § *When a finding is fixed before use*; the earlier brief
  `2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md` above its verdict divider, for
  house form; the *Deferred reading* sections of the two first-pass briefs
  (`2026-11-29-1932-guard-convention-and-point-of-use-wording-cold.md`,
  `2026-11-29-1932-template-scaffolds-store-board-cold.md`); **the items `160/1510`, `160/1690`
  and `160/2100` whole, including each first pass's verdict summary (finding tags and one-line
  gists, `GW1`–`GW13`, `TS1`–`TS8`), the principal's answer, the fix notes with the builder's
  scratch-repo results, and the bar statement**; the full diffs of `a8dbe7b4` and `e120bc41`
  (by `git show`, message bodies included) and `3c8bcc72`'s changelog line; commit subjects and
  hunk headers on the delta paths after the pointer landed; one live run of the re-run lines
  below. It opened no verdict file. Its harness also loaded user-level instruction files
  holding private context this brief does not carry. Everything evaluative it formed is in the
  held sibling.

## The acceptance test

No record the brief-writer read carries a ruling of the principal's on these fixes. What he gave
is an **answer**, not a ruling: on 2026-12-14 (NZDT) he accepted Claude's recommendation on each
MAJOR, in his words *"please be clear that this is the princiapl accepting your recommendation,
not a ruling I've made"*, with the reservation that he had seen one line per finding and not the
findings themselves. Judge the work against:

- `GW1`, as accepted (summarised from the item, not quoted from the verdict): the guard
  subsection points at the stronger answers the house already holds (one copy, a replay test, a
  positive control), not only a header comment.
- `TS1`, as accepted: make the two standardise cases disjoint, so a one-file board is never
  rebuilt or seeded before its entries are item files.
- `REVIEW.md` rule 4 as a whole, and § *When a finding is fixed before use* for what a re-check
  is scoped to and what closes the chain (a re-check that returns no MAJOR of the counted kinds).
- `DOCUMENTATION.md` and the house rule-writing doctrine for the form a rule takes at its point
  of use; V4 (one fact, one home) for the claim that the case test has one home.

## What the work is

The pointer names its delta as `docs/method/GUARDS.md` § *Where a guard recognises its own work
by a convention*, `docs/build/REPO-STANDARD.md`, `skills/repo/create.md`,
`skills/fleet/adopt-prompt.md`, `skills/fleet/worker-prompt.md`, `skills/fleet/sweep.md` and
`CHANGELOG.md`, over "every commit on `main` after `0631eff1` up to and including the commit
that lands this pointer". Resolved by the brief-writer (`git log --oneline 0631eff1..3c8bcc72`):

- **`a8dbe7b4`** — `guards: rank the structural answers above the header comment (GW1)`
  (`docs/method/GUARDS.md`; also an item file, barred).
- **`e120bc41`** — `repo standard: a one-file board is never taken for no board (TS1)`
  (`docs/build/REPO-STANDARD.md`, `skills/repo/create.md`, `skills/fleet/adopt-prompt.md`,
  `skills/fleet/worker-prompt.md`, `skills/fleet/sweep.md`, `CHANGELOG.md`; also an item file,
  barred).
- **`3c8bcc72`** — the commit that lands the pointer: board files and one blank changelog line,
  so nothing in it is delta.

First confirm your tree holds the delta, then read it body-free:

```
for c in a8dbe7b4 e120bc41 3c8bcc72; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
python3 tools/coldsweep.py --root . --commit a8dbe7b4 --path docs/method/GUARDS.md
python3 tools/coldsweep.py --root . --commit e120bc41 --path docs/build/REPO-STANDARD.md \
  --path skills/repo/create.md --path skills/fleet/adopt-prompt.md \
  --path skills/fleet/worker-prompt.md --path skills/fleet/sweep.md --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: both fix commits also edit item files that are barred until
phase 2.

**Later commits on the delta paths.** `git log --oneline 3c8bcc72..HEAD` on the six doc and
skill paths listed ten at `e7acadd2`, the HEAD this brief was written at, the newest
`3e20988f` (2026-12-15). A hunk-header read showed none of them editing the `GUARDS.md`
subsection (its hunks start at line 360), `REPO-STANDARD.md` § *Process — standardise an
existing repo* step 3, the board paragraph of `skills/repo/create.md`, item 6 of
`skills/fleet/sweep.md`, or step 3 of `adopt-prompt.md`. `skills/fleet/worker-prompt.md` gained
two lines beside step 2, not in it. One is worth knowing: `3e20988f` (`tools: delete the expired
malformed-marker grace from allowmarker`) changes `tools/allowmarker.py`, the worked case the
`GW1` fix points at. Later commits are out of scope except where they change, undo or contradict
a line this delta wrote. Attribute every line you judge (`git blame`) and say in your scope line
which later commits you met.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. A guard that recognises its own work by a convention holds it "by the strongest of these it
   can have", strongest first: (1) one copy loaded by everything that needs it
   (`REPO-STANDARD.md` § *Repo-craft conventions*, *One module per need*), with
   `tools/allowmarker.py` the worked case, "a marker convention that was once applied copy by
   copy"; (2) a replay test that fails when the guard stops firing on its incident (§ *What
   every check declares*, *Grounding and replay*); (3) a positive control in the run itself, so
   "nothing of mine here" counts only after a match on something known to be its own
   (`EVIDENCE.md` §18).
2. Stating the convention where the guard lives "is the least a guard owes and stops nothing by
   itself".
3. The review question becomes: "what does this guard match to know a thing is its own, which of
   the three holds that, and where is it written?"
4. `EVIDENCE.md` §18 is no longer called the check-side neighbour ("a check shown once to display
   its failing state"); `DATA-PROTECTION.md` remains the report-side neighbour.
5. The subsection is still "agent-drafted … not a ruling of Mike's, and unaudited against
   atelier's own guards", now citing `160/1510`, `GW1`.
6. Before seeding or rebuilding a board, the first case that fits wins: **one-file board** (a
   `docs/ROADMAP.md` whose first line is not the `<!-- GENERATED by` marker, with or without a
   `docs/roadmap/` beside it; or, with no `docs/roadmap/`, a root `ROADMAP.md`); **store form**
   (a `docs/roadmap/`, or a `docs/ROADMAP.md` opening with the marker); **no board** (none of
   the above).
7. For a one-file board: copy nothing from the template and do not run `board.py --rebuild`,
   "even where the `board` check asks for it", until every entry is in an item file, because the
   rebuild "writes an index of `docs/roadmap/` alone over the file". It is not rewritten here
   and goes to the store conversion (`skills/fleet/sweep.md`, healthy item 6).
8. The case test has one home, `REPO-STANDARD.md` § *Process — standardise an existing repo*,
   step 3; `skills/repo/create.md`, `adopt-prompt.md`, `worker-prompt.md` and `sweep.md` point
   there and carry the one line "never seeded or rebuilt before its entries are item files".
9. The changelog: `board.py` is unchanged and "still overwrites an index with no marker"
   (`160/1670`).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** The three cases cover every on-disk board state, and first-match order sends no
  one-file board to "store form" or "no board". Probe at least: a root `ROADMAP.md` with a
  `docs/roadmap/` beside it; a `docs/ROADMAP.md` that opens with the marker but carries
  hand-added entries; the marker after a byte-order mark, after a blank first line, or with
  CRLF line ends; an empty `docs/ROADMAP.md`; a lower-case or differently placed board file; an
  empty `docs/roadmap/` directory.
- **A2.** Following each case's text to the letter in a scratch repo keeps every entry, and the
  control (the old text on the same board) loses them. Re-drive all three cases and the
  control yourself.
- **A3.** The text's marker test ("first line is not the `<!-- GENERATED by` marker") is the
  test `board.py` applies when it decides a file is its own index, so the doctrine and the tool
  cannot disagree on a file (V4).
- **A4.** Every surface that teaches a standardise or adoption run what to do with a board now
  reaches step 3 or carries its one line: the four named skills and also any it missed
  (the scaffold templates and their README, `docs/build/README.md`, `ADOPT.md`, the session
  `adopt` action, the fleet `plan`/`briefs` actions, any code in `instruments/ccfleet` that
  automates the step). A surface still teaching "no `docs/roadmap/` means seed it" is the `TS1` failure
  alive (V3).
- **A5.** Each of the three `GW1` answers is one a guard can actually have, and each pointer
  lands on text that holds it: *One module per need* covers a convention shared across repos
  and copies, not only within one; `tools/allowmarker.py`'s history shows a convention once
  "applied copy by copy"; the *Grounding and replay* row and `EVIDENCE.md` §18 say what the
  subsection says they say.
- **A6.** "Strongest first" is a true order: one copy beats a replay test, and a replay test
  beats a positive control in the run, for the failure `370/020` records (a guard forked
  across copies that stopped recognising its own state).
- **A7.** The `GW1` fix closes the MAJOR as accepted without a new contradiction: the subsection
  still says "the prevention has to be structural", and its only binding is still a review
  question. Decide whether the ranking makes that binding stronger, or only names stronger
  answers beside it.
- **A8.** Touching one sentence of `GW2` (removing the §18 "neighbouring answer" line) neither
  loses a true statement nor decides any part of `GW2`–`GW13` that the principal has not ruled.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, skill text and live
behaviour in scratch repos. The lenses organise it; they do not bound it. Anything not named a
non-goal is in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the first passes' other findings (`GW2`–`GW13`, `TS2`–`TS8`), which were not put
to the principal and are not fixed here, except where a fix makes one worse, claims to close
one, or touches one (A8); `board.py`'s overwrite of an unmarked index, which is `160/1670`'s
subject (but whether the wording-only fix is an honest answer while that gap stands is in
scope); `160/1620`, which shares `GUARDS.md` and has its own brief; the `DOCUMENTATION.md`
principle 6 half of `160/1510`, which no fix touched.

## The four lenses

1. **Approach & assumptions.** Is a wording-only three-case test the right answer to a silent
   data-loss path that every headless adoption run follows, while the tool that does the
   destroying is unchanged and no test reads the wording? Is the first-pass MAJOR closed in the
   terms § *When a finding is fixed before use* uses (no MAJOR of the counted kinds)? For
   `GW1`: does a ranked list of three answers change what a guard author does, or only what the
   doctrine says? Attack the assumptions above by name.
2. **Correctness & quality.** Re-drive claims 6–8 in scratch repos, following the text to the
   letter as a headless worker would: each case, each A1 edge, and the old text as control.
   Read each `GW1` pointer at its target (A5). Overclaim check: "the test has one home" against
   what the four skills now say (do any restate the test rather than point at it?), and
   "first case that fits" against a state that fits two.
3. **Completeness / harvest.** Every mirror site of the standardise board step and of the guard
   convention rule (V3). Whether the child block or the scaffold template carries a copy of
   either section that `blockscan` would or would not catch. Whether the fix should have filed
   or linked a test that reads the wording, and whether `160/1670` is the honest home for the
   tool-side guard.
4. **Security & privacy**, mandatory. Design altitude: `TS1` is an integrity failure (records
   destroyed with a green check) on a path run headless across many repos; judge whether the
   text now fails safe on an unknown state, or fails destructive. Privacy: `GW12` from the first
   pass (the intent record the subsection cites names private repositories) pre-dates the delta;
   do not quote that record's names in the verdict, and say whether the fix widened the
   exposure. Code altitude: no code changed; `/security-review` reads only the session's pending
   diff and excludes markdown, so a run over this delta is definitionally empty. Discharge it
   in one line with those grounds.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-12-20 UTC, at HEAD
`e7acadd2`, from the worktree root, under `nice`, with Python 3.14.6 on `PATH`; its results are
in the held sibling. Read exit codes explicitly. Check `uptime` first; run one heavy process at
a time.

```
nice -n 10 python3 tools/board.py --selftest; echo "exit=$?"
nice -n 10 python3 tools/blockscan.py --root . docs/method/GUARDS.md docs/build/REPO-STANDARD.md; echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.md \
  --commit a8dbe7b4 --commit e120bc41 --commit 3c8bcc72; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints.

**The control** (the `TS1` failure under the old reading: seed the store, then rebuild, on a
one-file board). Run it in a fresh directory under your scratchpad, with `W` your worktree:

```
S=$(mktemp -d "$SCRATCH/onefile.XXXX"); cd "$S" && git init -q && mkdir docs \
  && printf '# Roadmap\n\n- [ ] one\n- [ ] two\n- [ ] three\n- [ ] four\n' > docs/ROADMAP.md \
  && git add -A && git -c user.name=t -c user.email=t@example.invalid commit -qm init  # leakscan:allow: a synthetic committer on the reserved .invalid domain (RFC 2606), not a person
cp -R "$W/docs/build/templates/docs/roadmap" docs/roadmap
nice -n 10 python3 "$W/tools/board.py" --check --root "$S"; echo "check exit=$?"
nice -n 10 python3 "$W/tools/board.py" --rebuild --root "$S"; echo "rebuild exit=$?"
grep -c -E '^- \[ \] (one|two|three|four)$' "$S/docs/ROADMAP.md"
nice -n 10 python3 "$W/tools/board.py" --check --root "$S"; echo "check-after exit=$?"
cd "$W" && rm -rf "$S"
```

Then build the three cases and the A1 edges the same way and follow the new text, not this
script. The fix note's own scratch results are in a barred item: re-derive yours first, compare
at phase 2.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why. No push,
  no write to GitHub, no write to any child repo.
- **Never print a secret** or any personal data. Probes use synthetic repos under your
  scratchpad, deleted when you finish.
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
prior verdict in `docs/reviews/` (the two first passes this re-checks among them), every delta
commit's message body, every item under `docs/roadmap/160-doctrine-review-owed/` beyond its
title (this pass's pointer, the two items it re-checks and `160/1670` included), and these
intent records beyond their first line, since they carry the authors' account:

- `docs/roadmap/370-the-report-can-lie-while-the-work-is-fine/020-a-guard-that-cannot-see-what-it-guards.md`
- `docs/roadmap/010-board-store-migration-per-item-files-mik/240-the-repo-template-still-scaffolds-the-old-board.md`

The section README `docs/roadmap/370-the-report-can-lie-while-the-work-is-fine/README.md` (the
incident class) is open to you: it is a source the delta points at, not an account of it.

The held sibling, `atelier--2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.deferred.md`,
is kept outside the tree and released to you once your findings are committed. The delta's own
doctrine text, skill text and changelog lines carry the author's account of why; they are the
delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/370-the-report-can-lie-while-the-work-is-fine/020-a-guard-that-cannot-see-what-it-guards.md \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/240-the-repo-template-still-scaffolds-the-old-board.md \
  "own work by a convention|one-file board|no board|first case that fits|GENERATED by"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor
   and the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered `GR1`… , each with its evidence and a counselled fix, below a divider in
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
