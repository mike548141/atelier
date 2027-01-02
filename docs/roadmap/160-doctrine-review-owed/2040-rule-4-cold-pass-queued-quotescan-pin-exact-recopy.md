- [ ] ⏳ **Rule-4 cold pass queued: `quotescan` passes a floor copy that is
      exact at its own pin (`320/1000`).** A narrowing of the guard on every
      child's always-confirm floor copy. The authoring session (queue run
      3649656e, `atelier-8f`, Opus 5.5 orchestrating an Opus 5.5 worker,
      principal-opened by `/atelier:work run`) queues this and neither
      briefs nor takes it. Owed reviews run in the next drain.
      **Names the open pass on the same subject:** `160/1570` (tools around
      the authority surface, `quotescan` among them) is briefed and claimed,
      so its delta is pinned and this opens its own pointer. A drain may
      run the two together.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass on a floor guard, per `method/REVIEW.md`
      rule 4.
      *Delta, scoped to paths:* `tools/quotescan.py`,
      `tools/test_quotescan.py`, `tools/pins.py` (two helpers factored out of
      `fill_placeholders`), `tools/README.md` and `CHANGELOG.md`, the commit
      that closes `320/1000`, on `main`.
      *Intent record:*
      [`../320-child-filed-findings-via-pointing-up/1000-hand-up-quotescan-reports-every-verbatim-floor-re-copy-at-a-pin-bump.md`](../320-child-filed-findings-via-pointing-up/1000-hand-up-quotescan-reports-every-verbatim-floor-re-copy-at-a-pin-bump.md).
      *Questions for the pass:* can an edit hide inside a placeholder's
      value or in `check_copy`'s normalisation and still read exact; is a
      first-match `PIN_RE` read the right pin in a file that names two; is
      the `except Exception` fail-closed wide enough without hiding a
      programming error as a report; does the factoring change anything
      `pins` callers relied on.
      *Test evidence at authoring:* `test_quotescan` 40, `test_pins` 43,
      `test_allowmarker` 98, `test_report` 112, `test_templates` 58,
      `test_floor` 294, both selftests; the worker mutation-tested each
      guard (forcing the narrowing on reds 14, off reds 3).
      **Brief written 2026-12-06 UTC:**
      [`../../reviews/2026-12-06-0404-quotescan-pin-exact-recopy-cold.md`](../../reviews/2026-12-06-0404-quotescan-pin-exact-recopy-cold.md),
      covering `9e5d513f` (the narrowing, its tests, the `pins` factoring
      and the docs) read against the `pins` and `stampscan` functions it
      relies on, finding prefix `QR`. Its held-back sibling (4 questions,
      6 facts, 6 observations) is held user-local, outside the repo, every
      worktree and every scratchpad. Written by headless brief-writer
      `cb2fea4d` (Opus 5.5), started by a fleet health sweep (orchestrator
      `5ceec9c9`); neither wrote any part of the subject, and both are
      barred from running the pass. No pass run: queued, waiting on the
      principal's approval of the review tier.
  - **Review bar:** borderline · 2027-01-02 · by c569bb71 · at 27d5a61d
    - Covers: quotescan passes an exact rules re-copy
    - Commitment: an edit to an agent's grant asks for his words
    - Worst failure: a changed grant passes as a plain re-copy
    - Why the floor misses it: it narrows a check, and a missed case prints nothing
    - Unclear, so it runs: whether the exact-text comparison leaves any case to miss
