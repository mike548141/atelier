# Cold review — a dated `ci-off` lets `floorfleet` show a child ruled off, not red (`160/2050`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2050-rule-4-cold-pass-queued-floorfleet-ruled-off.md`
**Status:** VERDICT WRITTEN, 2026-12-13 — PASS-WITH-FINDINGS, 0 MAJOR (2 MODERATE, 5 minor, 5
notes); acts 1 and 2 below. Twelve findings wait on the principal's rulings (rule 3).

Briefed 2026-12-06 UTC by a headless Opus 5.5 brief-writer (transcript `18565124`), started by a
fleet health sweep (orchestrator session `5ceec9c9`), writing this brief only. Fable-gated: it
runs only in a drain the principal approves.

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4. The change adds
a new lowering form to `GUARDS.md`'s table of lowerings: a declaration a child writes takes its
row out of the estate conformance job's red. A gate's exemption is doctrine by function
(`skills/review/brief.md`: "a skill, template, schema or gate counts"), so findings are
recorded and the principal rules on them (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Where it can run:** any checkout of this repo holding the delta. No live system is written;
see *Live reads* for the one optional read.
**Size of this pass:** medium: one commit, about 610 lines added across seven files, most of it
in `tools/floorfleet.py` and `tools/test_floorfleet.py`, read against the row model
(`ChildFloor.ok`, `.green`, the run states) and the config reader it extends. It is never
thinned to fit a budget.
**Finding prefix:** `CO` (`CO1`, `CO2`, …).
**Runs beside:** nothing. No open pass on `floorfleet` exists; earlier passes on it are closed
and barred to you (see *Deferred reading*).

## Spawn provenance

- **Author of the work under review:** queue run `3649656e` (`atelier-8f`, Opus 5.5
  orchestrating an Opus 5.5 worker, principal-opened by `/atelier:work run`) built and landed
  the change (`7e7b2ef6`, 2026-12-05 UTC) and queued this pass (`bbc5e575`) without taking it.
  The item it closes, `320/1010`, was filed as a hand-up from a child repo's work run.
- **Who wrote this brief:** headless brief-writer `18565124` (Opus 5.5, messaging name
  `atelier-bc`), started by the fleet health sweep's orchestrator `5ceec9c9`. Neither wrote any
  part of the subject. **Off-tier for review, disclosed: the brief-writer forms no finding and
  writes no severity**, ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `3649656e`, its worker and everything it
  started or instructed; whatever session filed the `320/1010` hand-up; `18565124` (this
  brief's writer) and `5ceec9c9`, which started it, with every brief-writer that sweep started.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its
  orchestrator: the item number, a quotation of the item's first line, the house rules for
  writing a brief and where the held sibling goes. It carried no framing of the subject. No
  author session contacted the brief-writer.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): the
  queue pointer `160/2050` whole (its questions for the pass, moved into the held sibling); the
  intent record `320/1010` whole (the hand-up is open to you, the done note and bar answers are
  held back); the landing commit `7e7b2ef6` read with plain `git show`, body included; one
  recent brief, its sibling, its pointer and its session file, for house form. Its harness also
  loaded user-level and repo instruction files, which hold private context this brief does not
  carry. The lens prompts below were written after reading the pointer's questions and overlap
  them; weigh them as possibly framed. Everything evaluative the brief-writer formed is in the
  held sibling.

## What the work is

One commit on `main`:

| Commit | Subject | In scope |
|---|---|---|
| `7e7b2ef6` | `floorfleet: read a dated ci-off ruling as ruled-off, not red` | `tools/floorfleet.py`, `tools/test_floorfleet.py`, `tools/floor.py` (docstring only), `tools/README.md`, `docs/method/GUARDS.md`, `docs/build/templates/CONTRIBUTING.md`, `CHANGELOG.md` |

First confirm the tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 7e7b2ef6 HEAD || echo MISSING
python3 tools/coldsweep.py --root . --commit 7e7b2ef6
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff,
and reading is atomic (rule 1). `coldsweep` leaves the board store and the session log out by
default; do not name the queue pointer or the intent record with `--path`. When briefed (at
`24384d0e`), no later commit had touched an in-scope code or doctrine file. Judge the code as it
stands at your HEAD.

**What it was built against.** The hand-up's incident and suggestion, open to you as the top of
the intent record (see *Deferred reading* for where to stop); `floorfleet`'s row model as it
stood (`ChildFloor.ok` is conformance, `.green` adds the run; every run state but `passing` is
red, `unknown` included); its planes (local, `--remote`, `--from-github` through the contents
API, `--status`); the existing dated lowerings in `GUARDS.md`'s table (`advisory`, `disabled`,
`320/800`'s optional `review-by`); and the precedent the hand-up cites, `pinned` ("fine if
deliberate; check that it still is"). The estate's scheduled conformance job that motivated the
change runs outside this repo; atelier's own CI runs only `floorfleet.py --selftest`
(`.github/workflows/ci.yml`).

## The claims the work makes

Extracted from the `floorfleet.py` docstring (RULED OFF), `tools/README.md`, the template, the
`GUARDS.md` row and the `CHANGELOG.md` entry, not evaluated. They are the author's claims to
test, not settled scope. Name your own load-bearing assumptions first (lens 1).

- A child declares `"ci-off": {why, ruled, review-by, covers}` in its own `.atelier-floor.json`,
  read through the same plane and file as the rest of its row; under `--from-github` no
  workflow is needed to read it.
- A valid, in-date declaration covering every red the row reads shows the row `⏸️ ruled-off`
  with both dates, never ✅, lists it under *RULED OFF*, and does not red `--check` with or
  without `--status`. `--json` carries `ruled_off` and the `ci_off_*` fields, matching the exit
  code.
- It fails closed: no declaration, an unknown key, no `why`, a `ruled` or `review-by` that is
  not a real date, a `ruled` after the run's UTC date, a `review-by` before `ruled`, an empty
  or non-list `covers`, or a passed `review-by` leaves the row exactly as red as before, with a
  🔴 line saying which.
- `covers` takes only `absent`, `actions-off`, `no-runs`, `unregistered`; a red state the row
  reads that `covers` does not name stays red; `failing`, `behind`, `no-result`, `running`,
  `unknown` and `vendored` can never be covered.
- The parent can never be ruled off its own board.
- `floor.py` ignores the key; no check runs differently.
- With no declaration anywhere, `holds` is exactly `green`/`ok`: nothing that relied on the
  old exit code changes.
- Tests in both directions: each accidental shape stays red at the property, render and
  `main --check` levels, and a valid declaration holds, including a child with no workflow.

## Scope

The widest the work admits: whether a child-written exemption is the right answer to the
hand-up at all, the design of the key, the code, the tests, the docs and template text, and its
behaviour on a real estate run. The lenses organise it; they do not bound it. Anything not named
a non-goal is in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** `floorfleet`'s row model, planes and run-state reading as landed before this
commit, except where this change relies on them or alters how they behave; the children's own
declarations (each child adds its own, in its own session).

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Among the places to look: that a declaration a child writes in its own repo is the right
   carrier for a ruling only the principal can make, and what, if anything, ties the two; that
   "dated" constrains anything when `review-by` has no ceiling; that the four coverable states
   are exactly the "CI not running" class and no state that means "ran and something is wrong"
   can reach `covers`; that a non-red row named in its own section stays visible enough that the
   control does not decay into a list nobody reads (the state `115/140` named, which the hand-up
   cites); and whether `GUARDS.md`'s table is the right home and its row agrees with the
   others' rules.
2. **Correctness & quality.** Drive the real functions, do not reason about them. Construct
   declarations and rows that should stay red and try to get `holds` to return True: every
   malformed shape (types, extra keys, whitespace-only `why`, dates like `2026-02-30`,
   `2026-1-1`, a datetime string, `ruled` equal to the run date and one day after under UTC
   versus the machine's local date, `review-by` equal to the run date), duplicate or mixed-case
   `covers` entries, a row whose conformance state is not wired for a reason other than the
   four, a row red on both conformance and run, a `pinned` or `vendored` row, the parent row
   with a valid declaration. Then the too-tight direction: a genuinely ruled-off child with no
   workflow (`absent` with `unregistered`), and one with Actions switched off read with and
   without the Administration permission, and confirm each holds with the `covers` the docs tell
   it to write. Check the board text, the *RULED OFF* section, the summary lines and `--json`
   agree with the exit code in every case, and that a declaration which has stopped counting is
   never quiet. Check the tests red on each way the lowering can be wrong (`REVIEW.md` § *A
   narrowing is judged both ways*), including with the narrowing undone elsewhere while its form
   stays.
3. **Completeness / harvest.** Every plane that reads `.atelier-floor.json` (local working tree,
   `--remote`, `--from-github`): which revision of the file each one reads, and whether a
   declaration can count on a plane where it is not on the child's default branch. Every text
   that now describes `ci-off` or the job's exit codes: the `floorfleet.py` docstring and
   `--help`, `floor.py`'s docstring, `tools/README.md`, the CONTRIBUTING template,
   `GUARDS.md`'s table, `CHANGELOG.md`, and any doctrine on dated lowerings or the conformance
   job that should now mention it and does not (V3, V4, V5). Whether the template text invites a
   child to declare one without a ruling. Whether the hand-up's two cases (a ruled Actions-off,
   and a new child with no workflow by choice) are both closed.
4. **Security & privacy**, mandatory. The failure direction is an accidental or unauthorised
   CI-off reading non-red, so treat the declaration as the authz surface: who can write it, on
   which branch, and whether the principal's ruling is checked anywhere or only asserted. The
   tool parses JSON a child wrote and prints its `why` into the board and the job log: check
   what a crafted value can do to that output (terminal control sequences, very long or
   multi-line text, a `why` that forges a ✅ line or a summary line). This repo is public:
   confirm the diff, docs, template and commit subject name no private repo, host, client,
   person or estate fact (`docs/PERSONAL-DATA.md`), and that the template's example invites no
   one to put private detail in a public child's `why`. Aim `/security-review` at the in-scope
   Python diff where it can reach it, as the floor under this lens, not a discharge of it; its
   markdown exclusion makes it blind to the docs and template. Never run it with this brief
   dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, 2026-12-06 04:26–04:36 UTC at
`24384d0e`, from the repo root unless the line says otherwise, on Python 3.14.6, with other
sessions live on the machine. Check `uptime` first.

```
cd tools && python3 -m unittest test_floorfleet test_allowmarker test_report test_templates
cd tools && python3 -m unittest test_floorfleet.RuledOffTest
cd tools && python3 -m unittest test_floor
python3 tools/floorfleet.py --selftest
```

Observed: `test_floorfleet` 158 OK (19.8 s), of which `RuledOffTest` 25 OK; `test_allowmarker`
98 OK, `test_report` 112 OK, `test_templates` 58 OK, `test_floor` 294 OK (345 s, a loaded
machine); the `floorfleet` selftest ok (0 failures). These match the counts the authoring run
recorded. Its own claim of tests "in both directions" is a claim: re-derive it by undoing the
lowering (make `ruled_off` always False) and forcing it on (always True), and record which tests
red each way.

**Live reads:** optional, read-only. A `floorfleet --status` run against an estate checkout you
control would show the lowering on real rows; if you use one, quote nothing from its output in
the verdict beyond a row's class (this repo is public), and name no child. Synthetic fixtures,
as the test file builds, are enough to close every lens. **Live writes:** none, NOT RUN and not
owed. Never add a declaration to a real child.

## House rules for this run

- **Live systems:** none written. No push beyond the orchestrator's own landing of the records,
  no write to GitHub.
- **Never print a secret** or any personal data; this repo is PUBLIC. Quote no secret, email
  address, home path, private repo name or estate fact.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file, your
  review log and throwaway probe files in your scratchpad. Other sessions and passes are live on
  this machine: touch nothing outside your worktree and scratchpad.
- One heavy process at a time, foreground, with a long timeout (`test_floor` takes minutes).
- This pass is pending while you run it: anything you write to a pointer or a commit subject
  before act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English.
- Review deep, not fast: a finding needs a probe, a constructed case or a re-derived count
  behind it, and says whether it is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a
  finding is fixed before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever
your spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway,
disclose what. Do not run `ccopen` at start-up: it prints session-file names.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every
prior verdict and brief in `docs/reviews/` other than this file (earlier `floorfleet` passes
included), every item under `docs/roadmap/160-doctrine-review-owed/` beyond its title (the queue
pointer carries the author's questions for the pass), the message bodies of `7e7b2ef6` and of
`bbc5e575` (which closed `320/1010` and queued this pass), and, in the intent record

- `docs/roadmap/320-child-filed-findings-via-pointing-up/1010-hand-up-conformance-job-cannot-record-a-ruled-actions-off.md`

everything from its `✅ **Done` paragraph on (the author's account and bar answers). Above that
line, the hand-up's incident, class and suggestion are open to you and are the intent you judge
against. The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a
title. Do not read the authoring session's transcript.

**This brief's held sibling is not in the tree.** Its file name is
`2026-12-06-0424-floorfleet-ci-off-ruled-off-cold.deferred.md`. Whoever orchestrates the pass
holds it outside the repo and every worktree and releases it to you only after your act 1 is
committed; by count it holds 5 questions, 7 facts of the author's account and 8 observations of
the brief-writer's. Never look for it in git history, other checkouts, scratchpads or temporary
directories. Run by hand with no orchestrator, you open it yourself, as a deliberate second act,
after act 1 is committed, and disclose when.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/1010-hand-up-conformance-job-cannot-record-a-ruled-actions-off.md \
  --also-exclude docs/ROADMAP.md \
  "ci-off|ruled-off|ruled_off|CI_OFF|red_states|holds\("
```

The second exclusion bars the whole intent record from the sweep; read its open part above the
`✅ **Done` line by hand, stopping there. `--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first: the re-run lines. Work the lenses and your own
assumptions. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier and the model you find yourself running as, any orchestrator with
its spawn prompt, what you read, the UTC day, the HEAD you pinned), per-lens answers, each
constructed declaration or row with the exact probe and whether `holds` returned True, V1–V7
each answered or discharged with grounds, each load-bearing assumption damaged or confirmed with
its probe, findings with stable IDs (prefix `CO`), severities (MAJOR / MODERATE / minor / note)
and the *reproduced* / *risk* label, an overall PASS / PASS-WITH-FINDINGS / FAIL line with counts
and the MAJOR count first, a re-run ledger, the method record `REVIEW.md` § *The lifecycle*
requires, and a follow-up checklist. Then STOP: act 1 is committed, unrevised, **before** the
sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen `7e7b2ef6`'s and `bbc5e575`'s
bodies. Append `### Reconcile` beneath your verdict, with per-finding notes against the
sibling's questions, the author's account and the brief-writer's observations, any finding
formed at reconcile marked as such with a `CO` id after your last, and the overall line
restated, MAJOR count first. Never revise act-1 text. Then the sibling is folded in below the
reconcile, minus anything private it names (it says what).

Record every finding and apply none: a gate's exemption is doctrine by function, so the
principal rules on each after a plain-language account (rule 3). Counsel per finding is welcome,
labelled as counsel and kept beneath it. Under the overall verdict, say plainly in three lines,
for the principal deciding whether to keep the change: whether a child whose CI is off by
accident can now read non-red on the estate job; whether a child off by a real ruling now reads
non-red with what the docs tell it to write; and whether anything ties a declaration to an
actual ruling of his.

---

## Verdict — act 1 (cold, written before the held sibling was released)

**Overall: PASS-WITH-FINDINGS — 0 MAJOR, 2 MODERATE, 5 minor, 4 notes** (`CO1`–`CO11`).

For the principal, plainly:

1. **Can a child whose CI is off by accident now read non-red?** Not without a declaration: every
   accidental off, and every malformed, future-dated or expired declaration I could construct,
   stayed exactly as red as before. Once a child holds a valid, in-date declaration, a later
   accident in one of the states it names is covered until its review date, and that date can be
   set as far out as the year 9999 (`CO2`).
2. **Does a child off by a real ruling now read non-red with what the docs tell it to write?**
   Yes for an Actions-off child, with or without the Administration permission. Yes for a child
   with no workflow, if it writes `absent` and `unregistered` as the README says; the one example
   in the CONTRIBUTING template leaves that child red (`CO5`).
3. **Does anything tie a declaration to an actual ruling of yours?** No. The tool checks the
   declaration's shape and dates, never the ruling. Whoever can write a child's
   `.atelier-floor.json` can write one, and the board then says "by the principal's dated ruling"
   (`CO1`).

### Provenance (V7)

- **Reviewer:** a fresh Fable session started for this pass alone; the model I find myself running
  as is `claude-fable-5-2`. Tier checked at selection by the orchestrator and again here.
- **Spawned by** headless orchestrator session `2c149794` (Opus 5.5), itself started by drain
  session `0c4e71bc` (Opus 5.5). Both are rule-4 off-tier orchestrators: they hold the context
  partition and commit the records, form no finding and write no severity. Per the spawn prompt,
  `0c4e71bc` wrote no brief and no delta and started no brief-writer for this pass. I was not
  started or instructed by `3649656e` or anything it started, by whatever session filed the
  `320/1010` hand-up, by brief-writer `18565124`, or by `5ceec9c9` or a brief-writer it started.
  No author session contacted me.
- **Approval:** the principal's drain order of 2026-12-13, as quoted to me in the spawn prompt:
  "If we have a working and safe path to use API and/or batch API, there are any reviews that are
  suitable without reducing the integrity or quality of reviews. You can do those reviews using
  Batch and API from now for at least 100 dollars of API credit". It lapses at the reset; a pass
  already running may finish.
- **Spawn prompt:** its full text is held by the orchestrator. Summary: who I am and the worktree
  (`<WORKTREE>`); read this brief in full and `REVIEW.md`, skip the session-log step, do not run
  `ccopen`; the provenance to state; the partition (the held sibling is out of the tree, not to be
  looked for, released by message after act 1 is committed); what I may write (this file, a review
  log at `<REVIEW_LOG>`, scratch probes under `/tmp`); no git writes; read-only live reads allowed,
  no live writes, allowlisted fields only; public-repo naming rules; load limits (one suite at a
  time under `nice`); refused tool calls logged, not fatal; stop on a usage limit; how each act
  ends. It carried no question about the delta and no pointer to where risk lives. **Barred-set
  choice:** the brief's own list. **Release message:** not yet sent; recorded at act 2.
- **Worktree:** the pass's own review worktree (`<WORKTREE>`), HEAD pinned `2b7d52cd`. UTC day
  2026-12-13 (03:53–04:30). Interpreter `python3` 3.14.6, as the brief used; the system
  `/usr/bin/python3` is 3.9.6 and was not used for the suites.
- **What I read:** this brief; `docs/method/REVIEW.md` whole; the delta through
  `coldsweep --commit 7e7b2ef6` (subject, stat, diff; no body); `tools/floorfleet.py` at HEAD
  (classify, the row model, the readers, `classify_run`, `_read_declarations`, `read_run`,
  `evaluate`, `_ci_off_line`, `render` hunks, `main`); `tools/floor.py` `ISO_DATE_RE` and
  `strip_controls`; `GUARDS.md` lines 505–580; the README and template sections; `skills/fleet/
  sweep.md` in part; the intent record `320/1010` lines 1–32, stopping above its Done paragraph.
- **Exposure, disclosed:** my harness loaded user-level and repo instruction files and a memory
  index (private context, nothing about this delta); the start-up git snapshot showed five recent
  commit subjects, all other passes' claims and folds; one `grep -l` listing printed board item
  file names, including titles under `160`, none opened. No session file, prior verdict, barred
  commit body or `ROADMAP` text was read. No refused tool call.

### Method

Order: the floor (re-run lines), then the diff, then my own assumptions (below), then three probe
scripts driving the real functions, then mutations on a scratch copy, then the harvest sweep, then
one optional live read. The running record, command by command, is the review log
(`<REVIEW_LOG>`), appended to this file when the pass ends. Left out: `/security-review` (see V6);
any live write; `--from-github` against the real account (the estate job's own plane), because the
synthetic `_read_remote` stub covers the same code path and a real run adds nothing a class tally
does not.

### Load-bearing assumptions, named first, each tested

| # | Assumption | Result | Probe |
|---|---|---|---|
| A1 | A file the child writes is a sound carrier for a ruling only the principal can make | **Damaged**: nothing checks the ruling (`CO1`) | `why` of one character -> `holds` True |
| A2 | "Dated" constrains the lowering | **Damaged**: no ceiling (`CO2`) | `review-by` 9999-12-31 -> exit 0 |
| A3 | The four coverable states mean only "CI is not running" | **Damaged at the edge**: two of them also absorb reads that failed (`CO3`) | `classify_run(True, "active", None, "h", False)` -> `no-runs`; `classify(None)` -> `absent` |
| A4 | No "ran and something is wrong" state can be covered | Confirmed | cover-all declaration with `failing`, `behind`, `no-result`, `running`, `unknown`, `vendored` -> `holds` False; mutations red |
| A5 | A non-red row stays visible | Confirmed in the output, weak in practice: the row, a per-row line and a *RULED OFF* section always print, but on a green job nobody is made to read them; the review date is the only thing that brings a row back (so `CO2` matters) | P4 board text |
| A6 | With no declaration nothing changes | Confirmed | `ruled_off` returns False first when `ci_off == ""`; live tally of 25 rows with no declaration |
| A7 | Every plane reads the declaration from the child's default branch | **Damaged for the local plane** (`CO7`); holds for `--remote` and `--from-github` | P1 against P2 |
| A8 | The docs' `covers` are what a real ruled-off child reads | Confirmed for Actions-off; the template's example misses the no-workflow case (`CO5`) | live read: one off row, runs `total_count` 0; P4 |
| A9 | `GUARDS.md`'s table is the right home | Confirmed in form (reason, end date, fleet view all filled in truthfully); the rule above the table is about a repo lowering *a check's* response on its own declaration, while this row needs the principal's ruling and the table has no column for who may declare. Folded into `CO1` | read of lines 525–552 |

### Findings

**`CO1` — MODERATE — nothing ties a declaration to a ruling, and the board states the ruling as
fact.** *Reproduced* (the text); the misuse itself is a *risk*: no unauthorised declaration was
found (the live tally shows none declared at all).
`_ci_off` checks that `why` is a non-blank string and the dates are real; `{"why": "x", ...}` and a
`why` of one zero-width space both return `ruled-off` and `holds(True)` is True. The board then
prints "⏸️ ci-off: RULED OFF" and, in the section, "CI is not running, by the principal's dated
ruling; not red until the review date". That sentence is the tool vouching for something it only
read from the child (V1). The authz surface is write access to the child's default branch (remote
planes) or its working tree (local plane), which every session working in that child has. The
template's wording adds a pull: "record that in the same file, or the estate's conformance job reds
on this repo every day".
Why MODERATE and not MAJOR: this does not widen who is trusted. The same writer can already quiet
the floor while the row stays ✅ through `disabled`, whose end date "warns, never blocks"
(`GUARDS.md` table), and the house rule for lowerings (2026-11-09) is declared, dated and visible,
not verified. `ci-off` meets that rule and is stricter in form than its neighbours. What is new is
the size of what one declaration excuses (the whole floor not running) and the label it earns.
*Class for the decision:* a risk of the "way round a check" kind, so the principal may want it
weighed as fix-before-use; the overclaiming sentence is an issue as it stands.
*Counsel (reviewer's, not a ruling):* at the least, word the board as the child's claim
("declared ruled off; cites: …"). Beyond that it is the principal's choice whether the estate job
should also check a list he holds of which repos are ruled off, kept where the job runs since this
repo is public; without one, the control is him reading the *RULED OFF* list.

**`CO2` — MODERATE — `review-by` has no ceiling and `ruled` no floor, so "dated" does not bound
the lowering.** *Reproduced.* `review-by: 9999-12-31` gives exit 0 and is printed as the review
date; `ruled: 0001-01-01` is accepted. `GUARDS.md` says "a lowering with no end date is not a
lowering this model allows"; a date eight thousand years out is an end date in form only. Because
a ruled-off row turns the job green, the review date is the one mechanism that returns the row to
anyone's attention (A5). `advisory`'s `review-by` has no ceiling either (no horizon found in
`floor.py`), so the class predates this change; here it guards more.
*Class:* risk (silent kind: the row reads non-red indefinitely). *Counsel:* a ceiling measured from
the run date, its length the principal's to name; or print the days remaining and flag a far date.

**`CO3` — minor — two coverable states also absorb reads the tool could not make.** *Reproduced*
at the function level. The docstring says `unknown` "is a read this tool could not make" and can
never be covered. But a runs listing that fails while the workflow listing succeeds classifies as
`no-runs` ("has NEVER run"), and a `floor.yml` content read that fails for any reason classifies as
`absent` (`_read_remote_slug` collapses failed and missing, with a comment that the distinction
"buys nothing there"; it does now). P3: such a row, declaring `absent`, exits 0 with a passing run.
Both classifications predate the change and were red either way; the change makes them load-bearing.
Exposure is narrow: only a child already holding a declaration naming that state, on a run where
the read fails, while its true state is something else. *Class:* risk.

**`CO4` — minor — a 🔴 line with exit 0, and text that is untrue, on a passing row.**
*Reproduced.* An invalid declaration on a child whose floor is passing prints "🔴 ci-off
declaration INVALID" and an expired one prints "🔴 ci-off EXPIRED … red again until it is
re-ruled", while the row is ✅, the summary says all green and `--check` exits 0. The parent with a
declaration gets a 🔴 line that also changes no exit code. The loud direction, so harmless to the
verdict, but the board's own red mark and its exit code disagree, and "red again" is false there.
The in-date case on a passing row is handled well (🟡 "remove the declaration").

**`CO5` — minor — the template's only example leaves a no-workflow child red.** *Reproduced.*
The CONTRIBUTING template introduces both cases ("Actions switched off, or no workflow on
purpose") and gives one example, `"covers": ["actions-off", "no-runs"]`. A child with no workflow
reads `absent` and `unregistered`; with the example it exits 1. The README and CHANGELOG say which
states that child names; the template, which is the copy a child session reads, does not (V3).
Too-tight and loud: the 🔴 line names the missing states.

**`CO6` — minor — `ruled` is judged against the UTC date and no text says so.** *Reproduced.*
A declaration dated 2026-12-14, judged while UTC is still 2026-12-13, is INVALID ("after today").
A ruling made in the morning in a timezone ahead of UTC and recorded under its local date reds for
up to half a day. Loud and self-healing. `CONVENTIONS.md` puts dates at rest in UTC, so the code is
right; the README, template and docstring say only "the ruling's date".

**`CO7` — minor — on the local plane a declaration counts from the working tree, not the default
branch.** *Risk*, with the behaviour reproduced (P1: an untracked file, `--status --check` exits 0;
P2: the same child on `--remote` exits 1). With `--status` the row then mixes planes: the run is
GitHub's default branch, the excuse is whatever is checked out. The scheduled job uses
`--from-github` and is not affected. The fleet sweep's survey runs a bare `tools/floorfleet.py`,
and the README at HEAD records the same working-tree-lags-mainline problem for pins (`320/1050`),
in both directions. The docs' "same plane as the rest of its row" is accurate; nothing says that on
the local plane this means unpublished text can excuse a published state.

**`CO8` — note — the docs invite quoting the ruling into places that may be public.** *Risk.*
The README example is `"…the principal's ruling of YYYY-MM-DD: \"<his words>\""` and the template
says "quote or cite". The `why` sits in the child's tracked config and is printed on every run of
the board. For a public child, or a job log that is public, the reason CI is off may be private
context. Nothing private is in the delta itself. *Counsel:* say "cite" where the repo or the log is
public.

**`CO9` — note — child text is neutralised for C0, C1 and bidi, not for U+2028/U+2029 or
length.** *Reproduced.* ESC, CR and LF are dropped, so a forged ✅ line cannot start a new terminal
line; C1 controls are dropped; a bidi override prints as `<U+202E>`. U+2028 and U+2029 pass
through, and a 100 000-character `why` prints whole, as does a 5 000-character unknown key on the
INVALID line. The tool's own words come first on each line, so the true part is read first. Same
class as every other child-written `why` on this board; no new hole.

**`CO10` — note — the fleet sweep has no word for a ruled-off child.** `skills/fleet/sweep.md`
defines healthy as "CI green at the pushed head"; a ruled-off child can never meet it, and nothing
tells a sweep to leave it alone or to count it apart (V3). *Risk.*

**`CO11` — note — a malformed declaration gets no feedback where it is written.** *Reproduced.*
`floor.py --list` and `--declarations` give identical output with a deliberately bogus `ci-off`.
That is the stated design ("`floor.py` ignores the key"); the cost is that a child learns of a
mistake only from the next estate run.

### Per-lens answers

1. **Approach & assumptions.** The hand-up asked for a declared, dated exemption the child
   carries, shown as its own non-red state; that is what was built, and the choice of carrier
   follows the hand-up's own suggestion and the house's existing lowerings. The approach is sound
   as a visibility control and is not an authorisation control (`CO1`, `CO2`). The coverable set is
   the right class with one soft edge (`CO3`).
2. **Correctness & quality.** Every fail-closed claim held under probe. The exemption reaches the
   exit code in one place (`holds`), and `--json` `ruled_off` matched the exit code's reading in
   every case run. Text and exit code disagree only in the loud direction (`CO4`). The tests red in
   both directions and on each narrowing undone alone (25 mutations, one equivalent survivor).
3. **Completeness / harvest.** Remote planes read the default branch; the local plane reads the
   working tree (`CO7`). All seven surfaces the brief lists describe the key consistently; gaps are
   the template's example (`CO5`), the UTC note (`CO6`) and the sweep skill (`CO10`). Both of the
   hand-up's cases are closed when the README's `covers` are used.
4. **Security & privacy.** Authz is write access to the child, with the ruling asserted and never
   checked (`CO1`). Output injection is closed for control sequences; two residues noted (`CO9`).
   The diff, docs, template and commit subject name no private repo, host, client or person; the
   test fixtures are synthetic. One privacy risk in what the docs invite (`CO8`).

### Constructed cases, with whether `holds` returned True

Stayed red (False): no declaration on each of the four states; list, string, boolean, integer and
empty-object declarations; an extra key; `why` missing, integer, list, spaces, tab and newline,
NBSP only; `ruled` `2026-02-30`, `2026-1-1`, a datetime string, integer, null, non-ASCII digits, one
day after the run date; `review-by` the day before the run date, or equal to a past `ruled`; `covers`
empty, a string, an object, nested, mixed case, padded, holding null, or naming `failing`, `behind`,
`no-result`, `running`, `unknown`, `vendored`, `pinned`; a valid cover-all declaration on a row
whose run is any of the five ran-or-unread states; on a `vendored` or `unknown` conformance state;
on a row red on both questions where one is uncovered; on the parent; the template's example on a
no-workflow child.
Held (True): the docs' declaration on `actions-off` and on `no-runs`; `absent` + `unregistered`
named on a no-workflow child, with and without `--status`; `ruled` equal to the run date;
`review-by` equal to the run date; duplicate `covers`; `pinned` + `no-runs`; and the cases behind
`CO1`, `CO2`, `CO3` and `CO7`.

### V1–V7

- **V1** — one claim stronger than its evidence: the board's "by the principal's dated ruling"
  (`CO1`); and the docstring's "`unknown` is a read this tool could not make" as the whole of that
  class (`CO3`). The CHANGELOG's and README's behavioural claims all reproduced.
- **V2** — re-run: every line of the brief's list, counts equal (ledger below).
- **V3** — mirror sites: template example (`CO5`), sweep skill (`CO10`). No stamped copy involved.
- **V4** — one home: the manual is the `floorfleet.py` docstring; `floor.py`, the README and the
  template point at it or carry the example. Four copies of the example, consistent; not stamped.
  No finding beyond `CO5`.
- **V5** — no internal contradiction found. Cross-references checked for the rule reached:
  `GUARDS.md` row -> `320/1010` (the hand-up, which asks for this); README -> `RuledOffTest`
  (exists, 25 tests); `floor.py` docstring -> "RULED OFF section" (exists in `floorfleet.py`).
- **V6** — lens 4 run by hand. `/security-review` NOT RUN, discharged: it reads the session's
  pending diff, the delta is landed and the tree was clean, so it has nothing to read, and its
  markdown exclusion bars the docs and template.
- **V7** — stated above; the brief states it too. The off-tier orchestrators are disclosed here,
  before the findings.

### Re-run ledger

| Line | Result at `2b7d52cd` |
|---|---|
| `test_floorfleet test_allowmarker test_report test_templates` | rc 0; alone: 158 OK, 98 OK, 112 OK, 58 OK |
| `test_floorfleet.RuledOffTest` | 25 OK |
| `test_floor` | 294 OK (331 s) |
| `floorfleet.py --selftest` | ok, 0 failures |
| Lowering undone (`ruled_off` always False) | 7 failures in `RuledOffTest`; selftest 1 |
| Lowering forced (`ruled_off` always True) | 23 failures across 14 tests; selftest 3 |
| 23 further single mutations | each reds at least one test, bar one equivalent survivor (the `covers` type check) |
| Live read (optional, read-only) | 25 rows by class only: 23 passing, 1 failing, 1 `actions-off`; none declares `ci-off`; the off row lists 0 runs |

Live writes: none, NOT RUN and not owed.

### Follow-up checklist (nothing applied; each is the principal's to rule, rule 3)

- [ ] `CO1`: decide whether the board may say "by the principal's ruling" on a child's word, and
      whether a declaration should be checked against anything he holds.
- [ ] `CO2`: decide a ceiling for `review-by` (and whether `advisory` takes the same).
- [ ] `CO3`: failed reads to classify as `unknown`, not `no-runs` / `absent`, at least where a
      declaration is in play.
- [ ] `CO4`: board marks on a passing row to match the exit code.
- [ ] `CO5`: template to show the no-workflow `covers`.
- [ ] `CO6`: docs to say the date is UTC.
- [ ] `CO7`: say what the local plane reads, or read the published branch where `--status` is on.
- [ ] `CO8`–`CO11`: notes; act on any the principal picks.

**Overall, restated: PASS-WITH-FINDINGS — 0 MAJOR, 2 MODERATE, 5 minor, 4 notes.** Act 1 ends
here; the held sibling and the barred records are unopened.

### Reconcile (act 2)

Written 2026-12-13 UTC, after act 1 was committed (`aaed4e1c`) and the orchestrator released the
held sibling. Act-1 text above is unrevised.

**Release message, as received** (paths replaced by placeholders, done here because this repo is
public): "Act 1 is committed and pushed (aaed4e1c on origin/main); act 2 may now begin. The held
sibling is at this absolute path, and act 2 may now read that one file: `<HELD_COPY>`. Also now
open: the records the brief bars until act 2 (the queue pointer, the intent record's done part,
the bodies of 7e7b2ef6 and bbc5e575, prior floorfleet verdicts as the brief says). Do not copy the
sibling into the tree; the orchestrator folds it. Append `### Reconcile` beneath your verdict in
the brief per its Process, never revise act-1 text, restate the overall line MAJOR count first,
keep appending to your review log, run the brief gates on your own text, no commit or push, same
load and public-repo rules as before. End with "ACT 2 SAVED"." It is process only: no question
about the delta, no request to revise a finding.

**Opened in act 2:** the held sibling (5 questions, 7 facts, 8 observations, as counted); the
queue pointer `160/2050` whole; the intent record `320/1010` from its Done paragraph on; the
bodies of `7e7b2ef6` and `bbc5e575`; one prior verdict, the 2026-07-29 cold pass on the run-state
reader (`docs/reviews/2026-07-29-1251-b2b3-floorfleet-status-cold.md`), found by a search of
`docs/reviews/` for the classifier's names and read for its findings and rulings only. The other
earlier `floorfleet` records were not opened: none matched that search, so none bears on a `CO`
finding.

#### The author's five questions

1. *Is `absent` rightly coverable?* Yes. It is the hand-up's second case, and a child with no
   workflow cannot be ruled off without it. Act 1 tested it both ways (holds only with
   `unregistered` named too under `--status`). Its one soft edge is `CO3`: on the remote planes a
   failed `floor.yml` read also lands in `absent`.
2. *Can a declaration be read from a plane the child does not control, or a stale one?* Not from
   one it does not control: every plane reads the child's own file. Stale or unpublished, yes, on
   the local plane only (`CO7`). `--remote` and `--from-github` share one reader and take the
   default branch.
3. *Is a lowering with no cap on `review-by` dated in name only?* Yes; that is `CO2`, reached
   independently and reproduced.
4. *Should `why` be checked for a quotation or citation?* A format check would add form, not
   authority: a child can type quotation marks as easily as one letter. `CO1` stands as written,
   and its counsel (word the board as the child's claim; a list the principal holds, if he wants
   the claim checked) is the answer I would give this question.
5. *Does the template invite a declaration without a ruling?* It conditions on the ruling in bold,
   and then names the cost of not declaring ("reds on this repo every day"). Covered under `CO1`;
   no separate finding.

The questions and my own assumptions overlap on 2, 3 and 4. I named A1, A2 and A7 before the
sibling was open, but the brief's lens prompts were written by someone who had read these
questions and said so, so I do not claim those three as unframed.

#### The author's account

- Facts 1 and 5 agree with what I found: the hand-up's suggested shape was built, and the live
  tally shows no child has declared yet, so the job is still red and the lowering has not yet met
  a real row.
- Facts 2 to 4 (the bar answers) hold. The worst failure named, "a wrongly accepted declaration",
  is the direction `CO1` and `CO2` sit in; the code-level half of it (a malformed or stretched
  declaration) did not reproduce in any probe. The third answer, a calm ⏸️ row that "looks like
  success until its review date", is A5 and is why `CO2` matters.
- Fact 6 (strict reader, `floor.py` ignores the key): confirmed; `CO11` is its cost.
- Fact 7 (test counts): equal to my re-run.
- The body of `7e7b2ef6` says "an unread one (unknown) … can never be covered". `CO3` is the
  exception to that sentence. Nothing else in either body changes a finding.

#### The brief-writer's eight observations

1. No ceiling on `review-by`: confirmed, `CO2`.
2. `why` checked for presence only: confirmed, `CO1`.
3. UTC date and inclusive `review-by`: confirmed, `CO6`; the inclusive expiry is tested and sound.
4. Local plane reads the working tree: confirmed, `CO7`. Its open question is answered: `--remote`
   reads no third revision; it is the same contents read as `--from-github`.
5. `red_states` against every state the reader can produce: enumerated in act 1 (`wired`,
   `pinned`, `vendored`, `absent`, `unknown`, and an unrecognised string); only the four coverable
   names are ever excused. Sound.
6. A wired, ruled-off row keeps ✅ on its first line and shows ⏸️ on the run line: confirmed in
   P4. Not a finding: the first line answers whether the repo calls the floor, which it does, and
   the row also gets its own `ci-off` line and a place in the *RULED OFF* section.
7. No stripping seen in the diff: **refuted**. The strip is at the parse seam the reader already
   used (`floor.strip_controls` over the whole parsed document), outside the diff, and a test
   pins it for this key. `CO9` records the two residues.
8. The lowering's real-estate behaviour is exercised nowhere in this repo's CI: true, and the
   live tally adds that it has not yet run on a real declaration anywhere. Within the brief's
   terms (synthetic fixtures close every lens) this is a statement of evidence, not a finding;
   the first real declaration is the first live proof.

#### Per-finding notes

- `CO1`: unchanged. The author asked the same thing (questions 4 and 5) and the brief-writer saw
  it (observation 2). No record I opened shows the principal ruling on it.
- `CO2`: unchanged. The author knew of the gap when queuing ("no cap on how far ahead") and left
  it to this pass.
- `CO3`: unchanged in severity, **strengthened in grounds**. The 2026-07-29 pass's `FS1` was ruled
  "accept both legs": a refused read is separated from an absence, and an unreadable child is an
  `unknown` row. That ruling was applied to discovery; the same collapse at the `floor.yml` read
  and the runs read was left, with a comment that the distinction bought nothing there. With a
  coverable `absent` and `no-runs` it buys something. The ask to the principal should name `FS1`'s
  ruling (rule 3, an earlier word on the board).
- `CO4`, `CO5`: unchanged; in no record I opened.
- `CO6`, `CO7`: unchanged; observations 3 and 4.
- `CO8`, `CO10`, `CO11`: unchanged; in no record I opened.
- `CO9`: unchanged; observation 7 is its refuted stronger form.

#### Formed at reconcile

**`CO12` — note — the queue pointer carries the author's questions.** *Reproduced* (it is in the
pointer's text). Rule 4 makes a pointer "refs only, no evaluative account", with the account going
to the intent record. `160/2050` holds a *Questions for the pass* line with five questions. The
brief-writer handled it correctly, moving them to the held sibling and barring the item beyond its
title, so this pass was not exposed; the cost was that a whole board item had to be barred, and a
taker reading the queue meets the questions before any brief. Process, not the delta.

No other finding formed. No act-1 finding is withdrawn or changed in severity.

**Overall, restated after reconcile: PASS-WITH-FINDINGS — 0 MAJOR, 2 MODERATE, 5 minor, 5 notes
(`CO1`–`CO12`).** The three lines for the principal under the act-1 verdict stand as written.

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-13)

The brief-writer's held-back sibling (5 questions, 7 facts of the author's account, 8
observations), folded here verbatim by headless orchestrator session
2c149794-e873-407f-a558-5a3934a5e1da (Opus 5.5, off-tier; it forms no finding and writes no
severity), started by drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b. The sibling was never
committed to the tree: it was held outside the repo and every worktree from its writing until
the release, and released to the reviewer by message only after act 1 was committed
(`aaed4e1c`); the reconcile above answers it. The orchestrator's spawn prompt and release
message follow the sibling, verbatim, for V7. Refused tool calls: none, the orchestrator's or
the reviewer's (the reviewer's log below records none).

# Held sibling — `2026-12-06-0424-floorfleet-ci-off-ruled-off-cold.md` (`160/2050`)

Held back from the reviewer until act 1 is committed (`REVIEW.md` rule 1). Written 2026-12-06
UTC by headless brief-writer `18565124` (Opus 5.5), started by a fleet health sweep (orchestrator
`5ceec9c9`). Off-tier: none of this is a finding or a severity; it is material for act 2.

**Private, never folded in:** nothing below names a person, a private repo, a host or a home
path. Fold all of it in as it stands.

## Deferred — the author's questions for the pass (5)

From the queue pointer `160/2050`:

1. Is `absent` rightly in the coverable class (a child with no floor workflow at all, by
   ruling)?
2. Can a declaration be read from a plane a child does not control, or a stale one?
3. Does "no cap on how far ahead `review-by` may be" leave a lowering that is dated in name
   only?
4. Should a ruling's `why` be checked for a quotation or citation, not only presence?
5. Does the template text invite a child to declare one without the principal's ruling?

## Deferred — the author's account (7 facts)

From the intent record `320/1010`'s done note, the queue pointer and `7e7b2ef6`'s body:

1. Done 2026-12-05 by queue run `3649656e` (Opus 5.5 worker and orchestrator), "the suggestion
   as filed": the hand-up's own suggested shape was built.
2. **Commitment:** the estate conformance job's red, the signal that a child's floor is not
   running.
3. **Worst failure:** an accidental CI-off reads non-red, through a wrongly accepted declaration
   or one that reaches a run that failed, hiding the red the item exists to keep visible.
4. **Why the floor misses it:** the floor never reads this key, and a wrongly accepted
   declaration gives a calm ⏸️ row and exit 0, which looks like success until its review date.
5. Owed in the children, not here: each child off by ruling adds its own declaration in its own
   session; until then the job stays red.
6. The commit body: the reader is strict "for the opposite reason" to the file's other tolerant
   readers, since this one can take a row out of the red; `floor.py` ignores the key.
7. Test evidence at authoring: `test_floorfleet` 158 (25 new, both directions), `test_floor`
   294, `test_allowmarker` 98, `test_report` 112, `test_templates` 58, selftest.

## Deferred — the brief-writer's observations (8)

Formed reading the diff; not findings, not probed, possibly wrong.

1. `_ci_off` accepts any `review-by` on or after `ruled`, with no ceiling: `9999-12-31` reads as
   an in-date, dated lowering.
2. `why` is checked only for a non-blank string; nothing ties it to a ruling, and the child
   writes both the claim and the date of the ruling it cites.
3. `_today()` is the UTC date. `ruled > today` rejects a ruling dated "today" in NZ time during
   the hours NZ is a day ahead of UTC; `review-by` is inclusive (a declaration expires the day
   after its `review-by`, UTC).
4. The local plane reads `.atelier-floor.json` from the child's working tree, so an uncommitted
   declaration counts there; `--from-github` reads the contents API with no ref, so the default
   branch. Whether `--remote` reads a third revision was not checked.
5. `red_states` reports `self.state` whenever `ok` is False; `ok` is `state in ("wired",
   "pinned")`, so any other conformance state lands in `red_states` and only the four coverable
   names can be excused. Not enumerated against every state the reader can produce.
6. In `render`, the row icon becomes ⏸️ only when the row is not wired; a wired row whose run is
   `actions-off` or `no-runs` keeps its conformance icon on the first line and shows ⏸️ on the
   run line only.
7. `why` is printed verbatim into the board line and the job log; no stripping of control
   characters or newlines was seen in the diff.
8. The estate's scheduled job lives outside this repo; atelier's CI runs only
   `floorfleet.py --selftest`, which carries six `ci-off` checks, so the lowering's real-estate
   behaviour is exercised nowhere in this repo's CI.

## The orchestrator's spawn prompt and release message (verbatim, for V7)

Copied verbatim from the orchestrator's own calls, with three machine-local paths replaced by
placeholders (`<worktree>`, the pass's worktree; `<review-log>`, the reviewer's log file;
`<held-copy>`, the held sibling's copy outside the repo), because this repo is public. The
barred set given to the reviewer is the brief's own list, unchanged.

Spawn prompt (Agent tool, model `fable`, foreground):

```text
You are the cold REVIEWER for one Fable review pass: atelier board item `160/2050`.

WHO YOU ARE AND WHERE
- Worktree (read-only to you except the files named below): `<worktree>`. Use absolute paths and `git -C "<worktree>"`; never `cd` in a way that persists. Paths may contain spaces: double-quote every path in every shell command. Where the brief's re-run lines say `cd tools && ...`, run them as a single compound command with the absolute path quoted, e.g. `cd "<worktree>/tools" && nice -n 10 /usr/bin/python3 -m unittest test_floorfleet` (or use the python the brief names if `/usr/bin/python3` is too old for the code; say which in the verdict).
- Brief: `<worktree>/docs/reviews/2026-12-06-0424-floorfleet-ci-off-ruled-off-cold.md`. Read it IN FULL first and follow it exactly: its scope, the four lenses, V1-V7, the re-run obligation, the barred reading list, the coldsweep usage, the act 1 / act 2 process. Read `docs/method/REVIEW.md` for the verdict shape. Skip the session-log step of the repo read order (barred, rule 2), and do not run `ccopen`.

PROVENANCE (state it in your verdict)
- Tier: Fable, the principal-named review tier, checked at selection. State the exact model id you run as.
- You were spawned by headless orchestrator session 2c149794-e873-407f-a558-5a3934a5e1da (Opus 5.5), itself started by drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5). Both are rule-4 off-tier orchestrators: they hold the context partition, form no finding, write no severity. Drain session 0c4e71bc wrote no brief and no delta and started no brief-writer for this pass.
- You were not started or instructed by any barred session the brief names: `3649656e` (the authoring queue run), its worker or anything it started; whatever session filed the `320/1010` hand-up; brief-writer `18565124`; fleet-sweep orchestrator `5ceec9c9` or any brief-writer it started.
- You run under the principal's drain order of 2026-12-13, verbatim: "If we have a working and safe path to use API and/or batch API, there are any reviews that are suitable without reducing the integrity or quality of reviews. You can do those reviews using Batch and API from now for at least 100 dollars of API credit". Approval lapses at the reset, Mon 2026-12-14 12:00 NZDT; a pass already running may finish.
- The orchestrator's spawn prompt is this message; record in the verdict's provenance that its full text is held by the orchestrator, and summarise it (this list of instructions) in a few lines.

THE PARTITION
The brief's held sibling (`2026-12-06-0424-floorfleet-ci-off-ruled-off-cold.deferred.md`) was kept out of the tree on purpose and is held by the orchestrator. Do NOT look for it in git history, other checkouts, scratchpads, tmp or anywhere else. It is released to you by message only after your act 1 is committed.

WHAT YOU MAY WRITE
1. The brief file only (act 1 below a `---` divider, per the brief's Process; an updated Status line, never "fold-in owed"). Keep the file's own column width (about 100), absolute ISO 8601 dates from `date -u`, NZ English. Verbatim source text that trips a date gate takes a `datescan:allow` marker. Before finishing each act, run the repo's own gates on the brief if present (e.g. `/usr/bin/python3 tools/datescan.py` and the floor scanners via `python3 tools/floor.py` per `tools/README.md`) and fix your own text.
2. Your REVIEW LOG at `<review-log>` (the one file outside the brief you may write). Mike, 2026-11-16: a review's work must be open and checkable once complete. Commands, files and evidence only. As you work, append: each step you took (the command run, or the file and line range read) and what it showed; each candidate finding with that evidence and the rule or requirement it breaks; each item checked and found sound, with that evidence. Enough detail that someone else could repeat the steps. It is the audit trail of the review and what you read first if you are interrupted; the verdict itself goes only in the brief. No secrets or live captures in it. Act 1 entries are written before the sibling is released.
3. Throwaway probe files in your own scratchpad (a fresh dir under `/tmp`), deleted before you finish. Exercise tools on scratch copies or synthetic fixtures, never on real children.

WHAT YOU MUST NOT DO
- No commit, no push, no git writes of any kind (the orchestrator commits).
- LIVE SYSTEMS: read-only reads of live systems are allowed as the review needs them (Mike, 2026-11-09, verbatim: "reads of live systems is fine as needed, Reviews that need writes should be de-priortised"). A read means nothing on the target changes; if a verb's effect is unsure, treat it as a write. NO live writes of any kind (no GitHub writes, never add a declaration to a real child); a check that would need one is marked NOT RUN with the reason. Allowlist fields before printing, because provider reads can carry credentials; never dump a user, key or certificate object raw; leave no captures in scratch. The brief says synthetic fixtures are enough to close every lens; if you do an optional `floorfleet --status` live read, quote nothing beyond a row's class and name no child.
- Use `/usr/bin/python3` for your own helper scripts (macOS has no `timeout`). Never print a secret. No GUI apps.
- PUBLIC REPO (atelier is public): refer to orchestrators by session id only. Never write a session NAME, a private repo's name or path, a home path naming a private repo, any person's name beyond the published author identity, or any estate fact, in the brief or the log.
- LOAD: several passes share this 16 GB laptop; keep it from crashing. Run any test suite under `nice -n 10`, one suite at a time, single process (no xdist, `-n auto` or parallel runners), foreground with a long timeout (`test_floor` takes minutes; use up to 600000 ms). Check `uptime` first. Prefer the targeted tests a finding needs over the whole suite, but the brief's re-run lines are owed.
- REFUSED TOOL CALLS: if any tool call is refused by a hook or a settings deny rule, do not stop: rephrase, or mark the check NOT RUN with the reason, and note every refusal in your REVIEW LOG (the tool, what it was for, what you did instead).
- If you hit a usage-limit error, stop at once and say "BUDGET EXHAUSTED" with what is saved.

HOW TO FINISH
Act 1: end your reply with the overall verdict, the tally (MAJOR count first), the brief path, and the exact line "ACT 1 SAVED". Then stop and wait: the orchestrator commits act 1 and then messages you the held sibling's absolute path. Act 2 (only after that message): read that one file and the records the brief bars until act 2, append `### Reconcile` per the brief, never revise act-1 text, restate the overall line, and end with "ACT 2 SAVED".
```

Release message (sent after `aaed4e1c` was pushed):

```text
Act 1 is committed and pushed (aaed4e1c on origin/main); act 2 may now begin. The held sibling is at this absolute path, and act 2 may now read that one file: "<held-copy>". Also now open: the records the brief bars until act 2 (the queue pointer, the intent record's done part, the bodies of 7e7b2ef6 and bbc5e575, prior floorfleet verdicts as the brief says). Do not copy the sibling into the tree; the orchestrator folds it. Append `### Reconcile` beneath your verdict in the brief per its Process, never revise act-1 text, restate the overall line MAJOR count first, keep appending to your review log, run the brief gates on your own text, no commit or push, same load and public-repo rules as before. End with "ACT 2 SAVED".
```

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

Form fixes only: a `datescan:allow` marker was appended to five lines that name probe inputs
(an invalid date, relative day words) literally. No placeholders were needed.

# Review log: atelier 160/2050 (cold pass, prefix CO)

Reviewer model id: claude-fable-5-2. Worktree: `<WORKTREE>` (the pass's own review worktree),
HEAD pinned `2b7d52cd`. Scratch: a fresh directory under `/tmp`, deleted at the end. Interpreter:
`python3` = 3.14.6 (the brief's); `/usr/bin/python3` is 3.9.6 and was not used for the suites.
All times UTC, 2026-12-13.

## Act 1 (written before the held sibling was released)

### Start-up
- 03:53 `uptime` (load 4.3). Read the brief whole (`cat`, 291 lines). Read `docs/method/REVIEW.md`
  whole (1090 lines). Session-log step skipped; `ccopen` not run.
- `git merge-base --is-ancestor 7e7b2ef6 HEAD` -> present. `git rev-parse HEAD` -> `2b7d52cd`.
- `python3 tools/coldsweep.py --root . --commit 7e7b2ef6` -> subject, stat (7 files, +611/-13),
  diff; body not printed. Read the whole diff (853 lines of output).
- `git log 7e7b2ef6..HEAD -- <the six in-scope code/doc paths>` -> three later commits, all touching
  `tools/README.md` only; `git diff 7e7b2ef6 HEAD -- tools/README.md` shows no change to the
  `ci-off` section (pins and sizescan text only). Code judged at HEAD.
- Read at HEAD: `tools/floorfleet.py` lines 252-300 (classify), 376-560 (row model, readers),
  606-700 (classify_run), 855-966 (parent, `_today`, `_days_over`), 1160-1310 (`_read_declarations`,
  `read_run`), 1455-1550 (`unreadable_row`, `evaluate`, icons, `_ci_off_line`), 2059-2240 (`main`);
  `tools/floor.py` `ISO_DATE_RE` (line 344) and `strip_controls` (1657 on);
  `docs/method/GUARDS.md` 505-580 (the 2026-11-09 ruling and the table of lowerings);
  `tools/README.md` 2905-2946; `docs/build/templates/CONTRIBUTING.md` 88-118;
  `skills/fleet/sweep.md` 15-34 and 70-96; the intent record `320/1010` lines 1-32 only (stopped
  above the Done paragraph at line 33).
- Exposure to disclose: the harness loaded user-level and repo instruction files and a memory index
  (private context, none of it about this delta); the git status snapshot showed five recent commit
  subjects (other passes' claims and folds); one `grep -l floorfleet` listing printed file names
  (titles) of board items, including items under `160`; nothing was opened.

### Re-run ledger (each suite alone, `nice -n 10`, foreground)
- `cd tools && python3 -m unittest test_floorfleet test_allowmarker test_report test_templates`
  -> rc 0 (30 s wall). Run again one module at a time for counts: `test_floorfleet` 158 OK (25.6 s),
  `test_allowmarker` 98 OK, `test_report` 112 OK, `test_templates` 58 OK.
- `cd tools && python3 -m unittest test_floorfleet.RuledOffTest` -> 25 OK (1.7 s).
- `cd tools && python3 -m unittest test_floor` -> 294 OK (331 s; load about 5.9).
- `python3 tools/floorfleet.py --selftest` -> ok (0 failures), rc 0.
- All equal the brief's observed counts.

### Probe 1: the judge, the row model, the run classifier (scratch `probe1.py`)
Each declaration passed through `floor.strip_controls` as `_read_declarations` does, then
`_ci_off(raw, "2026-03-01")`, then a `ChildFloor` row; `holds(True)` printed.
- Stay red (holds False): not an object (list, string, true, int), empty object, extra key, `why`
  int / list / spaces / tab+newline / NBSP-only, `ruled` 2026-02-30, 2026-1-1, a datetime string, <!-- datescan:allow: verbatim review log, probe inputs named literally -->
  int, null, Arabic-Indic digits, full-width digits, `ruled` = today+1, `review-by` yesterday, <!-- datescan:allow: verbatim review log, probe inputs named literally -->
  `review-by` = `ruled` in the past (expired), `covers` mixed case, leading space, nested list,
  object, a None member, `unknown`, `vendored`, `pinned`, empty string, `fail<BEL>ing`.
- Hold (True): `why` of one character; `why` of one zero-width space; `ruled` = today; `ruled`
  0001-01-01; `review-by` = today; `review-by` 9999-12-31; duplicate `covers`; a `covers` entry or a <!-- datescan:allow: verbatim review log, probe inputs named literally -->
  key that only becomes valid after control characters are stripped (harmless).
- Rows under a cover-all declaration: run `failing`, `behind`, `no-result`, `running`, `unknown`,
  an unrecognised run string -> ruled_off False, holds False. State `vendored`, `unknown`, an
  unrecognised state -> never held. Parent row with a valid declaration -> holds False (wired +
  actions-off, and absent). `pinned` + `no-runs` -> held. `absent` + `unregistered` with the docs'
  example `covers` (`actions-off`, `no-runs`) -> holds False; with `absent`, `unregistered` -> True.
- `classify_run(True, "active", None, "h", False)` (workflow listed, runs read FAILED) -> `no-runs`.
  `classify_run(None, None, None, "h", False)` -> `unknown`. `classify(None)` -> `absent`.
  `classify_run(None, "active", <old green run>, <new head>, True)` -> `behind`.

### Probe 2: planes, board text against exit code, hostile text (scratch `probe2.py`)
`main(["--child", <tmp>, "--check", ...])` with `read_run`, `read_boundary`, `_today` and (for the
remote plane) `_read_remote` stubbed.
- P1 local plane with `--status`: a declaration in an untracked working-tree file, run `no-runs`
  -> exit 0, `ruled_off` true.
- P2 same child on `--remote` whose default branch holds no declaration -> exit 1.
- P3 `--remote`, the `floor.yml` read returns None, declaration covers `absent`, `unregistered`,
  run `passing` -> state `absent`, exit 0, `ruled_off` true.
- P4 text board: valid + `no-runs` -> exit 0, `run:ruled-off (no-runs)`, RULED OFF section, summary
  "1 of 2 wired ... GREEN; 1 ruled off, listed below". Valid + `passing` -> exit 0, a 🟡 "remove the
  declaration" line. INVALID on a passing child -> exit 0 with a 🔴 line. EXPIRED on a passing child
  -> exit 0 with "🔴 ... red again until it is re-ruled". Valid + `failing` -> exit 1, 🔴 line.
  The template's example `covers` on a no-workflow child -> exit 1, 🔴 "covers actions-off, no-runs,
  not absent, unregistered". `absent`, `unregistered` on a no-workflow child -> exit 0 with and
  without `--status`. `review-by` 9999-12-31 -> exit 0, shown as the review date.
- P5 hostile `why`: ESC, CR, LF removed (one line); C1 controls (U+0085, U+009B) removed; bidi
  override shown as `<U+202E>`; U+2028 and U+2029 pass through; a 100 000-character `why` prints as
  one 100 099-character line; a 200-space pad followed by a forged "✅ run:passing" stays on the
  declaration's own line. P6: a 5 000-character unknown key is echoed whole on the INVALID line.
- `strip_controls` character table: U+001B, U+007F, U+0085, U+009B dropped; U+2028, U+2029, U+200B,
  U+00A0, U+FEFF kept; U+202E escaped.
- Date edges: `ruled` 2026-12-14 judged at UTC today 2026-12-13 -> invalid ("after today"). <!-- datescan:allow: verbatim review log, probe inputs named literally -->

### Probe 3: mutations (scratch copy from `git archive HEAD`, `git init` in scratch only)
Baseline in the copy: `RuledOffTest` 25 OK. Each mutation applied alone to the copy's
`floorfleet.py`; `RuledOffTest` and `--selftest` run. Tests that red:
- ruled_off always False -> 7 failures (valid declaration holds, both-dates row, absent needs both,
  unwired named, check passes, no-workflow child); selftest "ci-off holds".
- ruled_off always True -> 23 failures across 14 tests; selftest 3.
- parent not excluded -> 1; expired/invalid not excluded -> 3 (+selftest); `failing` coverable -> 4
  (+selftest); `unknown`, `vendored`, `behind` coverable -> 2 each; future `ruled` allowed -> 1;
  `review-by` before `ruled` allowed -> 1; never expires -> 4 (+selftest); expiry off by one -> 1;
  unknown keys allowed -> 1; `why` not required -> 2; `main` ignoring ruled_off -> 2; `main` passing
  any declaration -> 2; `any` for `all` -> 1; red_states dropping conformance -> 3; date regex only
  -> 1; reader not using today's date -> 1; JSON `ruled_off` dropped -> 2 errors; three render <!-- datescan:allow: verbatim review log, probe inputs named literally -->
  mutations -> 1, 1, 3.
- One survivor: the `covers` type check reduced to "non-empty" -> 0 failures. Probed directly: a
  string, a None member and an object are still invalid at HEAD; under that mutation an object
  whose keys are valid states would pass. Equivalent for every shape the tests name; not a finding.

### Harvest
- `coldsweep` with the brief's three `--also-exclude` paths and its pattern -> 113 hits; outside
  `floorfleet.py` and its tests: `CHANGELOG.md`, the CONTRIBUTING template, `GUARDS.md:548`,
  `tools/README.md`, `tools/floor.py` docstring. No skill, ADR or other method file mentions it.
- `grep` for importers: `tools/flipcheck.py` imports `floorfleet` for `_gh_run` and
  `HTTP_STATUS_RE` only; `.github/workflows/ci.yml:101` runs `--selftest`. No code reads a row's
  verdict or the `--json`.
- `floor.py --list` and `--declarations` on a scratch repo, with `{}` and with a deliberately bogus
  `ci-off` -> rc 0 both, output identical (`diff`). floor.py ignores the key, and says nothing about
  a malformed one.
- `skills/fleet/sweep.md`: healthy item 2 is "CI green at the pushed head"; step 1 surveys with a
  bare `tools/floorfleet.py` (local plane). Neither names a ruled-off child.
- `grep` in `floor.py` / `floorfleet.py` for a ceiling on any `review-by` (horizon, ceiling, max)
  -> none, for `ci-off` or for `advisory`.

### Optional live read (read-only; nothing quoted beyond classes; no child named; no capture kept)
- `python3 tools/floorfleet.py --status --check --json` piped straight into a tally: 25 child rows on
  the local plane: 23 `wired`/`passing`, 1 `wired`/`failing`, 1 `wired`/`actions-off` (authority
  `repo-switch`); no row carries a `ci-off` declaration; exit 1.
- For the one off row, four `gh api` reads printing one field each: `permissions.enabled` false;
  workflows total 2; floor workflow runs `total_count` 0; all runs `total_count` 0. So with the
  switch unreadable that row would read `no-runs`, as the docs say. One sample; it does not show
  whether GitHub would still list old runs for a repo that ran before it was switched off.

### `/security-review`
- NOT RUN, discharged: it reads the session's pending diff; the delta is landed and the tree was
  clean (`git status --short` empty), so there is nothing it can be aimed at, and its markdown
  exclusion bars the docs and template anyway. Lens 4 done by hand (probes P5, P6, the stripper
  table, the diff read for personal data).

### Candidate findings (act 1)
- CO1 MODERATE: nothing ties a declaration to a ruling; the board states the ruling as fact.
  Evidence: probe 1 (`why` of one character holds); P4 board text "by the principal's dated ruling".
  Breaks V1 (claim stronger than evidence); lens 4 authz.
- CO2 MODERATE: no ceiling on `review-by`, no floor on `ruled`. Evidence: probe 1 and P4
  (9999-12-31 holds, exit 0). Against GUARDS' 2026-11-09 rule ("a lowering with no end date is not a
  lowering this model allows").
- CO3 minor: failed reads land in two coverable states. Evidence: probe 1 section C, P3. Against the
  docstring claim that `unknown` is the unreadable state and can never be covered.
- CO4 minor: 🔴 text with exit 0 on a passing row. Evidence: P4.
- CO5 minor: the template's one example leaves a no-workflow child red. Evidence: probe 1, P4.
- CO6 minor: `ruled` is judged against the UTC date and the docs do not say. Evidence: date edge.
- CO7 minor: local plane reads the working tree's declaration. Evidence: P1 against P2.
- CO8 note: docs invite quoting the ruling into a file and a job log that may be public.
- CO9 note: U+2028/U+2029 and unbounded length in child text. Evidence: P5, P6.
- CO10 note: the sweep's healthy list has no word for a ruled-off child.
- CO11 note: no feedback at the child for a malformed declaration. Evidence: floor.py diff run.

### Checked and found sound
- Every "fails closed" shape the docs list (probe 1); the six uncoverable states; the parent; a
  failing run under any declaration at property, render and `main --check` level (P4, tests,
  mutations); `--json` `ruled_off` equals the exit code's reading in every P-case; with no
  declaration `ruled_off` is False on every row (`ci_off == ""` short-circuit, line 418, and the
  live tally); floor.py unchanged in behaviour; the hand-up's two cases both hold with the `covers`
  the README names; tests red in both directions and on each narrowing undone alone.
- The diff, docs, template and commit subject name no private repo, host, client or person.

### Refused tool calls
- None.

### Act 1 close (04:35)
- Verdict appended to the brief below a `---` divider; Status line updated. Overall
  PASS-WITH-FINDINGS, 0 MAJOR, 2 MODERATE, 5 minor, 4 notes.
- Gates on the brief: `datescan` flagged one line of mine (an impossible date quoted from a probe,
  unbackticked); put in backticks as the brief's own line 143 has it; re-run clean. `wrapscan`,
  `spellscan`, `reviewscan`, `linkscan`, `leakscan`, `secretscan` on the brief: clean.
  `floor.py --plane ci` whole tree: blocked only by that one datescan line before the fix.
- Scratch directory and the diff dump under `/tmp` deleted. `git status --short`: the brief only.
- Held sibling and barred records unopened.

## Act 2 (after the release message; act 1 committed as `aaed4e1c`)

- 04:15 `git log --oneline -3` -> `aaed4e1c` on top of `2b7d52cd`; tree clean. Release message
  received from the orchestrator (quoted in the brief with the path as `<HELD_COPY>`).
- Read the held sibling whole (`cat <HELD_COPY>`): 5 questions, 7 facts, 8 observations, as counted.
  Not copied into the tree.
- Read the queue pointer `160/2050` whole; the intent record `320/1010` lines 33 to end;
  `git log -1 --format=%B` for `7e7b2ef6` and `bbc5e575`; `git show --stat bbc5e575` (3 board files).
- Prior verdicts: `grep -l floorfleet docs/reviews/*.md` -> 79 files; `grep -ln` for
  `runs_readable|classify_run|no-runs` -> one besides this brief, the 2026-07-29 cold pass on the
  run-state reader. Read its findings list and rulings (lines 144-231 by `grep -n`): FS1 (MAJOR),
  ruled "accept both legs": a refused read is separated from an absence, an unreadable child is an
  `unknown` row. Applied to discovery; the `floor.yml` and runs reads keep the collapse. Bears on
  CO3 (grounds strengthened, severity unchanged). Other earlier floorfleet records not opened.
- Reconcile results: questions 1-5 map to A/CO as written in the brief; observations 1-4 confirm
  CO2, CO1, CO6, CO7; 5 sound (enumerated in probe 1); 6 confirmed, not a finding; 7 refuted
  (strip is at the parse seam, outside the diff; test pins it); 8 true, a statement of evidence.
- Formed at reconcile: CO12 note: the queue pointer carries a "Questions for the pass" line,
  against rule 4's refs-only ceiling for pointers. Evidence: the pointer's text.
- No act-1 finding withdrawn or re-graded. Overall after reconcile: PASS-WITH-FINDINGS, 0 MAJOR,
  2 MODERATE, 5 minor, 5 notes (CO1-CO12).
- `### Reconcile` appended beneath the verdict; Status line updated; `git diff` shows the only
  removed lines are the two old Status lines (act-1 text untouched).
- Gates on the brief: datescan, wrapscan, spellscan, reviewscan, linkscan, leakscan, secretscan
  clean. `pathscan` (warn-only) reports 2 missing paths, both on line 230, which is the
  brief-writer's own barred-reading list naming two retired files; not my text, left as written.
- No commit, no push, no live write. No refused tool call. Scratch files removed.
