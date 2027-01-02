- [ ] 🎯 **Rule-4 cold pass queued: the board-states design (`310/160`, `310/060`).**
      Every board in the estate would change. The authoring session (a principal-opened Opus 5.5
      queue run, session 722ac2e2, 2026-11-09, in its ruling round, which
      dispatched the worker that wrote it) queues this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection; the
      pass waits for his explicit permission for Fable work.
      Best run after he answers its three questions.
      *Pass type:* design cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/decisions/2026-11-09-board-states-design.md`,
      `docs/decisions/README.md` — the commit that lands the draft, on `main`,
      2026-11-09.
      *Questions worth the pass's time:* whether the migration keeps every child
      green; whether the measurements support the model.
      *Intent record:* `310/160`, `310/060`.
      📝 BRIEF WRITTEN 2026-11-09 by session 9bb1b984 (Opus 5.5, headless,
      started by coordinating session 74f2b8cd; neither authored this delta):
      `docs/reviews/2026-11-09-0238-board-states-design-cold.md`, with its
      `.deferred.md` sibling. Pass size: medium. Review NOT run: this pass
      waits for a criterion-passing cold Fable session and the principal's
      explicit permission for Fable work. Neither named session may run it.
      🔒 2026-11-22T22:40Z: claimed for the Fable pass by a headless per-pass
      orchestrator, session fce21971 (Opus 5.5, rule-4 off-tier orchestrator:
      it holds the partition and forms no finding), started by drain session
      eca14b23; the reviewer is a Fable 5.1 subagent, tier checked at
      selection. Neither is barred by the brief. The approval this item waits
      for is his drain order of 2026-11-23, verbatim: *"Start a fable drain or
      whatever it is called now. Target 100% of weekly budget by 11.30am NZT
      todat"*. The held-back sibling is partitioned out of the review tree
      until act 1 is committed.
      ✅ 2026-11-22T23:06Z: PASS RAN (Fable 5.1, both acts; orchestrator as claimed).
      **Verdict: PASS-WITH-FINDINGS — 0 MAJOR, 3 MODERATE, 4 minor, 3 notes
      (`BT1`–`BT10`; `BT9` and `BT10` formed at reconcile).** No standing
      MAJOR: his mid-turn words and the 2026-07-23 answer hold, and the census
      reproduces in direction on every row. MODERATE: `BT1`, the 16-item sample
      behind "a checkbox is not a child" does not reproduce (a re-draw finds 9
      of 12 real open work), so 94 ticked parents with open bodies stay false
      ticks; `BT2`, the `(claimed …)` fragment the model keys `[~]` on sits in
      0 of 44 state paragraphs, so "16 of 52" was counted another way and step
      5 would red every live claim; `BT3`, the readers and legend census is
      short (`cclive`, `ccopen`, `archivecut`, two skills' prompts, two gate
      sets, and the warn channel step 4 needs is unbuilt). Minor: `BT4` step 6
      names a retired grace; `BT5` the decisions index line is stale; `BT6` the
      census method is unrecorded; `BT10` the design's one departure from his
      words ("mixed" as a roll-up, not a no-more-work state) was argued, never
      put to him. Notes: `BT7` `moved to`/`waiting` can put a private repo and
      item on a public index; `BT8` the word grammar is not yet parseable;
      `BT9` "additive" holds for CI, not a child's local checkout behind main.
      `board --check` exit 0, `test_board` 109 OK.
      🎯 **Owed to him (rule 3, every finding is his):** (1) `BT1`, add a
      one-time read of every ticked parent with an open body box to the
      migration (counsel: yes); (2) `BT2`, define where a claim is written and
      what the check reads before step 5 can red anything (counsel: yes, with
      a count of what would red on the day); (3) `BT3`, redo the readers table
      as a grep census and add the warn channel (counsel: yes); (4) `BT10`,
      confirm or reject "mixed" as a roll-up rather than a state; (5)
      bulk-approve `BT4`–`BT9` as form corrections in the next revision.
      Recommendation: approve (1), (2), (3) and (5), and rule (4) alongside
      the design's three open questions. *Routing:* a revision session in this
      repo after his word; the revised design earns its own cold pass.
      Verdict, folded sibling and review log:
      `docs/reviews/2026-11-09-0238-board-states-design-cold.md`.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15), in the draft design:
        BT4 — step 6 names the grace mechanism and today's open grace, not the retired
        2026-11-18 one; BT5 — `docs/decisions/README.md`'s line says a real blocker is a
        field and a maybe-later item gets no mark; BT6 — the design says its census method
        was not recorded and points at the verdict's re-run; BT8 — one word-grammar table,
        and Shape A's "fails loud" matches step 4's warning; BT9 — step 1 names the pin lag
        of a local checkout behind `main`. No re-check owed: the pass returned no MAJOR
        (`320/1290`).
      - Not built: BT1, BT2, BT3, BT7 and BT10 are choices (420/060).
