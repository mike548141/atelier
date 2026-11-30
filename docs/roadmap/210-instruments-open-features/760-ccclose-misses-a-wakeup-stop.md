- [ ] 🔎 **`ccclose` reads a wakeup cancelled by `ScheduleWakeup` `stop: true` as still
      pending** `[S][tool]`. Found 2026-11-30 at a queue run's close (session 73f853c9).
      The run stopped its dynamic loop with `ScheduleWakeup` `{stop: true}`; the harness
      answered "Loop stopped — cancelled 1 pending wakeup(s)". A later `ccclose` still
      listed that wakeup as *"a schedule still pending … left on purpose?"*, leaving the
      close at ⚠️ with nothing left to do. **Owed:** in check 15 leg 4, a later
      `ScheduleWakeup` call with `stop: true` (or its "cancelled N pending wakeup(s)"
      result) ends every wakeup the session scheduled before it; a test beside the
      existing *check 15 leg 4* tests.
