# Cold pass — `ccclose`: the re-check of its five major fixes (`160/870`, `160/996`, `160/1010`, `160/1350`)

**Board:** `docs/roadmap/160-doctrine-review-owed/870-rule-4-cold-pass-queued-ccclose.md`
**Status:** QUEUED, 2027-01-02 UTC — briefed, not started; waiting on the principal's approval of
the review tier. No pass, no review-tier model and no cold read has been started.

Briefed 2027-01-02 UTC by a headless Opus 5.6 brief-writer (transcript `88a03737`, messaging name
`atelier-6f`), started by a fleet health sweep, writing this brief only. It runs only in a drain
the principal orders.

Started by: c569bb71-4321-4a72-949f-63b12b8cb34e

**Pass type:** a re-check of fixes, code and doctrine, cold, per `docs/method/REVIEW.md` rule 4 and
§ *When a finding is fixed before use, and when fixes earn a re-check*. `ccclose` tells a session
whether it may close, which is doctrine by function (rule 3), so every finding is the principal's
to decide.
**One pass, four items.** Four earlier passes on this one instrument each returned a MAJOR that has
since been repaired. They are one tool, so they are one brief and one verdict (`REVIEW.md`, *One
open pass per subject*), and **each fix is checked and answered in its own right**.
**The question:** were the named findings really fixed, did a fix break or hide something, and what
did the changed code and text add that no pass has seen? A fresh sweep of the whole instrument for
minor points is not the point of this pass.
**Tier:** Fable, the newest version there is, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Effort:** `high`, named before the reviewer is spawned and read back from the reviewer's own
transcript before its verdict is accepted (§ *The reviewer's effort*).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Finding prefix:** `KR` (`KR1`, `KR2`, …; no use under `docs/`, `tools/`, `instruments/` or
`CHANGELOG.md` when this brief was written). Confirm it is still free and say so in the verdict. The
earlier passes used `CL`, `LE`, `CW` and `FA`; keep those ids for their own findings.
**Size of this pass:** one reader, one undivided read: the changed parts of a 4,713-line script,
about 1,500 changed lines across the script, its tests, its design note and its man page.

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
  `79165f65` and its workers, which changed the same files on 2026-12-27 UTC.
- **Authors of what was fixed:** the 2026-10-16 queue run that built `ccclose`; `4c65083c`,
  `deeac927` and `d0ca5d24`, each with its workers.
- **Who wrote this brief:** brief-writer `88a03737` (Opus 5.6). It wrote no part of the subject.
  **Off-tier for review, disclosed: it forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** every session named above and everything it
  started or instructed; everyone the four items name, which adds the earlier brief-writers
  (`d4a0fcf3`, `84e3aa7f`, `6321275c`), the sessions that started them (`74f2b8cd`, `58027096`), the
  earlier passes' orchestrators and reviewers (`7dbb6565`, `98afb222`, and those the items describe
  without an id) and their drains (`21a271a5`, `eca14b23`); any other session that wrote or
  instructed a commit on the subject's paths; `88a03737`; and
  `c569bb71-4321-4a72-949f-63b12b8cb34e`, which started it, with every brief-writer that sweep
  started. Whoever takes the pass checks its own id against this rule and says so in the claim.
- **Who reviews:** one fresh Fable session or subagent started for this pass alone, by a session
  that passes rule 4's criterion, and that has not reviewed this instrument before. An off-tier
  orchestrator may hold the context partition and commit the records only if it forms no finding,
  writes no severity, and is disclosed in the claim, the pointer and the verdict, with its spawn
  prompt, barred-set choice and release message in the verdict's provenance (path placeholders in
  this public repo).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch prompt:
  the item and its words, the repair notes of all four items quoted, the method, the landing steps,
  where the held sibling goes, and a note from the orchestrator (that this is a re-check and what
  that scopes; that the four items make one brief with each finding checked in its own right; that
  the other repairs on the items are in scope; that `160/1950` and `160/2180` are outside it; who is
  barred; that the effort is named), with rules on how the brief addresses the reviewer. No author
  session contacted it.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account and verdict material met before
  writing): the four items in full; **the earlier verdicts' text for `CL1`, `CL2`, `CL3`, `CL26`,
  `LE1`, `LE2`, `CW1`, `FA1` and `FA2`**, and lines matching those ids elsewhere in the four files;
  one commit message body (`7f04db9b`) and the `CHANGELOG.md` entry for it; the review-bar notes;
  parts of `420/060`, `420/080`, `320/1290` and the other items on this instrument; one queued
  brief and its held sibling, for house form. It read the diffs of the fix commits and ran probes
  of its own on synthetic data. Its harness also loaded user-level instruction files holding
  private context this brief does not carry. The claims and assumptions below were written after
  that reading and may overlap it; weigh them as possibly framed. What its probes returned, and
  every question it formed, is in the held sibling.

