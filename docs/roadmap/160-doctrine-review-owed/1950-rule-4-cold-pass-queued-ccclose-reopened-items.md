- [ ] ⏳ **Rule-4 cold pass queued: `ccclose` lists a reopened item as reopened,
      not completed (`210/720`).** `ccclose`'s identifiers block is pasted into
      records as fact, so the authoring session (session a8aa51a3, `atelier-50`,
      Opus 5.5, a headless work run started by the review drain session 3df9970b
      on the principal's 2026-11-30 pick, 2026-11-29 UTC) queues this and does
      not take it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccclose`,
      `instruments/ccclose.test.js`, `instruments/ccclose.design.md`,
      `instruments/man/ccclose.1`, `CHANGELOG.md` (the commit that closes
      `210/720`, on `main`, 2026-11-29).
      *Intent record:*
      [`../210-instruments-open-features/720-ccclose-lists-a-reopened-item-as-completed.md`](../210-instruments-open-features/720-ccclose-lists-a-reopened-item-as-completed.md).
      *Questions for the pass:* does any order of confirmed, unconfirmed and
      squash-only commits list an item on both `completed` and `reopened`, or
      on neither when it moved; is an item closed before the window, reopened
      and re-closed in it read right; does the new `--json` key break a
      reader that compared the board objects whole.
      *Test evidence at authoring:* the board subset of
      `instruments/ccclose.test.js` (14 tests, `--test-name-pattern`) passed;
      the full suite was not run locally under a load near 300 on 12 cores,
      so CI's run on `main` is the full-suite evidence.
      - [ ] ⏳ **Review:** brief [`2026-11-29-2100-ccclose-reopened-items-cold.md`](../../reviews/2026-11-29-2100-ccclose-reopened-items-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by an Opus subagent of headless work-run session ae8b85f3-fb57-4f98-9d34-2f3b979e2179 for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      🔀 2026-12-13 (queue run 7191800f): `⏳` put on the state line. The pass is
      briefed and has not run, so the index owed it in the review count and left
      it out. No other word changed.
      - **Review bar:** not-owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: ccclose lists a reopened item as reopened
        - Caught by: a label in a report the session reads at once, with a test; the never
          list names an output shape
