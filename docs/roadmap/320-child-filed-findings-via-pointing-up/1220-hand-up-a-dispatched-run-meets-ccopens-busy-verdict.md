- [ ] **Hand-up: a headless run that an orchestrator dispatched still meets
      `ccopen`'s "busy, don't start", and nothing says which gate wins.**

      A hand-up from a child repo, under `PROPAGATION.md` § *Pointing up*.
      Filed 2026-12-20 by a headless work run (Opus 5.5) dispatched by a
      fleet orchestrator. Evidence, not inference; one occurrence.

      **What happened.** The orchestrator dispatched the run with a brief
      that gave it the load budget explicitly ("at most 2 subagents at once;
      run every test suite niced and single-process"). The principal's words
      in that brief put load management on the orchestrator: *"You are to
      manage the amount of parallel work to manage system load, heat, risks
      to software crash etc"*. The run's first step, as the session-open
      prompt requires, was `ccopen`, which read the machine as busy (load
      1m 13.4 · 5m 15.5 · 15m 21.8 on 12 cores, threshold 12; swap 5.3 of
      6 GB) and said *"don't start; re-check in 30 min"*. The prompt says
      the same: *"If it says the machine is busy with other sessions' work,
      don't start yet: check again at the interval it gives"*.

      **The gap.** Two gates point opposite ways, and no text ranks them:

      - `180/220` built the busy gate for a run the principal starts by hand,
        so it waits for a quiet machine instead of him (his words there:
        *"simply not start a sessions work until the other sessions have
        eased off. But not require me to wait around to start it
        manually"*).
      - A dispatched run's orchestrator has already made the load call. It
        chose to start this run, and set the run's parallelism and nice
        level. If every dispatched run then waits on `ccopen`, the
        orchestrator's call is overruled by a reading its own runs inflate.
        If a dispatched run ignores `ccopen`, the gate means nothing for it.
        `session-open/dispatch-brief.md` does not mention `ccopen` or load.

      **What this run did, so the evidence is not lost:** it started, said so
      in its first report, kept to the brief's limits (subagents run one at a
      time, every suite niced and single-process, mostly light edits), and
      filed this. It did not wait 30 minutes. That is a fork it resolved
      itself, so it is reported here, not left silent.

      **A possible shape, for atelier to weigh (unevidenced beyond this one
      run):** a dispatched run reads `ccopen`'s load line as information, not
      as a stop, when its dispatch brief carries an explicit load budget; the
      orchestrator owns the gate for its whole wave. Or `ccopen` learns that
      it was started inside a dispatched run (an environment marker the
      orchestrator sets) and says so instead of "don't start". Either needs a
      line in `dispatch-brief.md` and in the session-open prompt's
      *Anchor to doctrine first* paragraph, and the prompt is the principal's
      text, so its wording is his.
