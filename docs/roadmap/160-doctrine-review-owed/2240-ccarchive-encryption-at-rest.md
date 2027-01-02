- [~] 🎯 (claimed 2027-01-02-1758, session 94708ddd, wt: atelier-qr-9470-later) **Rule-4 cold pass queued: `ccarchive` encrypts the archive at rest, and the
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
      - [x] **Review:** brief [`2026-12-20-1623-ccarchive-encryption-at-rest-cold.md`](../../reviews/2026-12-20-1623-ccarchive-encryption-at-rest-cold.md) — PASS RAN 2026-12-27, folded.
        Briefed 2026-12-20 by a headless brief-writer (Opus 5.5) started by a fleet health
        sweep (orchestrator session `5ec7b52c`); both are barred from the pass, as are queue run
        `4817868d` and its workers. Delta pinned to `3ceef0da`, `da7c3036`, `85eec443`,
        `95f56c86`, `d2c36bee`, `cc620409` and `6cea05bf` (the last, two test lines after the
        pointer, read as in scope). Queued, waiting on the principal's approval of the review tier.
      - [x] **Claimed 2026-12-27T16:11Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session f96556b5, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (the brief-writer `e558077c`, `5ec7b52c`, queue run `4817868d` and its
        workers). The `210/020` claim history (`bd7cf473`) names a worktree, not the worker's
        session id, so the worker stays barred by description. Reviewer: one fresh Fable
        subagent (the newest version; its exact model id goes in the verdict as it reports it).
        The held sibling is outside the repo (it was never committed) and is released only after
        act 1 is committed.
        Claim spent at the fold.
      🎯 **PASS RAN 2026-12-27 (Fable reviewer, `claude-fable-5-2`; headless orchestrator f96556b5,
      Opus 5.5, off-tier, formed no finding): Not ready to use, 17 findings: 2 MAJOR, 3 MODERATE,
      9 MINOR, 3 NIT (`EAR1`–`EAR17`; `EAR16` and `EAR17` formed at reconcile).** Not ready for
      encrypting a real archive; sound to leave in the tree switched off, as it is everywhere
      today. Act 1 `2cfcc7c9`; no act-1 finding changed or re-rated at reconcile; sibling and the
      reviewer's log folded into the verdict.
      *Standing MAJORs:* `EAR1`, one run of the pre-delta `ccarchive` against an encrypted archive
      writes the live store back in plaintext, silently, and the current tool then sets the
      encrypted copies aside in `_untrusted/` and keeps the plain ones (a schedule installed from
      an older checkout is enough); `EAR2`, an ordinary run removes a plain copy that sits beside a
      damaged encrypted file, exit 0 and no report line, because the sweep checks only that the
      named encrypted file exists, never its bytes.
      *Mike's to rule (rule 3; all 17, nothing applied):* MAJOR `EAR1` (counsel: a gate older
      writers cannot pass, a plain-words stop, the schedule check at set-up, the man page, a test
      with the previous release), `EAR2` (counsel: verify the named file before any removal,
      leave evicted files alone, say what was removed, the planted-pair test); MODERATE `EAR3`
      (the private note is keyed by the folder's resolved path alone, so a folder moved behind a
      link, then `--rekey --accept-unverified`, leads to a run that writes plaintext), `EAR4` (the
      reader-parity test compares a wall-clock duration and reds on it; 15 of 25 local runs, once
      in CI), `EAR5` (a ruling, not a fix: the design's "encrypted by default" was built as
      plaintext until asked, with one stderr line a run); MINOR `EAR6` (a machine with no note
      takes any index that verifies), `EAR7` (the posture line misses a plain file the index does
      not name), `EAR8` (a secret key given to `--recipient` is printed back), `EAR9`
      (`HOW-TO-DECRYPT.txt` and `RECIPIENTS` are never checked), `EAR10` (a planted plain twin is
      what every reader shows, silently), `EAR11` (no test reds on a too-early or unchecked
      removal), `EAR12` (CI never runs the real `age`), `EAR13` (the man page still says "not yet
      built", and a test requires it to), `EAR16` (the conversion proves each file with this
      machine's key only: with the spare key left out it exits 0, removes every plain copy, and
      the spare opens none); NIT `EAR14` (`--encrypt-setup --json` prints a count for the list),
      `EAR15` (the reader is stricter than `age` in four cases; a comment says otherwise), `EAR17`
      (what stays readable after conversion is said only in the man page and design).
      *Routing:* fixes, if he rules them, go to a build session that wrote none of this pass or
      the delta; fixed MAJORs `EAR1`–`EAR2` earn one re-check scoped to their fixes under
      `REVIEW.md` § *When a finding is fixed before use, and when fixes earn a re-check*. The
      principal's ask is owed: one plain briefing over the 17, the two MAJORs and `EAR16` first
      (each can lose or expose the whole history), with the verdict's counsel as the
      recommendation, and `EAR5` put as its own question (plaintext until set up, or encrypted by
      default as the design said); the pass does not wait on it.
      - Noted 2026-12-27 UTC, queue run 79165f65: the set-up steps on `210/020` now open with a
        stop line that waits on `EAR1` and `EAR2` and their re-check. `EAR5` is question 14 of
        `420/080`; the repairs are question 1.
