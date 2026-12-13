# Cold review — a dated `ci-off` lets `floorfleet` show a child ruled off, not red (`160/2050`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2050-rule-4-cold-pass-queued-floorfleet-ruled-off.md`
**Status:** ACT 1 WRITTEN, 2026-12-13 — PASS-WITH-FINDINGS, 0 MAJOR (2 MODERATE, 5 minor, 4
notes), verdict below; act 2 (the reconcile against the held sibling) follows its release.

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
