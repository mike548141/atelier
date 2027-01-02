# Cold pass — `ccarchive`: the re-check of its fixed MAJOR, a rollback placed behind the local record, and the repairs beside it (`160/1240`)

**Board:** `docs/roadmap/160-doctrine-review-owed/1240-rule-4-cold-pass-queued-board-check-bar-membership-review-cadence.md`
**Status:** QUEUED, 2027-01-02 UTC — briefed, not started; waiting on the principal's approval of
the review tier. No pass, no review-tier model and no cold read has been started.

Briefed 2027-01-02 UTC by a headless Opus 5.6 brief-writer (transcript `7418f396`, messaging name
`atelier-8a`), started by a fleet health sweep, writing this brief only. It runs only in a drain
the principal orders.

Started by: c569bb71-4321-4a72-949f-63b12b8cb34e

**Pass type:** a re-check of fixes, code and text, cold, per `docs/method/REVIEW.md` rule 4 and
§ *When a finding is fixed before use, and when fixes earn a re-check*. The earlier pass covered
fleet gates and doctrine text, which are doctrine by function (rule 3), so every finding is the
principal's to decide.
**The question:** were the named findings really fixed, did a fix break or hide something, and what
did the changed code and text add that no pass has seen? A fresh sweep of the whole tool for minor
points is not the point of this pass.
**Tier:** Fable, the newest version there is, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Effort:** `high`, named before the reviewer is spawned and read back from the reviewer's own
transcript before its verdict is accepted (§ *The reviewer's effort*).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Finding prefix:** `RJ` (`RJ1`, `RJ2`, …; no use in the repo when this brief was written). Confirm
it is still free and say so in the verdict. The earlier pass used `CB`; keep those ids for its own
findings.
**Extent:** one reader, one undivided read: five fix commits. The weight is in the archive tool's
rollback check, its new clear and their tests; the rest is the fleet pin report and short passages
of doctrine.

## The reviewer's effort

A verdict whose effort was not read back is not accepted.

1. **Before the spawn**, the orchestrator sets the effort to `high` for the reviewer itself. A
   subagent on another model does not reliably take its parent session's setting. Say in the claim
   how it was set.
2. **After act 1 is saved, and again before the fold**, the orchestrator reads the effort each
   step recorded in the reviewer's own transcript
   (`<Claude config dir>/projects/<folder>/<session>/subagents/agent-<id>.jsonl`, or the session's
   own `.jsonl` where the reviewer is a session). This prints no message text:

   ```
   python3 - "<the reviewer's transcript>" <<'PY'
   import collections, json, sys
   c = collections.Counter()
   for line in open(sys.argv[1], encoding="utf-8"):
       r = json.loads(line)
       if r.get("type") == "assistant":
           c[((r.get("message") or {}).get("model"), r.get("effort"))] += 1
   print(dict(c))
   PY
   ```

   Every row must name the review-tier model and `high`. The output goes into the verdict's
   provenance as it stands.
3. **Any row at another effort, or with none recorded:** the verdict is not accepted. Stop, leave
   the records as they are, and put it to the principal on the item. Never relabel it.

## Spawn provenance

- **Authors of the fixes:** queue run `b961d970` and its workers (2026-12-20 UTC); queue run
  `79165f65` and its workers (2026-12-27 UTC).
- **Authors of what was fixed:** queue run `722ac2e2` and the workers it dispatched (2026-11-09
  UTC).
- **Who wrote this brief:** brief-writer `7418f396` (Opus 5.6). It wrote no part of the subject.
  **Off-tier for review, disclosed: it forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** every session named above and everything it
  started or instructed; everyone the item names, which adds the earlier brief-writer `a2c067e3`,
  the session that started it (`58027096`), the drain `3df9970b`, the orchestrator it started
  (`419b4473`) and the earlier pass's reviewer; any other session that wrote or instructed a commit
  on the subject's paths; `7418f396`; and `c569bb71-4321-4a72-949f-63b12b8cb34e`, which started it,
  with every brief-writer that sweep started. Whoever takes the pass checks its own id against this
  rule and says so in the claim.
- **Who reviews:** one fresh Fable session or subagent started for this pass alone, by a session
  that passes rule 4's criterion, and that has not reviewed this tool's rollback check before. An
  off-tier orchestrator may hold the context partition and commit the records only if it forms no
  finding, writes no severity, and is disclosed in the claim, the pointer and the verdict, with its
  spawn prompt, barred-set choice and release message in the verdict's provenance (path
  placeholders in this public repo).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch prompt:
  the item and its repair notes quoted, the method, the landing steps, where the held sibling goes,
  and a note from the orchestrator (that this is a re-check and what that scopes; that the other
  repairs on the item are in scope; that the encryption pass is outside; that no probe touches the
  real archive except to read; who is barred; that the effort is named), with rules on how the brief
  addresses the reviewer. No author session contacted it.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account and verdict material met before
  writing): the item in full, its review-bar note included; **the earlier pass's brief, verdict,
  reconcile, folded sibling and probe log**; the message bodies of all five fix commits; the
  `CHANGELOG.md` entries on these repairs; the items `160/670` and `160/2240` in full; the queued
  brief on `160/1410` and its held sibling, read for form. It read the diffs of the fix commits and
  ran probes of its own in throwaway archives. Its harness also loaded user-level instruction files
  holding private context this brief does not carry. The claims and assumptions below were written
  after that reading and may overlap it; weigh them as possibly framed. What its probes returned,
  and every question it formed, is in the held sibling.

