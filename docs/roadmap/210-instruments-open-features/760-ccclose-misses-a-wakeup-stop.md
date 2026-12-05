- [x] 🔎 **`ccclose` reads a wakeup cancelled by `ScheduleWakeup` `stop: true` as still
      pending** `[S][tool]`. Found 2026-11-30 at a queue run's close (session 73f853c9).
      The run stopped its dynamic loop with `ScheduleWakeup` `{stop: true}`; the harness
      answered "Loop stopped — cancelled 1 pending wakeup(s)". A later `ccclose` still
      listed that wakeup as *"a schedule still pending … left on purpose?"*, leaving the
      close at ⚠️ with nothing left to do. **Owed:** in check 15 leg 4, a later
      `ScheduleWakeup` call with `stop: true` (or its "cancelled N pending wakeup(s)"
      result) ends every wakeup the session scheduled before it; a test beside the
      existing *check 15 leg 4* tests.

      ✅ **Done 2026-12-05 by queue run 3649656e (Sonnet 5.5 worker, Opus
      5.5 orchestrator).** In `instruments/ccclose` check 15 leg 4, a
      `ScheduleWakeup` call with `stop: true`, or one whose answer says it
      cancelled pending wakeups, ends every wakeup scheduled before it
      (read by call order, not time); one scheduled after still warns, and
      a stop that errored ends nothing. The stop call itself is no longer
      listed as a schedule. Test beside the leg 4 tests; man page and design
      doc updated. Its cold pass widens `160/1980`, the open pass on check 15.