## The subject, pinned

**Pinned at `7229ec69`** (`main`, 2027-01-02). Confirm your tree holds it and that the subject has
not moved since:

```
git merge-base --is-ancestor 7229ec69 HEAD; echo "exit=$?"
git log --oneline 7229ec69..HEAD -- instruments/ccclose instruments/ccclose.test.js \
  instruments/ccclose.design.md instruments/man/ccclose.1 instruments/README.md \
  docs/method/AUTONOMY.md docs/method/RECORD.md
```

The second line printed nothing when this brief was written. If it prints commits, whoever takes
the pass moves the pin to its own starting `HEAD` in its claim and lists them there, so that one
fixed commit is judged and the verdict names it.

**The fix commits**, in order:

| Commit | What it repaired |
|---|---|
| `7f04db9b` | the five majors: the window, the floor's sha, several worktree adds in one command, a resumed agent, a refused delete |
| `502dadc1` | the other repairs `160/870` records |
| `dd5bfef6` | two test fixtures the commit before it needed |
| `c5d4cef2` | the other repairs `160/1010` records |
| `76a6c9c2` | the other repairs `160/996` records |
| `4d9b2df9` | the other repairs `160/1350` records |

Read one with `python3 tools/coldsweep.py --root . --commit <sha> --path instruments`, which prints
its subject, stat and diff. For `76a6c9c2` add `--path docs/method/AUTONOMY.md`. Plain
`git show <commit>`, and `git log` with bodies, are barred until act 2: they print the author's
account before the diff (rule 1). Without `--path` the diff also shows `CHANGELOG.md`.

Three of these commits also hold repairs recorded on other items (`160/920`, `160/993`,
`160/1260`). Later commits touched the script too (`fe56642e`, `80de5e3d`, `c4be9baf`); `80de5e3d`
rewrote one of the history reads the window fix changed. **Judge the code as it stands at the pin**,
whichever commit wrote it.

**The subject:**

| What | Where in `instruments/ccclose` |
|---|---|
| The window | `inWindow`, `gitHasSinceFilter`, `sinceArg`, `windowCommits`, and every other read of history: `checkReviews`, `boardLog`, `firstParentShas`, `boardCommits` |
| The floor's sha | `checkFloor`, `floorAttribution`, and what it now rests on: `commitEvidence`, `attributeCommits` |
| Worktree adds | `notePending`, `resolvePending`, `worktreeAdds`, `loopsAround`, `shellShape`, `assignmentsIn`, `identifiersWorktrees`, and the "not resolved" line in `renderIdentifiers` |
| A failed agent | `judgeAgent`, `runningVerdict`, `readAgent`, `checkSubagents`, and `toolErrors` in `readTranscript` |
| A refused delete | `REFUSAL`, `FAILED_RUN`, `deleteRefusal`, `DELETE_ROUTES`, `TOOL_AT`, and their use in `readTranscript` |
| The other repairs | `askSentences` and its patterns, `BYPASSES`, `branchBorn`, `checkBranches`, `ghReady`, `run`, `checkBoard`, `checkClaims`, `DOCTRINE_TOOL_DIRS`, `DOCTRINE_FILES` |
| The tests | `instruments/ccclose.test.js`: the tests the fix commits added or changed |
| What the pages say | `instruments/ccclose.design.md` § 4, § 7, § 15 and § 15.1; `instruments/man/ccclose.1`; `instruments/README.md` § *ccclose*; the refused-call passage of `docs/method/AUTONOMY.md` |

**Read for the contract, not judged as the subject:** `docs/method/RECORD.md` (the identifiers
block, and the floor passage on a cancelled run), `docs/method/CONCURRENCY.md` where it names a
`ccclose` check, `instruments/ccstore.js`, and `instruments/ccopen` and `instruments/cclive`, which
import from `ccclose`. A disagreement between one of these and the subject is a finding, whichever
side is wrong.

## The acceptance test

