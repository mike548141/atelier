- [ ] 🛑 **Rule-4 cold pass queued: `ccclose`, the close-out checker
      (`020/180`).** The run authored this itself (its dispatched worker's
      output counts as the run's authorship). It is queued at landing, and
      the run neither takes it nor spawns a reviewer for it. *Tier:* Fable,
      the principal-named review tier, checked at selection. *Pass type:*
      code and design cold pass, per `method/REVIEW.md` rule 4. *Delta, scoped to
      paths:* `instruments/ccclose`, `instruments/ccclose.test.js`,
      `instruments/ccclose.design.md`, `instruments/man/ccclose.1` and
      `instruments/README.md`, commits `ef3673a` and `4eda680` and their merge,
      and the `TOOLBOX.md` expected-toolbox row that names it (the close
      commit), landed on
      `main` on 2026-10-16.
      *Intent record:*
      [`../../sessions/2026-10-16-1501-queue-run-briefs-and-guard-builds.md`](../../sessions/2026-10-16-1501-queue-run-briefs-and-guard-builds.md).
      **Brief WRITTEN 2026-10-17, review NOT run** —
      `docs/reviews/2026-10-17-1010-ccclose-close-checker-cold.md` with a
      `.deferred.md` sibling. Written by an Opus brief-writer that authored none
      of the delta (dispatched by the Mike-opened Fable review session, wt
      atelier-review-1017), on Mike's 2026-10-16 answer that a fresh Opus
      session writes these briefs; its exposure is disclosed in the brief. The
      pass stays queued for a further criterion-passing cold Fable session.
      `[~]` **CLAIMED 2026-10-17 2319 UTC for the review run** (a cloud
      session with no worktree: the container's one checkout, branch
      `claude/review-work-briefs-adj6ad`, landed on `main` by PR before any
      pass runs; brief `2026-10-17-1010-ccclose-close-checker-cold.md`,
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
      - [ ] 🛑 **The pass RAN 2026-10-18 UTC and the cycle stays OPEN — the
            verdict is FAIL, two MAJORs stand.** The rule-4 Fable cold pass
            (taker: a fresh `claude-fable-5-1` subagent under a
            `claude-fable-5-1` cloud orchestrator — the shape disclosed in the
            claim above; the sibling, the intent record and prior verdicts
            opened only after the phase-1 findings were committed, `96e9a58`)
            returned FAIL — 2 MAJOR · 7 MODERATE · 12 minor · 5 note →
            [`2026-10-17-1010-ccclose-close-checker-cold.md`](../../reviews/2026-10-17-1010-ccclose-close-checker-cold.md)
            (sibling folded in and deleted). CL1 (MAJOR): `ccclose`'s
            `git log --since` walk stops at the first older commit, so on this
            repository's own history (a back-dated insert sits above the
            2026-10-16 landing) every window check answered on a truncated walk
            — "0 commits in the window", a false ❌ on the session record and a
            false ✅ on reviews queued, with no hint in the output. CL2
            (MAJOR): the floor check passes on a peer's green sha in exactly
            the cancelled-run scenario `RECORD.md` grounds the rule on. CL25
            (note) and CL26 (minor) formed at reconcile. The instrument was
            driven only against fixtures; no live transcript store was read.
            Findings are the principal's to decide (rule 3); nothing was
            applied.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): CL1 — ccclose walks the
        history with `--since-as-filter` (no pre-filter on a git older than 2.37), so a
        back-dated commit no longer hides the window commits beneath it; the same fault
        as `160/920` CV19. Re-check owed, in a drain he orders.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): CL2 — the floor check
        takes the newest window commit the session's own commit commands confirm, and
        says the sha may be a peer's when none is confirmed and more than one reached
        the ref. Re-check owed, in a drain he orders.
