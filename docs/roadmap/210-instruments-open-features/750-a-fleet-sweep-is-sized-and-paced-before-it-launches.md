- [x] 🔎 **A fleet sweep is sized and paced before it launches, the way a review drain
      is** `[M][tool]`. A hand-up from a private child, raised 2026-11-30 while planning an
      estate-wide catch-up: 25 of 25 pinned children were behind origin/main, 19 of them
      with the floor moved, and the largest group was 865 commits behind. The principal
      agreed to run `/atelier:fleet sweep` this week, a few repos at a time, and asked
      for these points to go to atelier's board, verbatim: *"also feed this to atelier for
      its board to improve / address these points"*.
      1. **No spend estimate before launch.** `/atelier:review plan` sizes a drain and
         prices it per budget before anything runs. A sweep reports hours only afterwards
         (`sweep.md` step 7). The principal has to approve many headless Opus sessions on
         a lapsing weekly budget with no figure in front of him. **Owed:** a
         `/atelier:fleet plan` action (or a dry-run step in `sweep`) that lists each repo,
         its pin gap, whether the floor moved, the jobs it would run and an estimated
         share of the weekly budget, then asks once.
      2. **No load, heat or pace governor.** `ccfleet` runs a fixed ceiling, and its
         `gate` is read once at start (`210/730` item 3). A drain on 2026-11-30 peaked at
         load about 340, with heat capping the CPU at 37–64% most of the morning. It
         needed a watching session to lower the ceiling by hand. This is `320/980`, which
         is already filed. This item adds only the measurement, and asks that the
         governor serve `sweep` as well as `review run`, since a sweep can start a
         session in every child.
      3. **Not a gap, recorded so it is not re-raised:** the long reads. The step-2
         digest is written once per origin/main SHA and shared by every worker. Each
         worker reads the floor diff in full plus the digest (`worker-prompt.md` step 1),
         not the whole delta, so a large gap is read once, not once per repo.

      **Point 1 built, 2026-11-30 (queue run 73f853c9):**
      `skills/fleet/plan.md`, a read-only `/atelier:fleet plan` that lists
      each child's pin gap, floor move, CI and the jobs a sweep would start,
      priced from past sweep jobs' measured cost (median to maximum, with
      the count; "no measurement" rather than a guess) and turned into a
      weekly-budget share only through a stated meter calibration. Measured
      at build: 1 of the live sweep config's 22 run logs carried a cost, so
      early plans will mostly read "thin". Cold pass queued at `160/2000`.
      **Closed 2026-11-30:** nothing more is owed here. Point 2's
      measurement is now on `320/980`, which owns the governor; point 3
      needs nothing. The cold pass at `160/2000` is tracked there.