## The subject, pinned

**Pinned at `f5503e43`** (`main`, 2027-01-02). Confirm your tree holds it and that the subject has
not moved since:

```
git merge-base --is-ancestor f5503e43 HEAD; echo "exit=$?"
git log --oneline f5503e43..HEAD -- instruments/ccarchive instruments/ccarchive.test.js \
  instruments/man/ccarchive.1 instruments/README.md instruments/ccstore.js tools/pins.py \
  tools/test_pins.py tools/report.py tools/test_report.py tools/floor.py tools/README.md \
  docs/method/PROPAGATION.md docs/method/GUARDS.md docs/method/CONCURRENCY.md \
  docs/method/GLOSSARY.md
```

The second line printed nothing when this brief was written. If it prints commits, whoever takes
the pass moves the pin to its own starting `HEAD` in its claim and lists them there, so that one
fixed commit is judged and the verdict names it.

**The fix commits**, in order:

| Commit | What it repaired here | Read it with |
|---|---|---|
| `deaa348a` | `CB1`, the MAJOR | `--path instruments/ccarchive --path instruments/ccarchive.test.js --path instruments/man/ccarchive.1` |
| `a4a8bf0c` | a line of that man page the CI lint refused | `--path instruments/man/ccarchive.1` |
| `b1caf891` | `CB8`, `CB9`, `CB10`, `CB12`, `CB14` (its `pins` half), `CB17` to `CB23` | `--path tools --path docs/method` |
| `ab03c99b` | `CB2`, `CB4`, `CB14` (its `ccarchive` half), `CB15`, `CB25` | `--path instruments` |
| `de165f6c` | one README sentence about the clears | `--path instruments/README.md` |

The command is `python3 tools/coldsweep.py --root . --commit <sha>` and then the paths. It prints
the subject, stat and diff. Plain `git show <commit>`, and `git log` with bodies, are barred until
act 2: they print the author's account before the diff (rule 1). One later commit, `265198b1`,
touched `instruments/ccarchive` after the fixes, in its Linux schedule only. **Judge the code and
text as they stand at the pin**, whichever commit wrote them.

**The subject:**

