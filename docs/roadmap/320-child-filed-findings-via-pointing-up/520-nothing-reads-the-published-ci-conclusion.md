- [x] 🔎 **Hand-up: nothing at session open, or before "verified", reads the
      repo's published CI conclusion** `[S][doctrine][tools]`. Handed up by a
      child's queue run on 2026-10-05 over the cross-session channel, under
      `PROPAGATION.md` § *Pointing up*. **Evidence, as the child reported
      it:** the child's GitHub CI was red for about four weeks, across dozens
      of pushes and several orchestrated runs, and no session noticed. It
      was found only because a worker went looking (`gh run list`,
      `gh run view --log-failed`). There were two stacked causes. A type-check
      step failed, which masked a test failure behind it. That test failure
      came from a CLI library forcing terminal output when `GITHUB_ACTIONS`
      is set, so local suites were always green: the class in memory as
      env-gated test failures. The floor hook runs no type-check, and nothing
      at session open reads CI state. So "suites green locally, floor green"
      read as healthy while the published gate was red. The child has fixed
      both causes and carries its own record.
      **The gap:** no house rule says a session reads the repo's CI
      conclusion at open, or before it declares work verified. The
      session-open steps cover git and pin drift only. The child named two
      possible shapes and evidenced neither: a session-open `gh run list`
      check in the child block, or a floor advisory that reports the last CI
      conclusion for HEAD's parent. atelier's own close discipline already
      reads the pushed floor run (memory: *the all-clear is the pushed floor
      run*), so the rule exists in practice here and is missing from the
      shared doctrine. Whether it becomes doctrine, and in which shape, is
      for the ruling round.
      🧩 **Tool half built 2026-12-13 (queue run 7191800f, a Sonnet 5.5 worker, Opus 5.5 orchestrating):**
      `ccopen` gains a tenth read, *Published CI*, after the hand-up PRs: one
      `gh run list --branch <default> --event push --limit 100` call, each
      workflow judged on its newest commit with a finished, non-cancelled run
      (a cancelled run is looked past and the distance said; a run still going
      is named). ✅ all green; ❌ any red, naming the workflow, commit, run URL
      and the date of the first red after the last green ("at least" when the
      list ends first), and the closing verdict says *CI red since …: fix it,
      or say who holds it, before calling anything verified*; ⚠️ unknown when
      `gh` is missing, unauthenticated or failing, or every run is cancelled;
      ➖ with no GitHub remote or workflows. The run conclusions are
      `ccclose`'s own (`runState`, factored out of `checkFloor`, which now
      uses it), so the close and the open read them one way. Design, man page,
      README and tests (`instruments/ccopen.test.js`) are updated. **Still
      open:** the doctrine half, whether a child's standing rules must name
      this read (the session-open step, or a floor advisory), is for the
      ruling round and is not decided here.
      ✅ **Closed 2026-12-13 (same run): no separate rule is added.** The read now
      happens wherever `ccopen` runs, which the session-open prompt makes the
      first act, and a red is in its closing verdict. A line in each child's
      standing rules would be a second copy of it, and prose is what was skipped
      here in the first place. If a session in a child opens on a red and does not
      say so, reopen this. `review: not warranted`: it is an advisory line at
      open; a wrong green is still met by the close's own floor check at the
      pushed head and by GitHub's red mark.
