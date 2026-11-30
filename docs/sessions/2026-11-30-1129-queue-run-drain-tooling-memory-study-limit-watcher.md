# 2026-11-30 11:29 UTC — queue run: drain tooling, the memory-store study, the limit watcher

**Session:** `73f853c9` (messaging name `atelier-19`), Claude Opus 5.5 orchestrating,
`/atelier:work run` with no brief typed, principal-opened. Workers: three Sonnet 5.5
(code fixes) and three Opus 5.5 (the memory study, the fleet plan, the limit watcher), each
in its own worktree. No Fable model and no review ran. At about 11:45 UTC a peer session
relayed that the principal had gone to sleep, so nothing was put to him mid-run; the one
ruling owed waits for the close.

## What was done

- **Hand-up PR #150 landed** (`3f890423`) as `210/730`, `210/740`, `210/750`, text as filed;
  no number collisions. PR closed and its branch deleted.
- **`210/730` gaps 2, 3, 5 built** (`964ff930`, `36d5a588`). `ccfleet` re-reads its headroom
  gate from `<kit_dir>/gate` every loop (a bad file keeps the last good gate); a pass on
  another brief moves the earlier result to `<repo>-<item>~<brief>.md`, so every pass keeps
  its verdict. `ccclose` proves a multi-launch command ended per unit and reads ccfleet's
  END lines. Gaps 1 and 4 are the queue's side and stay open.
- **`210/740` closed** (`eb68ce1a`, `4c087911`): `skills/review/run.md` § *Close* step 6 runs
  `ccclose --session` on every session a drain launched, and `ccfleet close` does that walk
  in one read-only table, listing repos with no session record.
- **`210/750` closed** (`9ee56e02`): `/atelier:fleet plan` sizes and prices a sweep before it
  launches, from measured past job costs only ("no measurement" rather than a guess). Its
  load measurement moved to `320/980`, which owns the governor.
- **`470/010` steps 1–4 done** (`f480ddd7`):
  [`docs/method/census/2026-11-30-1136-memory-store-use-and-drift.md`](../method/census/2026-11-30-1136-memory-store-use-and-drift.md).
  The store works as Anthropic built it (notes about the person, context not enforcement);
  the house uses it as a rulebook. About four in ten memories repeat a source; sessions read
  the one-line index entry nearly always and the body rarely; ten memories record their own
  failure recurring. Per-memory evidence is in the principal's private working folder,
  outside every repo. The doctrine defect it found went on the board as `470/020`.
- **`210/670` built** (`8a8b8082`):
  `instruments/cclimitwatch`, one foreground process that sleeps between checks and wakes
  the sessions a usage limit stopped; no launchd, login, background or cron item. Its cold
  pass is owed before live use; the end-of-session guard stays queued.
- **Two flaky tests fixed.** `ccclose`'s *check 15 leg 4* read a fixture Monitor as
  expired when its test file ran past 10 minutes at load ~145 (`dae742ac`, margin widened).
  The new chained-briefs `ccfleet` test exposed a real collision: a third launch of one label
  inside one second found its worktree name taken; `stamp_dir` now adds a counter
  (`76edb601`).
  CI on `4982f7cd` had failed on it.
- **Cold passes queued** for the next drain: `160/1980` (ccfleet gate and results, ccclose
  proofs, run.md step 6), `160/1990` (the memory study; needs the laptop, its evidence is
  outside the repo), `160/2000` (fleet plan and `ccfleet close`), `160/2010` (cclimitwatch).

## Evidence and its limits

- Full suite, niced, before the first push: Python tools 3,737 of 3,737, instruments 311 of
  311, Node 767 of 768 (the one, fixed and re-run). ccfleet's 193 after the counter fix.
- The machine ran at load 50 to 157 for most of the run (other sessions), with heat capping
  the CPU at 46–48%; waves were held to three workers, then two, then one.
- The memory study's class shares beyond duplicates rest on a 41-memory hand sample
  (about ±15 points), as its record says.

## Open

- 🎯 `470/010`: the principal's ruling on option F (keep the store, narrowed to preferences,
  corrections and pointers; a charter, a warn-first write hook, one triage shown to him by
  class first). Put to him at the close: he chose *"Wait for the review"*, so the
  ruling waits for `160/1990`'s verdict and nothing changes until then.
- `210/730` gaps 1 and 4 (the queue's starter field; one seal per drain).
- `210/670`'s end-of-session guard (his answer: queue it, build later, close-time design).
- `320/980`, the load and heat governor: buildable now that the gate is live, but a design
  item better begun in a fresh session.

- `210/760` (filed at the close): `ccclose` still lists a wakeup the run cancelled with
  `ScheduleWakeup` `stop: true` as pending, the one ⚠️ the close could not clear. CI on
  `ee7d9f42` passed.

## Why the run stopped

**Economics.** The buildable items this run could see are done or landed; what is left is
waiting on the principal, a policy choice (`320/770`'s remainder), or a design-sized item
(`320/980`) that a fresh session takes more cheaply than this one's long context.
