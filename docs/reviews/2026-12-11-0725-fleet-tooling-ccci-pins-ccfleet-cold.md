# Cold review — the fleet tooling of queue run `862b74c2`: `ccci wait`, `pins.py --child-ref remote`, `ccfleet`'s weekly reset and the queue contract (`160/2060`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2060-rule-4-cold-pass-queued-fleet-tooling-ccci-pins-ccfleet.md`
**Status:** QUEUED, 2026-12-11 — briefed, not started; waiting on the principal's approval of
the review tier. No pass has run.

Briefed 2026-12-11 UTC by a headless Opus 5.5 brief-writer (transcript `75a6882a`, messaging
name `atelier-e8`), started by a fleet health sweep (orchestrator session `e2724741`), writing
this brief only. Fable-gated: it runs only in a drain the principal approves.

Started by: e2724741-ba30-48b8-8037-2ab328f7a281

**Pass type:** code and contract cold pass, per `docs/method/REVIEW.md` rule 4. Three tools and
one contract land together: `instruments/ccci` (new), `tools/pins.py --child-ref remote`, and
`instruments/ccfleet`'s weekly `reset_utc` and the review queue's contract (a brief's starter is
refused the brief; one seal per drain). The fleet prompts, `RECORD.md`, `TOOLBOX.md` and the
dispatch brief now tell every session to wait for CI with `ccci wait`, and the queue contract is
a gate. A skill, template, schema or gate is doctrine by function (`skills/review/brief.md`), so
findings on those parts are recorded and the principal rules on them (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Where it can run:** any checkout of this repo holding the delta, on a machine with an
authenticated `gh` for the optional live read below. No live system is written.
**Size of this pass:** large: 26 files, 1,967 lines added and 78 removed in the path-scoped
range diff, about two thirds of it code and tests (`ccci` 322 + 436 test lines, `pins.py` 256 +
206, `ccfleet` and the reference queue 164 + 213), the rest man pages, skills and doctrine text.
It is never thinned to fit a budget.
**Finding prefix:** `FT` (`FT1`, `FT2`, …).
**Runs beside:** `160/1520` (shares `docs/method/session-open/dispatch-brief.md`), `160/1620`
and `160/1640` (share `tools/pins.py`), each briefed 2026-11-29 and pinned to its own earlier
delta. Judge only this delta in those files; a finding that belongs to one of those passes'
deltas is noted as such, not widened into this one.

## Spawn provenance

- **Author of the work under review:** queue run `862b74c2` (`atelier-7d`, Opus 5.5
  orchestrating Sonnet 5.5 workers, principal-opened by `/atelier:work run`) built and landed
  the delta on 2026-12-06 and queued this pass without taking it.
- **What it answers:** two hand-ups from private children (`320/1030`, `320/1050`), a finding
  relayed by a private repo's session (`210/830`, filed by session `bb956ba7`), and a hand-up
  from a private child's review drain (`210/730`, gaps 1 and 4).
- **Who wrote this brief:** headless brief-writer `75a6882a` (Opus 5.5), started by the fleet
  health sweep's orchestrator `e2724741`. Neither wrote any part of the subject. **Off-tier for
  review, disclosed: the brief-writer forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `862b74c2`, its workers and everything it
  started or instructed; `bb956ba7` and whatever sessions filed the `320/1030`, `320/1050` and
  `210/730` hand-ups; `75a6882a` (this brief's writer) and `e2724741`, which started it, with
  every brief-writer that sweep started.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its
  orchestrator: the item number, a quotation of the item's first line, a one-line note that the
  authoring run queued the pass and that three briefed passes share files, the house rules for
  writing a brief and where the held sibling goes. No author session contacted the
  brief-writer.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): the
  queue pointer `160/2060` whole; the four intent records whole, done notes and bar answers
  included; the delta's commit subjects (never a body; the diff was read as a path-scoped range
  diff, which carries no message); one recent brief and its held sibling, for house form. Its
  harness also loaded user-level and repo instruction files, which hold private context this
  brief does not carry. The lens prompts below were written after reading the author's bar
  answers and may overlap them; weigh them as possibly framed. Everything evaluative the
  brief-writer formed is in the held sibling.

