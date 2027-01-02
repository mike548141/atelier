- [ ] 🛑 **Rule-4 cold pass queued: the pre-flip gate additions and
      `publishscan --history` (`260/110`).** The run authored this itself
      (its dispatched worker's output counts as the run's authorship). It is
      queued at landing, and the run neither takes it nor spawns a reviewer
      for it. *Tier:* Fable, the principal-named review tier, checked at
      selection. *Pass type:* doctrine and code cold pass, per
      `method/REVIEW.md` rule 4. *Delta, scoped to paths:*
      `docs/method/AUTONOMY.md`, `tools/publishscan.py`,
      `tools/test_publishscan.py`, `tools/README.md` and `CHANGELOG.md`, from
      `89ff0d8` to the merge that landed it on `main` on 2026-10-05.
      *Intent record:*
      [`../../sessions/2026-10-05-1120-queue-run-closes-and-builds.md`](../../sessions/2026-10-05-1120-queue-run-closes-and-builds.md).
      **Brief WRITTEN 2026-10-16, review NOT run** —
      `docs/reviews/2026-10-16-1551-pre-flip-gate-history-cold.md` with a
      `.deferred.md` sibling. Written by an Opus brief-writer that authored
      none of the delta (queue run abe96d8d), on Mike's 2026-10-16 answer that
      a fresh Opus session writes these briefs; its exposure is disclosed in
      the brief. The pass stays queued for a further criterion-passing cold
      Fable session.
      `[~]` **CLAIMED 2026-10-17 0900 UTC for the review run** (wt:
      atelier-review-1017; brief
      `2026-10-16-1551-pre-flip-gate-history-cold.md`, written 2026-10-16 by a
      non-author Opus brief-writer under a different session) by a Mike-opened
      `claude-fable-5-1` session ("I want you to do all reviews and fable
      dependent work") that authored none of the delta and none of the brief,
      and was not started or instructed by either. Shape, disclosed per rule 4:
      reviewer-plus-orchestrator, both seats Fable — this session holds the
      `.deferred.md` sibling outside the worktree and outside the harness
      scratchpad, and commits the records; a fresh Fable subagent it spawns
      forms every finding and severity. The sibling, the intent record and prior
      verdicts stay unopened by the reviewer until its phase-1 findings are
      committed. Provenance and exposure go in the verdict.
      - [ ] 🛑 **The pass RAN 2026-10-17 and the cycle stays OPEN — a MAJOR
            stands.** The rule-4 Fable cold pass (taker: a fresh
            `claude-fable-5-1` subagent under a `claude-fable-5-1` orchestrator
            — the shape disclosed in the claim above; the sibling, the intent
            record and prior verdicts opened only after the phase-1 findings
            were committed) returned PASS-WITH-FINDINGS — 1 MAJOR · 4 MODERATE ·
            4 minor · 6 note →
            [`2026-10-16-1551-pre-flip-gate-history-cold.md`](../../reviews/2026-10-16-1551-pre-flip-gate-history-cold.md)
            (sibling folded in and deleted). PF1 (MAJOR): `--history` walks the
            clone's refs while the flip publishes the host's, so squash-merged
            or closed PR branches, deleted branches and force-pushed commits go
            unreported and undocumented; PF15 (note) formed at reconcile. The
            reviewer's phase 2 was cut by a budget limit and a machine restart
            and resumed in the same transcript, disclosed in its provenance.
            Findings are the principal's to decide (rule 3); nothing was
            applied.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): PF1 — the gap is
        documented where the gate claims coverage: `publishscan`'s docstring
        (a WHAT THIS DOES NOT COVER bullet and the history-mode refs bullet),
        `tools/README.md` and `AUTONOMY.md`'s gate bullet now say `--history`
        walks the clone, not the host; a test pins the docstring and README
        lines. The counsel's (b), a host-ref check that refuses, was not built:
        no text of the tool promises it, and a new refusal is a choice. Re-check
        owed, in a drain he orders.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): PF2 PF3 PF7 PF8 PF13
        PF14 — `publishscan`: every git call runs with replace refs and the graft file off,
        so neither hides an add from `--history`; `--history` on a non-repository is exit 2
        (the default planes keep their exit-0 skip); a commit header is matched exactly, so a
        name beginning with 0x01 is a name, not a crash; the membership label reads
        "tracked in this checkout" (`tracked_at_tip` kept in `--json`, documented as the
        index); the clean line says "commit(s) that added a path"; git's stderr goes to a
        temporary file, not a pipe read after stdout. Tests pin each. Probed 24 child repos:
        no exit code changed on either plane. Re-check owed, in a drain he orders.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): PF6 PF12 — `AUTONOMY.md`'s
        gate: the pin bullet says what "current" means and names the comparison
        (`stampscan --require-floor-stamp`, without `--warn`), void for a repo with no pin;
        the scrub bullet says no scanner reads the contents of files in history, so that half
        is a hand read. PF4 PF5 PF9 PF11 PF15 are choices, not built. Re-check owed, in a drain
        he orders.
      - **Re-check briefed 2027-01-02 UTC, NOT run:** it joins the full re-run on `160/2260`, one
        pass and one verdict
        ([`2027-01-02-0447-full-rerun-publishscan-and-its-ignore-loader-cold.md`](../../reviews/2027-01-02-0447-full-rerun-publishscan-and-its-ignore-loader-cold.md),
        § *The fix to confirm*). It covers `PF1`, and every other repair listed above with it.
        Waiting on the principal's approval of the review tier. The findings listed above as
        choices stay open.
