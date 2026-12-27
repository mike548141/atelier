- [ ] 🎯 **Rule-4 cold re-check queued: the fixes for two MAJOR findings, how a guard's
      own-work convention is held (`GW1`) and how a standardise run tells a one-file board
      from no board (`TS1`).** Authored 2026-12-14 by queue run 4817868d (Opus 5.5
      orchestrating an Opus 5.5 worker), which queues this and neither briefs nor takes it.
      Owed reviews run in the next drain.
      *Scope:* one pass, scoped to the two fixes (`method/REVIEW.md` § *When a finding is
      fixed before use, and when fixes earn a re-check*). The findings still owed on
      `160/1510` and `160/1690` are not in it.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/GUARDS.md` § *Where a guard recognises its own
      work by a convention*, `docs/build/REPO-STANDARD.md`, `skills/repo/create.md`,
      `skills/fleet/adopt-prompt.md`, `skills/fleet/worker-prompt.md`,
      `skills/fleet/sweep.md`, `CHANGELOG.md`: every commit on `main` after `0631eff1` up to
      and including the commit that lands this pointer.
      *The open sibling:* `160/1620` shares `GUARDS.md` and is briefed, and a brief pins its
      delta, so this is its own pass.
      *Intent records:* the review bar's answers are at the end of `1690`;
      [`1510-rule-4-cold-pass-queued-guard-convention-and-point-of-use-wording.md`](1510-rule-4-cold-pass-queued-guard-convention-and-point-of-use-wording.md)
      and
      [`1690-rule-4-cold-pass-queued-template-scaffolds-the-store-board.md`](1690-rule-4-cold-pass-queued-template-scaffolds-the-store-board.md).
      - [x] **Review:** brief [`2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.md`](../../reviews/2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.md) — PASS RAN 2026-12-27, folded.
        Briefed 2026-12-20 by a headless brief-writer (transcript `5d650dc6`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        One pass for the re-check `160/1510` and `160/1690` owe. Queued, waiting on the
        principal's approval of the review tier; the held sibling is outside the tree.
      - [x] **Claimed 2026-12-27T21:35Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. The drain queued
        the pass as `160/1510`; the brief names this item as its one open pointer, so the claim
        sits here. Orchestrator: headless Opus 5.5 session 1b788f2c, started for this pass by
        drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator,
        holds the context partition, commits the records, forms no finding and writes no
        severity. Neither it nor the drain session wrote the brief or the delta, and neither was
        started by a barred session (the brief-writer `5d650dc6`, its starter `5ec7b52c`, queue
        run `4817868d` with its worker, queue run `78ca9153` with its worker). Reviewer: one fresh
        Fable subagent (the newest version; its exact model id goes in the verdict as it reports
        it). The held sibling is outside the repo (never committed) and is released only after
        act 1 is committed.
        Claim spent at the fold.
      🎯 **PASS RAN 2026-12-27 (Fable reviewer, `claude-fable-5-2`; headless orchestrator 1b788f2c,
      Opus 5.5, off-tier, formed no finding): Sound with findings, 8 findings: 0 MAJOR, 3 MEDIUM,
      5 LOW (`GR1`–`GR8`; `GR8` formed at reconcile).** `TS1`: the three cases, followed to the
      letter in scratch repos, keep every entry, and the old-text control still loses all four
      behind a green check. `GW1`: each of the three pointers lands on text that says what the
      subsection claims. Act 1 `7bbd3ef3`; at reconcile `GR2` moved from risk to issue (still
      MEDIUM); sibling and the reviewer's log folded into the verdict.
      *Standing MAJOR:* none. The re-check returns no counted MAJOR, so the chain on both subjects
      stops here, with one reservation (below) that is the principal's.
      *Mike's to rule (rule 3; all 8, nothing applied).* Issue: `GR2` (the fix is wording only:
      `board.py` still overwrites an unmarked index and its own message still says to rebuild;
      the tool-side refusal the first verdict counselled was routed to `160/1670`, whose pass had
      already run without it, so nothing on the board owns it; in simulated sessions given only
      the red check, three of three lost unconverted entries on a half-converted board, seven of
      seven kept them with the delta's words). Risks: `GR1` (a board named `docs/roadmap.md` or
      `docs/Roadmap.md` reads as "no board"; on a case-insensitive volume seed plus rebuild loses
      it), `GR6` (`GW1` answers 2 and 3, as worded, miss the grounding incident unless the fixture
      or control comes from the other copy), `GR3` (store form decided by the first line alone;
      the marker spelled three ways in three homes), `GR4` (some states are stranded or left with
      no next step; nothing lost), `GR5` (loose ends against "the test has one home", two of them
      the still-owed `TS4` and `TS2`), `GR7` ("strongest first" asserted, reads as pick-one),
      `GR8` (the first verdict's "recognise by a fact" rung is absent from a list that reads as
      complete).
      *Owed ask, the reservation (act 2, question 8):* the reviewer rated `GR2` MEDIUM because the
      fix closed the instructed path and none of the 30 repos counted is in the state the loss
      needs. Options: (a) accept MEDIUM, and the chain stops; (b) read a silent loss shown in
      simulated sessions as MAJOR, which makes the count on the standardise subject 1 then 1, and
      the section's rule is then to stop and put it to him. Recommendation (the reviewer's): (a),
      with `GR2`'s tool-side refusal given an owning item either way.
      *Routing:* fixes, if he rules them, go to a build session that wrote none of this pass or the
      delta; `GR2`'s `board.py` refusal needs a new item (it has no home). With no MAJOR, the
      fixes close by `REVIEW.md` § *The lifecycle* step 5 with no further pass.
      *Bookkeeping for the drain:* the `GR` prefix is also reserved by
      `docs/reviews/2026-12-20-1556-repo-groups-design-cold.md`; this brief was written first and
      used it, so that later pass needs another prefix.
