- [~] ⏳ **Rule-4 cold re-check queued: the fixes for two MAJOR findings, how a guard's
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
      - [~] **Claimed 2026-12-27T21:35Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. The drain queued
        the pass as `160/1510`; the brief names this item as its one open pointer, so the claim
        sits here. Orchestrator: headless Opus 5.5 session 1b788f2c, started for this pass by
        drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator,
        holds the context partition, commits the records, forms no finding and writes no
        severity. Neither it nor the drain session wrote the brief or the delta, and neither was
        started by a barred session (the brief-writer `5d650dc6`, its starter `5ec7b52c`, queue
        run `4817868d` with its worker, queue run `78ca9153` with its worker). Reviewer: one fresh
        Fable subagent (the newest version; its exact model id goes in the verdict as it reports
        it). The held sibling is outside the repo (never committed) and is released only after
        act 1 is committed.
