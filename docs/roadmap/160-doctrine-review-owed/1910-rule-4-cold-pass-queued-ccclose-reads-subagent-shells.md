- [ ] ⏳ **Rule-4 cold pass queued: `ccclose` counts a subagent's background shells, and
      the dispatch rules say a worker's wait must be able to end (`210/690`).** The
      authoring session (a2097e54, `atelier-b2`, Opus 5.5, principal-opened by
      `/atelier:work run`, whose Sonnet worker wrote it) queues this and neither briefs nor
      takes it.
      *Tier:* Fable, the principal-named review tier, checked at selection; it runs only on
      his approval (the general Fable hold), at the next drain by default (`460/060`).
      *Pass type:* code and doctrine, per `method/REVIEW.md` rule 4: a close check every
      session trusts to say nothing it launched is still running, and a bound every
      dispatch carries.
      *Delta, scoped to paths:* `instruments/ccclose`, `instruments/ccclose.test.js`,
      `instruments/ccclose.design.md`, `instruments/man/ccclose.1`,
      `docs/method/CONCURRENCY.md`, `docs/method/session-open/dispatch-brief.md`,
      `CHANGELOG.md`: every commit on `main` after `6051b8a8` up to and including the
      commit that lands this pointer.
      *Intent record:*
      [`../210-instruments-open-features/690-worker-background-waits-never-end-and-ccclose-misses-them.md`](../210-instruments-open-features/690-worker-background-waits-never-end-and-ccclose-misses-them.md).
      - [ ] ⏳ **Review:** brief [`2026-11-29-1941-ccclose-subagent-shells-cold.md`](../../reviews/2026-11-29-1941-ccclose-subagent-shells-cold.md) — BRIEF ONLY, not yet run.
        - 🎯 **Not owed, for Mike** (bar check before the drain ending 2026-11-29 23:00 UTC,
          drain session 90038f6a, on the principal's order to check each brief against
          `REVIEW.md`'s bar first): its intent record answers the bar's three questions, but when it was queued (2026-11-27 UTC) it changed `ccclose` check 15 while `160/1710`, which covers check 15, was still unbriefed, so under *One open pass per subject* it should have widened `160/1710`'s delta instead of opening a second pointer. Not run in that drain; the principal rules
          whether it runs, joins another pass, or closes.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
