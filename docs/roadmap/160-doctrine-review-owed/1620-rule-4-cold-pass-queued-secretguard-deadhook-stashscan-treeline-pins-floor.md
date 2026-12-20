- [ ] ⏳ **Rule-4 cold pass queued: `secretguard`, `deadhook`, `stashscan`,
      `treeline` and `pins.py --floor` (`450/010` rows 6–10).** A hook that
      denies Bash commands, a line every child's floor run now prints, and a
      new verdict mode on the pin tool, built by workers of session
      84b7932e (Opus 5.5, principal-opened, 2026-11-18), which queues this
      and does not take it or brief it.
      *Tier:* the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/secretguard.py`,
      `tools/test_secretguard.py`, `tools/deadhook.py`,
      `tools/test_deadhook.py`, `commands/install-hook.md`,
      `tools/stashscan.py`, `tools/test_stashscan.py`, `tools/treeline.py`,
      `tools/test_treeline.py`, `tools/floor.py`, `tools/pins.py`,
      `tools/test_pins.py`, `docs/method/CONCURRENCY.md`,
      `docs/method/GUARDS.md`, `tools/README.md`, `CHANGELOG.md` (commits
      `262658e0`, `cdfadc75`, `ef4972e6`, `603378f4`, on `main`,
      2026-11-18).
      *Intent record:*
      [`../450-one-home-and-one-command-prefix-mike-commissioned/010-one-command-prefix-and-the-homing-sweep.md`](../450-one-home-and-one-command-prefix-mike-commissioned/010-one-command-prefix-and-the-homing-sweep.md).
      No brief yet: a brief-writer that is not session 84b7932e writes it.
      **Drain priority: low (principal, 2026-11-18).**
      - [~] ⏳ **Review:** brief [`2026-11-29-1934-secretguard-deadhook-stashscan-treeline-pins-floor-cold.md`](../../reviews/2026-11-29-1934-secretguard-deadhook-stashscan-treeline-pins-floor-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by a subagent worker of headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d
        for the 2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - [~] **Claimed 2026-12-20T14:36Z** for the 2026-12-21 NZDT weekly drain, under the principal's
        drain order of 2026-12-20 ~23:30 NZDT, verbatim: *"Start with one review at a time for now
        but we will ramp that up shortly I think"* (widened about 00:10 NZDT; those words are in the
        drain's private record). That order is the approval of the review tier this item and its
        brief wait on. Orchestrator: headless Opus 5.5 session 9dc87997, started for this pass by
        drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3; it is a rule-4 off-tier orchestrator,
        holds the context partition, commits the records and forms no finding and writes no
        severity. Neither it nor the drain session wrote the brief or the delta, and neither was
        started by a barred session (8a554ca5, 84b7932e). Reviewer: one fresh Fable subagent (the
        newest version; its exact model id goes in the verdict as it reports it). The held sibling
        is outside the repo (it was never committed) and is released only after act 1 is committed.
