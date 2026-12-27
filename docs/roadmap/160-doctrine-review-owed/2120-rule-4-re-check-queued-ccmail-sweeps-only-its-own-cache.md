- [~] ⏳ **Rule-4 cold re-check queued: `ccmail` cleans up only a cache it made itself, and
      the rest of `CCR1` to `CCR8`.** Authored 2026-12-14 by queue run 4817868d (Opus 5.5
      orchestrating a Sonnet 5.5 worker), which queues this and neither briefs nor takes it.
      Owed reviews run in the next drain.
      *Scope:* one pass, scoped to the fixes (`method/REVIEW.md` § *When a finding is fixed
      before use, and when fixes earn a re-check*).
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccmail`, `instruments/ccmail.test.js`,
      `instruments/man/ccmail.1`, `instruments/install`, `instruments/install.test.js`,
      `instruments/README.md`, `docs/decisions/0006-instruments-in-atelier.md`,
      `CHANGELOG.md`: the commits that close `160/1200`, up to and including the commit that
      lands this pointer. Widened 2026-12-14: also the lines of `instruments/ccmail` that
      moved out to a shared module, in the commit that closes `210/140`; the module itself
      is `160/2200`. Also `instruments/install` taking names and `--remove`, in the
      commits that build `480/010`, whose item holds the answers for that part.
      *Open sibling:* `160/1610` shares `instruments/install` and is briefed, and a brief pins
      its delta, so this is its own pass.
      *Intent record:*
      [`1200-rule-4-cold-pass-queued-ccmail-cache-and-recorded-reach.md`](1200-rule-4-cold-pass-queued-ccmail-cache-and-recorded-reach.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1326-ccmail-own-cache-and-install-recheck-cold.md`](../../reviews/2026-12-20-1326-ccmail-own-cache-and-install-recheck-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `eda9fccb`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass,
        as are queue run `4817868d` and its workers. Delta pinned to `bcc6a2c9`, the `ccmail`
        side of `f019f76d`, `286e331f` and one README paragraph of `9154e9c0`. Queued, waiting
        on the principal's approval of the review tier; the held sibling is outside the tree.
      - [~] **Claimed 2026-12-27T17:39Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session da4d2a69, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (the brief-writer `eda9fccb`, its starter `5ec7b52c`, queue run `4817868d`
        with every worker it started). Per the brief, the orchestrator read the `210/140` and
        `480/010` items for session ids only: neither keeps a claim line naming a build worker;
        the two ids they name, `08cd3b95` and `75ab06e1`, are added to the barred set. Reviewer:
        one fresh Fable subagent (the newest version; its exact model id goes in the verdict as
        it reports it). The held sibling is outside the repo (never committed) and is released
        only after act 1 is committed.
