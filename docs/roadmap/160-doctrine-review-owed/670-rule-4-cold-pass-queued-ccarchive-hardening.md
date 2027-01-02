- [ ] **Rule-4 cold pass queued: ccarchive hardening (`210/210`).** The
      run authored this itself. It was queued at landing, and the run neither
      takes it nor spawns a reviewer for it. *Tier:* Fable, the
      principal-named review tier, checked at selection. *Pass type:* code
      cold pass, per `method/REVIEW.md` rule 4. *Delta, scoped to paths:*
      `instruments/ccarchive`, `instruments/ccarchive.test.js`,
      `instruments/man/ccarchive.1`, `instruments/README.md`,
      `instruments/ccrepo`, `instruments/ccrepo.test.js`,
      `instruments/cctranscript` and `CHANGELOG.md`, from `ee7db7a` to merge
      `8540a1d`, widened by `bab1451` (`instruments/cctranscript`) and merge
      `eade807` (`210/230`, the calendar schedule). It landed on `main` on
      2026-10-05. *Intent record:*
      [`../../sessions/2026-10-04-2329-ccarchive-hardening.md`](../../sessions/2026-10-04-2329-ccarchive-hardening.md).
      **Brief WRITTEN 2026-10-16, review NOT run** —
      `docs/reviews/2026-10-16-1550-ccarchive-hardening-cold.md` with a
      `.deferred.md` sibling. Written by an Opus brief-writer that authored
      none of the delta (queue run abe96d8d), on Mike's 2026-10-16 answer that
      a fresh Opus session writes these briefs; its exposure is disclosed in
      the brief. The pass stays queued for a further criterion-passing cold
      Fable session.
      `[~]` **CLAIMED 2026-10-17 0900 UTC for the review run** (wt:
      atelier-review-1017; brief `2026-10-16-1550-ccarchive-hardening-cold.md`,
      written 2026-10-16 by a non-author Opus brief-writer under a different
      session) by a Mike-opened `claude-fable-5-1` session ("I want you to do
      all reviews and fable dependent work") that authored none of the delta and
      none of the brief, and was not started or instructed by either. Shape,
      disclosed per rule 4: reviewer-plus-orchestrator, both seats Fable — this
      session holds the `.deferred.md` sibling outside the worktree and outside
      the harness scratchpad, and commits the records; a fresh Fable subagent it
      spawns forms every finding and severity. The sibling, the intent record
      and prior verdicts stay unopened by the reviewer until its phase-1
      findings are committed. Provenance and exposure go in the verdict.
      - [ ] 🎯 **The pass RAN 2026-10-17; the cycle CLOSES on this pass (no
            MAJOR) — what remains is decided into the backlog.** The rule-4
            Fable cold pass (taker: a fresh `claude-fable-5-1` subagent under a
            `claude-fable-5-1` orchestrator — the shape disclosed in the claim
            above; the sibling, the intent record and prior verdicts opened only
            after the phase-1 findings were committed) returned
            PASS-WITH-FINDINGS — 0 MAJOR · 3 MODERATE · 8 minor · 5 note →
            [`2026-10-16-1550-ccarchive-hardening-cold.md`](../../reviews/2026-10-16-1550-ccarchive-hardening-cold.md)
            (sibling folded in and deleted). HD1 (MODERATE): a rolled-back
            manifest and signature pair verifies, so the stated volume-writer
            adversary can erase already-pruned sessions with no evidence from
            verify, audit or a run; every HL and MC finding the series cites was
            checked against its own verdict, and HL15, MC8 and MC10 stand
            uncited as non-code. The re-review of 210/210 returns no MAJOR, so
            the cycle opened by 160/460 and 160/510 closes here. Findings are
            the principal's to decide (rule 3); nothing was applied.
      💬 **Mike's answer, 2026-11-09 (to options queue run 722ac2e2 offered; an answer,
      not a ruling):** *"Add a local rollback check"* (HD1): a small local record of the last saved
      version, so a rollback is refused or flagged; key rotation verifies the old
      signature first (HD2, HD3). HD4–HD16 are not yet approved.
      ✅ HD1–HD3 applied 2026-11-09 by queue run 722ac2e2: a local save record refuses or flags a rollback; `--rekey` verifies first; HD2 by the narrower option. HD4–HD16 are not yet approved. Cold pass `160/1240`.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): HD4 — a test stops a save
        at each rename in turn and the index verifies every time. HD5 — on a Mac the lock
        also carries a hash of the hardware id, so a dead lock of this machine under a
        changed host name is stuck, not another host's; LOCK says the lock is per machine,
        and one machine should write an archive. HD6 — a failed re-install puts the old
        schedule back, loads it, and says whether that worked. HD7 — a mirror is unpacked
        only to the longest length that could still be right. HD8 — every report goes out
        through one escaper. HD10 — a run closes a signing key other accounts can open, and
        says so. HD12 — the early stops give `--json` an object, a `--restore` with no index
        included. HD13 (a) — INTEGRITY states it. HD14 — `stat` takes `--` (with `160/440`
        CP2), a key that is not all hex is refused, a path with a line break is refused for
        systemd and cron, installing says when the test seam is on, and the doubled prefix
        is gone. HD15 — the version line names transcripts `--force` replaced. No re-check
        owed: the pass returned no MAJOR (`320/1290`).
      - Already fixed: HD11 — the reserved list has one home, `ccstore.js`; the missing
        `cctranscript` test is added. Not landed: HD13 (b), one look at a real evicted
        mirror, because this run may not touch the real archive; the assumption is stated
        beside the code that rests on it. Left as it is in HD7: the second copy of a file
        (`160/2240` EAR2 and EAR10 are about that same step) is still read to its end, under
        a 2 GiB ceiling.
      - Noted 2026-12-27 UTC, queue run 79165f65: no decision of the principal's is left here,
        so the 🎯 is off the state line (the board's legend keeps it for a ruling that is owed).
        Owed: no re-check, since the pass returned no MAJOR (`320/1290`).
        Also owed, a task and not a decision: `HD13`
        (b), one look at a real evicted file.
