- [~] ⏳ **Rule-4 cold pass queued: the plain-tree walk counts what it prunes, and two
      scanners warn on it (`320/900`).** The authoring session (f8dd3843, `atelier-31`,
      Opus 5.5, principal-opened by `/atelier:work run`, whose Opus worker wrote it) queues this
      and neither briefs nor takes it.
      *Tier:* Fable, the principal-named review tier, checked at selection; it runs only on
      his approval (the general Fable hold).
      *Pass type:* code, per `method/REVIEW.md` rule 4: a change to the walk every scanner
      shares. Can the count be wrong in the direction that hides files (a floor reported as
      exact, a git-mode zero passed off as measured), and is git mode's yielded set truly
      unchanged?
      *Delta, scoped to paths:* `tools/filewalk.py`, `tools/report.py`, `tools/secretscan.py`,
      `tools/leakscan.py`, their tests, `tools/README.md`, `CHANGELOG.md`: every commit on
      `main` after `ddba7cde` up to and including the commit that lands this pointer.
      Widened 2026-11-27 by `115/560` (git mode counts what the skip names drop, one open
      pass per subject): the same paths plus `tools/conflictscan.py` and its test, up to
      and including the commit that closes `115/560`. Intent record for that part:
      [`../115-guardrail-architecture-mike-commissioned/560-git-mode-skips-untracked-files-under-skip-named-dirs-uncounted.md`](../115-guardrail-architecture-mike-commissioned/560-git-mode-skips-untracked-files-under-skip-named-dirs-uncounted.md).
      *Intent record:*
      [`../320-child-filed-findings-via-pointing-up/900-hand-up-scanner-walk-prunes-directories-uncounted.md`](../320-child-filed-findings-via-pointing-up/900-hand-up-scanner-walk-prunes-directories-uncounted.md).
      - [ ] ⏳ **Review:** brief [`2026-11-29-1942-pruned-directory-count-cold.md`](../../reviews/2026-11-29-1942-pruned-directory-count-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - [~] **Claimed 2026-12-27T16:18Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session 415900f1, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (the brief-writer `8a554ca5` and its workers, `f8dd3843`, `4ce066ba`,
        their workers and everything they started). Reviewer: one fresh Fable subagent (the
        newest version; its exact model id goes in the verdict as it reports it). The held
        sibling is outside the repo (it was never committed) and is released only after act 1
        is committed.
