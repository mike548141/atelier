- [~] ⏳ **Rule-4 cold pass queued: `leakscan` compares a binary's whole digest, and the
      floor workflow reads the trust list at a pin resolved as a commit (`350/020`, 1 and
      2).** Authored 2026-12-14 by queue run 4817868d (Opus 5.5 orchestrating a Sonnet 5.5
      worker), which queues this and neither briefs nor takes it. Owed reviews run in the
      next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/leakscan.py`, `tools/test_leakscan.py`,
      `.github/workflows/floor.yml`, `tools/test_templates.py`: the commits that fix
      `350/020` numbers 1 and 2, up to and including the commit that lands this pointer.
      *Intent record:* [`020-fix-the-checks-that-compare-less-than-they-claim.md`](../350-verification-must-be-exact-not-probable-mike-comm/020-fix-the-checks-that-compare-less-than-they-claim.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1420-leakscan-whole-digest-and-trust-pin-as-commit-cold.md`](../../reviews/2026-12-20-1420-leakscan-whole-digest-and-trust-pin-as-commit-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `88170952`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `6f7f893f` (the pointer commit `75fb96a9` is board only). Queued,
        waiting on the principal's approval of the review tier; the held sibling is outside the
        tree.
      - [~] **Claimed 2026-12-27T15:18Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session 8e113ca2, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (88170952, 4817868d, 5ec7b52c). Reviewer: one fresh Fable subagent (the
        newest version; its exact model id goes in the verdict as it reports it). The held
        sibling is outside the repo (it was never committed) and is released only after act 1
        is committed.
