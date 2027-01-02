- [ ] 🎯 **Rule-4 cold pass queued: `ccapple`, a read-only search of the
      Apple apps' local stores, landed before its review on the principal's
      word.** Mike, 2026-11-03, through the decision device, of three routes
      for PR #126 (keep it open for a review, merge it now and review after,
      or close it): he chose *"Merge it now, review after"*. That is his
      answer, recorded as such. It is the first instrument whose output is
      other people's private content (ADR 0006 addendum, 2026-11-01). The
      building worker (2026-11-01) and the landing session (queue run
      4c65083c, which resolved the merge's record conflicts and wrote no
      code) both queue this and take neither.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4, with the
      privacy limits the PR states (read-only opens, required filter, capped
      output, locked notes unread, the Home reader's column allowlist) as the
      first things to break.
      *Delta, scoped to paths:* `instruments/ccapple`,
      `instruments/test_ccapple.py`, `instruments/man/ccapple.1`,
      `instruments/README.md`, `.github/workflows/ci.yml`,
      `docs/decisions/0006-instruments-in-atelier.md` (the merge of PR #126,
      on `main`, 2026-11-03).
      *Intent records:* PR #126's description, and
      [`../210-instruments-open-features/340-ccapple-checks-the-store-before-the-filter.md`](../210-instruments-open-features/340-ccapple-checks-the-store-before-the-filter.md).
      📝 BRIEF WRITTEN 2026-11-09 by session d4a0fcf3 (Opus 5.5, headless,
      started by coordinating session 74f2b8cd; neither authored this delta):
      `docs/reviews/2026-11-09-0207-ccapple-cold.md`, with its `.deferred.md`
      sibling. Pass size: large. Review NOT run: this pass waits for a
      criterion-passing cold Fable session and the principal's explicit
      permission for Fable work. Neither named session may run it.
      🔒 CLAIMED 2026-11-29T19:27Z (wt: atelier-160-989-1925, detached HEAD) by headless session
      d8c4d9bb (Opus 5.5), started by drain session 3df9970b, to run the pass on the review tier
      (Fable). **Off-tier orchestrator, disclosed (rule 4):** it spawns one fresh Fable reviewer,
      holds the context partition, releases the held-back sibling after act 1 is committed and
      commits the records; it forms no finding and writes no severity. Neither it nor 3df9970b
      wrote any part of the delta or the brief; neither is a barred session. Approved by the
      principal for this drain (the words are in the drain's private record).
      ✅ PASS RAN 2026-11-29T20:57Z: **PASS-WITH-FINDINGS**, 1 MAJOR, 5 MODERATE, 9 minor, 4 notes
      (`AX1` to `AX19`, two formed at reconcile), by one fresh Fable 5.2 reviewer under off-tier
      orchestrator d8c4d9bb, which formed no finding. Verdict, folded sibling and review log:
      [`../../reviews/2026-11-09-0207-ccapple-cold.md`](../../reviews/2026-11-09-0207-ccapple-cold.md).
      The core reproduced: one read-only open for every store, no write path, a locked note never
      decoded, no credential column selected.
      **Standing MAJOR — `AX1`:** the real boundary is the Full Disk Access grant, not the tool:
      any session the granted app hosts can read the same stores, and more, without `ccapple`,
      and no surface says so.
      🎯 **Owed to the principal (rule 3: the work is doctrine by function, so every finding is
      his to rule; nothing applied):**
      - `AX1`: state the grant's breadth, confine it, or accept it in his words.
      - MODERATE: `AX2` (a threat table in the ADR 0006 addendum, and where results end up);
        `AX4` (a blank filter returns everything; `--limit` and `--near` have no ceiling);
        `AX5` (the unread write-ahead log is announced for Home only); `AX6` with `CA1` of
        `160/1000`, **one ruling for both** (a missing or re-laid-out Contacts or Reminders store
        reads as "(no matches)", exit 0); `AX7` (`--person` unions every contact the name
        matches).
      - minor `AX3`, `AX8` to `AX14`, `AX18`; notes `AX15` to `AX17`, `AX19`: as the verdict's
        follow-up checklist lists them.
      - **Publication (from `AX17`):** the verdict names security-class findings on a shipped
        instrument and landed publicly under the drain's standing landing order. The reviewer
        judged the exposure low (local access or a generic class) and left when to push to whoever
        holds it; `SECURITY.md`'s scope omits `instruments/` while `REVIEW.md` routes a confirmed
        security finding in shipped tooling to its private path. Options: (a) accept the public
        landing and widen `SECURITY.md`'s scope to `instruments/`; (b) also open a private
        advisory for the fixes. *Recommendation (orchestrator, process only):* (a).
      *Routing:* the fixes go to the `210` instruments lane once he rules; the `CA1`/`AX6` fix
      may ride one change.
      ✅ **2026-12-02, Mike's ruling on `AX5`, `AX6` (with `CA1` of `160/1000`) and `AX7`:** asked
      through the decision device whether the port that landed `210/780` answers them, his
      pick, verbatim: *"Yes, answered (Recommended)"* (option text: *"The three count as
      answered by the port. The queued review checks the fixes are right. The other open
      findings from those reviews still wait on you."*). So these three are answered by
      that change, and `160/2020` checks the fixes rather than re-deriving the faults. Every
      other finding here still waits on his ruling. Recorded by a session in a private child
      that put the question; it wrote none of the code.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15), in `instruments/ccapple`, its
        test, manual and README row: AX3 (text output puts each value on one line and drops
        control characters and bidirectional overrides; so do names on standard error), AX4 (a
        blank filter is refused on every subcommand, beside a real one too; the pages say the
        cap is the caller's, and no ceiling was set, since that is his to choose), AX8
        (`--calendar` and `--list` ignore accents, as the manual says), AX11 (tests: one door
        to every store, no credential column named anywhere in the code, the fixed shape of
        `status`), AX12 (a folder that cannot be listed is named as that, not as "store not
        found"; tried on a folder made unlistable, not on a real refusal by macOS), AX13 (a
        locked note's body is not selected), AX14 (the manual, ADR 0006 and `ci.yml`; the
        changelog entry stays as written), AX15 (the test sets its own zone), AX16 (the pages
        say 3.8 is from reading the syntax), AX18 (coordinates only with `--near` or the new
        `--gps`; `--json` gains `has_gps`). No re-check owed: the pass's MAJOR, `AX1`, is
        not fixed, and only its fix can earn one (`320/1290`).
      - Not landed 2026-12-27 under 420/060: AX19 — the two records still name different
        builders. The commit's trailer says Opus 5.5 and the session file says Sonnet 5.5; a
        commit cannot be edited and nothing in the repo settles which is right.
      - Also changed 2026-12-27, because the test file said it already held: the tests load the
        module with an empty home folder. Two of them had been opening this Mac's real stores
        for row counts (also found by `160/2020`, `WZ17`).