## What the work is

The delta is every change to the paths below between `1ff86b89` (the last mainline commit
before the run's first building commit) and `a38f8656` (the commit that last edited the queue
pointer). Building commits, all on `main` by way of the run's merges (`66a62c7e`, `e0044b1e`,
`135360a0`, `4c93f234`):

| Commit | Subject | Closes |
|---|---|---|
| `6a2b2e51` | `ccfleet: a standing config holds the weekly reset (board 210/830)` | `210/830` |
| `5770b2cc` | `instruments: add ccci wait, the one CI wait, and point the fleet prompts at it` | `320/1030` |
| `6f42a7fa` | `pins: read a child's pin at its published mainline (--child-ref remote)` | `320/1050` |
| `c6275a20` | `method: the dispatch brief names ccci wait as the CI wait (320/1030)` | `320/1030` |
| `48720982` | `ccfleet: queue contract owes a brief's starter and one seal per drain (board 210/730 gaps 1, 4)` | `210/730` gaps 1, 4 |

`5eafe243` closed the four items and queued this pass; `a38f8656` widened the pointer. Both are
board-only, barred until act 2 (below).

**Out of scope inside the range:** `788885fc` (`tools: drop the retired session index from
pathscan, coldsweep, sizescan`, item `010/290`) lands in the same range and touches two in-scope
files: its `CHANGELOG.md` entry (*the retired session index leaves three scanners' lists*) and
its `tools/README.md` hunks about `docs/SESSIONS.md`. Read past those hunks; they are not this
pass's subject.

Paths in scope: `instruments/ccci`, `instruments/test_ccci.py`, `instruments/man/ccci.1`,
`instruments/README.md`, `instruments/ccfleet`, `instruments/test_ccfleet.py`,
`instruments/fixtures/review_queue_reference.py`, `instruments/man/ccfleet.1`,
`instruments/ccfleet.example.json`, `tools/pins.py`, `tools/test_pins.py`, `tools/README.md`,
`skills/fleet/brief-prompt.md`, `skills/fleet/worker-prompt.md`, `skills/fleet/adopt-prompt.md`,
`skills/fleet/task-prompt.md`, `skills/fleet/briefs.md`, `skills/fleet/sweep.md`,
`skills/fleet/plan.md`, `skills/fleet/pins.md`, `skills/review/run.md`,
`docs/method/RECORD.md`, `docs/method/TOOLBOX.md`,
`docs/method/session-open/dispatch-brief.md`, `docs/build/REPO-STANDARD.md`, `CHANGELOG.md`.

First confirm the tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor a38f8656 HEAD || echo MISSING
git diff 1ff86b89 a38f8656 -- <the paths above>        # the whole delta; a range diff prints no message
python3 tools/coldsweep.py --root . --commit 5770b2cc  # one commit at a time; likewise 6a2b2e51, 6f42a7fa, c6275a20, 48720982
```

Plain `git show` and `git log` with bodies are barred: they print the message body (the
author's account) before the diff, and reading is atomic (rule 1). `coldsweep` leaves the board
store and the session log out by default; do not name the queue pointer or the intent records
with `--path`. When briefed (at `eef26cce`), no commit after `a38f8656` had touched an in-scope
path. Judge the code as it stands at your HEAD, and say if a later commit has moved it.

**What it was built against.** The hand-ups' incidents and suggestions, open to you as the top
of each intent record (see *Deferred reading* for where to stop); `gh run list --commit`'s
behaviour with a short SHA (the incident in `320/1030`); the house's earlier lesson in
`instruments/ccclose` (`checkFloor` passes the full SHA and treats an empty list as a warning);
`CONCURRENCY.md`'s rules for a wait a worker writes (from `210/690`); `pins.py`'s report as it
stood (the floor-copy report, `COPY_BLOCKS_FROM`, `--head`, `--check`, exit codes); `ccfleet`'s
fixed `reset_utc` and the launched list keyed by it; the review queue contract in `man ccfleet`
(*The seal*) and `skills/review/run.md` as it stood, with one seal per reset and a brief refused
only to the session that wrote it.

## The claims the work makes

Extracted from the code's docstrings, the man pages, `tools/README.md`, `instruments/README.md`,
the skills and `CHANGELOG.md`, not evaluated. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

**`ccci wait`**
- It resolves any revision to the full SHA, passes a full SHA through unresolved (so a commit
  not fetched locally can be waited for), and never asks `gh` with a short one.
- It polls until every run at the commit has completed, and ends only when a confirming poll
  a few seconds later sees the same set of runs.
- Exit 0 only when every run passed (`success`, `skipped`, `neutral`); 1 any other completed
  conclusion, a cancelled run or a completed run with no conclusion; 2 no run appeared within
  `--grace` (and never once a run has been seen); 3 usage, git or `gh` error, including three
  `gh` failures in a row; 124 `--timeout` passed. A bare `ccci` exits 3, never 0.
- Only the newest run of each workflow is read, as `ccclose` reads it, so a re-run replaces
  the run it redid.
- It keeps its own clock; no `git` or `gh` call can hang it past 60 s.
- Every fleet prompt, `RECORD.md` § the floor at head, `TOOLBOX.md` and the dispatch brief now
  name it in place of a hand-rolled `gh run list -c <sha>` wait.

**`pins.py --child-ref remote`**
- Per child it runs `git fetch --quiet origin` (remote-tracking refs only; never a pull, never
  the child's branch or tree; no prompt; no gc; 120 s limit), takes the default branch from
  `refs/remotes/origin/HEAD`, else `origin/main`, and reads `CLAUDE.md` there by `git show`.
- The floor-copy comparison reads the same text as the pin.
- A child whose remote cannot be read is `remote-unread`: no pin, never the local value, and
  the run exits 2 even under `--check`.
- Both modes carry both readings (`local_pin`, `remote_pin`, `remote_ref`, `remote_state`,
  `pin_differs`, `pin_source`), and the table marks a child whose two readings differ.
- The default mode stays offline; `--floor` refuses the flag.
- `sweep.md` steps 1 and 6, `plan.md` and `pins.md` read with the flag.

**`ccfleet` weekly reset**
- `reset_utc` takes `"weekly:<Day> HH:MM"` (UTC, any case) as well as a fixed time; one
  function resolves it, at load, to the first such moment strictly after now, for drive, drain,
  pass and check alike. A bad form is refused at load (exit 64), naming both forms.
- A driver loaded before a reset stops at it; a run loaded at the reset itself starts the new
  budget.
- A driver hands each child its resolved reset in `CCFLEET_RESET_AT`; a child keeps it when it
  names the spec's weekday and time and ignores any other, so a pass started just before the
  reset never resolves to the one seven days after it.
- The launched list is keyed by the resolved reset. `check` prints the resolved time and the
  standing form as `reset_spec`.

**The queue contract (`210/730` gaps 1 and 4)**
- A brief carries `Started by: <session id>` on its own line, written by
  `skills/fleet/brief-prompt.md`; a queue's `next` and `take` refuse the brief to its writer
  and to its starter, and the reference queue also refuses to seal it.
- A seal is held per drain, keyed by `--by`; a second drain's seal never replaces the first's;
  `unseal` ends only the caller's; `ranked` and `unseal` print `other seals still open: ID, ID`;
  the drain log carries `unseal`'s line, and `skills/review/run.md`'s close reads it.
- A state file written under the old single `seal` is read as that run's seal.
- An adopter's own queue owes the same contract; the reference queue
  (`instruments/fixtures/review_queue_reference.py`) keeps it, with tests.

## Scope

The widest the work admits: whether each tool is the right answer to the incident it closes,
the designs, the code, the tests, the man pages, the skills and doctrine text that now route
every fleet session through these tools, and their behaviour on real repos. The lenses organise
it; they do not bound it. Anything not named a non-goal is in scope, and a non-goal that fences
off the risk is a finding.

**Non-goals:** `ccfleet`'s and `pins.py`'s behaviour as it stood before this delta, except where
the delta relies on it or alters it; the earlier `210/730` gaps 2, 3 and 5 (their pass is
`160/1980`); `788885fc`'s change; an adopter's own queue implementation, which is outside this
repo (but whether atelier's contract text is enough for one to be built correctly is in scope).

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything
   else. Among the places to look: that the set of runs `gh run list --commit <full sha>`
   returns, newest per workflow name, settled across two polls a few seconds apart, is the set
   CI will ever produce for that commit; that one wait shape fits every caller the prompts point
   at it (a just-pushed `HEAD`, an orchestrator's `origin/<branch>` in another checkout, a repo
   whose workflows are path-filtered or chained); that a child's published pin is what
   `refs/remotes/origin/HEAD` names after a fetch; that writing into a child's `.git` (a fetch)
   from a survey is harmless while other sessions work in it; that a weekly UTC weekday and time
   is the shape of the budget reset, and that an environment variable is a safe carrier for a
   driver's reset to its children; and that a `Started by:` line in a markdown brief becomes a
   refusal in a queue: trace, in this repo, every step from the line a brief-writer writes to the
   field the reference queue reads, and say which steps exist only as contract text.
2. **Correctness & quality.** Drive the real functions, do not reason about them. For `ccci`:
   construct `gh` replies through `$CCCI_GH` that should not end in exit 0 and try to get 0 (a
   second workflow appearing after the confirming poll, two runs of one workflow name from
   different events, a re-run attempt, a run whose status is `waiting`, `requested` or
   `pending`, `startup_failure`, `action_required`, `stale`, more than 100 runs, a JSON object in
   place of the list, a `gh` that fails twice then answers), and the too-tight direction (a
   genuinely green commit that must exit 0; a repo with no workflow for the event, which must
   exit 2, not 124). For `pins.py`: a child whose `origin/HEAD` is missing, stale after a
   default-branch rename, or names a branch that no longer exists; a child with no remote named
   `origin`; a fetch that fails or hangs; a `CLAUDE.md` absent at the remote ref; a remote pin
   abbreviated differently from the local one; `--check` with a `remote-unread` child and a
   behind child together. For the reset: resolve across the boundary in every direction (a
   minute before, at, a minute after; week, month and year wraps; a load on the reset weekday
   before and after the time), and feed `CCFLEET_RESET_AT` values a child could inherit (last
   week's, next year's on the same weekday, malformed) and record which a child keeps. For the
   queue: a state with the old `seal`, two drains sealing in turn, one unsealing, a lapsed
   other seal, a brief whose `started_by` is the asking `--by` at `seal`, `next` and `take`.
   Check the tests red on each way each change can be wrong (`REVIEW.md` § *A narrowing is
   judged both ways*).
3. **Completeness / harvest.** Every text that tells a session how to wait for CI, at any path
   in the repo and not only the ones the delta edited (a grep for `run list`, `run watch`,
   `CI green`, `pushed head`), and whether each now agrees with `ccci`'s exit codes (V3, V4,
   V5); every caller of `pins.py` and whether each that should read the published pin does;
   every reader of `reset_utc` and of the launched list's key; every place the house writes a
   brief (the fleet brief-writer, `/atelier:review brief`, the brief template, hand-written
   briefs) and whether each now writes `Started by:` where the contract needs it; whether the
   four incidents are each closed end to end, or only on atelier's side, and whether the
   records say which.
4. **Security & privacy**, mandatory. `ccci` and `pins.py` run `git` and `gh` as subprocesses
   with arguments from the command line and from repo state: check for argument injection
   (a revision or ref that begins with `-`, a branch name a child controls through
   `origin/HEAD`), and what a crafted `CLAUDE.md` at a child's remote ref can do (size cap, a
   pin pattern forged in prose). `pins.py --child-ref remote` fetches every child: check what
   a child's own git config can make that fetch run, and whether a survey of many children can
   leak or prompt for credentials. The queue's refusal is an authz gate: check whether a session
   can escape it by the form of its id, by omitting the line, or by a brief whose line names
   someone else. This repo is public: confirm the diff, man pages, skills, changelog and commit
   subjects name no private repo, host, client, person or estate fact
   (`docs/PERSONAL-DATA.md`), and that the hand-ups' private origins are described by class
   only. Aim `/security-review` at the in-scope Python diff (`instruments/ccci`,
   `instruments/ccfleet`, `instruments/fixtures/review_queue_reference.py`, `tools/pins.py`)
   as the floor under this lens, not a discharge of it; its markdown exclusion makes it blind
   to the man pages and skills. Never run it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, 2026-12-11 between 07:27 and
08:04 UTC at `eef26cce`, from the repo root unless the line says otherwise, on Python 3.14.6 and
`gh` 2.96.0, with other sessions live on the machine (load about 6 on 12 cores at the start).
Check `uptime` first.

```
cd instruments && python3 -m unittest test_ccci
cd instruments && python3 -m unittest test_ccfleet
cd tools && python3 -m unittest test_pins
python3 -m unittest discover -s tools -p 'test_*.py'
python3 -m unittest discover -s instruments -p 'test_*.py'
ccci wait -C . a38f8656 --json --timeout 60
```

Observed:

- `test_ccci`: 42 tests, OK (6.5 s).
- `test_ccfleet`: 200 tests, OK (314 s, a loaded machine).
- `test_pins`: 55 tests, **3 failures**: `ChildPinAtItsPublishedMainline.test_cli_json_carries_both_readings_and_the_mode`,
  `PublishedMainlineReference.test_default_fetches_and_measures_against_origin_main` and
  `RealRepos.test_report_exit_codes`, each asserting exit 0 from a `pins.py` subprocess and
  getting 1. The first is new in this delta. The authoring run recorded 55 green, and CI was
  green at `eef26cce` on 2026-12-06. Re-derive the cause yourself; whether it is this delta's,
  and whether it reds CI on the next push, is yours to establish.
- Full `tools/` discovery: 3,786 tests, **3 failures**, the same three `test_pins` tests and no
  others (1,261 s).
- Full `instruments/` discovery: 485 tests, OK (399 s).
- `ccci wait` live, read-only, against this repo's own CI at `a38f8656`: exit 0, one run
  (`floor`, success), 7.4 s.

The run's claims of tests "in both directions" and "across the boundary" are claims: re-derive
them by breaking each change (make `ccci` end on the first all-complete poll; make `pins.py`
fall back to the local pin on a failed fetch; make `resolve_reset` return the previous
occurrence; make `barred` ignore `started_by`; make `seal` replace every other seal) and record
which tests red each way.

**Live reads:** optional, read-only. `ccci wait` against a commit of this repo's own CI, as
above, shows real `gh` output; a public repo of your own with a path-filtered or chained
workflow would test the settle window. `pins.py --child-ref remote` against an estate checkout
fetches every child's remote: if you run it, say so, quote nothing beyond a row's class (this
repo is public) and name no child. Synthetic fixtures, as the test files build, are enough to
close every lens. **Live writes:** none, NOT RUN and not owed. Never push to, re-run or cancel a
CI run, and never write a seal into a live queue's state.

## House rules for this run

- **Live systems:** none written. No push beyond the orchestrator's own landing of the records,
  no write to GitHub.
- **Never print a secret** or any personal data; this repo is PUBLIC. Quote no secret, email
  address, home path, private repo name or estate fact.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file,
  your review log and throwaway probe files in your scratchpad. Other sessions and passes are
  live on this machine: touch nothing outside your worktree and scratchpad.
- One heavy process at a time, foreground, with a long timeout (`test_ccfleet` and the full
  `tools/` discovery take minutes).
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

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/sessions/`, every prior verdict and
brief in `docs/reviews/` other than this file (earlier passes on `ccfleet`, `pins.py` and the
queue included), every item under `docs/roadmap/160-doctrine-review-owed/` beyond its title
(the queue pointer carries the author's account of the pass), the message bodies of every
commit in the range (the building commits, the run's merges, `5eafe243` and `a38f8656`), and,
in each intent record below, everything from its `✅ **Done` paragraph on (for `210/730`, from
`✅ **Gaps 1 and 4 done` on): the author's account and its bar answers.

- `docs/roadmap/320-child-filed-findings-via-pointing-up/1030-hand-up-ci-wait-on-a-short-sha-never-sees-the-runs.md`
- `docs/roadmap/320-child-filed-findings-via-pointing-up/1050-hand-up-pins-reads-a-childs-pin-from-its-local-checkout.md`
- `docs/roadmap/210-instruments-open-features/830-a-standing-sweep-config-cannot-set-its-reset.md`
- `docs/roadmap/210-instruments-open-features/730-five-review-drain-tooling-gaps-from-a-two-drain-run.md`

Above those lines, each incident, its class and its suggested fix are open to you and are the
intent you judge against; in `210/730` the earlier notes on gaps 2, 3 and 5 are open as context.
The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a title.
Do not read the authoring session's transcript.

**This brief's held sibling is not in the tree.** Its file name is
`2026-12-11-0725-fleet-tooling-ccci-pins-ccfleet-cold.deferred.md`. Whoever orchestrates the
pass holds it outside the repo and every worktree and releases it to you only after your act 1
is committed; by count it holds 4 sets of the author's account (one per item) and 9
observations of the brief-writer's. Never look for it in git history, other checkouts,
scratchpads or temporary directories. Run by hand with no orchestrator, you open it yourself,
as a deliberate second act, after act 1 is committed, and disclose when.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/1030-hand-up-ci-wait-on-a-short-sha-never-sees-the-runs.md \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/1050-hand-up-pins-reads-a-childs-pin-from-its-local-checkout.md \
  --also-exclude docs/roadmap/210-instruments-open-features/830-a-standing-sweep-config-cannot-set-its-reset.md \
  --also-exclude docs/roadmap/210-instruments-open-features/730-five-review-drain-tooling-gaps-from-a-two-drain-run.md \
  --also-exclude docs/ROADMAP.md \
  "ccci|run list|run watch|child-ref|remote-unread|reset_utc|weekly:|CCFLEET_RESET_AT|Started by|started_by|other seals"
```

The intent-record exclusions bar each record whole from the sweep; read its open part above
the line named above by hand, stopping there. `--include-barred` only with disclosure in the
verdict.

## Process

**Act 1.** Reproduce the floor first: the re-run lines. Work the lenses and your own
assumptions. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier and the model you find yourself running as, any orchestrator with
its spawn prompt, what you read, the UTC day, the HEAD you pinned), per-lens answers, each
constructed case with the exact probe and its result, V1–V7 each answered or discharged with
grounds, each load-bearing assumption damaged or confirmed with its probe, findings with stable
IDs (prefix `FT`), severities (MAJOR / MODERATE / minor / note) and the *reproduced* / *risk*
label, an overall PASS / PASS-WITH-FINDINGS / FAIL line with counts and the MAJOR count first,
a re-run ledger, the method record `REVIEW.md` § *The lifecycle* requires, and a follow-up
checklist. Then STOP: act 1 is committed, unrevised, **before** the sibling is opened. Edit no
other file.

**Act 2.** Open the sibling and the barred records; screen the range's commit bodies. Append
`### Reconcile` beneath your verdict, with per-finding notes against the author's account and
the brief-writer's observations, any finding formed at reconcile marked as such with an `FT` id
after your last, and the overall line restated, MAJOR count first. Never revise act-1 text.
Then the sibling is folded in below the reconcile, minus anything private it names (it says
what).

Record every finding and apply none to the skills, prompts, doctrine text or the queue
contract: those are doctrine by function, and the principal rules on each after a
plain-language account (rule 3). Findings on the tools' code alone are ordinary code under
rule 3, but this pass applies nothing either; the fixes are the next session's. Counsel per
finding is welcome, labelled as counsel and kept beneath it. Under the overall verdict, say
plainly in four lines, for the principal deciding whether to keep each change: whether a fleet
session can now read CI green when it is not; whether a sweep can now verify a pin bump that
did not land; whether an unattended sweep stops at each week's reset and no other moment; and
whether a drain session can still run a brief its own brief-writers wrote.
