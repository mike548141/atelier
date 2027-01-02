- [x] **Hand-up: a headless run that an orchestrator dispatched still meets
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

      **A second occurrence, 2026-12-27, from the other side (queue run 79165f65,
      Opus 5.6, started by the principal's own `/atelier:work run`).** The run
      waited on `ccopen` from 11:45 UTC, load 142 on 12 cores. At 13:43 UTC the
      session pacing the machine that night told it there was room for one worker,
      and said the principal had asked it to manage the load across every session.
      `ccopen` still read busy (5m 18, 15m 23, threshold 12). The run kept to the
      principal's direct brief (`CONCURRENCY.md` § *The channel*: a relayed ruling
      never overrides a direct order) and started at 14:21 UTC, when `ccopen` read
      quiet: 38 minutes later than the pacer offered. So the gap also exists for a
      run the principal starts himself on a night when another session owns the
      load. The question for him is one line: when a session he has put in charge
      of the machine's load says "start", does that replace the wait on `ccopen`?

      💬 **The principal's answer, 2027-01-02** (queue run 79165f65, close walk-through, decision device; an option's label, so an answer and not a
      ruling): *"Yes, for that night only (Recommended)"*. When he has put one session in charge of
      the machine's load, its "start" replaces another session's own wait.
      ✅ **Done 2027-01-02.** The sentence was shown to him and he changed it: *"Add it but it should not
      say "tonight" what if its morning, day etc"*. The session-open prompt now says: *"If I have put one
      session in charge of the machine's load and it tells you to start, start."* `CONCURRENCY.md`
      says the same where it describes the wait. A run another session dispatches is the case this item
      was filed for: the session in charge is then the one that started it, so the same sentence answers
      it. review: not warranted — his own sentence, added as he worded it.
