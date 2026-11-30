- [x] **Rule-4 cold pass queued: `ccclose` counts a subagent's background shells, and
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
      - [x] **Review:** brief [`2026-11-29-1941-ccclose-subagent-shells-cold.md`](../../reviews/2026-11-29-1941-ccclose-subagent-shells-cold.md) — WITHDRAWN, never run on its own: folded into `160/1710`.
        - **Not owed** (bar check before the drain ending 2026-11-29 23:00 UTC,
          drain session 90038f6a, on the principal's order to check each brief against
          `REVIEW.md`'s bar first): its intent record answers the bar's three questions, but when it was queued (2026-11-27 UTC) it changed `ccclose` check 15 while `160/1710`, which covers check 15, was still unbriefed, so under *One open pass per subject* it should have widened `160/1710`'s delta instead of opening a second pointer. Not run in that drain; the principal rules
          whether it runs, joins another pass, or closes.
        - ✅ **Mike ruled, 2026-11-30 ~01:15 UTC** (drain session 90038f6a, at its close, AskUserQuestion), his pick verbatim: *"Accept both (Recommended)"* (option text: *"Neither runs alone. 1910's subject goes to the 1710 review and 1940 closes as not owed. Saves two Fable reviews. Risk: 1940's change goes unreviewed unless something else turns up a reason."*). So this delta joins `160/1710`'s pass: that brief is held until it is widened to cover this delta, and nothing more is owed here.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
