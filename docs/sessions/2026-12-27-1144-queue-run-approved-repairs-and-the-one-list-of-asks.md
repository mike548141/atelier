# 2026-12-27 11:44 UTC — queue run: the approved review repairs, the board's stale items, the census

**Session:** `79165f65` (messaging name `atelier-1c`), Claude Opus 5.6, an orchestrated queue run
started by the principal's own `/atelier:work run`. Workers: nineteen Opus 5.6 subagents, two at a
time until his 22:10 UTC message and up to seven after it, each in its own worktree and handing back;
the orchestrator read the changes and landed them. No review or cold pass was run, and no Fable model
was used.

**His words for this run, verbatim.** At the start: *"Dont ask me any questions as I will be asleep"*.
At about 22:10 UTC, awake: *"keep working we have a lot of opus budget to use in less than 1 hour before
12pm NZT"*. One question was put to him after that, and he answered it: may the plain faults found by
reviews since 15 December be fixed too? 💬 *"Fix all, serious first (Recommended)"* (`420/080` question 1).
None of it is built: he answered around the noon reset, and his relayed word after it was to finish what
was started and start nothing new.

## What landed

| Topic | Items | What changed |
|---|---|---|
| Hand-ups | `320/1220`, `320/1230`, `320/1240` | Landed as filed from PRs #172, #173 and #174 (the last moved from 1220, which was taken). `1230` was then built: a check declaration's replay may name a plain test function |
| Leftovers of the last run | seven `160` items | The `[~]` line of each finished review closed; two branches whose content had landed deleted |
| Private names and personal data | `420/060` group 4 | `pdlistscan` reads markers through `leakscan`, reads the staged copy on the hook, says what it did not read; `namescan` takes an exemption from the body only; the hand-up rules name every surface |
| The wording of the rules | group 12 | Eleven items, text only |
| Review rules | group 5, in part | `coldsweep` prints only hits on stdout and exits 2 on a file it could not read; `pointerscan` reads the older landing words; the `REVIEW.md` half waited for the drain (below) |
| The machinery the checks run on | group 7 | `reviewscan` and `linkscan` no longer read another session's worktree; every check says what it read; `pins` prints each slot's fill; `blockscan`'s report is true before it starts to block on 2027-01-11 |
| Finished board items | 31 closed | Each closed on evidence read that night; `320/150` was reproduced on demand and is now in `CONCURRENCY.md` |
| Census | `020/220` slice 9 | 115 new rules, four re-grades, slices 1 to 3 re-swept: 1,003 rules, 36.4% enforced |
| Archive, transcript, mail, Apple-data and credential tools | group 11, `320/1210` | `secretscan` names every blocking finding past its cap; `ccarchive --accept-rollback`; `ccmail` names the remedy that fits; `ccapple` prints safely and shows a photo's place only when asked |
| Finding things across repos | `320/640` | `cclive --search <text>` reads every repo's board, and says what it did not read |
| How old the hook's scanners are | `030/150` | `ccopen` ends with a *Hook scanners* line |
| The credential check's second dial | `020/140` E6d | A repo can say what a credential opens; a weak match on one that opens the estate blocks. It never lowers a finding |
| The asks | `420/080` | Every 🎯 item read: 20 questions, 15 quick ones, what is not ripe, what his words already settle. It replaces `420/070` |
| A guard for undated data | `115/070` | Measured over 25 repos and not recommended: a naive rule is wrong 72% of the time, and owners already check 77% of the files |
| More hand-ups | `320/1250`, `1260`, `1270`, `1280` | PRs #175 and #176 landed as filed (one renumbered); `1260` filed for a child that reported over the channel |
| Census | slice 10 | `skills/` read afresh, the man pages and design notes: 1,117 rules, 39.1% enforced. Defects on `115/590` |
| Review passes queued | `160/2290`, `160/2300` | The credential dial with the cap repair; the two new instrument readings |
| New items | `115/580`, `115/590`, `160/2280`, `290/080`, `410/020` | Defects, and three pieces of work that had no owner |

Every landing that touched `tools/floor.py` or a module it imports was compared before and after on
atelier and its children, both planes. No exit code moved.

## What did not go well

- **About two hours were lost, 16:24 to 18:30 UTC.** The orchestrator ended its turn waiting on a
  test run and two workers. Two parts of the run timed out on the shared lock (exit 75) and no
  notice came until a worker finished. After that every wait had a timer beside it, and the full
  suite ran on GitHub from a pushed branch instead of on the busy Mac.
- **A worker applied a doctrine finding that was the principal's to decide** (`020/300` CMF3), on
  this session's instruction to make small text fixes. It was caught at the read, withdrawn before
  it landed, and is an ask on that item.
- **Workers ran modules slower than 30 seconds outside the shared lock** several times, and one
  probe held the lock for 1 h 40 min.
- **Two worker commits landed with a failing test of their own**, each fixed by the next commit of
  the same worker before the branch was pushed.
- **At 22:10 UTC the load reached 460, and later 810 across the machine.** Six text workers were started in
  a few minutes beside other sessions' commit hooks. Commits then went through one shared lock.
- A worker's first `ccapple` test run opened this Mac's real Apple stores to count rows; nothing was
  printed, and the tests now start with an empty home.
- A worker left a `grep` waiting on standard input for three hours; stopped by its PID.

## The start

`ccopen` read the machine as busy (load 142 on 12 cores) at 11:45 UTC, so the run waited, as the
session-open prompt says. At 13:43 the session pacing the machine offered a slot. The run kept to
the principal's direct instruction and started at 14:21, when `ccopen` read quiet. The clash is
recorded on `320/1220` as an ask.

## Holding `REVIEW.md`

A review drain worked from `docs/method/REVIEW.md` all night, so its repairs stood on a pushed branch until
that session said the drain had ended (00:44 UTC on 28 December). `skills/review/` and `instruments/ccfleet`
were left alone for the same reason; the ids that need them are named on their items.

## Why it stopped

Economics: his word after the reset was to finish what was started and start nothing new, and this
session's context is long. The queue is not empty.

## Left for the next run

1. `420/060`'s last table: the plain faults he approved on 27 December, serious column first
   (sixteen ids).
2. The ids called deferred on their items: `skills/review/` and `instruments/ccfleet`, both free now.
3. The shared-text batch, one pin bump for every child (`420/060` has the list; `320/1260` joins it).
4. `320/1200`, `320/1270`, `320/1280`: the effort and the model version of every seat.
5. `020/220`: re-sweeps of slices 4 to 8 and two sources not yet read.

## Checks

- GitHub's full run passed on each landing branch before it reached `main`; the last landing's result is
  in the closing message.
- A private child's hosted run after the shared workflow changed reads "declared private, GitHub agrees".
- `ccarchive`, old code against new, in a read-only dry run on the real archive: the same result.
