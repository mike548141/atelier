- [~] ⏳ **Rule-4 cold pass queued: the one list a reviewer works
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
      - [~] **Claimed 2026-12-27T12:46Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session be3e8749, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (9ee8a99c, 4817868d, 5ec7b52c). Reviewer: one fresh Fable subagent (the
        newest version; its exact model id goes in the verdict as it reports it). The held
        sibling is outside the repo (it was never committed) and is released only after act 1
        is committed.
