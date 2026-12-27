- [ ] 🎯 **Rule-4 cold pass queued: least-privilege permissions in the CI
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
      - [x] **Review:** brief [`2026-11-29-2000-slice-6-corrections-and-template-permissions-cold.md`](../../reviews/2026-11-29-2000-slice-6-corrections-and-template-permissions-cold.md) — PASS RAN 2026-12-27, folded.
        Briefed 2026-11-29 by an Opus 5.5 subagent worker of headless brief-writer
        8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the 2026-11-30 drain; Fable-gated, it runs only
        in Mike's drain. Briefed as owed under `460/070` and his 2026-11-27 pick.
      - [x] **Claimed 2026-12-27T17:29Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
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
        Claim spent at the fold.
      🎯 **PASS RAN 2026-12-27 (Fable reviewer, `claude-fable-5-2`; headless orchestrator 3bdba71e,
      Opus 5.5, off-tier, formed no finding): Sound with findings (PASS-WITH-FINDINGS), 11
      findings: 0 MAJOR, 1 MODERATE, 4 minor, 6 notes (`FL1`–`FL11`; `FL9`–`FL11` formed at
      reconcile).** Act 1 `d586c6d8`; no act-1 finding withdrawn or re-rated at reconcile; sibling
      and the reviewer's log folded into the verdict.
      *Standing MAJOR:* none. The weightiest is MODERATE `FL1`: `WorkflowLeastPrivilegeTest`
      passes workflows whose token is wider than `contents: read` (reproduced four ways with
      scratch workflows: extra write keys below `contents: read`, a job-level block, a calling
      job's block, a `.yaml` file); nothing in the tree is wider than it claims today.
      *Mike's to rule (rule 3, doctrine by function; all 11, nothing applied):* MODERATE `FL1`
      (counsel: read the whole top-level block and require one key, fail on unexpected job-level
      blocks, glob both extensions, carry must-fail fixtures, reword the docstring); minor `FL2`
      (the fix reaches only newly seeded children: by count, 3 of 25 children have a `write`
      default token and 2 workflows carry no block; counsel: set those defaults to `read` first,
      a live change that is his), `FL3` (`REPO-STANDARD.md`'s instrument count is stale at HEAD;
      counsel: drop the count or pin it with a test), `FL4` (`SECURITY.md`'s "the one exception"
      is stronger than the tree: other instruments run third-party programs), `FL5` (the
      templates' advice omits that a job-level block replaces the top level); notes `FL6` ("the
      only place it decides it" against the template's `sign-boundary` input), `FL7` (the
      template inventory has three statements and no check), `FL8` (what a `contents: read`
      token does not close is stated nowhere), `FL9` ("the template names no scanner" while its
      comments name four), `FL10` (commit trailers name a different model from the records),
      `FL11` (the recorded "full suite green" did not hold at the landing commit; none of the
      three failures is in the delta's paths). Pointer for `160/1880`: `REVIEW.md:761-762` and
      `460/070` say the test pins the workflow-level block; `FL1` shows it pins only that
      block's first key.
      *Routing:* fixes, if he rules them, go to a build session that wrote none of this pass or
      the delta; `FL2`'s settings change is a live write, his to order. With no MAJOR, a re-check
      is owed only if he asks for one under `REVIEW.md` § *When a finding is fixed before use,
      and when fixes earn a re-check*. The principal's ask is owed: one plain briefing over the
      11, `FL1` and `FL2` first, with the verdict's counsel as the recommendation; the pass does
      not wait on it.
