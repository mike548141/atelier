- [ ] ⏳ **Rule-4 cold pass queued: the floor's estate bullet now says to look in the
      estate root for access before asking the principal (`320/590`).** Authored
      2026-12-14 by queue run 4817868d (Opus 5.5), which queues this and neither briefs nor
      takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/PROPAGATION.md` (the *Estate resources* bullet)
      and `docs/build/templates/CLAUDE.md` (its stamped copy): the commit that closes
      `320/590`, up to and including the commit that lands this pointer.
      *The open sibling:* `160/1900` shares `PROPAGATION.md` and is briefed, and a brief pins
      its delta, so this is its own pass.
      *Intent record:* [`590-the-estate-resources-bullet-covers-facts-not-access-or-write-back.md`](../320-child-filed-findings-via-pointing-up/590-the-estate-resources-bullet-covers-facts-not-access-or-write-back.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1541-floor-look-in-the-root-before-asking-cold.md`](../../reviews/2026-12-20-1541-floor-look-in-the-root-before-asking-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `18500569`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `7b1aedc7`, which both closes `320/590` and lands this pointer. Queued,
        waiting on the principal's approval of the review tier; the held sibling is outside the
        tree.
      - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: the floor sentence: look in the estate root for access first
        - Commitment: every repo copies this sentence and acts on it
        - Worst failure: a session takes access it was not given
        - Why the floor misses it: the rule changes what a session may reach for, and no
          check reads that
