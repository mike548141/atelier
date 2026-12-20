# Cold review — `ccfleet`'s live gate and per-brief result files, `ccclose`'s per-unit launch proofs, wakeup stop and shell walk, and `run.md` § *Close* step 6 (`160/1980`)

**Board:** `docs/roadmap/160-doctrine-review-owed/1980-rule-4-cold-pass-queued-drain-gate-result-keys-close-proofs.md`
**Status:** PASS RAN AND FOLDED, 2026-12-20 UTC — the cold pass ran on the review tier in the
principal's weekly drain; verdict and reconcile below: Not ready to use (FAIL in this brief's
words), 1 MAJOR · 4 MODERATE · 11 minor · 6 notes (one note formed at reconcile). The held
sibling and the review log are folded at the end. Findings are the principal's to decide;
nothing is applied. (Queued 2026-12-06; act 1 committed at `494278df`.)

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

**This brief's held sibling is not in the tree.** (Since the pass ran it is folded verbatim at
the end, under *Deferred sibling, folded below the verdict*.) Its file name is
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

---

## Verdict — act 1 (cold pass `160/1980`, 2026-12-20 UTC)

**Overall: Not ready to use** (FAIL, in the words this brief asks for; `REVIEW.md` § *The
lifecycle* step 3 gives the newer word) — **1 MAJOR** · 4 MODERATE · 11 minor · 5 notes.
The review finished and found major issues; it did not fail. The MAJOR is in one place: `ccclose`
check 15's "shown ended" proofs. The gate and the result files are sound to rely on, with findings.

The three plain lines the brief asks for:

1. **Can a drain's pacing loosen without the operator's act?** Not through a bad file: a broken,
   unreadable or deleted gate file keeps the last good gate, shown live on a scratch drive (G6). Yes
   in two other ways, both by design: any process of his own user can write the file, and the log
   shows the change but not who made it (DG12); and a tightening he made live is dropped when the
   driver ends, so a restarted driver runs on the config's looser gate and says nothing (DG11).
2. **Can a pass's verdict file be lost or carry another pass's brief?** Yes, reproduced (DG5). A
   resume or a fold writes the newest `<repo>-<item>.md` whatever brief that file records, so one
   pass's verdict can head another pass's file under the other's brief, and push that pass's own
   verdict down under "superseded". A rerun on the same brief still replaces the earlier end, by
   design and said in the manual (DG21).
3. **Can `ccclose` read launched work as ended while any of it still runs?** Yes. Reproduced live
   with a process of this reviewer's own that was alive in the process table `ccclose` read (DG1),
   and by fixture three more ways (DG2, DG3, DG4).

### Provenance (V7)

- **How this pass was spawned.** A fresh reviewer, spawned for this pass alone as a subagent of the
  per-pass orchestrator, headless Opus 5.5 session `9c4a0a54`, which was started by drain session
  `ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3`. The orchestrator holds the context partition and commits
  the records; by its own prompt it forms no finding and writes no severity. Nothing it sent this
  reviewer carries a question about the delta, a pointer to where risk lives, or a request about a
  finding: its whole message is quoted below so a reader can check that.
- **Tier and model.** Review tier Fable, checked at selection by the orchestrator (its prompt says
  it passed `model: fable`). The model this reviewer finds itself running as: `claude-fable-5-2`
  (Fable 5.2), from its own environment's statement of the model id.
- **Barred set, as the brief gives it and the spawn prompt repeats it:** `73f853c9`, `3649656e`,
  their workers and everything either started or instructed; whoever committed `dae742ac`;
  `31cb3a2d` (the brief-writer) and `5ceec9c9` (which started it). By the spawn prompt, neither the
  orchestrator nor the drain session is in that set or was started or instructed by any of it, and
  the drain session wrote no brief and built none of the work. This reviewer cannot check those
  statements from inside the pass; they are recorded as given.
- **Approval.** By the spawn prompt: the principal approved this pass as part of the weekly review
  drain he ordered on 2026-12-20 at about 23:30 NZDT, widened at about 00:10 NZDT on 2026-12-21.
  Recorded as given; the reviewer did not see his words.
- **Contact.** None from any author session. The only message received before act 1 was the spawn
  prompt.
- **The day and the pin.** 2026-12-20 UTC (`date -u`), started 12:40Z. HEAD pinned at
  `465223bc18c228ef4c2a910157d0c5b7e365a719` (the orchestrator's claim commit). Review worktree: a
  detached worktree of this repo named `atelier-160-1980-1238` under the drain's worktrees root
  (`<WORKTREE>` below), read-only to the reviewer except this file.
- **What was read.** This brief whole; `docs/method/REVIEW.md` whole; the six delta commits
  body-free through `coldsweep --commit`, each whole; at HEAD, `instruments/ccfleet` (the gate,
  pacing, result-file, run, drive, drain, resume and dispatch code, by line range in the review
  log), `instruments/ccclose` lines 2186 to 3080 whole (check 15) and 1251 to 1280 (check 5),
  `instruments/ccclose.design.md` lines 306 to 515 whole, the gate, resume, fold and result-file
  sections of `instruments/man/ccfleet.1`, the check 15 section of `instruments/man/ccclose.1`,
  `skills/review/run.md` whole, the delta's tests and the suites' fixtures, the changelog's headings
  and the `fcc22db4` entry, two paragraphs of `docs/method/PROPAGATION.md`, and
  `instruments/ccfleet.example.json`'s gate line. The session-log step was skipped; `ccopen` was not
  run.
- **Barred material met: none.** Disclosed, because each reads a little like context: (1) the
  harness loaded this repo's `CLAUDE.md` and a user-level instruction file that holds private
  context, none of it about this delta and none carried here; (2) commit subjects only: the three
  newest at start-up, the 46 later commits on the delta's paths (the brief's own recheck line), and
  five `git log -S` lookups used to attribute code to a commit; (3) `coldsweep`'s footer for
  `fcc22db4` named, by path, the five board files that commit touched (none opened); (4) one
  failed command printed a list of session-log file paths into the reviewer's tool output (see
  *Method*, the census); they carry other repos' names, none is repeated in this record, and no
  log content was shown. No `--include-barred` sweep was run. The held sibling was not looked for.
- **The spawn prompt, verbatim.** Each absolute path is replaced by a named placeholder, as the
  prompt itself asks: `<WORKTREE>` for the review worktree and `<REVIEW_LOG>` for the review log
  (the prompt names no held-copy path). Lines are re-wrapped to this file's width; no word is
  changed.

> You are the cold reviewer for one rule-4 review pass in the public repo `atelier`.
>
> WHO YOU ARE
> - Item: `atelier:160/1980` (board file
>   `docs/roadmap/160-doctrine-review-owed/1980-rule-4-cold-pass-queued-drain-gate-result-keys-close-proofs.md`;
>   read no further in it than its title — it is barred until act 2).
> - Worktree (your review worktree): `<WORKTREE>`. Use absolute paths and `git -C "<worktree>"`
>   everywhere; never `cd`. Double-quote every path in a shell command (a path may hold a space).
> - Brief:
>   `<WORKTREE>/docs/reviews/2026-12-06-0150-drain-gate-result-keys-close-proofs-cold.md`.
>   Read the brief in full first and follow it; use `docs/method/REVIEW.md` for the verdict shape,
>   the lifecycle and the standing checklist V1–V7.
>
> START-UP READING
> Skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read order
> says: the log is on the barred list (REVIEW.md rule 2), and the brief says so too. Do not run
> `ccopen`. If you meet any barred material anyway, disclose what.
>
> PROVENANCE (put this in the verdict's provenance)
> - Review tier: Fable, checked at selection by the orchestrator (it passed `model: fable` when
>   spawning you).
> - You were spawned by the per-pass orchestrator, headless Opus 5.5 session 9c4a0a54, which holds
>   the context partition, forms no finding and writes no severity. That orchestrator was started
>   by drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3.
> - Barred set (from the brief): `73f853c9`, `3649656e`, their workers and everything either
>   started or instructed; whoever committed `dae742ac`; `31cb3a2d` (the brief-writer) and
>   `5ceec9c9` (which started it). Neither the orchestrator nor the drain session is in that set,
>   and neither was started or instructed by any of them. The drain session wrote no brief and
>   built none of the work under review.
> - The principal approved this pass as part of the weekly review drain he ordered on 2026-12-20
>   at about 23:30 NZDT (widened at about 00:10 NZDT, 2026-12-21). That approval is the approval of
>   the review tier the brief says is owed.
> - Quote this spawn prompt, the release message for act 2 and any resume message verbatim in the
>   verdict's provenance (or attach as a file) so a reader can check the orchestrator formed no
>   finding (REVIEW.md rule 4). This repo is PUBLIC: in those quotes replace each absolute path
>   with a named placeholder — `<WORKTREE>` for the worktree, `<REVIEW_LOG>` for the review log,
>   `<HELD_COPY>` for the held sibling's path — and say in the verdict that you did so.
>
> THE MODEL YOU RUN AS
> State in the verdict's provenance the model you find yourself running as (its exact id). If it
> is not Fable, stop at once, review nothing, and say so in your reply to the orchestrator.
>
> THE PARTITION
> The brief's held sibling was removed from the tree on purpose. Never look for it in git history,
> other checkouts, scratchpads or temp directories. It will be released to you by message after
> act 1 is committed.
>
> THE REVIEW LOG
> A review earns trust only if its method can be checked. Keep a running log at `<REVIEW_LOG>`
> (outside the repo; create it, and its directory if needed). Record each check and its result
> with the exact command or file and line; each candidate finding with its evidence and the
> criterion that decides it; each point checked and not raised. Enough for a third party to re-run
> the method and reach the same verdict. No secrets and no live captures in it. Keep its wording
> to checks and evidence. If you are revived after an interruption, read your own log first. Until
> act 2 is saved, nobody else reads, edits or comments on it or steers the review (except on the
> principal's order or to stop harm). At the fold the orchestrator appends it verbatim to the
> review and deletes the file.
>
> WHAT YOU MAY WRITE
> Only the review log and the brief file: act 1 below a `---` divider, an updated Status line, at
> the file's own column width (about 100), absolute ISO dates from `date -u`, NZ English. Scratch
> fixtures, stubs and scratch copies of tools go in your own scratchpad directory; clear any
> captures there when done.
>
> LIVE SYSTEMS
> Read-only reads only, as the review needs them. A verb of unsure effect counts as a write. No
> live write of any kind (no write to a real kit_dir, live config dir or settings.json; no real
> drain or headless session launched; no stop of any process you did not start). A check that
> needs a live write is NOT RUN, with the reason. The brief's harmless `sleep 600 &` live proof is
> yours to start and stop if your harness allows it. Allowlist fields before printing anything
> from a process table or provider read (they can carry credentials and environments): pids and
> counts only. Leave no captures in scratch.
>
> LOAD
> Several passes run at once on this machine. Check `uptime` first. Run any test suite under `nice
> -n 10`, one suite at a time, single process (no parallel runners), foreground with a long
> timeout. Prefer the targeted tests a finding needs over the whole suite, but the brief's re-run
> list is part of the review and is run in full.
>
> THE WHOLE REVIEW
> Do every part the brief and REVIEW.md ask for, in full, in both acts: each file read whole where
> the brief says to read it, each re-run line run, each lens worked, V1–V7 each answered. Nothing
> skipped, sampled or cut short to finish sooner. A part that truly cannot be done is named NOT
> DONE, with the reason, beside the verdict — never left for a reader to infer.
>
> WHAT YOU MUST NOT DO
> Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live system.
>
> PUBLIC REPO
> Refer to orchestrators by session id only. Never write a private repo's name or path, an estate
> fact, a home path or an email address into the brief file. Other repos are reported by count
> only.
>
> HOW TO FINISH
> Act 1: append your verdict to the brief per its § Process, save, then reply to the orchestrator
> with the overall verdict, the tally (MAJOR count first), the brief's path, and the words "ACT 1
> SAVED". Then stop and wait: the orchestrator will commit act 1 and message you with the held
> sibling's path. Act 2 (only after that message): follow the brief's act 2, append `###
> Reconcile`, never revise act-1 text, save, and reply ending "ACT 2 SAVED".

**Weighing the arrangement (the brief asks for it under V7).** The orchestrator is off-tier and
disclosed, and its one message is process only: paths, tools, the barred set, the deliverable's
shape, release timing. It formed no finding here because it sent none. What a reader cannot check
from this record: that the claim and the queue pointer disclose the arrangement (the claim commit's
body and the pointer are barred to the reviewer until act 2; checked there), and the three
statements about who started whom.

### Method

Order of work, each step recorded with its commands and results in the review log (kept outside
the repo and appended to this file at the fold):

1. `uptime` (load 18.6 on 12 cores at the start, 17 to 60 across the pass), the brief whole,
   `REVIEW.md` whole.
2. The floor: the six `merge-base --is-ancestor` checks (all present), the six `coldsweep
   --commit` reads, the brief's recheck line (46 later commits on the delta's paths; the brief
   named two).
3. Lens 1 first: 23 load-bearing assumptions written into the log before any code at HEAD was
   read or any probe run (listed below with what became of each).
4. The code at HEAD, by reading, then probes on scratch fixtures: over 30 synthetic transcripts
   through the worktree's own `ccclose` (the suite's helpers, a scratch script), 17 probes of the
   worktree's own `ccfleet` on the suite's fixtures (temp repos, a stub claude, a stub queue),
   and fixture process tables for the shell walk.
5. The re-run list, in full, each suite alone; then the two tests' failures re-run alone.
6. Live behaviour: `ccclose` on the reviewer's own session in three shell forms; two live proofs
   with `sleep` processes the reviewer started and stopped.
7. Harvest: `coldsweep` for every mirror of each rule; the changelog; `run.md` whole.
8. Lens 4 against OWASP ASVS 4.0.3 chapters V5 and V12, fetched and listed, not recalled.
9. Mutation: seven mutants in a scratch clone at the pinned HEAD, both whole suites run against
   it; and one recorded claim re-run at its own commit.
10. A count-only census of real `ScheduleWakeup` calls in local session logs.

**Left out, and why.** `ccfleet close` and `stamp_dir` beyond what step 6 of *Close* needs (the
brief's non-goal, another pass's subject). `ccclose` checks other than 15 and 5. No file was read
"whole" beyond those named: `ccfleet` is 5540 lines and `ccclose` 4512, and the brief asks for
the delta and the states it built, which were read whole.

**Three departures from the letter of the instructions, each disclosed.** (a) The two suites ran
through the harness's background runner, not in the foreground: the harness ends a foreground
command at 600 s and each suite needs longer here (842 s and 735 s). One heavy process at a time
was kept. (b) `ccclose` was run on the review session with two of its own seams set
(`CCCLOSE_ATELIER`, `CCCLOSE_GH`) so that it made no fetch and no network read; only check 15
was read. (c) The brief's `sleep 600 & sleep 600 &` proof could not be run as written, because
this reviewer is a subagent and check 15 reads launch forms only from the checked session's own
commands; it was run as a hybrid instead (real processes, real reads, the real process table, a
transcript written by the probe). See the live ledger.

