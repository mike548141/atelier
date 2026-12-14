- [ ] 🔧 **Make a watcher, run outside every Claude session, that finds the sessions a
      usage-limit stop left idle and, once the budget is back, tells each to resume its
      planned work.** A child built a working prototype in the estate root on 2026-11-27 (shed
      `fleet/limit-watch/`: `limit-watch.py` and its README; first installed as a LaunchAgent,
      tested, then unloaded on the principal's pick). Bring it home as an atelier instrument,
      generic and public, beside `ccfleet`; the prototype's private wording stays in the root.

      **His words, 2026-11-27 (a child queue run), verbatim:** *"can you set
      some kind of timer/watcher or something outside of the claude session that can check if
      the claude sessions have paused because they ran out of budget in about 3% remaining, and
      tell all the claude sessions what happended and to resume their work as planned"* ·
      *"But obviously the watcher cant be a claude session itself as they will all stop when we
      run out of budget"* · then, after it was built: *"Keep that code etc because we will have
      this situation again - but how about you push it to a suitable repo. I wonder if that is
      more the atelier repo than shed. And dont we already have code some what like this to
      resume sessions as a fable review drains the budget just before 12pm and then you pick up
      and finish the in-progress reviews after the budget resets at 12pm NZT"*.

      **What the prototype does (measured 2026-11-27).** Plain Python, first on a 10-minute launchd
      timer (now a sleeping loop), so it runs while every session is blocked. (1) A top-level transcript whose last
      message is the API error `rate_limit` is a stopped session (found 10 real stops from
      November, all headless passes). (2) None stopped: exit, nothing spent. (3) One tool-less
      Haiku `claude -p` probe, no transcript kept; refused means wait. (4) Budget back: one
      headless Haiku relay with only `ListAgents` and `SendMessage` messages each stopped
      session still live, by the messaging name the id hook printed in its transcript. Each
      stop is woken once (a state file). Proven: the probe from a shell and under launchd; the
      relay's delivery; an idle interactive session wakes on a message. Not proven: the probe's
      output while the budget is really spent.

      **What already exists, and the overlap.** `ccfleet` knows the reset (`reset_utc`; a
      drive or drain starts nothing once it is reached, exit 3) and `ccfleet resume` finishes a
      headless pass a limit cut off, but only when an operator runs it after the reset (the
      weekly drain's "resume on his word"). Nothing watches, and nothing reaches an
      interactive session. So the new piece is the watch and the wake; resuming a headless
      pass stays `ccfleet resume`'s, and stays on his word.

      🛑 **No startup, login, background or cron item — ever** (his words the same day,
      verbatim, after macOS reported the prototype's LaunchAgent as a new background item:
      *"I DO NOT WANT YOU DOING THINGS LIKE THAT you need a better way - for example you could
      use native sleep/wait commands in python, zsh, bash or whatever rather than messing up
      my macOS environment by installing geenric scripts as startup/login items"*). The
      prototype was unloaded and is now one ordinary process that sleeps between checks,
      started and stopped by hand. The instrument is built that way, and a guard that refuses
      a session installing a launchd, login or cron item is owed beside it, since a rule in
      memory has not held.

      💬 **His answer on the guard, 2026-11-27 (AskUserQuestion, a child queue run; an answer,
      not a ruling), verbatim:** *"queue it build later. But it seems very wasteful to run it
      before every command, how many other things are slowing down work by checking every
      command before we run it? / We need to think of a better guard than that because that is
      wasteful lazy design practices, for example perhaps it is a guard that runs at the end of
      the session (like the existing hooks or session close command) to check the session didnt
      do anything stupid (not allowed) like thiis."* And on the prototype: *"So I specified I
      wanted time based and you did event based"*. So the guard is queued, and its design
      starts from a close-time or end-of-session check (beside `ccclose`), not a hook on every
      command.

      🔎 **Measured for his question, 2026-11-27:** the two user-level `PreToolUse` guards on
      `Bash` took about 0.58 s (`modelguard`) and 0.90 s (`secretguard`) a call, timed over 5
      calls each with interpreter start included; the session that measured it made 218 `Bash`
      calls, so roughly 2 to 5 minutes of a 4-hour session, depending on whether the harness
      runs the two in parallel (not checked). A third such guard would add the same again.

      🔎 **And on resources, for his follow-up (verbatim: *"not just do they slow things down
      but do they waste resources like memory, CPU cycles etc"*), measured 2026-11-27** with
      `/usr/bin/time -l`, 3 runs each, one `Bash` payload: `modelguard` about 0.45 s CPU
      (user and system), 17 MB peak memory, 830M instructions a call; `secretguard` about
      0.5 s CPU, 16 MB, 810M; a bare `python3 -I -c pass` about 0.26 s CPU, 12 MB, 390M. So
      about half the CPU and two-thirds of the memory is interpreter start, paid on every
      command: the two guards cost about 1 s CPU and 33 MB transient per `Bash` call (one
      session's 218 calls, about 3.5 CPU-minutes, subagents' calls not counted), on a
      12-core, 16 GB machine.

      🔎 **On the prototype's trigger (stated so the record is exact, not to argue the
      point):** its plist carried `StartInterval 600` as well as `RunAtLoad`, and
      `launchctl print` showed 18 runs in its first three hours, so it was firing every 10
      minutes while he was logged in. What was wrong was the mechanism: a LaunchAgent is a
      login and background item macOS registers and warns about, which his rule forbids.

      **Owed.** Decide its home under the one-home, one-prefix rule (`450/*`): a `ccfleet`
      subcommand or its own `cc*` instrument; tests and a man page like the others; the
      relay's message wording generic and configurable; start and stop commands for the
      sleeping process; a cold review before it is used again.

      **Built, 2026-11-30 (queue run 73f853c9):** `instruments/cclimitwatch`,
      its own `cc*` instrument rather than a `ccfleet` subcommand, because it
      must reach interactive sessions too and keep running when no drain is.
      `watch --every <min>` is one foreground process that sleeps between
      checks (Ctrl-C or a stop file ends it); `once`, `status`, `stop`. It
      installs no launchd, login, background or cron item. Ported from the
      prototype: an exited session is reported, never messaged (read from
      the harness's session registry); names read from transcripts are
      checked before they reach the relay's prompt; a relay with no report is
      retried at most 3 times; the wake message is configurable. 37 tests on
      a stub `claude`; nothing real was probed or messaged.
      **Still owed:** (1) the cold pass at `160/2010` before it is used live,
      as this item says; (2) the end-of-session guard against a session
      installing a startup, login or cron item, designed from a close-time
      check beside `ccclose`, per his answer above. Unproven until a real
      reset: the probe's output while the budget is spent.

      **Leg (2) built, 2026-12-14 UTC (queue run qr-4817, worker qr-4817-closechecks).** Landed
      the same day. A check in `ccclose`, *No startup or cron item left* (17 in its design note), run at
      the close and never before a command. It reads the session's own commands and file writes, and
      its subagents', through the parser `ccclose` already had.
      - **What it says:** for each login, startup, background or cron item, what it was, when, how it
        was installed, and the command that shows whether it is still there. Installed and not shown
        removed fails the close. Once he has answered a question about it through the device it warns,
        with his answer quoted, and never passes on it. Installed then removed is listed as undone.
      - **Chosen by the build, not by him:** the grades above; a changed shell start-up file
        (`.zshrc` and its kind) counts but only warns, since it runs at every new shell yet the
        system registers nothing; and one cheap read of the machine, whether a file the session
        wrote is still there. launchd and cron are never asked.
      - **Measured over every stored session, 2,139 of them, each hit read:** 11 items named in 9
        sessions, 0 wrongly: 2 left installed, 3 shell start-up files, 6 undone. One false hit in
        the first run (a job removed under a name its file did not have) was fixed. Processor time on
        a 78 MB transcript: 5.4 s before and after.
      - **What it cannot see:** a script run by name whose body does the installing, another
        program that installs its own item (`brew services` and `ccarchive` are read), Python or
        another language, another machine by `ssh`, and a yes he typed and did not give to a question.
      - **Still owed here:** leg (1), and the watcher's proof at a real reset.

      Its cold pass is queued as `160/2180`.

      Commitment: a close says nothing was left to start after the session, and check 15
      (launched work finished) now reads commands through the same rewritten cutter.

      Worst failure: an installed login or cron item reads as undone or is missed, the close
      passes, and it runs on his machine until something else names it.

      Why the floor misses it: the tests hold the forms the build thought of, and normal use
      would not show a miss, since 11 of 2,139 sessions held such a command at all.
