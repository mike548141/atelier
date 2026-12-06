# 2026-12-06 09:47 UTC — a review drain: two stale claims released, one hand-up

**Session:** `c0427b32`, Claude Opus 5.5, a drain session started by the
principal with `/atelier:review run`. No review ran in this repo.

## What was done

- **Stale claims released** (`1ff86b89`): `160/1570` and `160/1600` still
  showed the previous drain's claims. Its record said both were released, but
  the release never reached the board, so the review queue skipped two owed
  passes. Both are owed again.
- **The cause reported**: `320/1080`, landed from PR #161 by queue run
  `862b74c2`. A cut-off pass's un-claim leaves the board's claim line in place.

## Open

- `160/1570` and `160/1600` wait, with the other briefed passes here, for a
  drain the principal orders. `160/1710` still needs its re-brief first.
