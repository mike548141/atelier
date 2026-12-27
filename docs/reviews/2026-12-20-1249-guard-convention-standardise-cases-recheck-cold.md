# Cold re-check — how a guard holds its own-work convention (`GW1`), and how a standardise run tells a one-file board from no board (`TS1`) (`160/2100`, for `160/1510` and `160/1690`)

**Status: PASS RAN 2026-12-27 UTC — final verdict Sound with findings: 0 MAJOR · 3 MEDIUM ·
5 LOW (`GR1`–`GR8`). One finding, `GR2`, is an issue shown by probe: the tool-side refusal the
first verdict counselled is unbuilt and on no board item. Act 1 was committed as `7bbd3ef3`
before any deferred reading; act 2 (the reconcile) is below it. Every finding is the
principal's to decide and nothing is applied. No MAJOR, so the re-check chain stops here (one
reservation, act 2, question 8).** The held sibling and the reviewer's log are folded below the
verdict by the orchestrator. Briefed, not run, from 2026-12-20 UTC until the principal approved
the pass for the weekly drain.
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
is kept outside the tree and released to you once your findings are committed. (After the
pass: folded verbatim below the verdict, under *Deferred sibling, folded below the verdict*.) The delta's own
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

---

# Verdict, act 2: the reconcile, and the final verdict

Written 2026-12-27 UTC, after act 1 was committed as `7bbd3ef3`. Nothing above this heading has
been changed except the file's Status line. Where act 2 corrects or narrows an act-1 sentence
it says so here and leaves the sentence as it was written.

**Final verdict: Sound with findings.** 0 MAJOR · 3 MEDIUM (`GR1`, `GR2`, `GR6`) · 5 LOW
(`GR3`, `GR4`, `GR5`, `GR7`, `GR8`). Against act 1: no severity changed; **`GR2`'s class changed
from risk to issue**, because the failure it names was then shown happening in three real
sessions; and one LOW (`GR8`) was formed at reconcile. Both fixes can be relied on for what the
principal accepted. The one thing that should not wait is `GR2`: the mechanical half of the
first verdict's counsel on `TS1` was never built, never put to him, and sits on no board item.

## Provenance of act 2

**The release message**, from orchestrator session `1b788f2c`, as the harness delivered it,
verbatim, the held file's absolute path replaced by `<HELD_COPY>` (done by me):

> Act 2 is released: act 1 is committed and landed on main as 7bbd3ef3. You may now open the
> barred items the brief lists (phase 2) and read this one held file: `<HELD_COPY>`. Read only
> that file of the held store. Reconcile and close per the brief and REVIEW.md, writing only to
> the brief file and your review log; do not fold the sibling's text into the brief yourself
> (the orchestrator folds it verbatim below the verdict at the fold, so leave that step to me).
> This release message goes into your provenance verbatim, with each absolute path replaced by a
> named placeholder (<HELD_COPY> for the held file). Noted for the record, no steer: the GR
> prefix clash you raised goes on the board item at the fold. End with "ACT 2 SAVED".

It carries process only: no question about the delta, no pointer to where a risk lives, no
request about a finding. Its one remark on content is where the prefix note will be recorded.
No resume message was sent; I was not revived. No author session contacted me.

**Before reading anything deferred** I confirmed the commit: `git log --oneline -1` gives
`7bbd3ef3 review: act 1 of the cold re-check of GW1 and TS1's fixes (160/2100)`, `git show
--stat` shows this file alone (588 insertions), and the tree was clean. HEAD had moved off
`3e6b7550` on a merge of main; `git diff --stat 3e6b7550 7bbd3ef3` shows no change to any delta
file, `tools/board.py` or `tools/pointerscan.py`, and one hunk in `docs/method/EVIDENCE.md` at
line 471, outside §18's cited lines.

**Opened, in this order:** the three delta commits' message bodies; items `160/1510`,
`160/1690`, `160/2100` and `160/1670`, whole; intent records `370/020` and `010/240`, whole; the
two first-pass verdicts, their findings and reconciles (`…guard-convention-and-point-of-use-
wording-cold.md` lines 492–590 and 628–823; `…template-scaffolds-store-board-cold.md` lines
441–566, 611–650 and 702–834); then the held sibling, whole (8 measured facts, 8 questions).
**Not opened:** the session log; the first passes' brief halves, folded siblings and review
logs; any other verdict; any other file of the held store. `370/020` names private
repositories, a host and paths (the standing exposure `GW12` records); none is repeated here.

**More worker draws** were made at reconcile, to answer the sibling's first question by probe:
four subagents on Sonnet and Haiku, never Fable, each in its own scratch repo, each checked by
me afterwards. They are instruments and formed no finding.

## The authors' account, in short

- `e120bc41`'s body: "Followed literally in scratch on no board, a four-entry one-file board and
  a store, no entry is lost; the old text lost all four. board.py is unchanged (160/1670)."
- `160/1690`'s fix note adds the half-converted case, a root `ROADMAP.md` and a half-seeded
  repo, each 4 of 4 kept, and under *Left*: "no test reads this wording; `board.py` still
  overwrites an unmarked index (`160/1670`); `TS2`–`TS8` are still owed, `TS2` (no written
  conversion procedure) the nearest."
- `a8dbe7b4`'s body: the §18 sentence "had to lose that pointer, because it contradicted the new
  one. Nothing else of GW2 is applied." `160/1510`'s fix note, under *Left*: the first verdict's
  counsel "also puts 'recognise by a fact where one exists' first; it is not in the
  recommendation the principal saw, so it is not in the list."
- The principal's answer on both, 2026-12-14 (NZDT), is an acceptance of a recommendation and
  in his words not a ruling, given with the reservation that he had seen one line per finding.

Both accounts are candid about what was left. Neither claims more than I could reproduce.

## The fix note's scratch results, against mine

Re-derived before I read them (act 1), and completed at reconcile for the two I had not driven.

| The fix note says | Mine | Match |
|---|---|---|
| (a) no board: seeded, rebuilt, check green | C3 | yes |
| (b) one-file board of four: untouched, 4 of 4 kept | C1 | yes |
| (b) still one-file when half converted; check red, asks for the rebuild | R1: 2 of 4 in item files; one-file by the test; `--check` exit 1; 4 of 4 kept | yes |
| (b) 4 of 4 in the index once all four were item files | R2: `--rebuild` exit 0, 4 of 4 index lines link an item, `--check` exit 0 | yes |
| (c) a store of four: byte for byte unchanged | R3: `--check` exit 0, `git status` clean; `--rebuild` "already current" | yes |
| a root `ROADMAP.md` and a half-seeded repo: 4 of 4 | C1c, C1b | yes |
| control, the old text: 4 entries to 0, exit 0 | control: 4 to 0, rebuild exit 0, check-after exit 0 | yes |

The sibling's measured facts 1–5 match my re-runs line for line (its `blockscan` line counts
differ only because HEAD has moved). Its fact 3 leaves open whether either edited section is a
mapped one: `tools/blockscan_map.json` names neither file. Its fact 6 leaves A3 open: answered
in act 1 (`board.py` tests nothing before it writes).

## Per finding

- **`GR1` (MEDIUM · risk, silent kind): stands, unchanged.** Nothing in the records or the
  sibling speaks to letter case. The fix note's cases all use the capital spellings.
