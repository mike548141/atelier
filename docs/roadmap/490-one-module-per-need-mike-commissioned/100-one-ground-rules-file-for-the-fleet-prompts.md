- [x] 🔎 **The four fleet prompts each carry their own copy of the ground rules, and the brief-writer's has lost two** `[S][skills]`.
      Found 2026-12-13 by the census of repeated code (queue run 7191800f, `490/010`,
      `docs/method/census/2026-12-13-1155-repeated-code.md`, which holds the runs).
      *Need 8.* `worker-prompt.md`, `task-prompt.md` and `adopt-prompt.md` hold the
      same rules nearly word for word; `brief-prompt.md` rewords them and lacks
      the rule to run test suites niced and one at a time, and "if any of those
      is the fix, stop at the report". Four edits were needed the last time a
      rule changed.
      **Done means:** one rules file in `skills/fleet/`, filled into each prompt by
      `ccfleet` as a named blank, the way the landing rule already is; what is
      true of one prompt only stays in that prompt; `ccfleet check --prompt`
      fails when the blank is unfilled.

      ✅ **Done 2026-12-13 (queue run 7191800f, Opus 5.5):**
      `skills/fleet/ground-rules.md` holds the ten rules, and each prompt has one
      `{GROUND_RULES}` line plus what is its own. `ccfleet` puts the file in before
      it fills any blank, so the rules' own blanks are checked too, and a missing
      file refuses the launch. The brief-writer gets back the two rules it had
      lost, and the launcher's worktree rules. Two wording changes for sharing:
      the atelier-checkout rule now reaches the task prompt, which needs `ATELIER`
      set; and the approval for review-tier work moved to a line of its own in
      each prompt, with the brief-writer's saying there is none.
      review: not warranted (the same rules, moved; `test_subject_skills.py` holds
      each to one copy in every prompt as a session gets it).
