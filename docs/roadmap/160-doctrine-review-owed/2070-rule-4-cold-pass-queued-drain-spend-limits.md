- [ ] 🎯 **Rule-4 cold pass queued: the review drain's spend limits (`210/840`):
      `ccfleet drain --limit`, `--at-limit`, `--limit-fresh`, the live `limits` file
      and `ccfleet meter`.**
      The authoring session (f19ce704, `atelier-4e`, Opus 5.5) queues this and neither
      briefs nor takes it. Owed reviews run in the next drain. `160/2060` shares
      `ccfleet`, `run.md` and the man page, but is briefed and pinned, so it is not
      widened.
      *Tier:* the principal-named review tier, checked at selection.
      *Pass type:* code and contract cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccfleet`, `instruments/test_ccfleet.py`,
      `instruments/man/ccfleet.1`, `instruments/README.md`,
      `instruments/ccfleet.example.json`, `skills/review/run.md`,
      `skills/review/plan.md` and `CHANGELOG.md`: the commits that close `210/840`, up
      to and including the commit that lands this pointer, on `main`.
      *Intent record:*
      [`../210-instruments-open-features/840-a-review-drain-held-to-a-spend-limit.md`](../210-instruments-open-features/840-a-review-drain-held-to-a-spend-limit.md).
      **Brief written 2026-12-13 UTC:**
      [`../../reviews/2026-12-13-0104-drain-spend-limits-cold.md`](../../reviews/2026-12-13-0104-drain-spend-limits-cold.md),
      covering `88e8b129` on the eight paths above (no later commit had touched them at
      `e8c7a990`), finding prefix `SL`. Its held-back sibling (1 set of the author's account,
      10 observations) is held user-local, outside the repo, every worktree and every
      scratchpad. Written by headless brief-writer `89c6a853` (Opus 5.5), started by a fleet
      health sweep (orchestrator `02141608`); neither wrote any part of the subject, and both
      are barred from running the pass. No pass run: queued, waiting on the principal's
      approval of the review tier.
      - [~] **Claimed 2026-12-20T12:47Z** for the 2026-12-21 NZDT weekly drain, under the principal's
        drain order of 2026-12-20 ~23:30 NZDT, verbatim: *"Start with one review at a time for now
        but we will ramp that up shortly I think"* (widened about 00:10 NZDT; those words are in the
        drain's private record). That order is the approval of the review tier this item and its
        brief wait on. Orchestrator: headless Opus 5.5 session 6f3f7f7e, started for this pass by
        drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3; it is a rule-4 off-tier orchestrator,
        holds the context partition, commits the records and forms no finding and writes no
        severity. Neither it nor the drain session wrote the brief or the delta, and neither was
        started by a barred session. Reviewer: one fresh Fable subagent (the newest version; its
        exact model id goes in the verdict as it reports it). The held sibling is outside the repo
        (it was never committed) and is released only after act 1 is committed.
      - [ ] 🎯 **PASS RAN 2026-12-20 UTC** (Fable, `claude-fable-5-2`; HEAD pinned at `fcab3f18`,
        act 1 committed unrevised as `d947fe65` before the sibling opened). Verdict: **Sound with
        findings (PASS-WITH-FINDINGS in the brief's words), 0 MAJOR · 3 MODERATE · 12 minor · 10
        notes (`SL1`–`SL15`, `N1`–`N10`; `SL15`, `N9` and `N10` formed at reconcile).** **Standing
        MAJOR:** none. **Owed to the principal (rule 3, every finding is his to decide; nothing
        applied):** `SL1` first, a question only he can answer: which of the two weekly meters
        `/usage` prints ("all models", or the review tier's own) is "the weekly budget" a limit
        means. Then the other two MODERATEs: `SL2` ("no more" holds only as well as
        `limits.pass_weekly`, a number nothing measures; `run.md`'s 20% row is refused without
        it) and `SL3` (a restart that writes the reset differently starts a fresh count, so takes
        its share twice). Then the skill findings, each after a plain-language account: `SL2`
        (a), `SL4`, `SL9`, `SL10`, `SL13` (b) and `N7`'s choice; then the rest as the verdict
        lists them. Reviewer's counsel: fix and prove the issues (`SL2`–`SL4`, `SL6`–`SL9`,
        `SL13`–`SL15`) before a limit is next relied on unwatched. Routing: fixes are Opus build
        work on `ccfleet`, its tests, man page and README, `run.md` and `plan.md`, after his
        ruling; the risks (`SL1`, `SL5`, `SL10`–`SL12`) to the board at low priority with the
        evidence that would raise each; `N3` and `N4` to whoever holds `status` and `close`;
        `SL15` (the fleet-sweep limit the intent record parked on `320/980`, now closed without
        one) needs a home or a recorded drop; `N10`: `--finish-by` and `Limits.pace`, added after
        the brief pinned its delta, are not covered by this pass. NOT RUN, disclosed: how the two
        meters move under a real pass's spend, and `total_cost_usd` against a real session log.
        Outside the delta, the reviewer saw one `test_ccfleet` failure (the `close` command's
        niced-order test, which cannot hold at the nice ceiling; it passes run alone without the
        extra nice). Orchestrated by headless Opus 5.5 session 6f3f7f7e, started by drain session
        ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3 (off-tier, formed no finding); sibling and review log
        folded into the brief:
        [verdict, reconcile, folded sibling and review log](../../reviews/2026-12-13-0104-drain-spend-limits-cold.md).
