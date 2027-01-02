- [~] (claimed 2027-01-02-1752, session 94708ddd, wt: atelier-qr-9470-doctrine) **Hand-up: doctrine says which model to pick and nothing on how hard
      it should work, and the principal has asked for that advice.**

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing
      up*. Filed 2026-12-28 UTC by a drain session (Opus 5.6). His words that
      day, verbatim: *"we should set advice about how to set the effort level
      of the model - something I dont know enough about to advise
      proeprly"*. So this is a proposal to weigh, and no level below is his
      choice. <!-- spellscan:allow: his words, verbatim -->

      **The gap.** `docs/method/` never mentions the setting. `1200` asks for
      it to be named and read back on reviews only.

      **What the maker says** (read 2026-12-28 UTC through a fetch agent; <https://platform.claude.com/docs/en/build-with-claude/effort> <!-- wrapscan:allow: a link cannot wrap -->
      and <https://code.claude.com/docs/en/model-config>):

      - Effort changes thinking, tool calls and text together, so it moves
        quality, cost and time at once. It is *"a behavioral signal, not a
        strict token budget"*. Levels are set per model, so high on one is
        not high on another.
      - Suggested starting points: Opus 5.6 and Sonnet 5.6 medium, Haiku 5.5
        medium, Fable 5.2 high.
      - Lower levels make fewer tool calls, and Sonnet 5.6 at low *"checks
        its work less"*. The top level *"may show diminishing returns and is
        prone to overthinking"*.
      - In Claude Code, for these versions, a top-level `effortLevel` in user
        settings is ignored; `modelSettings` names each model. A helper on
        another model does not take its session's level.
        `CLAUDE_CODE_EFFORT_LEVEL` overrides everything.

      **What the child has measured.** One review brief run both ways: high
      wrote about 1.8 times as much as medium at about 1.8 times the price,
      and found one MAJOR where medium found two. That is one pair, with
      other differences between the runs, so it settles nothing about
      quality. Nothing has been measured for building work.

      **A possible shape, for atelier to weigh.** Beside the model rule in
      `ECONOMICS.md`, in this order:

      1. Pick the model first, then the effort. Effort does not make a model
         fit for a job it is not fit for.
      2. Start at the maker's suggested level for that model and version, and
         look it up again when the version changes.
      3. Go up a level where a miss is costly or silent: code that ships,
         security, money, anything that cannot be undone, or a job that has
         already failed once at the lower level.
      4. Go down only for simple work whose result is checked anyway:
         fetching, sorting, formatting.
      5. Name the level where the model is named, for helpers too, and read
         it back from the transcript where the result has to be trusted. A new
         version with no entry in the settings falls back silently.
      6. Reviews run at the level the principal names, never lower to save
         budget (`430/010`).

      **Worth testing before it binds:** a few finished building jobs run
      again one level down, compared on defects as well as cost.

      **Written, 2027-01-02** (queue run 94708ddd): six lines of advice in
      `docs/method/ECONOMICS.md` § *Then the effort: how hard the model
      works*, marked as the repo's advice and as unmeasured for building
      work. The maker's two pages were fetched and read again that day. What
      the list above says of them holds, with three things to add:

      - The two pages disagree on Fable 5.2. The API page says start at
        high, which is also the API's default; Claude Code's own default for
        it is medium. So a review with no level set runs below the maker's
        suggested start.
      - `CLAUDE_CODE_EFFORT_LEVEL` outranks every other way of choosing a
        level, but a `maxEffortLevel` cap still limits the result.
      - The maker warns against the top level by habit: above high, gains on
        Fable 5.2 are *"uneven and depend on the task"*.

      "Code that ships" became "code whose tests would not catch the miss",
      because the first would send nearly all building up a level. The
      trial, a few finished jobs run again one level down, is not done.
