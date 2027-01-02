- [ ] 🎯 **Rule-4 cold pass queued: a borderline result on the review bar
      counts as owed (`460/090`).** One paragraph added to `REVIEW.md` §
      *Whether work earns a review at all*, after *The principal's order
      outranks the test*. The authoring session (3649656e, `atelier-8f`,
      Opus 5.5, principal-opened by `/atelier:work run`) wrote it inline and
      queues this; it neither briefs nor takes it. Owed reviews run in the
      next drain.
      **Names the open pass on the same subject:** `160/1880` (the bar and
      fix-before-use) is already briefed, so its delta is pinned and this
      change opens its own pointer rather than widening it (`REVIEW.md` §
      *One open pass per subject*). A drain may run the two together.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine, per `method/REVIEW.md` rule 4: a change to when
      a pass is owed.
      *Delta, scoped to paths:* `docs/method/REVIEW.md` and `CHANGELOG.md`,
      the commit that closes `460/090`, on `main`.
      *Intent record:*
      [`../460-the-bar-before-a-fable-review-is-ordered-mike-comm/090-a-borderline-result-on-the-bar-means-the-pass-runs.md`](../460-the-bar-before-a-fable-review-is-ordered-mike-comm/090-a-borderline-result-on-the-bar-means-the-pass-runs.md).
      *Questions for the pass:* does "a third answer that may or may not
      hold" read as wide enough to make every pass owed, so the never list
      and the both-ways test stop deciding anything; does the paragraph keep
      to the principal's words, or reach past them (the "or joins the
      subject's open pass" clause is the house's existing rule, not his).
      **Brief written 2026-12-06 UTC:**
      [`../../reviews/2026-12-06-0349-borderline-bar-result-owed-cold.md`](../../reviews/2026-12-06-0349-borderline-bar-result-owed-cold.md),
      covering `7f144324` (the paragraph and its changelog entry) read
      against the whole section and every text that restates the bar,
      finding prefix `BO`. Its held-back sibling (2 questions, 7 facts, 3
      measured facts, 6 observations) is held user-local, outside the
      repo, every worktree and every scratchpad. Written by headless
      brief-writer `8d34a400` (Opus 5.5), started by a fleet health sweep
      (orchestrator `5ceec9c9`); neither wrote any part of the subject,
      and both are barred from running the pass. Queued, then run in the
      principal's drain of 2026-12-13 (below).
      *Claimed 2026-12-13T03:38Z* for the cold pass, in the principal's drain of 2026-12-13 (his words,
      verbatim: *"If we have a working and safe path to use API and/or batch API, there are any
      reviews that are suitable without reducing the integrity or quality of reviews. You can do
      those reviews using Batch and API from now for at least 100 dollars of API credit"*), which
      is the approval this item waits for. Orchestrator: headless session
      01cdca7e-667f-49ab-892a-780e62909790 (Opus 5.5, a rule-4 off-tier orchestrator; it holds the
      context partition, forms no finding and writes no severity), started by drain session
      0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5), which wrote no brief and no delta. Neither
      is on the brief's barred list. Reviewer: one Fable subagent, the newest version (exact model
      id in the verdict, as it reports it). Held sibling: already outside the tree, as the brief
      says; released after act 1 is committed.
      **PASS RAN.** Folded 2026-12-13T03:50Z. Fable reviewer (`claude-fable-5-2`, as it reports), orchestrated
      by headless session 01cdca7e, started by drain session 0c4e71bc; act 1 committed
      (`0de09327`) before the sibling opened. Lane: API credit; the pass used in-repo reads and
      offline tests and scanners only. No tool call refused.
      🎯 **Owed: the principal's rulings on `BO1`–`BO9`** (rule 3: self-authored doctrine, so every
      finding is his; nothing applied). **Verdict: PASS-WITH-FINDINGS, 0 MAJOR, 4 MODERATE,
      4 minor, 1 note.** No MAJOR stands: the paragraph does make a borderline check run the pass,
      as he said. The findings, as the reviewer put them: `BO1` (MODERATE) the one allowed "no",
      a third answer naming what catches the failure, contradicts "No answer to the third, no
      pass" in the same section; `BO2` (MODERATE) "Only a clear fail" leaves out the never list,
      a narrowing loud both ways and a re-check not owed, and two fleet skill files define a
      clear fail more widely than the source; `BO3` (MODERATE, risk) "cannot settle" has no test,
      no required record line and an open scope, so a borderline call costs nothing; `BO4`
      (MODERATE) `skills/review/brief.md`, `CONCURRENCY.md` and `ECONOMICS.md` restate the bar
      without the rule; `BO5` nothing notices the paragraph being reverted; `BO6` the date of his
      words is his local date, unlabelled (2026-11-29 UTC); `BO7` his words and the session's
      readings are not separated, and his 2026-12-05 answer on the join is unrecorded; `BO8`
      "sent back as not owed" is defined only in skills; `BO9` (note, inherited from `160/1880`'s
      text) "the subject's open pass" carries two meanings. Routing: one grouped ask to him,
      `BO1` first (it decides which way the bar leans), then `BO2`/`BO3`; fixes, once ruled, go to
      a build session that is not an author (3649656e and what it started); `BO9` rides with
      `160/1880`.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): BO2 BO4 BO5 BO6 BO7 BO8 —
        `REVIEW.md`'s borderline paragraph lists every ground the section already gives for a
        clear fail (BO2), says what *sent back* is and points at the skill (BO8), labels the
        date of his words as NZDT and gives the UTC one (BO6), and separates his words, his
        2026-12-05 answer and the repo's reading (BO7). `CONCURRENCY.md` and `ECONOMICS.md`
        carry the rule where they restate the bar (BO4); a test fails if the source loses it
        (BO5). No re-check owed: the pass returned no MAJOR (`320/1290`).
      - Not landed: BO4's third copy, `skills/review/brief.md` § on whether work earns a
        review, because that file was in use by a running drain.
