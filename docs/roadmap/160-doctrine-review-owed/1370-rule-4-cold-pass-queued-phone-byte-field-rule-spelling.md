- [ ] 🎯 **Rule-4 cold pass queued: `nz-phone` passes a bracketed byte field (`320/850`), and `secretscan`'s assigned rule takes both spellings (`320/840`).** The authoring session (a
      principal-opened Opus 5.5 queue run, session d0ca5d24, 2026-11-09 UTC,
      which dispatched the worker that wrote it) queues this and does not
      take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/leakscan.py`, `tools/secretscan.py`, their tests, `tools/README.md`, `CHANGELOG.md` — the commit that closes `320/850`, on `main`.
      *Questions worth the pass's time:* whether a real number can pass as a byte field; whether the second spelling can exempt a line it should not.
      *Intent record:* `320/850`, `320/840`.
      📝 BRIEF WRITTEN 2026-11-14 by a headless Opus 5.5 brief-writer (session c8eba849,
      started by an estate health sweep, orchestrator session 58027096; neither authored this
      delta): `docs/reviews/2026-11-14-0229-phone-byte-field-assigned-rule-spelling-cold.md`,
      with its `.deferred.md` sibling. The delta is one commit, `57719bfa`; its two code regions
      are unchanged at HEAD, and the brief asks the pass to judge it as landed and as it stands.
      The 30-checkout fleet probe is NOT RUN unless the spawning session supplies read-only child
      checkouts. Pass size: small. Review NOT run: it waits for a criterion-passing cold Fable
      session and the principal's explicit permission for Fable work. Neither named session may
      run it.
      🔒 CLAIMED 2026-11-15T19:57Z UTC for the cold pass, in Mike's weekly Fable drain
      (his `/fable-drain` order, 2026-11-16 06:53 NZDT; approval lapses at the
      reset, 2026-11-15 23:00 UTC). Orchestrator: a headless Opus 5.5 session
      started by drain session 21a271a5, a rule-4 off-tier orchestrator that
      holds the context partition, forms no finding and writes no severity.
      Reviewer: Fable 5.1, tier checked at selection, spawned by that
      orchestrator. Neither is a barred session (c8eba849, 58027096, d0ca5d24
      and what it started). The sibling is held out of the worktree until act 1
      is committed. The 30-checkout fleet re-run is NOT RUN: no child checkouts
      are supplied. The item's "waits for the principal's explicit permission
      for Fable work" is met by that drain order.
      ✅ PASS RAN 2026-11-15 UTC (acts 1 and 2 on Fable 5.1, under a headless Opus 5.5
      orchestrator started by drain session 21a271a5, which formed no finding):
      **PASS-WITH-FINDINGS, 0 MAJOR · 1 MODERATE · 4 minor · 5 note (YB1–YB10;
      YB9 and YB10 formed at reconcile).** No MAJOR stands: no real number or
      credential line was found to pass that should not. Verdict and folded
      sibling: `docs/reviews/2026-11-14-0229-phone-byte-field-assigned-rule-spelling-cold.md`.
      The 30-checkout fleet re-run was NOT RUN (no child checkouts supplied).
      🎯 **Mike's to rule (rule 3), plain words:**
      - **YB2 (MODERATE):** the new byte-field rule drops phone-shaped matches
        without counting them anywhere, so "no phones found" and "forty waved
        through" print the same. Options: (a) count validator drops per rule
        in the scan's output, or (b) record once that shape checks like this
        are part of a rule's definition, not an allowance, so need no count.
        Recommended: (a), a small change that keeps every suppression visible;
        the same question then applies to the digest guard (`160/990`).
      - **YB9 (note):** a narrower fix existed (the short spelling only in
        `--disable`); no child uses the short marker, so keeping both
        spellings is a choice, not a defect. Recommended: keep as built.
      - **YB1, YB3–YB5 (minor):** changelog wording on the fleet proof and the
        ten-digit case, a case mismatch that fails closed, two docstring
        sentences, two missing tests. Recommended: approve as one small fix
        item. YB6–YB8 and YB10 are notes; no action needed.
      Routing: fixes go to a fresh session, never the authoring session
      d0ca5d24 or what it started (rule 4).
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): YB1 — the
        2026-11-09 CHANGELOG entry corrected in place: an exit code cannot
        show a narrowing, the marker count is the measure, the planes were
        not recorded. YB3 — `secretscan` counts a marker in the wrong case as
        naming no rule, since it exempts nothing there (`names_no_rule` takes
        `case_sensitive`); the docstring no longer claims every scanner
        lower-cases. YB4 — the changelog sentence and docstring say only the
        exact ten-digit bracket flags; a test pins the adjoined-hex case.
        YB5 — the docstring says eight to fourteen, and why an even
        eight-digit run is safe. YB8 — `assigned,assigned-secret` counts as
        one rule disabled; the README's nested parenthesis is gone. YB10 — a
        comment on the `test_allowmarker` case naming `320/840`. No re-check owed: the pass
        returned no MAJOR (`320/1290`).
