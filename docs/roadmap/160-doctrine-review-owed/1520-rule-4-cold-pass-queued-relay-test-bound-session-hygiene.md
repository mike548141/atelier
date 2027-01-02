- [ ] ⏳ **Rule-4 cold pass queued: a relayed ruling never overrides a direct
      order (`CONCURRENCY.md`, `320/740`), a worker's test runs are bounded
      (`CONCURRENCY.md` and the dispatch brief, `180/200`), and session
      hygiene's item 1 reworded so its lead-in carries the rule
      (`ECONOMICS.md`, `270/050`).** The authoring session (queue run
      78ca9153, Opus 5.5, principal-opened, 2026-11-16 UTC, which dispatched
      the worker that wrote them) queues this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection; the
      pass waits for his explicit permission for Fable work.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/CONCURRENCY.md` (§ *What the
      channel carries*, the new relay paragraph; § *Orchestrated queue runs*,
      the fixed-obligations sentence and the new test-run paragraph),
      `docs/method/session-open/dispatch-brief.md` (one bound line, one table
      row), `docs/method/ECONOMICS.md` (§ *Session hygiene* items 1 and 7):
      the commit that closes `320/740`, on `main`.
      *What to test hardest:* the test-run paragraph says the full suite is met
      "at the landing" by the orchestrator or CI, which `RECORD.md`'s
      full-suite bar before a push to `main` may not say; the relay rule's
      "pauses only if he says so" is the worker's reading of the incident; the
      skills' own bounds blocks (`fleet-sweep`, `review-drain`) do not carry
      the new line; the child template's copy of `ECONOMICS.md` is updated in
      a later commit of the same run.
      *Approval:* the principal, 2026-11-17 UTC, through the device at the
      authoring run's close, his pick verbatim: *"API credit if parity"*
      (option text: *"Run them on the API credit lane where a pass can match
      laptop quality; any that can't wait for the drain."*). So: on the API
      credit only, where the pass reaches laptop parity; a pass that cannot
      waits for his next weekly drain. The authoring run (78ca9153) neither
      briefs nor starts it.
      - [ ] ⏳ **Review:** brief [`2026-11-29-1929-relay-test-bound-session-hygiene-cold.md`](../../reviews/2026-11-29-1929-relay-test-bound-session-hygiene-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: a relay never overrides a direct order, and bounded test runs
        - Commitment: how every session weighs a peer's message against his order
        - Worst failure: a session follows a relay over his own words
        - Why the floor misses it: the rule binds in a session's judgement, where no check
          looks
