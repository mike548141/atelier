- [ ] **Rule-4 cold pass queued: every check states its five declaration fields (`115/120`, step 0).** The authoring session (a
      principal-opened Opus 5.5 queue run, session d0ca5d24, 2026-11-09 UTC,
      which dispatched the worker that wrote it) queues this and does not
      take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code cold pass, first of its kind, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/floor.py`, `tools/floorfleet.py`, their tests, `tools/README.md`, the status line in `docs/method/GUARDS.md`, `CHANGELOG.md` — the commit that closes step 0 of `115/120`, on `main`.
      *Questions worth the pass's time:* whether a `Declares` citation that resolves actually names the rule it claims; whether an `Unmet` can read as met in any view.
      *Intent record:* `115/120`, the design note in `docs/decisions/`.
      *Brief:* written 2026-11-14 UTC by a headless brief-writer (session 263945c1) for
      an estate health sweep, `docs/reviews/2026-11-14-0318-check-declarations-step-0-cold.md`,
      held-back material in its `.deferred.md` sibling. Waiting on Mike's Fable approval;
      sessions 263945c1, 58027096 and d0ca5d24 may not run it.
      🔒 2026-11-22T22:49Z: claimed for the Fable pass by a headless per-pass
      orchestrator, session cd7d5f1e (Opus 5.5, rule-4 off-tier orchestrator:
      it holds the partition and forms no finding), started by drain session
      eca14b23; the reviewer is a Fable 5.1 subagent, tier checked at
      selection. Neither is barred by the brief. The approval this item waits
      for is his drain order of 2026-11-23, verbatim: *"Start a fable drain or
      whatever it is called now. Target 100% of weekly budget by 11.30am NZT
      todat"*. The held-back sibling is partitioned out of the review tree
      until act 1 is committed.
      ✅ 2026-11-22T23:44Z: PASS RAN (Fable 5.1 reviewer; orchestrator session cd7d5f1e, started
      by drain session eca14b23, formed no finding). Verdict PASS-WITH-FINDINGS: 0
      MAJOR, 2 MODERATE (CD1, CD2), 5 minor (CD3–CD7), 7 notes (CD8–CD14, two formed
      at reconcile). No standing MAJOR. Verdict, reconcile, folded sibling and review
      log are in the brief.
      🎯 Mike's to rule (rule 3, record all, apply nothing), plain:
      CD1: a child's declaration can claim a rule was reviewed with any text at all,
      and its "meets all five" count rises; should `reviewed` have to name a real
      verdict file? Recommended: yes, checked like a citation.
      CD2: six checks still print the allow-marker question as open, though the
      2026-11-12 answers in `GUARDS.md` settled it; who restates them? Recommended:
      the `160/1440` pass or the group-A lane, retiring the four stale statements
      together.
      CD3–CD7: two small reader hardenings (an unparseable test file, symlinks), two
      wrong reasons in the registry, one doc mirror; recommended as one `floor.py`
      lane, in a bulk yes. CD8–CD14: notes carried into the group lanes.
      Routing: findings land in a build lane on `tools/floor.py`; none is applied.
      🧩 2026-12-14 (queue run 4817868d): **CD2 fixed.** The six declarations, the README and
      the design note no longer call the allow-marker question open; they say he answered it
      on 2026-11-12 and that each check's own `fits` answer is what is left (`115/120`).
      The other findings here still wait for him.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): CD1 CD3 CD4 CD6 CD7 — in
        `floor.py`'s declaration reader: `reviewed` makes a rule `met` only where it names a
        file that exists under `docs/reviews/`, else the rule stays `resolves` and says why;
        a replay in a test module that does not parse is that field's finding and leaves the
        other four alone; a cited path is judged after symlinks, so none reads a file
        outside the repo; `quotescan`'s reason no longer says the field cannot hold two
        citations; the module docstring and `REPO-STANDARD.md` name the `declares` key.
        Reported only: no exit code moved, and no registry entry changed state. No re-check
        owed: the pass returned no MAJOR (`320/1290`).
      - Already fixed, found 2026-12-27 under 420/060 (approved 2026-12-15): CD5 —
        `secretscan`'s entry cites `SECRETS.md` § *The boundary's posture* and resolves.
      - Noted 2026-12-27 UTC, queue run 79165f65: no decision of the principal's is left here,
        so the 🎯 is off the state line (the board's legend keeps it for a ruling that is owed).
        Owed: no re-check, since the pass returned no MAJOR (`320/1290`).
        `CD8` to `CD14` are notes nobody has compared
        with the code.
