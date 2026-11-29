- [ ] ⏳ **Rule-4 cold pass queued: the plain-tree walk counts what it prunes, and two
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
