- [ ] 🛑 **Rule-4 cold pass queued: one unambiguous review-pointer state
      (`130/020`).** The run authored this itself (its dispatched worker's
      output counts as the run's authorship). It is queued at landing, and the
      run neither takes it nor spawns a reviewer for it. *Tier:* Fable, the
      principal-named review tier, checked at selection. *Pass type:* doctrine
      and code cold pass, per `method/REVIEW.md` rule 4. *Delta, scoped to
      paths:* `docs/roadmap/README.md`, `tools/pointerscan.py`,
      `tools/test_pointerscan.py`, `tools/board.py`, `tools/test_board.py`,
      and the state lines of the sixteen `160` items it converted, from
      `b02c56d` to `952f78a` and the merge that landed them on `main` on
      2026-10-05. *Intent record:*
      [`../../sessions/2026-10-05-1120-queue-run-closes-and-builds.md`](../../sessions/2026-10-05-1120-queue-run-closes-and-builds.md).
      **Brief WRITTEN 2026-10-16, review NOT run** —
      `docs/reviews/2026-10-16-1550-queued-glyph-state-cold.md` with a
      `.deferred.md` sibling. Written by an Opus brief-writer that authored
      none of the delta (queue run abe96d8d), on Mike's 2026-10-16 answer that
      a fresh Opus session writes these briefs; its exposure is disclosed in
      the brief. The pass stays queued for a further criterion-passing cold
      Fable session.
      `[~]` **CLAIMED 2026-10-17 0900 UTC for the review run** (wt:
      atelier-review-1017; brief `2026-10-16-1550-queued-glyph-state-cold.md`,
      written 2026-10-16 by a non-author Opus brief-writer under a different
      session) by a Mike-opened `claude-fable-5-1` session ("I want you to do
      all reviews and fable dependent work") that authored none of the delta and
      none of the brief, and was not started or instructed by either. Shape,
      disclosed per rule 4: reviewer-plus-orchestrator, both seats Fable — this
      session holds the `.deferred.md` sibling outside the worktree and outside
      the harness scratchpad, and commits the records; a fresh Fable subagent it
      spawns forms every finding and severity. The sibling, the intent record
      and prior verdicts stay unopened by the reviewer until its phase-1
      findings are committed. Provenance and exposure go in the verdict.
      - [ ] 🛑 **The pass RAN 2026-10-17 and the cycle stays OPEN — a MAJOR
            stands.** The rule-4 Fable cold pass (taker: a fresh
            `claude-fable-5-1` subagent under a `claude-fable-5-1` orchestrator
            — the shape disclosed in the claim above; the sibling, the intent
            record and prior verdicts opened only after the phase-1 findings
            were committed) returned PASS-WITH-FINDINGS — 1 MAJOR · 3 MODERATE ·
            7 minor · 2 note →
            [`2026-10-16-1550-queued-glyph-state-cold.md`](../../reviews/2026-10-16-1550-queued-glyph-state-cold.md)
            (sibling folded in and deleted). PO1 (MAJOR): the legend admits
            three queue counts and every live pointer wears the unnamed `- [ ]
            ⏳` shape its own author wrote, so a session following the legend's
            words miscounts the queue; PO13 (minor) formed at reconcile.
            Findings are the principal's to decide (rule 3); nothing was
            applied.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): PO2 PO5 PO6 PO7 PO11 PO12 —
        the board's legend and `CONCURRENCY.md` § *Claiming work* write out the claimed shape,
        `- [~] ⏳ (claimed …) **title**` (PO2). In `tools/pointerscan.py` (warn-only): the
        landing evidence reads the lower-case and "ran on" forms, and an item with no glyph
        also counts as landed on the older words (PO5, PO7), with a test for each; the
        docstrings name the case of a further pass that quotes the stamp of the one before
        (PO6), and say the 768 count's unit was not kept and what the re-drive gave (PO12).
        The legend's over-long lines are rewrapped (PO11; its date was already right). On
        atelier's own board one false warning goes and no new one appears; no child repo was
        probed. No re-check owed: see the bar below.
      - Already fixed: PO9 — since `130/040` the index reads a glyph only in the state
        position, so a doubled backtick, an odd one and link text no longer lift one; each of
        the verdict's three cases was run on 2026-12-27.
      - Noted 2027-01-02 UTC: `PO1`, the MAJOR, left the open list before the sort because the
        legend now gives one count, the index's `⏳ Review` total (`010/210` replaced the
        `- ⏳` lines wording, and `130/040` made `board.py` and `pointerscan` read a queued
        state line the same way) (`320/1290`).
      - **Review bar:** not-owed · 2027-01-02 · by 94708ddd · at 998f8e61
        - Covers: PO1's fix, the board legend's one review count
        - Commitment: sessions read how many reviews wait from one figure
        - Worst failure: the count is misread and a queued review is missed
        - Caught by: board.py generates the figure, pointerscan reads the state line the
          same way, and both have tests
