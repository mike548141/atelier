- [~] ⏳ **Rule-4 cold pass queued: least-privilege permissions in the CI
      templates, and the slice-6 doctrine corrections (`115/530` items
      1–4, 6).** What every new child copies changed, a test now pins it,
      and four doctrine files were restated against the tree, so it earns
      its own pass. The authoring session (608d8123, Opus 5.5, a
      principal-opened queue run, 2026-11-23 UTC, whose worker wrote the
      change) queues this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* doctrine and code cold pass, per `method/REVIEW.md`
      rule 4.
      *Delta, scoped to paths:*
      `docs/build/templates/workflows/ci-python.yml`,
      `docs/build/templates/workflows/ci-static.yml`,
      `tools/test_templates.py` (`WorkflowLeastPrivilegeTest`),
      `docs/build/README.md`, `docs/build/REPO-STANDARD.md`,
      `SECURITY.md`, `README.md`: the four commits citing `115/530`, on
      `main`.
      *Intent record:*
      [`../115-guardrail-architecture-mike-commissioned/530-census-slice-6-doctrine-defects.md`](../115-guardrail-architecture-mike-commissioned/530-census-slice-6-doctrine-defects.md).
      *What to test hardest:* that no job in either template needs a
      wider token than `contents: read`; that the new test's exact-block
      match cannot pass a workflow that widens a job's own permissions;
      that each restated sentence is true against the tree.
      *Approval:* none yet; owed to the principal before the pass runs.
      💬 **Answered 2026-11-23 ~19:20 UTC (session 608d8123, AskUserQuestion), his pick:** *"Next drain (Recommended)"*:
      this pass and the other three of run 608d8123 (`160/1740`–`1770`)
      wait for his next weekly drain.
      - [ ] ⏳ **Review:** brief [`2026-11-29-2000-slice-6-corrections-and-template-permissions-cold.md`](../../reviews/2026-11-29-2000-slice-6-corrections-and-template-permissions-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by an Opus 5.5 subagent worker of headless brief-writer
        8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the 2026-11-30 drain; Fable-gated, it runs only
        in Mike's drain. Briefed as owed under `460/070` and his 2026-11-27 pick.
      - [~] **Claimed 2026-12-27T17:29Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session 3bdba71e, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (the brief-writer `8a554ca5` and its workers, `608d8123` with everything
        it started, `4ce066ba` and `9c5fa72c`). Reviewer: one fresh Fable subagent (the newest
        version; its exact model id goes in the verdict as it reports it). The held sibling is
        outside the repo (it was never committed) and is released only after act 1 is committed.