| What | Where |
|---|---|
| The local record of the last save | `instruments/ccarchive`: `namedDestId`, `lastSavedPath`, `lastSavedPaths`, `readLastSavedAt`, `readLastSaved`, `writeLastSaved`, `clearLastSaved` |
| The verdict on an index, and who asks for it | `judgeRollback`, `indexState`, `chainFor`, `authenticateManifest`; the callers in `verifyArchive` and `auditLiveStore` |
| The new clear, and the old one | `acceptRollback`, `rekeyManifest`, the argument checks for `--accept-rollback`, `untrustedIndexError`, `signatureLine` |
| The list of clears, and the line on a new record | `clearedMac`, `clearsIn`, `tellNewRecord`, and what `--verify` prints of them |
| What the tool says it does | its `--help` and header comment; `instruments/man/ccarchive.1`, above all SIGNING (*Rollback*), FILES and the clears under OPTIONS; `instruments/README.md` on signing |
| The fleet pin report | `tools/pins.py`: `copy_fills`, `_fills_line`, `GITHUB_REMOTE_RX`, the `unpinned` list in `discover` and `cmd_report`, the help text; `tools/README.md` on `pins` |
| The doctrine and text repairs | the lines `b1caf891` changed in `PROPAGATION.md`, `GUARDS.md`, `CONCURRENCY.md`, `GLOSSARY.md`, `tools/README.md` and the comment in `tools/floor.py`; `safe_text` in `tools/report.py` |
| The tests | the tests the fix commits added or changed in `instruments/ccarchive.test.js`, `tools/test_pins.py`, `tools/test_report.py` and `tools/test_floor.py` |

## The acceptance test

Judge the fixes against these, and judge separately whether each was the right fix:

- **Somebody who can write to the archive volume, and not to this machine, cannot put an older
  index in place and have any mode call it current.** That is the adversary the man page names.
- **Every mode gives one answer about the same archive**, and no exit 0 says more than was checked.
- **A clear does what its operator was told**: that one archive, that one state, the key untouched,
  every other archive's check still working, and a trace left behind.
- **An honest operator is not stopped** by an ordinary save, a moved folder or a second spelling,
  or is told in plain words what happened and what to do.
- **The pin report and the repaired doctrine are true as written**, and say what they did not check.

The principal's answer that commissioned the check, 2026-11-09, was to an option a session offered:
*"Add a local rollback check"*. The design, the two ids, the new option and the repairs are the
runs' own, not his words.

## Why it earns a re-check

- **What rests on it:** the archive holds sessions already pruned from the machine. Its index is the
  only claim that none of them was removed.
- **Worst failure:** an older copy is accepted as current, and the sessions saved since are gone
  with nothing to say so.
- **Why nothing else would show it:** both checks exit 0 on it, and a missing session is missed only
  by someone who remembers it.

## The claims the fixes make

Extracted from the code, tests and pages, not evaluated. They are the authors' claims to test, not
settled scope. Name your own load-bearing assumptions first (lens 1).

**The record (`CB1`)**
- The record is kept under two ids: the destination as the operator named it, and the path it
  resolves to. The volume cannot move the first.
- Every save writes both. The check reads both and believes the higher save number.
- A record written before the fix is still read, so nothing restarts.
- Renaming the archive folder and leaving a link at the old name does not lose the record, and two
  spellings of one archive share it.
- Pointing the named destination at a different archive can read as a rollback until it is cleared.

**One question for every mode (`CB2`)**
- `--verify` and `--audit` ask what a run asks, so a signature with no index beside it fails both.

**The clear (`CB4`, `CB25`)**
- `--accept-rollback` clears a rollback and nothing else, refuses every other state, and goes with
  no other option but `--dest` and `--json`.
- It keeps the key, so another archive under the same key still reports its own rollback.
- It saves the index again past both save numbers, so the accepted copy cannot itself be put back.
- Each clear by hand is kept in the local record, across saves and key rolls, with a MAC of its own.
  `--verify` prints it and does not fail for it.

**The line on a new record (`CB15`)**
- A run that finds no record it can read says so as it starts one. A new archive stays quiet.

**The pin report and the text**
- The report names each git repo it found with no pin, prints what a child put in each slot of its
  floor copy, and says when a `<SHA>` fill is not the pin. No state and no exit code moved.
- The GitHub address pattern is anchored at both ends, so a look-alike cannot borrow another repo's
  archived state.
- The mining pass says where it files an item and what a public board may carry; the other repairs
  make a page say what is true.

**Said to be left out on purpose:** an identity for the archive inside the signed bytes; refusing a
destination that resolves through a link; and `CB3`, which waits for a single re-signing.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** The volume cannot move what the record is filed under. Take every way a destination gets
  its name (`--dest`, the environment variable, the default, the schedule) and every way the name
  can differ between two commands, against every change a writer to the volume can make.
