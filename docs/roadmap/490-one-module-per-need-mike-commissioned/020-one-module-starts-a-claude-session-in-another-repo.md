- [ ] 💡 **One module starts a Claude session in another repo, so the usage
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
