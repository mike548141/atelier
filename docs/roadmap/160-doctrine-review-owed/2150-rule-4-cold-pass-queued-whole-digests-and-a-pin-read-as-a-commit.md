- [ ] ⏳ **Rule-4 cold pass queued: `leakscan` compares a binary's whole digest, and the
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
