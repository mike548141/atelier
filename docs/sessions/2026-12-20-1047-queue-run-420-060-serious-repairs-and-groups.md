# 2026-12-20 10:47 UTC — queue run: 420/060's serious repairs and seven repair groups

**Session:** `b961d970` (messaging name `atelier-d9`), Claude Opus 5.5, a headless orchestrated
queue run started by an orchestrating session with a typed brief: work the principal's approved
`420/060` plain repairs ("Fix all, serious first (Recommended)", 2026-12-15), serious first, then
groups 1 to 3; no review-tier model. Workers: Opus 5.5 subagents, two at a time, each in its own
worktree, each landing its own commits. No review or cold pass was run.

## What landed

| Topic | Items | What changed |
|---|---|---|
| Hand-ups | `320/1200`, `320/1210` | Landed as filed from PRs #170 and #171, both closed |
| Serious repairs | 21 of 22 (all but `1340` `PN2`) | `secretscan` one-line keys and linear search; `harvestscan` index built once; `sweepscan` rebase read; `coldsweep` bars the real records; `ccclose` window, floor sha, loops, resumes, refusals; `cclive` large `--json`; the floor's advisory count; the review-brief skill quotes rule 4; `publishscan --history` says it reads the clone; ADR 0008's signing sentence made true; `ccarchive` rollback behind a re-pointed destination; `commitmsg` `#` lines; `namescan` split names |
| Group 1, closing a session | `870`, `920`, `993`, `996`, `1010`, `1020`, `1170`, `1260`, `1350` | `ccclose` and the close doctrine do what they say |
| Group 2, live work | `550`, `986`, `995`, `1060`, `1290`, `1360`, `1400` | Concurrency text, the dispatch brief, the committed-prompt read, `cclive` claims, `estate.py`, `sweepscan` merges |
| Group 3, secrets and leaks | `320`, `350`, `370`, `660`, `760`, `994`, `998`, `1030`, `1040`, `1070`, `1080`, `1370` | The guards' readers, caps, staged mode and test data |
| Group 6, repos, licences, signing | `530`, `740`, `820`, `840`, `1850` | `publishscan` history, `signscan` verifier, signing text |
| Group 8, commit messages | `1330`, `1390`, `1420`, `1440` | `attribscan`, the msg plane, `commitmsg` readers, the asking text |
| Group 9, text checks | `400`, `640`, `700`, `988` | `harvestscan`, `pathscan`/`linkscan`/`leakscan` line reads, `indexscan`, `datescan` |
| Group 10, the board | `390`, `540`, `1230`, `1670` | `board.py` staged reads and its doctrine |

Each id's outcome is on its own `160` item; `420/060` carries the run's progress note, what did
not land and why, and the owed asks. Every repair that is on the "will stop something" list, or
that changed a scanner's reading, was probed read-only against the 24 child repos by exit code
before it landed.

## What did not land

`1340` `PN2`, `370` `BL1` (spellscan half), `1670` `BI4` (sentence) and `BI5` would each newly fail
one or more children, so they wait. Twelve ids turned out to be choices while being built. Four
template halves wait for the shared-text pin bump. The list is on `420/060`.

## What went wrong, and what it cost

- **The QC7 repair (`f06e2865`) broke a test and a grant.** It changed `skills/work/run.md`'s
  git commands without the routers' `allowed-tools` or `test_subject_skills`. Found by reading
  the worker's report, fixed at `33f85916` (the routers grant the new reads; `close.md` reads the
  same way; a new test checks every named command is granted). That fix in turn broke
  `test_session_close_single_source`, found by the full suite and fixed at `9802c7f2`. The lesson
  went into the workers' brief: run every test that names a file you change.
- **CI was red on `main` from about 12:00 to 19:20 UTC, and nobody looked.** `1240` `CB1`
  (`deaa348a`) left an 82-byte line in `ccarchive.1`; CI's `mandoc` lint failed on it, which
  also skipped the floor job's later steps, the test suites among them, on every head after.
  The pre-commit hook does not run that lint, the worker did not run it on that page, and
  this session checked CI only at the end. Fixed at `a4a8bf0c`. The cost: seven hours of pushes, other sessions'
  included, with CI's tests unrun; this run's full local suites (below) stand in for them.
  Lesson: an orchestrator reads CI after each landing round, not only at the close.
- **Dates.** The first workers stamped records with the NZ date (2026-12-21). Fixed to UTC at
  `0845ff63`, and the brief corrected.
- **`1360` `SB5` was built in part though sorted as a choice.** Flagged on `1360` as an owed ask.
- **One worker used `--no-verify`** on a local WIP commit it then reset and never pushed; every
  pushed commit met the hook. Another ran three suites at once early on, against the load rule.
- **A flaky node test**, `ccarchive.encryption.test.js` "give the same answer, to the byte", failed
  once under load and passed alone.

## Why it stopped

The principal's ruling, relayed by the orchestrating session at about 19:05 UTC: *"Dont start any
new work, just finish what you have started"*. Groups 6 and 8 had just landed; group 7 was never
started and was released. Groups 4, 5, 7, 11 and 12 and the held list are left.

## Checks

- CI: ✅ green at `a4a8bf0c` (the floor job, test suites included), the first green head since
  `84ded72b` at 11:44 UTC.
- Full local suites at `a4843841`, Python 3.14, niced, single-process: `instruments` 619 OK;
  `tools` 4,386 with 5 failures, all `test_floorfleet.CommitMsgHookTest`. They compare the hook
  sample with the primary checkout's, which sat at the morning's `bb557462`; CI's fresh clone
  passes them. A test that reads a checkout outside its own tree is a defect of its own, not
  filed on 2026-12-20. Node: 1,017 pass, 0 fail.
- Earlier full runs: `9802c7f2` all green bar one load-timing node flake that passed alone;
  `33f85916` red on `test_session_close_single_source`, fixed at `9802c7f2`.
- Python 3.9 is not installed here; workers kept to 3.9 syntax, and CI runs 3.12.

## Follow-ups

- Groups 4, 5, 7, 11 and 12 of `420/060`, and its held list (the shared-text pin bump, `1240`
  `CB3`).
- The owed asks on `420/060`, `1340`, `1360`, `1670`, `860`.
- Every repair's re-check, in a drain he orders.
- Put `test_floorfleet.CommitMsgHookTest`'s read of the primary checkout on the board (not filed
  on 2026-12-20, under the no-new-work ruling).
