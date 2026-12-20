# 2026-12-20 15:50 UTC — brief-writer for `160/2220`: the repo-groups design briefed

**Session:** transcript id `0b3ce229` (messaging name `atelier-cf`), Claude Opus 5.5, a headless
brief-writer started by a fleet health sweep, orchestrator session 5ec7b52c, in its own detached
worktree. No review-tier model was used, and no review, review-tier work or cold pass was run.

## What was done

- **Moving subject ruled out first:** `cclive` showed no claim on `160/2220`, `320/960` or
  `390/010`, and no brief for the design existed. The design's last change is `77b6b868`
  (2026-12-15 NZDT); nothing later touches it or its intent items. The design's four asks are
  open as questions 12 to 15 of `420/070`, unanswered.
- **Read the subject in full:** the pointer, both intent items, the design at HEAD (body-free
  diff of `7aa2b450` through `coldsweep`), and the tools whose behaviour it describes.
- **Owed:** a design others build to, which forecloses two alternatives and recommends building
  less than the principal picked; nothing is built, so no check reads it.
- **Re-ran the design's dry-run table** on throwaway repos with the real tools, by a script now
  embedded in the brief: the floor's CI plane, `board.py`, `sizescan` and `ccopen` treat a
  declared satellite and a lost board alike; `harvestscan` warns on the deleting commit only, as
  the correction `77b6b868` says. The `ccclose` rows were not reproduced end to end (they need a
  session that touched only the satellite); the brief says how to re-drive them.
- **Brief written:** `docs/reviews/2026-12-20-1556-repo-groups-design-cold.md`, landed as
  `c61a1ee6`. Finding prefix `GR`. Its held sibling is user-local, outside the tree. The delta
  is the design as it stands at HEAD, `7aa2b450` through `77b6b868` (a correction landed after
  the pointer's bound). Twelve assumptions to attack; the checklist over the brief exits 0. It
  bars this brief-writer, queue run `4817868d`, and `Started by: 5ec7b52c`, and marks every read
  of a private repo or the estate root as not to be run, since the record is public. It is
  queued, waiting on the principal's approval of the review tier.
- **One draft fix before any commit:** a hand-run of the floor's CI plane flagged the dry-run
  script's placeholder git email in the brief (`leakscan:email`). The placeholder was the
  brief-writer's own and needed no email shape, so it became a bare `t`; the script re-ran with
  the same results. No hook refused a commit.
- **Board:** `160/2220` carries the review line. Board index rebuilt (no change).
- **CI:** `floor` at `c61a1ee6` failed (run 50647695649) in the tool test suite:
  `test_session_close_single_source` (`test_action_body_is_pinned`,
  `test_action_reads_the_committed_copy_not_the_working_file`,
  `test_action_says_what_happens_without_a_checkout`). Not this commit's doing. It touched only
  a review brief and a board item, and the same tests have failed at every finished `floor` run
  since `33f85916` (`skills: grant the git reads work run now names; close.md reads the same
  way`), runs 50635080055 and 50643576067 among them. The suite fails the same way locally at
  HEAD (3 failures of 17).

## Open

- 🎯 The pass waits on the principal's approval of the review tier, like every Fable pass.
- 🔥 `main` has been red since `33f85916`, in `test_session_close_single_source`. The fix belongs
  to whoever owns `skills/session/close.md`. It is outside this brief-writer's remit.
- 🚩 Seen in passing, not this session's: `pathscan` reports a missing path,
  `tools/reponames.py`, named by `docs/decisions/2026-12-14-1339-repo-name-guard-design.md`
  line 185 (a design for a tool not yet built). The check warns only.
