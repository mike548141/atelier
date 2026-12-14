- [~] (claimed 2026-12-14-1138, wt: atelier-qr-4817-guard) 🎯 **Hand-up: the principal ruled that the session safety guard is the house's to build, the engine and the general rules here, with only truly instance-specific rules kept in a private child; this answers `320/970` (c) with yes.** Reported 2026-11-28 by a private child's queue run, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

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
