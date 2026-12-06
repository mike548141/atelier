# Cold review — `/atelier:fleet plan`, `/atelier:fleet briefs` and `ccfleet close` (`160/2000`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2000-rule-4-cold-pass-queued-fleet-plan-and-ccfleet-close.md`
**Status:** QUEUED, 2026-12-06 — briefed, not started; waiting on the principal's approval of
the review tier. No pass has run.

Briefed 2026-12-06 UTC by a headless Opus 5.5 brief-writer (transcript `7f73ffe4`), started by a
fleet health sweep (orchestrator session `5ceec9c9`), writing this brief only. Fable-gated: it
runs only in a drain the principal approves.

**Pass type:** doctrine, design and code cold pass, per `docs/method/REVIEW.md` rule 4 (the
queue pointer's words: "doctrine cold pass"). Two skills a principal approves spend from, a
skill that decides which reviews get briefed, a change to the review plan's definition of
*owed*, and a read-only instrument whose clean table is read as "every launched session
closed". Doctrine by function, so findings are the principal's to decide (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Where it can run:** any checkout of this repo for the text and the tests. The live reads below
(a kit folder's logs, past sessions' costs, `ccclose` on real sessions) need the principal's
laptop; a sandboxed or cloud lane marks them NOT RUN with that ground.
**Size of this pass:** medium to large: three skill files (259 lines), edits to three more,
about 300 lines of Python in `ccfleet` with 236 lines of tests and a 104-line man-page section,
and a live run of `ccfleet close` and of the plan's cost reading. It is never thinned to fit a
budget.
**Finding prefix:** `FP` (`FP1`, `FP2`, …).

## Spawn provenance

- **Authors of the work under review:** queue run `73f853c9` (`atelier-19`, Opus 5.5
  orchestrating an Opus 5.5 worker, principal-opened, 2026-11-30 UTC) built `fleet plan`,
  `ccfleet close` and the `stamp_dir` counter; session `bb956ba7` (`atelier-fe`, Opus 5.5,
  principal-opened, 2026-12-05 UTC) built `fleet briefs`, the **sent back** rows and the step-5
  ceiling, and widened the pointer; session `a785503e` (`atelier-28`, Opus 5.5, principal-opened,
  2026-12-05 UTC) landed the one-line follow-on `0da09bf5`. Each queued or widened the pass and
  takes none of it.
- **Who wrote this brief:** headless brief-writer `7f73ffe4` (Opus 5.5), started by the fleet
  health sweep's orchestrator `5ceec9c9`. Neither wrote any part of the subject. **Off-tier for
  review, disclosed: the brief-writer forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- ⚠️ **The brief-writer ran under the subject.** Its own instructions were
  `skills/fleet/brief-prompt.md` filled in by `ccfleet`, and it applied that file's method step
  2 (the bar skip (d)) to this very item and wrote the brief. The pass weighs that run as one
  instance of the behaviour under review, not as evidence the skip works.
- **Barred from running or orchestrating this pass:** `73f853c9`, its workers and everything
  it started or instructed; `bb956ba7` and `a785503e` (authors); `7f73ffe4` (this brief's
  writer) and `5ceec9c9`, which started it, with every brief-writer that sweep started.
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
  queue pointer `160/2000` whole (its bar answers, questions and test evidence, moved into the
  held sibling, not repeated here); the first lines of intent records `210/740`, `210/750` and
  `210/820` (by `grep`); the board item `210/790` whole; the header and a few `grep` lines of the
  session files `2026-12-05-2018-fleet-briefs-command.md` and
  `2026-12-05-2307-fleet-briefs-hint-stale.md`, read to name the authors; one earlier brief, for
  house form, and the earlier brief `2026-12-06-0150-…` and `2026-11-24-2141-…` by `grep` only,
  to check neither covers this subject. It read every commit body-free with `coldsweep` or
  `git show --stat` with the body filtered out. Its harness also loaded user-level and repo
  instruction files, which hold private context this brief does not carry. Everything
  evaluative it formed is in the held sibling.

## The acceptance test

The principal's words that bear on this pass, verbatim from the subject's own text:

- On sweeping, quoted in `skills/fleet/plan.md`: *"also feed this to atelier for its board to
  improve / address these points"*. The plan records that he agreed to sweep a few repos at a
  time.
- Commissioning `/atelier:fleet briefs`, 2026-12-05, quoted in `skills/fleet/briefs.md`: *"we
  should have a atelier fleet command that writes the briefs that meet the bar in each repo so
  that we are ready for a review drain"*.
- On briefs, from the rulings the fleet prompt quotes: *"I don't want you to write briefs for
  just anything you think maybe it should have a review, only the work we know needs a review
  gets a brief written"* (2026-11-14) · *"We are ONLY writing briefs for work that REQUIRES a
  fable review"* (2026-11-09).

Judge the work against those words and against what it claims of itself: that the plan shows,
before any session starts, a sweep's jobs and a measured (never invented) cost and share of the
weekly budget, and changes nothing but `pins.py`'s fetch; that `fleet briefs` writes every owed
brief and only those, with no owed review lost to a writer's skip; that a **sent back** row is
neither briefed again nor silently dropped; and that `ccfleet close` never reads a session or a
repo as closed when it is not.

## What the work is

Six commits on `main`, read body-free:

| Commit | Subject | In scope |
|---|---|---|
| `9ee56e02` | `fleet: add a plan action that sizes and prices a sweep before it launches` | `skills/fleet/plan.md` (new), `skills/fleet/SKILL.md`, the pointer before step 1 of `skills/fleet/sweep.md`, `README.md`, `.claude-plugin/*.json`, `tools/test_subject_skills.py` |
| `4c087911` | `ccfleet: add close, which runs ccclose on every session a drain launched` | `instruments/ccfleet` (`close` and its helpers), `instruments/man/ccfleet.1`, `instruments/test_ccfleet.py` (`FleetClose`), `skills/review/run.md` § *Close* step 6 |
| `76edb601` | `ccfleet: give a launch's worktree a counter when its second is taken` | `instruments/ccfleet` (`stamp_dir`, the branch name in `run_one`) |
| `713e4452` | `fleet: /atelier:fleet briefs, the owed briefs alone, ready for a drain` | `skills/fleet/briefs.md` (new), `skills/fleet/brief-prompt.md` (skip (d), the owed sentence), `skills/fleet/sweep.md` (step 6a, the limits line), `skills/fleet/SKILL.md`, manifests, `README.md`, `CHANGELOG.md`, tests |
| `dc524144` | `fleet: one finder for sent-back rows; sweep's ceiling is the adopter's; board 490` | `skills/review/plan.md` steps 1 and 5, `skills/fleet/briefs.md`, `skills/fleet/sweep.md` step 5, `CHANGELOG.md`, tests. **Not** the `490` board items it adds |
| `0da09bf5` | `fleet: sweep step 5 names the live ceiling file` | `skills/fleet/sweep.md` step 5, one test line |

`0da09bf5` is not named in the pointer: the brief-writer added it because it amends the
step-5 concurrency text the widened pointer names and claims a live control
(`<kit_dir>/max`). Drop it with grounds if you judge otherwise; the choice is reviewable.

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor 0da09bf5 HEAD || echo MISSING
python3 tools/coldsweep.py --root . --commit 9ee56e02
python3 tools/coldsweep.py --root . --commit 4c087911
python3 tools/coldsweep.py --root . --commit 76edb601
python3 tools/coldsweep.py --root . --commit 713e4452
python3 tools/coldsweep.py --root . --commit dc524144 --path skills --path tools --path CHANGELOG.md
python3 tools/coldsweep.py --root . --commit 0da09bf5
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff,
and reading is atomic (rule 1). `coldsweep` leaves the board store out by default; do not name
the queue pointer or an intent record with `--path`. Judge the files as they stand at your
HEAD, not only the diffs: when briefed (at `92375bd9`), the in-scope skill files had no commit
after `0da09bf5`, and the `close` code no commit after `4c087911`.

**What it was built against.** `ccfleet close` consumes `ccclose --json` (`instruments/ccclose`,
its man page and tests). `ccclose` itself is not in scope, but its JSON is the contract `close`
reads, and it changed after `close` landed (`cff1ec94`, 2026-12-06). `fleet plan` reads
`tools/pins.py`, `ccfleet plan --json`, the kit's `logs/run-<label>.out` and session JSON logs,
and `instruments/ccrepo`; it cites `docs/method/ECONOMICS.md` (*Draw-down rate*) and
`/atelier:review plan` step 4. `fleet briefs` runs `ccfleet drive --serial-per-repo` and
`/atelier:review plan`. Read each where the subject leans on it.

## The claims the work makes

Extracted, not evaluated. They are the authors' claims to test, not settled scope. Name your
own load-bearing assumptions first (lens 1).

**`/atelier:fleet plan`.** It is read-only end to end but for `pins.py`'s fetch (moving
remote-tracking refs only; `--head` skips it). It scopes as the sweep does, taking a narrowing
only from words the principal typed, never from the skill call's own arguments. Its pin gap and
floor come from `pins.py` alone; its owed reviews from `ccfleet plan --json`'s `owed` list. It
keeps no copy of `sweep.md`'s job list, reading it as it stands, yet prints one "at the time of
writing". Each job's cost is measured from the `run-<label>.out` START line to the session's JSON
log (`total_cost_usd`, subagents included; `duration_ms`), with `ccrepo --session <id> --fx usd
--json` as fallback; a job's kind is told from the jobs file; a cut-off job counts as the sum of
its runs. A row shows median to maximum with `n=`, thin below three, never priced up for size.
The share is cost over a calibration from two meter readings and `ccrepo --since <date> -g hour
--fx usd --json`, held only for the model mix it was taken over; with none, the share is shown
as not calibrated. The total is a span, not a confidence interval. It asks nothing, and words the
one question the sweep would put.

