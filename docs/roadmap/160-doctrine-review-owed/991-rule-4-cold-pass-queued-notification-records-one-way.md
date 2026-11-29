- [~] ⏳ **Rule-4 cold pass queued: `cctranscript` reads a task notification
      the same way as an attachment record and as a user record, with no
      exchange number for the attachment (`210/260`).** `cctranscript`'s turn numbering and harness
      classification are what `ccclose` and the session records quote as
      refs. So the authoring session (a principal-opened Opus 5.5 queue run,
      session 4c65083c, 2026-11-03, which dispatched the Sonnet worker that
      wrote the code) queues this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/cctranscript`,
      `instruments/cctranscript.test.js`, `instruments/ccclose.test.js`,
      `instruments/man/cctranscript.1`, `instruments/README.md`,
      `CHANGELOG.md` (the commit that closes `210/260`, on `main`,
      2026-11-03).
      *Intent record:*
      [`../210-instruments-open-features/260-notification-records-read-two-ways.md`](../210-instruments-open-features/260-notification-records-read-two-ways.md).
      📝 BRIEF WRITTEN 2026-11-09 by session d4a0fcf3 (Opus 5.5, headless,
      started by coordinating session 74f2b8cd; neither authored this delta):
      `docs/reviews/2026-11-09-0207-notification-records-one-way-cold.md`,
      with its `.deferred.md` sibling. Pass size: small. Review NOT run: this
      pass waits for a criterion-passing cold Fable session and the
      principal's explicit permission for Fable work. Neither named session
      may run it.
      🔒 CLAIMED 2026-11-29T20:12Z by headless orchestrator session 6c006055 (Opus 5.5, a rule-4 off-tier
      orchestrator: it holds the context partition, forms no finding and writes no
      severity), started by drain session 3df9970b under the principal's weekly drain order of
      2026-11-30 NZDT: approved by the principal for this drain (the words are in the drain's
      private record). That order is the approval of Fable this item waits for. Reviewer: a
      fresh Fable session, tier checked at selection; not started or instructed by any barred
      session (d4a0fcf3, 74f2b8cd, 4c65083c and its workers). Sibling held out of the tree until
      act 1 is committed.
