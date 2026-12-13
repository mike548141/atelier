- [x] **Hand-up: the reusable floor workflow checks every commit's signature since adoption, twice, on every push, and the cost grows with each commit.** Filed 2026-12-13 <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.

      **Measured 2026-12-13, in a child with 2,963 commits past its
      boundary.** One `floor` run took 112 seconds. The two signature steps
      took 31 and 38.5 of them; all the scans together took 28. GitHub bills
      whole minutes, and 24% of that day's runs were billed 3 minutes,
      against none a month before.

      **Why.** `floor.yml` runs `signscan.py` with
      `--boundary <adoption commit>`, so it runs `git verify-commit` on each
      commit from adoption to head. The second step runs the same scan again
      with `--json`, only to pick out the commits GitHub made itself. Both
      steps only warn.

      **What it costs.** With the steps down to a few seconds, that child's
      run should fit in one minute: about 1,050 minutes a month, US$6.30 at
      list price. An estimate, not tried. Every child that calls the workflow
      with a boundary pays its own share, rising as its history grows.

      **Suggested, none applied:**
      1. Run the scan once, keep the JSON, and let the second step read it.
         No check is lost, and it should save about a third of the run.
      2. On a push, check only the commits that push added, and leave the
         full history to a scheduled run. To weigh: a first push, a force
         push, and a change to the trust list each still need the full range.

      ✅ **Suggestion 1 done 2026-12-13 (queue run 7191800f, Opus 5.5):** `signscan`
      takes `--json-out`; the first step keeps its report and the second reads it,
      in `floor.yml` and in atelier's own `ci.yml`. The scan also reads up to
      eight commits at once. **Measured on atelier's CI, 3,300 commits:** the two steps
      went from 88 and 100 seconds to 45 (12 for the scan, 33 for one call to
      GitHub per commit it made itself, which a child with few of those barely
      pays). Children call the workflow at `main`, so they have it from their next
      run. Every commit from the boundary is still verified on every run, so
      suggestion 2 is not taken: it would drop checks to save what is now a few
      seconds.
      review: not warranted (the step only warns, its printed coverage line counts
      the commits and signatures each run, and a missing report fails the step).
