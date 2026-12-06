- [x] 🔎 **A standing sweep config cannot hold its budget reset: `reset_utc`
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

      ✅ **Done 2026-12-06 (queue run 862b74c2, `atelier-7d`, Opus 5.5 orchestrating Sonnet 5.5 workers, principal-opened by `/atelier:work run`):** fix (1). `reset_utc` also takes
      `"weekly:<Day> HH:MM"` (UTC); one function, `resolve_reset` in
      `instruments/ccfleet`, works out the next reset at each load for drive,
      drain, pass and check; the launched list keys by the resolved reset; a
      driver hands its children its reset in `CCFLEET_RESET_AT` so a pass
      started a second before the reset does not read next week's. Tests:
      `WeeklyReset` across the boundary and week, month and year wraps;
      `test_ccfleet` 200, full suite green. An adopter's own drain-config
      generator, outside atelier, may hold a copy of the date logic (`490`).
      Commitment: an unattended sweep stopping at the
      weekly reset.
      Worst failure: a sweep runs into the new week's budget,
      or stops a week early or late.
      Why the floor misses it: it bites once a week at the boundary, and the tests pin the
      clock. review: queued, `160/2060`.
