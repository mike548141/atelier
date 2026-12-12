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
