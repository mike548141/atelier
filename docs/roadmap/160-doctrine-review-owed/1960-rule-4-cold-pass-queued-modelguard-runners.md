- [ ] ⏳ **Rule-4 cold pass queued: `modelguard` reads the runners a multiplexer
      starts (`210/650`).** `modelguard` is a `PreToolUse` hook on every Bash
      call where it is wired, so a fault either refuses real work or lets a
      model-less launch through. The authoring session (session a8aa51a3,
      `atelier-50`, Opus 5.5, a headless work run started by the review drain
      session 3df9970b on the principal's 2026-11-30 pick, 2026-11-29 UTC)
      queues this and does not take it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/modelguard.py`,
      `tools/test_modelguard.py`, the `modelguard.py` section of
      `tools/README.md`, `CHANGELOG.md` (the commit that closes `210/650`, on
      `main`, 2026-11-29).
      *Intent record:*
      [`../210-instruments-open-features/650-a-measurably-safer-tmux-rule-for-modelguard.md`](../210-instruments-open-features/650-a-measurably-safer-tmux-rule-for-modelguard.md).
      *Questions for the pass:* does any new runner rule refuse a command
      whose `claude` is a name, a file or a search term (`script`'s
      typescript argument, `dtach` and `abduco` modes, `zellij`'s top-level
      options); is the option table for each runner right for both the BSD
      and util-linux `script`; can the `byobu` alias misread a byobu-only
      subcommand; is the corpus measure (old and new agreeing on 115,320
      real commands) sound evidence, given only 4 of them were denied.
      *Test evidence at authoring:* `python3 -m unittest
      tools.test_modelguard` passed (14 tests), niced, under heavy load.
      - [ ] ⏳ **Review:** brief [`2026-11-29-2100-modelguard-runners-cold.md`](../../reviews/2026-11-29-2100-modelguard-runners-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by an Opus subagent of headless work-run session ae8b85f3-fb57-4f98-9d34-2f3b979e2179 for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      🔀 2026-12-13 (queue run 7191800f): `⏳` put on the state line. The pass is
      briefed and has not run, so the index owed it in the review count and left
      it out. No other word changed.
      - **Review bar:** not-owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: modelguard reading multiplexer runners
        - Caught by: the ordered full pass 160/2250 reads the whole of modelguard as it
          stands today, this change included
