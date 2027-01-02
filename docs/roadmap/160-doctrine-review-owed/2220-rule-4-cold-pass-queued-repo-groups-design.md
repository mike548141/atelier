- [ ] ⏳ **Rule-4 cold pass queued: the design that lets one primary repo hold the record
      for its satellite repos (`320/960`, `390/010`).** Authored 2026-12-14 by queue run
      4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which queues this and neither
      briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* design cold pass, per `method/REVIEW.md` rule 4, before any slice is built.
      *Delta, scoped to paths:* `docs/decisions/2026-12-14-1331-repo-groups-design.md`: the
      commit that adds it, up to and including the commit that lands this pointer.
      *Intent record:* [`960-a-primary-repo-cannot-hold-the-record-for-satellite-repos.md`](../320-child-filed-findings-via-pointing-up/960-a-primary-repo-cannot-hold-the-record-for-satellite-repos.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1556-repo-groups-design-cold.md`](../../reviews/2026-12-20-1556-repo-groups-design-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `0b3ce229`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta: the design as it stands at HEAD, from `7aa2b450` (adds it) through `77b6b868` (a
        correction landed after this pointer). Queued, waiting on the principal's approval of the
        review tier; the held sibling is outside the tree.
      - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: the repo-groups design
        - Commitment: every grouped repo's records will follow it
        - Worst failure: a repo's record is joined to the wrong home
        - Why the floor misses it: no test reads a design
