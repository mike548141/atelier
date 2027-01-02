- [~] 🎯 (claimed 2027-01-02-1758, session 94708ddd, wt: atelier-qr-9470-later) **Rule-4 cold pass queued: the drain's live gate, per-brief result
      files, per-unit launch proofs and the drain's per-session close check
      (`210/730` gaps 2, 3, 5; `210/740`).** `ccfleet` paces every review
      drain and writes the verdict files its close counts; `ccclose` decides
      whether a session's launched work is proven finished; the review run's
      Close step is doctrine every drain follows. The authoring session
      (queue run 73f853c9, `atelier-19`, Opus 5.5 orchestrating Sonnet 5.5
      workers, principal-opened, 2026-11-30 UTC) queues this and does not
      take it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code and doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccfleet`,
      `instruments/man/ccfleet.1`, `instruments/test_ccfleet.py` (the commit
      that builds `210/730` gaps 2 and 3); `instruments/ccclose`,
      `instruments/ccclose.design.md`, `instruments/man/ccclose.1`,
      `instruments/ccclose.test.js` (the commit that builds gap 5);
      `skills/review/run.md` § *Close* step 6 (the commit that builds
      `210/740`'s first bullet). All on `main`, 2026-11-30.
      *Intent records:*
      [`../210-instruments-open-features/730-five-review-drain-tooling-gaps-from-a-two-drain-run.md`](../210-instruments-open-features/730-five-review-drain-tooling-gaps-from-a-two-drain-run.md),
      [`../210-instruments-open-features/740-the-review-drains-close-checks-each-launched-sessions-close.md`](../210-instruments-open-features/740-the-review-drains-close-checks-each-launched-sessions-close.md).
      *The bar, answered.* What rests on it: drain pacing, the verdict files
      a drain's close reads, and whether a close trusts launched work ended.
      Worst failure: a gate edit loosens pacing unseen; a resume or fold
      writes over another pass's verdict; `ccclose` clears a still-running
      launch (a wrong unit cut, or an END line tied to the wrong unit by
      label). Why tests and use would not surface it: the tests use fake
      sessions, synthetic transcripts and extreme gates; a wrongly cleared
      launch looks exactly like a clean close.
      *Questions for the pass:* can the unit cut and the scan's count agree
      while assigning a proof to the wrong unit (heredocs, subshells, nested
      quotes); is a label-tied END line too weak to count; does a resume of
      a middle pass in a chain of briefs write over the newest pass's file
      (the worker judged it rare and left it unguarded); is the tightened
      pid rule (one pid no longer clears several launches) a false-fail
      risk worth it; is run.md step 6's id and repo source exact.
      *Test evidence at authoring:* `instruments.test_ccfleet` and
      `test_ccfleet_dp` (180 tests), `ccclose.test.js` (172),
      `tools/test_subject_skills.py` (45), `tools/test_templates.py` (58),
      blockscan clean, `mandoc -T lint -W style` clean on both man pages;
      run niced at load 50 to 145.
      **Widened 2026-12-05 by queue run 3649656e** (Opus 5.5 orchestrating a
      Sonnet 5.5 worker, principal-opened; it neither briefs nor takes this),
      one open pass per subject: `instruments/ccclose`,
      `instruments/ccclose.design.md`, `instruments/man/ccclose.1`,
      `instruments/ccclose.test.js`, and `CHANGELOG.md`, the commit that
      closes `210/760` and `210/800`, on `main`. Intent records:
      [`../210-instruments-open-features/760-ccclose-misses-a-wakeup-stop.md`](../210-instruments-open-features/760-ccclose-misses-a-wakeup-stop.md),
      [`../210-instruments-open-features/800-ccclose-flags-the-pipe-reader-when-run-in-a-subshell-with-a-fallback.md`](../210-instruments-open-features/800-ccclose-flags-the-pipe-reader-when-run-in-a-subshell-with-a-fallback.md).
      The same commit removes the retired-index grace (`010/290` part 1),
      a removal on the date that needs no pass of its own.
      Commitment: whether a session's close trusts its launched work and
      schedules as ended.
      Worst failure: the shell walk climbs too far, so a detached process
      left running under the same top shell reads as part of the tool call
      and the close passes with it alive; or a stop ends a wakeup it did not
      cancel.
      Why the floor misses it: the tests use fixture process tables and
      transcripts, not a live harness's shell tree, and a wrongly cleared
      launch looks exactly like a clean close.
      *Questions for the pass, added:* can the walk reach a shell that is not
      this tool call's (a terminal's login shell, a harness that is not
      recognised); does "cancelled N pending wakeup(s)" match a result it
      should not.
      **Brief written 2026-12-06 UTC:**
      [`../../reviews/2026-12-06-0150-drain-gate-result-keys-close-proofs-cold.md`](../../reviews/2026-12-06-0150-drain-gate-result-keys-close-proofs-cold.md),
      pinned at `b5455480`, finding prefix `DG`, one brief over the original
      delta and the widening (six commits). Its held-back sibling (9
      questions, 5 facts) is held user-local, outside the repo, every
      worktree and every scratchpad. Written by headless brief-writer
      `31cb3a2d` (Opus 5.5), started by a fleet health sweep (orchestrator
      `5ceec9c9`); neither wrote any part of the delta, and both are barred
      from running the pass. No pass run: queued, waiting on the
      principal's approval of the review tier.
      - [x] **Claimed 2026-12-20T12:39Z** for the 2026-12-21 NZDT weekly drain, under the principal's
        drain order of 2026-12-20 ~23:30 NZDT, verbatim: *"Start with one review at a time for now
        but we will ramp that up shortly I think"* (widened about 00:10 NZDT; those words are in the
        drain's private record). That order is the approval of the review tier this item and its
        brief wait on. Orchestrator: headless Opus 5.5 session 9c4a0a54, started for this pass by
        drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3; it is a rule-4 off-tier orchestrator,
        holds the context partition, commits the records and forms no finding and writes no
        severity. Neither it nor the drain session wrote the brief or the delta, and neither was
        started by a barred session. Reviewer: one fresh Fable subagent (the newest version; its
        exact model id goes in the verdict as it reports it). The held sibling is outside the repo
        (it was never committed) and is released only after act 1 is committed.
      - [ ] 🎯 **PASS RAN 2026-12-20 UTC** (Fable, `claude-fable-5-2`; HEAD pinned at `465223bc`,
        act 1 committed unrevised as `494278df` before the sibling opened). Verdict: **Not ready to
        use (FAIL in the brief's words), 1 MAJOR · 4 MODERATE · 11 minor · 6 notes (`DG1`–`DG22`,
        `DG22` formed at reconcile).** **Standing MAJOR:** `DG1`, reproduced live: check 15 takes a
        `pgrep -f` pattern no process can match (a `nohup` lead, a redirect, an assignment) as proof
        a launch is gone, and passed with the reviewer's own detached `sleep` alive (introduced by
        `05802db4`, before this delta and in `160/1710`'s delta; `36d5a588` extends it to
        multi-launch commands). **Owed to the principal (rule 3, every finding is his to decide;
        nothing applied):** `DG1` first, then `DG2`–`DG4` with it (one proof clears several units;
        a loop is not "pids only"; the label and session ties are looser than documented), `DG5`
        (a `ccfleet` resume or fold writes the newest result file whatever brief it records), then
        the minors and notes `DG6`–`DG22` as the verdict lists them; and where `DG1`'s fix is owned,
        here or in `160/1710`. Reviewer's counsel: decide `DG1` before check 15's ✅ is next relied
        on for a detached launch. Routing: fixes are Opus build work on `ccclose`, `ccfleet`, their
        manuals and design note, `run.md` step 6 and the changelog, after his ruling; `DG19` to the
        passes that own `ccfleet close` and the later `ccclose` tests; `DG22` (the pointer carried
        the authors' account) at this item's close. Outside the delta, the reviewer saw
        `tools/test_subject_skills.py` fail one test at `494278df` (the work-run skill's symlink
        case), for that skill's owner. NOT DONE, disclosed: at act 2 the 312 prior verdicts were
        searched on each finding's terms, not each read whole. Orchestrated by headless Opus 5.5
        session 9c4a0a54, started by drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3
        (off-tier, formed no finding); sibling and review log folded into the brief:
        [verdict, reconcile, folded sibling and review log](../../reviews/2026-12-06-0150-drain-gate-result-keys-close-proofs-cold.md).
