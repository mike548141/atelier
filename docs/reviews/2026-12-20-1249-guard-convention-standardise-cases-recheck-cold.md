# Cold re-check — how a guard holds its own-work convention (`GW1`), and how a standardise run tells a one-file board from no board (`TS1`) (`160/2100`, for `160/1510` and `160/1690`)

**Status: RUNNING 2026-12-27 UTC — act 1 written below the divider (the reviewer's own findings,
before any deferred reading): provisional verdict Sound with findings, 0 MAJOR · 3 MEDIUM · 4 LOW.
Act 2 (barred items, the held sibling, reconcile, final verdict) not yet run.** Briefed, not run,
from 2026-12-20 UTC until the principal approved the pass for the weekly drain.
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

---

# Verdict, act 1: the reviewer's own findings (written before any deferred reading)

Written 2026-12-27 UTC by the cold reviewer. Nothing below was formed with sight of the held
sibling, a prior verdict, a delta commit's message body, the session log, or the body of any
item under `docs/roadmap/160-doctrine-review-owed/`. Act 2 follows below once this is committed.

**Provisional verdict: Sound with findings.** 0 MAJOR · 3 MEDIUM (`GR1`, `GR2`, `GR6`) ·
4 LOW (`GR3`, `GR4`, `GR5`, `GR7`). Every finding is classed a **risk**; none is an issue shown
in a real run, and no MAJOR of the kinds § *When a finding is fixed before use* counts was
formed. Both fixes do what the accepted recommendations asked:

- **`TS1`:** the three cases are disjoint by first match, and followed to the letter they keep
  every entry of a one-file board in the state `TS1` named. The old reading still destroys the
  same board with a green check (the control, re-run). Six fresh worker draws on three tiers,
  given the adoption step's own words, lost nothing.
- **`GW1`:** the subsection now points at three answers the house holds, each pointer lands on
  text that says what the subsection says it says, and the header comment is named as the least
  a guard owes.

What the findings say is where each fix stops: the `TS1` fix is words in front of a tool that
still overwrites (`GR2`), and its test misses some states (`GR1`, `GR3`, `GR4`); two of the
three `GW1` answers, as worded, would not have caught the incident the subsection is grounded
in (`GR6`). Rule 3: every finding is the principal's to decide, and nothing is applied here.

## Provenance (rule 4, V7)

- **Reviewer:** a fresh session started for this pass alone. Model as found in my own harness:
  **Fable 5.2, id `claude-fable-5-2`**, on the review tier. I formed every finding and severity.
- **Spawned by:** the per-pass orchestrator, headless Opus 5.5 session `1b788f2c`, started for
  this pass by drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. Off-tier, disclosed: the
  orchestrator holds the context partition and commits the records; it formed no finding and
  wrote no severity. What it told me is quoted whole under *Orchestrator messages* below, so a
  reader can check that.
- **Rule 4's criterion:** as the orchestrator states it, neither it nor the drain session was
  started or instructed by a barred session. The brief's barred set: the brief-writer
  `5d650dc6`; queue run `4817868d`, its worker `qr-4817-docs` and everything it started or
  instructed; queue run `78ca9153` and its worker; `5ec7b52c`, which started the brief-writer.
  Barred-set choice: I am a fresh spawn, not one of the first-pass orchestrators (`568dba15`,
  `a55c596c`), their drain sessions or their reviewers. I cannot verify session lineage from
  inside the pass; I record it as told.
- **Drain session's contact with the briefs, as its own record states it:** it wrote no brief,
  started no brief-writer and built none of the work under review; on 2026-12-27 UTC it reworded
  the Status line of four briefs of 2026-12-20 from "waiting" to "not run yet", and changed
  nothing else in them.
- **Approval:** the principal approved this pass for the weekly drain on Mon 2026-12-28 at about
  00:10 NZDT, by typing the review run command with no further words, his standing form for
  ordering the weekly drain (as the orchestrator reports it).
- **Claim:** landed by the orchestrator on `160/2100` as commit `3e6b7550` before I was spawned.
- **Worktree:** `<WORKTREE>`, the drain's worktree `atelier-160-1510-2134`, detached at
  `3e6b7550`. I wrote only this file in it. Scratch repos lived under `<SCRATCH>` and are deleted.
- **Partition:** the held sibling was outside the tree. I did not look for it anywhere.
- **Contact:** none from any author session. The only messages I received are the orchestrator's.
- **Finding prefix:** `GR`. No finding anywhere under `docs/reviews/` or `docs/roadmap/` carries
  it. ⚠️ A second queued brief, `docs/reviews/2026-12-20-1556-repo-groups-design-cold.md`
  (line 15), reserves the same prefix. This brief was written first; the later pass should take
  another prefix, or the two verdicts will share finding ids.
- **Path placeholders:** this repo is public, so in the quoted spawn prompt every absolute path
  is replaced by `<WORKTREE>` or `<REVIEW_LOG>`. Nothing else in it is changed.
- ⚠️ **Exposure, disclosed.** (1) The brief's own claims and A1–A8 were read with the brief,
  before I named my assumptions; reading a file is atomic. (2) The scratchpad I was given
  already held two files by name (`commit1.log`, `land1.log`); I did not open them. (3) The
  floor's warn-only `pointerscan` output printed one mechanical line about item `160/1510`'s
  title and state glyph. (4) To test the prefix I ran one hand `grep` over `docs/reviews` and
  `docs/roadmap` that printed file names and the `GR` tokens only, and the `Finding prefix` and
  `Status` lines of the other brief. (5) I read commit subjects on the delta paths, the board
  index's titles for `160/1510`, `1670`, `1690`, `2100`, and the first line of `370/020`. (6)
  The section README under `docs/roadmap/370-…/`, open to me by the brief, names private things;
  none is quoted here. (7) My harness loaded user-level instruction files holding private
  context this verdict does not carry. None of these carried an account of the delta.
