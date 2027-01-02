- [ ] 🎯 **Rule-4 cold pass queued: the standing reviewer checklist and the
      test-assumption rule (`200/050`, `200/020`).** The run authored this
      itself (its dispatched worker's output counts as the run's
      authorship). It is queued at landing, and the run neither takes it nor
      spawns a reviewer for it. *Tier:* Fable, the principal-named review
      tier, checked at selection. *Pass type:* doctrine cold pass, per
      `method/REVIEW.md` rule 4. *Delta, scoped to paths:*
      `docs/method/REVIEW.md`, `skills/review-brief/SKILL.md` and
      `docs/method/EVIDENCE.md`, from `90c42ec` to `be9a3ae` and the merge
      that landed them on `main` on 2026-10-05. *Intent record:*
      [`../../sessions/2026-10-05-1120-queue-run-closes-and-builds.md`](../../sessions/2026-10-05-1120-queue-run-closes-and-builds.md).
      **Brief WRITTEN 2026-10-16, review NOT run** —
      `docs/reviews/2026-10-16-1551-standing-checklist-test-rule-cold.md` with
      a `.deferred.md` sibling. Written by an Opus brief-writer that authored
      none of the delta (queue run abe96d8d), on Mike's 2026-10-16 answer that
      a fresh Opus session writes these briefs; its exposure is disclosed in
      the brief. The pass stays queued for a further criterion-passing cold
      Fable session.
      `[~]` **CLAIMED 2026-10-17 0900 UTC for the review run** (wt:
      atelier-review-1017; brief
      `2026-10-16-1551-standing-checklist-test-rule-cold.md`, written 2026-10-16
      by a non-author Opus brief-writer under a different session) by a
      Mike-opened `claude-fable-5-1` session ("I want you to do all reviews and
      fable dependent work") that authored none of the delta and none of the
      brief, and was not started or instructed by either. Shape, disclosed per
      rule 4: reviewer-plus-orchestrator, both seats Fable — this session holds
      the `.deferred.md` sibling outside the worktree and outside the harness
      scratchpad, and commits the records; a fresh Fable subagent it spawns
      forms every finding and severity. The sibling, the intent record and prior
      verdicts stay unopened by the reviewer until its phase-1 findings are
      committed. Provenance and exposure go in the verdict.
      - [ ] 🎯 **The pass RAN 2026-10-17; the cycle CLOSES on this pass (no
            MAJOR) — what remains is decided into the backlog.** The rule-4
            Fable cold pass (taker: a fresh `claude-fable-5-1` subagent under a
            `claude-fable-5-1` orchestrator — the shape disclosed in the claim
            above; the sibling, the intent record and prior verdicts opened only
            after the phase-1 findings were committed) returned
            PASS-WITH-FINDINGS — 0 MAJOR · 2 MODERATE · 8 minor · 5 note →
            [`2026-10-16-1551-standing-checklist-test-rule-cold.md`](../../reviews/2026-10-16-1551-standing-checklist-test-rule-cold.md)
            (sibling folded in and deleted). CK1 (MODERATE): EVIDENCE.md § 15
            tiers every external-system belief as ai-inference and names only
            two primary-tier remedies, contradicting § 2's tier rule and
            bypassing § 13's ladder; CK3 and CK9 re-rated down at reconcile,
            CK15 (note) formed there. Findings are the principal's to decide
            (rule 3); nothing was applied.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): CK1 CK4 CK5 CK6 CK7 CK8 CK9
        CK10 CK11 CK13 CK15 — `EVIDENCE.md` §15 grounds a belief on §13's ladder at the rung
        the stakes set, no longer on two named rungs (CK1); says a belief about your own code
        is the review's to test (CK10); says a capture is an instrument, to be driven through
        a known answer first (CK15); says all three instances are from one repo (CK11); and
        drops the test name, output field and rail detail (CK9). `REVIEW.md`'s checklist
        promises only the citations the record holds (CK4), points at `PRINCIPLES.md` §6
        instead of a second list (CK6), says V5 is the fullest statement, not the only one
        (CK7), and names the review beside each bare finding id (CK8); § *What a review
        actually checks* points at §15 (CK13). A test fails when the review skill misses a
        shared line (CK5). No re-check owed: the pass returned no MAJOR (`320/1290`).
      - Already fixed: CK2 — the child's reviews README tells the reviewer to run
        `tools/checklist.py`, which prints the shared lines (`200/060`).
