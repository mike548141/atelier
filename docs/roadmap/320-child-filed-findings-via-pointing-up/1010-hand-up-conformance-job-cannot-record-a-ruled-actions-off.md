- [~] 🔎 **Hand-up: the estate conformance job has no way to record a child whose Actions are off by the principal's ruling, so one ruled choice keeps the whole job red every day.** Reported 2026-11-30 by a private child's work run, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.

      **What was seen.** The scheduled job (`tools/floorfleet.py
      --from-github --status --check`) has failed on every daily run since at
      least 2026-11-25. Read from the run log, not the conclusion: every
      enrolled child reads `run:passing` except three. One has Actions
      switched off at the repo level **on the principal's recorded ruling**
      and reads `run:no-runs`. Two were created recently with no workflow on
      GitHub and read `absent` / `run:unregistered`; at least one of those is
      recorded in its owner's board as running without CI on purpose.

      **Why it is the house's.** floorfleet treats `actions-off` and
      `no-runs` as red by design (its docstring: never green), which is right
      for a repo that is off by accident. For a repo that is off by ruling,
      the result is the state `115/140` named: a control that is red every
      day, so a real red elsewhere in the estate is invisible behind it. The
      tool already has a word for a deliberate freeze (`pinned`, "fine if
      deliberate; check that it still is"), but none for a ruled Actions-off
      or a ruled no-CI child.

      **What would close it (a suggestion, the design is atelier's).** A
      declared, dated exemption the child carries (in the spirit of a
      disabled check's review-by date, `020/170`), read by floorfleet and
      shown as its own non-red state with the ruling's date, which goes red
      again once the review date passes. Without one, the only ways to green
      are to run Actions against the ruling or to leave the job red.

      The per-repo detail (which children, which rulings) is held in the
      private estate root, not here.

      🔒 CLAIMED 2026-12-05T14:58Z (claimed 2026-12-05-1458, wt:
      atelier-qr-3649-floorfleet) by queue run 3649656e: a declared, dated
      ruled-off state in floorfleet.