`docs/method/RECORD.md` says what a close must rest on. Judge the fixes against these, and judge
separately whether each was the right fix:

- A later commit's green run is not a substitute for a run on the session's own sha.
- A commit, a worktree or an agent's end goes into the record only where the evidence shows it, and
  what the tool cannot tell is printed as unknown, never left out and never guessed.
- A check that could not look says so; it does not pass.

## Why it earns a re-check

- **What rests on it:** a session is told it may close on this report, and pastes its identifiers
  block into a permanent public record.
- **Worst failure:** work is lost, or a delete that went round a refusal is not named, and the
  report says the close is ready.
- **Why nothing else would show it:** the report reads clean, a closed session is not looked at
  again, and the ways a harness words a refusal or a shell runs a loop are open-ended.

## The claims the fixes make

Extracted from the code, tests and pages, not evaluated. They are the authors' claims to test, not
settled scope. Name your own load-bearing assumptions first (lens 1).

**The window**
- A commit dated before the window no longer hides the window commits beneath it, in any check.
- On a git older than 2.37 there is no pre-filter: slower, never wrong.

**The floor's sha**
- Where the session's own commit commands confirm a window commit on the ref, the newest confirmed
  one is checked, not a peer's.
- Where none is confirmed and more than one reached the ref, the line says the sha may be another
  session's.
- A skipped or neutral run is no evidence of a pass.

**Worktree adds**
- A command of more than one add whose result is an error, or shows a `fatal:` line, lists none of
  them and counts them all.
- Every add left out is counted, and the block says so.
- A form the shell reader misreads errs toward the count, never toward a guessed path.
- A loop header is read in linear time, and nested loops stop at a cap.

**A failed agent**
- Records after a `failed` notification mean a resume, so the agent reads running, cut, or finished
  and never consumed, and never `failed`.
- With nothing after the notification it reads `failed`, and the line names any evidence against it.
- A foreground agent whose launch result is an error, with no notification, warns.

**A refused delete**
- Any error result on a delete that is not a failed run counts as refused or blocked; the named
  wordings only label it.
- A delete is seen by tool name or by path, and at the end of a command.
- The label says what was seen: routes are compared, never targets.

**The rest**
- With no window, a live claim is unknown and never a pass.
- Only net-new `⏳` lines count as a queued review.
- A branch made in the window at an old tip is the session's.
- A `gh` that did not answer is never written as "not installed".

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** Every read of history that decides a window fact sees every commit in the window, whatever
  the order of dates, the shape of the merges or the version of git.
- **A2.** A ✅ on the floor rests on the session's own work, all of it, or the line says what it does
  not cover. Build the histories and the evidence a real close has: several own commits, some
  confirmed and some not, a peer's among them, one push or many, an orchestrator whose workers are
  sessions of their own.
- **A3.** The evidence that credits a commit for a printed list is strong enough to choose what a
  gate checks.
- **A4.** No command and result, whatever their shape, list a worktree that was not made, or lose
  one that was without counting it.
- **A5.** A record later than a `failed` notification is always a resume. Find what the harness
  writes, and when, around an agent's failure.
- **A6.** An error result that opens with `Exit code N` is never a refusal, and every other error
  result on a delete is one. Attack both halves.
- **A7.** The list of delete routes holds the routes an agent would really take next after a
  refusal, and the order of calls is enough to tell one that follows it.
- **A8.** What the fixes made cautious is still useful: a count, an "unclassified" or a flag that
  fires on ordinary work teaches a reader to skip the line. Measure how often each fires.
- **A9.** No fix changed an answer it did not mean to. Drive the tree before `7f04db9b` and the pin
  over the same generated repos and transcripts and explain every difference.
- **A10.** Each of the other repairs holds in both directions: it stops what it was for, and it does
  not refuse or flag what was right before.
- **A11.** The tests would notice. Break one thing at a time in a scratch copy, each history read on
  its own among them, and record which go red.
- **A12.** No transcript, commit subject, path or repo content makes a reader hang, run code it
  should not, or print what it should not.
- **A13.** The code, its comments, the design note, the man page, the README and the doctrine that
  names the tool say the same thing about each fix.

## Scope

