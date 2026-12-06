# Cold review — `ccfleet`'s live gate and per-brief result files, `ccclose`'s per-unit launch proofs, wakeup stop and shell walk, and `run.md` § *Close* step 6 (`160/1980`)

**Board:** `docs/roadmap/160-doctrine-review-owed/1980-rule-4-cold-pass-queued-drain-gate-result-keys-close-proofs.md`
**Status:** QUEUED, 2026-12-06 — briefed, not started; waiting on the principal's approval of
the review tier. No pass has run.

Briefed 2026-12-06 UTC by a headless Opus 5.5 brief-writer (transcript `31cb3a2d`), started by a
fleet health sweep (orchestrator session `5ceec9c9`), writing this brief only. Fable-gated: it
runs only in a drain the principal approves.

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4 (the queue
pointer's words). `ccfleet` paces every review drain and writes the verdict files a drain's
close counts; `ccclose` decides whether a session's launched work is proven finished;
`skills/review/run.md` § *Close* is doctrine every drain follows. All three are doctrine by
function under rule 3.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Size of this pass:** medium: about 790 changed lines over six commits, two subjects folded
into one open pass by the pointer's widening (one open pass per subject). It is never thinned
to fit a budget.
**Finding prefix:** `DG` (`DG1`, `DG2`, …).

## Spawn provenance

- **Authors of the work under review:**
  - `964ff930`, `36d5a588`, `eb68ce1a`: queue run `73f853c9` (`atelier-19`, Opus 5.5
    orchestrating Sonnet 5.5 workers, principal-opened, 2026-11-30 UTC) and the workers it
    dispatched, per the queue pointer and the commits' trailers.
  - `dae742ac` (a test-margin fix to `ccclose.test.js`, Opus 5.5 by its trailer), landed
    between the delta commits in the same window; treat whoever committed it as an author.
  - `cff1ec94` and the `CHANGELOG.md` hunk of `fcc22db4`: queue run `3649656e` (Opus 5.5
    orchestrating a Sonnet 5.5 worker, principal-opened, 2026-12-05 UTC) and its worker.
  - Each author queued or widened the pass and does not take it.
- **Who wrote this brief:** headless brief-writer `31cb3a2d` (Opus 5.5), started by the fleet
  health sweep's orchestrator `5ceec9c9`. Neither wrote any part of the delta. **Off-tier for
  review, disclosed: the brief-writer forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `73f853c9`, `3649656e`, their workers and
  everything else either started or instructed (the authors), and whoever committed `dae742ac`;
  `31cb3a2d` (this brief's writer) and `5ceec9c9`, which started it.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its
  orchestrator: the item number, a quotation of the item's first line, the house rules for
  writing a brief and where the held sibling goes. It carried no framing of the delta. No
  author session contacted the brief-writer.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): the
  queue pointer `160/1980` whole (its bar answers and *Questions for the pass*, moved into the
  held sibling, not repeated here); the intent records `210/730`, `210/740`, `210/760` and
  `210/800` whole; the first forty lines of the sibling pointer `160/2000`; the message bodies
  of the delta commits, of `4c087911`, `76edb601`, `5011f267` and `fcc22db4` (printed by `git
  show --stat` before the brief-writer switched to `coldsweep`); the delta read body-free through
  `coldsweep` (`eb68ce1a` whole, the `ccfleet` and manual hunks of `964ff930`, the design-note
  and manual hunks of `36d5a588`, the new function names of `36d5a588` and `cff1ec94`, the
  `CHANGELOG.md` hunk of `fcc22db4`); `REVIEW.md` § *Whether work earns a review at all* and
  rule 4; the brief action; one earlier brief, down to its process section, for house form. It
  did **not** open any prior verdict or any session file. Its harness also loaded user-level and
  repo instruction files, which hold private context this brief does not carry. Everything
  evaluative it formed is in the held sibling.

## The acceptance test

The principal's words that bear on this pass, as the intent records give them (verbatim where
quoted):

- On the review drain's close (`210/740`): he asked whether the transcripts themselves had been
  checked, rather than the drain relying on exit codes or vanished processes. That is the intent
  record's paraphrase of his question; his exact words are not on the record.
- On `ccclose`'s pipe-reader defect (`210/800`): *"sounds like something to report to atelier
  as a potential defect to investigate and fix"*.

