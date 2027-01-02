- [ ] 🎯 **Rule-4 cold pass queued: one helper resolves `../<sibling>` from a worktree and from group folders (`320/180`, `320/660`, tools half).** The authoring session (a
      principal-opened Opus 5.5 queue run, session d0ca5d24, 2026-11-09 UTC,
      which dispatched the worker that wrote it) queues this and does not
      take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/estate.py`, `tools/test_estate.py`, `tools/pathscan.py`, `tools/linkscan.py`, `tools/pins.py`, `tools/floorfleet.py`, `tools/signfleet.py`, `tools/README.md` — the commit that lands `tools/estate.py`, on `main`.
      *Questions worth the pass's time:* whether a setting that is wrong but valid can make a real miss read as found; whether the worktree resolution can escape the operator's folder.
      *Intent record:* `320/180`, `320/660`.
      📝 BRIEF WRITTEN 2026-11-14 by session cdb0c296 (Opus 5.5), a headless
      brief-writer started by an estate health sweep, orchestrator session
      58027096: `docs/reviews/2026-11-14-0227-estate-helper-sibling-resolution-cold.md`,
      with its `.deferred.md` sibling. Neither session may run the pass. Review NOT
      run. The pass waits for a criterion-passing cold Fable session and the
      principal's explicit permission for Fable work.
      🔒 2026-11-22T22:48Z: claimed for the Fable pass by a headless per-pass
      orchestrator, session 5bb9889e (Opus 5.5, rule-4 off-tier orchestrator:
      it holds the partition and forms no finding), started by drain session
      eca14b23; the reviewer is a Fable 5.1 subagent, tier checked at
      selection. Neither is barred by the brief. The approval this item waits
      for is his drain order of 2026-11-23, verbatim: *"Start a fable drain or
      whatever it is called now. Target 100% of weekly budget by 11.30am NZT
      todat"*. The held-back sibling is partitioned out of the review tree
      until act 1 is committed.
      ✅ PASS RAN 2026-11-22T23:28Z: **PASS-WITH-FINDINGS, 0 MAJOR, 1 MODERATE, 6 minor,
      6 note** (SB1–SB13; SB12 and SB13 formed at reconcile), by the Fable 5.1
      reviewer under orchestrator 5bb9889e; act 1, reconcile, folded sibling
      and review log in
      `docs/reviews/2026-11-14-0227-estate-helper-sibling-resolution-cold.md`.
      No MAJOR stands. The `..` half of `320/180` closes as claimed; the
      group-folder half of `320/660` rests on an existence rule wider than its
      stated residual.
      🎯 **Owed ask, the principal's (rule 3), recorded under his drain
      ruling of 2026-11-02 not to be asked mid-drain:** SB1 (MODERATE). With
      the estate-root setting on, every non-hidden, non-repo folder under the
      root counts as a group folder, so a stale copy there (an archive, a
      parent one level too high) makes a missing reference read as found,
      and a link that is dead for every reader passes under an `outside-root`
      marker. It is opt-in and unset by default, which is why it is not
      MAJOR. Options: (a) adopt the reviewer's counsel: a group folder must
      hold at least one repo, a landing counts only when its first part is a
      repo, and two same-named repos in two groups are reported as
      ambiguous; (b) keep the rule and name the class in the residual only;
      (c) withdraw group-folder landings until the child half of `320/660`
      is designed. Recommendation: (a), since it keeps the feature and
      closes the false "found".
      *Routing:* SB2–SB4, SB8, SB12, SB13 are text and residual corrections;
      SB5 one meaning for the setting across `estate.py` and `ccclose`; SB6
      three missing tests; SB7, SB9 the `pins` funnel count and stderr
      quoting. These are queue-run work once SB1 is ruled, since they touch
      the same scanners. SB10 and SB11 are counsel for when the child half of
      `320/660` is designed. Nothing applied.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): SB2 SB3 SB4 SB5 SB6 SB7
        SB8 SB9 SB11 SB12 SB13 — `estate.py` names the `--separate-git-dir` case (SB2),
        states the cost as two git runs per root and when `linkscan` pays them (SB3), and
        separates its "estate root" from `PROPAGATION.md`'s (SB11); every `--help`, the
        `pathscan` docstring and the README name both carriers (SB4); `ccclose` reads the
        setting as `estate.py` does, both carriers and the group folders, in one stated
        copy with a test, and its and `ccopen`'s man pages say so (SB5); three tests pin
        the single climb, the file and docs anchors and the cache key, each failing under
        its mutation (SB6); the `pins` funnel counts each repo once (SB7); the
        ignored-path disagreement is named in `estate.py` and on `320/180` (SB8); folder
        names on `pins`'s stderr cannot forge a line (SB9); `pins` takes its group-folder
        test from `estate.is_group_folder` (SB12); the two `main_checkout` wrappers name
        their behaviour change (SB13). No re-check owed: the pass returned no MAJOR
        (`320/1290`).
      - Not built 2026-12-20: SB1 and SB10, choices as sorted. Left open inside SB5: which
        of the other `--git-common-dir` readers want the main checkout, which the verdict
        left to the applier and the text does not settle.
      - 🚩 Flagged 2026-12-20 by the run that landed it (b961d970): SB5 was sorted by
        420/060 as a **choice**, not a repair, and the worker built its `ccclose` half
        anyway (`fe56642e`: `ccclose` now reads `ATELIER_ESTATE_ROOT` as `estate.py`
        does, which widens where it looks for an atelier checkout). It newly blocks
        nothing, but it sits outside the 2026-12-15 approval. 🎯 Owed ask: keep it, or
        revert the SB5 half of `fe56642e`.
