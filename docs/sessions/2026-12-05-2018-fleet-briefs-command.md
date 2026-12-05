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

- **Second commit, on the principal's question whether the finders share one code path:**
  the sent-back rule moved from `briefs.md` into `/atelier:review plan` step 1, the one
  finder, so `fleet plan`, `fleet briefs`, `fleet sweep` and `review brief` all read it there.
  The code half of that finder, the estate queue's owed listing, is not built (see below).

- **Board section `490` filed on the principal's words** (one module per need, code never
  repeated): `010` census, `020` one session-launch module (his example), `030` one
  transcript reader (eight instruments read transcripts on their own today), `040` the rule
  and a check that keeps it true. Nothing built yet.

- **On a request relayed from a private repo's session for the principal** (his words there:
  *"Can we have "/atelier:fleet sweep" do one job or repo at a time to manage workload on
  the computer?"*): `sweep.md` step 5 dropped its hard-coded `--max 5`, so the adopter's
  `max_concurrent` governs; a test pins it.

## Decisions and caveats

- The name `briefs`, plural, keeps it apart from `/atelier:review brief` (one subject).
- A typed command is the go-ahead; reached on a casual phrase, it asks once before starting.
- **Gap found, not atelier's to build:** the estate's queue configures no `queue.owed`, so
  `ccfleet plan` prints the owed, unbriefed list as null, and the plan's agent finds those
  rows by reading boards. Put to the principal.
- **Answered at the close, the principal's pick (verbatim): *"File it (Recommended)"*.** The
  private estate repo's session had already built the owed reader that day; its three remaining
  gaps went on that repo's board (wiring for the sweep config, rows sent back as not owed, and a
  narrower definition than the plan's). Told that session.
- **At the close, on the principal's words** (*"it should be a variable that we can change, not
  hard coded"*): `sweep.md` step 5 now also names the live ceiling file `<kit_dir>/max`
  (`0da09bf5`); the config's `max_concurrent` and `--max` were already the other two.
- **Commits:** `713e4452`, `dc524144`, `14b3d720`, `0da09bf5`; CI green at `14b3d720`. Board `210/820`
  done; `210/830` and `490/010`–`040` filed; the cold pass is `160/2000`, widened, not a new
  pointer (one open pass per subject).
- Not run against the estate in this session: the first real use is the principal's.
