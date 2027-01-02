- [ ] ⏳ **Rule-4 cold pass queued: `ccclose`'s check for a startup, login or cron item a
      session left, and the command cutter it shares with check 15 (`210/670`, leg 2).** Authored
      2026-12-14 by queue run 4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which
      queues this and neither briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccclose`, `instruments/ccclose.test.js`,
      `instruments/ccclose.design.md`: the commit that builds leg 2 of `210/670`, up to and
      including the commit that lands this pointer. Widened 2026-12-14: also
      `instruments/man/ccclose.1` and the lines of `instruments/ccclose` that read an encrypted
      archive file, in the commits that build `210/020`; the reader itself is `160/2240`.
      *Intent record:* [`670-a-watcher-that-wakes-sessions-a-usage-limit-stopped.md`](../210-instruments-open-features/670-a-watcher-that-wakes-sessions-a-usage-limit-stopped.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1503-ccclose-startup-and-cron-check-cold.md`](../../reviews/2026-12-20-1503-ccclose-startup-and-cron-check-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `f60c38a8`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `93afa05e`, and the `ccclose` lines of `da7c3036` and `d2c36bee` (the
        pointer commits `64ff241a` and `cc620409` are board only). Queued, waiting on the
        principal's approval of the review tier; the held sibling is outside the tree.
      - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: ccclose finding a startup or cron item left behind
        - Commitment: his rule that nothing is left starting by itself
        - Worst failure: an item is left and the close says none
        - Why the floor misses it: the next sign is the item running weeks later
