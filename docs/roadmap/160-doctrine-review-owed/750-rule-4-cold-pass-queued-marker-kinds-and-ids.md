- [ ] 🛑 **Rule-4 cold pass queued: allow-markers that name a kind, and
      finding IDs (`115/080`, the last half of part 3).** The run authored
      this itself (its dispatched worker's output counts as the run's
      authorship). It is queued at landing, and the run neither takes it nor
      spawns a reviewer for it. *Tier:* Fable, the principal-named review
      tier, checked at selection. *Pass type:* code cold pass, per
      `method/REVIEW.md` rule 4. *Delta, scoped to paths:*
      `tools/allowmarker.py`, `tools/report.py`, the scanners and tests under
      `tools/` that the two commits touch, `tools/README.md` and
      `CHANGELOG.md`, from `db1aa4d` to `ded8d32` and the merge that landed
      them on `main` on 2026-10-05. *Intent record:*
      [`../../sessions/2026-10-05-1120-queue-run-closes-and-builds.md`](../../sessions/2026-10-05-1120-queue-run-closes-and-builds.md).
      **Brief WRITTEN 2026-10-16, review NOT run** —
      `docs/reviews/2026-10-16-1551-marker-kinds-finding-ids-cold.md` with a
      `.deferred.md` sibling. Written by an Opus brief-writer that authored
      none of the delta (queue run abe96d8d), on Mike's 2026-10-16 answer that
      a fresh Opus session writes these briefs; its exposure is disclosed in
      the brief. The pass stays queued for a further criterion-passing cold
      Fable session.
      `[~]` **CLAIMED 2026-10-17 0900 UTC for the review run** (wt:
      atelier-review-1017; brief
      `2026-10-16-1551-marker-kinds-finding-ids-cold.md`, written 2026-10-16 by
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
            were committed) returned PASS-WITH-FINDINGS — 1 MAJOR · 1 MODERATE ·
            3 minor · 0 note →
            [`2026-10-16-1551-marker-kinds-finding-ids-cold.md`](../../reviews/2026-10-16-1551-marker-kinds-finding-ids-cold.md)
            (sibling folded in and deleted). MK1 (MAJOR): the "any other scope
            exempts every kind" branch is kept on grounds the delta's own survey
            refutes, and it silences a copyleft header on a publish gate; the
            same class as LK1, AM2 and AM4, met a fourth time. Findings are the
            principal's to decide (rule 3); nothing was applied.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): MK2 MK4 MK5 — the IDs
        `licenscan:no-license`, `licenscan:expect-mismatch` and `sizescan:cold-content` are
        printed with `no marker`, and the README lists them; the README and code comments say
        `sizescan` gives one kind per file and `indexscan`'s marker takes a scope; `pointerscan`
        reads a marker on its own line, before an item's lines are joined. The fleet's 8 live
        item markers read the same. Naming an inert marker in `licenscan`'s output is part of
        MK3, a choice. No re-check owed: the pass's MAJOR, `MK1`, is not fixed, and only its
        fix can earn one (`320/1290`).
