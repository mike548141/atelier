- [~] ⏳ **Rule-4 cold pass queued: the right model is effective first, then efficient
      (`440/010`), and a check compares in full (`350/010`).** Authored 2026-12-14 by queue
      run 4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which queues this and neither
      briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/ECONOMICS.md`, `docs/method/PRINCIPLES.md` §5,
      `docs/method/EVIDENCE.md` §14, `docs/method/DATA-PROTECTION.md`,
      `docs/build/templates/docs/ECONOMICS.md`, `README.md`, `docs/method/README.md`,
      `CHANGELOG.md`: the commits that close `350/010`, up to and including the commit that
      lands this pointer.
      *Open siblings:* `160/1520` shares `ECONOMICS.md` and `160/1480` shares
      `EVIDENCE.md`; both are briefed, and a brief pins its delta, so this is its own pass.
      *Intent records:*
      [`../350-verification-must-be-exact-not-probable-mike-comm/010-decide-the-rule-then-sweep-for-discounted-checks.md`](../350-verification-must-be-exact-not-probable-mike-comm/010-decide-the-rule-then-sweep-for-discounted-checks.md)
      and
      [`../440-economics-effective-then-efficient-mike-commissioned/010-update-economics-effective-then-efficient-and-count-real-spend.md`](../440-economics-effective-then-efficient-mike-commissioned/010-update-economics-effective-then-efficient-and-count-real-spend.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1324-effective-then-efficient-compare-in-full-cold.md`](../../reviews/2026-12-20-1324-effective-then-efficient-compare-in-full-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `4571bcb5`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `e6033354` (the pointer commit `3a6da9af` is board only). Queued,
        waiting on the principal's approval of the review tier; the held sibling is outside the
        tree.
      - [~] **Claimed 2026-12-27T22:09Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain; then
        ~10:55 NZDT, "Keep pushing". That order is the approval of the review tier this item and
        its brief wait on. Orchestrator: headless Opus 5.5 session 5c35de00, started for this
        pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier
        orchestrator, holds the context partition, commits the records, forms no finding and
        writes no severity. Neither it nor the drain session wrote the brief or the delta, and
        neither was started by a barred session (the brief-writer `4571bcb5`, its starter
        `5ec7b52c`, queue run `4817868d` with its worker `qr-4817-econ`). Reviewer: one fresh
        Fable subagent (the newest version; its exact model id goes in the verdict as it
        reports it). The held sibling is outside the repo (never committed) and is released only
        after act 1 is committed.
