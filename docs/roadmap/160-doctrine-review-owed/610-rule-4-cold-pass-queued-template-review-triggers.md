- [ ] 🛑 **Rule-4 cold pass queued: the template reviews README's trigger list
      gains REVIEW's classes (`200/100` C9).** The run authored this
      itself. It was queued at landing, and the run neither takes it nor
      spawns a reviewer for it. *Tier:* Fable, the principal-named review
      tier, checked at selection. *Pass type:* doctrine cold pass, per
      `method/REVIEW.md` rule 4. *Delta, scoped to paths:*
      `docs/build/templates/docs/reviews/README.md` (§ *When to write one*).
      It landed on `main` on 2026-10-03.
      *Intent record:*
      [`../../sessions/2026-10-03-0144-queue-run-handups-and-tool-defects.md`](../../sessions/2026-10-03-0144-queue-run-handups-and-tool-defects.md).
      **Brief WRITTEN 2026-10-16, review NOT run** —
      `docs/reviews/2026-10-16-1550-reviews-template-triggers-cold.md` with a
      `.deferred.md` sibling. Written by an Opus brief-writer that authored
      none of the delta (queue run abe96d8d), on Mike's 2026-10-16 answer that
      a fresh Opus session writes these briefs; its exposure is disclosed in
      the brief. The pass stays queued for a further criterion-passing cold
      Fable session.
      `[~]` **CLAIMED 2026-10-17 0900 UTC for the review run** (wt:
      atelier-review-1017; brief
      `2026-10-16-1550-reviews-template-triggers-cold.md`, written 2026-10-16 by
      a non-author Opus brief-writer under a different session) by a Mike-opened
      `claude-fable-5-1` session ("I want you to do all reviews and fable
      dependent work") that authored none of the delta and none of the brief,
      and was not started or instructed by either. Shape, disclosed per rule 4:
      reviewer-plus-orchestrator, both seats Fable — this session holds the
      `.deferred.md` sibling outside the worktree and outside the harness
      scratchpad, and commits the records; a fresh Fable subagent it spawns
      forms every finding and severity. The sibling, the intent record and prior
      verdicts stay unopened by the reviewer until its phase-1 findings are
      committed. Provenance and exposure go in the verdict.
      - [ ] 🛑 **The pass RAN 2026-10-17 and the cycle stays OPEN — a MAJOR
            stands.** The rule-4 Fable cold pass (taker: a fresh
            `claude-fable-5-1` subagent under a `claude-fable-5-1` orchestrator
            — the shape disclosed in the claim above; the sibling, the intent
            record and prior verdicts opened only after the phase-1 findings
            were committed) returned PASS-WITH-FINDINGS — 1 MAJOR · 3 MODERATE ·
            1 minor · 4 note →
            [`2026-10-16-1550-reviews-template-triggers-cold.md`](../../reviews/2026-10-16-1550-reviews-template-triggers-cold.md)
            (sibling folded in and deleted). TG1 (MAJOR): the delta restates the
            parent's trigger list in a file whose header forbids exactly that,
            unstamped and unpinned, reversing ADR 0100 decision 3 unrecorded;
            TG9 (note) formed at reconcile. Findings are the principal's to
            decide (rule 3); nothing was applied.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): TG5, the changelog half — the
        two 2026-10-03 template changes get their missing entry, back-dated. Not landed: TG5's
        addendum to ADR 2026-07-19-0100, which has nothing to say until TG1 is ruled. Held for
        the pin-bump batch, because `docs/build/templates/docs/reviews/README.md` is copied
        into every child: TG2 TG3 TG4 TG8 TG9. TG2's same words in `skills/review/brief.md` go
        with them. No re-check owed: the pass's MAJOR, `TG1`, is not fixed, and only its fix
        can earn one (`320/1290`).