- **A2.** Two ids are always as good as one archive identity. Look for a state where both records
  are absent, stale, or about something else, and the answer is still green.
- **A3.** A record from before the fix, or one kept under one id only, protects as well as a new
  one. Find when the second copy comes to exist.
- **A4.** "A volume ahead of the record is not a rollback" is safe. Find what a writer to the volume
  can build from material that is already signed.
- **A5.** Every mode that reads, writes or converts an index gives the same answer in every state,
  the early refusals included.
- **A6.** The clear is whole. Stop it at each step, fail each write, run it twice, run it beside
  another run, and give it every state. Record what the volume, the record and the list hold after.
- **A7.** The clear can do no more harm than the key roll it replaces, for the operator who reaches
  for it after a sync fault or with the volume not mounted.
- **A8.** What the tool prints at each point leads an operator to the right next step, and the trace
  of a clear reaches the person who will later rely on a green check.
- **A9.** Nothing else kept beside the key depends on the archive's path in the way the record did.
- **A10.** The tests would notice. Break one thing at a time in a scratch copy and record which go
  red, for each fix.
- **A11.** Each page that describes the check, the clears or the record says the same thing as the
  code, and nothing still sends an operator with a rollback to the key roll.
- **A12.** The pin report's new lines are true, safe to print and complete, and the address pattern
  neither matches a stranger nor misses an ordinary GitHub address.

## Scope

The fixes, whole: the intent behind each, its decisions and assumptions, its code, its tests, its
text and its behaviour. The lenses organise it; they do not bound it. What a fix changed and nobody
has reviewed is in scope even where no finding asked for it. Whether leaving out the two parts of
the counsel named above leaves the MAJOR open is in scope. Anything not named a non-goal is in
scope, and a non-goal that fences off the risk is a finding.

**Non-goals:**

- **Encryption of the archive at rest** (`160/2240`), a pass of its own with two MAJORs not yet
  fixed. The two subjects touch in three places: the private note that an archive is encrypted is
  kept beside the key under the resolved path alone; the encryption modes load the index through
  `authenticateManifest`; and a clear decides which index, and so which recorded posture, is
  believed next. Report what one of these does to the rollback check or its clears. Leave the
  encryption itself.
- **`CB3`**, held for one re-signing. Whether the new clear makes it easier to use is in scope.
- **The repairs to `160/670`** that share commit `ab03c99b`: the lock's machine id, the schedule,
  the unpacking limit, the line escaper, the key-file checks and the early `--json` stops. That
  pass returned no MAJOR. They are in scope where they change a verdict, a clear or a line this
  subject rests on.
- **What the floor gates should bar, and when** (`CB5`, `CB7`, `CB11`, `CB13`, `CB16`, `CB24`,
  `CB26`), which are the principal's to decide.

A fault in any of these that reaches one of the fixes is a finding. A MAJOR met outside the delta is
still reported, marked as outside it.

## The four lenses

1. **Approach & assumptions.** Is filing one record under two names the right design, against an
   identity carried by the archive itself? Is a clear that keeps the key the right instrument for
   every kind of rollback the tool reports? Is telling, and not failing, right for an accepted
   index?
2. **Correctness & quality.** Drive the real command on throwaway archives; do not reason about it.
   Use a throwaway `HOME`, a key file named by `CCARCHIVE_KEYFILE`, and `--source` and `--dest` on
   every call.
3. **Completeness / harvest.** Every mode, every state, every page that describes them (V3). One
   home for each fact (V4); the pages agree with the code and each other (V5), and each
   cross-reference reaches the rule it names.
4. **Security & privacy**, mandatory. Act as the writer to the volume the man page names, with
   every file the volume has ever held. Then as a sync fault, and as an operator in a hurry. Then
   the other way: what the tools print about paths, repos and slot text. Check the likely vectors
   against open catalogues (OWASP Top 10 and ASVS; CWE-22, CWE-59, CWE-117, CWE-345, CWE-347,
   CWE-367, CWE-778), not from memory. `/security-review` reads a pending diff and this pass has
   none: aim it at the files by adding them to an empty scratch repo, or discharge it in one line
   with grounds. Never run it with this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## The fixes to confirm