**`/atelier:fleet briefs`.** It is the one home of fleet briefing (`sweep.md` step 6a runs it).
Its worklist is `/atelier:review plan`'s owed, not yet briefed list; candidates and sent-back
rows are not on it; two rows on one subject get one brief; a row the session built stays
unbriefed. A typed command is the go-ahead; a casual phrase asks once. One writer at a time per
repo, in a `kit_dir` of its own. Each result is verified at the pushed head, never on the
writer's word, and the plan is re-run. The bar is the writer's to apply; only a clear fail is
sent back, with a `🎯 Not owed, for the principal` line, and a sent-back row stays visible as
**sent back** in `/atelier:review plan` until he rules, so no later run briefs it again. Writing
a brief is not review work.

**`skills/review/plan.md` steps 1 and 5.** A row whose item carries an unruled `Not owed` line
is **sent back**: listed, never briefed or ranked. The adopter's `queue.owed` applies this
definition, and a difference is a defect.

**`skills/fleet/sweep.md`.** Step 5 runs at the config's `max_concurrent` with no `--max` unless
the principal names a figure; the ceiling is live in `<kit_dir>/max`. The pointer before step 1
places the plan before step 5. Step 6a delegates to `briefs.md`.

**`ccfleet close`.** It walks `<kit_dir>/logs/*.json`, names each session and repo from the
`.end` file, the log's JSON and the `*.out` START lines in that order, skips dry runs, and runs
`ccclose --session <id> --root <repo> --json` (niced, the file beside `ccfleet`, never from
`PATH`), one at a time. A running session reads `running`, a log naming no session or no repo
reads `warn`, a `ccclose` giving no JSON reads `fail`, never `pass`. It lists each repo where no
session's `session-record` check passed and one failed or warned. It writes nothing; exit 1 when
a session failed, 0 otherwise, 64 on usage. `--since` and `--day` window by the log's start.
`run.md` step 6 names it as the walk, with the manual form as fallback.

