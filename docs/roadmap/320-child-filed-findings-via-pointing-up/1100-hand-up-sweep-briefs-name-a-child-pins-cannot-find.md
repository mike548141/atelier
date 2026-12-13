- [~] (claimed 2026-12-13-1116, wt: atelier-qr-7191-fleet) **Hand-up: the fleet worker and adopt prompts verify with `pins.py --child '{REPO}'`, a bare name, and `pins.py` answers "named child not found" when run from inside the child, which is where a worker runs. Several workers on one sweep worked round it with `--child .`.** Reported 2026-12-12 by a private child's sweep orchestrator, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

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
