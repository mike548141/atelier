- [ ] 🎯 **Hand-up: the principal ruled that the session safety guard is the house's to build, the engine and the general rules here, with only truly instance-specific rules kept in a private child; this answers `320/970` (c) with yes.** Reported 2026-11-28 by a private child's queue run, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.
      It carries a ruling, not a finding.

      **What the guard is.** One hook program run by the harness before every
      tool call and again on what comes back, so no session can forget or
      decline the rule. The principal commissioned it in the child after the
      pattern-kill crash in `320/970`, and widened it to five uses: kill by
      name; secrets printed to the transcript or console; login items in
      place of time-based schedules; data loss in general; and sensitive
      file-system operations. His requirements, verbatim: *"it MUST be super
      efficient so its not adding overload, it MUST fail noisy, and it needs
      to handle a lot of varying situations like rapidly firing commands, and
      large volumes of output etc"*.

      **The child's design (part 1, measured, not built)** recommends one
      process that also absorbs `modelguard.py` and `secretguard.py`, on the
      newer interpreter. Measured on the principal's machine under load: about
      0.08 s per Bash call, against about 0.20 s for the two guards today, so
      the new protection comes with a net saving. Two mechanics findings from
      the harness's hook documentation:
      - a `PostToolUse` hook can replace what the model sees
        (`updatedToolOutput`) but cannot block it;
      - a hook that fails lets the call through unless configured to block,
        and today's two guards exit 0 on a bad payload, which is the
        fail-silent the principal ruled out.
      Build order proposed: kill by name first, then output-side secrets,
      login items, data loss, then file-system operations. Each slice lands and
      is tested on its own, and installing any hook is the principal's
      approval. The child can hand the design and its benchmark scripts over on
      request.

      **The ruling, verbatim** (his pick of the recommended option, with a
      reservation): *"I choose your recommended option Atelier + shed rules.
      But I expect things like ZFS to be more of a general rule than a estate
      specific one just as I would expect BTRFS operations to be general
      rules"*. "Shed" is the private child. **The reservation is a check the
      build must answer:** destructive operations on ZFS, BTRFS and file
      systems of that class (destroy, rollback, pool or volume changes) are
      general rules in the house's rule set, not instance rules.

      **Asked:** queue the guard as house work, answering `320/970` (c), with
      the reservation above as a build check. The child keeps only its own
      instance rules and waits for the engine. Seven smaller forks in the
      child's design stay open with the principal. They cover block or ask,
      the override route, block-all when the guard itself breaks, the rollout,
      the interpreter, and how far the output side goes.

      **A second ruling, the same night (the child's question Q2: what happens
      when a rule fires), verbatim:** *"Block and fail noisy, notify the claude
      session that gave the command  that it has been intercepted and why and
      not to try and avoid the safety this guard is providing. And pop up a
      permission prompt to both notify me its happended and ask if its allowed
      to run the command. I must type "I agree" (case insensitive) to allow it
      to avoid accidental clicks to approve i.e. it fails safe. If I dont reply
      the claude session should be allowed to carry on working on what it can
      without me in case I'm away from the computer etc. This also must be
      notified clearly in the session close"*. Build checks from it: the call
      is blocked and the session told what, why, and not to work around it;
      the principal is notified and asked; approval only by typing "I agree"
      (case-insensitive), never a click; no reply leaves the command blocked
      while the session carries on; every interception shows at session close.
      The harness's own `ask` prompt is a click, so the typed approval needs
      another surface; that is the design's to settle.

      **The remaining forks, ruled the same night** (his picks from the
      child's options; picks are quoted, not paraphrased):
      - *Standing approvals:* *"Yes, a file only you edit"*: each entry the
        rule, the exact command, an expiry and his words; no session may edit
        it.
      - *When the guard itself breaks:* *"Let through, warn loudly"*. It fails
        open, so the warning has to reach him by the same route as an
        interception and show at session close.
      - *Rollout:* *"Staged (Recommended)"*: kill by name, login items, ZFS-
        and BTRFS-class operations and cloud-resource deletion enforced from
        day one; the data-loss rules watch-only for a week, then enforced on
        his word with the misfire count.
      - *Scheduled jobs on the machine:* *"Allow clock schedules"*, and in his
        words: *"My ruling was never no scheduled or recurrng (timer), it was
        no login items etc, especially without asking. We are now making that
        policy as code"*. The guard blocks login items only; it has to tell a
        timer job from a login item by mechanism.
      - *Interpreter:* *"We can go to the latest version of python if its
        useful/valuable"*: the latest stable where measured start-up cost
        justifies it.
      - *Output side:* *"Targeted (Recommended)"*: redact what the model sees
        for every content tool, plus a rewrite of named risky reads; revisit
        after a test of whether redacted output still shows on screen and in
        the transcript.

      **2026-12-14, the first slice is built, not installed.** The engine and
      one family, killing by name: `tools/sessionguard.py` (the hook),
      `guardengine.py` (rules, judging), `guardstate.py` (log, approvals,
      dialog), and `commandwords.py`, the tokeniser moved out of `modelguard.py`
      so both share it. Nothing under the principal's `~/.claude` was touched
      and no dialog was opened. How to use and install it: `tools/README.md`
      § *`sessionguard.py`*.

      *How the rulings are met.* A block tells the session what, why, the safe
      route and not to work around it. The typed approval is a macOS dialog with
      an empty text field, run as a separate process so the session carries on;
      `I agree` writes a one-time approval for that command in that session.
      Standing approvals are a file the guard refuses to let a tool call write.
      A broken guard lets the call through with a warning in the session, a
      notice on screen and a log line. One reading of "fails safe", the builder's
      and not a ruling: once a rule has fired, trouble with the log, an approval
      or the dialog leaves the command blocked; only a guard that could not judge
      lets it by.

      *Another reading, the builder's.* A variable is allowed, except one the same
      command filled from the process table (`p=$(pgrep x); kill $p`, or a loop
      over one): that kill's targets come from a pattern. In the replay this is
      how nearly every `kill` by pattern was written.

      *Replay,* read-only over the principal's transcripts (394,737 Bash calls).
      A seeded sample of 8,000: 10 blocked, all read, all real kills by name. All
      7,267 calls holding the word "kill": 474 blocked, every one a kill by name,
      pattern or group and none a mention in text (420 are a plain `pkill` or
      `killall` starting a command, checked by a second, separate pattern; the
      other 54 were read). About five of those were
      arguably safe: loops that checked each process's folder or parent before
      the kill, and one signal to everything inside one container. Their route is
      to list, then kill by number. Not caught, seen in the same read: a kill in
      a script written by one command and run by a later one, and one passed to a
      shell function the command defines.

      *Cost,* on Python 3.14, 5-minute load 10 to 12, median of 40: an ordinary
      call 60 ms against 55 ms for the bare interpreter; a call naming `kill`
      about 100 ms, under 2% of calls. A burst of 24: slowest 200 ms ordinary,
      317 ms when all 24 are blocked (the design's budget is 300). The two
      existing guards cost about 250 ms each on the system Python in the same run.
      `modelguard.py` gave the same answer before and after the move on 15,267
      replayed commands plus 911 that name `claude` with a flag.

      *Left, by slice:* (1) `ccclose` lists interceptions and breakages from the
      log (format in `guardstate.py`); until then they show only in the log and
      on screen. (2) Output-side secrets. (3) Login items, told from clock
      schedules. (4) ZFS- and BTRFS-class operations, as house verb rules; the
      format for them is in and tested. (5) Data-loss rules, watch-only for a
      week first; `observe` is in. (6) `modelguard` and `secretguard` absorbed
      into the one process, which is where the saving in cost comes from. Until
      (6) the new hook is an added cost. Other ways to stop a program by name
      (`launchctl kickstart -k`, quitting an app by script, `fuser -k`) are not in
      this rule.

      🎯 **For the principal, to switch it on:** whether to install it, now or
      after its cold review. It needs two entries in his user settings, and
      one real dialog tried first by him, because no test has ever opened one.

      *Landed 2026-12-14 (queue run 4817868d), claim released.* The one live file it
      changes is `modelguard.py`, which now imports the shared tokeniser: every moved
      function is the same code but three, whose new behaviour is switched by a new
      argument, and 12 probe commands gave identical answers from the old and new file
      under both Pythons.

      The bar (its pass is `160/2160`):

      Commitment: `modelguard` rests on the shared tokeniser from this landing, and every
      session's shell calls rest on the guard once it is installed.

      Worst failure: a kill it misreads goes through while everyone believes they are
      protected, or a false block stops ordinary work in every session.

      Why the floor misses it: the tests and the replay hold shapes already seen, a missed
      kill looks like any other call, and no test opens the real dialog.
      💬 **The principal's answer, 2026-12-15 (queue run 4817868d, close walk-through, AskUserQuestion; an
      answer, not a ruling):** *"After its review (Recommended)"*. The guard stays off until its cold pass
      (`160/2160`) has run in a drain he orders; then switching it on is put to him again, with the steps.
      - **Its review has run** (2026-12-27 UTC, queue run 79165f65): `160/2160`, 2026-12-27,
        *Not ready to use*, one serious fault, `KN1`: a command the guard has decided to refuse
        can still run. So by his answer above it stays off: `KN1` is fixed and re-checked before
        switching on is put to him again. What the guard does with a command it cannot read is
        question 4 of `420/080`; its reach is line 6 of part 2 there.
      - 🔥 **It happened again, 2027-01-02T14:06Z** (reported by a private child's
        session over the channel, recorded here by queue run 94708ddd, class only). A helper agent
        ran `pkill -f "<its own test command>" -u <user>`. macOS reads the words after the first
        pattern as more patterns, so every agent session and editor window of that user ended at
        once, with work in flight. It is `320/970`'s failure, 36 days on.
        - The helper's written bounds said never to use `pkill`, and it had read them. So the
          dispatch brief's rule has now failed twice, and a third reminder is not the fix.
        - `tools/sessionguard.py --try` on that exact command line answers BLOCKED by
          `kill-by-name` (the reporter's run). The guard was off: his answer above, and `KN1`.
        - So `KN1`'s repair and its re-check stand between the house and a third time. The reporter
          is putting the fact to the principal as new information on his own answer. No setting
          was changed.
