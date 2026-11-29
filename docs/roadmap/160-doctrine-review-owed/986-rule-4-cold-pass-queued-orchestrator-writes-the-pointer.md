- [~] ⏳ **Rule-4 cold pass queued: the orchestrator writes the review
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
