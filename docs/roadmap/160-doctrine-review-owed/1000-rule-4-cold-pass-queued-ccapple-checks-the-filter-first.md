- [ ] **Rule-4 cold pass queued: `ccapple` checks the filter before it
      looks for a store (`210/340`).** `ccapple` reads the principal's
      Apple stores and its exit status is what a caller branches on, so the
      authoring session (a principal-opened Opus 5.5 queue run, session
      deeac927, 2026-11-03, which dispatched the Sonnet worker that wrote
      the code) queues this and does not take it. `ccapple`'s own first
      cold pass, `160/989`, is still queued; one session may take both.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccapple`,
      `instruments/test_ccapple.py`, `instruments/man/ccapple.1`,
      `CHANGELOG.md` (the commit that closes `210/340`, on `main`,
      2026-11-03).
      *Intent record:*
      [`../210-instruments-open-features/340-ccapple-checks-the-store-before-the-filter.md`](../210-instruments-open-features/340-ccapple-checks-the-store-before-the-filter.md).
      📝 BRIEF WRITTEN 2026-11-09 by session 84e3aa7f (Opus 5.5), a headless
      brief-writer started by coordinating session 74f2b8cd:
      `docs/reviews/2026-11-09-0126-ccapple-filter-first-cold.md`, with its
      `.deferred.md` sibling. Neither session may run the pass. Review NOT
      run. The pass waits for a criterion-passing cold Fable session and the
      principal's explicit permission for Fable work.
      🔒 CLAIMED 2026-11-15T21:29Z UTC for the cold pass, in Mike's weekly Fable drain (his
      `/fable-drain` order, 2026-11-16 06:53 NZDT; approval lapses at the reset,
      2026-11-15 23:00 UTC). Orchestrator: a headless Opus 5.5 session started by drain
      session 21a271a5, a rule-4 off-tier orchestrator that holds the context partition,
      forms no finding and writes no severity. Reviewer: Fable 5.1, tier checked at
      selection, spawned by that orchestrator. Neither is a barred session (deeac927 and
      what it started, 84e3aa7f, 74f2b8cd). The sibling is held out of the worktree until
      act 1 is committed. The item's "waits for the principal's explicit permission for
      Fable work" is met by that drain order.
      ✅ PASS RAN 2026-11-15 UTC (Fable 5.1 reviewer, act 1 `15cb5d42`, act 2 folded with the
      sibling): **PASS-WITH-FINDINGS — 0 MAJOR, 1 MODERATE, 1 minor, 3 notes** (`CA1`–`CA5`,
      verdict in the brief). No standing MAJOR. The gate holds: on every path through `main()` the
      filter check runs before any store is resolved, and the new tests go red when it is removed.
      🎯 **The principal's to rule (rule 3: recorded, nothing applied):** `CA1` MODERATE first:
      the changelog, commit body and intent record say a search with a filter but no store exits
      1, and the manual promises exit 1 for a missing or privacy-locked store, but `contacts` and
      `reminders` exit 0 with "(no matches)", so a session without Full Disk Access is told a
      person or reminder does not exist. *Owed ask, in plain words:* should every subcommand
      treat "no store found" as an error (exit 1, as the manual already says), or should the
      manual and changelog name the two exceptions? *Recommendation:* make it an error for all
      seven and extend the exit-1 test to them. Then `CA2` minor (each filter list written twice),
      notes `CA3` (no catch-all for a new subcommand), `CA4` (a stale test docstring) and `CA5`
      (a test pins the word "store", not the behaviour), each with counsel in the verdict.
      *Routing:* fixes land in atelier (`instruments/ccapple`, its test, its man page,
      `CHANGELOG.md`); `CA1`'s behaviour fix may ride `160/989`, the whole-instrument pass.
      ✅ **2026-12-02, Mike's ruling on `AX5`, `AX6` (with `CA1` of `160/1000`) and `AX7`:** asked
      through the decision device whether the port that landed `210/780` answers them, his
      pick, verbatim: *"Yes, answered (Recommended)"* (option text: *"The three count as
      answered by the port. The queued review checks the fixes are right. The other open
      findings from those reviews still wait on you."*). So these three are answered by
      that change, and `160/2020` checks the fixes rather than re-deriving the faults. Every
      other finding here still waits on his ruling. Recorded by a session in a private child
      that put the question; it wrote none of the code.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15), in `instruments/ccapple` and its
        test: CA2 (one table, `FILTERS`, read by the check before any store is looked for and by
        each search function), CA3 (a subcommand with no row there is refused, and one wired to
        no search is an error; the tests take the list of subcommands from the parser), CA4 (the
        test file says which tests run the script and how each is kept off the real stores),
        CA5 (the test looks for the store error's own words). No re-check owed: the pass
        returned no MAJOR (`320/1290`).
      - Noted 2026-12-27 UTC, queue run 79165f65: no decision of the principal's is left here,
        so the 🎯 is off the state line (the board's legend keeps it for a ruling that is owed).
        Owed: no re-check, since the pass returned no MAJOR (`320/1290`).
        `CA1` is answered (2026-12-02), but the later
        review on `160/2020` found that fix partial; its repair is there.
