- [ ] ⏳ **Rule-4 cold pass queued: `ccarchive` encrypts the archive at rest, and the
      in-process reader every other tool opens it with (`210/020`).** Authored
      2026-12-14 by queue run 4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which
      queues this and neither briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code and design cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccage.js`, `instruments/ccage.test.js`,
      `instruments/fixtures/age/`, `.leakscanbinaries`, `instruments/ccarchive`,
      `instruments/ccarchive.encryption.test.js`, `instruments/ccarchive.encryption.design.md`
      § 15, `instruments/man/ccarchive.1`, `instruments/ccstore.js`,
      `instruments/ccstore.test.js`, `instruments/ccrepo`, `instruments/cctranscript`, the man
      pages of those two, `instruments/README.md`, `tools/test_one_module.py`, `CHANGELOG.md`:
      the commits that build `210/020`, up to and including the commit that lands this pointer.
      `instruments/ccclose`'s own lines are read under `160/2180`.
      *Siblings:* `160/1240` and `160/2200` hold earlier commits to `instruments/ccarchive`.
      *Intent record:* [`020-ccarchive-encryption-at-rest-build-not-started.md`](../210-instruments-open-features/020-ccarchive-encryption-at-rest-build-not-started.md).