This is **act 2 work**: a prior verdict may not be opened before act 1 is committed. In act 1, judge
the code and text as they stand, so that your own view of each fix exists first.

In act 2, open
`docs/reviews/2026-11-14-0052-floor-bars-copy-report-rollback-membership-cold.md`, find the
findings, and say of each whether it is **fixed as counselled, fixed another way, partly fixed or
not fixed**, with the evidence. Re-drive the finding's own probe (its log, § 12, has the recipes) on
the pin, and on the tree before the fix to show that the probe still tells them apart.

| Finding | Fixed in |
|---|---|
| `CB1`, the MAJOR | `deaa348a` |
| `CB2`, `CB4`, `CB15`, `CB25` | `ab03c99b` |
| `CB14` | `ab03c99b` and `b1caf891`, a half each |
| `CB8`, `CB9`, `CB10`, `CB12`, `CB17` to `CB23` | `b1caf891` |
| `CB3`, `CB5`, `CB6`, `CB7`, `CB11`, `CB13`, `CB16`, `CB24`, `CB26` | no repair recorded on the item; say where each stands, in one line |

**For `CB1`, also say** whether the archive's claim is now safe to rely on, whether the fix was
narrower than the finding, and what the fix put in its place that could fail silently. The other
repairs need their evidence and one line each.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2027-01-02 UTC at `f5503e43`, from the
worktree root, with Node v24.18.0, Python 3.14.6 and git 2.50.1 (Apple Git-155); its results are in
the held sibling. Read exit codes explicitly. Check `uptime` first.

```
nice -n 10 node --test instruments/ccarchive.test.js; echo "exit=$?"
nice -n 10 node --test instruments/ccarchive.encryption.test.js; echo "exit=$?"
nice -n 10 node --test --test-name-pattern='four folders' instruments/cctranscript.test.js; echo "exit=$?"
mandoc -T lint -W style instruments/man/ccarchive.1; echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_pins); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_report); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_floor.BarredAdvisoryTest); echo "exit=$?"
python3 tools/pins.py --head > "<scratchpad>/pins.txt" 2>&1; echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2027-01-02-1255-ccarchive-rollback-fixes-recheck-cold.md \
  --commit deaa348a --commit a4a8bf0c --commit b1caf891 --commit ab03c99b --commit de165f6c
```

In the encryption file, the test numbered 3 compares two tools' whole output and failed once in
four runs here; if it is red for you, run it again alone and record both. The `pins` line names
local repos, private ones among them: keep its output in your scratchpad and report counts only.
Use the dotted test names only from inside `tools/`, as above: `python3 -m unittest
tools.test_<name>` raises `ModuleNotFoundError` here.

**That the tests fail on the code before each fix** is a recorded proof. Re-drive it:

```
mkdir -p "<scratchpad>/b1" "<scratchpad>/b2" "<scratchpad>/b3"
git archive deaa348a^ instruments | tar -x -C "<scratchpad>/b1"
git archive ab03c99b^ instruments | tar -x -C "<scratchpad>/b2"
git archive b1caf891^ tools docs/method | tar -x -C "<scratchpad>/b3"
cp instruments/ccarchive.test.js "<scratchpad>/b1/instruments/now.test.js"
cp instruments/ccarchive.test.js "<scratchpad>/b2/instruments/now.test.js"
cp tools/test_pins.py "<scratchpad>/b3/tools/test_now.py"
(cd "<scratchpad>/b1/instruments" && nice -n 10 node --test --test-name-pattern='CB|HD1' now.test.js); echo "exit=$?"
(cd "<scratchpad>/b2/instruments" && nice -n 10 node --test --test-name-pattern='CB|HD1' now.test.js); echo "exit=$?"
(cd "<scratchpad>/b3/tools" && nice -n 10 python3 -m unittest test_now); echo "exit=$?"
```