And the house rule `ccclose` check 15 implements, from its earlier ruling (2026-11-22): *"Any
work started by a session including sub agents, background tasks, sessions spawned or whatever
must be checked for by ccclose and it must report that as a blocker to the session closing."*

Judge every state against those words and against what the tools' docstrings, design note,
manual pages, `run.md` and the changelog claim. A close check must not state that launched work
ended more strongly than its evidence holds (V1 applies to the tool's output as much as to
prose); a pacing gate must not loosen without the operator's act; a pass's verdict file must not
be lost or mislabelled by a later pass.

## What the work is

Six commits on `main`, grouped by what they build. Read each body-free.

| Group | Commit | Subject | Paths in scope |
|---|---|---|---|
| Gaps 2 and 3 (`ccfleet`) | `964ff930` | `ccfleet: make the headroom gate live and keep every pass's result file` | `instruments/ccfleet`, `instruments/man/ccfleet.1`, `instruments/test_ccfleet.py` |
| Gap 5 (`ccclose`) | `36d5a588` | `ccclose: show a multi-launch command ended per unit, and read ccfleet END lines` | `instruments/ccclose`, `instruments/ccclose.design.md`, `instruments/man/ccclose.1`, `instruments/ccclose.test.js` |
| Gap 5 test fix | `dae742ac` | `ccclose: test: widen check 15 leg 4's clock margin so load cannot fail it` | `instruments/ccclose.test.js` |
| `210/740` (doctrine) | `eb68ce1a` | `review: run.md Close checks how each launched session closed` | `skills/review/run.md` |
| Widening: `210/760`, `210/800` | `cff1ec94` | `ccclose: end wakeups a stop cancels, see through a subshell fallback, drop the index grace` | the four `ccclose` paths |
| Widening: changelog | `fcc22db4` | `board: close 210/760 and 210/800, 010/290 part 1, widen 160/1980` | `CHANGELOG.md` only |

`dae742ac` is not named on the pointer; it changes the same test file between the delta commits
and is read with gap 5. `fcc22db4` also touches board files, which are barred until act 2: pass
`--path CHANGELOG.md`. The removal of the retired-index grace in `cff1ec94` (`010/290` part 1)
is a dated removal the pointer says needs no pass of its own; read it only as it shares a
commit with the rest.

First confirm the tree holds the delta, then read each commit body-free:

```
for c in 964ff930 36d5a588 dae742ac eb68ce1a cff1ec94 fcc22db4; do
  git merge-base --is-ancestor $c HEAD || echo "MISSING $c"; done
python3 tools/coldsweep.py --root . --commit 964ff930 --path instruments/ccfleet \
  --path instruments/man/ccfleet.1 --path instruments/test_ccfleet.py
python3 tools/coldsweep.py --root . --commit 36d5a588 --path instruments/ccclose \
  --path instruments/ccclose.design.md --path instruments/man/ccclose.1 \
  --path instruments/ccclose.test.js
python3 tools/coldsweep.py --root . --commit dae742ac --path instruments/ccclose.test.js
python3 tools/coldsweep.py --root . --commit eb68ce1a --path skills/review/run.md
python3 tools/coldsweep.py --root . --commit cff1ec94 --path instruments/ccclose \
  --path instruments/ccclose.design.md --path instruments/man/ccclose.1 \
  --path instruments/ccclose.test.js
python3 tools/coldsweep.py --root . --commit fcc22db4 --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff,
and reading is atomic (rule 1).

**Later commits on these paths, outside this delta.** When briefed, at `b5455480`:
`4c087911` (adds `ccfleet close` and edits `run.md` § *Close* step 6 to name it, keeping the
manual walk as the fallback) and `76edb601` (`stamp_dir` takes a counter; it fixes a collision
the chained-briefs test added for gap 2 exposed). Both are the subject of another queued pass,
`160/2000`. `CHANGELOG.md` has later commits too (`dc524144` the newest when briefed); judge
only the `fcc22db4` entry there. Review the tools and step 6 **as they stand
at your HEAD**, since that is what drains run, but attribute each finding to the commit that
introduced it, and say where a finding sits only in a later commit. Recheck the list with
`git log --oneline 964ff930..HEAD -- instruments/ccfleet instruments/man/ccfleet.1
instruments/test_ccfleet.py instruments/ccclose instruments/ccclose.design.md
instruments/man/ccclose.1 instruments/ccclose.test.js skills/review/run.md`.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the authors' claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

**The live gate (`964ff930`).**
- A driver writes its gate as JSON to `<kit_dir>/gate` at start, re-reads it every loop in both
  `drive` and `drain`, logs each change, and removes the file when it ends.
- A file that cannot be read, is not a JSON object, names a key other than the three gate keys,
  or holds a value that is not a number of 0 or more "is refused whole: the last good gate stays
  in force and the log says so once per bad text, so a typo never loosens the gate and never ends
  the driver".
- The defaults (twice the core count, 25, 20) are unchanged.

**Per-brief result files (`964ff930`).**
- A pass's result file records its brief on its second line.
- A fresh pass on a different brief first moves the earlier file to `<repo>-<item>~<brief>.md`
  (a counter when that name is taken), so "each pass leaves its own verdict and a count of the
  folder reads every pass"; the newest pass keeps `<repo>-<item>.md`, the name a resume, a fold
  and the drive's skip look up.
- A rerun on the same brief replaces its earlier end; a resume or a fold keeps the file's own
  brief.

**Per-unit launch proofs and ccfleet END lines (`36d5a588`).**
- A launch command is cut at its unquoted `&`, `&&`, `||`, `;` and newlines into units, each with
  its own words and redirect targets; the proofs (a later pid whose argv is its own, a `pgrep -f`
  pattern that is a plain substring of its own words, its own result file, a ccfleet END line)
  are read per unit. "Every unit must be shown, and one unit's proof never clears another's";
  the blocker names each unit not shown.
- Printed pids clear several units only when there are at least as many pids as units.
- Where the cut disagrees with the launch scan's count (a loop, a nested `sh -c`), only pids are
  taken: "fail-closed".
- A ccfleet END line counts only when it is not from before the launch and is tied to it by a
  session id (8+ characters) the launch's own command names, or by its label, a tie the output
  calls "weaker than a session id". The END line's `rc` is not judged.

**`run.md` § *Close* step 6 (`eb68ce1a`).**
- Every pass, fold and resume in `<kit_dir>/logs/*.json`, and any other headless session the
  drain started, gets `ccclose --session <session_id> --root <its repo>`; the id is the
  `session=` field of the `.end` file's END line (the log's own `session_id` agreeing), the repo
  the basename of `wt=` on the `START` line in `logs/pass-*.out`, or for a resume the repo its
  `START` line names.
- Each ❌ is fixed or named in the report with why; "An `END` line, a verdict line and a fold on
  the mainline say a session ended and what it found, not that it closed."
- The later step is renumbered (6 to 7) so that earlier records' step numbers still hold.

**The wakeup stop and the shell walk (`cff1ec94`).**
- A `ScheduleWakeup` call with `stop: true`, or one whose answer says it cancelled N pending
  wakeup(s), ends every wakeup scheduled before it, by call order; it is no longer listed as a
  schedule itself; a wakeup scheduled after it still warns; a stop that errored ends nothing.
- The exclusion of `ccclose`'s own command walks up from its parent through shells (`zsh`,
  `bash`, `sh`, `dash`, `ksh`, a login shell's leading dash allowed) to the outermost one below
  the harness, stopping at a non-shell or the harness; leg 3's reading of `&` launches is
  unchanged.
- "Three small defects in check 15 and check 5, each with a test that fails without its fix."

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
live behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in
scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** `ccfleet close` and `stamp_dir` (`160/2000`'s subject) except as they change a
state this delta built; `ccclose` checks other than 15 and 5 except as this delta changes what
they see, count or print; `210/730` gaps 1 and 4, which are still open and unbuilt; the
retired-index removal's own merits (a dated removal; judge only that it removed what it said).

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Is a live gate file the right control for a pacing gate that guards the operator's machine,
   and is "refused whole" the right answer to a bad file? Is moving the earlier result file aside
   the right fix for result keying, against keying by brief? Is a cut of the command text the
   right way to tell launches apart, and is a label tie strong enough to count as proof at all,
   given check 15's ruling? Is a `run.md` step that rests on the closing session doing a walk by
   hand the right doctrine, now that a tool exists for it?
2. **Correctness & quality.** Re-drive each claim above with a probe on synthetic fixtures and
   stubs under your scratchpad: a scratch `kit_dir` with a gate file you edit mid-run (dry
   drains), chained result files across several briefs with a resume and a fold in between,
   synthetic transcripts with multi-unit launch commands (heredocs, subshells, nested quotes,
   redirects such as `2>&1` and `&>`), END lines tied by id and by label, wakeup calls and stops
   in several orders, and a fixture process table for the shell walk (`$CCCLOSE_PS`). Record
   each overclaim against the text that makes it, including any claim the tests do not pin.
3. **Completeness / harvest.** Every surface that states these rules (V3): `ccfleet`'s
   docstring and `--help`, its manual, `ccclose`'s design note and manual, `run.md` § *Close*
   and any other skill or method text that describes a drain's close or its result files,
   `instruments/README.md`, the changelog; one home for each rule (V4); no contradiction between
   them (V5), nor between step 6's manual walk and `ccfleet close` as it stands at your HEAD.
   Find tests that would stay green on a broken delta by mutating a scratch copy of each tool.
4. **Security & privacy**, mandatory. At design altitude: what the gate file, the result files
   and `ccclose`'s per-unit blocker lines carry and print into records a public repo's session
   pastes (command words, redirect targets, paths, session ids); whether a gate file anyone can
   write on the machine lets a third party loosen pacing. At code altitude: the likely vectors
   for tools that parse untrusted JSON, JSONL transcripts, END lines and process tables and
   build regular expressions and file names from their text (a crafted brief name in a result
   file's comment line or a `~<brief>` file name, a crafted label or pid in a regular
   expression, path traversal through a slug), checked against an open catalogue (OWASP ASVS V5
   and V12), not memory. `/security-review` reads the session's pending diff, not these landed
   commits: aim it only by reproducing a diff in a scratch clone from a clean tree, or discharge
   it in one line with grounds and do the code-altitude read by hand. Never run it with this
   brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2026-12-06 UTC at `b5455480`, from
the worktree root, under `nice -n 10`, one suite at a time; results below. Check `uptime` first:
other sessions run on this machine and these suites are slow under load. Read exit codes
explicitly.

```
nice -n 10 python3 -m unittest discover -s instruments -p 'test_ccfleet*.py'
nice -n 10 node --test instruments/ccclose.test.js
mandoc -T lint -W style instruments/man/ccfleet.1; echo $?
mandoc -T lint -W style instruments/man/ccclose.1; echo $?
```

Observed, started 2026-12-06 01:49 UTC at a load average near 10 to 12 on 12 cores:

- `test_ccfleet*`: `Ran 193 tests in 548.120s`, `FAILED (failures=8)`, exit 1. All eight are
  `test_ccfleet.FleetClose` (`ccfleet close`, added by `4c087911`, outside this delta): each
  reads its stub `ccclose` as giving no JSON (exit 1, a Python traceback). This matches the open
  board item `210/790` (eight `FleetClose` tests failing on the operator's machine, green in CI).
  No test of the gate, the result files or anything else in this delta failed. Say which tests
  fail for you, and whether any is in this delta's scope.
- `ccclose.test.js`: `tests 174`, `pass 174`, `fail 0`, exit 0, in 476 s.
- `mandoc` printed nothing and exited 0 on both pages.

The pointer's *Test evidence at authoring* (the suite counts the authors recorded) is held in
the sibling with the rest of its account; compare your counts with it at act 2.

**The live proof.** Run `instruments/ccclose --json` once on your own review session, read-only,
from your worktree, and record check 15's counts (no command text, no other repo's name). If your
harness lets you, start a harmless `sleep 600 & sleep 600 &` yourself, run `ccclose`, then show
each ended in the forms the delta accepts and run it again; stop what you started. A live drain
with a gate file edited mid-run needs a real `kit_dir` and real launches: do it only as a dry
drain in a scratch `kit_dir`, or mark it NOT RUN with grounds. The brief-writer ran none of these.

## House rules for this run

- **Live systems:** read-only reads only. No stop of any process or shell you did not start, no
  write to a real `kit_dir`, a live user config dir or `settings.json`, no launch of a real
  drain or headless session. A check that needs a live write is marked NOT RUN, with why. No
  push beyond the orchestrator's own landing of the records, no write to GitHub.
- **Never print a secret** or any personal data. The process table carries environments: print
  pids and counts only. Other sessions' transcripts are read only through the tools or a script
  that prints counts and types; quote none of their content.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside your
  worktree and scratchpad. Other repos are read-only and reported by count only, never by name or
  path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by
  bare name from `PATH`: use `instruments/<x>` or `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write to a pointer or a commit subject
  before act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This
  repo is PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether
  it is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a finding is fixed before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever
your spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway, disclose
what. Do not run `ccopen` at start-up: it prints session-file names.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every
prior verdict in `docs/reviews/` (earlier passes on `ccfleet` and `ccclose` included), every
item under `docs/roadmap/160-doctrine-review-owed/` beyond its title (the queue pointer carries
the authors' bar answers, questions and test evidence), the delta commits' message bodies, and
beyond their first line:

- `docs/roadmap/210-instruments-open-features/730-five-review-drain-tooling-gaps-from-a-two-drain-run.md`
- `docs/roadmap/210-instruments-open-features/740-the-review-drains-close-checks-each-launched-sessions-close.md`
- `docs/roadmap/210-instruments-open-features/760-ccclose-misses-a-wakeup-stop.md`
- `docs/roadmap/210-instruments-open-features/800-ccclose-flags-the-pipe-reader-when-run-in-a-subshell-with-a-fallback.md`

(the intent records, each carrying an author's account of the build; the principal's words that
bear on this pass are quoted above). The board index, `docs/ROADMAP.md`, lists items by title;
read no further in it than a title.

**This brief's held sibling is not in the tree.** Its file name is
`2026-12-06-0150-drain-gate-result-keys-close-proofs-cold.deferred.md`. Whoever orchestrates the
pass holds it outside the repo and every worktree and releases it to you only after your act 1 is
committed; by count it holds 9 questions and 5 facts. Never look for it in git history, other
checkouts, scratchpads or temporary directories. Run by hand with no orchestrator, you open it
yourself, as a deliberate second act, after act 1 is committed, and disclose when.

The delta's own comments, docstrings, design notes, manual pages, `run.md` text and `CHANGELOG.md`
entries carry the authors' account of why; they are the delta, and reading the delta is never
barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/730-five-review-drain-tooling-gaps-from-a-two-drain-run.md \
  --also-exclude docs/roadmap/210-instruments-open-features/740-the-review-drains-close-checks-each-launched-sessions-close.md \
  --also-exclude docs/roadmap/210-instruments-open-features/760-ccclose-misses-a-wakeup-stop.md \
  --also-exclude docs/roadmap/210-instruments-open-features/800-ccclose-flags-the-pipe-reader-when-run-in-a-subshell-with-a-fallback.md \
  --also-exclude docs/ROADMAP.md \
  "Pacing|set_aside_other_brief|result_brief|splitUnits|redirectTargets|fleetEndsOf|fleetLabels|fleetEndEnded|SHELL_NAME|cancelsWakeups"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first; work the lenses, your own assumptions and the re-run list.
Append your verdict below a `---` divider in THIS file: provenance repeated (how you were
spawned, your tier and the model you find yourself running as, any orchestrator with its spawn
prompt, what you read, the UTC day, the HEAD you pinned), per-lens answers with one line for each
group in the table above, V1–V7 each answered or discharged with grounds, each load-bearing
assumption damaged or confirmed with its probe, a per-commit ledger (read body-free yes/no,
findings by id), findings with stable IDs (prefix `DG`), severities (MAJOR / MODERATE / minor /
note) and the *reproduced* / *risk* label, an overall PASS / PASS-WITH-FINDINGS / FAIL line with
counts and the MAJOR count first, a re-run ledger, a live-behaviour ledger (each NOT RUN with its
grounds), the method record `REVIEW.md` § *The lifecycle* requires, and a follow-up checklist.
Then STOP: act 1 is committed, unrevised, **before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen the delta commits' bodies. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and
the authors' account, any finding formed at reconcile marked as such with a `DG` id after your
last, and the overall line restated, MAJOR count first. Never revise act-1 text. Then the sibling
is folded in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.
Under the overall verdict, say plainly in three lines: whether a drain's pacing can loosen
without the operator's act; whether a pass's verdict file can be lost or carry another pass's
brief; and whether `ccclose` can read launched work as ended while any of it still runs.