**`stamp_dir`.** A launch's worktree parent is `<label>-HHMM`, then `HHMMSS`, then
`HHMMSS-2`, `-3`…, and the branch name for a repo with no remote carries the same counter.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
real behaviour, for the three actions and the instrument. The lenses organise it; they do not
bound it. Anything not named a non-goal is in scope, and a non-goal that fences off the risk is
a finding.

**Non-goals:** `ccclose` itself, beyond the JSON contract `close` reads; the `490` board items
`dc524144` adds; `drive`, `drain` and the gate beyond what step 5's text and the `max` file
claim of them (`160/1980`'s brief covers the drain gate); `/atelier:review plan` beyond the
sent-back change.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Among the places to look: that past jobs' cost predicts a sweep's (with size unpriced, and the
   floor moved or not); that a meter calibration over one window transfers to another; that a
   reader of a skill file can apply "read-only" and "never from the call's own arguments"
   without a tool enforcing them; that a writer started from a prompt can be trusted to send
   back only clear fails, and what sees a wrong one; that one finder (`/atelier:review plan`)
   and one reader (`ccfleet plan --json`'s `owed`) give the same rows, including sent-back ones;
   that a `ccclose` reading per session, grouped by repo, answers "did each repo get its record".
2. **Correctness & quality.** Drive `ccfleet close` on real kit logs and on crafted ones (a
   resume, a fold, a log with no `.end`, a repo name holding dashes, a label that prefixes
   another repo's name); check `close_summary` against `ccclose --json` as it is now, not
   against the test's stub; drive `stamp_dir` and the branch name across a second boundary.
   Run the plan by hand on this machine and check each number it would show against its source.
   Read the skills for internal contradiction and for a step a model would misread.
3. **Completeness / harvest.** Every other text that states these rules (V3, V4, V5): the
   router, the menu, `README.md`, manifests, `CHANGELOG.md`, `run.md`, `review/plan.md`, the
   other fleet prompts, `ccfleet --doc` and the man page; whether `review plan`'s own instrument
   path knows a sent-back row; prior art (`/atelier:review plan` step 4's pricing, `ccfleet
   plan`'s cost history) that `fleet plan` should match or reuse.
4. **Security & privacy**, mandatory. This repo is public. At design altitude: whether `close`'s
   table or JSON, or the plan's table, prints anything private into a session or a record
   (paths, repo names, a session's failing-check text); whether `fleet briefs` or the sent-back
   line can carry a private repo's name onto a public surface; what the writers are granted
   (`sweep.md` limits; `man ccfleet` THREATS). At code altitude: `close` shells out with values
   read from log files and `.out` lines that a session can write (argument injection, path
   traversal through a repo name into `--root`); check against OWASP ASVS (V5 validation, V12
   files) rather than memory. `/security-review` reads the session's pending diff, not landed
   commits, and skips markdown: discharge it in one line with grounds and do this lens by hand.
   Never run it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran these once, 2026-12-06 02:34–02:43 UTC at
`92375bd9`, with Python 3.14.6, load average about 6 to 8 on 12 cores. Check `uptime` first:
other sessions run on this machine.

```
cd tools && python3 -m unittest test_subject_skills test_templates
cd instruments && python3 -m unittest test_ccfleet.FleetClose
cd instruments && nice -n 10 python3 -m unittest test_ccfleet.FleetClose
cd instruments && python3 -m unittest test_ccfleet
```

Observed: `test_subject_skills test_templates` ran 105, OK. `FleetClose` plain ran 13, OK.
**`FleetClose` under `nice -n 10` ran 13 with 8 failures**, each reading "ccclose gave no JSON
(exit 1)" from the test's stand-in `ccclose`; a separate probe on this machine showed Python's
`os.nice(0)`, which the stand-in calls, raising `PermissionError` in a process niced 15 (the
outer 10 plus `close`'s own `nice -n 5`). That matches the symptom on board item `210/790`. The
full `test_ccfleet` module, run plainly, ran 185 in 414 s, OK.

**Live reads**, read-only, on the principal's laptop: `ccfleet close` (table and `--json`, and
with `--day`) against a real `kit_dir` from a past drain or sweep; `ccclose --json` on one of
those sessions by hand, to compare; `ccfleet plan --json`; `pins.py --json` with `--head` (no
fetch); `ccrepo --session <id> --fx usd --json` for a past job, against that job's JSON log.
The brief-writer ran none of these. The plan's fetch, any `drive`, `briefs` or `sweep` run and
any brief written are live writes: **NOT RUN**, and stay not run in the pass; judge them from the
text and a dry run (`ccfleet drive <jobs> --dry-run` with a jobs file in your scratchpad, if it
starts nothing).

## House rules for this run

- **Live systems:** read-only. No sweep, drive, drain, brief-writer or session launched, no
  fetch, no edit to a kit folder, a config, a log or a held sibling; a check that needs a write
  is marked NOT RUN, with why. No push beyond the orchestrator's own landing of the records, no
  write to GitHub.
- **Never print a secret** or any personal data. A kit's logs name private repos and paths: cite
  them by count and role, never by name, in the verdict and your log. Delete scratch copies when
  the pass ends.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside
  your worktree and scratchpad.
- One heavy process at a time, foreground, with a long timeout.
- This pass is pending while you run it: anything you write to a pointer or a commit subject
  before act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This
  repo is PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Review deep, not fast: a finding needs a probe or a re-derived figure behind it, and says
  whether it is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a finding is fixed
  before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever
your spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway,
disclose what. Do not run `ccopen` at start-up: it prints session-file names.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every
prior verdict in `docs/reviews/`, every item under `docs/roadmap/160-doctrine-review-owed/`
beyond its title (the queue pointer carries the authors' bar answers and questions), the
landing commits' message bodies, and beyond their first line:

- `docs/roadmap/210-instruments-open-features/740-the-review-drains-close-checks-each-launched-sessions-close.md`
- `docs/roadmap/210-instruments-open-features/750-a-fleet-sweep-is-sized-and-paced-before-it-launches.md`
- `docs/roadmap/210-instruments-open-features/820-a-fleet-command-that-writes-only-the-owed-briefs.md`

(the intent records, each carrying an author's account; the principal's words that bear on this
pass are quoted above from the subject itself). Board item `210/790` is a defect report by
another session, not an author's account, and is not barred. The board index,
`docs/ROADMAP.md`, lists items by title; read no further in it than a title. Do not read the
authoring sessions' transcripts.

**This brief's held sibling is not in the tree.** Its file name is
`2026-12-06-0239-fleet-plan-briefs-and-ccfleet-close-cold.deferred.md`. Whoever orchestrates the
pass holds it outside the repo and every worktree and releases it to you only after your act 1
is committed; by count it holds 5 questions, 5 facts of the authors' account and 3 observations
of the brief-writer's. Never look for it in git history, other checkouts, scratchpads or
temporary directories. Run by hand with no orchestrator, you open it yourself, as a deliberate
second act, after act 1 is committed, and disclose when.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/740-the-review-drains-close-checks-each-launched-sessions-close.md \
  --also-exclude docs/roadmap/210-instruments-open-features/750-a-fleet-sweep-is-sized-and-paced-before-it-launches.md \
  --also-exclude docs/roadmap/210-instruments-open-features/820-a-fleet-command-that-writes-only-the-owed-briefs.md \
  --also-exclude docs/ROADMAP.md \
  "fleet plan|fleet briefs|ccfleet close|sent back|Not owed"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first: the re-run lines, then the live reads. Work the lenses
and your own assumptions. Append your verdict below a `---` divider in THIS file: provenance
repeated (how you were spawned, your tier and the model you find yourself running as, any
orchestrator with its spawn prompt, what you read, the UTC day, the HEAD you pinned), per-lens
answers with one line for each of the three actions, the `review/plan.md` change and the
instrument, V1–V7 each answered or discharged with grounds, each load-bearing assumption
damaged or confirmed with its probe, findings with stable IDs (prefix `FP`), severities (MAJOR /
MODERATE / minor / note) and the *reproduced* / *risk* label, an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts and the MAJOR count first, a re-run ledger, a
live-behaviour ledger (each NOT RUN with its grounds), the method record `REVIEW.md` § *The
lifecycle* requires, and a follow-up checklist. Then STOP: act 1 is committed, unrevised,
**before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen the landing commits' bodies. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions,
the authors' account and the brief-writer's observations, any finding formed at reconcile
marked as such with an `FP` id after your last, and the overall line restated, MAJOR count
first. Never revise act-1 text. Then the sibling is folded in below the reconcile, minus
anything private it names (it says what).

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.
Under the overall verdict, say plainly in three lines, for a reader deciding whether to trust
these tools: whether the plan's figures can be approved from as shown; whether `fleet briefs`
can lose or repeat an owed brief; and whether a clean `ccfleet close` means every session closed.
