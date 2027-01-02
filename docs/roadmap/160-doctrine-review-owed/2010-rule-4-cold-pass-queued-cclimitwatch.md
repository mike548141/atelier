- [ ] 🎯 **Rule-4 cold pass queued: `cclimitwatch`, which wakes the
      sessions a usage limit stopped (`210/670`).** It acts unattended at a
      reset: it decides the budget is back and tells sessions to resume and
      spend it. The item itself requires a cold review before it is used
      live. The authoring session (queue run 73f853c9, `atelier-19`, Opus
      5.5 orchestrating an Opus 5.5 worker, principal-opened, 2026-11-30 UTC)
      queues this and does not take it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/cclimitwatch`,
      `instruments/test_cclimitwatch.py`, `instruments/man/cclimitwatch.1`,
      its rows in `instruments/README.md` and `docs/method/TOOLBOX.md`, the
      count in `docs/build/REPO-STANDARD.md` and its `CHANGELOG.md` entry
      (the commit that builds `210/670`, on `main`, 2026-11-30).
      *Intent record:*
      [`../210-instruments-open-features/670-a-watcher-that-wakes-sessions-a-usage-limit-stopped.md`](../210-instruments-open-features/670-a-watcher-that-wakes-sessions-a-usage-limit-stopped.md).
      *The bar, answered.* What rests on it: sessions resuming and spending
      budget with no one watching. Worst failure: the probe reads a limit
      refusal as "budget back", or the relay wakes a session that should
      stay stopped (or wakes one up to three times). Why tests and use would
      not surface it: the tests stub `claude`; the real probe's output while
      the budget is spent has never been seen; it meets its case once a
      week, at a reset, unwatched.
      *Questions for the pass:* is the probe's verdict safe when the CLI's
      refusal text changes (does it fail closed); is a relay running with
      `bypassPermissions` safe given its three-tool allowlist and
      `--strict-mcp-config`; can text read from a transcript reach the
      relay's prompt; does anything it does count as a background or
      startup item under the principal's rule; is the once-per-stop state
      sound across a crash mid-relay.
      *Test evidence at authoring:* `instruments/test_cclimitwatch.py` (37),
      `test_allowmarker`, `test_report`, `test_templates`, `test_floor`,
      `test_indexscan`, indexscan and linkscan, all clean.
      **Brief written 2026-12-06 UTC:**
      [`../../reviews/2026-12-06-0314-cclimitwatch-cold.md`](../../reviews/2026-12-06-0314-cclimitwatch-cold.md),
      covering the one landing commit (`8a8b8082`). Its held-back sibling
      (5 questions, 6 facts, 1 measured fact, 5 observations) is held
      user-local, outside the repo, every worktree and every scratchpad.
      Written by headless brief-writer `e542d24d` (Opus 5.5), started by a
      fleet health sweep (orchestrator `5ceec9c9`); neither wrote any part
      of the subject, and both are barred from running the pass. No pass
      run: queued, waiting on the principal's approval of the review tier.
      - [x] **Claimed 2026-12-20T12:31Z** for the 2026-12-21 NZDT weekly drain, under the
        principal's drain order of 2026-12-20 ~23:30 NZDT, verbatim: *"Start with one review at a
        time for now but we will ramp that up shortly I think"*. That order is the approval of the
        review tier this item and its brief wait on. Orchestrator: a headless Opus 5.5 session
        started for this pass by drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3; it is a rule-4
        off-tier orchestrator, holds the context partition, commits the records and forms no
        finding and writes no severity. Neither it nor the drain session wrote the brief or the
        delta, and neither was started by a barred session. Reviewer: one fresh Fable subagent (the
        newest version; its exact model id goes in the verdict as it reports it). The held sibling
        is outside the repo (it was never committed) and is released only after act 1 is committed.
      - [ ] 🎯 **PASS RAN 2026-12-20 UTC** (Fable, `claude-fable-5-2`; acts 1 and 2 at HEAD
        `c2440b4f`, act 1 committed unrevised as `8bcd97d7` before the sibling opened). Verdict:
        **Not ready to use (FAIL), 1 MAJOR · 5 MODERATE · 5 minor · 3 notes (`LW1`–`LW14`)**.
        Standing MAJOR: `LW1`, the name handed to the relay is not the address of most live
        sessions (most registry names are now titles that fail `NAME_OK`), and a `NOT LISTED`
        answer is recorded done and shown as woken. Sound per the verdict: detection, the idle
        path, the probe's reading of a refusal (29 captured real refusals all read as refused),
        the exited-session path, and no installer of any kind. **Owed to the principal (rule 3,
        every finding is his to decide; nothing applied):** `LW1` (MAJOR); the MODERATEs `LW2` an
        exited stop's name held by a live session gets its wake, `LW3` a check in flight outlives
        the stop file and a killed watcher's relay runs on (reproduced), `LW4` one probe speaks for
        every stop's limit, `LW5` the tool list as a boundary under `bypassPermissions` has never
        been run, `LW6` "resume as planned" against the rule that a drain resumes on his word only
        (his word on what a wake after a weekly reset licenses); then the minors `LW7`–`LW10` and
        `LW14` and notes `LW11`–`LW13` as the verdict lists them; and his word on whether the man
        page's `nohup … &` example is inside his rule on background items. Not to be started live
        before `LW1` is settled; a re-check of the MAJOR's fix is owed. Routing: the fixes are Opus
        build work on `instruments/cclimitwatch`, its tests and man page, after his ruling; `LW5`
        needs one supervised call. Outside this pass, recorded in the verdict and filed nowhere:
        the title hook makes bare messaging names stop resolving for every sender. Orchestrated by
        a headless Opus 5.5 session started by drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3
        (off-tier, formed no finding); sibling and review log folded into the brief:
        [verdict, reconcile, folded sibling and review log](../../reviews/2026-12-06-0314-cclimitwatch-cold.md).
  - **Weakened pass: the principal picked a top-up (2026-12-21, drain session
    ae7a4122, AskUserQuestion; options Claude's):** *"Top-up live checks only"*.
    The pass ran on the API credit lane, which cannot read live systems or run
    commands outside its sandbox, though this brief needs both. One laptop pass
    in the next drain he orders runs only the checks the API pass could not, and
    its reviewer is asked whether the top-up is enough or a full re-run is owed.
    His words beside it, verbatim: *"I find your sending review work to the API
    that it cant possibly do a proper job of because it requires access to
    infomation and the ability to run things that the API based cant do"*.
    Needs his yes to start (Fable).
      - Correction, 2026-12-27 UTC, queue run 79165f65: "Needs his yes to start" is out of date.
        He has made the pick, *"Top-up live checks only"*; what is missing is a drain he orders
        that includes it. It is not a question to ask again. The findings here are carried by
        `420/080`.
      - **Review bar:** ordered · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: the top-up of live checks on cclimitwatch
        - Ordered by the principal: *"Top-up live checks only"*
