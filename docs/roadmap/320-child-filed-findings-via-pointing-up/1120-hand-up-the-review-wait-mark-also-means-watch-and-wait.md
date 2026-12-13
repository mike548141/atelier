- [~] (claimed 2026-12-13-1145, wt: atelier-qr-7191-wrapper) **Hand-up: ⏳ is used for a review waiting to run, a watch, and a plain wait alike, so a board's ⏳ count is not its review queue. And the fleet view calls a child's hook wrapper current on a substring test, so a wrapper can drift from the sample unnoticed.** Reported 2026-12-12 by a private child's sweep orchestrator, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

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
