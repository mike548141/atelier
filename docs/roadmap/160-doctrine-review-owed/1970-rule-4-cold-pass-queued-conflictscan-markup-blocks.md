- [ ] ⏳ **Rule-4 cold pass queued: `conflictscan`'s tool-markup rule blocks
      (`320/780`).** `conflictscan` is a floor scanner every child runs on its
      hook and in CI, so turning a shape from advisory to blocking can red a
      child's next commit. The authoring session (session a8aa51a3,
      `atelier-50`, Opus 5.5, a headless work run started by the review drain
      session 3df9970b on the principal's 2026-11-30 pick, 2026-11-29 UTC)
      queues this and does not take it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/conflictscan.py`,
      `tools/test_conflictscan.py`, `tools/test_floor.py` (the three
      tool-markup tests), the conflictscan section of `tools/README.md`,
      `CHANGELOG.md` (the commit that closes `320/780`, on `main`,
      2026-11-29).
      *Intent record:*
      [`../320-child-filed-findings-via-pointing-up/780-the-tool-markup-advisory-goes-blocking-once-the-estate-is-clean.md`](../320-child-filed-findings-via-pointing-up/780-the-tool-markup-advisory-goes-blocking-once-the-estate-is-clean.md).
      *Questions for the pass:* is the estate probe sound evidence for the
      flip (31 repos at `-maxdepth 3`; a child kept elsewhere, or one whose
      advisory line was missing, would read as clean); does any path in the
      floor, `floorfleet` or a child's CI still treat a `tool-markup` finding
      as advisory; is keeping the advisory count line at a constant 0 right,
      or should the registry stop calling `conflictscan` a count-carrier.
      *Test evidence at authoring:* `tools/test_conflictscan.py` (92 tests),
      the conflictscan, markup, count and advisory tests of
      `tools/test_floor.py` (37), and `conflictscan.py --selftest` passed,
      niced, under heavy load.
      - [ ] ⏳ **Review:** brief [`2026-11-29-2106-conflictscan-markup-blocks-cold.md`](../../reviews/2026-11-29-2106-conflictscan-markup-blocks-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by an Opus subagent of headless work-run session ae8b85f3-fb57-4f98-9d34-2f3b979e2179 for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      🔀 2026-12-13 (queue run 7191800f): `⏳` put on the state line. The pass is
      briefed and has not run, so the index owed it in the review count and left
      it out. No other word changed.
      - **Review bar:** not-owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: conflictscan blocks tool markup
        - Caught by: too tight blocks a commit loudly, and a case that should block has a
          test that fails when it passes