**The census's one accident.** Its first run used a `grep` flag that does not separate file names
the way the next command expected, and the error printed session-log file paths into the
reviewer's tool output. Disclosed under *Provenance*.

### The floor

All six commits are ancestors of the pinned HEAD. Each was read body-free; `coldsweep` printed its
"message body not printed" line each time. Later commits on the delta's paths: 46, of which the
ones that changed a state this delta built are named where a finding touches them (the governor
and the fourth gate key in `c6ffe4bd`; `ccfleet close` in `4c087911`; a shared cutter, `cutCode`,
that `splitUnits` now calls, in `93afa05e`).

### Load-bearing assumptions, named before the code was read

Each line: the assumption, what became of it, and the probe (ids are the review log's).

**The live gate.**
- A1. Every writer of `<kit_dir>/gate` is the operator. **Not something the tool can hold.** The
  file is created mode 0644 under umask 022 (probe), so another user cannot write it and any
  process of the same user can. DG12.
- A2. The last good gate is never looser than he intends, and every loosening shape that is not a
  deliberate number is refused. **Damaged in part.** Refusal of bad text is confirmed (G6); but
  `Infinity` and `1e999` are taken as numbers and switch the load gate off (G1). DG8.
- A3. Every typo yields an invalid file. **Damaged.** 240 for 24 is a valid, looser gate (G1). DG8.
- A4. The gate is re-read every loop. **Confirmed at HEAD** for both drivers while they may start
  anything (`ccfleet` 3404 and 3656). No test pins the drain's read (mutant A1; see DG16).
- A5. One driver per `kit_dir`; a refused second driver touches nothing. **Confirmed** (G5: the
  lock is taken before `Pacing` writes; the file was byte-identical after the refusal).

**The result files.**
- B1. A brief's identity is its text, and the recorded form is stable when read back. **Damaged**
  for a name holding three or more hyphens in a row (R1). DG7.
- B2. `<repo>-<item>.md` always holds the pass a resume or a fold belongs to. **Damaged** (R4, R5,
  R6). DG5.
- B3. The set-aside sees an earlier file only in the same day's folder. **Confirmed, and as the
  manual says** (R7). A resume or a fold picks the newest day's file, which is what makes R4 reach
  an old folder.
- B4. The slug is safe as a file name. **Confirmed** on eight hostile or odd names (R2).
- B5. Line 2 of a result file is `ccfleet`'s own. **Damaged in a corner** (R3): with no brief, a
  session whose output begins with a brief comment supplies line 2. Folded into DG7 as a note.

**Per-unit proofs and END lines.**
- C1. The cut matches what the shell ran. **Confirmed on the shapes probed** (redirect forms,
  heredoc, subshell groups, `$( )`), which fail towards more units, not fewer.
- C2. "The cut's count equals the scan's count" is enough to trust the cut. **Damaged** (P5b: a
  loop body plus one other launch agree at 2 while 4 things run). DG3.
- C3. A unit's text stands in for its process's argv. **Damaged, live** (live proof 1). DG1.
- C4. A `ccfleet` END line means the launched thing ended. **Damaged by reading**: `ccfleet`
  prints it, then runs the queue's release and removes the worktree (`ccfleet` 2525 to 2535). DG6.
- C5. A label names one launch. **Damaged** (P6a, P6b, P6c). DG4, DG2.
- C6. An 8-character session value that is a substring of the command is that session's id.
  **Damaged only by a constructed line** (P6d). DG4.
- C7. As many printed pids as units means one pid each. **Damaged** (C7a: a line count stood in
  for the second pid). Folded into DG2.

**Wakeups and the shell walk.**
- D1. The harness's `ScheduleWakeup` has a stop form whose answer says "cancelled N pending
  wakeup(s)", and a scheduling call never carries that answer. **Confirmed on a sample**: 103 real
  calls in 40 days, 4 stops, 3 of them answered in that shape, and none of the 99 scheduling calls.
- D2. A stop with no result ends nothing. **Confirmed** (P9a).
- D3. Everything under the outermost shell below the harness is this one tool call. **Confirmed
  where a harness is above** (live forms 2 and 3; W1, W2). Not true in a person's own terminal
  (W3), where the code before this delta was already blind in the simpler shape. DG18.
- D4. The walk always stops at the harness. **Confirmed**: by its pid when known, and because the
  harness is not a shell when it is not (W1). No test pins the pid stop (mutant B3; DG16).

**`run.md` step 6.**
- E1. Its three lookups exist as written. **Damaged in part**: a fold's and a resume's `START`
  lines are not in `logs/pass-*.out`, and a pass whose launcher died has no `.end` file. DG14.
- E2. The step and `ccfleet close` agree. **Confirmed**: no contradiction found; the step's order
  is noted under DG14.

### The four lenses

**1. Approach and assumptions.**

- *Gaps 2 and 3, `964ff930`.* A live gate file is a fair control: it matches the live ceiling
  beside it, a bad file fails to the last good gate, each change is logged, and a new driver never
  inherits a dead one's file. Three things the design leaves open are findings, not flaws in the
  idea: no bound on what a number may be, no statement of who may write it, and no carry-over of a
  live tightening. Moving the earlier result file aside, rather than keying each file by its
  brief, keeps three lookups working and leaves `<repo>-<item>.md` as a name that belongs to
  whoever wrote last; a resume and a fold cannot tell whose it is. That choice is DG5's cause.
- *Gap 5, `36d5a588`.* A cut of the command text cannot tell launches apart in general: it cannot
  see a loop's iterations, two identical commands, or what a redirect's file is shared with. The
  design's own "cheap prevention", a printed pid, is the sound primitive. Every proof form added
  on top is one more way for a fail-closed check to pass, and DG1 to DG4 are all of that kind. A
  label tie names an item, not a launch; as built (a file-name prefix) it is not strong enough to
  count as proof under the 2026-11-22 ruling, and the honest state for it is the ⚠️ the output's
  own "weaker than a session id" already reaches for.
- *Gap 5 test fix, `dae742ac`.* The fix widens one margin. The cause it names, a clock fixed when
  the file loads, is the suite's design and still fails other tests under load (DG19).
- *`210/740`, `eb68ce1a`.* The rule is right: an END line says a session ended, not that it
  closed. A step done by hand is the weaker form now that a tool does the walk; the step at HEAD
  names the tool last, after eight lines of manual recipe that cannot be followed for every
  session (DG14).
- *Widening, `cff1ec94`.* Both fixes are narrow and each fails without its fix (re-run below).
  Reading a stop from the answer's words as well as the input is a second, looser door: it is what
  lets a scheduling call end itself (DG17), though no real call was seen to do so.
- *Widening, changelog, `fcc22db4`.* The entry is accurate. It is the only entry the six commits
  have (DG13).

**2. Correctness and quality.** One line per group; the evidence is under each finding.

- *`964ff930`:* the gate claims hold as written except "a typo never loosens" (DG8), a config
  with an extra gate key (DG9) and the `gate` command (DG10); the result-file claims hold for
  fresh passes and fail for a resume or a fold across two briefs (DG5), with a corner in the brief
  line's encoding (DG7).
- *`36d5a588`:* the honest path holds, live (live proof 3). Four accept-paths read running work
  as ended (DG1 to DG4); the END line proves less than its ✅ says (DG6).
- *`dae742ac`:* its test passed in a 735 s run at load up to 60. No finding.
- *`eb68ce1a`:* the step's reasoning holds; its lookups do not all exist (DG14).
- *`cff1ec94`:* claims hold (P9a, P9c to P9f, live forms 2 and 3, the claim re-run); the
  retired-index grace is gone from the tool, its tests, the design note and the manual.
- *`fcc22db4`:* no overclaim in the entry.

**3. Completeness and harvest.**

- *`964ff930`:* the live gate and the `~<brief>` name are stated in the tool's docstrings and its
  manual, and nowhere else. `run.md` tells a drain session about the live `max` and `limits`
  files and not the gate (DG12); the changelog has no entry (DG13). No test pins the drain's
  re-read, a fold keeping the brief line, or a stale file being overwritten (DG16).
- *`36d5a588`:* design note and manual agree with each other and overstate the code in two places
  (DG2's "never clears another's", DG3's "pids only"); no changelog entry (DG13). Four mutants of
  its code and the widening's survive the whole suite (DG16).
- *`dae742ac`:* nothing to harvest.
- *`eb68ce1a`:* no changelog entry in the commit that changed what a skill tells a session to do
  (DG13). No reference to a numbered *Close* step was found outside the barred paths; the barred
  ones are checked at act 2.
- *`cff1ec94`:* swept to the design note, the manual and the changelog. The shell list now has
  two homes in the tool and a third, shorter, in the design note (DG18).
- *`fcc22db4`:* complete for its commit.

**4. Security and privacy.**

- Design altitude. The gate file is a control any process of the operator's user can write,
  the sessions the drain itself launches included, and those read text others can write; the
  log does not say who changed it (DG12). `ccclose`'s per-unit blocker prints each unshown unit's
  first 50 characters as written, so a `NAME=value` word or a token in an argument goes into a
  report that sessions paste into session records, in public repos too; leg 1 masks exactly that
  and leg 3 does not (DG15). Proof lines also print redirect target paths, labels (a repo's name
  joined to an item) and eight characters of a session id.
- Code altitude, against ASVS 4.0.3 V5 and V12 (the review log lists each item): no injection
  and no traversal found. The `~<brief>` name cannot leave its folder (R2); no regular expression
  is compiled from a label, a pattern or a session id (two are, from a numeric pid and from an
  escaped id); no command is built from read text; parsers are `json.loads` and `JSON.parse`. The
  gaps are in range checking (DG8, DG9) and in the brief line's encoding (DG7). One note not
  raised as a finding: the gate's "unknown key" log line writes the key names raw into the driver
  log, which `status` reads by line; whoever can write the gate file can write the log anyway.
- `/security-review`: NOT RUN, discharged with grounds. It reads the session's pending diff; the
  delta is landed commits, the only pending change in this worktree is this file (never to be
  scanned), and a subagent cannot move the session into a scratch clone. The code-altitude read
  was done by hand against the catalogue.
- One line per group: `964ff930` DG8, DG9, DG12; `36d5a588` DG15; `dae742ac`, `eb68ce1a`,
  `fcc22db4` no surface of their own; `cff1ec94` reads a process table and prints pids and three
  masked words, unchanged by this delta.

### Findings

Each: severity, **reproduced** (an issue) or **risk**, the commit that introduced it, the evidence
(ids are the review log's), the criterion, then counsel, labelled. All are the principal's to
decide (rule 3); nothing is applied.

**DG1 — MAJOR — reproduced (live). A `pgrep -f` pattern that no process can match is taken as
proof the launch is gone.** Form (b) accepts a pattern of two or more words that is a plain
substring of the launch command's *text* (`ccclose` 2802 to 2815). The text holds words a
process's argv never does: `nohup` (it execs its command, so the process is the command), a
redirect, an assignment. A `pgrep -f` of such a pattern finds nothing whether or not the job
runs. Live: this reviewer started `nohup sleep 611 > /dev/null 2>&1 &`; with it alive, `pgrep -f
'nohup sleep 611'` exited 1 and `pgrep -f 'sleep 611'` found it; a transcript holding the launch
and that one read, judged by the worktree's `ccclose` with the process table it read itself
(953 rows, the pid among them), gave check 15 **status pass**, "gone, by command line: a later
pgrep -f 'nohup sleep 611' found nothing". Fixtures: P2a (nohup lead), P2b (the redirect), P2c
(an assignment), P2e (the job alive in the table given), P2d (both units of a two-launch command
cleared this way). For the commonest shape, `nohup ./script > log 2>&1 &` with no arguments,
every pattern of whole words the rule accepts is of this kind: the honest one, the script's name
alone, is one word and refused. The blocker's own remedy reads "a pgrep -f of its command line
that found nothing", which invites pasting the command line. *Introduced* by `05802db4`
(2026-11-24, before this delta); `36d5a588` runs it per unit and so opens it to multi-launch
commands, which until then only pids could clear. *Criterion:* the 2026-11-22 ruling (launched work "must be checked
for by ccclose and it must report that as a blocker"); V1. *Class:* an issue, and of the silent
kind (a check that reads green while not checking).
*Counsel:* judge the pattern against what an argv can hold: drop `nohup`, `setsid`, wrappers,
assignments and redirects from the unit's text before the substring test, and require one word
that is a program or script name; or make (b) a ⚠️, never a ✅. Reword the remedy.

**DG2 — MODERATE — reproduced (fixture). One proof clears several units.** The design note and
the manual say "Every unit must be shown, and one unit's proof never clears another's". Each unit
searches every later read on its own, and nothing marks a read, a pid or an END line as used
(`ccclose` 2961 to 2985). So: two units appending to one log are both cleared by one exit line
(P3a); two identical units are both cleared by one pid seen and then gone, with the second
worker alive in the table given, status pass (P3b, P3c); two passes of one label are both
cleared by one END line (P6c); and "as many printed pids as units" is met by any second number
the command prints, a line count in the probe (C7a). *Introduced* by `36d5a588` (before it, none
of these could clear a multi-launch command but by pids). *Criterion:* the claim itself; V1.
*Counsel:* a proof is spent on the unit it clears; identical units and a shared target need
as many distinct proofs as units, or fall back to pids.

**DG3 — MODERATE — reproduced (fixture). A loop is not "pids only", and a matching count is not
a matching cut.** The design note says that where the cut disagrees with the scan's count "(a
`for` loop that detaches once and runs many, a nested `sh -c`), no unit can be named, so only
pids are taken, as before: fail-closed"; the manual says the same. In the code a loop with one
`&` counts as one launch and is read on all four forms: one exit line in a shared log clears a
three-job loop (P5a). A loop plus one other launch gives a count of 2 and a cut of 2, so the
loop's body is judged as one unit and cleared the same way while three jobs run (P5b). A nested
`sh -c 'a & b &'` under one `nohup … &` is likewise read as one launch (the forms probe). The
suite's test named for this ("a command the cut cannot read as the scan does takes pid proof
only") passes because the file it reads, `job-1.res`, is not the literal target `job-$n.res`,
not because only pids are taken (P5c); and with the agreement guard removed altogether the whole
suite still passes (mutant B4). *Introduced:* the claim and the two-unit path by `36d5a588`; the
single-loop reading is older. *Criterion:* V1; lens 3. *Counsel:* treat a command holding `for`,
`while`, `until`, a function body or a nested shell as pids-only by a rule that says so, and pin
it with a test whose reads would otherwise clear it.

**DG4 — MODERATE — reproduced (fixture). The label and session ties are looser than the design
note says.** (a) A label ties when the file read is named `<label>-…` (`ccclose` 2879). A `run
<repo>` launch has the repo alone as its label, so the END file of any other session in that repo
ties to it (P6a); item `12` ties to the END file of item `12-3` (P6b). (b) The session tie is
`text.includes(id)`, a substring, where the design note says "is a word of the launch's own
command": an END-shaped line whose `session=` value is any eight characters of the command ties
(P6d, constructed). (c) An END line stamped up to two seconds before the launch is taken (P6e);
the design note and the manual say "not before the launch". *Introduced* by `36d5a588`.
*Criterion:* V1, V5 (the design note against the code). *Counsel:* tie by the `out=` file's exact
name only, never by a prefix; never let a repo alone be a label; match the session id as a whole
word; say the slack or remove it. Better, make a label tie a ⚠️.

**DG5 — MODERATE — reproduced (CLI probe). A resume or a fold writes another brief's file.**
`resume` and a fold write to the newest day's `<repo>-<item>.md` (`ccfleet` 2513 and 4368),
with no check of the session or brief that file records, and keep "the file's own brief". With
two briefs on one item: (R4) pass A ends and leaves its file; pass B's launcher is killed before
any result is written; the resume of B heads A's file with B's verdict under **A's brief**, and
A's verdict is marked "an earlier end of this label, superseded"; no file names B's brief. (R5,
R6) A resume or a fold in A's worktree after B ran heads B's file with A's end under B's brief,
and B's `DONE` verdict is the one marked superseded. Because the newest *day's* file is taken,
R4 reaches a file from any earlier day. The manual calls the target "the pass's own result file,
the newest `results/<day>/<repo>-<item>.md`": the two are the same only with one brief. The suite's
test named "a resume and a fold still find the newest pass file and keep its brief" runs no
fold. *Introduced:* the brief line and the
claims ("each pass leaves its own verdict and a count of the folder reads every pass"; "a resume
or a fold keeps the file's own brief") by `964ff930`; the file choice is older. *Criterion:* the
brief's acceptance line on a verdict file lost or mislabelled; V1. *Counsel:* a resume knows its
session id and line 1 of each candidate file records one: write the file whose session (or whose
`~<brief>` sibling's) matches, and refuse or start a new file when none does.

**DG6 — minor — risk. An END line shows the session ended, not the launched command.** After
`ccfleet` prints and keeps the END line it still calls the queue's `release` and `ended` and
removes the worktree (`ccfleet` 2525 to 2535; a resume the same, 4373 to 4384). A ✅ on form (d), or
on form (c) reading the same line from the launch's own output (P6h), can come while the
launched `ccfleet` is still working. Not reproduced live (it needs a real queue). *Introduced*
by `36d5a588`. *Criterion:* V1. *Counsel:* say "its session ended" in the proof text; a pid is
the proof that the command did.

**DG7 — minor — reproduced (in process). The brief line's encoding is not stable.**
`brief_note` replaces `--` once, left to right, so a name with three hyphens in a row still holds
`--` afterwards, and `--->` leaves `-->` in the comment its docstring says cannot be closed. The
note of a note differs, and a resume writes the note of the note: line 2 changes from `a- --b` to
`a- - -b`, and the next rerun on the same brief is then set aside as another brief (R1). Beside
it (R3, a risk): a run with no brief whose output starts with a brief comment supplies line 2.
*Introduced* by `964ff930`. *Criterion:* V1 (the docstring); ASVS 5.2.2. *Counsel:* loop the
replacement until none is left, or percent-encode; compare briefs after the same encoding.

**DG8 — minor — reproduced. "A typo never loosens the gate" is stronger than the code.** The
docstrings and the manual say so. A typo inside a number is a valid, looser gate (240 for 24);
`Infinity` and `1e999` pass as "a number of 0 or more" and switch the load gate off (`gate_ok`
then says go at any load); a repeated key takes its last value (G1). Each change is logged.
*Introduced* by `964ff930`. *Criterion:* V1; ASVS 5.1.4. *Counsel:* say what is true ("a file
that does not parse…"); refuse non-finite numbers; consider a second log line when an edit
loosens.

**DG9 — minor — reproduced. A config gate with one extra key disables every live edit.** The
config's gate is not checked at load (`ccfleet` 639 to 641). The driver writes it whole to the
file; its own reader then refuses the file on every loop for the unknown key, so an edit that
tightens a number is not applied (G2: 24 to 8 stayed 24), with a log line. The example config
uses `_name` keys for comments at its top level, which is the shape that does it. *Introduced*
by `964ff930` (the reader), on an older gap (no config check). *Counsel:* refuse the config at
load, or write only the gate keys to the file.

**DG10 — minor — reproduced. `ccfleet gate` judges the config's gate, not the one in force.**
While a driver ran on an edited file and started a job, `ccfleet gate` said hold, exit 1, naming
the config's gate (G5); the converse holds for a live tightening. Nothing else prints the gate
in force but the driver's log and the file. *Introduced:* the gap by `964ff930` (the command is
older). *Criterion:* V5. *Counsel:* read the file when a driver holds the lock, and say which
gate was judged.

**DG11 — minor — risk (by design). A live tightening dies with the driver.** The file is
removed when the driver ends and the next one starts from the config (G3). A drain restarted by
a session after a stop, a limit or a reboot therefore runs on the looser config gate with no
act of the operator's and no line in the log. The manual says the file is removed; it does not
say the edit is lost. *Introduced* by `964ff930`. *Criterion:* the brief's acceptance line on
pacing. *Counsel:* say it in the manual and in `run.md`; or log "the last driver's gate was …"
at start.

**DG12 — minor — risk. Who may change the gate is not stated anywhere, and the log does not say
who did.** Any process of the same user can write the file (mode 0644), the drain's own launched
sessions included. `run.md` tells the drain session to edit `<kit_dir>/max` and
`<kit_dir>/limits` and is silent on the gate (read whole); no surface says a session must not
loosen the gate that guards the operator's machine on its own word. *Introduced* by `964ff930`.
*Criterion:* lens 4, design altitude; V3. *Counsel:* one sentence in `run.md` and the manual:
the gate is the operator's; a session lowers it freely and raises it only on his words, quoted.

**DG13 — minor — reproduced. Three of the six commits have no changelog entry.** `964ff930`,
`36d5a588` and `eb68ce1a` did not touch `CHANGELOG.md`, and no later entry names the live gate,
the per-brief result files, the per-unit proofs, `ccfleet` END lines or *Close* step 6 (greps in
the log). `PROPAGATION.md` says the changelog "carries one human-readable line per doctrine
change" and that "a commit that changes what a skill, command or method file tells a session to
do carries its entry in the same commit"; `eb68ce1a` is such a commit. *Counsel:* add the
entries, dated to the commits.

**DG14 — minor — reproduced (by reading). Step 6's manual walk cannot be followed for every
session it names.** It says the repo is "the basename of `wt=` on its `START` line in
`logs/pass-*.out`; for a resume, the repo its `START` line names". Only a drain's passes write
`pass-*.out`; a fold's and a resume's `START` lines go to the caller's own output (`ccfleet`
2499, 4361). The id is "the `session=` field of the `END` line in the log's `.end` file": a pass
whose launcher died wrote no `.end` file, and those are the sessions most likely to have closed
badly. `--root <its repo>` names no path. At HEAD the step ends by naming `ccfleet close`,
which does the walk, and calls the eight lines above it "the fallback": the order is inverted.
*Introduced:* the lookups by `eb68ce1a`; the order by `4c087911`, outside this delta.
*Counsel:* lead with the tool; cut the manual form to what the logs hold (the log's name gives
`resume-<repo>-…`, the `START` line of a pass gives the id when there is no END).

**DG15 — minor — reproduced (made-up values). The per-unit blocker prints command text leg 1
would mask.** With two units each led by a `NAME=value` assignment, the ❌ line printed both
values in full; the second sits beyond the first 70 characters of the command and is printed
only because of the per-unit text (`ccclose` 2984). ✅ lines print redirect target paths, home
folder included. Leg 1 prints three words and shows `name=value` as `name=…` "because a command
line can hold a secret". The text is the session's own and already in its transcript; the new
exposure is the paste into a record. *Introduced:* the first 70 characters by `20fd0f09`; the
rest by `36d5a588`. *Severity:* minor. *Recurrence prevention:* one masking helper for every
printed command text in check 15, with a test that an assignment's value and a long opaque
argument never print. Whether it also goes by the private route in `SECURITY.md` is the
decider's call; it gives an outsider nothing.

**DG16 — minor — reproduced (mutation). Seven broken forms of the delta pass both suites.**
In a scratch clone at the pinned HEAD, with the whole of each suite run: the drain never
re-reading the gate file (A1), a fold dropping the brief line (A2), a driver inheriting a gate
file left by a killed one (A4), the session-id floor gone (B1), an errored wakeup answer
counting as a stop (B2), the shell walk no longer stopping at the harness's pid (B3), and the
cut trusted whatever its length (B4). Each suite ended exactly as it does unmutated (`ccclose`:
the two load failures of DG19; `ccfleet`: the one niceness failure), so no test saw any of the
seven; A4 was checked to be live in the clone. The claims "re-reads it every loop in
both `drive` and `drain`" and "a resume or a fold keeps the file's own brief" are each pinned
for one of the two. *Counsel:* a drain-level gate test; a fold in the brief test; a stale-file
test; one short-id block; the loop test of DG3.

**DG17 — note — risk. A scheduling call whose answer mentions a cancellation ends itself.** The
answer rule marks the call that carries the words as stopped, whatever its input (the suite pins
this, `sess-l8u`), so a call that schedules a new wakeup and reports cancelling the old one would
lose its ⚠️ (P9b). In 103 real calls none did. *Counsel:* leave it; raise it if the harness's
answer changes.

**DG18 — note. The shell walk: two lists, a shorter third, and a person's terminal.**
`SHELL_NAME` (new) and `SHELLS` (older) hold the same five names in one file (V4); the design
note names three. Run by a person from a nested shell in a terminal, the walk takes the whole
login shell's subtree as "this tool call" (W3); the code before the delta already did in the
simpler shape (W3b). No finding on the harness path, which is what sessions use.

**DG19 — note, outside the delta. Three tests fail under the conditions a drain creates.**
`FleetClose.test_ccclose_is_run_in_order_niced_json_against_each_repos_checkout` fails when the
suite itself runs at niceness 20, which is what `nice -n 10` gives inside a drain's session
(already at 10); it passes alone at 10. `CL19` and `CV4` in `ccclose.test.js` fail when the file
runs past about ten minutes (735 s here), because the clock is fixed at load and the fixture's
window ends ten minutes on; they pass alone. They sit in `4c087911`'s tests and `502dadc1`'s. The
second is the class `dae742ac` fixed for one test.

**DG20 — note, older rules met in passing.** Three more ways check 15 can read running work as
ended or miss it, none from this delta: `wait %1` with two launches reads as "the command waited
for its own jobs" (P5d); `cmd &word`, with no space after the `&`, is no launch at all (the
forms probe); and form (c) takes any `rc=N` line in the launch's own output as an end, an END
line stamped before the launch included, so form (d)'s time and tie rules do not apply when a
launch appends to a file (P6h). For whoever fixes DG1 to DG4.

**DG21 — note. A rerun on the same brief replaces the earlier end.** By design and said in the
manual; kept from before the delta. It means "each pass leaves its own verdict" is true per
brief, not per pass. For the principal's eye, since the brief's acceptance line reads wider.

### The standing checklist

- **V1, no claim stronger than its evidence.** Findings DG1, DG2, DG3, DG4, DG5, DG6, DG7, DG8.
  Confirmed as written: bad gate files are refused whole and logged once per change of text; a
  second driver is refused; the stop and the walk of `cff1ec94`; the retired-index removal.
- **V2, recorded proofs re-run.** The brief's four lines, in full (ledger below). The one
  explicit proof claim in the delta, "each with a test that fails without its fix": re-run at
  `cff1ec94` (3 pass) and with the tool at its parent (3 fail). Holds.
- **V3, a changed rule swept to every mirror.** `run.md` not swept for the live gate (DG12); the
  changelog (DG13). The manuals and the design note were swept.
- **V4, one fact, one home.** The shell list (DG18). Otherwise each rule sits in the tool's
  docstring and its manual, the house pattern, and they agree.
- **V5, no internal contradiction.** DG10 (`gate` against the gate in force); DG4 (design note
  "a word of", "not before"; code a substring, two seconds); DG18 (three shells against five).
  Cross-references checked for the rule reached: step 6 → `ccfleet close` (reaches a command
  that does the walk it describes); the manual's result-file text → **resume** (reaches the
  resume text, which says "the newest", the root of DG5). Step 6 against `ccfleet close`: no
  contradiction.
- **V6, security and privacy.** Lens 4 above; `/security-review` discharged with grounds.
- **V7, spawn provenance.** Stated in the brief and repeated above, with the spawn prompt.

### Per-commit ledger

Each commit was read body-free (yes for all six).

- `964ff930`: DG5, DG7, DG8, DG9, DG10, DG11, DG12, DG13, DG16 (A1, A2, A4), DG21.
- `36d5a588`: DG1 (reach widened; introduced by `05802db4`), DG2, DG3, DG4, DG6, DG13, DG15,
  DG16 (B1, B4).
- `dae742ac`: none (DG19 is the same class, in later tests).
- `eb68ce1a`: DG13, DG14.
- `cff1ec94`: DG16 (B2, B3), DG17, DG18.
- `fcc22db4`, `CHANGELOG.md` only: none of its own (DG13 is what the changelog lacks).
- Later commits, outside the delta, read by subject only: DG14's order (`4c087911`); DG19
  (`4c087911`, `502dadc1`).

### Re-run ledger

Run from the worktree root on 2026-12-20 UTC, each suite alone, niced, through the background
runner (see *Method*).

- `nice -n 10 python3 -m unittest discover -s instruments -p 'test_ccfleet*.py'` → `Ran 318 tests
  in 841.999s`, `FAILED (failures=1)`, exit 1. (The brief-writer, at `b5455480`: 193 tests, 8
  failures, exit 1.)
- `nice -n 10 node --test instruments/ccclose.test.js` → tests 215, pass 213, fail 2, exit 1,
  735 s. (The brief-writer: 174, 174, 0, exit 0, 476 s.)
- `mandoc -T lint -W style instruments/man/ccfleet.1; echo $?` → no output, 0. (The same.)
- `mandoc -T lint -W style instruments/man/ccclose.1; echo $?` → no output, 0. (The same.)

What failed, and whether it is this delta's:

- The `ccfleet` failure is the `FleetClose` test
  `test_ccclose_is_run_in_order_niced_json_against_each_repos_checkout` ("20 not greater than 20:
  run under nice"), outside the delta; alone at the session's own
  niceness it passes (DG19). The eight `FleetClose` failures the brief-writer saw did not recur.
- The `ccclose` failures are `CL19` and `CV4`, outside the delta; alone they pass (DG19).
- **No test of this delta failed** in either suite: the gate tests, the three chained-brief tests,
  the multi-launch and END-line tests, the leg 1 subshell test, the wakeup-stop test, the test
  `dae742ac` widened, and the retired-index test.
- The pointer's *Test evidence at authoring* is compared at act 2.

### Live-behaviour ledger

- **`ccclose --json` on the review session, read-only.** Exit 1; check 15 fail, correctly: 2 live
  processes and 1 background command not ended (the reviewer's own re-run 2), 1 ended (re-run 1),
  0 launches, 0 schedules.
- **The same piped into a reader.** Same counts; the reader excluded.
- **The same in a subshell with a fallback, piped into a reader.** Same counts; the reader
  excluded: the `210/800` claim holds live.
- **A launch read as gone while alive (DG1).** Reproduced; the process was this reviewer's,
  stopped after.
- **Two launches shown ended one by one (live proof 3).** ❌ naming both units, then ❌ naming unit
  2, then ✅ per unit: the claim holds live on the honest path.
- **A gate edited mid-run.** Run on a scratch `kit_dir` with the suite's stub claude (G5, G6) and
  as a dry drain (G7): held, refused, held, started, as claimed. A dry drain alone cannot show a
  hold, because a dry run starts regardless of the gate.
- **The brief's `sleep 600 & sleep 600 &` then `ccclose` on the session: NOT RUN as written.** A
  subagent's `&` launches are not read by leg 3 of any session; run as live proof 3 instead.
- **A live drain on a real `kit_dir`: NOT RUN.** It needs a live write and real launches; the
  scratch runs above stand in.
- **`/security-review`: NOT RUN**, discharged (lens 4).
- **DG6 live: NOT RUN.** It needs a real queue; shown by reading.

Nothing the reviewer started is left running; the scratch clones and fixtures are cleared.

### NOT DONE

Nothing the brief or `REVIEW.md` asks of act 1 was skipped. The three NOT RUN lines above are
the only checks not made in the form asked, each with its grounds and what stood in.

### Follow-up checklist (for the decider; nothing here is applied)

- [ ] DG1: decide before check 15's ✅ is next relied on for a detached launch (issue, silent).
- [ ] DG2, DG3, DG4: decide together with DG1; they share one cause (text proofs on a
      fail-closed check) and one test round.
- [ ] DG5: decide; a resume or a fold of an item with two briefs is the trigger to watch for.
- [ ] DG6 to DG16: minor; one board item could carry them.
- [ ] DG13: three changelog entries.
- [ ] DG19: route to the passes that own `ccfleet close` and the later `ccclose` tests.
- [ ] DG20: for whoever takes DG1 to DG4.
- [ ] Act 2: the held sibling, the barred records, the six commit bodies; check the claim and the
      pointer disclose the off-tier orchestrator; check barred records for a numbered *Close* step.

**Overall, restated: Not ready to use (FAIL) — 1 MAJOR · 4 MODERATE · 11 minor · 5 notes.**
Act 1 ends here. The held sibling has not been opened.

### Reconcile

Act 2, 2026-12-20 UTC. Nothing above this heading has been changed since act 1 was committed
(`494278df`, checked to be an ancestor of HEAD with a clean tree before anything was opened). The
held sibling was opened once, at 13:42Z, after that check. Its text is not copied here; the
orchestrator folds it in below.

**The release message, verbatim** (the held file's path replaced by `<HELD_COPY>`; re-wrapped to
this file's width, no word changed). It is process only: it names what may now be read and the
shape of this section, and says nothing about the delta or a finding.

> Act 1 is committed and landed on the mainline (494278df); act 2 is released. You may now read
> this one held file, the brief's sibling: <HELD_COPY> — and the barred records the brief's act 2
> names. Follow the brief's act 2: append `### Reconcile` beneath your verdict, never revise act-1
> text, mark any finding formed at reconcile as such with a DG id after your last, restate the
> overall line MAJOR count first, and add the brief's three plain lines. Do not copy the sibling's
> text into the brief; the orchestrator folds it in verbatim afterwards. Keep your review log
> current. Put this release message into the verdict's provenance verbatim, with each absolute
> path replaced by its named placeholder (`<HELD_COPY>` for the held file). Commit nothing. Reply
> ending "ACT 2 SAVED".

**Read in act 2.** The held sibling whole (9 questions, 5 facts, as counted); the queue pointer
`160/1980` whole; the intent records `210/730`, `210/740`, `210/760` and `210/800` whole; the
message bodies of the six delta commits, of `76edb601`, and of the claim and act-1 commits; the
brief-writer's session record whole and the authoring run's by its matching lines; `210/550`'s
first 32 lines and `210/540` by matching lines; the header and matching lines of the brief for the
queued pass `160/1710`. **Searched, not read whole:** the 312 files in `docs/reviews/` (55 name
`ccfleet` or `ccclose`), the 385 session files, the board and its archive, for the pgrep proof
form, for `05802db4`, for a numbered *Close* step, for an earlier decision on what a resume and a
fold leave, on who may edit the live ceiling, and on check 15's printed command text. The review
log lists each search and its hits. **NOT DONE: every prior verdict read whole.** Grounds: the
reconcile needs what bears on a finding here, and the searches were built from each finding's own
terms; a reader who wants more has the search terms to extend.

#### The sibling's questions

- **Q1** (cut and count agreeing while a proof lands on the wrong unit; heredocs, subshells,
  nested quotes). On the three shapes it names, no: probed at act 2 (a heredoc feeding one unit and
  naming the other's file, a quoted argument holding `&` and a redirect, double quotes holding
  single quotes, one subshell holding two launches), each cut right and each stayed ❌ when the
  wrong file was read. The misassignment is real on shapes the question does not name: a loop
  (DG3) and identical units or a shared target (DG2). Found in act 1 without the question.
- **Q2** (is a label-tied END line too weak to count). As built, yes: DG4, with P6a and P6b.
- **Q3** (a resume of a middle pass writing over the newest pass's file; "the worker judged it
  rare and left it unguarded"). Yes, and wider than asked: DG5's R5 is this case; R6 is the same
  by a fold; R4 is the converse, the newest pass's own resume landing in an older pass's file when
  its launcher died. So the authors knew of one of the three and chose not to guard it. That
  choice is in the pointer only: the manual and the docstrings state "each pass leaves its own
  verdict" and "a resume keeps the brief its file records" with no such limit. DG5 stands as
  written, MODERATE; the knowing omission from the reader-facing text is a V1 point within it.
- **Q4** (is the tightened pid rule a false-fail risk worth it). Worth it. Its false fail is a
  two-launch command that printed one pid and whose runs have both ended: it now stays ❌ until
  each unit is shown, and it says why (C7b). The rule it replaced let one pid clear every launch.
  The weakness found runs the other way: the count is met by any second number (C7a, in DG2).
- **Q5** (is step 6's id and repo source exact). Not for every session it names: DG14.
- **Q6** (can the walk reach a shell that is not this tool call's). A harness that is not
  recognised: no, the walk stops at it because it is not a shell (W1). A terminal's login shell:
  yes, when a person runs it from a nested shell (W3), and the code before the delta already
  excluded the same in the simpler shape (W3b). No way was found for a session's own tool call to
  reach past its harness. DG18 stands as a note.
- **Q7** (does the cancellation wording match a result it should not). By construction, yes
  (P9b, DG17); in 103 real calls, never. Stays a note.
- **Q8** (the merge keeps a deleted key's last value; `min_mem_pct: 0` is a valid edit that turns
  off a fail-closed hold; does "a typo never loosens" overclaim; is the file an acceptable
  control). The overclaim: yes, DG8, found independently. The control: DG12 (same user only, mode
  0644; not "anything on the machine"). The deleted-key point was seen in act 1 and not raised: a
  partial file changing only what it names is what the test's own words and the merge say, and a
  key cannot be put back to its default except by typing the default. Left as observed; no
  finding. A valid edit to 0 is the operator's act, logged.
- **Q9** (can one label be the leading part of another's file name). Yes: DG4 (P6a: a repo alone
  against any label in that repo; P6b: item `12` against `12-3`). Found independently.

No question pointed at DG1, DG6, DG7, DG9, DG10, DG11, DG13, DG15 or DG16.

#### The sibling's facts

- **F1, the authors' bar answers.** The worst failures they name are the ones found: "a resume or
  fold writes over another pass's verdict" (DG5) and "`ccclose` clears a still-running launch (a
  wrong unit cut, or an END line tied to the wrong unit by label)" (DG2 to DG4). They do not name
  DG1's cause, a pattern the process's argv cannot hold. Of the widening's two: the walk climbing
  too far was not reproduced on the harness path; a stop ending a wakeup it did not cancel was
  reproduced only by construction (DG17).
- **F2, test evidence at authoring.** 180 (`test_ccfleet` and `test_ccfleet_dp`) and 172, then
  174, for `ccclose.test.js`; the brief-writer's 193 and 174; 318 and 215 here. The growth is the
  46 later commits; no count disagrees with a re-run. The authors' three other lines, re-run at
  act 2 at HEAD `494278df`: `tools/test_templates.py` 74 tests, OK (58 then); `blockscan` clean;
  `tools/test_subject_skills.py` 58 tests, **1 failure**,
  `test_work_run_step_one_handles_a_symbolic_link`, which reads the work-run skill's text, not
  `skills/review/run.md`: outside this delta, and named here so it is not lost (see DG19's note).
- **F3, why move aside rather than key by brief.** The reason holds as far as it goes: a resume
  and a fold carry no brief. They do carry a session id, or a worktree, and line 1 of every result
  file records a session. DG5's counsel rests on that and needs no brief.
- **F4, the chained-briefs test was flaky at landing.** It passed in both whole runs of its
  suite here (one unmutated, one mutated). No finding; `76edb601` is another pass's subject.
- **F5, "as many pids" in the body, "at least as many" in the code and the design note.** Agreed;
  no finding. The count either way is not a match of pid to unit (C7a).

#### The authors' account, against the findings

- **DG1.** Stands, MAJOR. Two things the open records add. `210/550`, the record form (b) was
  built from, offers as a fix "a later command whose result shows the process is gone, such as a
  `pgrep -f '<launch command>'` that returned nothing": the paste-the-command-line reading is the
  record's own, which is the path act 1 called natural. And `05802db4` is in the delta of another
  queued pass, `160/1710`, briefed and not yet run (its brief holds no verdict), so no earlier
  ruling on this exists and none was found by search. That pass's reviewer must meet it cold
  (rule 2); the decider should know both passes touch the same lines.
- **DG2.** Stands. `36d5a588`'s body repeats the claim ("one unit's proof never clears
  another's").
- **DG3.** Stands, and the body adds to it: it lists "the loop fallback" among what "the tests
  cover". They do not (P5c, mutant B4).
- **DG4.** Stands. The body says the label tie is "said to be weaker"; saying so does not make a
  prefix match a tie.
- **DG5.** Stands; see Q3.
- **DG6 to DG12.** Stand as written. `964ff930`'s body carries DG8's sentence in a stronger form
  ("a typo can neither loosen the gate nor end the run"). `210/730` gap 3, the need the gate
  answers, was a gate set too low that could not be raised; nothing in it or in the body says who
  may raise one (DG12) or what becomes of an edit at restart (DG11).
- **DG13.** Stands. No record explains the missing entries.
- **DG14.** Stands. `eb68ce1a`'s body says "The id and the repo come from the END and START
  lines ccfleet already writes": true of a drain's passes, not of a fold, a resume or a pass whose
  launcher died. Its line on numbering ("the numbers earlier records cite still hold") was
  checked against the open records: 13 lines cite a numbered close step; each `run.md` "step 6"
  among them means the new step, and the older ones cite steps 1, 3 and 4, which did not move.
  Nothing was broken. `210/740` asked for "every pass and resume"; the step adds folds, rightly.
- **DG15.** Stands. No earlier finding on check 15's printed text was found.
- **DG16.** Stands, with one more overclaim behind B3: `210/800`'s close note says the tests
  cover the walk stopping "at a non-shell and at the harness". The one fixture that could show
  the second has a harness that is not a shell, so the non-shell stop passes it alone.
- **DG17, DG18.** Stand as notes. `210/760` quotes the harness's real answer, which matches the
  shape the census found.
- **DG19.** Stands. `dae742ac`'s body says its test now "checks what it means to under any load";
  true of that test here (735 s, load to 60). `210/790` records the earlier `FleetClose` failures
  as a niced runner's and closes them; the one seen here is what is left of that class, at the
  niceness ceiling. Add to it the `test_subject_skills` failure under F2: three suites the house
  runs, each with a failure outside this delta at the HEADs tested.
- **DG20, DG21.** Stand. `210/730` gap 2 asked for "key the result file by brief (or append)"; a
  rerun on the same brief does neither.

**A check act 1 left open, closed.** The claim line on the pointer and the claim commit's body
both disclose the off-tier orchestrator, that it forms no finding, and the drain session that
started it. With the spawn prompt and the release message above, the conditions rule 4 sets for
an off-tier orchestrator are met on the record.

#### Formed at reconcile

**DG22 — note — formed at reconcile. The queue pointer carried the authors' account; the intent
records did not.** `REVIEW.md` rule 4 keeps a pointer to "refs only, no evaluative account, which
belongs in the intent record", and § *Whether work earns a review at all* puts the bar's three
answers in the intent record on labelled lines. Here the pointer `160/1980` itself holds the bar
answers, the questions for the pass and the test evidence, for the original delta and again for
the widening, and `210/730` and `210/740` hold no such lines for these builds. The brief-writer
contained it: it barred the pointer and moved its account to the held sibling, and this reviewer
read neither before act 1. So no harm came of it in this pass; it is recorded because the next
brief-writer may not catch it, and `pointerscan` only warns. Not a finding on the tools.
*Counsel:* move the account to the intent records when this item closes.

No act-1 finding changes severity or label. Nothing is withdrawn.

#### The overall line, restated

**Not ready to use (FAIL in this brief's words) — 1 MAJOR · 4 MODERATE · 11 minor · 6 notes**
(DG1; DG2 to DG5; DG6 to DG16; DG17 to DG22, the last formed at reconcile). The review finished
and found major issues. All findings are the principal's to decide; nothing is applied.

The three plain lines, as they stand after the reconcile:

1. **Pacing.** A bad, unreadable or deleted gate file never loosens it. It can still loosen with
   no act of the operator's in two ways, both by design: any process of his own user can write
   the file and the log does not say who did (DG12), and a tightening made live is dropped when
   the driver ends, so a restarted driver runs on the config's looser gate with nothing said
   (DG11).
2. **Verdict files.** Yes. A resume or a fold writes the newest `<repo>-<item>.md` whatever brief
   it records, so a verdict can head another pass's file under that pass's brief and push its
   verdict under "superseded" (DG5; one of its three shapes was known to the authors and left
   unguarded). A rerun on the same brief replaces the earlier end, by design (DG21).
3. **`ccclose`.** Yes. It read a launch as gone while the process was alive in the table it had
   just read (DG1, live), and it can be brought to the same answer by a shared log or identical
   commands (DG2), a loop (DG3), or a label that is the start of another's file name (DG4).

**For the decider, beyond the act-1 checklist.**

- [ ] DG1 and `160/1710`: two passes on the same lines; decide where the fix is owned.
- [ ] DG22: move the pointer's account into the intent records at close.
- [ ] The `test_subject_skills` failure at `494278df`: route to whoever owns the work-run skill.

Act 2 ends here.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-20)

The text below is the brief's held sibling,
`2026-12-06-0150-drain-gate-result-keys-close-proofs-cold.deferred.md`, copied verbatim. Its brief-writer (`31cb3a2d`) saved it outside the repo and every worktree when
the brief was written; it was never committed. The per-pass orchestrator (headless session
9c4a0a54, under drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3) held it there unread,
released its path to the reviewer only after act 1 was committed and landed at `494278df`, and
folds it here after act 2 was saved. The orchestrator formed no finding and wrote no severity.

# Held back — `2026-12-06-0150-drain-gate-result-keys-close-proofs-cold.md` (`160/1980`)

Released to the reviewer only after its act-1 verdict is committed. Written 2026-12-06 UTC by
headless brief-writer `31cb3a2d` (Opus 5.5), started by fleet health sweep orchestrator
`5ceec9c9`. By count: 9 questions, 5 facts. Q1–Q7 are the authors' (the queue pointer's
*Questions for the pass*, original and widened, quoted); Q8–Q9 and the facts' framing are the
brief-writer's. None is a finding: the brief-writer forms none.

## Questions

- **Q1** (pointer, verbatim): "can the unit cut and the scan's count agree while assigning a
  proof to the wrong unit (heredocs, subshells, nested quotes)".
- **Q2** (pointer, verbatim): "is a label-tied END line too weak to count".
- **Q3** (pointer, verbatim): "does a resume of a middle pass in a chain of briefs write over the
  newest pass's file (the worker judged it rare and left it unguarded)". Mechanics the
  brief-writer read: a resume looks up `<repo>-<item>.md`, which after a move-aside is the
  newest pass's, and `write_result` with no `brief` keeps that file's own brief line.
- **Q4** (pointer, verbatim): "is the tightened pid rule (one pid no longer clears several
  launches) a false-fail risk worth it".
- **Q5** (pointer, verbatim): "is run.md step 6's id and repo source exact".
- **Q6** (widening, verbatim): "can the walk reach a shell that is not this tool call's (a
  terminal's login shell, a harness that is not recognised)".
- **Q7** (widening, verbatim): "does \"cancelled N pending wakeup(s)\" match a result it should
  not".
- **Q8** (brief-writer): `Pacing.gate()` merges the file's keys over the gate in force, so a key
  deleted from the file keeps its last value rather than falling back to the default; and a
  valid edit such as `min_mem_pct: 0` turns off the memory reading's fail-closed hold (logged,
  but valid). Does "a typo never loosens the gate" overclaim, given it covers only text that
  fails to parse, and is a gate file writable by anything on the machine an acceptable control?
- **Q9** (brief-writer): a label tie accepts a file read named `<label>-…` or
  `resume-<label>-…`. Can one label be the leading part of another's file name (items or repos
  whose names share a hyphenated prefix), so an END line ties to the wrong unit?

## Facts

- **F1 — the authors' bar answers** (pointer, verbatim). Original: "What rests on it: drain
  pacing, the verdict files a drain's close reads, and whether a close trusts launched work
  ended. Worst failure: a gate edit loosens pacing unseen; a resume or fold writes over another
  pass's verdict; `ccclose` clears a still-running launch (a wrong unit cut, or an END line tied
  to the wrong unit by label). Why tests and use would not surface it: the tests use fake
  sessions, synthetic transcripts and extreme gates; a wrongly cleared launch looks exactly like
  a clean close." Widening: worst failure "the shell walk climbs too far, so a detached process
  left running under the same top shell reads as part of the tool call and the close passes with
  it alive; or a stop ends a wakeup it did not cancel"; why the floor misses it, "the tests use
  fixture process tables and transcripts, not a live harness's shell tree".
- **F2 — test evidence at authoring** (pointer and `fcc22db4`'s body): `test_ccfleet` and
  `test_ccfleet_dp` 180 tests, `ccclose.test.js` 172, `tools/test_subject_skills.py` 45,
  `tools/test_templates.py` 58, blockscan clean, `mandoc -T lint -W style` clean on both man
  pages, run niced at load 50 to 145 (2026-11-30); at the widening, `ccclose.test.js` 174/174 on
  the rebased branch (2026-12-05). Compare with the brief's re-run counts.
- **F3 — the authors' reason for moving aside rather than keying by brief** (`964ff930`'s body):
  keying every file by brief "would have broken the lookups that find a pass by repo and item (a
  resume and a fold carry no brief; the drive's skip and pass_started glob the label)".
- **F4 — the gap-2 test was flaky at landing** (`76edb601`'s body, outside this delta): the
  chained-briefs test "runs four short passes back to back and failed about one run in two"
  until `stamp_dir` took a counter.
- **F5 — wording between body and code**: `36d5a588`'s body says a printed pid clears several
  units "only when there are as many pids as units"; the design note says "at least as many",
  and the code tests `pids.length >= e.units` (`instruments/ccclose`, near line 2570 at
  `b5455480`). The code and the design note agree; the body is looser.

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The Fable reviewer's running log, kept outside the repo while the pass ran and appended here
verbatim by the orchestrator at the fold. One form-only fix, for a gate: a `datescan` allow-marker
appended to the line giving the load averages `11/14/17` (read as a slash date); no word of the
log changed. The file outside the repo is deleted.

# Review log — atelier 160/1980 (drain gate, result keys, close proofs), cold pass

Reviewer: fresh session spawned by orchestrator 9c4a0a54; model found running as: `claude-fable-5-2`
(Fable 5.2). Worktree: `<WORKTREE>` (the review worktree, detached HEAD). HEAD pinned:
`465223bc18c228ef4c2a910157d0c5b7e365a719`. Started 2026-12-20T12:40Z (`date -u`).

## Start-up

- `uptime` at 2026-12-20T12:40:47Z: load averages 18.60 16.97 19.34 on 12 cores (`sysctl -n hw.ncpu`).
  High: suites run under `nice -n 10`, one at a time, foreground.
- `git status --short`: clean. `git log --oneline -3`: 465223bc (claim), fecde462, a22886c4 — subjects
  only; these read as process records, none an author's account of this delta.
- Session-log step skipped (REVIEW.md rule 2). `ccopen` not run.
- Read the brief whole (371 lines). Read `docs/method/REVIEW.md` whole (1135 lines).
- Barred material met at start-up: the harness loaded the repo's CLAUDE.md and a user-level
  instruction file (private context, none of it about this delta). Nothing from the barred list.

## Checks (running)

### Floor (2026-12-20T12:45Z)

- `git merge-base --is-ancestor <c> HEAD` for 964ff930 36d5a588 dae742ac eb68ce1a cff1ec94 fcc22db4:
  all six OK (none MISSING).
- `python3 tools/coldsweep.py --root . --commit <sha> --path …` run for all six with the brief's exact
  path lists, output to scratch files, each read whole: 964ff930 (491 lines), 36d5a588 (524),
  dae742ac (38), eb68ce1a (35), cff1ec94 (351), fcc22db4 `--path CHANGELOG.md` (32). Each ended with
  coldsweep's "message body not printed" line. fcc22db4: 5 board-store files left out by default
  (named by coldsweep in its footer by path only; not opened).
- `git log --oneline 964ff930..HEAD -- <the eight paths>`: 46 commits listed (subjects only). The brief
  named two later commits (4c087911, 76edb601) at b5455480; HEAD has many more on these paths (among
  them a governor c6ffe4bd, 88e8b129 spend limit, 48720982 queue contract, c39e3768 one start module,
  afd5cb11/93afa05e/7f04db9b/502dadc1 on ccclose). Tools are reviewed as they stand at HEAD; each
  finding is attributed to the commit that introduced it.

### Lens 1 first act — load-bearing assumptions named by the reviewer BEFORE reading HEAD code

Written after reading the six diffs body-free and before any probe. Each gets a probe below.

Live gate (964ff930)
- A1. Every writer of `<kit_dir>/gate` is the operator: nothing else on the machine (a second driver,
  a dry run in the same kit_dir, a governor, another user-level process) writes or removes it.
- A2. "Refused whole, last good stays" is safe because the last good gate is never looser than the
  operator intends; and the validation refuses every loosening shape that is not a deliberate number
  (Infinity/1e999, huge values, duplicate keys).
- A3. "A typo never loosens the gate": every typo yields an invalid file. (A typo inside a number is
  still a valid number.)
- A4. The gate is re-read "every loop": the read happens on each loop, not only when a start is possible.
- A5. One driver per kit_dir, so one writer/remover of the gate file; a refused second driver touches
  nothing.

Result files (964ff930)
- B1. A brief's identity is its BRIEF string; `brief_note` is stable under re-reading (idempotent).
- B2. `<repo>-<item>.md` always holds the pass a resume/fold belongs to (the newest pass IS the pass
  being resumed or folded). A resume of an earlier brief's cut-off pass after a later brief's pass ran
  would write into the later pass's file.
- B3. Results folders are per UTC day: the set-aside sees an earlier file only inside today's folder.
- B4. The slug is safe as a file name (no traversal, no collision that loses a file).
- B5. Line 2 of a result file is ccfleet's own, never the session's text.

Per-unit proofs and END lines (36d5a588)
- C1. The cut of the command text matches what the shell ran (heredocs, subshells, `$(…)`, case `;;`,
  `&` forms, comments).
- C2. "Cut count equals scan count" is enough to trust the cut (two wrong counts can agree, e.g. a
  loop body with one `&` plus one other launch).
- C3. A unit's text is a fair stand-in for its process's argv (pgrep pattern "a plain substring of its
  own words"; a later pid "whose argv is its own").
- C4. A ccfleet END line means the launched thing (the ccfleet process the session let go of) ended,
  not only the headless session inside it.
- C5. A label names one launch: no other session with the same label ends after the launch began.
- C6. A session id of 8+ characters that is a substring of the command can only be that session's id.
- C7. "At least as many printed pids as units" means one pid per unit.

Wakeups and shell walk (cff1ec94)
- D1. The harness's ScheduleWakeup really has a stop form, and its answer really reads "cancelled N
  pending wakeup(s)"; that answer never appears on a call that also schedules a new wakeup.
- D2. A stop call with no result (cut off) ended nothing.
- D3. Everything under the outermost shell below the harness is this one tool call; no long-lived
  shell holding earlier launched work sits in that chain.
- D4. The harness is recognised (so the walk stops), or is a non-shell (so the walk stops anyway).

run.md step 6 (eb68ce1a)
- E1. The three lookups it names (`session=` in `.end`, `wt=` on START in `logs/pass-*.out`, a resume's
  START line) exist in that shape at HEAD, and `ccclose --session <id> --root <repo>` can find a
  headless session's transcript from where the closing session runs.
- E2. The step and `ccfleet close` (later commit) agree at HEAD.

### Re-run 1 started (2026-12-20T12:43:56Z)

- `nice -n 10 python3 -m unittest discover -s instruments -p 'test_ccfleet*.py'` from the worktree root,
  output to a scratch file. Run through the harness's background runner, NOT in the foreground: the
  harness caps a foreground command at 600 s and the brief-writer's own run took 548 s at a lower load
  (load here 18 at start). One suite at a time is kept: nothing else heavy runs beside it (light
  single-file node probes only). Disclosed as a harness limit managed, not a check skipped.

### Code read at HEAD (files and lines)

- `instruments/ccfleet`: 625-660 (load_config gate defaults), 1251-1345 (read_headroom, GATE_KEYS,
  default_gate, gate_ok, describe, machine_speed, read_gate), 1905-1945 (end_line, stamp_dir),
  2245-2345 (results_day, pass_result_path, brief_note, result_brief, set_aside_other_brief,
  write_result), 2396-2545 (run_one ends), 2585-2600 (say), 2700-2925 (Governor, Pacing whole),
  3330-3450 (Watch, drive), 3510-3790 (drain whole), 4210-4380 (ended_hooks, review_log, one_pass,
  pass_log, resume), 4815-4850 (driver_reading), 5470-5540 (main dispatch: DriverLock taken before
  drive()/drain(), so before Pacing() writes the gate file).
- `instruments/ccclose`: 2186-3080 whole (check 15: readProcs, liveProcesses with the shell walk,
  unquoteCode, segmentsOf, redirectTargets, cutCode, splitUnits, scanForms, launchForms, pidsOf,
  matchesLaunch, noteLaunch, noteLaunchResult, readSubagentShells, noteShell(Result), fleetEndsOf,
  pidReadGone, laterPids, pgrepGone, resultFileEnded, fleetLabels, fleetEndEnded, judgeLaunched,
  checkLaunched), 503-520 (codeOf).
- `instruments/ccclose.design.md` 306-515 (check 15, whole). `instruments/man/ccfleet.1` 340-385,
  620-632, 1695-1715, 2860-2895.
- `instruments/test_ccfleet.py` 363-430 (EndToEnd fixtures), 1483-1620 (RKLifecycle and the three
  210/730 tests). `instruments/ccclose.test.js` 1-140 (world, transcript), 2539-2547, 3315-3323.

### Probe set 1 — ccclose check 15 on synthetic transcripts (2026-12-20T12:5xZ)

Script: scratch `probes/p_ccclose.js` (requires the worktree's `instruments/ccclose`, writes a JSONL
fixture per case, calls `readTranscript` then `checkLaunched(t, sid, procs, NOW)`; same helpers as the
suite's `shown`/`call`). Command: `nice -n 10 node <scratch>/probes/p_ccclose.js <WORKTREE>`.
Results (✅ = check 15 lists the launch as ended; ❌ = blocked):

| id | launch command (fixture) | later reads (fixture) | result |
|---|---|---|---|
| forms | `for n in 1 2 3; do nohup ./job.sh $n >> /w/jobs.log 2>&1 & done` | – | units=1, unitList=null (so it is read as ONE launch, all proof forms) |
| forms | `for …; do nohup ./job.sh $n > /w/job-$n.res & done; nohup ./other.sh > /w/o.res &` (the suite's shape) | – | units=2 and unitList has 2 entries, the first `do nohup ./job.sh $n > /w/job-$n.res`: cut and count AGREE |
| forms | `nohup sh -c 'a.sh & b.sh &' &` | – | units=1, unitList=null (read as one launch) |
| forms | `python3 long-driver.sh &echo started` | – | units=0, no form: not a launch at all (older rule: `&` needs a space/end after it) |
| P2a | `nohup ./long-job.sh --all > /w/a.res 2>&1 &` | `pgrep -f 'nohup ./long-job.sh --all'` → Exit code 1 | ✅ "gone, by command line" |
| P2b | same | `pgrep -f './long-job.sh --all > /w/a.res'` → Exit code 1 | ✅ |
| P2c | `MODE=fast ./long-job.sh > /w/a.res 2>&1 &` | `pgrep -f 'MODE=fast ./long-job.sh'` → Exit code 1 | ✅ |
| P2d | `nohup ./alpha-driver.sh > /w/a.res & nohup ./beta-driver.sh > /w/b.res &` | one nohup-led pgrep each | ✅ "2 things let go of, each shown finished" |
| P2e | as P2a, process table given with pid 4242 `/bin/sh ./long-job.sh --all` alive, no session env | as P2a | ✅, check status pass |
| P3a | `nohup ./a.sh >> /w/run.log 2>&1 & nohup ./b.sh >> /w/run.log 2>&1 &` | ONE `tail -1 /w/run.log` → `exit=0` | ✅ both units, each citing the same file |
| P3b | `python3 worker-script.py & python3 worker-script.py &` | `ps -o pid,command -p 71599` (one line), then `ps -p 71599` gone | ✅ both units on pid 71599 |
| P3c | same, table given with 71600 `python3 worker-script.py` alive (no session env) | the one ps line for 71599 | ✅ both units; status pass |
| P5a | loop alone, shared log (first forms row) | `tail -1 /w/jobs.log` → `exit=0` | ✅ by result file (not pids only) |
| P5b | `for …; do ./worker-script.sh >> /w/jobs.log 2>&1 & done; ./other-script.sh > /w/o.res &` | one read of each file, `exit=0` | ✅ "2 things … each shown finished" (3 loop jobs + 1) |
| P5c | the suite's loop test shape and its two reads | – | ❌, naming "unit 1 of 2 "do nohup ./job.sh $n > /w/job-$n.res"": blocked because `/w/job-1.res` is not the literal target `/w/job-$n.res`, not because only pids are taken |
| P5d | `python3 first-driver.sh & python3 second-driver.sh & wait %1` | – | ✅ "the command waited for its own jobs" (older rule, not this delta) |
| P6a | `nohup ccfleet --by me run alpha --prompt p.md > /dev/null 2>&1 &` | `cat /k/logs/alpha-010-….json.end` → END line of label alpha-010 | ✅ "tied to the launch by its label alpha" |
| P6b | `nohup ccfleet --by me pass repo-x 12 /w/brief.md …&` | `cat /k/logs/repo-x-12-3-0932-….json.end` → END of repo-x-12-3 | ✅ tied by label repo-x-12 |
| P6c | two `ccfleet pass repo-x 12-3 …` units in one command | one END line | ✅ both units on the one line |
| P6d | `nohup ccfleet … resume repo-x /w/wt <uuid> --prompt p.md …&` | `cat /k/notes.txt` → `END <t> rc=0 result=DONE session=--prompt out=/k/x.md` | ✅ "the launch names that session" (substring, not a word) |
| P6e | `ccfleet pass repo-x 12-3` | END line stamped 1 s before the launch | ✅ (2 s slack in code; not in the design note or manual) |
| P6f | `nohup ccfleet … drain --max 2 > /k/drain.out 2>&1 &` | `grep ^END /k/logs/pass-….out` | ❌ (a drain has no label and names no session) |
| P6g | same | `tail -2 /k/drain.out` → `DRAIN EXIT: queue empty` | ❌ (prose) |
| P6h | `nohup ccfleet … pass repo-x 12-3 … > /k/p.out 2>&1 &` | `tail -1 /k/p.out` → an END line stamped 200 min BEFORE the launch | ✅ by form (c): `rc=0` is an exit line, so (d)'s time and tie rules are not applied |
| P9a | wakeup scheduled; then a `stop: true` call with no result | – | ⚠️ still pending (a stop with no answer ends nothing) |
| P9b | wakeup scheduled; then a call with `delaySeconds: 900` answered "Next wakeup scheduled (cancelled 1 pending wakeup)" | – | both ✅; scheduled=0: the NEW wakeup reads as stopped |
| P9c | schedule; stop that errored; schedule | – | both ⚠️ |
| P9d | stop (cancelled 0) first; then schedule | – | ⚠️ |
| P9e | schedule; `stop: true` answered "Loop stopped." (no count) | – | ✅ |
| P9f | schedule; `stop: "true"` (a string) | – | both ⚠️, the second listed "wakeup in ?s" |


### Live proof 1 — a pgrep "gone, by command line" while the process runs (2026-12-20T12:50Z)

Mine to start and stop: `nohup sleep 611 > /dev/null 2>&1 &` (pid printed by `$!`; a duration picked
so no other process matches). Then, with it alive:
- `ps -p <pid> -o pid=` → 1 line (alive); `ps -p <pid> -o command=` → `sleep 611` (nohup execs its
  command, so the process's argv does not hold the word nohup).
- `pgrep -f 'nohup sleep 611'` → exit 1, no output. `pgrep -f 'sleep 611' | wc -l` → 1.
- Scratch `probes/p_live.js`: a synthetic transcript holding exactly those two calls and their real
  outputs (launch, then the pgrep with "Exit code 1", is_error), judged by the worktree's
  `checkLaunched` with the REAL process table from the tool's own `readProcs()`:
  `process table read ok=true rows=953 holds pid <pid>: true` ·
  `check 15 status=pass counts={…"launches":0,…"ended":1…}` ·
  `✅ detached launch: … nohup sleep 611 > /dev/null 2>&1 & — gone, by command line: a later pgrep -f
  'nohup sleep 611' found nothing (weaker than a pid)`.
- `kill <pid>`; `ps -p <pid>` → 0 lines. Nothing left running; scratch fixture dir removed by the script.
Criterion: check 15's ruling (the principal, 2026-11-22: launched work "must be checked for by
ccclose and it must report that as a blocker") and V1. Candidate finding: REPRODUCED, live.
Attribution: `pgrepGone` came in with 05802db4 (2026-11-24, outside this delta; found by
`git log -S'function pgrepGone' --format='%h %ad %s'`, subjects only); 36d5a588 runs it per unit and
so opens it to multi-launch commands, which before it only pids could clear (P2d).
Not raised as a separate point: `sleep` is an Apple platform binary, so leg 1 cannot see it by
environment (the design note says so); that is why nothing else in check 15 catches the live pid.

### Harvest checks (2026-12-20T12:5xZ)

- The brief's coldsweep line, verbatim with all six `--also-exclude`: 33 hits over 946 files; by file:
  instruments/ccclose 15, instruments/ccfleet 10, instruments/test_ccfleet.py 6, CHANGELOG.md 1
  (line 1726, an older "Pacing" entry), one census file 1 (a 2026-11-23 line on `<kit_dir>/max`). No
  `--include-barred`.
- coldsweep (same excludes) for `kit_dir>/gate|kit_dir./gate|live gate|gate is live|headroom gate`:
  outside ccfleet, its manual and its tests: 2 hits, neither about this gate. So the live gate is
  stated in `instruments/ccfleet` (docstring, `Pacing`) and `instruments/man/ccfleet.1` only.
  `skills/review/run.md` Mode 1 step 3 (lines 170-192, read whole) names the live `<kit_dir>/max`,
  the governor and (line 246) `<kit_dir>/limits`, and does not name `<kit_dir>/gate`.
- coldsweep for `~<brief>|another brief|earlier brief|<repo>-<item>~|brief it ran`: outside ccfleet,
  its manual and tests: 1 unrelated hit. `run.md` (read whole, 448 lines) does not mention the
  `~<brief>` name; its Close step 5 says to count "the result files" of each day folder.
- `grep -n "^### " CHANGELOG.md` between lines 600 and 900, and greps for `210/730`, `210/740`,
  "END line", "live gate", "per unit", "several launches", "ccfleet close", "step 6": the only entry for
  this delta is the 2026-12-05 one fcc22db4 added (lines 754-764, for cff1ec94). No entry names the
  live gate, the per-brief result files (964ff930), the per-unit proofs or ccfleet END lines
  (36d5a588), or run.md § Close step 6 (eb68ce1a). `git show --stat --format='%h' <sha> | grep -c
  CHANGELOG.md` (hash and stat only, no body) → 0 for 964ff930, 36d5a588, eb68ce1a (and 4c087911).
  Rule: `docs/method/PROPAGATION.md` lines 28-32 ("`CHANGELOG.md` carries one human-readable line per
  doctrine change") and 410-412 ("a commit that changes what a skill, command or method file tells a
  session to do carries its entry in the same commit").
- Close step numbers: coldsweep for references to a numbered Close step outside the barred paths:
  0 hits (records inside barred paths are checked at act 2).
- Retired-index grace (cff1ec94): `grep -n "RETIRED_INDEX_ACCEPTED_UNTIL|CCCLOSE_TODAY|todayUtc|accepted
  until"` over ccclose, its tests, design note, manual and instruments/README.md: one hit, the test's
  own `doesNotMatch`. `checkSessionRecord` read at HEAD (1257-1280): an index-only window fails. It
  removed what it said. No finding.
- `instruments/README.md`: grep for gate / result file / END line / launched: no statement of any
  rule this delta makes (it points at the design note and manuals). No second home there.

### Reading notes that became candidates (criteria beside each)

- ccfleet `resume` (4368) and a fold (`run --in --item`, 2513) write to `pass_result_path`, the newest
  day's `<repo>-<item>.md`, with no check that the file's session or brief is the pass being
  finished. Candidate: a resumed or folded pass files its verdict in another brief's file. Probe R4-R6.
- ccfleet `run_one` 2523-2528: after the END line is printed and kept (`end_line`), the launched
  `ccfleet pass` process still runs the queue's `release`/`ended` commands and removes the worktree
  (2529-2540). So an END line shows the session ended, not that the launched command has. Risk only.
- `ccfleet gate` (5477-5480) judges `cfg["gate"]`, the config's, never the live file. Probe G5.
- `load_config` (639-641) fills gate defaults and checks neither keys nor values; `Pacing.__init__`
  writes `cfg["gate"]` whole to the file its own reader then checks for unknown keys. Probe G2.
- ccclose `pgrepGone` (2802-2815): the pattern must be a substring of the unit's TEXT (redirects,
  `nohup`, assignments included), not of anything a process's argv can hold. Live proof 1.
- ccclose `judgeLaunched` 2961-2985: each unit searches every later read on its own; nothing marks a
  read, a pid or an END line as used. Probes P3a-c, P6c.
- ccclose `launchForms` 2512-2514: `units = max(amps, kw, …)`; the cut is taken only when units > 1,
  and trusted when its length equals units. A loop with one `&` is units=1 (read as one launch on all
  four forms). Probes P5a-c.
- ccclose `fleetEndEnded` 2869: `u.text.includes(sid)` (substring; design note says "is a word of");
  2874: `en.ts >= e.ts - 2000`; 2879: `f.startsWith(`${l}-`)` (a label that is a hyphen-prefix of
  another label's file name ties). Probes P6a, P6b, P6d, P6e.
- ccclose blocker text 2984: `clip(u.text, 50)` prints each unshown unit's first 50 characters as
  written (assignments included). Leg 1 masks `name=value`; leg 3 does not. Probe to follow.

### Re-run 1 result — test_ccfleet* (ended 2026-12-20T12:57:59Z)

- `Ran 318 tests in 841.999s`, `FAILED (failures=1)`, EXIT=1. Load at start 11/14/17, at end 36/32/25. <!-- datescan:allow: load averages, not a date (orchestrator's form-only marker at the fold) -->
  (Brief-writer at b5455480: 193 tests, 8 failures, all FleetClose. HEAD has three test files:
  test_ccfleet.py, test_ccfleet_dp.py, test_ccfleet_status.py.)
- The one failure: `test_ccfleet.FleetClose.test_ccclose_is_run_in_order_niced_json_against_each_repos_checkout`,
  test_ccfleet.py line 4360: `AssertionError: 20 not greater than 20 : run under nice`.
  Cause, checked: this review session itself runs at niceness 10
  (`python3 -c 'import os; print(os.getpriority(os.PRIO_PROCESS, 0))'` → 10), so the brief's
  `nice -n 10` puts the suite at 20, the ceiling, and the stub ccclose cannot be niced further.
  The same test alone at the session's own niceness: `python3 -m unittest discover -s instruments -p
  'test_ccfleet.py' -k test_ccclose_is_run_in_order_niced` → `Ran 1 test … OK`.
  It is a `FleetClose` test (`ccfleet close`, 4c087911), outside this delta. None of the delta's own
  tests failed (PacingFiles gate test, the three `210/730` RKLifecycle tests).
  Candidate note (outside the delta): the test fails whenever the suite is run at niceness 20, which
  is what the house's own "run suites under nice -n 10" rule produces inside a drain's sessions.

### Probe set 2 — ccfleet gate and result files (2026-12-20T12:58Z–13:01Z)

Scripts: scratch `probes/p_ccfleet.py` and `probes/p_ccfleet2.py`; both import the worktree's
`instruments/test_ccfleet.py` for its fixtures (temp repos, a stub claude, a stub queue; nothing
real is launched) and `cf` (the worktree's ccfleet). Commands: `cd <WORKTREE> &&
PROBE_WORKTREE=<WORKTREE> nice -n 10 python3 <scratch>/probes/p_ccfleet.py -k probe_` (14 probes, OK)
and the same for `p_ccfleet2.py` (3 probes, OK).

Gate, in process (`cf.Pacing` on a scratch kit_dir):
- G1 values the file accepts: `{"max_load": Infinity}` and `{"max_load": 1e999}` → max_load `inf`
  (and `gate_ok` then says go at load 500 with the other three keys at 0); `{"max_load": 240}` → 240;
  all-loose `{"max_load": 1000000, "min_mem_pct": 0, "min_disk_gb": 0, "min_cpu_speed_pct": 0}` → taken;
  a repeated key `{"max_load": 5, "max_load": 500}` → 500; `1e308` and `-0.0` taken. Each change logged.
- G2 a config gate holding one extra key (`_note`, the example config's own comment style at top
  level): the file the driver writes holds it; every read is refused "unknown key _note"; an edit of
  max_load 24 → 8 in that file is not applied (gate stays 24). Reproduced.
- G3 a loose file left behind (`{"max_load": 999999}`) is overwritten with the config's gate when a
  new driver starts (non-finding: a dead driver's loosening is never inherited). A live tightening
  (24 → 4) is in force until the driver ends; the file is removed; the next driver starts at 24.
  (The probe's last line, "does the next driver's log say…", was a badly built check and is not
  relied on; `Pacing.__init__`, ccfleet 2808-2822, writes no log line about an earlier file.)
- G4 bad texts a, b, a, b → 4 log lines (once per CHANGE of bad text); a missing file read twice → 1.
Gate, by CLI on the suite's fixtures (a real `drive` with the stub claude; a dry drain):
- G5 a drive held at max_load 0; a second driver on the same kit_dir (`drain --dry-run`) → rc 1
  "another driver on this kit_dir", the gate file byte-identical and still there (A5 confirmed).
  `ccfleet gate` → "hold", rc 1. Then the live file raised to max_load 10**6 → "start alpha-one"
  logged with "gate {…0…} -> {…1000000…} (from …/kit/gate)"; `ccfleet gate` STILL → "hold", rc 1,
  naming the config's gate (max_load 0). Drive rc 0, gate file gone at its end.
- G6 two jobs, stagger 3 s: after the first start the file is set to `{"max_load": 0}` → second job
  not started (4.5 s); a broken edit → not started; file deleted → not started ("cannot be read …
  keeping"); `{"max_load": 1000000}` → started. Log shows each step once. Claims confirmed.
- G7 `drain --dry-run --max 1` on a scratch kit: "drain up … (live: <kit>/gate)" logged, gate file
  gone at the end (its rc 1 "queue error" is the stub queue's, not the gate's).
Result files:
- R1 `brief_note('docs/reviews/a---b.md')` = `docs/reviews/a- --b.md` (still holds `--`);
  `brief_note('x --->')` = `x - -->` (holds `-->`); the note of a note differs for both. A pass's
  line 2 `<!-- brief: docs/reviews/a- --b.md -->` becomes `<!-- brief: docs/reviews/a- - -b.md -->`
  after a resume, and `set_aside_other_brief(path, 'docs/reviews/a---b.md')` then moves the file
  aside as another brief. Reproduced in process.
- R2 slugs from hostile or odd earlier briefs (`../../etc/passwd.md`, `docs/..md`, `docs/~.md`, a
  200-character name, a dot-file, none, spaces, non-ASCII): every destination is inside the same
  folder; names `~passwd`, `~md`, `~earlier`, 60-character cut, `~hidden`, `~earlier-2`, `~c-d`,
  `~earlier-3`. No traversal. Non-finding.
- R3 a result written with no brief whose text begins `<!-- brief: docs/forged.md -->`:
  `result_brief` reads `docs/forged.md` (line 2 is then the session's own text). Risk only.
- R4 pass A (`docs/brief.md`) ends FAILED → `beta-010.md` [FAILED, brief docs/brief.md]. Pass B
  (`docs/the brief.md`) starts; its launcher is killed (no END line, no result file); the stub session
  is ended as the refusal says. `resume beta <B's worktree> <B's session> --item 010` (stub result
  BLOCKED) → rc 0; `beta-010.md` now: line 1 `result=BLOCKED`, line 2 `<!-- brief: docs/brief.md -->`
  (pass A's brief), and pass A's FAILED head sits under "an earlier end of this label, superseded".
  No file names pass B's brief. Reproduced.
- R5 A FAILED, then B DONE (A moved to `beta-010~brief.md`); a resume in A's worktree (BLOCKED) →
  `beta-010.md`: line 1 BLOCKED, line 2 `docs/the brief.md` (B's), B's DONE head under "superseded";
  `beta-010~brief.md` unchanged (FAILED). Reproduced.
- R6 the same with a fold (`run beta --in <A's worktree> --item 010 --prompt fold.md`): same outcome.
- R7 an earlier day's `beta-010.md` (other brief) and a pass today: today's folder gets its own
  `beta-010.md`, the old day's file is untouched, nothing is set aside. As the manual says ("per UTC
  day"). Non-finding; note that `pass_result_path` picks the newest DAY's file for a resume or fold.

### Re-run 3 and 4 — mandoc (2026-12-20T13:0xZ)

- `mandoc -T lint -W style instruments/man/ccfleet.1; echo $?` → no output, 0.
- `mandoc -T lint -W style instruments/man/ccclose.1; echo $?` → no output, 0. (2026-12-20T13:01:31Z)

### Re-run 2 started (2026-12-20T13:01Z)

- `nice -n 10 node --test instruments/ccclose.test.js` from the worktree root, background runner (same
  harness limit as re-run 1), output to a scratch file. Started only after re-run 1 had ended.

### Live proof 2 — `ccclose --json` on the review session, read-only (2026-12-20T13:02:10Z)

Session checked: the session this reviewer runs inside (`$CLAUDE_CODE_SESSION_ID`, first 8
`9c4a0a54`: the reviewer is a subagent of the orchestrator's session, so that id is the only one it
has). Run from the worktree as `node instruments/ccclose --json --session <id> --root <WORKTREE>` with
two of the tool's own seams set so nothing is written and no network is read: `CCCLOSE_ATELIER`
pointed at a folder with no `tools/pins.py` (the pin check is the tool's one write, a fetch) and
`CCCLOSE_GH` at a path that does not exist. Only check 15 was read, through a script that prints
counts and pids; the JSON was deleted after.
- Form 1, plain: exit 1 · check 15 status=fail psRead=true · counts processes 2, background 1,
  launches 0, harness 0, scheduled 0, ended 1, excluded 2 · the two live processes are `node`, 69 s
  old: this reviewer's own re-run 2 (the suite and its child); background 1 is the same suite, read
  from the reviewer's subagent log; ended 1 is re-run 1. Correct: the session had work running.
- Form 2, `ccclose … | node counts.js`: same counts, excluded 3 (the reader is excluded).
- Form 3, `( command -v no-such-tool-zzz && no-such-tool-zzz || ccclose … ) | node counts.js` (the
  210/800 shape): same counts as form 2, excluded 3, processes 2: the pipe reader is NOT listed as
  launched work. Claim confirmed live.
- The brief's `sleep 600 & sleep 600 &` proof as written: NOT RUN in that form. Grounds: leg 3 reads
  launch forms only from the checked session's own Bash calls, and "only the background leg is read
  from a subagent's log" (design note, check 15 leg 2); this reviewer is a subagent, so its `&`
  launches cannot appear in leg 3 of any session. Run instead as live proof 3.

### Live proof 3 — two real sleeps, real reads, judged per unit (2026-12-20T13:03Z)

`sleep 611 > /dev/null 2>&1 &` and `sleep 612 > /dev/null 2>&1 &` started by this reviewer. Scratch
`probes/p_live3.js` runs the real `pgrep -f 'sleep 611'` and `pgrep -f 'sleep 612'` itself, writes a
transcript holding the launch (`sleep 611 > /dev/null 2>&1 & sleep 612 > /dev/null 2>&1 &`) and those
reads with their real exit codes, and judges it with the real process table.
- Both alive: reads exit 0 / exit 0 → ❌ "not shown finished: unit 1 of 2 …, unit 2 of 2 …".
- First killed: exit 1 / exit 0 → ❌ "not shown finished: unit 2 of 2 "sleep 612 > /dev/null 2>&1"".
- Both killed: exit 1 / exit 1 → ✅ "2 things let go of, each shown finished (unit 1: gone, by command
  line …; unit 2: gone, by command line …)". `ps -p` of both after: 0 lines. Nothing left running.
  (An earlier attempt, `p_live2.js`, broke on this reviewer's own JSON quoting for the two moments
  with a pid in the output; its two other moments gave the same results as above. Its sleeps were
  stopped too.)
The honest per-unit path holds live.

### Probe set 3 — what blocker lines print; the shell walk on fixture tables (2026-12-20T13:04Z)

Script: scratch `probes/p_ccclose2.js`. Values below are made up in the probe.
- S1 a two-unit `nohup … & nohup … &` launch in which each unit begins with a `NAME=value` assignment
  (two made-up token-shaped values) and the second redirects to a path under a home folder, nothing
  read after: the ❌ line holds BOTH values in full; its tail reads `not shown finished: unit 1 of 2
  "<NAME=value> nohup ./alpha-driver…", unit 2 of 2 "<NAME=value> nohup ./beta-driver.sh …"` with the
  values spelled out. The first value sits in the first 70 characters of the command, which the line
  printed before this delta too; the second is beyond them and is printed only because of the
  per-unit text (ccclose 2984, `clip(u.text, 50)`). A ✅ line prints each redirect target path (to 60
  characters), home folder included.
  Criterion: the design note's own rule for leg 1 ("The argv is never printed whole: a command line
  can hold a secret", `name=value` shown as `name=…`).
- W1 harness not identifiable (no CLAUDE_PID), harness a non-shell named by a version number: the
  walk stops below it; another tool call's shell under the harness (pid 8889) is still listed.
- W2 ccclose under `python3 ccfleet close` under the call's shell, with a `tee` beside it: only the
  detached 8888 is listed (the walk starts from a non-shell parent and climbs to the shell above).
- W3 a person's terminal: Terminal → `-zsh` → `bash` → ccclose, and a job carrying the checked
  session's id under that `-zsh`: not listed, excluded=1. W3b, ccclose straight under `-zsh`: the
  same (so the code before this delta already excluded it in that shape; the delta carries the same
  blind spot one shell further). Risk only: no harness sits between, so "this one tool call" is the
  whole terminal.

### Re-run 2 result — ccclose.test.js (ended 2026-12-20T13:13:17Z)

- `tests 215`, `pass 213`, `fail 2`, `duration_ms 734697`, EXIT=1. Load at start ~23, at end 60/41/31.
  (Brief-writer at b5455480: 174 tests, 0 failures, 476 s.)
- The two failures, by name: `CL19: a branch created in the window at an old tip is the session's`
  (ccclose.test.js:4071; "actual: 'pass', expected: 'fail'": "none created or with a tip in the
  window") and `CV4: a worktree under the home prints as ~/ in check 1 too, …` (ccclose.test.js:4163).
  Both were added by 502dadc1 (`git log -S'<test name>' --format='%h %ad %s'`, subjects only),
  outside this delta; neither is check 15 or check 5.
- Run alone, same niceness: `node --test --test-name-pattern='^CL19: …|^CV4: …'
  instruments/ccclose.test.js` → tests 2, pass 2, fail 0 (7 s). So they fail only in the long run:
  the file fixes `NOW` at module load and its fixture transcript ends at `NOW + 10 min`
  (ccclose.test.js lines 21, 99-110), and this run took 12 min 15 s, so work those late tests do
  "in the window" fell after it. Same class as the one dae742ac fixed for the leg 4 test.
- Every test of this delta passed in the loaded run: the check 15 tests (multi-launch, END line, leg
  1 subshell, leg 4 wakeup stop, and the leg 4 test dae742ac widened) and the retired-index test.

### Mutation runs — which tests pin the delta (started 2026-12-20T13:15Z)

A scratch clone of the worktree at the pinned HEAD (`git clone --no-checkout <WORKTREE> <scratch>/mut`,
`git checkout --detach 465223bc…`; nothing in it read but the two tools). Mutants applied by exact
string replacement, each asserted to match once:
- A1 (ccfleet, drain loop): `pace.gate()` → `cfg["gate"]`: the drain never re-reads the gate file.
- A2 (ccfleet, fold branch of run_one): `write_result(…, brief="")`: a fold drops the brief line.
- A4 (ccfleet, Pacing.__init__): the gate file is written only if none exists: a file left by a
  killed driver is inherited.
- B1 (ccclose, fleetEndEnded): the 8-character floor on a session id removed.
- B2 (ccclose, noteLaunchResult): `!b.is_error` removed from the answer-based wakeup stop.
- B3 (ccclose, shell walk): `harness.has(parent.pid)` removed from the stop condition.
- B4 (ccclose, launchForms and judgeLaunched): the cut is trusted whatever its length (the
  "count agrees with the cut" guard removed in both places).
(A first form of A1 was wrong: it assigned `cfg["gate"]` after `pace.gate()` had already refreshed
it, a no-op. Corrected before any run.)
Both whole suites run against the clone, ccclose's then ccfleet's, one after the other, niced.

### Security catalogue read (2026-12-20T13:16Z)

OWASP ASVS 4.0.3, chapters V5 (Validation, Sanitization and Encoding) and V12 (Files and Resources),
fetched from the OWASP/ASVS repository on GitHub (two public raw files, no project detail sent) and
listed requirement by requirement. Items that bear on this delta and what was found by hand:
- 5.1.3 allow-list validation: gate keys are allow-listed and values typed (ccfleet 2889-2896). OK.
- 5.1.4 schema incl. range: no upper bound or finiteness check: `Infinity`, `1e999` taken (G1); the
  config's own gate is not validated at load (G2). Candidate, minor.
- 5.2.2 allowed characters and length: `brief_note` (R1: a run of three or more hyphens defeats it);
  the slug is cut to a safe set and 60 characters (R2, OK); the gate file is read whole each loop with
  no size cap (same-user writer only; note). ccclose caps what it keeps (400000, 4000, 3000, 2000).
- 5.2.4 / 5.5.3 no eval, safe parsers: `json.loads`, `JSON.parse` only. OK.
- 5.3.1 output encoding for the context: the gate's "unknown key" log line writes key names raw into
  driver.log, which `status` parses by line (same trust domain as the file's writer; note). ccclose
  prints unit text raw into its report (S1). Candidate, minor.
- 5.3.8 OS command injection: the delta builds no command from read text (`os.replace` on a
  sanitised name; ccclose runs only `ps` with fixed arguments). OK.
- Regular expressions from text (the brief's named vector): ccclose builds two, from a numeric pid
  (2783) and from `escapeRe(sid)` (2254); labels and session ids are compared with string
  operations, never compiled. OK.
- 12.3.1 / 12.3.2 file names from untrusted text: the `~<brief>` name (R2: no traversal, stays in the
  folder); `pass_result_path` uses `glob.escape` on a label already passed through `safe`. OK.
- 12.1.1 size, 12.4.1 permissions: gate and max files are created 0644 under the process umask 022
  (probe: `Pacing` on a scratch kit, `os.stat`); another user cannot write them, any process of the
  same user can. Design-altitude point, not a code defect.
`/security-review`: NOT RUN, discharged with grounds: it reads the session's pending diff; this
reviewer is a subagent in a worktree whose only pending change will be the brief itself (never to
be scanned), cannot move the session into a scratch clone, and the delta is landed commits. The
code-altitude read was done by hand against the two chapters above.

### Census — real ScheduleWakeup calls (2026-12-20T13:18Z)

Scratch `probes/census.js`, fed the main-session logs under the user's projects folder changed in
the last 40 days that hold the string `"ScheduleWakeup"` (`find … -maxdepth 2 -name '*.jsonl' -mtime
-40 -print0 | xargs -0 grep -l --null … | node census.js`). It prints counts and shape classes only.
Result: 910 files held the string; 8 held calls; 103 calls, 103 results, 0 without a result.
Inputs: `stop: true` on 4; a `delaySeconds` on 99. Answers: 3 match "cancelled N pending wakeup"
(all 3 on `stop: true` calls); 1 `stop: true` call answered with a stop word and no count; 99
scheduling answers, NONE matching the cancelled-N shape. So the stop form is real, both of the
delta's ways of seeing it occur, and no scheduling call was seen to carry a cancellation answer
(P9b stays a constructed case). Assumption D1 confirmed on this sample.
DISCLOSURE: the first attempt at this command used BSD grep's `-Z`, which did not NUL-separate, and
node's error printed a long list of transcript FILE PATHS into this reviewer's tool output. Those
paths carry other repos' and worktrees' names. No transcript content was printed; none of the names
is repeated here or in the verdict; nothing in them was an account of this delta.

### Probe set 4 — printed pids against units; the gate file's mode (2026-12-20T13:20Z)

- C7a `python3 first-driver.sh & echo $!; python3 second-driver.sh & wc -l < notes.txt` with output
  `31337` and `4242` (a line count), table read and holding the second job alive as pid 5151 with no
  session env → status pass, "pid 31337, 4242 is gone". Two numbers satisfied "as many pids as
  units". (The bare-number rule is older than this delta; before it one pid cleared all units.)
- C7b one pid for two units → ❌ "1 printed pid(s) cover fewer than 2; not shown finished: unit 1 of
  2 …, unit 2 of 2 …". The claim holds for the count.

### Mutation run 1 result — ccclose.test.js against mutants B1–B4 (ended 2026-12-20T13:25:11Z)

- `tests 215`, `pass 213`, `fail 2`, 675 s, EXIT=1. The two failures are CL19 and CV4 again, the same
  two load failures as the unmutated re-run, and nothing else. So NO test in ccclose.test.js fails
  when: the 8-character floor on a session id is gone (B1); an errored wakeup answer that mentions a
  cancellation counts as a stop (B2); the shell walk stops only at a non-shell and no longer at the
  harness's pid (B3); the cut is trusted whatever its length (B4, the guard the design note calls
  "fail-closed" for a loop or a nested `sh -c`).

### Re-run of a recorded claim — "each with a test that fails without its fix" (2026-12-20T13:27Z)

The cff1ec94 claim (as the brief extracts it): three defects, "each with a test that fails without
its fix". A second scratch clone checked out at cff1ec94 (`git checkout --detach cff1ec94`):
- `node --test --test-name-pattern='210/800|210/760|010/290' instruments/ccclose.test.js` with the
  tool and the tests both at cff1ec94 → tests 3, pass 3, fail 0.
- The same after `git checkout cff1ec94^ -- instruments/ccclose` (the tool as it stood before the
  three fixes, the tests unchanged) → tests 3, pass 0, fail 3.
The claim holds. Clone removed.

### Mutation run 2 result — test_ccfleet* against mutants A1, A2, A4 (ended 2026-12-20T13:38:39Z)

- `Ran 318 tests in 807.234s`, `FAILED (failures=1)`, EXIT=1: the one failure is the FleetClose
  niceness test again ("20 not greater than 20"), the same as unmutated, and nothing else. So NO
  test in the three ccfleet test files fails when: the drain never re-reads the gate file (A1); a
  fold drops the pass's brief line (A2); a driver keeps a gate file it finds at start (A4).
- Mutant A4 checked to be live in the clone: with `{"max_load": 999999}` pre-written, the clone's
  `Pacing` left the file as it was and `gate()` gave 999999. (The unmutated tool overwrites it: G3.)
  The clone held 3 MUTANT marks in ccfleet and 5 in ccclose (B4 is two edits). Clone removed.
- Candidate finding: tests that stay green on a broken delta (lens 3). Seven mutants, none seen.

### Findings as written in act 1, with the criterion that decides each (2026-12-20T13:45Z)

| id | severity | reproduced / risk | evidence (this log) | criterion |
|---|---|---|---|---|
| DG1 | MAJOR | reproduced, live | live proof 1; P2a-e | the 2026-11-22 ruling on check 15; V1; silent class |
| DG2 | MODERATE | reproduced, fixture | P3a-c, P6c, C7a | the design note's own "never clears another's"; V1 |
| DG3 | MODERATE | reproduced, fixture | forms rows, P5a-c, mutant B4 | the design note's "pids only … fail-closed"; V1; lens 3 |
| DG4 | MODERATE | reproduced, fixture | P6a, P6b, P6d, P6e | design note vs code ("a word of", "not before"); V1, V5 |
| DG5 | MODERATE | reproduced, CLI probe | R4, R5, R6 (second probe set) | the brief's acceptance line on verdict files; V1 |
| DG6 | minor | risk | ccfleet 2525-2535, 4373-4384; P6h | V1 |
| DG7 | minor | reproduced, in process | R1 (R3 a risk) | the docstring; ASVS 5.2.2 |
| DG8 | minor | reproduced | G1 | docstring/manual "a typo never loosens"; V1; ASVS 5.1.4 |
| DG9 | minor | reproduced | G2 | "edit a number and the next loop uses it" |
| DG10 | minor | reproduced | G5 | V5 |
| DG11 | minor | risk, by design | G3 | the brief's acceptance line on pacing |
| DG12 | minor | risk | file mode probe; run.md read whole; coldsweep | lens 4 design altitude; V3 |
| DG13 | minor | reproduced | changelog greps; `git show --stat --format=%h` | PROPAGATION.md 28-32, 410-412 |
| DG14 | minor | reproduced, by reading | ccfleet 2499, 4361, end_line 1911-1920 | the step's own words |
| DG15 | minor | reproduced, made-up values | S1 | the design note's leg 1 masking rule |
| DG16 | minor | reproduced, mutation | mutation runs 1 and 2 | lens 3 |
| DG17 | note | risk | P9b; census | – |
| DG18 | note | – | ccclose 2195, 2355; design note 351; W3, W3b | V4, V5 |
| DG19 | note, outside the delta | reproduced | re-runs 1 and 2 and the single-test re-runs | – |
| DG20 | note, older rules | reproduced, fixture | P5d, forms row 4, P6h | – |
| DG21 | note | by design | manual text; suite test | – |

Checked and NOT raised (non-findings), each with its check:
- A bad, unreadable, non-object, unknown-key, negative, boolean, string or NaN gate file is refused
  whole and the last good gate kept (suite test read; G6 live on a scratch drive).
- "Said once per bad text": once per change of text (G4). As claimed.
- A refused second driver touches no pacing file (G5). A dead driver's gate file is never inherited
  (G3). The gate file is removed when the driver ends (G5, G7).
- Gate defaults unchanged for the three original keys (ccfleet 1263-1264; the fourth key is c6ffe4bd's).
- The `~<brief>` slug cannot leave the folder; a counter is added when taken (R2; suite test).
- An earlier DAY's file is left alone by a fresh pass (R7), as the manual says.
- The honest per-unit path (live proof 3); a pattern in only one unit shows only that one (suite).
- Fewer printed pids than units keeps the launch blocked and says so (C7b).
- A drain launch cannot be cleared by END lines or by its own prose output (P6f, P6g).
- A stop with no result, an errored stop, a stop before any schedule, `stop: "true"` (P9a, c, d, f).
- The wakeup stop's real shapes exist and no scheduling answer carries a cancellation (census).
- The pipe reader after a subshell fallback is not launched work (live form 3); the walk stops at
  the harness (W1) and climbs from a non-shell parent to the call's shell (W2).
- The retired-index grace is gone everywhere it was stated (grep); check 5 fails an index-only window.
- "Each with a test that fails without its fix": true (claim re-run at cff1ec94).
- The fcc22db4 changelog entry: each of its four bullets matches the code and the probes.
- No regular expression compiled from a label, pattern or session id; no command built from read
  text; no path traversal (ASVS read).
- mandoc lint clean on both pages.

### Act 1 saved (2026-12-20T13:4xZ)

- Verdict appended to the brief below a `---` divider; Status line updated. Brief's own tail and
  every line above the divider otherwise untouched (`git diff -U0` shows the Status hunk and one
  appended hunk). Widths: the reviewer's lines are within 100 columns but for one unbreakable
  board-file path inside the quoted spawn prompt.
- Read-only scanner pre-check of the brief file, each run as `python3 tools/<x>.py <file>`:
  secretscan clean (1 advisory: the 40-character HEAD sha), leakscan clean, conflictscan clean,
  linkscan clean, reviewscan clean, datescan clean, spellscan (file excused by its ignore list),
  attribscan clean, pathscan 2 warn-only findings on line 308, both in the brief-writer's own text.
- Scratch: test outputs and the mutant clone removed; probe scripts and the six body-free diffs kept
  for act 2. No process of the reviewer's left running.
- Held sibling: not opened, not looked for.

## Act 2 (2026-12-20T13:42:53Z on)

- Release message received from the orchestrator (quoted in the verdict's provenance, with the held
  file's path as `<HELD_COPY>`). Before opening anything: `git status --short` clean; `git log
  --oneline -3` → 494278df "reviews: 160/1980 act 1, …" at HEAD; `git merge-base --is-ancestor
  494278df HEAD` true. Act 1 is committed, unrevised. HEAD has moved past the act-1 pin (465223bc):
  it now holds, among others, 4d9b2df9 on ccclose (subject only read).
- Held sibling opened now, for the first time: 60 lines.
- Read in act 2, in this order: the held sibling whole (9 questions, 5 facts); the queue pointer
  `160/1980` whole; the four intent records `210/730`, `740`, `760`, `800` whole; the message bodies
  of the six delta commits, of 76edb601 (the sibling's F4), and of the claim (465223bc) and act-1
  (494278df) commits, by `git log -1 --format=%B` with trailer addresses masked; the brief-writer's
  session record whole; the authoring run's session record by its matching lines; intent record
  `210/550` lines 1-32 and `210/540` by matching lines; the header and matching lines of the brief
  for the queued pass `160/1710` (no verdict in it).
- Searches over the now-open records (`grep -rn` over docs/reviews, docs/sessions, docs/roadmap,
  docs/ROADMAP-DONE.md, this brief excluded):
  - the pgrep proof form (`pgrep -f|pgrepGone|gone, by command line`): 4 briefs/verdicts, 4 board
    items, 2 session files. None holds a finding or ruling on a pattern that cannot match an argv.
    `210/550` lines 21-22 offer, as a fix, "a later command whose result shows the process is gone,
    such as a `pgrep -f '<launch command>'` that returned nothing".
  - `05802db4`: named in this brief and in the brief for `160/1710` only; that brief holds no
    `## Verdict` (count 0): the pass on the commit that introduced form (b) has not run.
  - a numbered *Close* step: 13 matching lines; every "step 6" among them means the new ccclose step
    (`210/740`, the `160/1980` and `160/2000` pointers, two session files, one brief); the older
    ones cite steps 1, 3 and 4, which did not move. No record was found citing the old step 6.
  - `RK6` decision lines; a word on who may edit `<kit_dir>/max`; check 15's printed command text:
    nothing that decides or pre-empts a DG finding.
- The claim line on the pointer and the claim commit's body both disclose the off-tier orchestrator
  (Opus 5.5, forms no finding) and the drain session. The act-1 open check on V7 is closed.
- The pointer carries the authors' bar answers, questions and test evidence itself; the intent
  records `210/730` and `210/740` hold no `Commitment:` / `Worst failure:` / `Why the floor misses
  it:` lines for these builds (730's own such lines are for gaps 1 and 4, a later build). REVIEW.md
  rule 4 and § *Whether work earns a review at all* put the answers in the intent record and keep
  the pointer refs-only. Candidate note, formed at reconcile: DG22.

### Act 2 probe — the pointer's Q1 shapes (2026-12-20T13:44Z)

Scratch `probes/p_q1.js`, same method as probe set 1 (no process table).
- A heredoc feeding unit 1 whose body names unit 2's file; a quoted argument of unit 1 holding `&` and
  a redirect to unit 2's file; double quotes holding single quotes with `&`: each cut into 2 units
  with the right words and targets; with only unit 2's file read, ❌ (unit 1 not shown).
- One subshell holding two launches plus one outside: 3 units, right targets; reading two of three
  files → ❌.
- A two-command group backgrounded as one (`( a > f ; b > g ) & c &`): 2 units; the group's unit is
  the text after the last `;` (`b > g )`) with target g only. Reading a's file does not clear it.
- A pipeline backgrounded: one unit holding both commands.
No misassignment on the shapes the pointer names. The misassignments found in act 1 are on other
shapes: loops (DG3), identical units and shared targets (DG2).

### Act 2 re-run — the authors' other evidence lines (2026-12-20T13:45Z, at HEAD 494278df)

- `nice -n 10 python3 -m unittest tools/test_subject_skills.py` → `Ran 58 tests`, `FAILED
  (failures=1)`: `TheReviewTextsStayInStep.test_work_run_step_one_handles_a_symbolic_link`, which
  looks for a sentence in the work-run skill's text. Not this delta (it reads `skills/work/`, not
  `skills/review/run.md`). The authors recorded 45 tests.
- `nice -n 10 python3 -m unittest tools/test_templates.py` → `Ran 74 tests`, OK (authors: 58).
- `python3 tools/blockscan.py` → clean, rc 0 (62 advisory unmapped headings).
- Counts against the pointer's: authors 180 (`test_ccfleet` + `_dp`) and 172, then 174, for ccclose;
  the brief-writer 193 and 174 at b5455480; here 318 and 215 at the act-1 pin. The growth is the 46
  later commits. Nothing in the authors' counts disagrees with what was re-run.

### Reconcile written (2026-12-20T13:48:15Z)

- Per question: Q1 no misassignment on the named shapes (act-2 probe), yes on loops and identical or
  shared units (DG3, DG2); Q2 → DG4; Q3 → DG5 (R5 is the asked case; R4 and R6 go beyond it; the
  authors left it unguarded knowingly, and the reader-facing text does not say so); Q4 worth it, with
  C7a the residual; Q5 → DG14; Q6 → DG18 (W1, W3, W3b); Q7 → DG17 and the census; Q8 → DG8, DG12, and
  the deleted-key point seen and not raised; Q9 → DG4.
- Per fact: F1 the named worst failures match DG5 and DG2–DG4, not DG1's cause; F2 counts compared,
  three more lines re-run (one failure outside the delta, named); F3 does not block DG5's counsel
  (a resume carries a session id); F4 the test passed in both whole runs of its suite; F5 agreed.
- Formed at reconcile: DG22, note (the pointer carried the bar answers, questions and test
  evidence; rule 4 and the bar put them in the intent record). Criterion: REVIEW.md rule 4 and
  § *Whether work earns a review at all*. Evidence: the pointer and the two intent records, read
  whole.
- No severity or label changed; nothing withdrawn. Overall: Not ready to use (FAIL), 1 MAJOR ·
  4 MODERATE · 11 minor · 6 notes.
- Routing facts found: `05802db4` (DG1's origin) is in the delta of the queued, unrun pass
  `160/1710`; `210/550` itself proposes `pgrep -f '<launch command>'`; no earlier ruling on any DG
  finding was found by the searches listed.
- Written: `### Reconcile` appended beneath the verdict; Status line updated. `git diff -U0` shows
  two hunks only: the Status lines and one append after act 1's last line. Act-1 text unrevised.
  The sibling's text is not copied into the brief (short phrases of the pointer's and the commit
  bodies' own words are quoted where a note answers them).
- Scanner pre-check after the append: secretscan, leakscan, conflictscan, linkscan, reviewscan,
  datescan, attribscan clean; pathscan the same 2 warn-only lines in the brief-writer's text.
- Scratch at the end: the probe scripts only (no captures, no outputs, no clone); the diff dumps
  and drafts removed. A file in the same scratchpad that is the orchestrator's was not touched or
  read. No process of the reviewer's is running. Nothing committed by the reviewer.
- NOT DONE at act 2: reading every prior verdict whole (312 review files, 55 naming these tools);
  they were searched on each finding's terms instead.
