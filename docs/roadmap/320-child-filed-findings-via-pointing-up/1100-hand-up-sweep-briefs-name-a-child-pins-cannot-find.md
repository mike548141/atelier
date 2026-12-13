- [x] **Hand-up: the fleet worker and adopt prompts verify with `pins.py --child '{REPO}'`, a bare name, and `pins.py` answers "named child not found" when run from inside the child, which is where a worker runs. Several workers on one sweep worked round it with `--child .`.** Reported 2026-12-12 by a private child's sweep orchestrator, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.

      **Evidence.** `skills/fleet/worker-prompt.md` step 1 and
      `adopt-prompt.md` step 2 both say `{ATELIER}/tools/pins.py --atelier
      {ATELIER} --child '{REPO}'`. Run from any directory other than the
      estate root, `pins.py --atelier <atelier> --child '<name>'` prints
      `pins: named child not found: <name>`. With a path (`--child .` from
      the child, or its absolute path) it reports correctly. Reproduced
      2026-12-12. At least five of the 2026-12-11 sweep's 24 workers reported
      it, and each used `--child .` instead.

      **A second report from the same sweep.** Several workers found the
      brief's "current pin" out of date: the survey read it from the
      child's primary checkout, which was behind its own `origin/main`,
      while `sweep.md` step 1 says `--child-ref remote`. The workers
      corrected for it themselves. Worth checking which step filled the pin
      the brief quotes.

      **Options for atelier:** (a) the prompts pass `--child {WT}` (the job
      worktree's path); (b) `pins.py --child` takes a bare name and resolves
      it against `--root` or the atelier checkout's parent before saying
      not found. Recommended: (b), with (a) as the immediate fix.

      ✅ **Done 2026-12-13 (queue run 7191800f, a Sonnet 5.5 worker, Opus 5.5
      orchestrating):** option (b), then (a). `pins.py --child NAME`: a bare
      name that is no directory here is looked up under `--root`, else
      atelier's parent folder (one folder deeper in a grouped estate), and
      stderr names the path used (from a worktree named for the child it is
      the primary checkout, not the worktree). A name that is a directory
      here keeps its old result. A name found nowhere is "not found" with
      every place tried. `--floor` shares the lookup. The worker and adopt
      prompts pass `--child '{WT}'`, the tree being changed. The second
      report: the brief's current pin is `{PIN}`, which ccfleet fills in
      `resolve_pin` by running `pins.py --head --child <primary> --json`
      with no `--child-ref remote`, so it reads the primary checkout's
      working tree. `sweep.md` step 1 and the survey already read the
      remote; the launcher does not. Owed in `instruments/ccfleet`
      (held by another worker, so not changed here): in `resolve_pin`, add
      `"--child-ref", "remote"` to the `pins.py` argv, and in its
      CLAUDE.md fallback read `origin/<default branch>` before the local
      `defref` after a `git fetch -q origin`. Until then `worker-prompt.md`
      tells the worker that the pin in its worktree's `CLAUDE.md` is the
      mainline's and wins over the quoted `{PIN}`. Tests: `test_pins` 61
      (6 new), `test_subject_skills` (one new class).

      ✅ **The launcher half done too (same run, Opus 5.5 inline):**
      `resolve_pin` asks `pins.py` for `--child-ref remote` where the repo has
      a remote. Its `CLAUDE.md` fallback already read the fetched mainline
      before the checkout, so it stays. `test_ccfleet` holds a checkout one
      commit behind its mainline and expects the mainline's pin.
      `review: not warranted`: a wrong pin is named by `pins.py` in the
      worker's own check, and the worktree's pin wins over the quoted one.
