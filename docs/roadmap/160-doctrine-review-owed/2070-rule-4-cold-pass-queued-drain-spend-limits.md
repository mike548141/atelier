- [ ] ⏳ **Rule-4 cold pass queued: the review drain's spend limits (`210/840`):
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
