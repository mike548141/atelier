- [ ] 🛑 **ccarchive: encryption at rest. Built 2026-12-14 and off; do not turn it on until the two serious faults on `160/2240` are fixed and re-checked**
  The **design pass is done** (2026-07-26, `d913698`/`7701a62`) →
  [`instruments/ccarchive.encryption.design.md`](../../../instruments/ccarchive.encryption.design.md),
  completed detail in [`../990-done-before-the-split/README.md`](../990-done-before-the-split/README.md). Direction, shape,
  key management, granularity, migration and DONE conditions are all settled
  there. Two roadmap premises were **corrected by measurement**: the zero-dep
  tension doesn't exist for the Node instruments (`node:crypto` has AEAD +
  X25519; the `openssl` fallback has no AEAD modes at all), and the overhead is
  the *process boundary*, not key access — so encrypted-by-default is
  comfortably realistic.
  - ✅ Answered (estate-health dedupe, 2026-11-14): Mike's answer is recorded at
    `docs/roadmap/210-instruments-open-features/030-the-one-decision-and-it-gates-the-build-where.md:20`
    💬 (his answer to a question): *"Write with 'age', read in-house
    (Recommended)"*.
  - [ ] ⏳ **Sequenced 2026-10-05: build after the `⏳ 160/670` review of the
        hardening.** Put to Mike as options, and he answered *"After the
        independent review (Recommended)"*. The crypto source is C′
        (`210/030`). His charter, `210/240`, gives the reason it comes next:
        anything can end up in a transcript. Note for the builder: the
        design predates the hardening, so `_versions/`, `_anomalies/`,
        `_untrusted/`, the intent journal and atomic rename are new surfaces
        it must cover.

  **Built 2026-12-14**, off until it is set up. What was built, the build's own choices, each
  departure from the design, how the hardening's surfaces are kept, and the measurements are in
  `instruments/ccarchive.encryption.design.md` § 15; the reference is `man ccarchive`, ENCRYPTION.
  Tests: `instruments/ccage.test.js`, `instruments/ccarchive.encryption.test.js`. Left:
  - 🛑 **Do not run these steps yet** (noted 2026-12-27 UTC, queue run 79165f65). The cold review
    of this build ran on 2026-12-27 (`160/2240`): *Not ready to use*, two serious faults.
    `EAR1`: one run of an older `ccarchive` writes the archive back in plain text, silently.
    `EAR2`: an ordinary run can remove a good plain copy that sits beside a damaged encrypted
    one. Either can expose or lose the history. The set-up, the drill and the conversion below
    wait until both are fixed and re-checked. Leaving the tool switched off, as it is, is sound.
    The mark on the state line follows: nothing here waits on the principal now; the one choice
    left, `EAR5`, is question 14 of `420/080`.
  - [ ] **The live set-up, the operator's own step:** run `ccarchive --encrypt-setup --break-glass
        <file>`, move the spare key somewhere safe, then `ccarchive` and `ccarchive --verify --deep`.
  - [ ] **The restore drill** on the real archive with the spare key alone, and only then
        `ccarchive --encrypt-archive` for what is already there.
  - [ ] **Doctrine placement** (the design's § 13) is undecided: an ADR, a `SECRETS.md` clause or a
        `STORAGE.md` storage class. No doctrine line was written.
  - ⏳ Its cold pass is `160/2240`. The three answers the review bar asks for:
    Commitment: files written once encrypted open only with these keys and this format, so a mistake here is kept for as long as the archive is.
    Worst failure: the conversion removes a plain copy whose encrypted one cannot be opened later, and the only record of those sessions is gone for good.
    Why the floor misses it: the tests run on made-up stores on one disk with keys present; a lost key, a synced folder that evicts files, a second machine on the older version and a power cut between rename and index are not in them, and normal use would show none of it until a restore.