The checklist line prints the reviewer's checklist: work through it. Every "a test replays", "fails
on the old code" and "fails on the mutated code" in the code's comments, the pages and the item is a
recorded proof in scope (V2). List any that cannot be re-driven, with the reason.

**Live reads, all read-only and optional; not run by the brief-writer:** the names, sizes and modes
in this machine's `ccarchive-state` folder; `ccarchive --lock-status`; and `ccarchive --verify`
without `--materialise`, on the real archive. Report counts, states and exit codes, never a path, a
session name or any file's contents.

**NOT RUN, and not to be run:** on the real archive, its key or its state folder, any ordinary run,
dry run, `--accept-rollback`, `--rekey`, `--restore`, `--clear-lock`, schedule or encryption option,
or any hand edit. Build each shape in a throwaway archive, and say in the verdict what the real one
would have shown.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why.
- **Never open or print the real signing key.** Every probe makes its own, and sets `HOME`,
  `CCARCHIVE_KEYFILE`, `--source` and `--dest` for the process it starts. With `--dest` left out the
  tool uses the real archive. Set `CCARCHIVE_SCHEDULER_LOG` for any probe that reaches the schedule.
- Build every archive, repo and key under your scratchpad, and delete them when you finish.
- Your review worktree is read-only to you except for THIS file. Other sessions are live on this
  machine: touch nothing outside your worktree and scratchpad, and stop only processes you
  started, by the process id you recorded, never by name.
- Run the worktree's own copies (`node instruments/ccarchive`, `python3 tools/<x>.py`), never an
  installed tool by bare name; the three live reads above are run the same way.
- `b1caf891` removed a private repo's name from public lines, so its diff shows that name. Do not
  repeat it. Name no child repo and quote no line from one.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether
  the failure was shown happening or is reasoned.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is on
rule 2's barred list. Skip the hand-up pull request step too.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's act-1 findings are committed -->

Barred until act 1 is committed: `docs/sessions/`; every other file in `docs/reviews/`; every item
under `docs/roadmap/` beyond its title, `160/1240`, `160/670` and `160/2240` above all;
`CHANGELOG.md`, whose entries carry the authors' account of each change; and every commit's message
body.

The subject's own comments, tests and pages cite earlier findings by id (`CB1`, `HD1`) and say why
the code is as it is. That is the subject, and reading it is never barred. Treat each as a claim,
and do not follow the id to its verdict before act 2.

The held sibling, `2027-01-02-1255-ccarchive-rollback-fixes-recheck-cold.deferred.md`, is kept
outside the tree and released to you once act 1 is committed. Do not look for it.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root "<your worktree>" \
  --also-exclude docs/roadmap \
  --also-exclude docs/reviews \
  --also-exclude docs/sessions \
  --also-exclude CHANGELOG.md \
  "<pattern>"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the pin and the empty since-line, reproduce the re-run lines, and print the checklist.
2. **Act 1.** Name your own assumptions; then the record, the verdict each mode gives, the clears
   and their trace, the pages, and the pin report and doctrine lines; then the four lenses, A1–A12
   and V1–V7. Write each part down before the next is opened. Findings are numbered `RJ1`…, each
   with its evidence and a counselled fix, below a `---` divider in this file, with a provisional
   verdict. The orchestrator commits them unrevised. That commit is the point after which barred
   material may be read.
3. **Act 2.** Confirm the fixes as the table above asks. Read the repair notes on the item and the
   `CHANGELOG.md` entries for the fix commits, and say where the code and its record disagree. Then
   the released sibling: say for each seeded question whether act 1 already answers it, and add any
   finding it surfaces as formed at reconcile.
4. **The effort is read back** (§ *The reviewer's effort*) before the verdict is accepted.
5. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md` § *The
   lifecycle* step 3): one verdict for the whole subject, with a line of its own for `CB1`, naming
   each new finding's class (issue, or which kind of risk) as § *When a finding is fixed before
   use* asks, and saying whether the chain of passes on these fixes closes here. Record your method
   beside the findings: what you examined, in what order, for which check, each with its exact
   command or file and line and its result, and what you left out and why.
6. The sibling is folded in below the verdict, verbatim, and the held copy deleted once the fold is
   checked.