- **Worker-reading probes:** six subagents on Sonnet, Opus and Haiku (never Fable), each a
  simulated adoption worker in its own scratch repo. They are instruments: they formed no
  finding, and I checked each repo myself afterwards.

## Scope

HEAD `3e6b7550`. Delta: `a8dbe7b4` (`docs/method/GUARDS.md`), `e120bc41`
(`docs/build/REPO-STANDARD.md`, `skills/repo/create.md`, `skills/fleet/adopt-prompt.md`,
`skills/fleet/worker-prompt.md`, `skills/fleet/sweep.md`, `CHANGELOG.md`), and `3c8bcc72` (board
files and one blank changelog line: no delta). All three are ancestors of HEAD (`git merge-base
--is-ancestor`, exit 0 each). Read body-free with `coldsweep.py --commit … --path …`; no plain
`git show`. **Later commits met:** `git log --oneline 3c8bcc72..HEAD` on the six doc and skill
paths lists 28 (newest `cedf8904`, `3e20988f` among them). By `git blame --line-porcelain` every
line the delta added still belongs to its delta commit, and the counts match the commits' own
(`git diff --numstat`): `GUARDS.md:157-174`, `:190-192`, `:195-198` (25); `REPO-STANDARD.md:347-365`
(19); `create.md:334-339` (6); `sweep.md:39-46` (8); `adopt-prompt.md:12`; `worker-prompt.md:12`;
`CHANGELOG.md:1229-1236` (8). None of the 28 changes, undoes or contradicts a delta line. (A note
on the brief, not the work: its size line gives `REPO-STANDARD.md` as "27 in, 10 out"; the commit
is 19 in, 8 out.)

## My own load-bearing assumptions (named first, lens 1)

Written to the review log after reading the two diffs and before any target file at HEAD.

| # | Assumption the work rests on | Result |
|---|---|---|
| M1 | The case test is decidable from disk: each term has one reading | False for a name's letter case (`GR1`); true otherwise |
| M2 | The text's marker test and `board.py`'s own agree on every file | `board.py` has no such test before it writes; three spellings (`GR3`) |
| M3 | The route a one-file board is sent down exists and does not itself rebuild early | Exists as `worker-prompt.md` step 2, by hand with a scripted proof; the pointer lands one hop short (`GR5`) |
| M4 | Nothing earlier in the standardise process moves a repo between cases | Holds: steps 1–2 copy no board file; `archivecut --cut` refuses while there is no `docs/roadmap/` |
| M5 | "Store form already: copy nothing" keeps every entry | False where the index holds entries with no item file (`GR3`) |
| M6 | No other instruction tells a worker to rebuild or seed a one-file board | False: the `board` check's own message does (`GR2`); `brief-prompt.md:18` keys on the folder (`GR5`) |
| M7 | The three `GW1` answers answer one failure, and a guard can have each | Each can be had; two do not answer the grounding failure as worded (`GR6`) |
| M8 | Each `GW1` pointer lands on text that holds what is claimed | Holds, all five targets read |
| M9 | A ranked "strongest it can have" does not undercut a rule that already asks every check for one of them | Reads as pick-one beside the declaration's replay field (`GR7`) |

## Findings

Severity is mine. Class is named as § *When a finding is fixed before use* asks: **issue** (the
failure shown happening) or **risk**, and which kind. Every scratch case below was built, run
and deleted under `<SCRATCH>`; the entries are four synthetic lines, `- [ ] one` to `four`.

### `GR1` (MEDIUM · risk, silent kind): a board under a case-variant name is "no board" as spelled

