# 2026-12-20 14:27 UTC — brief-writer for `160/2160`: `sessionguard` and the shared tokeniser briefed

**Session:** transcript id `5ab759a9` (messaging name `atelier-66`), Claude Opus 5.5, a headless
brief-writer started by a fleet health sweep, orchestrator session 5ec7b52c, in its own detached
worktree. No review-tier model was used, and no review, review-tier work or cold pass was run.

## What was done

- **Read the subject in full:** `160/2160`, its intent record `320/990` (the principal's
  rulings and answers, and the builder's 2026-12-14 notes), the four new modules
  (`sessionguard.py`, `guardengine.py`, `guardstate.py`, `commandwords.py`), the `modelguard.py`
  and `CONCURRENCY.md` hunks of `5f4d3d61` (read body-free with `coldsweep`), `tools/README.md`
  § *`sessionguard.py`*, and the test inventory. No commit has touched the delta paths since
  the pointer landed.
- **Owed:** the item queues the pass and its intent record answers the bar (`modelguard` reads
  every command through the shared tokeniser now, and every session's shell calls will rest
  on the guard once installed; a missed kill looks like any allowed call). No brief existed and
  no claim was live, so none of the skip grounds applied.
- **Brief written:**
  `docs/reviews/2026-12-20-1431-sessionguard-kill-by-name-and-shared-tokeniser-cold.md`, landed
  as `e4bdb096`, with a wording fix in `5ddbf637`. Finding prefix `KN`. Its held sibling is
  user-local, outside the tree. Every re-run line was run once at `28074a8a`: 39
  `test_sessionguard` tests, 7 `test_commandwords` tests (under both Python 3.14.6 and the system
  3.9.6) and 14 `test_modelguard` tests pass; the self-test passes under both Pythons; the two
  `--try` lines give blocked (exit 1) and allowed (exit 0); checklist exit 0. Left to the
  reviewer: the `modelguard` before-and-after comparison, the cost figures and the replay
  (counts only). The real dialog is marked never to be run by the pass. It bars this
  brief-writer, queue run `4817868d` and its worker, and `Started by: 5ec7b52c`. It is queued,
  waiting on the principal's approval of the review tier.
- **A slip, caught and fixed:** the first commit called the principal's pick *"Let through,
  warn loudly"* a ruling. `attribscan` warned on it, and `5ddbf637` changed the wording to call
  it an answer.
- **Board:** `160/2160` carries the review line. Board index rebuilt (no change).

- **CI:** `floor` failed at `5ddbf637` on three `test_session_close_single_source` tests
  (`close.md`'s pinned body digest and two phrases it checks for). The same three failed at
  `33f85916` and `d947fe65`, before this work; the commits here change only a review brief
  and one board item. Left for the session that owns that change.

## Open

- 🎯 The pass waits on the principal's approval of the review tier, like every Fable pass.
  Whether to switch the guard on comes after its verdict; he chose to wait for it.
