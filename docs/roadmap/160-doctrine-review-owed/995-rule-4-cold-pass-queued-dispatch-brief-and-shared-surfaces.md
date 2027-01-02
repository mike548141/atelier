- [ ] 🎯 **Rule-4 cold pass queued: the dispatch brief, the pathspec and
      leaver's rules for the shared index, the long-check poll, the shared
      process table and load, worktree names, brief reading, the stop
      triage and the device at close (`180/120`–`180/160`, `320/350`,
      `320/630`, `320/680`, `320/700`).** This is standing concurrency
      doctrine every queue run and child reads. So the authoring session (a
      principal-opened Opus 5.5 queue run, session 4c65083c, 2026-11-03,
      which dispatched the Opus worker that wrote the text) queues this and
      does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/CONCURRENCY.md`,
      `docs/method/session-open/dispatch-brief.md`,
      `docs/method/session-open/README.md` (the commit that closes the nine
      items below, on `main`, 2026-11-03).
      *Intent records:*
      [`../180-orchestrated-queue-runs-from-hand-carrie/120-dispatch-prompts-drop-the-scratch-and-marker-obligations.md`](../180-orchestrated-queue-runs-from-hand-carrie/120-dispatch-prompts-drop-the-scratch-and-marker-obligations.md),
      [`../180-orchestrated-queue-runs-from-hand-carrie/130-briefs-landed-on-scanner-results-not-read.md`](../180-orchestrated-queue-runs-from-hand-carrie/130-briefs-landed-on-scanner-results-not-read.md),
      [`../180-orchestrated-queue-runs-from-hand-carrie/140-the-run-stopped-by-judgement-with-work-untriaged.md`](../180-orchestrated-queue-runs-from-hand-carrie/140-the-run-stopped-by-judgement-with-work-untriaged.md),
      [`../180-orchestrated-queue-runs-from-hand-carrie/150-close-decisions-not-put-through-the-device.md`](../180-orchestrated-queue-runs-from-hand-carrie/150-close-decisions-not-put-through-the-device.md),
      [`../180-orchestrated-queue-runs-from-hand-carrie/160-worktree-names-do-not-say-which-session.md`](../180-orchestrated-queue-runs-from-hand-carrie/160-worktree-names-do-not-say-which-session.md),
      [`../320-child-filed-findings-via-pointing-up/350-a-peer-can-stage-into-the-shared-index-while-your-commit-hooks-run.md`](../320-child-filed-findings-via-pointing-up/350-a-peer-can-stage-into-the-shared-index-while-your-commit-hooks-run.md),
      [`../320-child-filed-findings-via-pointing-up/630-a-refused-commit-leaves-its-work-staged-for-the-next-committer.md`](../320-child-filed-findings-via-pointing-up/630-a-refused-commit-leaves-its-work-staged-for-the-next-committer.md),
      [`../320-child-filed-findings-via-pointing-up/680-a-dispatched-worker-cannot-keep-a-long-check-in-the-foreground.md`](../320-child-filed-findings-via-pointing-up/680-a-dispatched-worker-cannot-keep-a-long-check-in-the-foreground.md),
      [`../320-child-filed-findings-via-pointing-up/700-the-process-table-is-a-shared-surface-and-a-pattern-kill-crosses-sessions.md`](../320-child-filed-findings-via-pointing-up/700-the-process-table-is-a-shared-surface-and-a-pattern-kill-crosses-sessions.md).
      📝 BRIEF WRITTEN 2026-11-09 by session d4a0fcf3 (Opus 5.5, headless,
      started by coordinating session 74f2b8cd; neither authored this delta):
      `docs/reviews/2026-11-09-0207-dispatch-brief-shared-surfaces-cold.md`,
      with its `.deferred.md` sibling. Pass size: medium. Review NOT run: this
      pass waits for a criterion-passing cold Fable session and the
      principal's explicit permission for Fable work. Neither named session
      may run it.
      🔒 2026-11-22T22:50Z: claimed for the Fable pass by a headless per-pass
      orchestrator, session 7968f851 (Opus 5.5, rule-4 off-tier orchestrator:
      it holds the partition and forms no finding), started by drain session
      eca14b23; the reviewer is a Fable 5.1 subagent, tier checked at
      selection. Neither is barred by the brief. The approval this item waits
      for is his drain order of 2026-11-23, verbatim: *"Start a fable drain or
      whatever it is called now. Target 100% of weekly budget by 11.30am NZT
      todat"*. The held-back sibling is partitioned out of the review tree
      until act 1 is committed.
      ✅ PASS RAN 2026-11-23T00:01Z: Fable 5.1 cold reviewer under headless orchestrator
      7968f851 (Opus 5.5, off-tier, formed no finding), started by drain
      session eca14b23. Verdict **PASS-WITH-FINDINGS**: MAJOR 0 · MODERATE 2
      · minor 4 · note 4 (DB10 formed at reconcile). No MAJOR stands. Act 1
      `4197b3a6`; act 2 and fold in the brief
      [`../../reviews/2026-11-09-0207-dispatch-brief-shared-surfaces-cold.md`](../../reviews/2026-11-09-0207-dispatch-brief-shared-surfaces-cold.md).
      🎯 Owed to the principal (doctrine by function, rule 3, all ten
      findings; nothing applied): DB1 MODERATE, the prescribed `git diff
      --cached` read and the prescribed `git commit -- <paths>` act on
      different planes; DB2 MODERATE, the house's own review-drain dispatch
      prompts do not carry the skeleton's bounds that "every dispatch
      prompt" is said to carry; DB3–DB6 minor (no-push clause vs teardown's
      pushed branch; 15-minute load figure vs the 1/5-minute gate; `lsof -p
      <pid> -d cwd` ORs its selectors so it lists every process's cwd; a new
      instruction channel with no threat stated); DB7–DB10 notes. Plain
      ask, one question: accept the findings as written and route a fix
      pass for DB1–DB6 (recommended), or rule each. Routing: a fresh
      doctrine-edit session in atelier, not one that ran this pass.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): DB1 DB3 DB5 DB6 DB7 DB8
        DB9 DB10 — § *The trigger* says a pathspec commit takes the working tree and pairs
        `git diff HEAD -- <paths>` with `git diff --cached` (DB1); the no-push line is
        grounded on "a push is publication" and teardown names the worktree-path merge as
        the dispatched case (DB3); the kill scope names `lsof -a -d cwd -- <worktree>` to
        find and `lsof -a -p <pid> -d cwd` to check (DB5); the README's threat section
        names the block and `tools/test_templates.py` pins its lines and grounding table
        (DB6); the poll line gives the exit line's form, written on failure too, and the
        notice "may" not reach the worker, in the block and the paragraph (DB7); the
        leaver's rule says it holds through the explicit add (DB8); "two days later" counts
        from the hook run (DB9); the triage counts an item once, first fit, idea-only first
        (DB10). No re-check owed: the pass returned no MAJOR (`320/1290`).
      - Not built 2026-12-20: DB4 — a choice. Which load figure gates adding a wave changes
        what is stopped, and the house's two gates differ (`ccfleet` reads the 1- and
        5-minute figures, `ccopen` the 5- and 15-minute); the rule's figure is his to set.
        DB2 is a choice as sorted.
