- [x] 🔎 **Hand-up: the dispatch brief's long-check line does not stop a worker ending its turn to wait for a completion notice that only the orchestrator receives; 4 of 8 workers in one run did so with the line in their prompt, and 1 more in an earlier run.** Reported 2026-12-05 by a private child's queue run, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.
      A finding with measured instances; the remedy is the house's to choose.
      Follows `320/680`, whose landed fix this tests.

      **What was measured.** Two orchestrated queue runs in the same child,
      both starting 2026-12-01 (UTC).
      - Second run: seven of the eight dispatch prompts carried the dispatch
        brief's line verbatim (*"If the command is moved to the background,
        poll that file yourself; the completion notice will not reach you"*)
        and the eighth a stronger form (below), read back from the run's
        transcript. Four of the eight still started a long
        command in the background on purpose (a full check, a render, the
        public gate's index, and in one case a background reader subagent),
        then ended their turn saying they were waiting for its notice. The
        notice reached the orchestrator. Each recovered only when the
        orchestrator messaged it to poll its own file with a timed loop.
        Nothing was lost; each stall cost the time until the orchestrator
        noticed.
      - First run: one worker did the same; later prompts in that run said
        "poll" up front and the child recorded no further stall.

      **Why the line does not bite, as far as the child can tell.** It is
      written for a command the harness *moves* to the background at its
      foreground cap. The stalls were commands the worker *chose* to
      background, which the line does not literally cover, and nothing in the
      brief says "do not end your turn while a command you started is still
      running". One background *subagent* was among the four, so the gap is
      wider than shell commands: any background work a worker starts reports
      to the top session, not to the worker.

      **One weak data point, not a claim.** The one prompt in the second run
      that added *"Never end your turn waiting for a notice"* went to a lane
      that did not stall. One lane is not evidence the wording works.

      **What the child changed locally** (its own memory, not doctrine): when
      a worker's finished notice arrives with a "waiting" tail, message it at
      once; and add to the item part of a prompt: *run every long command in
      the background with output to a file and poll that file yourself in a
      bounded loop; do not end your turn while a command or agent you started
      is running*.

      **Not claimed:** that the harness will never route a background
      notice to a subagent in a later version; or why some workers polled
      correctly from the start and others did not.

      ✅ **Done 2026-12-06 (queue run 862b74c2, inline, Opus):** the
      dispatch brief's long-check line now covers work the worker sends to
      the background by choice, agents included: poll your own output file
      in a bounded loop, start any agent in the foreground, and never end
      the turn while a command or agent you started is still running,
      because the end of the turn is the report
      (`docs/method/session-open/dispatch-brief.md`). `CONCURRENCY.md`
      § *Orchestrated queue runs* grounds it beside `320/680`, with this
      item's measurement and its one-lane caveat. Not claimed: that the
      wording stops every stall; the next runs' transcripts are the test.
      review: not warranted — its worst failure is the stall it targets,
      which an orchestrator sees in normal use as a worker gone quiet.
