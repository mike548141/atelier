- [ ] 🎯 **Rule-4 cold pass queued: the orchestrator writes the review
      pointer at the landing, and the worker writes none (`180/190`).**
      Doctrine every orchestrated run follows, so the authoring session (a
      principal-opened Opus 5.5 queue run, session deeac927, 2026-11-03,
      which wrote it inline) queues this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/CONCURRENCY.md` (§ *Orchestrated
      queue runs*, the paragraph headed "The orchestrator writes the review
      pointer"), `docs/method/session-open/dispatch-brief.md` (the commit
      that closes `180/190`, on `main`, 2026-11-03).
      *Intent record:*
      [`../180-orchestrated-queue-runs-from-hand-carrie/190-worker-pointers-cite-a-branch-the-merge-deletes.md`](../180-orchestrated-queue-runs-from-hand-carrie/190-worker-pointers-cite-a-branch-the-merge-deletes.md).
      📝 BRIEF WRITTEN 2026-11-09 by session d4a0fcf3 (Opus 5.5, headless,
      started by coordinating session 74f2b8cd; neither authored this delta):
      `docs/reviews/2026-11-09-0207-orchestrator-writes-the-pointer-cold.md`,
      with its `.deferred.md` sibling. Pass size: small. Review NOT run: this
      pass waits for a criterion-passing cold Fable session and the
      principal's explicit permission for Fable work. Neither named session
      may run it.
      🔒 CLAIMED 2026-11-29T20:17Z by headless orchestrator session 07693811 (Opus 5.5, a rule-4 off-tier <!-- leakscan:allow:nz-phone: a session id, not a phone number -->
      orchestrator: it holds the context partition, forms no finding and writes no
      severity), started by drain session 3df9970b under the principal's weekly drain order of
      2026-11-30 NZDT: approved by the principal for this drain (the words are in the drain's
      private record). That order is the approval of Fable this item waits for. Reviewer: a
      fresh Fable session, tier checked at selection; not started or instructed by any barred
      session (d4a0fcf3, 74f2b8cd, deeac927 and everything it started). Sibling held out of the
      tree until act 1 is committed.
      ✅ **PASS RAN 2026-11-29 (UTC)**, acts 1 and 2, by a Fable 5.2 reviewer
      under orchestrator session 07693811, which held the deferred sibling out of <!-- leakscan:allow:nz-phone: a session id, not a phone number -->
      the tree until act 1 was committed, then folded it and the reviewer's log
      below the verdict (act 1 on `main` as `97d7b9b5`, the worktree's
      `d306b3e0` rebased; the fold as `8641773b`):
      [`reviews/2026-11-09-0207-orchestrator-writes-the-pointer-cold.md`](../../reviews/2026-11-09-0207-orchestrator-writes-the-pointer-cold.md).
      **PASS-WITH-FINDINGS — 0 MAJOR / 1 MODERATE / 7 minor / 1 note
      (OP1–OP9; OP9 formed at reconcile).** No MAJOR stands. The MODERATE,
      OP1: "the commit that closes `NNN/NNN`" is often a board-only commit, not
      the delta; 11 live pointers name such a commit (3 with no brief yet:
      `160/1540`, `160/1640`, `160/1710`), and the form differs from rule 4's
      and `pointerscan`'s path-and-bound grammar.
      🎯 **The principal to rule (rule 3, doctrine by function):** all nine;
      nothing applied. The reviewer's follow-up checklist: OP1 is the one that
      changes what an orchestrator writes, and OP2 falls away if OP1's first
      counsel (point at rule 4's path-and-bound form) is taken; whoever applies
      OP1 corrects the eleven pointers, the three unbriefed first, and sweeps
      `pointerscan`'s closing-family blind spot in the same change.
      Routing: back to the principal's ruling queue; the item stays open until
      the rulings are applied.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): OP2 OP3 OP4 OP5 OP6 OP7
        OP9 — a cited hash must be on the remote's `main` (OP2); the dispatch block's ban
        reaches the item and committed records, not the report or the WORKER DONE line
        (OP3); `CONCURRENCY.md` gives the worker-side citation its home (OP4); the "can
        only name what it can see" overclaim is now what happened (OP5); `REVIEW.md` rule 4
        says the orchestrator writes the pointer and runs `pointerscan` on it (OP6); the
        rule has its CHANGELOG line, late (OP7); the grounding says three of four were
        corrected (OP9). OP1 is a choice, not touched, and OP2's wider form waits on it.
        No re-check owed: the pass returned no MAJOR (`320/1290`).
