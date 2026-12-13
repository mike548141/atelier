# 2026-12-12 08:20 UTC — a review drain can be held to a spend limit

**Session:** `f19ce704` (messaging name `atelier-4e`), Claude Opus 5.5, opened by the
principal with the request quoted on `210/840`. No review-tier model ran and no review was
started. `cclive` showed no other session live.

## What was done

- **`210/840`, filed and closed:** `ccfleet drain --limit weekly=20%`, `weekly-to=85%` or
  `usd=50`; `--at-limit within` or `finish`; `--limit-fresh`; the live `<kit_dir>/limits`
  file; exit 6; and `ccfleet meter`. The builder's own calls are listed on the item.
- **Found on the way:** `claude -p "/usage"` prints the weekly meter from a script. It calls
  no model and reported US$0. Drains until now read the meter from a browser page, a
  screenshot, or this command by hand.
- **A bug the new tests caught before landing:** the meter was re-read when the number of
  running passes changed. With one pass at a time that number is 0 at every check, so the
  limit never bit and all ten test passes ran. It now counts passes started as well.
- **Skills:** `review run` maps the principal's words to the flags; `review plan` shows where
  the amount falls in the ranking.
- **`320/980`** notes which part of its governor this builds and what is still owed.

- **Hand-ups landed, late:** PRs #162 (`320/1090` to `320/1120`) and #163 (`320/1130`) were
  open when this session started, and `CLAUDE.md` makes landing one the first act. This
  session saw them and did not; it landed both at its close, as filed, with only the
  generated index rebuilt. None of the five is fixed.
- **Interrupted:** power and internet went down overnight after the push (`88e8b129`).
  Nothing was lost; CI was confirmed green on the 13th (UTC).

## Checked

- Against the real meter with an empty queue and nothing to start: a 20% limit opened at
  0% used, and a `weekly-to=30%` limit refused to start at a reading of 34%, exit 6.
- **Not checked:** a real drain under a limit. None is approved. How far the meter lags
  behind a pass that has just ended is not measured.

## Open

- `160/2070`: the cold pass on this, queued for the next drain. This session may neither
  brief nor run it.
- `320/980`: the load and heat governor, the taper to a target time, and limits on a fleet
  sweep.