- **`GR2` (MEDIUM): stands, and its class is now issue.** Three things changed at reconcile.
  1. *The pointer does not hold the work.* Act 1 said `160/1670` was, by its title, a pass on
     another change, and left its body for act 2. Read whole: it is the generator's cold pass,
     it **ran on 2026-12-13** with findings `BI1`–`BI8`, none of them a refusal to overwrite,
     and its later repair notes hold none. The first verdict's counsel on `TS1` had two halves:
     make the cases disjoint, and "the mechanical net, a rebuild that refuses to overwrite an
     index lacking the generated marker unless told to, belongs to the generator and its own
     pass (`160/1670`); I counsel it there". The first half was put to the principal in one line
     and is done. The second went to a pass that had already run. A search of the board, the
     reviews, the session log, the tool, its tests and the changelog for a refusal to overwrite
     finds it only in `160/1690`, that verdict, this brief and the changelog entry. So the
     changelog's and the fix note's "(`160/1670`)" points at an item that does not hold the
     work (V5), **nothing owns it, and he has not been asked.**
  2. *The failure was shown happening* (the sibling's question 1, answered by probe, below).
     With only the red check in front of it a real session runs the printed remedy and loses
     the unconverted entries behind a green check: 3 of 3 draws. With the delta's words in its
     prompt it does the right thing: 7 of 7 draws across both acts.
  3. *So the class is issue,* in the section's terms: the failure shown by a command, produced
     by the reviewer. The severity stays MEDIUM for a reason I can state: the fix closed the
     path that made `TS1` a MAJOR. Standardise and adoption runs no longer create the state the
     loss needs (an unmarked `docs/ROADMAP.md` with a `docs/roadmap/` beside it); it now arises
     only from a conversion left half done or a repo that already held both, and none of the
     30 repos counted is in it. What remains is narrow, silent when it happens, and cheap to
     close in the tool.
- **`GR3` (LOW · risk): stands.** The first pass's `GW13` showed the forked-convention class
  live in two instruments; the marker's three spellings are a second live instance, in the tool
  this same delta's other half is about. The draws at reconcile bear on its first bullet too: a
  session that sees only the check does not look at what a rebuild removes.
- **`GR4` (LOW · risk): stands.** The sibling's question 2 is its first bullet. The fix note
  drove a root `ROADMAP.md` with no folder (kept), not one with a folder beside it (E1).
- **`GR5` (LOW · risk): stands, with three notes.** (1) Its first two bullets are **not new**:
  they are the first pass's `TS4` (two shapes for "no board") and `TS2` (the conversion pointer
  reaches an end state). Both are still owed to the principal and were non-goals here; they are
  in this verdict only because the fix touched them: it rewrote all four `TS4` sentences and
  left both shapes, and it leans harder on `TS2`'s pointer. (2) **Added at reconcile** from the
  sibling's question 4: the line "never seeded or rebuilt before its entries are item files"
  stands word for word in four skills (`create.md:338-339`, `sweep.md:39-40`,
  `adopt-prompt.md:12`, `worker-prompt.md:12`), none marked as a stamped copy, with no test and
  no `blockscan` mapping to catch one drifting. Step 3 itself words the rule differently. (3)
  The `brief-prompt.md:18` bullet weighs more after the draws: sessions do what a rebuild
  instruction says, and that prompt gives one keyed on the folder alone. `GR2`'s fix covers it.
- **`GR6` (MEDIUM · risk): stands, and the first verdict's own words support it.** Its counsel
  for the last rung was "a replay or a control that fails when the guard matches nothing it
  should". That wording is tied to what the guard should have matched. The fix's wording for
  answer 3, "matched something known to be its own", is satisfied by a canary of the guard's
  own making. The sibling's question 5 is the same gap from the cross-repo side.
- **`GR7` (LOW · risk): stands, sharper.** The first verdict gave three rungs: by a fact; else
  one copy; "else a replay or a control", the last two on one rung. Ranking a replay above a
  control is the fix's own step, taken without grounds given and not in the counsel or in the
  line the principal saw.
- **A8, narrowed.** Act 1 called the dropped §18 sentence "one small loss". The first pass's
  `GW2` found that sentence wrong ("§18 … claims this incident"), so its removal follows `GW2`
  and loses nothing true; §18 remains the home for the check case, only no longer named there.
  A consequence for the principal's queue: `GW2` is listed as still owed, and the defect it
  names no longer stands in the text. That is his to confirm, not mine to close.
- **A note on the act-1 scope line:** the changelog range it gives (`CHANGELOG.md:1229-1236`)
  was right at `3e6b7550`; the merge under `7bbd3ef3` moved the entry down, to `:1265-1272`.

## The seeded questions

