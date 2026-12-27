- [~] ⏳ **Rule-4 cold re-check queued: `pointerscan` asks for a recognised fixed bound
      (`MB1`), and finds a briefed pass by its file (`BV1`, `RB1`).** Authored 2026-12-14 by
      queue run 4817868d (Opus 5.5 orchestrating a Sonnet 5.5 worker), which queues this and
      neither briefs nor takes it. Owed reviews run in the next drain.
      *Scope:* one pass, scoped to the two fixes (`method/REVIEW.md` § *When a finding is
      fixed before use, and when fixes earn a re-check*).
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/pointerscan.py`, `tools/reviewscan.py`,
      `tools/test_pointerscan.py`, `tools/README.md`, `docs/method/REVIEW.md` rule 4: the
      commits that fix `MB1` and `BV1`, up to and including the commit that lands this
      pointer. Widened 2026-12-14: also `docs/method/REVIEW.md`'s *One list, assembled*
      paragraph, in the commit that closes `200/060`; the script it names is `160/2190`.
      *Intent records:* [`1930-rule-4-cold-pass-queued-pointer-bound-names-no-symbolic-ref.md`](1930-rule-4-cold-pass-queued-pointer-bound-names-no-symbolic-ref.md) and [`2080-rule-4-second-full-cold-pass-queued-the-review-bar.md`](2080-rule-4-second-full-cold-pass-queued-the-review-bar.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md`](../../reviews/2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `4b11d85a`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        One pass for the re-check `160/1930` and `160/2080` owe. Queued, waiting on the
        principal's approval of the review tier; the held sibling is outside the tree.
      - [~] **Claimed 2026-12-27T21:05Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session cf92519a, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (the brief-writer `4b11d85a`, its starter `5ec7b52c`, queue run `4817868d`
        with every worker it started). Per the brief, the orchestrator read the `200/060` item's
        claim for session ids only: its claim names worktree `atelier-qr-4817-checklist`, queue
        run `4817868d`'s, already barred; no other session is named there. Reviewer: one fresh
        Fable subagent (the newest version; its exact model id goes in the verdict as it reports
        it). The held sibling is outside the repo (never committed) and is released only after
        act 1 is committed.
