- [~] 🎯 (claimed 2027-01-02-1639, session 94708ddd, wt: atelier-qr-9470-leakscan) **Rule-4 cold pass queued: `leakscan`'s ipv4 rule skips a
      user-agent version (`115/460`), and the two adoption graces removed
      from `board` and `leakscan` (`010/190`).** A narrowed detection rule is
      a silent-failure surface: a real address the new shape skips reports
      nothing. Built by a worker of queue run 08cd3b95 (Opus 5.5,
      principal-opened, 2026-11-20 UTC), which queues this and does not take
      it or brief it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/leakscan.py`, `tools/test_leakscan.py`,
      `tools/board.py`, `tools/test_board.py`, `tools/test_floor.py`,
      `tools/test_report.py`, `tools/README.md`, `docs/method/SECRETS.md`,
      `CHANGELOG.md`, and the one-line comment edits in `tools/allowmarker.py`,
      `tools/attribscan.py`, `tools/blockscan.py`, `tools/pdlistscan.py`,
      `tools/pins.py`: the commits that close `010/190` and `115/460`, on
      `main`.
      *What to test hardest:* the ipv4 skip's boundaries (a capitalised
      word, a slash and a real address in prose is accepted as a version, and
      pinned by a test; is that the right cost?); that the grace removal left
      post-date behaviour exactly as it was the day after the date; and that
      no reader of the removed `--json` key `binary_grace` is left.
      *Intent records:*
      [`../010-board-store-migration-per-item-files-mik/190-remove-the-two-adoption-graces-after-their-date.md`](../010-board-store-migration-per-item-files-mik/190-remove-the-two-adoption-graces-after-their-date.md),
      [`../115-guardrail-architecture-mike-commissioned/460-ipv4-rule-reads-a-browser-version-as-an-address.md`](../115-guardrail-architecture-mike-commissioned/460-ipv4-rule-reads-a-browser-version-as-an-address.md).
      No brief yet: a brief-writer this run did not start writes it. **Drain
      priority: not set by the principal; this run suggests low.**
      - [ ] 🎯 **Review:** brief [`2026-11-29-1944-ipv4-user-agent-and-grace-removal-cold.md`](../../reviews/2026-11-29-1944-ipv4-user-agent-and-grace-removal-cold.md) — PASS RAN 2026-12-27 UTC (below).
        Briefed 2026-11-29 by a subagent worker of headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d
        for the 2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - [x] **Claimed 2026-12-27T16:07Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session 8c897f6a, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (8a554ca5, 08cd3b95). Reviewer: one fresh Fable subagent (the newest
        version; its exact model id goes in the verdict as it reports it). The held sibling is
        outside the repo (it was never committed) and is released only after act 1 is committed.
      - [ ] 🎯 **PASS RAN 2026-12-27 UTC** (Fable, `claude-fable-5-2`; reviewed at HEAD `0ed32947`,
        act 1 committed unrevised as `b701cd24` before the sibling opened). Verdict: **Not ready to
        use (FAIL in the brief's words), 2 MAJOR · 4 MODERATE · 6 minor · 1 note after the
        reconcile (`UA1`–`UA14`; `UA14` formed at reconcile, `UA12` withdrawn as the reviewer's
        error).** The grace removal's behaviour claim holds (same exit codes and findings on and
        after 2026-11-18, before and after `734930ef`); the ipv4 skip does not. **Standing MAJORs,
        both reproduced:** `UA1`, the skip is far wider than a browser version: 26 probe lines and 8
        path names carrying a real address (log, config and prose shapes) reported before
        `af74cf91` and are silent after it and at HEAD, with a clean exit; `UA4`, `734930ef`
        renamed a test class onto an existing `BinaryGate`, so 12 gate tests (11 then, one added
        since) never run, and a mutant letting an ignore glob hide a tracked binary leaves the
        suite green. **Owed to the principal (rule 3, every finding is his to decide; nothing
        applied):** `UA1` and `UA4` first; then the MODERATEs `UA2` (the skip is uncounted: a run
        that skipped addresses prints like a clean one), `UA3` ("the cost is accepted" names
        nobody; the intent record shows the worker accepting it, no answer of his cited), `UA5`
        (seven loosening mutants leave the suite green; `--selftest` has no case for the skip) and
        `UA7` (a non-blocking board notice prints an advisory count of 0 under a green tick,
        against three texts; cause shared with later commit `57e11f91`); then the minors `UA6`,
        `UA8`–`UA11`, `UA14` and note `UA13` as the verdict lists them. Plus one ask:
        **disclosure** — the reviewer notes `UA1` is a false negative in a shipped scanner, which
        `SECURITY.md` puts in scope, and that the class is already published in the source and
        changelog ("Accepted cost: …"); whether it also takes the private path is his call.
        Recommendation (orchestrator, on the reviewer's grounds): no advisory, since the verdict
        discloses nothing the public source does not; fold `UA1`, `UA2`, `UA5` into one build item
        that narrows and counts the skip. Routing: fixes are Opus build work on `tools/leakscan.py`,
        `tools/test_leakscan.py`, `tools/board.py`, `tools/README.md`, `docs/method/SECRETS.md` and
        the changelog, after his ruling; `UA9` goes to the one child whose script reads the
        removed summary field (by its own session, unnamed here); `UA14` is one line owed in
        `010/190`. NOT RUN or not done, disclosed: `/security-review` (landed delta, clean tree;
        code-altitude read done by hand), the 4 MiB line-window path (reasoned, not probed), an
        unmutated `test_floor` baseline in the scratch copy (bears on one sentence of `UA4`), and
        an end-to-end read of `leakscan.py` and `board.py`. Re-run list green at HEAD (508 / 124 /
        114 / 302 tests, selftest OK). Orchestrated by headless Opus 5.5 session 8c897f6a, started
        by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb (off-tier, formed no finding);
        sibling and review log folded into the brief:
        [verdict, reconcile, folded sibling and review log](../../reviews/2026-11-29-1944-ipv4-user-agent-and-grace-removal-cold.md).
      - **Repaired 2027-01-02 UTC (queue run 94708ddd, worker, Opus 5.6).** `UA4` first: the hidden
        class is `BinaryGateCore`, its 12 tests run and pass, and `test_scanner_rules` fails on a name
        defined twice in any test module. `UA1` the skip passes only a named browser's token and the
        reduced version (three digits, then `.0.0.0`); every line and path name in the verdict's table
        reports again, and `115/460`'s case still passes. `UA2` each skip is counted on the `suppressed:`
        line, in `--json` and by `--messages`. `UA3` the text no longer says a cost was accepted;
        `115/460` records that nobody was asked. `UA5` every excluded neighbour, end character and part
        of the version is pinned, and `--selftest` has a case each way. `UA6` the line that never
        matched is replaced, and each skipped line is checked to match without the skip. `UA7`
        `board --check` counts its dated notice, and the three texts say so. `UA8` the README names
        what the skip can miss. `UA10` three comments state the rule without the stale example;
        deferred: needs `tools/pins.py` (two comments), held for its review. `UA11`, `UA13` the
        corrected figures go in this landing's changelog entry. `UA14` recorded in `010/190`.
        *Not done:* `UA9` belongs to another repo; `UA12` was withdrawn.
        *Newly stopped:* read-only over 31 repos, none but atelier itself, on one line of this
        pass's own folded review log, which now carries a reasoned marker.
