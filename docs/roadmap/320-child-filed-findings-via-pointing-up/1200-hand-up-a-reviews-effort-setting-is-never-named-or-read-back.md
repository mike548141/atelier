- [~] 🔎 (claimed 2027-01-02-1752, session 94708ddd, wt: atelier-qr-9470-doctrine) **A review's effort setting is never named or read back, so a review can run
      weaker than the last one and say nothing** `[M][doctrine][tool]`. A hand-up from a
      private child, 2026-12-15.
  - **The gap.** `REVIEW.md` names the reviewer's tier and the newest version within it.
    It says nothing on effort, the setting for how hard the model works. `ccfleet` names
    none either: a pass takes whatever the user's settings give it.
  - **What happened (measured in the child).** 12 finished passes on one launch route,
    and nine reviewers started by hand, ran at "medium"; 238 others ran at "high".
    The comparison that cleared the route set a medium run beside a high one and did not
    say so. A question about cost found it, not a check.
  - **Why (read from the CLI, and tried on two smaller models).** A reviewer started as a
    sub-agent on another model does not take its session's effort, and `--effort` stays
    with the session's own model. A top-level `effortLevel` in user settings reaches only
    the models on a fixed list in the CLI, so a new version drops to its own default.
    `CLAUDE_CODE_EFFORT_LEVEL` in the environment governs both, resumed reviewers
    included.
  - **Asked for:**
    1. `REVIEW.md`: every reviewer's effort is named at the start and read back from its
       transcript before the verdict is folded, a hand-started one included. A pass at
       another effort is not a verdict.
    2. `ccfleet drain` and `pass`: refuse a review with no effort set in the config's
       `env`, and report the effort each reviewer step recorded.
    3. Which effort a review needs is the principal's to say. None is proposed here.
  - **Not proven:** the fix on the review model itself. No review has run on it yet.
