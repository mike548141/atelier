- [ ] ⏳ **Rule-4 cold pass queued: `ccgrab`, which reads a public
      recorded webinar, and the file guard it now shares (`210/140`).**** Authored
      2026-12-14 by queue run 4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which
      queues this and neither briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccgrab`, `instruments/ccfiles.js`,
      `instruments/ccgrab.test.js`, and the lines of `instruments/ccarchive`
      that moved into `ccfiles.js`: the commit that builds
      `210/140`, up to and including the commit that lands this pointer.
      *Intent record:* [`140-ccgrab-web-media-capture-instrument.md`](../210-instruments-open-features/140-ccgrab-web-media-capture-instrument.md).
