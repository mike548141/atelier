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
