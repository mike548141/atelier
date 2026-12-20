- [~] **Rule-4 cold pass queued: the review drain's spend limits (`210/840`):
      `ccfleet drain --limit`, `--at-limit`, `--limit-fresh`, the live `limits` file
      and `ccfleet meter`.**
      The authoring session (f19ce704, `atelier-4e`, Opus 5.5) queues this and neither
      briefs nor takes it. Owed reviews run in the next drain. `160/2060` shares
      `ccfleet`, `run.md` and the man page, but is briefed and pinned, so it is not
      widened.
      *Tier:* the principal-named review tier, checked at selection.
      *Pass type:* code and contract cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccfleet`, `instruments/test_ccfleet.py`,
      `instruments/man/ccfleet.1`, `instruments/README.md`,
      `instruments/ccfleet.example.json`, `skills/review/run.md`,
      `skills/review/plan.md` and `CHANGELOG.md`: the commits that close `210/840`, up
      to and including the commit that lands this pointer, on `main`.
      *Intent record:*
      [`../210-instruments-open-features/840-a-review-drain-held-to-a-spend-limit.md`](../210-instruments-open-features/840-a-review-drain-held-to-a-spend-limit.md).
      **Brief written 2026-12-13 UTC:**
      [`../../reviews/2026-12-13-0104-drain-spend-limits-cold.md`](../../reviews/2026-12-13-0104-drain-spend-limits-cold.md),
      covering `88e8b129` on the eight paths above (no later commit had touched them at
      `e8c7a990`), finding prefix `SL`. Its held-back sibling (1 set of the author's account,
      10 observations) is held user-local, outside the repo, every worktree and every
      scratchpad. Written by headless brief-writer `89c6a853` (Opus 5.5), started by a fleet
      health sweep (orchestrator `02141608`); neither wrote any part of the subject, and both
      are barred from running the pass. No pass run: queued, waiting on the principal's
      approval of the review tier.
      - [~] **Claimed 2026-12-20T12:47Z** for the 2026-12-21 NZDT weekly drain, under the principal's
        drain order of 2026-12-20 ~23:30 NZDT, verbatim: *"Start with one review at a time for now
        but we will ramp that up shortly I think"* (widened about 00:10 NZDT; those words are in the
        drain's private record). That order is the approval of the review tier this item and its
        brief wait on. Orchestrator: headless Opus 5.5 session 6f3f7f7e, started for this pass by
        drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3; it is a rule-4 off-tier orchestrator,
        holds the context partition, commits the records and forms no finding and writes no
        severity. Neither it nor the drain session wrote the brief or the delta, and neither was
        started by a barred session. Reviewer: one fresh Fable subagent (the newest version; its
        exact model id goes in the verdict as it reports it). The held sibling is outside the repo
        (it was never committed) and is released only after act 1 is committed.
