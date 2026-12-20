- [~] **Rule-4 cold pass queued: `licenscan` reads CC0-1.0, tells 0BSD
      from ISC, and reads Zlib (`320/890`).** A guard's recognition table
      changed, and a wrong signature is a silent misread (a licence named
      as another), so the change earns its own pass. The authoring session
      (c7a1e36e, Opus 5.5, a principal-opened queue run, 2026-11-23 UTC,
      which wrote the change inline) queues this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/licenscan.py`,
      `tools/test_licenscan.py`: the commit that closes `320/890`, on
      `main`.
      *Intent record:*
      [`../320-child-filed-findings-via-pointing-up/890-licenscan-cannot-read-a-cc0-licence.md`](../320-child-filed-findings-via-pointing-up/890-licenscan-cannot-read-a-cc0-licence.md).
      *What to test hardest:* signature order and overlap across every
      entry, not only the three touched (a body that carries two families'
      phrases, a licence quoted inside another's text); whether a
      single-phrase CC0 signature can fire on a file that merely mentions
      CC0; that a 0BSD body can no longer pass an `--expect ISC`.
      *Approval:* none yet; owed to the principal before the pass runs.
      💬 **Answered 2026-11-23 ~12:35 UTC (session c7a1e36e, AskUserQuestion), his pick:** *"Next drain (Recommended)"*, for this pass and
      the widened `160/1710` and `160/1680`: they wait for his next weekly
      drain.
      - [ ] ⏳ **Review:** brief [`2026-11-29-1950-licenscan-cc0-0bsd-zlib-cold.md`](../../reviews/2026-11-29-1950-licenscan-cc0-0bsd-zlib-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by a subagent worker of headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d
        for the 2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - [~] **Claimed 2026-12-20T11:10Z** for the 2026-12-21 NZDT weekly drain, under the
        principal's drain order of 2026-12-20 ~23:30 NZDT, verbatim: *"Start with one review at a
        time for now but we will ramp that up shortly I think"*. Orchestrator: a headless Opus 5.5
        session started for this pass by drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3; it is
        a rule-4 off-tier orchestrator, holds the context partition, commits the records and forms
        no finding and writes no severity. Neither it nor the drain session wrote the brief or the
        delta, and neither was started by a barred session. Reviewer: one fresh Fable subagent (the
        newest version; its exact model id goes in the verdict as it reports it). The held sibling
        is outside the repo (it was never committed) and is released only after act 1 is committed.
