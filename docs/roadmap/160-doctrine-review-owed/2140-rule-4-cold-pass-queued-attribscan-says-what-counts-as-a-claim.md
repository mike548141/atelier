- [ ] ⏳ **Rule-4 cold pass queued: `attribscan` decides what counts as a claim and what
      counts as its evidence (`320/100`).** Authored 2026-12-14 by queue run 4817868d (Opus
      5.5 orchestrating a Sonnet 5.5 worker), which queues this and neither briefs nor takes
      it. Owed reviews run in the next drain; worth running before 2027-02-08, when the check
      is due to block.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/attribscan.py`, `tools/test_attribscan.py`,
      `tools/README.md`: the commits that raise its precision, up to and including the commit
      that lands this pointer.
      *Open sibling:* `160/1330`, the pass on the check as first built, has run and returned
      its verdict; its findings wait for the principal, and this delta is later work.
      *Intent record:* [`100-unquoted-attribution-is-invisible-to-quotescan-and-a-corroboration-for-070.md`](../320-child-filed-findings-via-pointing-up/100-unquoted-attribution-is-invisible-to-quotescan-and-a-corroboration-for-070.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1346-attribscan-claim-and-evidence-precision-cold.md`](../../reviews/2026-12-20-1346-attribscan-claim-and-evidence-precision-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `12cc1c6f`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `b43eb0bc` and `68de5a95` (the pointer commit `40902b81` is board only).
        Queued, waiting on the principal's approval of the review tier; the held sibling is
        outside the tree.