The fixes, whole: the intent behind each, its decisions and assumptions, its code, its tests, its
text and its behaviour. The lenses organise it; they do not bound it. What a fix changed and nobody
has reviewed is in scope even where no finding asked for it. Anything not named a non-goal is in
scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the parts of `ccclose` no fix commit touched, except where a fix now rests on them;
the reopened-item listing (`160/1950`) and the startup and cron check (`160/2180`), which have
briefs of their own; the repairs recorded on other items, which are not confirmed by id here, though
a fault in that code that reaches one of the fixes is a finding; and the findings the four items
record as the principal's open choices. A MAJOR met outside the delta is still reported, marked as
outside it.

## The four lenses

1. **Approach & assumptions.** Is each fix at the right place, or does it treat one symptom? Is "the
   newest confirmed commit" the right sha for a gate? Is one result per command the right thing to
   judge worktrees on, against looking at what exists? Is a default of "refused" right for an
   unknown error?
2. **Correctness & quality.** Drive the tool; do not reason about it. The test file's own helpers
   build throwaway repos, transcripts and a `gh` stub that answers per sha: use them for A1 to A10.
3. **Completeness / harvest.** Every read of history in the instrument, every consumer of an agent's
   state, every reader of an error result, every place that lists routes, wordings, states or
   causes (V3). One home for each (V4); the pages agree with the code and each other (V5).
4. **Security & privacy**, mandatory. Treat the transcript, the repo and its commit subjects as
   written by someone who wants a close to read clean or a check to hang. Then the other way: what
   the report and the pasted block disclose in a public record (`docs/PERSONAL-DATA.md`), test
   fixtures included. Check the likely vectors against open catalogues (OWASP Top 10 and ASVS;
   CWE-78, CWE-88, CWE-117, CWE-400, CWE-532, CWE-1333), not from memory. `/security-review` reads a
   pending diff and this pass has none: aim it at the script by adding it to an empty scratch repo,
   or discharge it in one line with grounds. Never run it with this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## The fixes to confirm

This is **act 2 work**: a prior verdict may not be opened before act 1 is committed. In act 1, judge
the code and text as they stand, so that your own view of each fix exists first.

In act 2, open each file, find the findings, and say of each whether it is **fixed as counselled,
fixed another way, partly fixed or not fixed**, with the evidence. Re-drive the finding's own probe
on the pin, and on the tree before the fix to show that the probe still tells them apart.

| Item | The earlier pass, under `docs/reviews/` | MAJOR | Other repairs recorded |
|---|---|---|---|
| `160/870` | `2026-10-17-1010-ccclose-close-checker-cold.md` | `CL1`, `CL2` | `CL3` `CL5` `CL6` `CL7` `CL10` `CL11` `CL12` `CL13` `CL14` `CL17` `CL18` `CL19` `CL20` `CL21` `CL22` |
| `160/996` | `2026-11-09-0207-close-loose-ends-refusals-cold.md` | `LE1` | `LE3` `LE4` `LE5` `LE8` `N1` |
| `160/1010` | `2026-11-09-0126-ccclose-loop-worktrees-cold.md` | `CW1` | `CW2` `CW3` `CW4` `CW5` `CW6` `CW7` |
| `160/1350` | `2026-11-14-0242-ccclose-failed-state-cold.md` | `FA1` | `FA2` `FA3` `FA4` `FA5` `FA6` `FA10` |

**For each of the five MAJORs, also say** whether what it was about is now safe to rely on, whether
the fix was narrower than the finding, and what the fix put in its place that could fail silently.
Break each fix in a scratch copy and see its test fail. The other repairs need their evidence and
one line each, so that every item holds one answer.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2027-01-02 UTC at `7229ec69`, from the
worktree root, with Node v24.18.0, Python 3.14 and git 2.50.1; its results are in the held sibling.
Read exit codes explicitly. Check `uptime` first. Send the first line's output to a file and read
its exit line from there.

```
nice -n 10 node --test instruments/ccclose.test.js > "<scratchpad>/ccclose.txt" 2>&1; echo "exit=$?"
nice -n 10 node --test instruments/cclive.test.js; echo "exit=$?"
nice -n 10 node --test instruments/ccopen.test.js; echo "exit=$?"
node --test --test-name-pattern 'CL1:|CL2:|CW1:|LE1:|FA1:' instruments/ccclose.test.js; echo "exit=$?"
mandoc -T lint instruments/man/ccclose.1; echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2027-01-02-1042-ccclose-major-fixes-recheck-cold.md \
  --commit 7f04db9b --commit 502dadc1 --commit dd5bfef6 --commit c5d4cef2 --commit 76a6c9c2 \
  --commit 4d9b2df9; echo "exit=$?"
```