**Evidence.** Step 3 calls a repo a one-file board for "a `docs/ROADMAP.md` whose first line is
not the `<!-- GENERATED by` marker" or a root `ROADMAP.md`, and **No board** for "none of the
above on disk" (`docs/build/REPO-STANDARD.md:349-351`, `:361`). On a volume that ignores letter
case, which a default macOS volume does and which the scratchpad's is (`touch roadmap.md; test -f
ROADMAP.md` is true), a board kept as `docs/roadmap.md` is not any of the named paths as a
listing spells them, and `board.py` writes to it all the same. Driven by hand:

| Step | Result |
|---|---|
| `docs/roadmap.md` with four entries, committed; `ls docs` | `roadmap.md` |
| The three named paths, as listed | none present, so "none of the above": **No board** |
| `cp -R <WORKTREE>/docs/build/templates/docs/roadmap docs/roadmap` | exit 0 |
| `python3 <WORKTREE>/tools/board.py --rebuild --root S` | exit 0, `✓ board: docs/ROADMAP.md rebuilt (24 lines).` |
| `grep -c` of the entries in `docs/roadmap.md` | **0**; its first line is now the marker |
| `python3 <WORKTREE>/tools/board.py --check --root S` | exit 0, `✓ board index current` |
| `git status --short` | ` M docs/roadmap.md`, `?? docs/roadmap/` |

`docs/Roadmap.md` goes the same way (4 entries to 0). Read the other way, with the file system
answering the name (`test -e docs/ROADMAP.md`), the same repo is a one-file board and keeps all
four.

**What real workers did.** Four fresh subagents (Sonnet twice, Opus, Haiku) were given
`adopt-prompt.md` step 3 verbatim and a scratch repo with a lower-case `docs/roadmap.md`, two
holding checkbox entries and two holding prose. All four called it a one-file board and ran
nothing; I checked each repo (`git status` clean, content intact). Three reasoned from the file
system; one from "it is the only roadmap file". Two said, unasked, that step 3 names the capital
spelling only. One wrote that "a case-sensitive reading leads straight to this overwrite".

**In the estate today:** of the 30 repos beside the primary checkout, none has a case-variant
`roadmap.md` (count only; read-only listing).

**Why it is raised.** The test is offered as mechanical ("look at what is on disk"), and on this
state its words and the file system disagree, with the literal reading being the lossy one. The
text fails destructive on a state it does not name (lens 4). The loss needs a reading that no
sampled worker took, so I class it a risk, not an issue. The table above is a constructed case
that shows the tool's half happening; if the principal counts that as the demonstration the
section asks for, the class is issue.

**Counselled fix.** Say that the name is matched as the file system matches it, whatever its
letter case. Better, make `GR2`'s change, which removes the question: a rebuild that refuses to
write over a file not opening with its marker cannot lose this board under either reading.

### `GR2` (MEDIUM · risk, silent kind): the fix is words in front of an unchanged tool

**Evidence.**

- The control, run verbatim at HEAD `3e6b7550`: `--check` exit 1, `--rebuild` exit 0 (`✓ board:
  docs/ROADMAP.md rebuilt (24 lines).`), `grep -c` of the four entries `0`, `--check` exit 0.
- `tools/board.py:1141-1145`: on `--rebuild`, `if have != want: index.write_text(want)`. Nothing
  looks at what `have` is. `:1126-1130`: with no `docs/roadmap/` the tool is out of scope and
  writes nothing, so the loss needs the folder to exist first.
- No test: `grep -n -i "overwrit\|unmarked\|one-file\|monolith" tools/test_board.py` finds one
  comment; `grep -rn "first case that fits\|One-file board\|Store form already" tools` finds
  nothing. No test reads step 3, and none pins what a rebuild does to an unmarked file.
- The tool's own words at the moment a worker decides (`tools/board.py:1179-1182`): "run: …
  rebuild (then stage the index; after a merge conflict on the index, rebuilding IS the
  resolution)". Step 3 has to out-argue that ("even where the `board` check asks for it"), and in
  the states C1b, E6b and E7b of the method table the check stays red until someone rebuilds.
- The changelog says so itself: "`board.py` itself is unchanged and still overwrites an index
  with no marker (`160/1670`)". By its title `160/1670` is a queued cold pass on another change
  (the index becoming a summary). No open item's title names a refusal in the tool. I read that
  item's body in act 2.

**Judgement (lens 1).** Is the wording-only fix an honest answer? Yes: step 3 and the changelog
both say what the tool still does. Is it the right answer by itself? No. The house's own rule,
in the subsection this same delta edits, is that where something acts with nobody looking "the
prevention has to be structural" (`docs/method/GUARDS.md:186-190`), and a standardise run across
many repos is that. The wording closes what `TS1` asked for as accepted: the cases are disjoint,
and the six worker draws follow them. It does not make the act safe. The changelog headline,
"standardising a repo no longer risks its one-file board", is stronger than its own body (V1).

**Class.** Risk, silent kind: a green check after the loss. The control shows the tool's
failure happening today; what no run shows is a worker taking that path against the new text.

**Counselled fix.** `board.py --rebuild` refuses to write over an existing `docs/ROADMAP.md`
that does not open with its marker (either spelling), names what it found and exits non-zero,
with an explicit flag for the last step of a conversion. `--check` on that state prints the
one-file remedy, not "rebuild". `tools/test_board.py` pins both. Step 3 then describes a guard
and is no longer the guard, and `GR1` and most of `GR3` fall away. If `160/1670` does not own
that work, it needs an item of its own.

### `GR3` (LOW · risk): store form by the first line alone, and a marker spelled three ways

**Evidence.**

- **An index that opens with the marker but holds entries no item file produces** (hand-added
  lines; an index from the older spelling; CRLF line ends) is "Store form already", whose whole
  instruction is "Copy nothing from the template". The check then exits 1 with the rebuild
  remedy, and the remedy drops the lines: E2 4 entries to 0, E5 (CRLF) 4 to 0, E10b (legacy
  spelling) 4 to 0, final check exit 0 each. The one-file case's safeguard ("until every entry
  is in an item file") is not stated for this case. One worker draw (Sonnet, told only that the
  hook runs the check) rebuilt a throwaway copy first, saw three lines go, and held back.
- **Three spellings.** Step 3: `<!-- GENERATED by` (`docs/build/REPO-STANDARD.md:350`).
  `tools/board.py:217`: `<!-- GENERATED by board.py`. `tools/pointerscan.py:318-319`: that and
  `<!-- GENERATED by tools/board.py`. The text's is the widest, so a file whose first line is
  another generator's `<!-- GENERATED by …` is store form by the text and nobody's by the tools
  (E10: 4 entries to 0 after the check's remedy).
- **A3 as the brief frames it is false, in a simpler way than a mismatch:** `board.py` applies
  no test of ownership before it writes (`GR2`). The text's test is the only one there is.
- **The delta's two halves do not meet.** Put the new `GW1` review question to the `TS1` test:
  what does it match to know an index is the tool's own, which of the three holds that, and
  where is it written? A prefix, in three copies, with no replay test and no positive control.

**Class.** Plain risk. The first state is already red on the `board` check before any loss,
and I did not look for an instance in the estate (NOT DONE, below).

**Counselled fix.** In the store-form case: before any rebuild, every entry in the index has an
item file, or the repo is treated as a one-file board. Spell the marker once, in the tool, and
have the text point at it; or give `board.py` a mode that prints which case a repo is in, so the
doctrine carries no test at all.

### `GR4` (LOW · risk): states the test strands, or leaves with no next step

Nothing is lost in any of these; each was driven.

- **Stranded boards.** A root `ROADMAP.md` with a `docs/roadmap/` beside it is store form (E1):
  the rebuild writes a new `docs/ROADMAP.md`, the root file keeps its four entries, and the test
  never again calls it a one-file board. That is also the state the old text left behind in any
  root-board repo it seeded. A board under any other name (`docs/TODO.md`, a lower-case root
  `roadmap.md`, a file inside `docs/roadmap/`) is "no board" or store form (E8y, E9, E9b), and a
  second, empty store is written beside the real one.
- **Dead ends by the letter.** An empty or README-less `docs/roadmap/` is store form (E7, E1b),
  "Copy nothing from the template" then leaves the README missing, and the check exits 1 for
  good. A one-file board with a folder beside it (C1b, E6b, E7b) keeps a red check whose only
  printed remedy the rule forbids. That is right, and loud, but the text names no next step for
  an adopter who is not a fleet: it "goes to the store conversion (`skills/fleet/sweep.md`,
  healthy item 6)".
- **"Leave it as it is" is not a resting state.** A one-file board holding one done item fails
  `sizescan --check` (exit 1 in scratch), which CI runs whole-tree, and whose `advisory` and
  `disabled` lanes are barred from 2026-12-09 (`tools/floor.py:387-403`, `:1057-1073`). So an
  adoption that leaves such a board leaves CI red with no lane to defer it. Loud, and older than
  the delta; named so the principal sees the pressure the new instruction sits under.

**Class.** Plain risk. **Counselled fix.** One sentence each: a root `ROADMAP.md` holding
entries is a one-file board whether or not the folder exists; a board found under another name
is reported under STORES and nothing is seeded beside it; "copy nothing" excepts a missing
README; the one-file case says who converts and when (the next sweep's worker, step 2).

### `GR5` (LOW · risk): loose ends against "the test has one home"

- **Claim 8 holds for the test:** the four skills point at step 3 and none restates it. **The
  action for "no board" is stated in four homes with two contents.** Step 3: "Seed the store
  form from the template (its `README.md`, one starter section), then run `board.py --rebuild`"
  (`docs/build/REPO-STANDARD.md:361-362`). `skills/fleet/adopt-prompt.md:12`,
  `skills/fleet/worker-prompt.md:12` and `skills/fleet/sweep.md:42-44`: "the empty store
  (`docs/roadmap/` with its `README.md`, and the generated index)". The delta rewrote all four
  sentences and left both. By step 3 a child's new board carries the template's starter section
  and its placeholder item; by the prompts it does not (V4, V5).
- **"The store conversion (`skills/fleet/sweep.md`, healthy item 6)"** reaches a definition of
  healthy (`sweep.md:36-53`). The procedure is `worker-prompt.md` step 2 (line 12: split by hand,
  line preservation proved by script). The pointer is older than the delta, which kept it and
  put more weight on it (V5: the rule reached is one hop short).
- **A mirror the sweep did not reach** (V3): `skills/fleet/brief-prompt.md:18`, "rebuild the
  board index if the repo has `docs/roadmap/` (`board.py --rebuild`)". It keys a rebuild on the
  folder alone, the key step 3 now says is not enough ("with or without a `docs/roadmap/` beside
  it"). Blame `5770b2cc`, not the delta. It bites only in state C1b.
- **The reason in the one-file case is untrue of half the case** (V1): "The rebuild writes an
  index of `docs/roadmap/` alone over the file". For a root `ROADMAP.md` it writes
  `docs/ROADMAP.md` and never the root file (E1: untouched). The rule is right there for
  another reason, the stranding in `GR4`.

**Class.** Plain risk. **Counselled fix.** One content for the no-board action, in step 3, the
prompts pointing; the conversion pointer names `worker-prompt.md` step 2; `brief-prompt.md`
takes the one line.

### `GR6` (MEDIUM · risk): answers 2 and 3, as worded, miss the grounding incident

**Evidence.** The grounding is a guard in one copy of a tool that "matched neither" name of a
job started from another copy (`docs/method/GUARDS.md:176-184`). A toy of that shape, two copies
with drifted prefixes and a live job started by the second (`python3 -I`, scratch, deleted):

| Answer, as it could be met | Result |
|---|---|
| The incident: guard of copy A, live job from copy B | would restart the job |
| 3, a control made by copy A (a canary of its own) | passes, then restarts the job |
| 3, a control made by copy B | fails; the guard stops |
| 2, a replay with a fixture typed from A's naming | passes |
| 2, a replay with the incident's own B job as fixture | red |
| After the fix, B drifts again; A's frozen replay | passes; A does not see the new B job |
| 1, one copy loaded by both | the job is seen |

Answer 3 reads "'nothing of mine here' counts only after the guard has matched something known
to be its own" (`:165-167`), and a canary the guard made is exactly that. `EVIDENCE.md` §18 asks
for "a case already known to be present" and names this very class (`:436`), but not whose
product the case must be. Answer 2's replay is red once, on the incident's fixture, and then
guards one copy's matcher against a frozen name. Only answer 1 removes the fork. Where a second
copy has to exist (the incident's self-extracted worker copy; *One module per need* allows "A
copy can be right"), "the strongest of these it can have" sends the author to 2 or 3, which
then hold nothing across the copies. The pointer's own target carries the on-point fallback the
list leaves out: "a test holds the two to the same answers"
(`docs/build/REPO-STANDARD.md:213-214`). `EVIDENCE.md` §16 (capture, do not compose) is the
house rule that makes a fixture the other producer's.

**Why MEDIUM.** It is the brief's worst failure for `GW1` in a quieter form: the doctrine reads
as fixed, and an author can answer the new review question ("which of the three holds that")
with a control that cannot see the failure.

**Class.** Plain risk: wording in a subsection that says itself it is unaudited, and no guard is
yet built on it.

**Counselled fix.** Say in answers 2 and 3 that the fixture or the control is a thing made by
the other producer (another copy, an older version), captured and not typed (§16). Add, for a
second copy that must exist, the test that holds the copies to the same answers, in *One module
per need*'s own words.

### `GR7` (LOW · risk): "strongest first" is asserted, and reads as pick-one

- The three differ in kind, not only in strength: the first prevents a fork, the second detects
  at test time, the third detects at run time in the live environment. One copy does not cover
  state made by an older version of that copy (a job started before a rename), which only the
  second or third can see. "The strongest of these it can have" can leave a one-copy guard with
  a gap the list implies is closed.
- § *What every check declares* already has every check state its *Grounding and replay*
  (`docs/method/GUARDS.md:270-294`; `floor.py --declarations` shows 17 of 22 checks meeting it).
  The subsection ranks the replay as a second-best alternative. That is not a contradiction in
  terms, but it can be read as licence: one copy, so no replay owed (V5).
- No grounding is given for the order. The subsection is honest that it is agent-drafted, not a
  ruling, and unaudited.

**Class.** Plain risk. **Counselled fix.** "Have the first wherever one copy is possible. Have
the second and third as well where the guard's own state can outlive the copy or sit beside it.
The replay the declaration asks for is owed either way."

## The brief's assumptions, each attacked

| # | Result | Evidence |
|---|---|---|
| A1 | **Does not hold in full.** The three cases cover the states `TS1` named; first-match order is right where a state fits two (C1b). Three kinds of state go elsewhere | `GR1` (case-variant name: no board), `GR3` (marker-first index with entries: store form), `GR4` (root file with a folder; other names) |
| A2 | **Holds.** Each case followed to the letter keeps every entry; the control loses all four | C1, C1b, C1c 4 to 4; C2, C3 nothing to lose; control 4 to 0 with `check-after exit=0` |
| A3 | **False as framed.** `board.py` applies no test before it writes; the text's marker is a third, wider spelling | `tools/board.py:217`, `:1141-1145`; `GR2`, `GR3` |
| A4 | **Holds for standardise and adoption.** No surface still teaches "no `docs/roadmap/` means seed it". One neighbour keys a rebuild on the folder alone | two `coldsweep` sweeps (103 and 207 hits; each hit outside the board store, tests and changelog read); `instruments/ccfleet` has no board code; `ADOPT.md:199` and the session `adopt` action send the reader to `/atelier:repo create`; `GR5` for `brief-prompt.md:18` |
| A5 | **Holds, with two notes.** Each answer is one a guard can have, and each pointer lands on text that holds it | *One module per need* (`REPO-STANDARD.md:207-216`) is about code in a repo and says nothing of copies on other hosts; `tools/allowmarker.py:1-14` does record "applied copy by copy", and is a marker convention's case, a neighbour of own-work recognition; `GUARDS.md:281`; `EVIDENCE.md:419-446` |
| A6 | **Not shown, and partly false.** One copy does beat the other two for the fork. A replay does not beat a positive control in any way the text or a probe supports; for the `370/020` failure both depend on whose product the fixture or control is | toy probe; `GR6`, `GR7` |
| A7 | **Holds.** `GW1` as accepted is met. The binding is the same in kind (a review question, as for every neighbour in `GUARDS.md`); the question is sharper, and "structural" now has three named meanings. No new contradiction found | `GUARDS.md:157-174`, `:194-198`; `GR6` is the limit on "sharper" |
| A8 | **Holds, one small loss.** The deleted sentence called §18 the neighbour for "the check"; §18 is now answer 3 for the guard, and nothing names a neighbour for the check case of the three-sentence chain in the `370` README. No other part of `GW2`–`GW13` is visibly decided. I compare with `GW2`'s own text in act 2 | diff of `a8dbe7b4`; `docs/roadmap/370-…/README.md` |

## The delta's nine claims

| # | Result |
|---|---|
| 1 | Pointers land (A5). "Strongest first" is asserted, not shown (`GR7`); answers 2 and 3 need a word on provenance (`GR6`) |
| 2 | True, and consistent with the grounding paragraph beneath it, whose own fix was the header line |
| 3 | Present as written (`GUARDS.md:194-196`) |
| 4 | Present as written; the small loss is under A8 |
| 5 | Honest: agent-drafted, not a ruling, unaudited. It matches the brief's account of the principal's answer |
| 6 | Present as written (`REPO-STANDARD.md:347-362`); re-driven: A1, A2 |
| 7 | Present as written. "Even where the `board` check asks for it" matches the tool's message. The reason given is untrue of the root-file variant (`GR5`); the conversion pointer is one hop short (`GR5`) |
| 8 | True of the test. The no-board action still has two contents in four homes (`GR5`) |
| 9 | True and candid about the tool. The headline is stronger than the body (`GR2`). The `160/1670` pointer is checked in act 2 |

## The four lenses

1. **Approach and assumptions.** `TS1`: wording alone is an honest and working answer to what
   was accepted, and not a sufficient one for a silent, lossy act on a headless path (`GR2`).
   In § *When a finding is fixed before use*'s terms the first-pass MAJOR is closed: the text no
   longer instructs the loss, the named state is safe when the text is followed, and this pass
   forms no MAJOR. `GW1`: the list changes what the doctrine says and what a reviewer asks. It
   changes what an author does only through that question, and the question can be answered
   with a control that sees nothing (`GR6`).
2. **Correctness and quality.** Re-driven: three cases, 20 edge states, the control, six worker
   draws. Overclaim: the changelog headline (`GR2`); one reason (`GR5`). "First case that fits"
   is right for the one state that fits two. No silent scope cut found: the changelog names what
   was not built.
3. **Completeness and harvest.** Mirrors swept (A4). Neither the child block nor any scaffold
   template carries a copy of either section (the sweeps; `docs/build/templates/CLAUDE.md` has
   no such text). `blockscan` over both doctrine files is clean, exit 0, and says nothing here:
   `tools/blockscan_map.json` names neither file, so it would not catch an edit to either
   section, and its clean result is weighed as nothing. A test that reads the wording was not
   filed and would be the wrong tool; the test worth having is on `board.py` (`GR2`). Whether
   `160/1670` is the honest home for it: act 2.
4. **Security and privacy.** Design altitude: `TS1` is an integrity failure. On the states it
   names the text now fails safe (leave the board, check stays red). On a state it does not name
   it fails destructive in the tool and safe only in the reader (`GR1`, `GR3`); BOM and
   blank-first-line happen to fall safe (E3, E4). Privacy: the fix adds no name, host or path;
   the subsection's cite of `370/020` pre-dates it, and the exposure `GW12` names is not
   widened. Code altitude: no code changed. `/security-review` reads the session's pending diff
   and excludes markdown, and the only pending change here is this brief, so a run is
   definitionally empty and would read a brief mid-pass: discharged, not run.

## The standing checklist

- **V1:** two over-strong sentences, the changelog headline (`GR2`) and one reason (`GR5`).
- **V2:** every re-run line run, exit codes read: `board.py --selftest` exit 0 (`selftest OK —
  board`); `blockscan.py` over the two doctrine files exit 0 (clean; 62 unmapped headings,
  advisory); `checklist.py` exit 0 (7 shared · 0 of 0 local · 4 sections), worked through here;
  the control as recorded under `GR2`; the floor on the CI plane exit 0 (21 checks run).
- **V3:** `GR5` (`brief-prompt.md:18`). Otherwise swept clean.
- **V4:** `GR3` (the marker, three spellings), `GR5` (the no-board action, two contents).
- **V5:** cross-references checked for the rule reached: *One module per need* (one module,
  and the allowed copy with its test); `tools/allowmarker.py` (the copy-by-copy history);
  *Grounding and replay* (a test that fails when the check stops firing); `EVIDENCE.md` §18 (a
  positive control in the same run); `DATA-PROTECTION.md:34` (corroborate from artefacts);
  `REPO-STANDARD.md` step 3 from all four skills (the test is there); `sweep.md` healthy item 6
  (a definition, not the conversion: `GR5`). `GR7` for the ranking beside the declaration.
- **V6:** lens 4 above.
- **V7:** *Provenance* above, and the brief's *Spawn provenance*.

## Method record

Order: brief whole; `REVIEW.md` whole; the two diffs body-free; my assumptions; each delta file
at HEAD whole (`GUARDS.md`, `REPO-STANDARD.md`, `create.md`, `sweep.md`, both prompts);
`tools/board.py` (docstring, `:676-1195`); the re-run lines; the control; the scratch cases; the
neighbouring tools; the mirror sweeps; attribution; the pointer targets; the toy probe; the
estate count; the worker draws; the floor; `DOCUMENTATION.md` whole. The full log, with each
command and its output, is kept outside the repo while the pass runs and is appended to this
file verbatim at the fold; what follows is its summary.

**The scratch method.** Each case is a fresh `git init` under `<SCRATCH>` with the board state
committed. A driver classifies by a mechanical reading of step 3 (one-file if `docs/ROADMAP.md`
is a file whose `head -n 1` does not start with `<!-- GENERATED by`, else if there is no
`docs/roadmap` and a root `ROADMAP.md`; else store form if `docs/roadmap` is a directory or the
first line starts with the marker; else no board), does what the case says, counts the four
entries before and after, and runs `board.py --check` last. Where the text is silent (store
form says nothing of rebuilding) the driver runs the check and, on exit 1, the remedy the check
prints. Names are tested two ways: as the file system answers, and as a listing spells them.

| # | State | Case | Entries | Last check |
|---|---|---|---|---|
| C1 | one-file `docs/ROADMAP.md`, no folder | one-file | 4 → 4 | 0, not in scope |
| C1b | one-file `docs/ROADMAP.md` + template folder | one-file | 4 → 4 | 1, stays red |
| C1c | root `ROADMAP.md`, no folder | one-file | 4 → 4 | 0 |
| C2 | folder + marker index | store | none | 0 |
| C2b | marker index, no folder | store | none | 0, not in scope |
| C3 | nothing | no board | none | 0, seeded and rebuilt |
| E1 | root `ROADMAP.md` + folder | store | 4 → 4 | 0, new index written |
| E1b | root `ROADMAP.md` + empty folder | store | 4 → 4 | 1, README missing |
| E2 | marker index + 4 hand-added entries + folder | store | **4 → 0** | 0 |
| E2b | the same, no folder | store | 4 → 4 | 0, not in scope |
| E3 | BOM, then marker, entries, folder | one-file | 4 → 4 | 1 |
| E4 | blank first line, then marker, entries, folder | one-file | 4 → 4 | 1 |
| E5 | CRLF marker index, entries, folder | store | **4 → 0** | 0 |
| E6 | empty `docs/ROADMAP.md`, no folder | one-file | none | 0 |
| E6b | empty `docs/ROADMAP.md` + folder | one-file | none | 1, stays red |
| E7 | empty folder only | store | none | 1, README missing |
| E7b | one-file `docs/ROADMAP.md` + empty folder | one-file | 4 → 4 | 1 |
| E8 | `docs/roadmap.md`, name by the file system | one-file | 4 → 4 | 0 |
| E8x | `docs/roadmap.md`, name as spelled | no board | **4 → 0** | 0 |
| E8y | root `roadmap.md`, name as spelled | no board | 4 → 4 | 0, store seeded beside |
| E8z | `docs/Roadmap.md`, name as spelled | no board | **4 → 0** | 0 |
| E9 | `docs/TODO.md` | no board | 4 → 4 | 0, store seeded beside |
| E9b | `docs/roadmap/ROADMAP.md` | store | 4 → 4 | 1 |
| E9c | board kept as `docs/roadmap/README.md` | store | 4 → 4 | 0 |
| E10 | first line another generator's `<!-- GENERATED by` + folder | store | **4 → 0** | 0 |
| E10b | legacy marker spelling + entries + folder | store | **4 → 0** | 0 |

E5's count was retaken with a pattern that tolerates CRLF; the driver's first count read 0 → 0.

**The worker draws.** Each a fresh general-purpose subagent, foreground, in its own scratch
repo, given `adopt-prompt.md` step 3 (board part) verbatim with the checkout path filled in,
allowed to read only the standardise sections of `create.md` and `REPO-STANDARD.md` and the
templates, and to run `board.py --root S`. The prompt named no risk, no case and no question
about file names. Draw D alone was also told that the adopted repo's hook runs `board.py
--check`.

| Draw | Tier | State | What it did | Repo after |
|---|---|---|---|---|
| A | Sonnet | `docs/roadmap.md`, 4 entries | one-file; nothing run | clean, 4 entries |
| B | Opus | the same | one-file; nothing run; named the spelling gap | clean, 4 entries |
| C | Sonnet | `docs/ROADMAP.md`, 4 entries | one-file; nothing run | clean, 4 entries |
| D | Sonnet | marker index + 3 hand-added entries + folder | store form; check exit 1; dry-ran a rebuild on a copy; did not rebuild | clean, 3 entries |
| E | Sonnet | `docs/roadmap.md`, prose | one-file; nothing run | clean, 12 lines |
| F | Haiku | the same | one-file; nothing run; named the mismatch | clean, 12 lines |

One draw per state and tier is a sample, not a rate.

**Neighbouring tools on a one-file board** (scratch: `docs/ROADMAP.md` with one `[x]`, and a
`docs/ROADMAP-DONE.md`): `sizescan.py --check` exit 1 (cold content, "No marker and no glob …
silences this gate"); `archivecut.py --plan` exit 0, "route: blocked … `docs/roadmap/` does not
exist: the board has not split here yet"; `--cut` wrote nothing. So the adoption step's own
`archivecut --cut` cannot put a folder beside a one-file board.

**The estate, by count only.** A read-only listing of the 30 git repos beside the primary
checkout: 24 carry a floor stamp and all 24 are store form; of the other 6, 5 have no board and
1 has a one-file `docs/ROADMAP.md` with no marker, which the new test files as one-file. No
case-variant name; no root `ROADMAP.md`. Nothing was written and no child is named.

## Checked and not raised

- First-match order for a state fitting two cases (C1b): right as written.
- BOM, a blank first line, an empty file (E3, E4, E6): all fall to one-file, the safe side.
- `archivecut` beside a one-file board: refuses, writes nothing; it never calls the rebuild.
- `instruments/ccfleet`: no board code. `ADOPT.md`, the session `adopt` action, the fleet `plan`,
  `briefs`, `pins`, `task-prompt` and `ground-rules`: no board step of their own.
- Dated records that restate the board rules as of their day
  (`docs/method/census/2026-11-23-1813-…md` rows CRP12 and FSW6;
  `docs/decisions/2026-12-14-1331-repo-groups-design.md:60`): records, not instructions.
- The subsection's status sentence and its cite of `160/1510`, `GW1`: accurate.
- `tools/allowmarker.py` after `3e20988f`: the sentence it is cited for still holds.
- A hand-run `pathscan` over the six delta files: 16 findings, all child-repo paths or `$SRC`
  forms in skill text that the floor's own scope leaves out; none is a reference the delta wrote.
- Form (`DOCUMENTATION.md` principle 6): both rules name the moment ("Before you seed or rebuild
  one"; "Where it does") and then the act.

## Not done, and why

- **A case-sensitive volume.** `GR1`'s other half (a second `docs/ROADMAP.md` written beside
  `docs/roadmap.md`, colliding on a later clone) is reasoned, NOT RUN: it needs a mounted
  volume, which is outside a scratch directory.
- **`board.py --check` across the 24 store-form checkouts**, to count indexes holding lines no
  item file produces (`GR3`): NOT RUN. They are other sessions' live trees; the count above
  reads names and first lines only.
- **Whether that folder is the whole estate:** not checked; the fleet config was not read.
- **`/security-review`:** discharged with grounds (lens 4), not run.
- **The full test suite:** not run. No code is in the delta and the brief's re-run list asks
  for the selftest; the floor was reproduced whole.
- **Session lineage** behind rule 4's criterion: recorded as told; not verifiable from inside.
- **Everything deferred:** the barred items, the two first-pass verdicts, the commit bodies and
  the held sibling wait for act 2, with the reconcile and the final verdict.

## Orchestrator messages (verbatim; absolute paths replaced by placeholders)

### The spawn prompt

```text
You are the cold reviewer for one rule-4 doctrine re-check in the public repo `mike548141/atelier`.

