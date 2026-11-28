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
