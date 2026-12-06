- [x] **Remove the retired-session-index grace once 2026-12-04 has passed.**
      Filed 2026-11-20 with `010/270`, which retired the one-file session
      index: the session log is `docs/sessions/`, one file per session, and
      the folder is the index. Children run atelier's tools from `main`, and
      most still keep a `docs/SESSIONS.md` until the health sweep retires it,
      so three things still accept the retired form. The 14-day span is the
      building run's pick, aligned with `010/250`'s date, not a ruling.
      1. `instruments/ccclose`, `RETIRED_INDEX_ACCEPTED_UNTIL = '2026-12-04'`
         (the first day it is refused): until then a commit to a kept index
         counts toward *Session record written*; from that day only a session
         file does. The code switches by itself; what is owed is removing the
         grace branch, the `todayUtc`/`CCCLOSE_TODAY` hook, the grace test and
         the man page and design-doc sentences that describe it.
      2. `tools/pathscan.py` `RECORDS_GLOBS`, `tools/coldsweep.py` `BARRED`
         and `tools/sizescan.py` `HOT_PATH_FILES` still name
         `docs/SESSIONS.md` (or `SESSIONS.md`), so a kept index stays a
         record, stays barred to a cold reviewer, and has a header hatch
         named. Remove each once no repo keeps one, not on the date: barring
         a file nobody has costs nothing, and lifting the bar early would let
         a cold reviewer read an unswept repo's log.
      **Owed, in order:** before the date, run `archivecut.py --plan`
      (read-only) in every child checkout and list which still keep
      `docs/SESSIONS.md` and whether each would pass its proof; that list
      goes to the principal before the cut-off, so a child whose closes start
      failing on the date is expected. Then remove (1), and (2) once the list
      is empty.

      ✅ **Part 1 done 2026-12-05 by queue run 3649656e (Sonnet 5.5
      worker):** the grace branch, `RETIRED_INDEX_ACCEPTED_UNTIL`,
      `todayUtc` and `CCCLOSE_TODAY` are gone from `instruments/ccclose`,
      with the man page and design-doc sentences; a window that wrote only
      the retired index fails check 5, as it has since the date.
      🚩 **The before-the-date list was never made.** Read on 2026-12-05,
      after the date: 11 children still keep `docs/SESSIONS.md`, so a close
      in any of them that writes only the index now fails check 5. The
      list goes to the principal in this run's report (count only here).
      **Still owed:** part 2, once no child keeps the index; the fleet sweep
      that retires each one is what empties the list.
      📏 **Part 2 is unblocked, measured 2026-12-06 (queue run 862b74c2):**
      every adopting child's remote default branch was read; none keeps
      `docs/SESSIONS.md` or `SESSIONS-ARCHIVE.md` except one archived repo
      that is never pushed to again. Re-claimed the same hour on the principal's word
      to finish work already started.

      ✅ **Part 2 done 2026-12-06 (queue run 862b74c2, `atelier-7d`, Opus 5.5 orchestrating Sonnet 5.5 workers, principal-opened by `/atelier:work run`):** `docs/SESSIONS.md` is out of
      `tools/pathscan.py` `RECORDS_GLOBS`, `tools/coldsweep.py` `BARRED` and
      `tools/sizescan.py` `HOT_PATH_FILES`, with tests pinning that it is no
      longer special; `docs/sessions/` stays a record and stays barred;
      `archivecut` still cuts a late adopter's index. Full suite green.
      review: not warranted — its worst failure (a child still keeping the
      index loses the bar) needs a child that keeps one, and none does: the
      condition was measured on every adopting child's remote, and a late
      adopter's index is cut by `skills/fleet/adopt-prompt.md` step 3 before
      it takes part in anything.
