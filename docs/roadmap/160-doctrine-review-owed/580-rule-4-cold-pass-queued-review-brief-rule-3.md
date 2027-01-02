- [ ] 🛑 **Rule-4 cold pass queued: the review-brief skill stops telling the
      author to apply findings on doctrine (`200/100` C10).** The run
      authored this itself. It was queued at landing, and the run neither
      takes it nor spawns a reviewer for it. *Tier:* Fable, the
      principal-named review tier, checked at selection. *Pass type:*
      doctrine cold pass, per `method/REVIEW.md` rule 4. *Delta, scoped to
      paths:* `skills/review-brief/SKILL.md` (§ *Running it and landing the
      verdict*). It landed on `main` on 2026-10-03.
      *Intent record:*
      [`../../sessions/2026-10-03-0144-queue-run-handups-and-tool-defects.md`](../../sessions/2026-10-03-0144-queue-run-handups-and-tool-defects.md).
      **Brief WRITTEN 2026-10-16, review NOT run** —
      `docs/reviews/2026-10-16-1550-review-brief-applies-nothing-cold.md` with
      a `.deferred.md` sibling. Written by an Opus brief-writer that authored
      none of the delta (queue run abe96d8d), on Mike's 2026-10-16 answer that
      a fresh Opus session writes these briefs; its exposure is disclosed in
      the brief. The pass stays queued for a further criterion-passing cold
      Fable session.
      `[~]` **CLAIMED 2026-10-17 0900 UTC for the review run** (wt:
      atelier-review-1017; brief
      `2026-10-16-1550-review-brief-applies-nothing-cold.md`, written 2026-10-16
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
      - [ ] 🛑 **The pass RAN 2026-10-17 and the cycle stays OPEN — a MAJOR
            stands.** The rule-4 Fable cold pass (taker: a fresh
            `claude-fable-5-1` subagent under a `claude-fable-5-1` orchestrator
            — the shape disclosed in the claim above; the sibling, the intent
            record and prior verdicts opened only after the phase-1 findings
            were committed) returned PASS-WITH-FINDINGS — 1 MAJOR · 1 MODERATE ·
            4 minor · 5 note →
            [`2026-10-16-1550-review-brief-applies-nothing-cold.md`](../../reviews/2026-10-16-1550-review-brief-applies-nothing-cold.md)
            (sibling folded in and deleted). RB1 (MAJOR): the skill paraphrases
            rule 4 as "cold spawn, never the author's own session", dropping the
            neither-started-nor-instructed criterion, so an author-spawned agent
            reads as compliant; RB11 (note) formed at reconcile. Findings are
            the principal's to decide (rule 3); nothing was applied.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): RB1 — the
        skill's doctrine bullet (`skills/review/brief.md`) now quotes rule 4's
        criterion, a session the author neither started nor instructed, and
        names the two paths that fail it; `ReviewBriefSkillTest` pins the
        phrase. Not a floor-copied file: it reaches children with the plugin,
        no pin bump. Re-check owed, in a drain he orders.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): RB5 (atelier's own page),
        RB6, RB9 — `ECONOMICS.md` says ordinary-code fixes go back on the building model and
        doctrine findings wait for the principal; the 2026-10-03 skill change gets its missing
        changelog entry, back-dated; `ReviewBriefSkillTest` pins rule 3's "applies nothing"
        words. Held for the pin-bump batch: RB5's two template copies. Re-check owed, in a
        drain he orders.
      - Not landed, because `skills/review/brief.md` was in use by a running drain: RB2 RB3
        RB4 RB7 RB8 RB10 RB11. Each is a sentence in that file, as the verdict's checklist
        gives it.
      - **Re-check briefed 2027-01-02 UTC, NOT run:** it joins the full re-run on `160/2250`, one
        pass and one verdict
        ([`2027-01-02-0416-full-rerun-ccfleet-modelguard-subject-skills-cold.md`](../../reviews/2027-01-02-0416-full-rerun-ccfleet-modelguard-subject-skills-cold.md),
        § *The fix to confirm*). It covers `RB1`, and `RB5`, `RB6` and `RB9` with it. Waiting on the
        principal's approval of the review tier. The findings listed above as not landed stay open.
