- [ ] ⏳ **Rule-4 cold pass queued: the fleet tooling of queue run 862b74c2: `ccci wait`,
      the one CI wait (`320/1030`); `pins.py --child-ref remote` (`320/1050`); and
      `ccfleet`'s weekly reset with the queue contract's brief starter and per-drain
      seal (`210/830`, `210/730` gaps 1 and 4).**
      The authoring session (queue run 862b74c2, `atelier-7d`, Opus 5.5 orchestrating
      Sonnet 5.5 workers, principal-opened by `/atelier:work run`) queues this and
      neither briefs nor takes it. Owed reviews run in the next drain.
      `160/1520` (sharing `dispatch-brief.md`), `160/1620` and `160/1640`
      (sharing `tools/pins.py`) are briefed (2026-11-29) and pinned, so none
      is widened.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code and contract cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccci`, `instruments/test_ccci.py`,
      `instruments/man/ccci.1`, `instruments/README.md`, `instruments/ccfleet`,
      `instruments/test_ccfleet.py`, `instruments/fixtures/review_queue_reference.py`,
      `instruments/man/ccfleet.1`, `instruments/ccfleet.example.json`,
      `tools/pins.py`, `tools/test_pins.py`, `tools/README.md`,
      `skills/fleet/brief-prompt.md`, `skills/fleet/worker-prompt.md`,
      `skills/fleet/adopt-prompt.md`, `skills/fleet/task-prompt.md`,
      `skills/fleet/briefs.md`, `skills/fleet/sweep.md`, `skills/fleet/plan.md`,
      `skills/fleet/pins.md`, `skills/review/run.md`, `docs/method/RECORD.md`,
      `docs/method/TOOLBOX.md`, `docs/method/session-open/dispatch-brief.md`,
      `docs/build/REPO-STANDARD.md` and `CHANGELOG.md`: the commits that close
      `320/1030`, `320/1050`, `210/830` and `210/730`, up to and including the
      commit that lands this pointer, on `main`.
      *Intent records:*
      [`../320-child-filed-findings-via-pointing-up/1030-hand-up-ci-wait-on-a-short-sha-never-sees-the-runs.md`](../320-child-filed-findings-via-pointing-up/1030-hand-up-ci-wait-on-a-short-sha-never-sees-the-runs.md),
      [`../320-child-filed-findings-via-pointing-up/1050-hand-up-pins-reads-a-childs-pin-from-its-local-checkout.md`](../320-child-filed-findings-via-pointing-up/1050-hand-up-pins-reads-a-childs-pin-from-its-local-checkout.md),
      [`../210-instruments-open-features/830-a-standing-sweep-config-cannot-set-its-reset.md`](../210-instruments-open-features/830-a-standing-sweep-config-cannot-set-its-reset.md),
      [`../210-instruments-open-features/730-five-review-drain-tooling-gaps-from-a-two-drain-run.md`](../210-instruments-open-features/730-five-review-drain-tooling-gaps-from-a-two-drain-run.md).
      **Brief written 2026-12-11 UTC:**
      [`../../reviews/2026-12-11-0725-fleet-tooling-ccci-pins-ccfleet-cold.md`](../../reviews/2026-12-11-0725-fleet-tooling-ccci-pins-ccfleet-cold.md),
      covering the path-scoped range `1ff86b89..a38f8656` (`ccci`, `pins.py
      --child-ref remote`, `ccfleet`'s weekly reset, the queue contract and
      the texts that route sessions to them; `788885fc`'s hunks excluded),
      finding prefix `FT`. Its held-back sibling (4 sets of the author's
      account, 9 observations) is held user-local, outside the repo, every
      worktree and every scratchpad. Written by headless brief-writer
      `75a6882a` (Opus 5.5), started by a fleet health sweep (orchestrator
      `e2724741`); neither wrote any part of the subject, and both are
      barred from running the pass. No pass run: queued, waiting on the
      principal's approval of the review tier.
  - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
    - Covers: ccci wait, pins and the fleet tooling
    - Commitment: every session calls a commit green on this command's word
    - Worst failure: a failed or missing run reads as passed
    - Why the floor misses it: a false green looks like a true one
