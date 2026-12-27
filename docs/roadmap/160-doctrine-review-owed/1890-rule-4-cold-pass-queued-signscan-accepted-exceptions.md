- [~] ⏳ **Rule-4 cold pass queued: `signscan` accepts named commits by full id, and
      `SIGNING.md` says how a hosted session hands its work back (`115/520`).** The
      authoring session (9c5fa72c, `atelier-fa`, Opus 5.5, principal-opened by
      `/atelier:work run`, whose Opus worker wrote it) queues this and neither briefs nor
      takes it.
      *Tier:* Fable, the principal-named review tier, checked at selection; it runs only on
      his approval (the general Fable hold), at the next drain by default (`460/060`).
      *Pass type:* code, per `method/REVIEW.md` rule 4: an exception list a security guard
      reads.
      *Delta, scoped to paths:* `tools/signscan.py`, `tools/test_signscan.py`,
      `.signscanaccept`, `.github/workflows/ci.yml`, `docs/method/SIGNING.md`: every commit
      on `main` after `3d3ded90` up to and including the commit that lands this pointer.
      *Intent record:*
      [`../115-guardrail-architecture-mike-commissioned/520-hosted-session-commits-fail-signscan.md`](../115-guardrail-architecture-mike-commissioned/520-hosted-session-commits-fail-signscan.md).
      - [ ] ⏳ **Review:** brief [`2026-11-29-1952-signscan-accepted-exceptions-cold.md`](../../reviews/2026-11-29-1952-signscan-accepted-exceptions-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by a subagent worker of headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d
        for the 2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - [~] **Claimed 2026-12-27T16:23Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session 971bc7a4, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (the brief-writer `8a554ca5` and its workers, `9c5fa72c` with everything
        it started, and `608d8123`). Reviewer: one fresh Fable subagent (the newest version; its
        exact model id goes in the verdict as it reports it). The held sibling is outside the
        repo (it was never committed) and is released only after act 1 is committed.
