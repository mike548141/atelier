- [~] ⏳ **Rule-4 cold pass queued: `ccarchive` encrypts the archive at rest, and the
      in-process reader every other tool opens it with (`210/020`).** Authored
      2026-12-14 by queue run 4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which
      queues this and neither briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code and design cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccage.js`, `instruments/ccage.test.js`,
      `instruments/fixtures/age/`, `.leakscanbinaries`, `instruments/ccarchive`,
      `instruments/ccarchive.encryption.test.js`, `instruments/ccarchive.encryption.design.md`
      § 15, `instruments/man/ccarchive.1`, `instruments/ccstore.js`,
      `instruments/ccstore.test.js`, `instruments/ccrepo`, `instruments/cctranscript`, the man
      pages of those two, `instruments/README.md`, `tools/test_one_module.py`, `CHANGELOG.md`:
      the commits that build `210/020`, up to and including the commit that lands this pointer.
      `instruments/ccclose`'s own lines are read under `160/2180`.
      *Siblings:* `160/1240` and `160/2200` hold earlier commits to `instruments/ccarchive`.
      *Intent record:* [`020-ccarchive-encryption-at-rest-build-not-started.md`](../210-instruments-open-features/020-ccarchive-encryption-at-rest-build-not-started.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1623-ccarchive-encryption-at-rest-cold.md`](../../reviews/2026-12-20-1623-ccarchive-encryption-at-rest-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (Opus 5.5) started by a fleet health
        sweep (orchestrator session `5ec7b52c`); both are barred from the pass, as are queue run
        `4817868d` and its workers. Delta pinned to `3ceef0da`, `da7c3036`, `85eec443`,
        `95f56c86`, `d2c36bee`, `cc620409` and `6cea05bf` (the last, two test lines after the
        pointer, read as in scope). Queued, waiting on the principal's approval of the review tier.
      - [~] **Claimed 2026-12-27T16:11Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session f96556b5, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (the brief-writer `e558077c`, `5ec7b52c`, queue run `4817868d` and its
        workers). The `210/020` claim history (`bd7cf473`) names a worktree, not the worker's
        session id, so the worker stays barred by description. Reviewer: one fresh Fable
        subagent (the newest version; its exact model id goes in the verdict as it reports it).
        The held sibling is outside the repo (it was never committed) and is released only after
        act 1 is committed.
