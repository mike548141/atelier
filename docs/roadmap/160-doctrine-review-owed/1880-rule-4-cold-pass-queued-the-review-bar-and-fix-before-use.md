- [ ] **Rule-4 cold pass queued: the bar before a pass is queued, and when a finding is
      fixed before use and when fixes earn a re-check (`460/020`).** The authoring session
      (4ccec293, `atelier-56`, Opus 5.5, principal-opened by `/atelier:work run` with
      `460/020` as its brief) wrote the change inline and queues this; it neither briefs
      nor takes it.
      *Tier:* Fable, the principal-named review tier, checked at selection; it runs only on
      his approval (the general Fable hold). He ordered a pass of its own for this change
      (his brief to the authoring session, 2026-11-26: *"Doctrine, so its own Fable review
      is queued for my approval, not run."*), so it is not folded into `160/1830`, the
      open, unbriefed pass on the same four files; a drain may run the two together.
      *Pass type:* doctrine, per `method/REVIEW.md` rule 4: a change to rule 4 itself and to
      when a pass is owed.
      *Delta, scoped to paths:* `docs/method/REVIEW.md`, `docs/method/ECONOMICS.md`,
      `docs/method/CONCURRENCY.md`, `docs/method/session-open/dispatch-brief.md`,
      `skills/review/brief.md`, `CHANGELOG.md`: every commit on `main` after `b459dd7e` up to
      and including the commit that closes `460/060` (folding in `460/050`, his widened
      list of risks fixed before use, and `460/060`, his default that every owed review
      waits for the next drain; one open pass per subject). Widened 2026-11-27 by
      `460/030` step 1, which its item folds here: `tools/pointerscan.py`,
      `tools/test_pointerscan.py`, `tools/README.md` and the same `REVIEW.md` and
      `CHANGELOG.md`, every commit after `3693786f` up to and including the commit that
      lands `460/030` step 1. Intent record for that part:
      [`../460-the-bar-before-a-fable-review-is-ordered-mike-comm/030-gate-pointers-that-lack-the-grounds.md`](../460-the-bar-before-a-fable-review-is-ordered-mike-comm/030-gate-pointers-that-lack-the-grounds.md).
      Widened 2026-11-27 by folding `160/1830` here (board `460/040`, one open pass per
      subject; his pick *"Drop 8, merge 6 (Recommended)"*), so the two now run as one
      pass: `docs/method/CONCURRENCY.md`, `docs/method/REVIEW.md`,
      `docs/method/session-open/dispatch-brief.md`, `skills/review/brief.md`: also commit
      `f239dc3b`, the commit that lands `160/1830`'s pointer, on `main`. Intent record for
      that part:
      [`../320-child-filed-findings-via-pointing-up/910-hand-up-dispatch-skeleton-test-bound-vs-brief-writer-re-run-lines.md`](../320-child-filed-findings-via-pointing-up/910-hand-up-dispatch-skeleton-test-bound-vs-brief-writer-re-run-lines.md).
      The folded item's own notes stay in `160/1830`.
      Widened 2026-11-27 by `460/070` (a narrowing judged both ways it can be wrong) and
      `460/080` (a re-check keyed off a finding's class), whose items fold here:
      `docs/method/REVIEW.md`, `skills/review/brief.md`, `CHANGELOG.md`: also the commit that
      closes `460/070` and `460/080`, on `main`. Intent records for that part:
      [`../460-the-bar-before-a-fable-review-is-ordered-mike-comm/070-narrows-a-grant-vs-a-tightening-that-reds.md`](../460-the-bar-before-a-fable-review-is-ordered-mike-comm/070-narrows-a-grant-vs-a-tightening-that-reds.md),
      [`../460-the-bar-before-a-fable-review-is-ordered-mike-comm/080-a-re-check-keys-off-the-issue-and-risk-definition.md`](../460-the-bar-before-a-fable-review-is-ordered-mike-comm/080-a-re-check-keys-off-the-issue-and-risk-definition.md).
      *Intent record:*
      [`../460-the-bar-before-a-fable-review-is-ordered-mike-comm/020-write-the-bar-into-the-review-rules.md`](../460-the-bar-before-a-fable-review-is-ordered-mike-comm/020-write-the-bar-into-the-review-rules.md).
      💬 **When it runs, his pick 2026-11-26 ~22:00 UTC (session 4ccec293, `atelier-56`,
      AskUserQuestion; an answer, not a ruling):** *"Monday's drain (Recommended)"* (option
      text: *"Runs in the weekly drain that starts Mon 30 Nov, using budget that would
      otherwise lapse."*). So it runs in the drain that starts 2026-11-29 23:00 UTC, by a
      session that wrote none of it; it gates nothing. Barred from briefing or running it:
      4ccec293.
      *Claimed 2026-12-13T04:20Z* for the cold pass, in the principal's drain of 2026-12-13 (his words,
      verbatim: *"If we have a working and safe path to use API and/or batch API, there are any
      reviews that are suitable without reducing the integrity or quality of reviews. You can do
      those reviews using Batch and API from now for at least 100 dollars of API credit"*), which
      is the approval this item waits for. Orchestrator: headless session
      818aadf7-c444-4aed-bb21-e6dbc1b93c07 (Opus 5.5, a rule-4 off-tier orchestrator; it holds the
      context partition, forms no finding and writes no severity), started by drain session
      0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5), which wrote no brief and no delta. Neither
      is on the brief's barred list. Reviewer: one Fable subagent, the newest version (exact model
      id in the verdict, as it reports it). Held sibling: already outside the tree, never
      committed; released after act 1 is committed.
      - [x] **Review:** brief [`2026-11-29-1933-review-bar-and-fix-before-use-cold.md`](../../reviews/2026-11-29-1933-review-bar-and-fix-before-use-cold.md) — PASS RAN 2026-12-13, folded.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain. Covers the folded `160/1830`
        scope (commit `f239dc3b`) as well. Its full-suite re-run line is the orchestrator's to run.
      🎯 **PASS RAN 2026-12-13 (Fable reviewer, model id in the verdict; headless orchestrator
      818aadf7-c444-4aed-bb21-e6dbc1b93c07, Opus 5.5, off-tier, formed no finding): PASS-WITH-FINDINGS,
      20 findings: 1 MAJOR, 9 MODERATE, 8 minor, 2 notes (`RB1`–`RB20`; 11 issues, 7 risks, 2
      notes).** Act 1 `afae418d`; sibling and the reviewer's log folded into the verdict.
      *Standing MAJOR:* `RB1`: `pointerscan`'s bar gate cannot tell a briefed pass from an
      unbriefed one (it looks for "brief written"; the board's stamp reads "BRIEF ONLY …
      Briefed"), wrong on 21 of 21 open pointers at the reviewer's HEAD; `460/030`'s move of the
      gate to blocking waits on its fix and a re-check.
      *Mike's to rule (rule 3, self-authored doctrine; all 20, nothing applied):* `RB1`;
      MODERATE `RB2` (the gate as wired stops nothing; CI compares against `HEAD`), `RB3` (a
      `review: not warranted` line greens a queued pass), `RB4` (the bar's third question fits
      any code), `RB5` ("fixed before next use" vs rule 3 for work in use), `RB6` (bar vs
      re-check on a fix that changes a guard), `RB7` (a security hole found by reading can fall
      to a plain risk), `RB8` ("grows with use" read loosely reopens the review-fix loop),
      `RB9` (the issue/risk classes reach no skill; four mirror sites unswept), `RB10` (the
      next-drain default beside an unreconciled inline path); minor `RB11`–`RB16`, `RB19`
      (a 2026-11-26 quote split and reordered), `RB20` (does a pick count as "his order");
      notes `RB17` (8 surviving gate mutants), `RB18`. The verdict's follow-up checklist is
      the list to rule from.
      *Routing:* fixes go to a build session that wrote none of this pass; `RB1`'s fix earns a
      re-check (an issue fixed, on the section's own terms) before the gate blocks. The
      principal's ask is owed: one plain briefing over the 20, MAJOR first, with the verdict's
      counsel as the recommendation; the pass does not wait on it.
      ⏸️ **Rulings wait for a second, full pass: `160/2080` (2026-12-13).** This pass's act 2 was
      shortened by an instruction about budget, and the principal ordered the whole pass done again,
      verbatim: *"do this, I dont like anything that hurts the integrity and trust in the review
      work"*. Nothing here is withdrawn: the findings stand, the second pass reads them last and
      confirms, changes or refutes each, and the principal rules once from its merged list. So no
      ask is put on these twenty until `160/2080` reports, and no fix is built from them before then.