**That each of the five tests fails on the code before its fix** is a recorded proof. Re-drive it:

```
mkdir "<scratchpad>/before" && git archive 7f04db9b^ instruments tools | tar -x -C "<scratchpad>/before"
cp instruments/ccclose.test.js "<scratchpad>/before/instruments/now.test.js"
node --test --test-name-pattern 'CL1:|CL2:|CW1:|LE1:|FA1:' "<scratchpad>/before/instruments/now.test.js"
```

The checklist line prints the reviewer's checklist: work through it. Every "census", "measured" and
"found" in the code's comments and the pages is a recorded proof in scope (V2), the census of
record in the design note above all. List any that cannot be re-driven, with the reason.

**Live reads, all read-only:** the transcript store on this machine, by count alone, never a text, a
path, a session id or a project name; this repo's own history; `ccclose` run on a real session from
inside your worktree of this repo.

**NOT RUN, and not to be run:** `ccclose` in an adopting repo, because its pin check fetches another
checkout; a real refused delete, a real agent failure or a real cancelled CI run made for the test;
any push. Say in the verdict what each would have shown.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why.
- Build every repo, transcript and stub under your scratchpad, with a throwaway `HOME`, as the test
  file does, and delete them when you finish. A probe that holds a delete command holds it as text
  in a fixture: never run one.
- Your review worktree is read-only to you except for THIS file. Other sessions are live on this
  machine: touch nothing outside your worktree and scratchpad, and stop only processes you
  started, by the process id you recorded, never by name.
- Give a probe of slow input its own limit (`ulimit -t`), so a hang is a result and not a stall.
- Run the worktree's own copies (`node instruments/ccclose`, `python3 tools/<x>.py`), never an
  installed tool by bare name.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, home path, private repo name or estate fact, and nothing
  from a real transcript.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether
  the failure was shown happening or is reasoned.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is on
rule 2's barred list. Skip the hand-up pull request step too.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's act-1 findings are committed -->

Barred until act 1 is committed: `docs/sessions/`; every other file in `docs/reviews/`; every item
under `docs/roadmap/` beyond its title, the four items above all; `docs/method/census/`;
`CHANGELOG.md`, whose entries carry the authors' account of each change; and every commit's message
body.

The subject's own comments, tests and pages cite earlier findings by id (`160/870 CL1`) and say why
the code is as it is. That is the subject, and reading it is never barred. Treat each as a claim,
and do not follow the id to its verdict before act 2.

The held sibling, `2027-01-02-1042-ccclose-major-fixes-recheck-cold.deferred.md`, is kept outside
the tree and released to you once act 1 is committed. Do not look for it.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root "<your worktree>" \
  --also-exclude docs/roadmap \
  --also-exclude docs/reviews \
  --also-exclude docs/method/census \
  --also-exclude docs/sessions \
  --also-exclude CHANGELOG.md \
  "<pattern>"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the pin and the empty since-line, reproduce the re-run lines, and print the checklist.
2. **Act 1.** Name your own assumptions; then the five fixes one at a time (the window, the floor's
   sha, worktree adds, a failed agent, a refused delete), the other repairs, the pages; then the
   four lenses, A1–A13 and V1–V7. Write each part down before the next is opened. Findings are
   numbered `KR1`…, each with its evidence and a counselled fix, below a `---` divider in this file,
   with a provisional verdict. The orchestrator commits them unrevised. That commit is the point
   after which barred material may be read.
3. **Act 2.** Confirm the fixes as the table above asks. Read the repair notes on the four items and
   the `CHANGELOG.md` entries for the fix commits, and say where the code and its record disagree.
   Then the released sibling: say for each seeded question whether act 1 already answers it, and add
   any finding it surfaces as formed at reconcile.
4. **The effort is read back** (§ *The reviewer's effort*) before the verdict is accepted.
5. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md` § *The
   lifecycle* step 3): one verdict for the whole subject, with one line each for `CL1`, `CL2`,
   `LE1`, `CW1` and `FA1`, naming each new finding's class (issue, or which kind of risk) as § *When
   a finding is fixed before use* asks, and saying whether the chain of passes on these fixes
   closes here. Record your method beside the findings: what you examined, in what order, for which
   check, each with its exact command or file and line and its result, and what you left out and
   why.
6. The sibling is folded in below the verdict, verbatim, and the held copy deleted once the fold is
   checked.
