- [ ] 🛑 **Rule-4 cold pass queued: licenscan's warn tier made real
      (`115/290`).** The run authored this itself (its dispatched worker's
      output counts as the run's authorship). It is queued at landing, and
      the run neither takes it nor spawns a reviewer for it. *Tier:* Fable,
      the principal-named review tier, checked at selection. *Pass type:*
      code cold pass, per `method/REVIEW.md` rule 4. *Delta, scoped to
      paths:* `tools/licenscan.py`, `tools/floor.py`, `tools/pathscan.py`,
      their tests, `tools/test_report.py` and `tools/README.md`, commit
      `e3e8a4f` and its merge, landed on
      `main` on 2026-10-16.
      *Intent record:*
      [`../../sessions/2026-10-16-1501-queue-run-briefs-and-guard-builds.md`](../../sessions/2026-10-16-1501-queue-run-briefs-and-guard-builds.md).
      **Brief WRITTEN 2026-10-17, review NOT run** —
      `docs/reviews/2026-10-17-0955-licenscan-advisory-tier-cold.md` with a
      `.deferred.md` sibling. Written by an Opus brief-writer that authored none
      of the delta (dispatched by the Mike-opened Fable review session, wt
      atelier-review-1017), on Mike's 2026-10-16 answer that a fresh Opus
      session writes these briefs; its exposure is disclosed in the brief. The
      pass stays queued for a further criterion-passing cold Fable session.
      `[~]` **CLAIMED 2026-10-17 2319 UTC for the review run** (a cloud
      session with no worktree: the container's one checkout, branch
      `claude/review-work-briefs-adj6ad`, landed on `main` by PR before any
      pass runs; brief `2026-10-17-0955-licenscan-advisory-tier-cold.md`,
      written 2026-10-17 by a non-author Opus brief-writer under a different
      session) by a Mike-opened `claude-fable-5-1` cloud session ("As a cold
      session please do any review work, any work that is fable dependent, and
      write briefs for any reviews that need them") that authored none of the
      delta and none of the brief, and was not started or instructed by
      either; it opened on `claude-opus-5` and Mike switched it to
      `claude-fable-5-1` before any claim or pass. Shape, disclosed per rule
      4: reviewer-plus-orchestrator, both seats Fable — this session holds the
      `.deferred.md` sibling outside the checkout and outside the harness
      scratchpad, and commits the records; a fresh Fable subagent it spawns
      forms every finding and severity. The sibling, the intent record and
      prior verdicts stay unopened by the reviewer until its phase-1 findings
      are committed. Provenance and exposure go in the verdict.
      - [ ] 🛑 **The pass RAN 2026-10-18 UTC and the cycle stays OPEN — a MAJOR
            stands.** The rule-4 Fable cold pass (taker: a fresh
            `claude-fable-5-1` subagent under a `claude-fable-5-1` cloud
            orchestrator — the shape disclosed in the claim above; the sibling,
            the intent record and prior verdicts opened only after the phase-1
            findings were committed, `f470d3e`) returned PASS-WITH-FINDINGS —
            1 MAJOR · 1 MODERATE · 5 minor · 4 note →
            [`2026-10-17-0955-licenscan-advisory-tier-cold.md`](../../reviews/2026-10-17-0955-licenscan-advisory-tier-cold.md)
            (sibling folded in and deleted). LA1 (MAJOR): the warn is real, but
            its membership was inherited from the old `"warn"` label rather
            than decided — named to the principal as "mild", never shown to
            include unmodelled copyleft mixes — so the gate now exits 0 for
            every licence id and family mix it cannot judge (eight probed
            shapes flip from exit 1 at the delta's parent to exit 0 at HEAD);
            the reviewer reads this as a re-brief owed on the briefing, not a
            challenge to the ruling. LA2 (MODERATE): a committed file carrying
            a newline can set the board's licenscan advisory count to zero.
            LA11 (note) formed at reconcile. Findings are the principal's to
            decide (rule 3); nothing was applied.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): LA2 — the same fault as
        `160/860` AV1, repaired once there: a second count line forged by a committed
        name reads -1 (🔴), not zero. No re-check owed: the pass's MAJOR, `LA1`, is not
        fixed, and only its fix can earn one (`320/1290`).
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): LA3 — `pathscan`'s STATUS dates
        the registry promotion 2026-08-06 UTC (`166fa003`), not the rescope's 2026-08-05.
        LA5 — `tools/README.md`'s licenscan blind-spot bullet and `_TROVE_CLASSIFIERS`' comment
        call an unknown declaration an advisory at exit 0, not "friction"; `skills/repo/scan.md`
        says exit 0 means nothing blocks, that advisory findings can sit under it, and reports
        them; item (iii) was already fixed in the README (the hook runs it where a `licence` is
        declared). Running licenscan without `--expect` there is LA1's, a choice, not touched.
        LA8 — `licenscan.Finding` re-derives `response` when `severity` is set, so "can never
        disagree" holds after construction; a test pins it. LA1 LA4 LA9 LA11 are choices
        (question 5), not built. No re-check owed: the pass's MAJOR, `LA1`, is not fixed,
        and only its fix can earn one (`320/1290`).
