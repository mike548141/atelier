- [ ] **Rule-4 cold pass queued — the staged-plane board check and its doctrine
      sweep (`010/020`, BS1's fund).** Self-authored by the run: its dispatched
      worker built the code, the orchestrator wired the registry and swept the
      doctrine surfaces, so the whole delta is the run's authorship and it
      neither takes nor spawns the pass. *Tier:* Fable, the principal-named
      review tier — checked at selection; a session that cannot honour the bar
      stops rather than takes. *Pass type:* code **and** doctrine cold pass,
      per `method/REVIEW.md` rule 4. *Delta — scoped to paths:* `tools/board.py`
      (the `--staged` / `--from-index` planes and the two `_*_sections`
      readers), `tools/test_board.py` (the `StagedPlane` class),
      `tools/README.md` § *board*, `tools/floor.py` (the `board` Scanner's hook
      argv), `docs/method/CONCURRENCY.md` §§ *On a split board* and *Claiming
      at a dirty primary checkout*, `docs/roadmap/README.md` preamble, and the
      board-store ADR's 2026-09-20 amendment. Landed on `main`, 2026-09-20.
      **The lenses that matter most here:** whether reading the index on both
      sides is genuinely the hook's right question in every case, or whether
      some third state (a merge in progress, a partial `add -p`) makes it the
      wrong one; whether `board.py` importing `harvestscan` at module scope is
      the right way to share the plane vocabulary given `115/080`'s open
      question about a shared harness, and what it does to a child resolving
      tools through `$ATELIER_TOOLS`; whether the registry wiring is as safe as
      its comment claims, given that a previous registry wiring was refused as
      unsafe on 2026-09-19 for a reason that reads similarly; and whether the
      swept doctrine surfaces now agree with each other and with the code, the
      original BS1 defect having been four surfaces asserting a guarantee the
      tool did not provide.
      *Intent record:*
      [`../../sessions/2026-09-20-1053-queue-run-the-loose-ends.md`](../../sessions/2026-09-20-1053-queue-run-the-loose-ends.md).
      `[~]` **CLAIMED 2026-09-25 0705 UTC for the review run** (wt:
      review-batch-0925; brief
      `docs/reviews/2026-09-25-0715-staged-plane-check-cold.md`) by a
      Mike-opened `claude-fable-5-1` session ("Please deliver all fable
      dependent work, and work that would be best delivered using fable") that
      authored none of the delta. Shape, disclosed per rule 4:
      reviewer-plus-orchestrator, both seats Fable — this session writes the
      refs-only brief and holds the `.deferred.md` sibling outside the worktree;
      a fresh Fable subagent it spawns forms every finding and severity. The
      sibling, the intent record and prior verdicts stay unopened by the
      reviewer until its phase-1 findings are committed. Provenance and exposure
      go in the verdict.
      - [ ] 🎯 **The pass RAN 2026-09-26; the cycle CLOSES on this pass (no
            MAJOR) — what remains is decided into the backlog.** The rule-4
            Fable cold pass (taker: a fresh `claude-fable-5-1` subagent under a
            `claude-fable-5-1` orchestrator — the shape disclosed in the claim
            above; the sibling, the intent record and prior verdicts opened only
            after the phase-1 findings were committed) returned
            PASS-WITH-FINDINGS — 0 MAJOR · 3 MODERATE · 6 minor · 3 note →
            [`2026-09-25-0715-staged-plane-check-cold.md`](../../reviews/2026-09-25-0715-staged-plane-check-cold.md)
            (sibling folded in and deleted). SG1 (MODERATE): a non-ASCII item
            file name is C-quoted by git ls-files, so the staged plane silently
            drops the item and the hook passes a stale index; SG2/SG3
            (MODERATE): the sweep deleted the only imperative statement of the
            sibling-dirty stop, and the relaxation put up for ruling must say
            unstaged, since a sibling's staged edit is absorbed into the claim
            commit; SG11/SG12 formed at reconcile. Findings are the principal's
            to decide (rule 3); nothing was applied.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): SG4 — the staged reader lists
        with `--stage` and names an unmerged item once, and an empty (`add -N`) staged item as
        such; SG5 — `harvestscan.git_show` decodes UTF-8; SG6 — a failing `git ls-files` exits
        2, never "not in scope"; SG9 — `test_floor` asserts `--staged` on `board`'s hook line.
        No re-check owed: the pass returned no MAJOR (`320/1290`).
      - SG7 fixed or moot on re-check, 2026-12-20, at 0d03955a: the 2026-11-09 `010/160`
        CHANGELOG entry logs the 2026-09-20 `--staged` work under BA5.
      - Noted 2026-12-27 UTC, queue run 79165f65: no decision of the principal's is left here,
        so the 🎯 is off the state line (the board's legend keeps it for a ruling that is owed).
        Owed: no re-check, since the pass returned no MAJOR (`320/1290`).
