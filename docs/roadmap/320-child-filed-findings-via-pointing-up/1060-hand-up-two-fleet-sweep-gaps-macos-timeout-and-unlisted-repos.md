- [x] **Hand-up: two gaps one fleet sweep hit: headless sessions keep reaching for `timeout`, which macOS lacks, and nothing mechanical lists a repo the sweep config leaves out, so an orchestrator can skip one without noticing.** Reported 2026-12-06 by a private child's fleet sweep, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.
      Two findings from one sweep run (about 45 headless sessions). Both were
      worked around in the run. They are reported so the house can decide
      whether to close them.

      **1. `timeout` on macOS.** Six of the sweep's headless
      sessions (workers and brief-writers) wrapped a CI watch in
      `timeout <n> gh run watch …`. On macOS that command does not exist, so
      it exits 127. Each session then read the error and fell back to a
      bounded poll or a listing at the full SHA. No result was wrong, but
      each one cost a retry, and a less careful session could read exit 127
      as "CI failed" or "the wait ended". Nothing in `skills/fleet/*.md`
      suggests `timeout`: the sessions bring the habit with them. Suggested
      (the design is atelier's): the fleet prompts' CI step names one wait
      that works on macOS. This is the same place `1030` points at. Or
      `TOOLBOX.md` records that macOS has no `timeout`, beside where it lists
      the shell's expected tools.

      **2. A repo the config leaves out is skipped without anything saying
      so.** `skills/fleet/sweep.md` step 1 says a repo found on disk or on
      the forge that the config does not list is reported to the principal.
      That is an instruction to the orchestrator, and nothing checks it. In
      this run the orchestrator did not do it. A public child created eleven
      days earlier (renamed from an earlier package, with an atelier pin 403
      commits behind and no CI workflow at all) was missing from the config.
      It was swept only after the principal asked why it had been left out.
      The previous sweep missed it the same way. Suggested: `ccfleet plan`
      (and the sweep's step 1) lists every directory under `repos_root`, and
      every forge repo of the profile's account, that carries an atelier pin
      or floor stamp but is not in the config, as its own section. Then the
      check runs every time instead of depending on the orchestrator
      remembering it.

      **Not fixed in passing:** reported first. The child added the missing
      repo to its own config and swept it, and it handed its sessions no
      `timeout` advice of its own.

      ✅ **Finding 1 done 2026-12-06 (queue run 862b74c2, `atelier-7d`, Opus 5.5 orchestrating Sonnet 5.5 workers, principal-opened by `/atelier:work run`), with `320/1030`:** every fleet
      prompt's CI step now names `ccci wait`, which keeps its own clock, and
      says never to use `timeout`; `TOOLBOX.md`'s macOS note points at it.
      **Still owed:** finding 2 (list a repo the sweep config leaves out).
      Claim released.

      ✅ **Finding 2 done 2026-12-13 (queue run 7191800f, a Sonnet 5.5 worker, Opus 5.5
      orchestrating):** `ccfleet plan` now has its own section for each repo the
      config leaves out (`instruments/ccfleet`, `unlisted_reading`; in `--json` as
      `unlisted`). On disk: a git repo under `repos_root` with an atelier pin or the
      stamped floor, not a config repo, found by `tools/pins.py` (`adopters`, one more
      mode of `discover`, so no second finder). On the forge, behind `--fetch`: the
      account's repos with a pin or stamp and no checkout, found by
      `tools/floorfleet.py` (`forge_unlisted`, built on the listing `discover_github`
      already read). Not a miss, left out and named: a linked worktree, another checkout
      of atelier, a second checkout of a listed repo, another owner's repo, and (read
      from the forge) an archived repo or a fork. A half it could not read prints
      `unknown` and why; without `--fetch` the forge prints `not checked`. Man page and
      `skills/fleet/sweep.md` step 1 updated. **Still owed:** a sweep orchestrator that
      acts on the section is not enforced by anything but the step's words.
      review: not warranted (a read-only section in a report, which says `unknown`
      when it cannot read; nothing acts on it but a person or an orchestrator who
      can open the named repo).
