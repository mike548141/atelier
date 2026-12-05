- [~] 🔎 **`ccclose` reads a wakeup cancelled by `ScheduleWakeup` `stop: true` as still
      pending** `[S][tool]`. Found 2026-11-30 at a queue run's close (session 73f853c9).
      The run stopped its dynamic loop with `ScheduleWakeup` `{stop: true}`; the harness
      answered "Loop stopped — cancelled 1 pending wakeup(s)". A later `ccclose` still
      listed that wakeup as *"a schedule still pending … left on purpose?"*, leaving the
      close at ⚠️ with nothing left to do. **Owed:** in check 15 leg 4, a later
      `ScheduleWakeup` call with `stop: true` (or its "cancelled N pending wakeup(s)"
      result) ends every wakeup the session scheduled before it; a test beside the
      existing *check 15 leg 4* tests.

      🔒 CLAIMED 2026-12-05T13:56Z (claimed 2026-12-05-1356, wt:
      atelier-qr-3649-ccclose) by queue run 3649656e: the check 15 leg 4 fix
      and its test.
