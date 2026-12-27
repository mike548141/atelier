- [x] **Hand-up: ⏳ is used for a review waiting to run, a watch, and a plain wait alike, so a board's ⏳ count is not its review queue. And the fleet view calls a child's hook wrapper current on a substring test, so a wrapper can drift from the sample unnoticed.** Reported 2026-12-12 by a private child's sweep orchestrator, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.

      **⏳.** Two workers on the 2026-12-11 sweep reported it
      independently. In one child, 6 of 9 ⏳ lines are not review waits. In
      another, the index summary says 41 ⏳ / 25 🎯 while a state-line count
      says 27 / 28. `/atelier:review plan` and the sweep's "reviews pending"
      column both read ⏳ as owed reviews. Options: a review-only marker, or
      a rule that ⏳ means a review wait and nothing else, with the watches
      moved to another mark. Atelier's call.

      **Hook wrapper drift.** Held unfiled on a child's board since its own
      cold pass (act 2, angle 5): the fleet view's hook check passes a
      child's `.githooks/pre-commit` when the sample's key line appears in it
      as a substring. A wrapper that has drifted from the sample in any other
      line still reads current. A separate sweep worker found one child's
      wrapper older than the sample (it lacks the "python3 missing"
      message), and nothing flagged it. Option: compare the wrapper to the
      sample with the child's sanctioned fill-ins normalised, as `pins.py
      --floor` does for the floor block.

      ✅ **Hook-wrapper half done 2026-12-13 (queue run 7191800f, a Sonnet 5.5 worker,
      Opus 5.5 orchestrating):** `tools/floorfleet.py` no longer calls a hook
      current because `floor.py` appears in it. `shim_state` and `hook_state` now
      compare the file with `tools/pre-commit.sample` (`compare_hook`): line endings
      and trailing space are the only fill-ins, because the sample has no placeholder
      and a repo's own decisions live in `.atelier-floor.json` and git config. New
      state words: `drifted` (a line of code differs) and `reworded` (the code is the
      sample's, comments or blank lines differ), each on its own line of the board,
      amber, with no exit code changed. The sample is read as at the child's pin, as
      `pins.py --floor` reads the floor block, so a child is blamed for what it changed
      and never for atelier moving on; the cost is that a hook equal to an old
      sample reads `current` until a bump. A first run over this machine's repos found
      7 current and 19 drifted, none reworded: nine differ by one changed message
      line, the rest by more, so those hooks predate the sample's present form. **Still owed:** the ⏳ half
      (a review-only marker, or one meaning for ⏳).
      A sweep now also re-copies a hook the view calls `drifted` (`sweep.md` step 1),
      which is what brings the 19 back to the sample.
      review: not warranted (hook half: a word in a report that never changes an
      exit code, and the file it describes is there to compare).
      ✅ **Closed 2026-12-27** (queue run 79165f65). The ⏳ half is done too: ⏳ means
      one thing, a review that is queued and has no verdict. The board's legend says
      so (`130/020`, 2026-10-05), the board template every new child gets says so
      (2026-11-20), and `pointerscan` warns on three ways a mark goes stale. The
      marks on a child's own board that mean something else are that child's to
      change.
