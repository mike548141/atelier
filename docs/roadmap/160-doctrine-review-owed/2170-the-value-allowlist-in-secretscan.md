- [ ] ⏳ **Rule-4 cold pass queued: `.secretscanvalues`, the digest that vouches for
      one value in `secretscan` (`320/140`).** Authored 2026-12-14 by queue run
      4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which queues this and
      neither briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/secretscan.py`, `tools/allowmarker.py`,
      `tools/test_secretscan.py`, `tools/test_allowmarker.py`:
      the commit that builds `320/140`, up to and including the commit that
      lands this pointer.
      *Intent record:* [`140-secretscan-has-no-suppression-unit-for-generated-json.md`](../320-child-filed-findings-via-pointing-up/140-secretscan-has-no-suppression-unit-for-generated-json.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1453-secretscan-vouched-value-digest-cold.md`](../../reviews/2026-12-20-1453-secretscan-vouched-value-digest-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `e7ac7b76`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `ba7cb05a` (the pointer commit `b1516080` is board only); the brief also
        takes in the README spec, the `floor.py` refusal and the `GUARDS.md` rows from the same
        commit. Queued, waiting on the principal's approval of the review tier; the held sibling
        is outside the tree.
