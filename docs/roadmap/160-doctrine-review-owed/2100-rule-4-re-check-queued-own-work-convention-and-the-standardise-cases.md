- [ ] ⏳ **Rule-4 cold re-check queued: the fixes for two MAJOR findings, how a guard's
      own-work convention is held (`GW1`) and how a standardise run tells a one-file board
      from no board (`TS1`).** Authored 2026-12-14 by queue run 4817868d (Opus 5.5
      orchestrating an Opus 5.5 worker), which queues this and neither briefs nor takes it.
      Owed reviews run in the next drain.
      *Scope:* one pass, scoped to the two fixes (`method/REVIEW.md` § *When a finding is
      fixed before use, and when fixes earn a re-check*). The findings still owed on
      `160/1510` and `160/1690` are not in it.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/GUARDS.md` § *Where a guard recognises its own
      work by a convention*, `docs/build/REPO-STANDARD.md`, `skills/repo/create.md`,
      `skills/fleet/adopt-prompt.md`, `skills/fleet/worker-prompt.md`,
      `skills/fleet/sweep.md`, `CHANGELOG.md`: every commit on `main` after `0631eff1` up to
      and including the commit that lands this pointer.
      *The open sibling:* `160/1620` shares `GUARDS.md` and is briefed, and a brief pins its
      delta, so this is its own pass.
      *Intent records:* the review bar's answers are at the end of `1690`;
      [`1510-rule-4-cold-pass-queued-guard-convention-and-point-of-use-wording.md`](1510-rule-4-cold-pass-queued-guard-convention-and-point-of-use-wording.md)
      and
      [`1690-rule-4-cold-pass-queued-template-scaffolds-the-store-board.md`](1690-rule-4-cold-pass-queued-template-scaffolds-the-store-board.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.md`](../../reviews/2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `5d650dc6`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        One pass for the re-check `160/1510` and `160/1690` owe. Queued, waiting on the
        principal's approval of the review tier; the held sibling is outside the tree.
