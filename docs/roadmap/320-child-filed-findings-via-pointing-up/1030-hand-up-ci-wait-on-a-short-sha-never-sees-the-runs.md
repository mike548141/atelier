- [x] 🔥 **Hand-up: `gh run list -c` given a short SHA returns no runs, so a session waiting for CI "at the pushed head" polls an empty list until its own timeout, long after CI has finished.** Reported 2026-12-06 by a private child's fleet sweep, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.
      🔥 **The principal asked for it to be fixed as soon as possible**, his
      words verbatim on 2026-12-06: *"yip report it to be fixed ASAP"*.

      **What happened.** A fleet brief-writer (`skills/fleet/brief-prompt.md`)
      pushed its commit, then waited for CI with a loop of its own:
      `gh run list -R <repo> -c <7-character sha> --json status,…` every 15 s,
      up to 40 times, ending when the list was non-empty and nothing was
      queued or in progress. CI started within a second of the push and
      finished green in about 2½ minutes. The loop never saw it: it ran its
      full 10 minutes, the harness moved it to the background, and the writer
      stopped it and re-queried with the full SHA, which found both runs at
      once. About 8 minutes of a one-at-a-time sweep slot were lost on one
      brief. Each of the sweep's briefs, workers and adopt jobs waits for CI
      this way.

      **The cause, reproduced on this repo** (2026-12-06, `gh` 2.96.0):

      ```sh
      F=$(git rev-parse origin/main)
      gh run list -R mike548141/atelier -c "${F:0:7}" --json status -q length   # 0
      gh run list -R mike548141/atelier -c "$F"       --json status -q length   # 1
      ```

      `--commit` matches only the full 40-character SHA. A short one is not an
      error: it returns `[]`, which reads as "not started yet", so every wait
      built on it polls to its timeout. An empty list reads the same as a
      blind query.

      **Where the house steers sessions into it.** The fleet prompts tell the
      session to watch CI with `gh run list -R {GH} -c <sha>` and leave the SHA
      unspecified, and a session naturally passes the short one it just
      printed: `skills/fleet/brief-prompt.md` method step 4,
      `skills/fleet/worker-prompt.md` task step 3,
      `skills/fleet/adopt-prompt.md` step 4, and the orchestrator's own check
      in `skills/fleet/briefs.md` step 5. Other skills and doctrine that say
      "CI at the pushed head" may carry the same form; this hand-up did not
      sweep them.

      **Owed (the child's suggestion; the design is atelier's):**
      1. Every prompt and skill that tells a session to check CI at a commit
         says the full SHA (`git rev-parse HEAD`), or better, names one way to
         wait that cannot miss: `gh run watch <run-id> --exit-status` on the
         run IDs listed for the full SHA.
      2. Better still, one small instrument that waits for every run at a
         commit, resolves the SHA to full itself, ends when they end, has a
         timeout, and says plainly when no run exists for that commit, so no
         session hand-rolls the loop. It sits beside the existing *A wait the
         worker writes must be able to end* rules (`CONCURRENCY.md`, from
         `210/690`). Those rules hold here: this loop could end. What it could
         not do was see the thing it was waiting for.
      3. The house already knows this, but only in a code comment:
         `instruments/ccclose` `checkFloor` passes the full SHA, with the comment
         `// full sha: a short one silently returns []`, and treats an empty
         list as a warning rather than a pass. That lesson never reached the
         prompts, which is the gap here. A grep of `tools/`, `instruments/`,
         `.github/` and `skills/` for `run list` found only `ccclose` and the
         fleet skill texts above. Their `gh run list -L 3` reads of a repo's
         latest runs are not affected.

      **Not fixed in passing:** reported first, under the child's rule that a
      defect is reported before it is worked around. The sweep that found it
      carries on as written.

      ✅ **Done 2026-12-06 (queue run 862b74c2, `atelier-7d`, Opus 5.5 orchestrating Sonnet 5.5 workers, principal-opened by `/atelier:work run`):** `instruments/ccci` (`ccci wait`) is the
      one CI wait: it widens the revision to the full SHA, keeps its own
      clock (no `timeout`), and exits 0 every run passed, 1 one failed or was
      cancelled, 2 no run exists for the commit, 124 still going at its
      timeout. `skills/fleet/` `brief-prompt.md`, `worker-prompt.md`,
      `adopt-prompt.md`, `task-prompt.md`, `briefs.md` and `sweep.md`,
      `RECORD.md`, `TOOLBOX.md` and the dispatch brief name it. Tests:
      `instruments/test_ccci.py` 42; full suite green at the landing.
      Commitment: every fleet session's CI verdict.
     
 
      Worst failure: a false exit 0, CI read green when it is not; it waits
      for two matching polls, but a workflow that appears only after the
      first two polls could still be missed.
      Why the floor misses it: the tests answer from a stub `gh` and a fake clock, and a
      wrong green looks right until a missed red surfaces later.
      review: queued, `160/2060`.
