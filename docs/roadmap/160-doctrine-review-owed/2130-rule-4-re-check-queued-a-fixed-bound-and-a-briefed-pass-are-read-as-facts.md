- [ ] 🎯 **Rule-4 cold re-check queued: `pointerscan` asks for a recognised fixed bound
      (`MB1`), and finds a briefed pass by its file (`BV1`, `RB1`).** Authored 2026-12-14 by
      queue run 4817868d (Opus 5.5 orchestrating a Sonnet 5.5 worker), which queues this and
      neither briefs nor takes it. Owed reviews run in the next drain.
      *Scope:* one pass, scoped to the two fixes (`method/REVIEW.md` § *When a finding is
      fixed before use, and when fixes earn a re-check*).
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/pointerscan.py`, `tools/reviewscan.py`,
      `tools/test_pointerscan.py`, `tools/README.md`, `docs/method/REVIEW.md` rule 4: the
      commits that fix `MB1` and `BV1`, up to and including the commit that lands this
      pointer. Widened 2026-12-14: also `docs/method/REVIEW.md`'s *One list, assembled*
      paragraph, in the commit that closes `200/060`; the script it names is `160/2190`.
      *Intent records:* [`1930-rule-4-cold-pass-queued-pointer-bound-names-no-symbolic-ref.md`](1930-rule-4-cold-pass-queued-pointer-bound-names-no-symbolic-ref.md) and [`2080-rule-4-second-full-cold-pass-queued-the-review-bar.md`](2080-rule-4-second-full-cold-pass-queued-the-review-bar.md).
      - [x] **Review:** brief [`2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md`](../../reviews/2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md) — PASS RAN 2026-12-27, folded.
        Briefed 2026-12-20 by a headless brief-writer (transcript `4b11d85a`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        One pass for the re-check `160/1930` and `160/2080` owe. Queued, waiting on the
        principal's approval of the review tier; the held sibling is outside the tree.
      - [x] **Claimed 2026-12-27T21:05Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session cf92519a, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (the brief-writer `4b11d85a`, its starter `5ec7b52c`, queue run `4817868d`
        with every worker it started). Per the brief, the orchestrator read the `200/060` item's
        claim for session ids only: its claim names worktree `atelier-qr-4817-checklist`, queue
        run `4817868d`'s, already barred; no other session is named there. Reviewer: one fresh
        Fable subagent (the newest version; its exact model id goes in the verdict as it reports
        it). The held sibling is outside the repo (never committed) and is released only after
        act 1 is committed.
        Claim spent at the fold.
      🎯 **PASS RAN 2026-12-27 (Fable reviewer, `claude-fable-5-2`; headless orchestrator cf92519a,
      Opus 5.5, off-tier, formed no finding): Not ready to use, 9 findings: 1 MAJOR, 6 MINOR,
      2 LOW (`FQ1`–`FQ9`; none formed at reconcile, tally unchanged).** Act 1 `afed45eb`; sibling
      and the reviewer's log folded into the verdict. The `BV1` half is sound with findings; the
      `MB1` half carries the MAJOR.
      *Standing MAJOR:* `FQ1` (issue, silent kind): a delta that only starts ("every commit on
      `main` after commit `<sha>`") still reads as bounded in ordinary spellings, so the bound
      leg's silence is not evidence of a fixed bound, though rule 4 and the README now say it is;
      one instance in the board's history (`160/1130`), none among the 29 queued at HEAD.
      *Mike's to rule (rule 3, doctrine by function; all 9, nothing applied):* MAJOR `FQ1`
      (counsel: a start demands an explicit end, events only with their object and only verbs
      the board has used, the dated form refused after a start word, a start-only twin test for
      every form, and until then one sentence in rule 4 and the README saying silence is not
      proof; or the plainer turn: recognise only the forms the doctrine teaches and warn on the
      rest); MINOR `FQ2` (a hex token that is no commit counts as the bound), `FQ3` (a delta
      under a label the cutter cannot read is not read, silently: `160/2260` and `160/2270` live),
      `FQ4` (text after the delta clause can supply the bound), `FQ5` (the changelog's 917, 113,
      131 and 15 do not re-derive; the census measures only the flagged side), `FQ6` ("briefed by
      the fact" finds only a linked brief; the join is loose), `FQ7` (12 of 22 mutations leave
      the suite green, repeating `MB7` and `BV16`); LOW `FQ8` (specimens edited but still called
      recorded; one citation to the wrong rule), `FQ9` (security: two new quadratic patterns, a
      symlink followed out of the repo, an unbounded read; recurs `BV14`).
      *The count, for his eye:* over the pointer the MAJORs fall from two (`MB1`, `BV1`) to one;
      on the bound leg alone it is one, then one, the same failure narrower, which
      `REVIEW.md` § *When a finding is fixed before use* says is where to stop and ask. The
      verdict also discloses that `FQ1` is not independent of the brief (its body named that
      failure as the fix's worst).
      *Routing:* the chain does not stop: a re-check scoped to `FQ1`'s fix is owed once he rules
      and a build session that wrote none of this pass or the delta lands it. The principal's
      ask is owed: one plain briefing over the 9, `FQ1` first (with the count question: another
      list-shaped fix, or the structural turn), with the verdict's counsel as the
      recommendation; the pass does not wait on it.