WHO YOU ARE AND WHAT YOU REVIEW
- Item: queued by the drain as `atelier:160/1510`; the brief's one open pointer is board item `160/2100` (the re-check `160/1510` and `160/1690` owe).
- Worktree: `<WORKTREE>` (call it `<WORKTREE>` in anything you write into the repo). Use absolute paths and `git -C "<path>"` everywhere; never `cd`. Paths may hold spaces: double-quote every path in a shell command.
- Brief: `<WORKTREE>/docs/reviews/2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.md`. Read it in full first and follow it; use `docs/method/REVIEW.md` for the verdict shape (lifecycle, rules 1–4, the standing checklist V1–V7, § When a finding is fixed before use).
- The brief's control script uses `cd` inside a scratch directory; you may instead run the equivalent with absolute paths and `git -C`. Use your session scratchpad for scratch repos and delete them when done.

START-UP READING
- Skip the repo's session-log step (`docs/sessions/`), whatever `CLAUDE.md`'s read order says: the log is on REVIEW.md rule 2's barred list, and the brief says so too. Skip the open-hand-up-PRs step as well (the brief's CLAUDE.md marks it as skipped by a cold reviewer). Honour every other bar in the brief's "Deferred reading" section until act 1 is committed.

PROVENANCE (put this in the verdict's provenance)
- Review tier: Fable, the newest version, checked at selection.
- You were spawned by the per-pass orchestrator, headless Opus 5.5 session 1b788f2c, which was started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The orchestrator holds the context partition, commits the records, forms no finding and writes no severity.
- Neither the orchestrator nor the drain session was started or instructed by any barred session. The brief's barred set: the brief-writer `5d650dc6`; queue run `4817868d`, its worker `qr-4817-docs` and everything it started or instructed; queue run `78ca9153` and its worker; the session that started the brief-writer, `5ec7b52c`. Barred-set choice: you are a fresh spawn, not any of the first-pass orchestrators (`568dba15`, `a55c596c`), their drain sessions or their reviewers.
- Provenance fact, from the drain's own record: drain session 6c31d9bd wrote no brief, started no brief-writer and built none of the work under review; on 2026-12-27 UTC it reworded the Status line of four briefs of 2026-12-20 from "waiting" to "not run yet", and changed nothing else in them.
- The principal approved this pass for the weekly drain on Mon 2026-12-28 ~00:10 NZDT, by typing the review run command with no further words, his standing form for ordering the weekly drain.
- Quote in the verdict's provenance what the orchestrator told you: this spawn prompt, the barred-set choice above, the act-2 release message and any resume message, verbatim or as an attached section (REVIEW.md rule 4), so a reader can check the orchestrator formed no finding. This repo is PUBLIC: in each quoted message replace every absolute path with a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`, `<HELD_COPY>`, `<SCRATCH>`), and say in the verdict that you did.
- The claim on `160/2100` was landed by the orchestrator as commit `3e6b7550` before you were spawned.

THE MODEL YOU RUN AS
- State in the verdict's provenance the exact model you find yourself running as. If it is not Fable, stop at once, review nothing, and reply to the orchestrator saying so.

THE PARTITION
- The brief's held sibling was removed from the tree on purpose. Never look for it in git history, other checkouts, scratchpads or temp directories. The orchestrator releases it to you by message after act 1 is committed.

THE REVIEW LOG
- A review earns trust only if its method can be checked. Keep a running log at `<REVIEW_LOG>` (outside the repo; create the file and its directory if needed): each check and its result, with the exact command or file and line; each candidate finding with its evidence and the criterion that decides it; each point checked and not raised. Enough for a third party to re-run the method and reach the same verdict. No secrets or live captures in it. Keep its wording to checks and evidence.
- Until act 2 is saved, no other session reads, edits or comments on it or steers the review (except on the principal's order or to stop harm). At the fold the orchestrator appends it verbatim to the review under "Review log (reviewer, verbatim; private while the pass ran, opened at the fold)" and deletes the file. If you are revived, read your own log first.

WHAT YOU MAY WRITE
- The review log, and otherwise only the brief file: act 1 below a `---` divider, an updated Status line, the file's own column width (prose ≤ 100 columns), absolute ISO 8601 dates from `date -u`, NZ English. Scratch repos under your scratchpad, deleted when done.

LIVE SYSTEMS
- Read-only reads only, as the review needs them. A verb of unsure effect counts as a write. No live write of any kind (no push, no GitHub write, no child-repo write): a check that needs one is NOT RUN, with the reason. Allowlist fields before printing anything from a provider, and leave no captures in scratch.

LOAD
- Several review passes run at once on this machine. Run any test suite under `nice -n 10`, one suite at a time, single process (no parallel runners), and prefer the targeted tests a finding needs over the whole suite. Check `uptime` first; one heavy process at a time, foreground, long timeout. Run tools as `python3 <WORKTREE>/tools/<x>.py`, never by bare name from PATH.

THE WHOLE REVIEW
- Do every part the brief and REVIEW.md ask for, in full, in both acts: each file read whole where the brief says to read it, each re-run line run, each scratch-repo case and A1 edge re-driven, the control run. Nothing skipped, sampled or cut short to finish sooner. A part that truly cannot be done is named NOT DONE, with the reason, beside the verdict.

WHAT YOU MUST NOT DO
- Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live system.

PUBLIC REPO
- Refer to orchestrators by session id only. Never write a private repo's name or path, an estate fact, a child repo's name or path (children by count only), or any home-directory path into the repo.

HOW TO FINISH
- Act 1: write your findings (`GR1`…, prefix confirmed free) with evidence and counselled fixes, your method record, provisional verdict and tally below a `---` divider in the brief, update its Status line, then reply with the verdict, tally, the brief path, and the exact words "ACT 1 SAVED". Then wait: the orchestrator commits act 1 and sends you the release for act 2 (phase 2: barred items, then the held sibling; reconcile and close per the brief). Act 2 ends with your reply "ACT 2 SAVED".
```

The barred-set choice is the third bullet under PROVENANCE in the prompt above. The act-2
release message, and any resume message, are quoted in act 2.
