- [~] ⏳ **Rule-4 cold pass queued: `ccclose` check 15, launched work finished
      (`210/460`), its four close listings (`210/480`), and the session-open
      hook `tools/idhook.py` (`210/490`).** The authoring session (12a41aa2,
      Opus 5.5, principal-opened, 2026-11-22 UTC, which wrote `idhook` and
      dispatched the Sonnet worker that wrote the `ccclose` changes) queues
      this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* cold pass on an instrument's new verdict policy and on an
      instruction channel, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccclose`,
      `instruments/ccclose.test.js`, `instruments/man/ccclose.1`,
      `instruments/ccclose.design.md`, `instruments/README.md`,
      `docs/method/RECORD.md`, `docs/method/CONCURRENCY.md`: the two commits
      that close `210/460` and build `210/480`, and the later one that closes
      `210/510`, and the one that closes `210/540` and `210/550` (check 15
      accepts later evidence that a detached launch ended), on `main`; and
      `tools/idhook.py`, `tools/test_idhook.py`, `tools/README.md`: the
      commits that close `210/490`.
      Widened 2026-11-27 by folding `160/1560` here (board `460/040`, one open pass per
      subject; his pick *"Drop 8, merge 6 (Recommended)"*): `instruments/ccclose`,
      `instruments/ccclose.test.js`, `instruments/man/ccclose.1`,
      `instruments/ccclose.design.md`, `instruments/README.md`: the commit that lands the
      `ccclose` half of `020/470` (`74a0ceaf`); and `tools/floorhook.py`,
      `tools/test_floorhook.py`, `tools/README.md`: the later commit that closes `020/470`.
      Intent record for that part:
      [`../020-policy-as-code-programme-five-tracks-mik/470-a-hook-that-fails-noisy-when-a-child-floor-copy-is-stale.md`](../020-policy-as-code-programme-five-tracks-mik/470-a-hook-that-fails-noisy-when-a-child-floor-copy-is-stale.md).
      The folded item's own notes stay in `160/1560`.
      *What to test hardest:* the principal's ruling quoted on `210/460`, that
      anything the session launched is a blocker: which states fail and which
      only warn (an unreadable process table, a schedule); the harness and
      MCP-server exclusions, which must not hide a real detached run; argv
      never printed whole. For `210/480`: a principal prompt that the every-ask
      listing drops, and another repo's failure counted in the verdict. For
      `idhook`: it injects text into every session on the principal's machine
      at start, so what it may say and whether a hostile registry file could
      steer it.
      For `210/540`/`550`: whether any of the three after-the-fact forms can
      clear a launch that is still running (a pid reused, a pattern that
      misses the live process, a stale result file from an earlier run).
      *Approval:* none yet; owed to the principal before the pass runs.
      - [ ] ⏳ **Review:** brief [`2026-11-29-1951-ccclose-launched-work-and-close-listings-cold.md`](../../reviews/2026-11-29-1951-ccclose-launched-work-and-close-listings-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
        - ✅ **Widened 2026-12-12 to cover `160/1910`; no longer held.** 💬 His pick of 2026-11-30, quoted on
          `160/1910`, sent that delta (`210/690`: `ccclose` counts a subagent's background shells; a
          worker's wait must be able to end) to this pass. Headless brief-writer af8ed913 (Opus 5.5),
          started by a fleet health sweep (orchestrator 6346300e), neither of which wrote any of either
          delta, widened the brief in place: re-pinned at `4c49e912`, added `1de3ef1f` and the wait
          rules, re-ran its re-run lines, and re-wrote the held sibling (36 questions, 13 facts,
          user-local, outside the repo). No later commit on these paths joins the pass; the brief's
          table names the pass that owns each. Briefed and not yet run: waiting on the principal's
          approval of the review tier. Barred from running it, beyond the brief's own list:
          af8ed913, 6346300e, and a2097e54 with its worker.
      - [~] **Claimed 2026-12-27T22:36Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain; then
        ~10:55 NZDT, "Keep pushing". That order is the approval of the review tier this item and
        its brief wait on. Orchestrator: headless Opus 5.5 session d9f1ef83, started for this
        pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier
        orchestrator, holds the context partition, commits the records, forms no finding and
        writes no severity. Neither it nor the drain session wrote the brief or the delta, and
        neither was started or instructed by a barred session (the brief's list: `12a41aa2`,
        `78ca9153`, `a2097e54`, `057cdb77`, `c7a1e36e`, their workers, `8a554ca5`, `af8ed913`,
        `6346300e`). Reviewer: one fresh Fable subagent (the newest version; its exact model id
        goes in the verdict as it reports it). The held sibling is outside the repo (never
        committed) and is released only after act 1 is committed.
