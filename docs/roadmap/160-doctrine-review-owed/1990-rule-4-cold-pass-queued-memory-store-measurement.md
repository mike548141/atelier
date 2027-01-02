- [ ] ⏳ **Rule-4 cold pass queued: the memory-store measurement and its
      recommendation (`470/010`).** The principal will rule on how every repo
      uses Claude's memory store from this record, and the triage it proposes
      is a bulk deletion from a record store. The authoring session (queue
      run 73f853c9, `atelier-19`, Opus 5.5 orchestrating an Opus 5.5 worker,
      principal-opened, 2026-11-30 UTC) queues this and does not take it.
      Owed reviews run in the next drain.
      *Gates a ruling:* asked at the close, the principal chose to decide
      `470/010` only after this pass (2026-11-30, *"Wait for the review"*),
      so its verdict unblocks his decision; rank it with that in view.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* analysis cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:*
      `docs/method/census/2026-11-30-1136-memory-store-use-and-drift.md` (the
      commit that lands `470/010` steps 1–4, on `main`, 2026-11-30).
      *Intent record:*
      [`../470-claude-memory-files-ineffective-mike-commissioned/010-analyse-the-memory-store-and-decide-what-meets-the-need.md`](../470-claude-memory-files-ineffective-mike-commissioned/010-analyse-the-memory-store-and-decide-what-meets-the-need.md).
      *The bar, answered.* What rests on it: the principal's ruling for every
      repo, and a cleanup of about 950 memories. Worst failure: a wrong class
      deletes the only copy of his words or a needed fact, or an overstated
      failure gets the store turned off and loses its designed use. Why use
      would not surface it: a deleted memory leaves no trace; the loss shows
      weeks later as a repeated correction nobody links to the cleanup.
      *Questions for the pass:* do the counts follow from the stated method
      (re-run the scripts in the principal's working folder named in the
      record); is a 30% seven-word-run overlap a sound duplicate test, and is
      13-of-13 on a hand sample enough to trust it at scale; is the 41-memory
      hand sample large enough for the class shares it carries; does option
      F follow from the evidence, or does C (gates) deserve more weight; is
      the record free of anything that should have stayed private.
      *Evidence location:* the per-memory tables and scripts are outside the
      repo, in the principal's working folder, so this pass needs the laptop
      (it cannot run on a sandboxed lane).
      **Brief written 2026-12-06 UTC:**
      [`../../reviews/2026-12-06-0221-memory-store-measurement-cold.md`](../../reviews/2026-12-06-0221-memory-store-measurement-cold.md),
      pinned at `423a82fc`, finding prefix `MS`, one brief over the record
      (`f480ddd7`) and its evidence outside the repo. Its held-back sibling
      (6 questions, 7 facts) is held user-local, outside the repo, every
      worktree and every scratchpad. Written by headless brief-writer
      `1c3fed28` (Opus 5.5), started by a fleet health sweep (orchestrator
      `5ceec9c9`); neither wrote any part of the subject, and both are
      barred from running the pass. No pass run: queued, waiting on the
      principal's approval of the review tier.
  - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
    - Covers: the memory-store measurement
    - Commitment: his ruling for every repo, and a clean-up of about 950 memories
    - Worst failure: the only copy of his words is deleted on a wrong class
    - Why the floor misses it: a deleted memory leaves no trace
