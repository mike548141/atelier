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
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): CL3 CL5 CL6 CL7 CL10 CL11
        CL12 CL13 CL14 CL18 CL19 CL20 CL21 CL22 — ccclose now warns on claims whenever the
        window is unknown (CL3); counts only net-new ⏳ lines (CL5); lists the plain close
        phrasings and question-form checks, and tidy/clean up only beside an object (CL6);
        lists `commit -n`, autostash, wholesale revert, `git clean`, `stash -u`/`drop`,
        `branch -D` and forced worktree removal, and no longer calls SSH signing "switched
        off" (CL7); runs board.py under `python3 -B`, with a NOTES trust sentence (CL10);
        warns on a skipped, neutral or unknown floor conclusion (CL11); counts the CI
        workflows, the hook, `.atelier-floor.json`, `CLAUDE.md` and the board legend as
        doctrine paths (CL12); seeds the claim prefix from a path-named transcript only
        when its name looks like a session id (CL13); words board.py's exit 1 as "stale
        index or item problems" (CL14); fails a branch created in the window at an old
        tip, by its reflog (CL19); says "nothing applicable to check" over a non-repo or
        no window, and "none" for an empty model list (CL20); the man page and design say
        to run it from the main checkout (CL21); a gh that does not answer is said to be
        slow, never "not installed" (CL22, the same fault as `160/920` CV3). CL18: tests
        for the index lock, unknown conclusions, both window bounds and claims with no
        window, each checked to fail on its mutation. Re-check owed, in a drain he orders.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): CL17 — the 2026-10-16
        CHANGELOG entry now says ccclose was installed the same day (`09a61b4`). Re-check
        owed, in a drain he orders.
      - Not built 2026-12-20 under 420/060: CL10's resolution order — a choice: running
        atelier's board.py before the repo's own changes whose code a check executes;
        the order is documented and left for his ruling.
      - **Re-check briefed 2027-01-02 UTC, review NOT run; waiting on the principal's approval of
        the review tier:**
        [`2027-01-02-1042-ccclose-major-fixes-recheck-cold.md`](../../reviews/2027-01-02-1042-ccclose-major-fixes-recheck-cold.md),
        finding prefix `KR`. One brief, one pass and one verdict for four items: `CL1` and `CL2`
        here, `LE1` (`160/996`), `CW1` (`160/1010`) and `FA1` (`160/1350`), each answered in its own
        right, with every other repair those items record. It judges `ccclose` as it stands at
        `7229ec69`. Its held-back sibling is user-local, outside the repo, every worktree and every
        scratchpad. Written by headless Opus 5.6 brief-writer `88a03737`, started by a fleet health
        sweep (orchestrator session c569bb71-4321-4a72-949f-63b12b8cb34e). Neither may run it, nor
        may any session these items name or any that wrote part of the subject.
        - It names the reviewer's effort as `high` and gives the command that reads it back from
          the reviewer's transcript. A verdict at any other effort is not accepted.
        - Outside it: the open choices `CL4`, `CL8`, `CL25` and `CL10`'s resolution order, and the
          passes of `160/1950` and `160/2180`.
      - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: ccclose's fixes CL1, CL2, LE1, CW1 and FA1, one brief for four items
        - Commitment: a session is told it may close on this report
        - Worst failure: lost work or a rerouted delete is not named
        - Why the floor misses it: the report reads clean, and refusal wordings are
          open-ended
