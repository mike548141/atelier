- [ ] ⏳ **Rule-4 cold pass queued: `ccgrab`, which reads a public
      recorded webinar, and the file guard it now shares (`210/140`).** Authored
      2026-12-14 by queue run 4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which
      queues this and neither briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccgrab`, `instruments/ccfiles.js`,
      `instruments/ccgrab.test.js`, and the lines of `instruments/ccarchive`
      that moved into `ccfiles.js`: the commit that builds
      `210/140`, up to and including the commit that lands this pointer.
      *Intent record:* [`140-ccgrab-web-media-capture-instrument.md`](../210-instruments-open-features/140-ccgrab-web-media-capture-instrument.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1522-ccgrab-and-the-shared-file-guard-cold.md`](../../reviews/2026-12-20-1522-ccgrab-and-the-shared-file-guard-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `1ce1efe5`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `f019f76d`, with `ccmail`'s moved lines and the ADR 0006 addendum in
        scope beside the paths named (the pointer commit `7b1aedc7` is board only). Queued,
        waiting on the principal's approval of the review tier; the held sibling is outside the
        tree.
      - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: ccgrab and the shared private-file guard
        - Commitment: a tool that fetches untrusted pages, and the guard on every private
          file written
        - Worst failure: a private file is written where others read it, or a page steers a
          write
        - Why the floor misses it: it reads untrusted input and prints a normal success line
