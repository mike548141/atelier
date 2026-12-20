- [ ] ⏳ **Rule-4 cold pass queued: the one list a reviewer works
      through, and the lines a repo may add to it (`200/060`, `200/080`).** Authored
      2026-12-14 by queue run 4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which
      queues this and neither briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code and doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/checklist.py`, `tools/test_checklist.py`,
      `tools/floor.py` (the `checklist` block, and the one `secretscan` flag
      `320/140` bars there), `skills/review/brief.md`: the commit that builds
      `200/060`, up to and including the commit that lands this pointer.
      *Intent record:* [`060-two-layer-acceptance-criteria-one-verification.md`](../200-anti-slop-invariant-registry-promote-rec/060-two-layer-acceptance-criteria-one-verification.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1513-one-review-checklist-and-a-repos-own-lines-cold.md`](../../reviews/2026-12-20-1513-one-review-checklist-and-a-repos-own-lines-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `9ee8a99c`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `f8f1da65`, and the `tools/floor.py` refusal of `ba7cb05a` the pointer
        names (the pointer commits `7b1aedc7` and `e42459cc` are board only). Queued, waiting on
        the principal's approval of the review tier; the held sibling is outside the tree.
