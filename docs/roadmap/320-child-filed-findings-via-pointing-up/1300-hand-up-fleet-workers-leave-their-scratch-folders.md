- [ ] **Hand-up: headless fleet workers leave their scratch folders behind, and
      nothing looks.**

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing
      up*. Filed 2027-01-02 UTC by a queue run (Opus 5.6).

      **What happens.** `ccfleet` gives each job `{SCRATCH}`, one folder per
      repo under the kit's `scratch/`. `ground-rules.md` says to write
      nowhere else, and no line says to clear it. `ccclose`'s *Scratch folder
      empty* check reads the session's own scratchpad, not this one, so
      neither the worker nor the sweep's orchestrator is told.

      **Counted on one machine.** Sweeps of 6 to 11 December left 4.3 GB,
      nearly all of it 22 clones in 9 job folders, some holding a private
      repo's files. The sweep of 1 to 2 January left about 0.5 GB more, with
      clones holding commits found in no other place their own remote knew of.

      **Why it matters.** Private files sit in folders no backup, gate or
      record lists. Proving them safe to delete afterwards took far longer than
      clearing them would have: each file had to be compared with the repos.

      **Suggested, none applied:**
      1. In `skills/fleet/ground-rules.md`, after the scratch line: *"Use a
         folder of your own inside it, named for this job. Before your final
         message, clear that folder with one `rm` naming its full path. If
         something must stay, name it in the report with why."*
      2. A `SCRATCH:` line in the final message of `worker-prompt.md`,
         `brief-prompt.md` and `task-prompt.md`: cleared, or what stays and why.
      3. `ccfleet` gives each job its own folder (`scratch/<repo>/<job>/`), and
         its status lists the ones not empty after `DONE`. Listing only: a
         folder can hold the one copy of unlanded work, so the driver should
         not delete.
