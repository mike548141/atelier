- [~] 🔎 **A standing sweep config cannot hold its budget reset: `reset_utc`
      takes one fixed time** `[S][tool]`. Relayed 2026-12-05 by a private repo's
      session working for the principal, found while setting a sweep to run one
      job at a time. Filed 2026-12-05 by session bb956ba7.

      `sweep.md` step 5 says a drive "stops starting jobs at the config's
      `reset_utc`, as a drain does". A drain's config is generated per run, so
      its reset is always the next one. A sweep's config is standing, and
      `ccfleet` accepts only `"YYYY-MM-DDTHH:MM"` (checked at load,
      `instruments/ccfleet` around line 487). So an adopter has two wrong
      choices: leave it unset, and a sweep runs on past the weekly reset; or
      set a date, and every sweep after that date starts nothing.
      **Fix, one of:** (1) `ccfleet` accepts a weekly form (for example a
      weekday and a UTC time) and works out the next reset itself, for drive
      and drain alike; (2) `sweep.md` step 4 has the orchestrator pass that
      run's reset at launch (a flag, or a per-run copy of the config). (1)
      fixes it once for every caller, as `490` asks; (2) is a second copy of
      the drain generator's date logic.
      **Done means:** a standing config stops a sweep at each week's reset
      without an edit, with a test across a reset boundary.
