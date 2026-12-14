- [ ] ⏳ **Rule-4 cold pass queued: the design that lets one primary repo hold the record
      for its satellite repos (`320/960`, `390/010`).** Authored 2026-12-14 by queue run
      4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which queues this and neither
      briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* design cold pass, per `method/REVIEW.md` rule 4, before any slice is built.
      *Delta, scoped to paths:* `docs/decisions/2026-12-14-1331-repo-groups-design.md`: the
      commit that adds it, up to and including the commit that lands this pointer.
      *Intent record:* [`960-a-primary-repo-cannot-hold-the-record-for-satellite-repos.md`](../320-child-filed-findings-via-pointing-up/960-a-primary-repo-cannot-hold-the-record-for-satellite-repos.md).
