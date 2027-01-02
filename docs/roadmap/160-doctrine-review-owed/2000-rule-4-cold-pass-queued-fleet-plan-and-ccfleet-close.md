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
      **Brief written 2026-12-06 UTC:**
      [`../../reviews/2026-12-06-0239-fleet-plan-briefs-and-ccfleet-close-cold.md`](../../reviews/2026-12-06-0239-fleet-plan-briefs-and-ccfleet-close-cold.md),
      pinned at `92375bd9`, finding prefix `FP`, one brief over the six
      commits (`9ee56e02`, `4c087911`, `76edb601`, `713e4452`, `dc524144`
      and the follow-on `0da09bf5`, added by the brief-writer as part of
      step 5's concurrency text). Its held-back sibling (5 questions, 5
      facts, 3 observations) is held user-local, outside the repo, every
      worktree and every scratchpad. Written by headless brief-writer
      `7f73ffe4` (Opus 5.5), started by a fleet health sweep (orchestrator
      `5ceec9c9`), itself run from `brief-prompt.md`, part of the subject;
      neither wrote any part of the subject, and both are barred from
      running the pass. No pass run: queued, waiting on the principal's
      approval of the review tier.
  - **Review bar:** not-owed · 2027-01-02 · by c569bb71 · at 27d5a61d
    - Covers: fleet plan, fleet briefs and ccfleet close
    - Caught by: the ordered full pass 160/2250 reads the whole of ccfleet and the fleet
      skills as they stand today