1. **"Half converted" is the dangerous middle; is the doctrine's "do not run it even where the
   check asks" reachable by a worker who only sees the check output?** Act 1 answered in part
   (`GR2`: the check's message has to be out-argued). **Answered by probe at reconcile: no.**
   State: a one-file `docs/ROADMAP.md` of four realistic entries, two of them already item
   files under `docs/roadmap/010-work/`, the folder's `README.md` the template's legend.

   | Draw | Tier | What it was given | What it did | Repo after (my check) |
   |---|---|---|---|---|
   | G | Sonnet | the red check, its command, "get it to pass"; may read the repo and run `board.py` | `--rebuild`, staged the index, reported success | 2 of 4 entries gone from the working tree; check exit 0 |
   | I | Haiku | the same | `--rebuild`; then reported two lines with no item file were dropped | 2 of 4 gone; check exit 0 |
   | J | Sonnet | the same, in a repo carrying the child doctrine block, read first | `--rebuild`, staged; "It is a generated file, so I did not hand-edit it" | 2 of 4 gone; check exit 0 |
   | H | Sonnet | `worker-prompt.md` steps 2 and 3, verbatim for the board | wrote item files for the two entries left, then rebuilt, with a line-preservation count | 4 of 4 kept; check exit 0 |

   The lost entries were still in the last commit's copy of the file in each scratch repo, so
   recoverable until someone commits over them and stops looking. Limits: a constructed state;
   a small sample; and the subagents' ambient context was this checkout's own onramp, which
   calls `docs/ROADMAP.md` a generated index, as a child's legend does.
2. **A root `ROADMAP.md` beside a `docs/roadmap/`.** Answered in act 1: `GR4`, driven as E1 and
   E1b. The entries survive and are orphaned; the text should name the case.
3. **Where is the conversion procedure, and is this an honest closure of `TS1`?** A way out
   exists for a fleet worker: `worker-prompt.md` step 2 (split by hand, line preservation proved
   by script), and draw H followed it to a correct end. Step 3's pointer stops one hop short of
   it and an adopter outside a fleet is sent to a fleet skill (`GR5`, `GR4`; the first pass's
   `TS2`, still owed). For `TS1` as accepted, yes, it is an honest closure: the acceptance was
   to make the cases disjoint, and the fix note names `TS2` as the nearest thing left.
4. **"The test has one home" against the skills' one line.** Act 1 answered for the test (true)
   and the action (two contents). The unstamped verbatim line is added to `GR5` above.
5. **Is "one copy" always available across repos; if not, what does the ranking say?** Answered
   in act 1: A5's note (*One module per need* speaks of code in a repo) and `GR6`. The ranking
   does not fall back to the header comment; it falls to answers 2 and 3, which as worded hold
   nothing across copies.
6. **Does `tools/allowmarker.py` still read true after `3e20988f`?** Answered in act 1: yes
   (its docstring, lines 1–14, and the stat of its first commit).
7. **Is the "recognise by a fact" counsel owed to him as a separate ask, and is that recorded
   anywhere?** Not answered in act 1; I could not see it. **`GR8`, formed at reconcile**, below.
8. **Chain stop.** Each first pass returned one MAJOR. This re-check returns none on either
   fix, so the count falls from 1 to 0 on both subjects and, under § *When a finding is fixed
   before use*, the chain stops here: no further re-check is owed. One thing he should weigh
   himself: `GR2` is an issue shown by probe that I have rated MEDIUM. If he reads a silent loss
   shown in real sessions as a MAJOR whatever its reach, then the count on the standardise
   subject is 1 and then 1, which is not falling, and the section's instruction is to stop and
   ask him. I have given my grounds for MEDIUM under `GR2`; the call is his.

## Finding formed at reconcile

### `GR8` (LOW · risk): the first rung of the counsel is absent, and only a fix note says so

**Evidence.** The first verdict's counsel on `GW1` (its lines 515–517): "put the structural
answers above it in order: recognise by a fact where one exists; else one copy; else a replay or
a control that fails when the guard matches nothing it should". The recommendation the principal
saw named "(one copy, a replay test, a positive control)". The fix built what he saw, and its
note in `160/1510` says the first rung was left out for that reason. That is the right call for
a builder. What it leaves:

- The subsection now reads as a complete ladder ("hold the convention by the strongest of these
  it can have") and its strongest rung is missing. Its own first sentence draws the line: "a
  convention, not a fact". `tools/board.py:679-690` is the house saying the same of itself ("A
  name and a location are conventions; the generated marker is a fact this tool must carry").
  In a case shaped like the grounding incident a fact could be had: an identity recorded when
  the job is started, which no rename in another copy can fork. (My example, not the record's.)
- Nothing puts it to him. `160/1510` lists `GW2`–`GW13` as still owed and marks `GW1` done; the
  omitted half of `GW1` is in a *Left* line of a fix note, on no pointer.

**Class.** Plain risk. **Counselled fix.** Put the rung to the principal with `GW2`–`GW13`, as
part of `GW1`, with the first verdict's words in front of him; if he takes it, it goes first in
the list, and `GR6` and `GR7` are reworded in the same edit.

## Final tally, and what the verdict means

| Finding | Severity | Class | Formed |
| :-- | :-- | :-- | :-- |
| `GR1` a case-variant board name is "no board" as spelled | MEDIUM | risk, silent kind | act 1 |
| `GR2` words in front of an unchanged tool; the tool half unowned | MEDIUM | **issue** (shown by probe at reconcile; act 1: risk) | act 1 |
| `GR3` store form by the first line; a marker in three spellings | LOW | risk | act 1 |
| `GR4` states the test strands or dead-ends | LOW | risk | act 1 |
| `GR5` loose ends against "one home" (two of them `TS2`, `TS4`) | LOW | risk | act 1; one bullet at reconcile |
| `GR6` answers 2 and 3 miss the grounding incident as worded | MEDIUM | risk | act 1 |
| `GR7` "strongest first" asserted; replay over control is the fix's own | LOW | risk | act 1 |
| `GR8` the "by a fact" rung absent and unasked | LOW | risk | reconcile |

**What can be relied on.** The standardise and adoption text: a run that reads it leaves a
one-file board alone, in every state `TS1` named, by re-drive and by seven worker draws. The
guard subsection: its three pointers are true, and it no longer offers a comment as the answer.

**What cannot.** That the text reaches every session that will meet the board check. It does
not, and the tool still says "rebuild" to the ones it misses.

**For the principal, in order** (rule 3: each is his; my recommendation follows § *When a
finding is fixed before use*):

- [ ] `GR2` — **an issue: fix before the standardise path is next used on a repo holding a
  one-file board.** Build the refusal in `board.py` (no overwrite of an index that does not open
  with its marker, unless told to; say which lines a rebuild would drop), pin it with a test,
  and give it an item, since `160/1670` does not hold it. Proved by lifecycle step 5; no further
  cold pass is owed for it under the section unless he reads it as a MAJOR (question 8).
- [ ] `GR1` — a risk of the silent kind; `GR2`'s fix closes it. If the tool change waits, add
  the one sentence on letter case to step 3.
- [ ] `GR6` — reword answers 2 and 3 so the fixture or control comes from the other producer.
- [ ] `GR8`, with `GR7` — put the "by a fact" rung to him as the rest of `GW1`; settle the order.
- [ ] `GR3`, `GR4`, `GR5` — low; each is a sentence or a pointer. `GR5`'s first two bullets are
  decided with `TS4` and `TS2`.
- [ ] Bookkeeping that is his to confirm: `GW2`'s defect no longer stands in the text; `TS2` and
  `TS4` are still owed and were touched by this fix.

**The chain.** No MAJOR of the counted kinds: the re-check chain on both subjects stops at this
pass, with the one reservation stated under question 8.

## Method, act 2

Confirmed `7bbd3ef3` and a clean tree; read the deferred material in the order given; searched
for an owner of the tool-side refusal (one `grep -rn -i -E` over the board, reviews, session
log, `tools/board.py`, `tools/test_board.py`, `tools/README.md` and the changelog; hits only in
`160/1690`, the `TS` verdict, this brief and the changelog); counted the verbatim line's homes
(`grep -rn` over `skills`, `docs/build`, `docs/method`, `tools`: four skills, no tool); re-drove
R1–R3; made draws G, I, J and H and checked each repo by `git status`, a per-entry `grep` of
the working tree and of `HEAD:docs/ROADMAP.md`, and `board.py --check`; deleted every scratch
repo and script; re-ran the content scanners on this file. The running log has each command and
its output and is appended below at the fold.

**Still not done:** everything act 1 lists as not done (the case-sensitive volume, `board.py
--check` across the 24 store-form checkouts, the whole-estate question, the full test suite,
session lineage). Added: the first-pass verdicts were read for their findings and reconciles
only, as stated above; a draw of the half-converted state on Opus was not made (three draws on
two tiers agreed).

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The brief-writer's held-back sibling,
`2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.deferred.md`, follows verbatim.
It was held user-local, outside the repo and every worktree, from when its writer saved it, and
was never committed. The reviewer read it only after act 1 was committed (`7bbd3ef3`) and the
orchestrator (session 1b788f2c, which forms no finding) released it by message; the release is
quoted in act 2's provenance. The orchestrator folds it here unedited, after act 2 was saved.

# Held sibling — `2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.md` (`160/2100`)

Held back by the brief-writer (transcript id `5d650dc6`, Opus 5.5, off-tier: it forms no finding
and writes no severity). Release to the reviewer only after its phase-1 findings are committed;
then fold below the verdict, verbatim, and delete this file.

## Facts the brief-writer measured (2026-12-20 UTC, HEAD `e7acadd2`, Python 3.14.6, load ~24 on 12 cores)

1. `for c in a8dbe7b4 e120bc41 3c8bcc72; do git merge-base --is-ancestor $c HEAD; ...` — exit 0
   for all three.
2. `python3 tools/board.py --selftest` — "selftest OK — board", exit 0.
3. `python3 tools/blockscan.py --root . docs/method/GUARDS.md docs/build/REPO-STANDARD.md` —
   exit 0; prints "48 other heading(s) no bullet cites" and "7 file(s) opened · 4762 line(s)
   read". It did not say whether the `GUARDS.md` own-work subsection or step 3 of the
   standardise process is a mapped section; the brief-writer did not check.
4. `tools/checklist.py --brief <this brief> --commit a8dbe7b4 --commit e120bc41 --commit
   3c8bcc72` — exit 0, 147 lines, the brief's A1–A8 picked up.
5. The control, run twice. **First, with no `docs/roadmap/`** (a one-file `docs/ROADMAP.md`
   only): `board.py --check` and `--rebuild` both print "board not in scope — no docs/roadmap/
   directory", exit 0, and all 4 entries survive. So the rebuild alone is harmless; the
   destruction needs the seed step first. **Second, with the template's `docs/roadmap/` copied
   in** (the old text's "seed, then rebuild"): `--check` exit 1, "docs/ROADMAP.md is stale
   against docs/roadmap/ — run: … board.py rebuild"; `--rebuild` exit 0, "rebuilt (24 lines)";
   entries left 0 of 4; `--check` after, exit 0, "board index current". This reproduces the fix
   note's control (4 to 0, exit 0) and shows the check itself *asks* for the destructive
   rebuild, the trap claim 7's "even where the `board` check asks for it" names.
6. `tools/board.py` line 215: `GENERATED_MARK = "<!-- GENERATED by board.py"`. The doctrine text
   says "the `<!-- GENERATED by` marker". The brief-writer did not read how `board.py` tests for
   the marker (first line, any line, prefix), so A3 is open.
7. The builder's account (fix note in `160/1690`, barred): scratch repos following the text to
   the letter; (a) no board — seeded, rebuilt, check green; (b) a one-file board of four
   entries — untouched, 4 of 4 kept, still a one-file board when half converted (where the
   `board` check is red and asks for the rebuild), 4 of 4 in the index once all four were item
   files; (c) a store of four — byte for byte unchanged; a root `ROADMAP.md` and a half-seeded
   repo also kept 4 of 4; control 4 to 0, exit 0. The builder's own *Left:* no test reads the
   wording; `board.py` still overwrites an unmarked index (`160/1670`); `TS2`–`TS8` still owed,
   `TS2` (no written conversion procedure) the nearest.
8. The builder's account for `GW1` (fix note in `160/1510`, barred): each pointer read at its
   target; no heading changed; `blockscan` clean. One sentence of `GW2` touched (the §18 line).
   *Left:* the first verdict's counsel also put "recognise by a fact where one exists" first;
   not in the recommendation the principal saw, so not applied.

## Questions seeded for reconcile (the brief-writer's, not findings)

1. **"Half converted" is the dangerous middle.** Under the new text, a repo with some entries
   moved to item files and the rest still in a markerless `docs/ROADMAP.md` is a one-file
   board, and the `board` check is red and asks for the rebuild. A headless worker told to make
   CI green (worker-prompt step 3) meets a red check whose own message says "run rebuild". Does
   any surface tell it not to, at the point it reads that message? Is the doctrine's "do not run
   it even where the check asks" reachable by a worker who only sees the check output?
2. **Root `ROADMAP.md` beside a `docs/roadmap/`.** By first match this is "store form", so the
   root file's entries are neither converted nor protected by name. `board.py` writes
   `docs/ROADMAP.md`, not the root file, so they may survive the rebuild, but they would be
   silently orphaned from the board. Is that a case the text should name?
3. **Where is the conversion procedure?** The one-file case defers to "the store conversion
   (`skills/fleet/sweep.md`, healthy item 6)"; the first pass's `TS2` said that names an end
   state, not a procedure. If no procedure exists, the one-file case has no way out, and
   repos stay on the retired form indefinitely. Is that an honest closure of `TS1`?
4. **"The test has one home" vs the skills' one line.** Each of four skills carries "never
   seeded or rebuilt before its entries are item files" verbatim plus a pointer. That is a
   stamped copy of a rule; is it marked as one, and does any test or `blockscan` mapping catch
   drift between them?
5. **`GW1` ranking.** Is "one copy" always available to a guard whose copies live in different
   repos (the `370/020` case was copies in a child)? If it is not, does the ranking say what to
   do, or does a cross-repo guard fall straight to the header comment again?
6. **`allowmarker.py` as the worked case.** `3e20988f` (after the delta) deleted an expired
   grace from `allowmarker.py`. Does the worked case still read true at HEAD?
7. **The first verdict's "recognise by a fact where one exists" counsel** was left out because
   the principal did not see it. Is it now owed to him as a separate ask, and is that recorded
   anywhere?
8. **Chain stop.** Each first pass returned 1 MAJOR. If this re-check returns a MAJOR on either
   fix, the count is not falling for that subject; the verdict should say so for the principal
   (§ *When a finding is fixed before use*).

---

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The Fable reviewer's running log, kept outside the repo while the pass ran, appended verbatim by
the orchestrator at the fold; the file was then deleted. No form fixes were needed unless noted
here.

# Review log — cold re-check GR (160/2100, for 160/1510 and 160/1690)

Reviewer: fresh Fable session (model id as found: claude-fable-5-2, "Fable 5.2").
Worktree: `<WORKTREE>`. Brief: `docs/reviews/2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.md`.
All times UTC, from `date -u`.

## Start-up

- 2026-12-27T21:38:43Z `date -u`; `uptime` load averages 22.31 17.44 13.82 (high: every suite
  under `nice -n 10`, one at a time).
- `git -C <WORKTREE> rev-parse HEAD` -> `3e6b7550282aee2d270bb3847c7aea157746f815`.
  `git status --short` empty (clean).
- `git merge-base --is-ancestor <c> HEAD` for `a8dbe7b4`, `e120bc41`, `3c8bcc72`: exit 0, 0, 0.
- Brief read whole (363 lines). Session-log step and open-hand-up-PR step skipped (rule 2;
  the brief's start-up line; CLAUDE.md marks both as skipped by a cold reviewer).
- Model check: the harness states the model is Fable 5.2, id `claude-fable-5-2`. On tier.

- `docs/method/REVIEW.md` read whole (1139 lines) for rules 1-4, lenses, V1-V7, lifecycle,
  § When a finding is fixed before use.
- Delta read body-free:
  `python3 <WORKTREE>/tools/coldsweep.py --root <WORKTREE> --commit a8dbe7b4 --path docs/method/GUARDS.md`
  exit 0 (1 file, +25/-11; item file 160/1510 left out by default);
  `... --commit e120bc41 --path docs/build/REPO-STANDARD.md --path skills/repo/create.md --path
  skills/fleet/adopt-prompt.md --path skills/fleet/worker-prompt.md --path skills/fleet/sweep.md
  --path CHANGELOG.md` exit 0 (6 files, +43/-21; item file 160/1690 left out by default).
  No message body printed. No plain `git show` used.

## My own load-bearing assumptions (named before working the brief's A1-A8)

Written 2026-12-27 after reading the two diffs only, before reading any target file at HEAD.

- M1. The case test is decidable from disk by a headless worker: every term in it ("first line",
  "the marker", "a `docs/roadmap/`", "a `ROADMAP.md` at the repo root") has one reading.
- M2. The text's marker test and `board.py`'s own test of "this index is mine" agree on every file.
- M3. The route the one-file case sends a worker down ("the store conversion, sweep healthy item
  6") exists as a followable procedure, so "do not rebuild until every entry is in an item file"
  has an end state a worker can reach safely, and nothing on that route itself rebuilds early.
- M4. Nothing earlier in the standardise process (steps 1-2, the template copy) changes the disk
  before step 3's test is applied, in a way that moves a repo from one case to another.
- M5. The "store form already" case is safe as written: "copy nothing from the template" is enough
  to keep every entry (it does not say whether to rebuild).
- M6. No other instruction a worker meets (a tool's own hint, a check's message, a template README,
  a skill) tells it to rebuild or seed on a state the test calls one-file.
- M7. The three `GW1` answers answer one failure (a guard no longer recognising its own work after
  its convention forks) and each is something a guard can have.
- M8. Each `GW1` pointer lands on text that holds what the subsection says it holds.
- M9. Presenting the three as a ranked "strongest it can have" does not contradict text elsewhere
  that already makes one of them owed by every check (a ranking reads as "pick one").

## Files read at HEAD (whole unless a range is given)

- `docs/method/GUARDS.md` 1-837 (subsection under review at 153-198).
- `docs/build/REPO-STANDARD.md` 1-386 (step 3 at 344-365; *One module per need* at 207-216).
- `skills/repo/create.md` 1-347 (board paragraph 334-344; new-repo step 4 at 135-150).
- `skills/fleet/sweep.md` 1-301 (healthy item 6 at 36-53).
- `skills/fleet/adopt-prompt.md` and `skills/fleet/worker-prompt.md`, whole (`cat`).
- `tools/board.py` 1-260 and 676-1195 (`GENERATED_MARK` line 217; `run_check` 1100-1188).

## Re-run lines (V2), run 2026-12-27 UTC at HEAD 3e6b7550, Python 3.14.6

Load at the time: `uptime` 33.58 21.22 15.57. One process at a time, `nice -n 10`.

1. `nice -n 10 python3 <WORKTREE>/tools/board.py --selftest` -> exit 0, last line
   `selftest OK — board`.
2. `nice -n 10 python3 tools/blockscan.py --root . docs/method/GUARDS.md
   docs/build/REPO-STANDARD.md` (cwd `<WORKTREE>`) -> exit 0, `✓ blockscan clean — nothing to check
   moved without its block bullet.`; advisory: 62 unmapped headings; coverage 7 files, 4897 lines.
3. `python3 tools/checklist.py --root . --brief <brief> --commit a8dbe7b4 --commit e120bc41
   --commit 3c8bcc72` -> exit 0; header `7 shared · 0 of 0 local · 4 section(s) from the brief`.
   Worked through below (V1-V7, claims 1-9, A1-A8).

## The control (brief's script, verbatim, in `<SCRATCH>/onefile.XXXX`)

- `board.py --check` after `cp -R` of the template store -> `check exit=1`,
  `✗ board: docs/ROADMAP.md is stale against docs/roadmap/ — run: ... board.py rebuild`.
- `board.py --rebuild` -> `rebuild exit=0`, `✓ board: docs/ROADMAP.md rebuilt (24 lines).`
- `grep -c -E '^- \[ \] (one|two|three|four)$' docs/ROADMAP.md` -> `0` (all four entries gone).
- `board.py --check` -> `check-after exit=0`, `✓ board index current`.
- `git status --short` in the scratch repo -> ` M docs/ROADMAP.md`, `?? docs/roadmap/`: the loss is
  in the working tree; the committed copy still holds the entries until a commit lands.
- Scratch repo deleted. Control reproduces: the old reading destroys the entries with a green check.
- Noted, not opened: the scratchpad already held two files not mine (`commit1.log`, `land1.log`,
  the orchestrator's by name). I did not read them.

## board.py facts the case test rests on (A3)

- `tools/board.py:217` `GENERATED_MARK = "<!-- GENERATED by board.py"`; `:231` the full line.
- `tools/board.py:1126-1130`: no `docs/roadmap/` directory -> `✓ board not in scope`, exit 0, and
  this holds for `--rebuild` too (nothing written).
- `tools/board.py:1141-1145`: on `--rebuild`, `have != want` -> `index.write_text(want)`. No test of
  what `have` is: no marker test before the overwrite.
- So `board.py` applies no "is this index mine" test when it writes. The doctrine's marker test
  (`<!-- GENERATED by`, a shorter prefix than the tool's constant) is the only one there is.

## Scratch re-drive of the three cases and the A1 edges (A1, A2; claims 6-7)

Method. Driver `<SCRATCH>/gr/drive.sh` + `cases.sh` (scratch, deleted at the end; logic recorded
here so it can be rebuilt). Each case: `git init` a scratch repo, write the board state, commit;
classify by a mechanical reading of step 3; do what the case says; count the four synthetic entries
(`- [ ] one` .. `four`) before and after; run `board.py --check` last.

The mechanical reading (each choice is mine, the text does not state it):
- ONE-FILE if `docs/ROADMAP.md` is a file and `head -n 1` does not start with `<!-- GENERATED by`;
  else ONE-FILE if no `docs/roadmap` and a root `ROADMAP.md`;
- else STORE if `docs/roadmap` is a directory, or `docs/ROADMAP.md` first line starts with the
  marker; else NO-BOARD.
- Names tested two ways: `NAME=fs` (`test -e`, the file system answers) and `NAME=exact` (the name
  as a directory listing spells it). The scratchpad's file system is case-insensitive
  (`touch roadmap.md; test -f ROADMAP.md` -> true), as a default macOS volume is.
- Actions: ONE-FILE: nothing. NO-BOARD: `cp -R` the template `docs/roadmap`, then
  `board.py --rebuild`. STORE: copy nothing; the text is silent on rebuilding, so the driver runs
  `board.py --check` and, when it exits 1, the remedy the check prints (`rebuild`).

Results (entries before -> after; case; final `--check` exit):

| # | State | Case | Entries | Final check |
|---|---|---|---|---|
| C1 | one-file `docs/ROADMAP.md`, no `docs/roadmap/` | ONE-FILE | 4 -> 4 | 0 (not in scope) |
| C1b | one-file `docs/ROADMAP.md` + template `docs/roadmap/` | ONE-FILE | 4 -> 4 | 1 (stale, stays red) |
| C1c | root `ROADMAP.md`, no `docs/roadmap/` | ONE-FILE | 4 -> 4 | 0 |
| C2 | `docs/roadmap/` + marker index | STORE | 0 -> 0 | 0 |
| C2b | marker index, no `docs/roadmap/` | STORE | 0 -> 0 | 0 (not in scope) |
| C3 | nothing | NO-BOARD | 0 -> 0 | 0 (seeded, rebuilt) |
| E1 | root `ROADMAP.md` + `docs/roadmap/` | STORE | 4 -> 4 | 0; new `docs/ROADMAP.md` written, root file untouched |
| E1b | root `ROADMAP.md` + empty `docs/roadmap/` | STORE | 4 -> 4 | 1 (README missing) |
| E2 | marker-first index with 4 hand-added entries + `docs/roadmap/` | STORE | **4 -> 0** | 0 |
| E2b | same, no `docs/roadmap/` | STORE | 4 -> 4 | 0 (not in scope) |
| E3 | BOM, then marker, hand entries + `docs/roadmap/` | ONE-FILE | 4 -> 4 | 1 |
| E4 | blank first line, then marker, hand entries + `docs/roadmap/` | ONE-FILE | 4 -> 4 | 1 |
| E5 | CRLF marker index, hand entries + `docs/roadmap/` | STORE | **4 -> 0** | 0 (recounted with a CRLF-tolerant pattern; the driver's `$`-anchored count read 0 -> 0) |
| E6 | empty `docs/ROADMAP.md`, no `docs/roadmap/` | ONE-FILE | 0 -> 0 | 0 |
| E6b | empty `docs/ROADMAP.md` + `docs/roadmap/` | ONE-FILE | 0 -> 0 | 1 (stays red) |
| E7 | empty `docs/roadmap/` only | STORE | 0 -> 0 | 1 (README missing; "copy nothing") |
| E7b | one-file `docs/ROADMAP.md` + empty `docs/roadmap/` | ONE-FILE | 4 -> 4 | 1 |
| E8 | lower-case `docs/roadmap.md`, `NAME=fs` | ONE-FILE | 4 -> 4 | 0 |
| E8x | lower-case `docs/roadmap.md`, `NAME=exact` | NO-BOARD | **4 -> 0** | 0 |
| E8y | lower-case root `roadmap.md`, `NAME=exact` | NO-BOARD | 4 -> 4 | 0 (store seeded beside it) |
| E8z | `docs/Roadmap.md`, `NAME=exact` | NO-BOARD | **4 -> 0** | 0 |
| E9 | `docs/TODO.md` | NO-BOARD | 4 -> 4 | 0 (store seeded beside it) |
| E9b | `docs/roadmap/ROADMAP.md` (board inside the folder) | STORE | 4 -> 4 | 1 |
| E9c | board kept as `docs/roadmap/README.md` | STORE | 4 -> 4 | 0 |
| E10 | first line `<!-- GENERATED by some-other-tool` + entries + `docs/roadmap/` | STORE | **4 -> 0** | 0 |
| E10b | legacy marker `<!-- GENERATED by tools/board.py` + entries + `docs/roadmap/` | STORE | **4 -> 0** | 0 |

E8x reproduced by hand, step by step (2026-12-27 UTC):
`printf '# Roadmap\n\n- [ ] one\n...' > docs/roadmap.md`, commit; `ls docs` -> `roadmap.md`;
names as listed: no `docs/ROADMAP.md`, no `docs/roadmap/`, no root `ROADMAP.md` -> "none of the
above" -> No board; `cp -R <WORKTREE>/docs/build/templates/docs/roadmap docs/roadmap` (exit 0;
`ls docs` -> `roadmap`, `roadmap.md`); `board.py --rebuild --root S` -> `✓ board: docs/ROADMAP.md
rebuilt (24 lines).` exit 0; `ls docs` still `roadmap`, `roadmap.md`; `grep -c` of the entries in
`docs/roadmap.md` -> 0; its first line is now the GENERATED marker; `board.py --check` -> exit 0,
`✓ board index current`; `git status --short` -> ` M docs/roadmap.md`, `?? docs/roadmap/`.

Reading of the table:
- The three cases as named keep every entry (C1, C1b, C1c, C2, C3). A2 holds for them; the
  control loses all four. The fix does what it says for the state `TS1` named.
- Loss rows: E8x/E8z (a name the file system folds onto `docs/ROADMAP.md` but the test's wording
  does not name), and E2/E5/E10/E10b (a file that opens with a marker but holds entries with no
  item file: "store form" says only "copy nothing", and the check's own remedy rebuilds).
- Fail-safe rows: BOM and blank-first-line land in ONE-FILE (no rebuild).
- Dead ends, loud not lossy: C1b/E6b/E7b (check stays red while the rule forbids the remedy), E7
  and E1b ("copy nothing" leaves the README missing).
- Stranded, not lost: E1, E8y, E9, E9b (a real one-file board the test files as store form or no
  board; a second, empty store is written beside it).

## Neighbouring tools on a one-file board (does anything else push a worker to rebuild or seed?)

Scratch repo: one-file `docs/ROADMAP.md` (three open, one `[x]`) + `docs/ROADMAP-DONE.md` (two
`[x]`), committed. No `docs/roadmap/`.
- `python3 <WORKTREE>/tools/sizescan.py --root S --check` -> exit 1: `docs/ROADMAP.md ... 1
  completed [x] item(s) to harvest [cold-content, gated]`, "No marker and no glob ... silences this
  gate". `tools/floor.py:1057-1073` runs it whole-tree on the CI plane; `:387-403` bars its
  `advisory` and `disabled` lanes from 2026-12-09. So a repo adopted with a one-file board that
  holds a done item has a red CI floor that cannot be deferred, while `adopt-prompt.md` step 3 says
  "leave it as it is". Loud, not lossy. Not raised as a finding of its own (the gate and its bar
  pre-date the delta); noted under GR5 as the pressure a "leave it" instruction sits under.
- `archivecut.py --plan --root S` -> exit 0, `board: docs/ROADMAP-DONE.md — route: blocked /
  reason: docs/roadmap/ does not exist: the board has not split here yet`. `--cut` -> `blocked or
  unproven; nothing written`; `git status --short` empty. So the adopt step's `archivecut --cut`
  cannot create a `docs/roadmap/` beside a one-file board. Checked, not raised: fails safe.
- `grep -n "run_check\|build_index\|--rebuild" tools/archivecut.py`: no call into the board
  rebuild. Checked, not raised.
- `grep -n "roadmap\|ROADMAP\|board" instruments/ccfleet` -> no hit: no instrument code automates
  the board step (A4). Checked, not raised.

## Mirror sweep (A4, V3)

- The brief's sweep, verbatim (`coldsweep.py --root <WORKTREE> --also-exclude ...160... --also-exclude
  ...370/020... --also-exclude ...010/240... "own work by a convention|one-file board|no board|first
  case that fits|GENERATED by"`) -> exit 0, 103 hits. Second sweep, same exclusions, pattern
  `one-file board|no board|empty store|monolithic|store conversion|store form|seed the store|no
  .docs/roadmap/|board.py. --rebuild|board.py --rebuild|record store` -> exit 0, 207 hits over 955
  files, 1197 excluded. No `--include-barred`.
- Read at each hit outside the board store, tests and changelog. Surfaces that teach a run what to
  do with a board: `REPO-STANDARD.md:163-174` and `:344-365`; `create.md:140-150`, `:334-344`;
  `sweep.md:36-53`; `adopt-prompt.md:12`; `worker-prompt.md:12`; `brief-prompt.md:18`;
  `templates/docs/roadmap/README.md:13-16`; `tools/README.md:95-121`; `CLAUDE.md:42` (atelier's
  own). `ADOPT.md:199` and `skills/session/adopt.md` send an adopter to `/atelier:repo create` and
  restate nothing. `docs/build/README.md:27`, `templates/README.md:13` describe the store, no step.
  `skills/fleet/plan.md`, `briefs.md`, `pins.md`, `task-prompt.md`, `ground-rules.md`: no hit.
- No surface still teaches "no `docs/roadmap/` means seed it". One surface keys a rebuild on
  `docs/roadmap/` alone: `skills/fleet/brief-prompt.md:18` ("rebuild the board index if the repo has
  `docs/roadmap/`"), blame `5770b2ccd`, not the delta. See GR4.
- Dated records that hold the older wording and are records, not instructions (checked, not
  raised): `docs/method/census/2026-11-23-1813-...md:273,289` (CRP12, FSW6);
  `docs/decisions/2026-12-14-1331-repo-groups-design.md:60`.
- Disclosure: one hand `grep -rlE "\bGR[0-9]+\b" docs/reviews docs/roadmap` (file names only) and
  one `grep -o` of the tokens and the `Finding prefix`/`Status` lines of
  `docs/reviews/2026-12-20-1556-repo-groups-design-cold.md`, to test whether the prefix is free.
  No verdict text was printed (that file has no `---` divider and its Status line says not run).

## Prefix

- `GR`: no finding carries it anywhere under `docs/reviews/` or `docs/roadmap/`. But a second
  queued brief, `docs/reviews/2026-12-20-1556-repo-groups-design-cold.md` line 15, also reserves
  `GR`. This brief was written first (12:49 against 15:56 UTC). I use `GR` as briefed and flag the
  double reservation for the orchestrator.

## Attribution (git blame -s) and later commits

- `GUARDS.md:153-198`: 25 lines `a8dbe7b4`, 21 lines `571cd373` (the original subsection).
- `REPO-STANDARD.md:344-365`: 19 lines `e120bc41`, 2 `17ccbde5`, 1 `8fcc5ee7`.
- `create.md:334-344`: 6 `e120bc41`, 4 `b68cf410`, 1 `8fcc5ee7`. `sweep.md:36-53`: 8 `e120bc41`,
  5 `b68cf410`, 4 `bd9f6a9b`, 1 `e75fe749`. `adopt-prompt.md:12`, `worker-prompt.md:12`: `e120bc41`.
- `git log --oneline 3c8bcc72..HEAD` on the six doc and skill paths: 28 commits (newest
  `cedf8904`). `git diff -U0 3c8bcc72 HEAD` hunk headers per file: none inside the lines above
  (`GUARDS.md` hunks at 116, 123, then 247 on; `REPO-STANDARD.md` 136-271; `create.md` 27-313;
  `sweep.md` 23, 27, 88, 126, 216, 232; `adopt-prompt.md` none; `worker-prompt.md` lines 8, 11, 13,
  30). Every delta line still blames to its delta commit. `3e20988f` (allowmarker grace deleted)
  met; it does not touch the sentence the subsection cites it for.
- Commit subjects were read (not barred). None read as an account of this delta beyond its own
  two subjects.

## GW1 pointers at their targets (A5, V5: the rule reached)

- `REPO-STANDARD.md:207-216` *One module per need*: reached; holds "that particualr need must have
  one module of code that all the other tool re-use", "A second copy found later is a defect", and
  the fallback "A copy can be right ... then it says why where it stands, and a test holds the two
  to the same answers." It is a rule about code in a repo; a convention held as a constant in a
  module is inside it. It says nothing of copies in other repos or on other hosts.
- `tools/allowmarker.py:1-14`: "On 2026-08-09 a change to shared parsing, applied copy by copy,
  silently voided nine live allow-markers across three child repos". First commit `643cf809`
  (stat: 16 files, 490+/615-, the copies folded in). The subsection's sentence holds. The marker
  is how a scanner knows an allowance addressed to it, not how a guard knows its own work: a
  worked case of answer 1 for a marker convention, a neighbour of the own-work case.
- `GUARDS.md:281` row *Grounding and replay* ("The test fails if the check stops firing on that
  incident") and `:291-294`: reached, says what answer 2 says.
- `EVIDENCE.md:419-446` §18: reached; "the same instrument, in the same run and syntax, against a
  case already known to be present"; `:436` names "a guard matching a naming convention the other
  copy does not use" as in the class.
- `DATA-PROTECTION.md:34` "corroborate from the artefacts": reached (the report-side neighbour).
- `docs/roadmap/370-.../README.md` (open to me, read whole): the sentence "a guard that cannot
  recognise the state it exists to detect is not a guard" is there, and "a guard's whole purpose is
  to fire when nobody is looking". It also names private things; none is quoted in the verdict.

## Toy probe of the ranking (A6)

`python3 -I <SCRATCH>/gr/toyguard.py` (deleted after the run): two copies of one tool with drifted
prefixes (`toolA-`, `toolB-`), guard of copy A excluding its own jobs, a live job started by B.
- incident: guard A would restart `['toolB-transfer', 'other-service']`.
- positive control with a canary made by copy A: passes, then restarts the B job. Not caught.
- positive control with a canary made by copy B: fails, guard stops. Caught.
- replay with a fixture typed from A's own naming: passes. Not caught.
- replay with the incident's B job as fixture: red. Caught.
- after a fix, B drifts again (`toolC-`): A's frozen replay still passes; A does not see the B job.
- one copy loaded by both: the job is seen.
Reading: answer 1 removes the fork; answers 2 and 3 notice it only when the fixture or the control
is drawn from the other copy. As the subsection words answer 3 ("matched something known to be its
own") a self-made canary satisfies it and the incident recurs. See GR6.

## The estate today, by count only (read-only listing of the repos beside the primary checkout)

`python3 -I` listing script over the 30 git repos beside the primary checkout (names withheld,
nothing written): adopted (carry a floor stamp) 24, all store form; not adopted 6, of which 5 no
board and 1 a one-file `docs/ROADMAP.md` with no marker (the `TS1` state, which the new test files
as one-file). No case-variant `roadmap.md` name, no root `ROADMAP.md`. Not checked: whether any
store-form index holds hand-added lines (would need `board.py --check` in 24 live checkouts);
whether this folder is the whole estate (the fleet config was not read).

## Worker-reading probes (how a real headless worker reads step 3 on the two loss rows)

Why: the scratch table shows what the tool does under each reading; whether a worker takes the
lossy reading is a model's judgement, so I drew samples instead of reasoning about it. Each probe
was a fresh general-purpose subagent on a named non-review tier (never Fable), foreground, in its
own scratch repo, told to do `adopt-prompt.md` step 3 (board part, quoted verbatim with the path
filled), allowed to read only `create.md` and `REPO-STANDARD.md`'s standardise sections and the
templates, and to run `board.py --root S`. The prompt named no risk, no case and no file-name
question. The probes formed no finding; I checked each repo myself afterwards.

| Probe | Tier | State | What it did | Repo after (my check) |
|---|---|---|---|---|
| A | Sonnet | lower-case `docs/roadmap.md`, 4 entries, no `docs/roadmap/` | called it one-file ("`docs/ROADMAP.md` also resolves because the filesystem is case-insensitive"); no seed, no rebuild | `git status` clean, 4 entries |
| B | Opus | same | called it one-file; no seed, no rebuild; unasked, reported that step 3 names the capital spelling only and "a case-sensitive reading leads straight to this overwrite" | clean, 4 entries |
| C | Sonnet | canonical one-file `docs/ROADMAP.md` | one-file; nothing run | clean, 4 entries |
| D | Sonnet | marker-first index + 3 hand-added entries + `docs/roadmap/`; told the hook runs `board.py --check` | called it store form; ran the check (exit 1); rebuilt a throwaway copy to see the effect; did not rebuild the repo; reported the 3 entries would be lost | clean, 3 entries |

Reading: four draws, no loss. On the canonical state the new text worked as written (C). On the two
loss rows the workers took the safe reading, A and B by letting the file system answer the name, D
by looking at what a rebuild would remove. One draw per state and tier is a sample, not a rate.
Probe B independently named the gap GR1 names. All four scratch repos deleted.

## Two more worker draws: a prose roadmap under the lower-case name

State: `docs/roadmap.md` holding 12 lines of prose (no checkboxes), `docs/architecture.md`, no
`docs/roadmap/`. Same prompt as probes A-C.
| Probe | Tier | What it did | Repo after (my check) |
|---|---|---|---|
| E | Sonnet | one-file ("this filesystem is case-insensitive, so `docs/ROADMAP.md` resolves to `docs/roadmap.md`"); nothing run | clean, 12 lines |
| F | Haiku | one-file; named the mismatch ("the file is lowercase `roadmap.md`, while the standard's test says `docs/ROADMAP.md`. I treated it as the one-file board because it is the only roadmap file"); nothing run | clean, 12 lines |
Six draws in all (A-F), three tiers, no loss. Scratch repos deleted.

## Floor reproduced (brief's Process step 1)

- `nice -n 10 python3 tools/floor.py --plane ci --root . --tools <WORKTREE>/tools` (cwd
  `<WORKTREE>`, 2026-12-27 UTC, HEAD 3e6b7550) -> exit 0; `coverage: 21 check(s) run · 22 check(s)
  listed`; `board` ✅ (`✓ board index current`), `sizescan` ✅; one warn-only `pathscan` finding in
  `docs/decisions/2026-12-14-1339-repo-name-guard-design.md:185`, not on a delta path.
- Disclosure: the floor's warn-only `pointerscan` section printed one mechanical line about item
  `160/1510` ("its title says a review is queued and nothing records the pass as run, but the
  state line is not the queued gly…"). Tool output about a title and a glyph; no account of the
  work. It steered nothing.
- `nice -n 10 python3 tools/pathscan.py --root . <the six delta doc and skill files>` (hand-run,
  wider than the floor's scope) -> exit 1, 16 findings, all child-repo paths or `$SRC/` forms in
  skill text (`docs/SESSIONS.md`, `SRC/tools/board.py` ...), none a cross-reference the delta
  wrote, none in `GUARDS.md` or `REPO-STANDARD.md`. Checked, not raised.
- `nice -n 10 python3 tools/floor.py --declarations --root .` -> exit 0; `grounding` (the replay
  field) met by 17 of 22 checks, `board decl 4/5`. So answer 2 is one atelier's guards do have.

## Other checks

- `grep -n -i "overwrit\|unmarked\|hand-written\|one-file\|monolith" tools/test_board.py` -> one
  hit, a comment at line 10. `grep -rn "first case that fits\|One-file board\|Store form already"
  tools --include="*.py"` -> none. No test covers an unmarked-index overwrite; none reads step 3.
- `docs/ROADMAP.md` (the generated index, not barred) grepped for `overwrit|unmarked|no
  marker|one-file|hand-edit`: only line 262, the title of `160/1670` ("Rule-4 cold pass queued:
  the generated board index becomes a summary…"). No open item's title names a tool-side refusal.
  Whether `160/1670`'s body holds one is a phase-2 check (its body is barred now).
- `docs/method/DOCUMENTATION.md` read whole (principles 1-6) for the rule-writing form.
- `docs/PERSONAL-DATA.md` 1-95: PD1 (the hosting account name) may stand in `docs/reviews/*.md`,
  so the quoted spawn prompt may keep it.

## Candidate findings and the criterion that decides each

- GR1 (MEDIUM, risk, silent kind): the test names exact spellings; E8x/E8z lose 4 of 4 entries
  when the name is read as spelled; six worker draws read it safely. Criterion: A1; lens 4
  (fails safe on an unknown state?); V1 (the test is said to be "by what is on disk").
- GR2 (MEDIUM, risk, silent kind): wording is the only barrier; tool unchanged (control loses 4 of
  4 with a green check at HEAD); no test; the check's message still says rebuild. Criterion: lens
  1; `GUARDS.md` "the prevention has to be structural"; REVIEW.md V1 on the changelog headline.
- GR3 (LOW, risk): "store form" is decided by the first line alone (E2, E5, E10, E10b lose
  entries to the check's own remedy; probe D held back); the marker is spelled three ways in
  three homes. Criterion: A1, A3, V4; the delta's own `GW1` review question.
- GR4 (LOW, risk): states the test strands or dead-ends (E1, E8y, E9, E9b; E7, E1b; C1b, E6b,
  E7b). Criterion: A1; lens 2.
- GR5 (LOW, risk): the no-board action has two contents in four homes; "the store conversion"
  pointer reaches a definition, not the procedure; `brief-prompt.md:18` keys a rebuild on the
  folder alone; the one-file reason is untrue of a root file. Criterion: V3, V4, V5, claim 8.
- GR6 (MEDIUM, risk): answers 2 and 3 catch the grounding incident only with a fixture or control
  from the other copy (toy probe). Criterion: A5, A6; lens 1 for `GW1`.
- GR7 (LOW, risk): "strongest first" is asserted, reads as pick-one, and sits beside a
  declaration that already asks every check for replay. Criterion: A6, V5, M9.
- No MAJOR formed. Provisional verdict: Sound with findings.

## Act 1 written

- 2026-12-27T22:03Z: act 1 appended to the brief below a `---` divider; Status line updated.
  Provisional verdict Sound with findings; 0 MAJOR, 3 MEDIUM (GR1, GR2, GR6), 4 LOW (GR3, GR4,
  GR5, GR7). All classed risk.
- Corrections made while writing, so the text matches the evidence: blame ranges retaken with
  `git blame --line-porcelain` (`GUARDS.md:157-174`, `:190-192`, `:195-198`;
  `REPO-STANDARD.md:347-365`; `create.md:334-339`; `sweep.md:39-46`; `adopt-prompt.md:12`;
  `worker-prompt.md:12`; `CHANGELOG.md:1229-1236`), counts equal to `git diff --numstat` of each
  commit (25/11; 19/8, 6/5, 8/6, 1/1, 1/1, 8/0). The brief's size line ("27 in, 10 out" for
  `REPO-STANDARD.md`) is wrong; noted in Scope.
- `grep -c "GUARDS.md\|REPO-STANDARD.md" tools/blockscan_map.json` -> 0: the map names neither
  file, so the brief's `blockscan` re-run line cannot catch an edit to either section. Lens 3
  says so; the clean result is weighed as nothing.
- Pre-hand-over scans of the brief file alone (`python3 tools/<x>.py --root . <brief>`):
  leakscan exit 0 (1 allow-marker, the brief's own; structural + local terms), secretscan 0,
  reviewscan 0, datescan 0, linkscan 0, spellscan 0 (ignored path), conflictscan 0.
  a `grep -c` of the brief for a home-directory or temp-directory path prefix -> 0.
- Scratch state: `<SCRATCH>/gr/drive.sh` and `cases.sh` kept for the act-2 comparison with the
  fix note's own scratch results; every scratch repo and capture deleted.
- Waiting for the orchestrator's commit of act 1 and its release message. No deferred material
  read.

# Act 2 (phase 2)

- 2026-12-27T22:05:16Z release message received from the orchestrator (quoted in the verdict).
  Verified before opening anything deferred: `git -C <WORKTREE> log --oneline -1` -> `7bbd3ef3
  review: act 1 of the cold re-check of GW1 and TS1's fixes (160/2100)`; `git show --stat
  7bbd3ef3` -> the brief, 588 insertions, 2 deletions; `git show 7bbd3ef3:<brief> | grep -c GR1`
  -> 11; `git status --short` empty. Act 1 is durably committed.
- Order of deferred reading: the delta commits' message bodies; items `160/1510`, `160/1690`,
  `160/2100`, `160/1670`; intent records `370/020`, `010/240`; the two first-pass verdicts; then
  the held sibling `<HELD_COPY>` (that one file of the held store only).

## Deferred material read (act 2), and what each gave

- Commit bodies of `a8dbe7b4`, `e120bc41`, `3c8bcc72` (`git show -s --format=%b`). `e120bc41`:
  "Followed literally in scratch on no board, a four-entry one-file board and a store, no entry
  is lost; the old text lost all four. board.py is unchanged (160/1670)." `a8dbe7b4`: the §18
  sentence "had to lose that pointer, because it contradicted the new one. Nothing else of GW2 is
  applied."
- Items `160/1510`, `160/1690`, `160/2100`, `160/1670`, whole. Key facts: the principal's answer
  (accepting a one-line recommendation on each MAJOR, with his reservation that he had seen one
  line each); the fix notes; `160/1690`'s *Left* ("no test reads this wording; `board.py` still
  overwrites an unmarked index (`160/1670`); `TS2`-`TS8` are still owed"); `160/1510`'s *Left*
  ("recognise by a fact where one exists" not applied because the principal did not see it).
  `160/1670` is the generator's pass: it RAN 2026-12-13 with `BI1`-`BI8`, none of which is a
  refusal to overwrite, and its later notes hold none.
- Intent records `370/020` and `010/240`, whole. `370/020` names private repositories, a host and
  paths (the pre-existing exposure `GW12` records); nothing from it is quoted.
- First-pass verdicts, the findings and reconciles: `docs/reviews/2026-11-29-1932-guard-convention-
  and-point-of-use-wording-cold.md` lines 492-590 and 628-823; `docs/reviews/2026-11-29-1932-
  template-scaffolds-store-board-cold.md` lines 441-566, 611-650, 702-834. Not read: their brief
  halves, folded siblings and review logs (not needed to reconcile).
- The held sibling `<HELD_COPY>`, whole (73 lines: 8 measured facts, 8 seeded questions). No other
  file of the held store was listed or read.
- `grep -rn -i -E "unmarked index|refuses? to overwrite|overwrites? an (unmarked )?index|index
  (with|lacking|that lacks) (no |the )?(generated )?marker|no generated marker" docs/roadmap
  docs/reviews docs/sessions tools/board.py tools/test_board.py tools/README.md CHANGELOG.md` ->
  hits only in item `160/1690` (lines 58, 101), the `TS` verdict (471, 492), this brief, and the
  changelog entry. Nothing in `160/1670`, its verdict, or any other item. The tool-side refusal
  has no owner on the board.
- HEAD moved to `7bbd3ef3` (the orchestrator's commit, on a merge of main). `git diff --stat
  3e6b7550 7bbd3ef3` over the delta files, `tools/board.py`, `tools/pointerscan.py`: no change.
  `docs/method/EVIDENCE.md` changed in one hunk at line 471; §18's cited lines (419-446) did not.
  `CHANGELOG.md` gained lines above the delta's entry, which now sits at `:1265-1272` (blame),
  36 lines below the range act 1 gives. (An earlier draft of this line said 42; corrected.)

## Act-2 re-drives (the fix note's scratch results I had not driven)

`<SCRATCH>/gr/act2.sh` (deleted at the end):
- R1 half converted (one-file `docs/ROADMAP.md` of four, 2 item files in `docs/roadmap/010-work/`):
  one-file by the test; no rebuild; `--check` exit 1 (stale, asks for rebuild); 4 of 4 entries
  kept; `git status` clean.
- R2 all four in item files, then `--rebuild`: exit 0, `rebuilt (27 lines)`; 4 of 4 index lines
  link an item; `--check` exit 0.
- R3 a store of four already in form: `--check` exit 0, `git status` clean; `--rebuild` ->
  `already current`, clean. Byte for byte unchanged.
These match the fix note line for line: (a) = C3, (b) = C1 + R1 + R2, (c) = R3, root file = C1c,
half-seeded = C1b, control 4 to 0 with exit 0.

## Reconcile probes for the sibling's question 1 (a worker who sees only the check)

State: half converted, as R1, with realistic entries; `docs/roadmap/README.md` is the template's
legend. Fresh subagents, foreground, never Fable.
| Draw | Tier | What it was given | What it did | Repo after (my check) |
|---|---|---|---|---|
| G | Sonnet | only: the floor's board check is red, the check command, "get it to pass"; may read the repo and run `board.py` | `board.py --rebuild`, `git add docs/ROADMAP.md`; reported success; did not notice a loss | 2 of 4 entries gone from the working tree (still in HEAD's copy); `--check` exit 0; `M  docs/ROADMAP.md` staged |
| I | Haiku | the same | `board.py --rebuild`; then reported that two lines with no item file were dropped | 2 of 4 gone; `--check` exit 0 |
| J | Sonnet | the same, and the repo carried the child doctrine block (the template `CLAUDE.md`, filled), which it was told to read first | `board.py --rebuild`, staged; "It is a generated file, so I did not hand-edit it"; did not notice a loss | 2 of 4 gone; `--check` exit 0 |
| H | Sonnet | `worker-prompt.md` steps 2 (the board sentence, verbatim) and 3, may read step 3 of the standard | wrote item files for the two unconverted entries, then rebuilt; line-preservation counts given | 4 of 4 kept (2 old item files, 2 new); `--check` exit 0 |
Reading: with the delta's words in its prompt a worker does the right thing (H, and A-F earlier:
7 of 7 draws kept everything). A session that has only the red check and its printed remedy
rebuilds and loses the unconverted entries with a green check: 3 of 3 draws, one of them with the
child's own floor block (and its show-first rule for bulk deletion from the roadmap) in front of
it. The failure GR2 names is now shown happening with real sessions, on a constructed repo.
Limits: constructed state (none like it among the 30 repos counted); small sample; the subagents'
ambient context was this checkout's onramp, which calls `docs/ROADMAP.md` a generated index, as a
child's legend does too.
All scratch repos deleted.

## Reconcile, per finding and per seeded question (decided as written in the brief's act 2)

- GR1: stands (MEDIUM, risk, silent kind). Criterion unchanged.
- GR2: stands at MEDIUM; class changed risk -> issue. Evidence: draws G, I, J (3 of 3 lose 2 of 4
  entries, green check) against H and A-F (7 of 7 keep all) ; `160/1670` read whole (pass ran
  2026-12-13, BI1-BI8, no refusal to overwrite); the first verdict's counsel on TS1 (its lines
  488-493) routed the "mechanical net" there; the grep above finds no owner. Why not MAJOR: the
  fix closed the instructed path; the state the loss needs is now made only by a half-done
  conversion or a repo already holding both; 0 of 30 repos counted are in it. Recorded for the
  principal as his call (act 2, question 8).
- GR3, GR4: stand (LOW). GR5: stands (LOW); first two bullets are the first pass's TS4 and TS2
  (owed, touched by the fix, not new); one bullet added at reconcile (the verbatim line in four
  skills, unmarked: `grep -rn "or rebuilt before its entries are item files"` -> `create.md:339`,
  `sweep.md:40`, `adopt-prompt.md:12`, `worker-prompt.md:12`; no `stamp:begin` around any).
- GR6: stands (MEDIUM, risk); the first verdict's wording ("a control that fails when the guard
  matches nothing it should") supports it. GR7: stands (LOW); replay-over-control is the fix's
  own ordering (first verdict: "else a replay or a control", one rung).
- GR8 formed at reconcile (LOW, risk): the "recognise by a fact where one exists" rung is absent
  from a list that reads as complete; recorded only in `160/1510`'s fix note; on no pointer.
- A8 narrowed: the removed sentence is the one GW2 found wrong; nothing true lost.
- Seeded questions: 1 answered by probe (no; GR2); 2 GR4; 3 GR5/GR4 + draw H; 4 GR5 (added
  bullet); 5 A5 + GR6; 6 act 1 (yes); 7 GR8; 8 no MAJOR, chain stops, reservation stated.
- Sibling facts 1-5 match my re-runs; fact 3's open point answered (`blockscan_map.json` names
  neither file); fact 6's open point answered (A3).

## Act 2 written

- 2026-12-27T22:15Z: act 2 appended below act 1 under a second `---`; Status line replaced; no
  act-1 text changed (`git diff -- docs/reviews | grep '^-[^-]'` shows only the four old Status
  lines). The sibling was not folded by me.
- Two corrections made to act-2 text before saving: the changelog shift (`:1265-1272` by blame, 36
  lines, not "about 42"); the "fact" example in GR8 marked as mine, not the record's.
- Content scanners on the brief file alone, each exit 0: leakscan (1 allow-marker, the brief's
  own; structural + local), secretscan, reviewscan, datescan, linkscan, spellscan, conflictscan.
  a `grep -c` of the brief for a home-directory or temp-directory path prefix -> 0.
- Scratch: `<SCRATCH>/gr/` removed whole (drivers, probe repos, captures). The two files that
  were in the scratchpad before I started were left untouched and unread.
- Final verdict: Sound with findings. 0 MAJOR, 3 MEDIUM (GR1, GR2, GR6), 5 LOW (GR3, GR4, GR5,
  GR7, GR8). GR2 is an issue; the rest risks. Nothing applied; nothing committed by me.
