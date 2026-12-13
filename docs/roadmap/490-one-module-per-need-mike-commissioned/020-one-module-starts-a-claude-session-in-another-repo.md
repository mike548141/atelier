- [x] 💡 **One module starts a Claude session in another repo, so the usage
      bills that repo; every tool that needs one calls it** `[M][build]`. Mike's
      own example of the defect (words in this section's README).
      Filed 2026-12-05 by session bb956ba7.

      **What it owns:** the worktree whose basename is the target repo; the
      session id given up front; the settings that make the config the whole
      grant (user-level allow rules dropped, guards kept); stdin from
      `/dev/null`; the private-name guard on the prompt and on the appended
      user-level instructions; the time limit; reading the result and the
      cost; cleaning up only what it can prove is spent. `ccfleet` holds the
      strongest copy today, so the module is most likely carved out of it,
      with its tests.
      **Callers to move:** `ccfleet` (drive, drain, run, resume), `cclimitwatch`
      (its probe and relay), `tools/modelguard.py` where it launches, and any
      private-repo copy `010` finds (told to Mike before it moves, `450`).
      **Done means:** no `claude -p` call or Agent SDK launch outside the
      module, held by `040`'s check, and each caller's tests still green.
      Waits on `010`'s choice of where shared code lives.

      **2026-12-13, from the census (`010`):** `tools/modelguard.py` launches
      nothing (it is a hook that reads commands), so it is not a caller.
      `ccfleet`'s usage reading is a second launch and belongs in the module.
      Split it: the small half (build, run, stop, read) is all `cclimitwatch`
      needs; worktrees and guards stay with `ccfleet`. One private child still
      runs its own launch lane.

      **Built 2026-12-13 (queue run 7191800f), the small half the census named:**
      `instruments/claudecall.py` builds the launch line, starts the session (no
      stdin, its own process group), ends the group, and runs a short call to its
      end. `ccfleet` uses it for every session and for the weekly meter;
      `cclimitwatch` for its probe and its relay. No other tracked code here holds a
      `claude -p` call, and `tools/test_one_module.py` now allows no exception.
      Worktrees, settings, the private-name guard and claims stay in `ccfleet`, where
      they have one caller. **One behaviour change:** a short call that runs out of
      time now ends everything it started. Before, only `claude` itself was ended, and
      a child of it holding the output pipe could keep the caller waiting past its
      limit. A private child's own launch lane is that repo's, and moves only on
      Mike's word (`450`).
      review: not warranted (the same launch lines from one place, held by both
      tools' own tests; a launch that broke would stop the next run at once, in sight)
