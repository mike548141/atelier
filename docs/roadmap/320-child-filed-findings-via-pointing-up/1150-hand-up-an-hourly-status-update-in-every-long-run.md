- [x] **Hand-up, commissioned by the principal: every long-running session (reviews, briefs, work runs, sweeps) gives him an hourly status update, from one tool so it is consistent and costs the session little.** Reported 2026-12-13 by a private child's drain session <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.

      **His words, 2026-12-13, verbatim, in order, during a review drain:**

      1. *"Every hour can you update the session with the status of reviews
         and briefs, and the budgets and credits"*
      2. *"In your hourly status updates incl computer state e.g. is the SPU
         running at 100% or throttled for things like heat, memory etc"*
         (corrected by him at once: *"\*CPU"*)
      3. *"And make a PR to atelier, these hourly updates should be standard
         in any long running session incl reviews, briefs, work runs etc...
         It may warrant a tool to make it consistent and minimise dependency
         and work for the claude session itself"*

      So the standard is his; the tool is his suggestion, and its shape is
      atelier's.

      **What the tree has today** (read at `origin/main`, 2026-12-13): no
      text in `docs/method/` or `skills/` asks a long run for a regular
      update. The parts exist apart: `ccfleet meter` (weekly budget), the
      drain's own log, `cclive` (live sessions), `ccopen` (load at the
      start). Nothing joins them.

      **What the child built by hand, and what it taught.** A script of about
      60 lines, run by an hourly in-session schedule, with the session turning
      its output into a few lines for him:

      - **The run:** finished, running and left, per lane; what is next; any
        run that ended without a result; briefs not yet ranked.
      - **The budgets:** weekly and review-tier meters; credit spent today
        and on the grant, from the runner's ledger.
      - **The computer:** CPU speed limit now and over the last hour, CPU
        use, load against threads, memory free, swap, disk free, power.
      - **The processes:** whether the driver and each watcher is alive.

      Four lessons for a tool:

      - **The plain thermal line misleads.** `pmset -g therm` printed *"No
        thermal warning level has been recorded"* while `CPU_Speed_Limit` read
        53 to 62. Over the hour, 9 of 12 five-minute readings were below 100.
        The speed limit is the reading; the warning line is not.
      - **It must answer fast.** The first version took over two minutes on a
        busy machine, because it fetched every repo and started the CLI for
        the meter. Read cached values and print their age.
      - **Read the log the work really writes.** A watcher pointed at an old
        log missed two finished runs, the first for over half an hour. The tool should say when a
        source has not changed while its process is alive.
      - **The session's schedule is loose.** An hourly in-session job was
        shifted by up to half an hour and dies with the session. A tool the
        runner calls on its own clock would not depend on the session waking.

      **Options, not decided here:**

      1. A `status` command on `ccfleet`, which already launches reviews,
         briefs, sweeps and work runs and holds their logs; other sessions
         pass it their own run file.
      2. A separate small instrument that any long session can call, with
         `ccfleet` as one of its sources.
      3. Doctrine only: each long-run skill states the hourly update and what
         it holds, with no tool.

      The filer leans to (1) with the duty written once in doctrine and
      pointed at from the review, work and fleet skills: the runner already
      has the facts, and (3) alone leaves every session to rebuild them. It
      shares its load and heat reads with `320/980`, so one reader should
      serve both.

      🧩 **Tool built 2026-12-13 (queue run 7191800f, an Opus 5.5 worker, Opus
      5.5 orchestrating):** option 1, `ccfleet status`
      (`instruments/ccfleet`, `man ccfleet`, tests in
      `instruments/test_ccfleet_status.py`). It is read-only and needs no
      config. It prints four short sections: the run, the budgets, the
      computer, the processes. `--json` is for tools; `--run-file` takes the
      run of a session `ccfleet` did not start. How the four lessons are met:

      - **Heat:** the CPU speed limit is the reading and the warning line is
        never read. A machine that prints no limit reads "not reported". Each
        call keeps one reading, and the last-hour line counts only those.
      - **Speed:** the weekly meter is cached for 30 minutes and then has 10
        seconds; the review queue is read only with `--fresh`. Ages are
        printed. Measured on the live machine: one to two seconds from the
        caches, about 3.5 with the meter read again.
      - **The log really written:** a session's JSON log is empty until it
        ends, so its transcript and its subagents' are watched. A live process
        with nothing written for 30 minutes is named.
      - **The schedule:** left to the caller. The man page shows the hourly
        call and a five-minute one that fills the last-hour line.

      `read_machine()` is the one machine reader, and it takes its load, memory
      and disk from the gate's own `read_headroom()`, so the governor in
      `320/980` can reuse it. Not covered: GPU, NPU and network load; what a
      credit route outside `ccfleet` has spent; briefs not yet ranked; and the
      next review by name, unless the queue's `evidence` rows carry a `rank`.
      **Still owed here:** the hourly duty, written once in doctrine and
      pointed at from the review, work and fleet skills.

      ✅ **Done 2026-12-13 (same run):** the duty is in `COMMUNICATION.md` § *A
      long run reports every hour*, with his words, and the review drain, the
      sweep, the briefs run and the queue run (`CONCURRENCY.md`) point at it.
      The load and heat governor stays with `320/980`, which can reuse
      `read_machine()`. `review: not warranted`: it reads and reports only; the
      refactor beneath it moved shared reads without changing them, and the
      drain's own tests pass untouched. A wrong figure is the risk, and
      the meter, the load and the machine are each one command to check.
