- [x] **Hand-up: `pins.py` reads each child's pin from its local checkout, so after a fleet sweep's workers push from their own worktrees it reports gaps that are already closed.** Reported 2026-12-06 by a private child's `/atelier:fleet plan` run, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.
      One finding, measured; no wrong action taken on it yet.

      **What was found.** `pins.py` fetches atelier and measures against
      atelier's `origin/main`, but it reads each child's pin from the
      child's working tree. A sweep's workers bump the pin in a worktree
      and push from there, so the child's main checkout keeps its old pin
      until someone pulls it. In the middle of a sweep, `pins.py --json`
      over 23 children read 15 of them as 943 behind with the floor moved.
      Their `CLAUDE.md` on the remote's default branch, read through `gh api`,
      put the same 15 at 3 to 7 behind. The tool's verdict for those 15
      was true of the disk and false of the fleet.

      **Why it matters.** `skills/fleet/sweep.md` uses `pins.py` twice: to
      survey in step 1, and in step 6 to verify every worker's claim
      (*"`pins.py` for the fleet"*). A verification read from stale
      checkouts either fails workers that landed or, after someone pulls,
      passes on whatever the disk holds. `skills/fleet/plan.md` takes the
      pin gap "from `pins.md`'s source and no other", so a plan made during
      or after a sweep over-prices the work by re-planning repos already
      done. `--head` doesn't help: it changes atelier's side, not the child's.

      **Asked:** that `pins.py` can read a child's pin at the child's own
      published mainline, for example a `--child-ref origin/<default>`
      that fetches the child and reads `CLAUDE.md` there, or a field
      saying the local pin differs from the remote's. And that `sweep.md`
      step 6 and `plan.md` name that reading. The child does not pull its
      siblings' checkouts to work around it: they may hold other sessions'
      work.

      ✅ **Done 2026-12-06 (queue run 862b74c2, `atelier-7d`, Opus 5.5 orchestrating Sonnet 5.5 workers, principal-opened by `/atelier:work run`):** `tools/pins.py --child-ref remote`
      fetches each child's remote (remote-tracking refs only, never its
      branch or tree), reads `CLAUDE.md` at the child's default branch, and
      reports `remote-unread` (exit 2) rather than falling back to the local
      pin; `--json` carries `local_pin`, `remote_pin` and `pin_differs` in
      either mode. The default stays offline. `skills/fleet/sweep.md` steps 1
      and 6, `plan.md` and `pins.md` use the flag. Tests: `test_pins` 55
      (11 new); full suite green.
      Commitment: the sweep's survey, its step-6 check
      that workers' pin bumps landed, and the plan's sizing.
      Worst failure: a
      stale `origin/HEAD` (a default branch renamed after cloning) reads an
      old branch, so an unlanded bump verifies as done, silently.
      Why the floor misses it: the tests use a clean bare remote,
      and a wrong read is well-formed output.
      review: queued, `160/2060`.
