- [x] **Worth watching, not yet worth mechanising.** The cancellation is correct
      behaviour — `cancel-in-progress` is what stops a busy ref burning Actions
      minutes on superseded trees, and the estate's minutes are a real pool. So
      the fix is a reading discipline, not a config change. Whether it recurs
      often enough to earn a check (a close-time probe that refuses to report
      green on a `cancelled` conclusion) is left for evidence: this is instance
      one, and one instance grounds a clause, not a build.
      ✅ **Closed 2026-12-27** (queue run 79165f65). The probe this left for later
      was built with the close-out checker: `instruments/ccclose` (2026-10-17) fails
      its floor check when a run at the pushed commit ended `cancelled`, and says
      "cancelled is not a pass; re-run on this sha".
