- [ ] 🎯 **Rule-4 cold pass queued: the right model is effective first, then efficient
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
      - [x] **Review:** brief [`2026-12-20-1324-effective-then-efficient-compare-in-full-cold.md`](../../reviews/2026-12-20-1324-effective-then-efficient-compare-in-full-cold.md) — PASS RAN 2026-12-27, folded.
        Briefed 2026-12-20 by a headless brief-writer (transcript `4571bcb5`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `e6033354` (the pointer commit `3a6da9af` is board only). Queued,
        waiting on the principal's approval of the review tier; the held sibling is outside the
        tree.
      - [x] **Claimed 2026-12-27T22:09Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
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
        Claim spent at the fold.
      🎯 **PASS RAN 2026-12-27 (Fable reviewer, `claude-fable-5-2`; headless orchestrator 5c35de00,
      Opus 5.5, off-tier, formed no finding): Sound with findings, 14 findings: 0 MAJOR, 11 MINOR,
      3 NOTE (`EF1`–`EF14`; `EF14` formed at reconcile).** Both rules can be relied on as they
      stand; "Unmeasured here" holds at `872e6697` (no two-model run anywhere in the tree). Act 1
      `872e6697`; sibling and the reviewer's log folded into the verdict.
      *Standing MAJOR:* none, so `REVIEW.md` owes no re-check; each fix closes when exercised
      (lifecycle step 5).
      *Mike's to rule (rule 3; all 14, nothing applied).* Issue: `EF1` (`PRINCIPLES.md` §5 makes a
      publication check exact, but `tools/leakscan.py` accepts a binary on a 16-character digest
      prefix until 2027-03-15, a date its own comment calls "a run's choice … not the
      principal's"; shown by probe). Risks: `EF2` (irreversible kind: "a check that must be
      cheaper" is not fenced off from deletions), `EF4` (silent kind: "takes a reader" names no
      reader; the `checklist` block is empty), `EF3` ("never" then allowed with a label; "decides
      something" undefined), `EF5` (*In the moment*'s evidence and hand-up record have no home),
      `EF6` (whole-job count has no basis or default), `EF7` (the gate clause passes question 1
      with no evidence), `EF8` ("cheapest" still per draw in three `ECONOMICS.md` sentences),
      `EF9` (kind of work named, not its stakes), `EF10` (his first sentence unquoted), `EF14`
      (the two rulings reconciled in the repo's words, never put to him). Notes: `EF11`–`EF13`.
      *Owed asks, his words needed on four (the reviewer's recommendation in brackets):*
      (1) `EF1`: does a publication belong in the exact tier, and does the 2027-03-15 window
      stand? Put with `160/2150`'s `WD1`/`WD2` and his 2026-11-20 answer "Move both to blocking
      from today" (`115/480`). [If the tier stays: end the window now, or add one sentence that a
      dated exception is his to grant and is printed each run.] (2) `EF2`: may cost ever buy a
      lesser check at an irreversible act? [No: at an irreversible act the only residual allowed
      is one no work removes.] (3) `EF10`: what should "more" in his first sentence change in a
      pick? [Quote the sentence and name both the plan's allowance and spend beyond it.] (4)
      `EF14`: are `ECONOMICS.md` lines 86–88 his meaning? [Ask in the same ask; record his words
      beside the label.]
      *Routing:* fixes, if he rules them, go to a build session that wrote none of this pass or
      the delta; `EF1`'s code side is `160/2150`'s (the `350/020` fixes), the rule side here.
