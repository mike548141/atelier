# 2026-12-13 10:14 UTC — queue run: the fleet's tools, and one module per need

**Session:** `7191800f` (messaging name `atelier-19`), Claude Opus 5.5, opened by the
principal with `/atelier:work run` and no extra brief. Sonnet 5.5 workers built most of it,
in their own worktrees; this session read, tested and merged each. The session opened on
Fable 5.2 and its first eight replies, two minutes of opening checks, ran there until the
principal switched it to Opus. No review was started. A review drain ran beside it all night
in another session.

## What was done

| Theme | Items |
|---|---|
| Long runs say where they are, and look after the machine | `320/1150` (`ccfleet status`), `320/980` (the governor, the heat gate, `drain --finish-by`), `490/120` |
| A review is never told about budget | `320/1160`, `430/010` part (the prompt's words, and the `told=` field) |
| One module per need | `490/010` census, `020`, `040` to `120`; `210/790` and `320/1110` beside them |
| The close and the open | `180/260` one close layout, `320/1170` scratch files, `320/520` CI state at open |
| The fleet sweep and the board | `320/1060`, `1080`, `1090`, `1100`, `130/040`, `160/1950` to `1970` marks, `320/1120` hook half |
| Guards | `320/1130` and `1180` (secret hook), `320/550` (message body), `320/1020` (made-up test data), `320/270` (a local date), `320/1190` (signatures read once) |
| Reading Messages and Photos | `210/810` (`ccapple --wal`, the newest rows) |
| Words | `320/1140` half: what a verdict word means, and how to report one |

- **Hand-ups landed:** PRs #165 to #169, the first act of the run.
- **Measured and not built:** `210/530`, a gate on an author claiming its own review. No
  breach in 155 claims over 40 days.
- **Found by measuring:** of 163 review passes on this machine, 79 had been sent the drain's
  budget words along with the approval, and 3 of those were direct pressure. The prompt no
  longer hands them over (`29b92046`), and `ccfleet` now names a pass that is.

## Slips, all this session's own

- **Three red runs on `main` from one cause** (`a2b56c4d`, `d4dac8aa`, `23508125`): a change to
  a file other tools load was landed on its own tests, not on those of the tools that load it.
  Each was fixed within the hour. From the third on, the importers' tests ran first.
- Several CI runs were cancelled by the next push. Each landing was covered by a later
  green run.

## Checked

- The full `tools/` suite, 3,873 tests, on the tree at `57f9d63e`; every Python instrument's
  tests, 607, at `c39e3768`.
- `ccfleet meter` and `status --machine`, through a link, from another folder.
- **Not checked:** the governor, the heat gate and `--finish-by` on a real drain
  (`210/850`). `cclimitwatch` after its launch code moved was run against a stand-in only.

## Open

- 🎯 `320/1140`: whether new reviews change their verdict words. Put to the principal at the
  close.
- `160/2090`: the cold pass on the secret hook. This session may neither brief nor run it.
- `490/030`: one module for session transcripts, the last of the section and the largest.
- `430/010`: a paused pass recorded as paused, and its two owed passes.
- The shared checkout on this machine is behind `main`, so its hooks and installed tools are
  the older ones until it is pulled. Left alone because the drain was using them.
