- [ ] ⏳ **Rule-4 cold pass queued: `/atelier:fleet plan`, which sizes and
      prices a sweep before it launches (`210/750` point 1), and `ccfleet
      close`, which checks every session a drain launched (`210/740`).** The principal
      will approve many headless sessions on a lapsing weekly budget from
      this table. The authoring session (queue run 73f853c9, `atelier-19`,
      Opus 5.5 orchestrating an Opus 5.5 worker, principal-opened,
      2026-11-30 UTC) queues this and does not take it. Owed reviews run in
      the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `skills/fleet/plan.md` (new),
      `skills/fleet/SKILL.md`, the pointer added before step 1 of
      `skills/fleet/sweep.md`, the action count in `README.md` and
      `.claude-plugin/*.json`, and `tools/test_subject_skills.py` (the
      commit that builds `210/750` point 1, on `main`, 2026-11-30);
      `instruments/ccfleet` (`close` and `stamp_dir`), `instruments/man/ccfleet.1`,
      `instruments/test_ccfleet.py` (`FleetClose`) and the sentence added to
      `skills/review/run.md` § *Close* step 6 (the commits that close
      `210/740` and fix the same-second worktree collision). **Widened
      2026-12-05** (session bb956ba7, one open pass per subject):
      `skills/fleet/briefs.md` (new, `/atelier:fleet briefs`), the bar skip
      (d) and the owed sentence in `skills/fleet/brief-prompt.md`, step 6a,
      step 5's concurrency (no `--max`; the config's `max_concurrent`) and
      the limits line in `skills/fleet/sweep.md`, and the router, manifests,
      `README.md` and test lines that list it, and the **sent back** rows
      added to `skills/review/plan.md` steps 1 and 5 (intent record
      [`../210-instruments-open-features/820-a-fleet-command-that-writes-only-the-owed-briefs.md`](../210-instruments-open-features/820-a-fleet-command-that-writes-only-the-owed-briefs.md)).
      Extra question for the pass: can a writer's skip (d) send back a review
      that is owed, and would anything but the principal's reading of the
      report catch it.
      *Intent record:*
      [`../210-instruments-open-features/750-a-fleet-sweep-is-sized-and-paced-before-it-launches.md`](../210-instruments-open-features/750-a-fleet-sweep-is-sized-and-paced-before-it-launches.md).
      *The bar, answered.* What rests on it: the principal's approval of a
      sweep's spend. Worst failure: a confident but wrong share leads him
      to approve a sweep the budget cannot cover (a calibration taken over
      another model mix, or one thin measurement standing in for every
      repo). Why tests and use would not surface it: the tests pin wording
      only; a wrong estimate shows only after the budget is gone. For
      `ccfleet close`: a repo missing its session record reads clean (a
      wrong id or repo, a misread `session-record` result); the tests stub
      `ccclose`, so a schema change in its JSON would pass them.
      *Questions for the pass:* is the cost source (`run-<label>.out` to the
      session's JSON log, `ccrepo` as fallback) exact; is the meter
      calibration sound, or should the plan refuse a share without one; does
      the plan stay strictly read-only (the `pins.py` fetch aside); does it
      drift from `sweep.md`'s job list, which it reads rather than copies.
      *Test evidence at authoring:* `tools/test_subject_skills.py`,
      `tools/test_templates.py`, the atelier-menu, allowmarker, report and
      floor tests, and blockscan, all clean.
