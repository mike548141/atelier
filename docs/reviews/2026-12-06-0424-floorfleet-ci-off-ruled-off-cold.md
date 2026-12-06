# Cold review — a dated `ci-off` lets `floorfleet` show a child ruled off, not red (`160/2050`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2050-rule-4-cold-pass-queued-floorfleet-ruled-off.md`
**Status:** QUEUED, 2026-12-06 — briefed, not started; waiting on the principal's approval of
the review tier. No pass has run.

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
