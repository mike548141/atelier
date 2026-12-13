- [~] (claimed 2026-12-13-1301, wt: atelier-qr-7191-rules) 🔎 **The four fleet prompts each carry their own copy of the ground rules, and the brief-writer's has lost two** `[S][skills]`.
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
