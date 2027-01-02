- [ ] 🛑 **Rule-4 cold pass queued: guards read git-quoted paths
      (`115/260`, `260/120`).** The run authored this itself (its dispatched
      workers' output counts as the run's authorship). It is queued at
      landing, and the run neither takes it nor spawns a reviewer for it.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4. *Delta,
      scoped to paths:* `tools/report.py`, `tools/conflictscan.py`,
      `tools/leakscan.py`, `tools/secretscan.py`, `tools/board.py`,
      `tools/harvestscan.py`, `tools/publishscan.py`, their tests and
      `tools/README.md`, from `c1cef10` and `4dfaf8d` to the merges that
      landed them on `main` on 2026-10-05. *Intent record:*
      [`../../sessions/2026-10-05-1120-queue-run-closes-and-builds.md`](../../sessions/2026-10-05-1120-queue-run-closes-and-builds.md).
      **Brief WRITTEN 2026-10-16, review NOT run** —
      `docs/reviews/2026-10-16-1551-git-quoted-paths-cold.md` with a
      `.deferred.md` sibling. Written by an Opus brief-writer that authored
      none of the delta (queue run abe96d8d), on Mike's 2026-10-16 answer that
      a fresh Opus session writes these briefs; its exposure is disclosed in
      the brief. The pass stays queued for a further criterion-passing cold
      Fable session.
      `[~]` **CLAIMED 2026-10-17 0900 UTC for the review run** (wt:
      atelier-review-1017; brief `2026-10-16-1551-git-quoted-paths-cold.md`,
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
      - [ ] 🛑 **The pass RAN 2026-10-17 and the cycle stays OPEN — a MAJOR
            stands.** The rule-4 Fable cold pass (taker: a fresh
            `claude-fable-5-1` subagent under a `claude-fable-5-1` orchestrator
            — the shape disclosed in the claim above; the sibling, the intent
            record and prior verdicts opened only after the phase-1 findings
            were committed) returned PASS-WITH-FINDINGS — 1 MAJOR · 2 MODERATE ·
            4 minor · 2 note →
            [`2026-10-16-1551-git-quoted-paths-cold.md`](../../reviews/2026-10-16-1551-git-quoted-paths-cold.md)
            (sibling folded in and deleted). QP2 (MAJOR): at the landing commit,
            unpinned diff config (noprefix, mnemonicPrefix, diff.external) made
            leakscan and conflictscan miss every staged file or pass empty;
            closed at HEAD by 39a74b9, the external-diff leg untested. Findings
            are the principal's to decide (rule 3); nothing was applied.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): QP2 — the
        untested leg now has its test: `tools/test_report.py` sets
        `diff.external` and forced colour in the fixture repo's config and
        checks the staged reader still reads the added line (and the driver
        never runs); dropping `--no-ext-diff` or `--no-color` from
        `STAGED_DIFF_CMD` fails it. Code unchanged. The counsel's second half,
        recording the "pin every output-shaping config" class in doctrine,
        adds rule text and is left. Re-check owed, in a drain he orders.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): QP5 —
        `ccclose` reads `git log -z --name-only` and splits on NUL in the
        reviews check and the board-history read, so a doctrine path git
        would C-quote counts as touched; a test fails on the old code. QP9 —
        `secretscan`, `leakscan` and `conflictscan` print a finding's path
        through `report.safe_text`, so a staged name's control bytes never
        reach the terminal; a test per guard. QP6 not built: a choice.
        Re-check owed, in a drain he orders.
      - 🎯 **Not owed, for the principal** (bar check 2027-01-02 by brief-writing session
        c569bb71): `QP2` was already closed by `39a74b93` under another item; the repair
        here is its missing test. `QP5` and `QP9` are minor, each with a test that fails on
        the old code. He rules whether it runs, joins another pass, or closes.
