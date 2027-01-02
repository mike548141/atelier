- [ ] ⏳ **Rule-4 cold pass queued: decision-record statuses and review
      lines, `/atelier:scan`'s wording, and the shipped-skill lists
      (`115/540` items 3–5).** Four records moved from `draft` to
      `accepted` on evidence in their own review stamps, which says what
      binds, so it earns its own pass. The authoring session (608d8123,
      Opus 5.5, a principal-opened queue run, 2026-11-23 UTC, whose worker
      wrote the change) queues this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/decisions/` (the records and README
      index the change touched), `commands/scan.md`, `README.md`,
      `skills/session-onramp/SKILL.md`, `.claude-plugin/`: the three
      commits citing `115/540`, on `main`.
      *Intent record:*
      [`../115-guardrail-architecture-mike-commissioned/540-census-slice-7-doctrine-defects.md`](../115-guardrail-architecture-mike-commissioned/540-census-slice-7-doctrine-defects.md).
      *What to test hardest:* each `accepted` against the principal's own
      words in the record or its review (an answer to options is not a
      ruling); that no record now binds more than it did; that the scan
      wording names exactly what the command runs.
      *Approval:* none yet; owed to the principal before the pass runs.
      💬 **Answered 2026-11-23 ~19:20 UTC (session 608d8123, AskUserQuestion), his pick:** *"Next drain (Recommended)"*:
      this pass and the other three of run 608d8123 (`160/1740`–`1770`)
      wait for his next weekly drain.
      - [ ] ⏳ **Review:** brief [`2026-11-29-1952-decision-statuses-scan-wording-skill-lists-cold.md`](../../reviews/2026-11-29-1952-decision-statuses-scan-wording-skill-lists-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: decision records moved to accepted by a session
        - Commitment: an accepted record freezes its substance for every later session
        - Worst failure: a substance he never approved now binds
        - Why the floor misses it: a status line looks the same whoever moved it
