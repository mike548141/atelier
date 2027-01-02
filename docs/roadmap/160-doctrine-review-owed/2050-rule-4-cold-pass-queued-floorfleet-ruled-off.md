- [ ] 🎯 **Rule-4 cold pass queued: a declared, dated `ci-off` lets the
      conformance job show a child ruled off rather than red (`320/1010`).**
      A new lowering: a child's declaration makes `tools/floorfleet.py`
      read a not-running CI as non-red until a review date. The authoring
      session (queue run 3649656e, `atelier-8f`, Opus 5.5 orchestrating an
      Opus 5.5 worker, principal-opened by `/atelier:work run`) queues this
      and neither briefs nor takes it. Owed reviews run in the next drain.
      No open pass on `floorfleet` exists to widen.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code and doctrine cold pass, per `method/REVIEW.md`
      rule 4: a new lowering form in `GUARDS.md`'s table.
      *Delta, scoped to paths:* `tools/floorfleet.py`,
      `tools/test_floorfleet.py`, `tools/floor.py` (docstring only),
      `tools/README.md`, `docs/method/GUARDS.md`,
      `docs/build/templates/CONTRIBUTING.md` and `CHANGELOG.md`, the commit
      that closes `320/1010`, on `main`.
      *Intent record:*
      [`../320-child-filed-findings-via-pointing-up/1010-hand-up-conformance-job-cannot-record-a-ruled-actions-off.md`](../320-child-filed-findings-via-pointing-up/1010-hand-up-conformance-job-cannot-record-a-ruled-actions-off.md).
      *Questions for the pass:* is `absent` rightly in the coverable class
      (a child with no floor workflow at all, by ruling); can a declaration
      be read from a plane a child does not control, or a stale one; does
      "no cap on how far ahead `review-by` may be" leave a lowering that is
      dated in name only; should a ruling's `why` be checked for a quotation
      or citation, not only presence; does the template text invite a child
      to declare one without the principal's ruling.
      *Test evidence at authoring:* `test_floorfleet` 158 (25 new, both
      directions), `test_floor` 294, `test_allowmarker` 98, `test_report`
      112, `test_templates` 58, selftest.
      **Brief written 2026-12-06 UTC:**
      [`../../reviews/2026-12-06-0424-floorfleet-ci-off-ruled-off-cold.md`](../../reviews/2026-12-06-0424-floorfleet-ci-off-ruled-off-cold.md),
      covering `7e7b2ef6` (the `ci-off` reader, the row's `ruled_off` and
      `holds`, the board and `--json` output, its tests and the docs,
      template and `GUARDS.md` row) read against the row model and planes
      it extends, finding prefix `CO`. Its held-back sibling (5 questions,
      7 facts, 8 observations) is held user-local, outside the repo, every
      worktree and every scratchpad. Written by headless brief-writer
      `18565124` (Opus 5.5), started by a fleet health sweep (orchestrator
      `5ceec9c9`); neither wrote any part of the subject, and both are
      barred from running the pass. Queued, then run in the principal's
      drain of 2026-12-13 (below).
      *Claimed 2026-12-13T03:52Z* for the cold pass, in the principal's drain of 2026-12-13 (his words,
      verbatim: *"If we have a working and safe path to use API and/or batch API, there are any
      reviews that are suitable without reducing the integrity or quality of reviews. You can do
      those reviews using Batch and API from now for at least 100 dollars of API credit"*), which
      is the approval this item waits for. Orchestrator: headless session
      2c149794-e873-407f-a558-5a3934a5e1da (Opus 5.5, a rule-4 off-tier orchestrator; it holds the
      context partition, forms no finding and writes no severity), started by drain session
      0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5), which wrote no brief and no delta. Neither
      is on the brief's barred list. Reviewer: one Fable subagent, the newest version (exact model
      id in the verdict, as it reports it). Held sibling: already outside the tree, as the brief
      says; released after act 1 is committed.
      **PASS RAN.** Folded 2026-12-13T04:17Z. Fable reviewer (`claude-fable-5-2`, as it reports), orchestrated
      by headless session 2c149794, started by drain session 0c4e71bc; act 1 committed
      (`aaed4e1c`) before the sibling opened. Lane: API credit; the pass used in-repo reads,
      offline tests and synthetic fixtures, plus one optional read-only local estate run quoted by
      row class only. No tool call refused.
      🎯 **Owed: the principal's rulings on `CO1`–`CO12`** (rule 3: a gate's exemption is doctrine
      by function, so every finding is his; nothing applied). **Verdict: PASS-WITH-FINDINGS,
      0 MAJOR, 2 MODERATE, 5 minor, 5 notes.** No MAJOR stands: no accidental CI-off reads
      non-red without a valid declaration, and a real Actions-off ruling reads ruled-off with
      the documented `covers`. The findings, as the reviewer put them: `CO1` (MODERATE) nothing
      ties a declaration to an actual ruling of his, and the board states "by the principal's
      dated ruling" on the child's word; `CO2` (MODERATE) `review-by` has no ceiling
      (`9999-12-31` exits 0) and `ruled` no floor, so "dated" does not bound the lowering; `CO3`
      a failed runs or `floor.yml` read classifies as the coverable `no-runs`/`absent` (the
      2026-07-29 ruling "accept both legs" was applied to discovery only); `CO4` an invalid or
      expired declaration on a passing row prints a 🔴 line with exit 0; `CO5` the template's
      one example leaves a no-workflow child red; `CO6` `ruled` is judged on the UTC date,
      undocumented; `CO7` the local plane counts a declaration from the working tree, even
      untracked; `CO8`–`CO11` (notes) quoting the ruling into public places, U+2028/U+2029 and
      unbounded `why` length, the fleet sweep has no word for ruled-off, no feedback on a
      malformed declaration; `CO12` (note, formed at reconcile) this pointer carried the
      author's questions, against rule 4's refs-only pointer. Routing: one grouped ask to him,
      `CO1` and `CO2` first (they decide whether a child-written declaration is an acceptable
      carrier at all); fixes, once ruled, go to a build session that is not an author
      (3649656e and what it started).
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): CO1 — the wording half: the
        board says DECLARED RULED OFF, that each repo's own file says so and that it is not
        checked, and quotes the `why` as what the child cites. Checking a declaration
        against a list the principal holds is left as his choice. No re-check owed: the pass
        returned no MAJOR (`320/1290`).
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): CO3 — a run listing or a
        `floor.yml` that could not be read is `unknown`, which no declaration covers, where
        it read `no-runs` or `absent`. Both were red before and are red now; only a row
        already holding a declaration for that state changes, and at the 2026-12-06 review
        no child held one. No re-check owed: the pass returned no MAJOR (`320/1290`).
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): CO4 CO6 CO7 CO8 CO9 CO10
        CO11 — a dead declaration on a passing row is marked 🟡, since nothing there is red,
        and the parent's ignored one likewise; the docs give the UTC date rule, what the
        local plane reads, that a public repo or log cites a ruling and does not quote it,
        and the command that checks a declaration as it is written; U+2028 and U+2029 are
        dropped from a child's config and a long `why` is cut with its length; the fleet
        sweep counts a ruled-off repo apart. No re-check owed: the pass returned no MAJOR
        (`320/1290`).
      - Held 2026-12-27 under 420/060 (approved 2026-12-15): CO5, and the template halves of
        CO6 and CO8 — the text is in the adopter's CONTRIBUTING template, which children
        copy, so it waits for the pin-bump batch.
      - No change 2026-12-27 under 420/060 (approved 2026-12-15): CO12 — the pass has run
        and its brief-writer kept the questions from the reviewer, so the line in this
        pointer stays as the record of what was queued; the rule it missed (`REVIEW.md` rule
        4) already says refs only.
      - **Re-check briefed 2027-01-02 UTC, NOT run:** it joins the full re-run on `160/2270`, one
        pass and one verdict
        ([`2027-01-02-0454-full-rerun-ci-off-and-floorfleet-cold.md`](../../reviews/2027-01-02-0454-full-rerun-ci-off-and-floorfleet-cold.md),
        § *The repairs to confirm*). It covers `CO1`, `CO3`, `CO4` and `CO6` to `CO11`, and says
        whether `CO2`, `CO5` and the held template halves still stand. Waiting on the principal's
        approval of the review tier. This item records no decision on `CO2`, so it stays his.
