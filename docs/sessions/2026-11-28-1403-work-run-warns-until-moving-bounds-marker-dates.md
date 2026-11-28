# 2026-11-28 14:03 UTC — work run: "warns until" on the floor, moving review bounds, marker dates

**Session:** `4c77ea94` (messaging name `atelier-73`), Claude Opus 5.5, principal-opened by
`/atelier:work run` with the brief "Be mindful of system load", so the prompt's default
order. Orchestrator; six workers (one Opus, five Sonnet), each in its own worktree
`atelier-qr-4c77-<slug>`, one at a time or two at once. No other live session in this repo.
No Fable model and no review-tier subagent ran.

## Opening

`ccopen` was clean except load: 5-minute 24.7 and 15-minute 15.2 on 12 cores (other repos'
sessions). The run waited twice and started at 14:38 UTC, when both averages were under
12. Load was checked before every later dispatch; one wave was held at 15:05 UTC (15-minute
13.6) and started at 16:12 UTC. The prompt's own copy had no pending edit.

## What was done

- **`210/700`** (Sonnet worker), closed: `ccclose`'s *Launched work finished* check judges
  a helper's "early" start against the later of the first prompt and its parent harness's
  own start, so a resumed session's MCP server is no longer reported as launched work.
  `review: not warranted`, on the item.
- **`115/550` item 1** (Opus worker), closed, so the item is done: the floor renders a
  fourth state, `⏳ warns until <date>`, for `attribscan`, `pdlistscan`, `namescan` and
  `quotescan`, the date read from each scanner's own constant (`Scanner.warn_until` names
  it). A tripwire test reds on a dated constant the registry does not carry. Cold pass
  queued as `160/1920`, its own pass because the principal's pick named one.
- **`320/420` part (b)** (Sonnet worker), closed: `REVIEW.md` rule 4 says the author writes
  a pointer's upper bound as "up to and including the commit that lands this pointer", and
  `pointerscan` flags a symbolic one (`..HEAD`, `..main`), warn-only. It flags no open
  pointer on this tree. Cold pass queued as `160/1930`, not widened into `160/1460` (same
  file, other subject, the principal's own terms).
- **`110/060` part (4)**, three slices, item still open:
  - slice 5 (Sonnet): line-marker `review-by` dates in `indexscan`, `licenscan`,
    `sizescan`, `stampscan` (`allowmarker.marker_review_by` gains `skip_words`);
  - slice 6 (Sonnet): the same in `attribscan`, `blockscan`, `pointerscan`, `reviewscan`;
    `quotescan` and `namescan` left by design (a marker in a commit message cannot be
    re-dated, so a lapsed date would warn for ever);
  - slice 7 (Sonnet, stopped before code): marker dates on the floor line and fleet board
    measured and not built. Neither route is sound (a floor-side walk disagrees with the
    scanner; on this tree a dated `wrapscan` example counts 1 to a walk and 0 to
    `wrapscan`), so `tools/README.md` says both show ignore-file dates only.
  Slices 5 and 6 fold into the cold pass already owed at part (3). Only part (3), red when
  lapsed, is left.
- Full suite before each landing, four times: 3700 to 3726 tools tests OK, 761 instruments
  tests pass. Floor CI green on every pushed head it completed; two runs were cancelled
  by a newer push and their successors passed.

- **A hand-up landed at the close** (PR 146, filed 14:17 UTC by a private child's session
  while this run worked, found by `ccclose`; read for names first: none): `320/980`,
  `ccfleet`'s review drain and fleet sweep need one load, heat and pace governor. Queued,
  not built.

## Found

- `pointerscan` reports 17 queue-state findings on `160` items whose state glyph is 🎯
  while the title says a pass is queued. They predate this run and were left as found.

## Why the run stopped

**Economics.** The one buildable item left is `110/060` part (3), which makes a lapsed
deferment date red, and so changes the build of every child at `floor.yml@main`. It earns a
fresh session's full context and the cold pass owed at that step. The rest of the board's
open items are choices waiting on the principal ("which side moves", "for the ruling
round").

## Left open

- `110/060` part (3), for any session.
- Reviews `160/1920` and `160/1930`, queued for the next drain by default.
