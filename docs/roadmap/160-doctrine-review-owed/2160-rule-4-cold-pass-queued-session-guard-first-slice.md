- [ ] ⏳ **Rule-4 cold pass queued: `sessionguard`, the hook that refuses kill-by-name, and
      the tokeniser it shares with `modelguard` (`320/990`, first slice).** Authored
      2026-12-14 by queue run 4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which
      queues this and neither briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/sessionguard.py`, `tools/guardengine.py`,
      `tools/guardstate.py`, `tools/commandwords.py`, `tools/modelguard.py`,
      `tools/test_sessionguard.py`, `tools/test_commandwords.py`: the commit that builds the
      first slice of `320/990`, up to and including the commit that lands this pointer.
      *Intent record:* [`990-hand-up-the-session-guard-is-the-houses-to-build.md`](../320-child-filed-findings-via-pointing-up/990-hand-up-the-session-guard-is-the-houses-to-build.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1431-sessionguard-kill-by-name-and-shared-tokeniser-cold.md`](../../reviews/2026-12-20-1431-sessionguard-kill-by-name-and-shared-tokeniser-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `5ab759a9`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `5f4d3d61` (the pointer commit `1d943f06` is board only). Queued,
        waiting on the principal's approval of the review tier; the held sibling is outside the
        tree.
