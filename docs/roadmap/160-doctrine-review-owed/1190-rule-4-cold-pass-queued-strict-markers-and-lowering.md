- [ ] 🎯 **Rule-4 cold pass queued: a malformed allow-marker goes strict after
      a dated warning (`160/480`, `160/110`), and a check may be lowered only
      declared, reasoned and expiring (`020/170`).** The shared marker reader
      runs in every child. The authoring session (a principal-opened Opus 5.5
      queue run, session 722ac2e2, 2026-11-09, in its ruling round, which
      dispatched the Sonnet worker that wrote them) queues this and does not
      take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code and doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/allowmarker.py`, the scanners that read
      it, their tests, `tools/README.md`, `docs/method/GUARDS.md`,
      `docs/method/README.md`, `CHANGELOG.md` — the commits that close those
      three items, on `main`, 2026-11-09.
      *Questions worth the pass's time:* whether any malformed form still
      exempts after the date; whether the new rule covers every way a repo
      can soften a check.
      *Intent record:* the three items named above.
      *Brief:*
      `docs/reviews/2026-11-09-0153-strict-markers-and-lowering-cold.md`,
      written 2026-11-09 UTC by session `d16dc612`, a headless Opus 5.5
      brief-writer started by `74f2b8cd` (neither may run it); its
      held-back sibling holds one pointer block, 3 questions and 2
      facts. *Size:* large. The pass waits for his approval of Fable.
      🔒 2026-11-22T19:58Z: claimed for the Fable pass by a headless per-pass
      orchestrator, session c7e7ec68 (Opus 5.5, rule-4 off-tier orchestrator:
      it holds the partition and forms no finding), started by drain session
      eca14b23; the reviewer is a Fable 5.1 subagent, tier checked at
      selection. Neither is barred by the brief. The approval is his drain
      order of 2026-11-23, verbatim: *"Start a fable drain or whatever it is
      called now. Target 100% of weekly budget by 11.30am NZT todat"*. The
      held-back sibling is partitioned out of the review tree until act 1 is
      committed.
      ✅ 2026-11-22: PASS RAN, both acts, on Fable 5.1 (orchestrator session
      c7e7ec68, started by drain session eca14b23; neither forms a finding).
      **Verdict: PASS-WITH-FINDINGS — 0 MAJOR · 3 MODERATE · 4 minor · 3
      notes** (SML1–SML10); no finding formed or changed at reconcile.
      *Standing MAJOR:* none. The strongest: SML1 (MODERATE, security), the
      grace warning and `--census` print a marker head raw (control and bidi
      characters, a glued token echoed in full), the class AM9 fixed only on
      the ignore-loader path.
      🎯 *His to rule (rule 3), all ten, nothing applied:* SML1 neutralise
      both echo paths and pin them (recommended: yes, `report.safe_text`
      plus a cap, as the later 110/010 note does); SML2 a run-time count of
      grace-honoured markers through 2026-12-09 and a census that tells a
      fixture from a live marker (recommended: yes, mirroring AM10); SML3
      the ignore-file glob is both a check-level lowering and an undated
      acceptance in GUARDS: either it takes an end date like `advisory`, or
      it moves to the Line row (the reviewer gives no pick; the wording went
      past his "Allow if declared + expiring" answer); SML4–SML7 minor doc
      and grammar fixes (one statement of the rule, Repo rows in the
      lowering table, the glued-reason sentence, the wrapped-code-span
      caveat); SML8–SML10 notes. Counsel sits beneath each finding.
      *Routing:* the rulings go to him in one bulk list; a build session
      applies what he approves; SML1 and SML2 matter before the grace date,
      2026-12-09. Verdict, reconcile, folded sibling and the reviewer's log:
      the brief.
      ✅ 2026-12-14 (queue run 4817868d): the grace code is deleted from
      `tools/allowmarker.py` (the constant, `in_malformed_grace`, the
      warning, `malformed_seen`, and the census's two-way message). A
      malformed scoped marker exempts nothing with no clock involved, as it
      already did after 2026-12-09. Findings and exit codes unchanged;
      measured with every marker-reading scanner run before and after over
      this repo. Not a ruling and nothing of his applied: SML1 and SML2 are
      still his to rule, now smaller.
      *SML1, what went:* the warning's echo path (`_warn_malformed`).
      *SML1, what remains:* `allowmarker.py --census` still prints each
      marker head raw, with no `report.safe_text` and no cap (checked in
      `main`: `print(f"{rel}:{n}: {head}")`), so control and bidi characters
      reach the terminal there; the finding's counsel for that site and its
      pin stands. The "present but unparseable" note already maps
      non-printables to `?` and caps the head, as the finding said.
      *SML2, what went:* the run-time count of grace-honoured markers (a
      `markers_malformed_honoured` tally, the fleet column) is moot, since
      nothing is honoured. *SML2, what remains:* the census cannot tell a
      fixture or a mention from a live marker (14 rows at this commit: 10 in
      test files, 2 in tool source, 2 in documentation), so "no live malformed marker" still
      rests on reading the rows; the counsel to skip paths the scanner's
      ignore globs exempt and flag quoted or unmatched-backtick rows stands.
      *SML3 to SML10:* untouched.
      review: not warranted — it deletes code no clock can reach any more; every
      marker-reading scanner gave the same findings and exit codes before and after.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): SML1 SML2 SML4 SML5 SML6 SML7
        SML8 — the marker census prints a head cut to length with control characters replaced,
        labels a row inside an open quote or code span as probably a mention, and counts without
        listing a marker in a file its scanner ignores (on this repo 14 rows became 12, 11 of
        them labelled); `GUARDS.md` condition 4 says the end date is always required at the
        check and repo levels, and the lowering table has the three repo rows; the README states
        the colon limit, the one-line code span and `outside-root`. SML2's run-time count is
        moot since 2026-12-14. SML3 and SML10 are his to decide. No re-check owed: the pass
        returned no MAJOR (`320/1290`).
