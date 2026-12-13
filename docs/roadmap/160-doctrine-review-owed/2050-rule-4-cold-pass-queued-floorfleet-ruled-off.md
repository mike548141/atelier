- [~] **Rule-4 cold pass queued: a declared, dated `ci-off` lets the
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
      barred from running the pass. No pass run: queued, waiting on the
      principal's approval of the review tier.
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
