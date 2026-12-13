- [ ] **Hand-up: the reusable floor workflow checks every commit's signature since adoption, twice, on every push, and the cost grows with each commit.** Filed 2026-12-13 <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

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
