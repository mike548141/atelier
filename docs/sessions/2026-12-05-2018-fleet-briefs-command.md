# 2026-12-05 20:18 UTC — `/atelier:fleet briefs`, the briefs-only fleet command

**Session:** `bb956ba7` (messaging name `atelier-fe`), Claude Opus 5.5, principal-opened,
single-agent, in worktree `fleet-briefs`. No Fable model; no review was run.

## What was done

- **`210/820` built:** `skills/fleet/briefs.md`, the action `/atelier:fleet briefs`, on the
  principal's words (quoted in the item). It finds the owed, unbriefed reviews through
  `/atelier:review plan`, shows the list, drives one headless Opus brief-writer per brief
  with `--serial-per-repo`, verifies each at the pushed head, re-plans, and reports. It is
  now the one home of fleet briefing; `sweep.md` step 6a runs its steps.
- **The bar in the writer:** `brief-prompt.md` method step 2, skip (d), a clear fail of
  REVIEW.md's bar after reading the subject in full; never for a pass the principal ordered;
  borderline briefed; a `🎯 Not owed, for the principal` line under the pointer, as the
  2026-11-30 bar check did.
- **Defect found and fixed in the same change, recorded in `210/820`:** `brief-prompt.md`'s
  definition of *owed* left out the review pointer the plan counts first.
- Router table and description, `README.md`, both manifests (eighteen actions), a pinning
  test in `tools/test_subject_skills.py`, and the changelog.
- **Cold pass:** joins the open, unbriefed `160/2000` on `skills/fleet/` (widened), one open
  pass per subject. Runs in the next drain.

## Decisions and caveats

- The name `briefs`, plural, keeps it apart from `/atelier:review brief` (one subject).
- A typed command is the go-ahead; reached on a casual phrase, it asks once before starting.
- Not run against the estate in this session: the first real use is the principal's.
