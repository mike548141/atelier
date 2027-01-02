- [ ] **Rule-4 cold pass queued — the 2026-09-20 scanner code: `secretscan`
      rewritten to stream, and `pathscan` reading declared resolution
      roots.** Self-authored by the run (its dispatched workers count as the
      run's authorship), queued at landing; the run neither takes nor spawns
      it. *Tier:* Fable, the principal-named review tier — checked at
      selection; a session that cannot honour the bar stops rather than
      takes. *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta — scoped to paths:* `tools/secretscan.py` (`_walk_files`,
      `_iter_numbered_lines`, `_scan_file`, `MAX_MATERIALIZED_FINDINGS` and
      the `Tally` counters, the render/JSON totals) · `tools/memprobe.py`
      (new) · `tools/pathscan.py` (`load_declared_roots`, `_resolves`'
      declared-root anchor, the failure message, the docstring's anchor
      count) · `tools/test_secretscan.py`, `tools/test_memprobe.py`,
      `tools/test_pathscan.py` · `tools/README.md` ·
      `docs/build/REPO-STANDARD.md` (the config pointer). Landed on `main`,
      2026-09-20.
      **The lenses that matter most here:** whether the 64 KiB window overlap
      can drop a match no realistic pattern exceeds (the one genuinely
      open-ended named shape is a JWT), whether the 50,000-finding cap can
      ever change a verdict rather than only a listing, and whether
      per-line `scan_lines` calls preserve every cross-line behaviour the
      whole-file call had.
      *Intent record:*
      [`../../sessions/2026-09-19-0038-queue-run-the-morning-rulings.md`](../../sessions/2026-09-19-0038-queue-run-the-morning-rulings.md).
      `[~]` **CLAIMED 2026-09-25 0705 UTC for the review run** (wt:
      review-batch-0925; brief
      `docs/reviews/2026-09-25-0715-secretscan-stream-pathscan-roots-cold.md`)
      by a Mike-opened `claude-fable-5-1` session ("Please deliver all fable
      dependent work, and work that would be best delivered using fable") that
      authored none of the delta. Shape, disclosed per rule 4:
      reviewer-plus-orchestrator, both seats Fable — this session writes the
      refs-only brief and holds the `.deferred.md` sibling outside the worktree;
      a fresh Fable subagent it spawns forms every finding and severity. The
      sibling, the intent record and prior verdicts stay unopened by the
      reviewer until its phase-1 findings are committed. Provenance and exposure
      go in the verdict.
      - [ ] 🎯 **The pass RAN 2026-09-26; the cycle CLOSES on this pass (no
            MAJOR) — what remains is decided into the backlog.** The rule-4
            Fable cold pass (taker: a fresh `claude-fable-5-1` subagent under a
            `claude-fable-5-1` orchestrator — the shape disclosed in the claim
            above; the sibling, the intent record and prior verdicts opened only
            after the phase-1 findings were committed) returned
            PASS-WITH-FINDINGS — 0 MAJOR · 4 MODERATE · 5 minor · 2 note →
            [`2026-09-25-0715-secretscan-stream-pathscan-roots-cold.md`](../../reviews/2026-09-25-0715-secretscan-stream-pathscan-roots-cold.md)
            (sibling folded in and deleted). SP2 (MODERATE): _scan_file now
            swallows OSError, so a file the scanner cannot read exits 0 clean
            where the pre-delta code failed loudly, and the comment claiming it
            matches the old behaviour is false — recorded by the run as design
            on the strength of that comment; SP1/SP3 (MODERATE): every rule is
            found at every window seam (100 cases, 0 misses) but the seam dedupe
            double-lists the first overlap and collapses distinct same-shape
            tokens, and the cap is charged before dedupe and allow subtraction;
            SP11 (minor) formed at reconcile. Findings are the principal's to
            decide (rule 3); nothing was applied.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): SP1 — an
        overlong line's findings are placed by their offset in the line, so
        the first overlap is listed once, two same-shape tokens both stay and
        a token longer than the overlap is one finding. SP3 — the cap is
        charged per line after dedupe, allow-marker and vouched-value
        subtraction, with a separate budget for blocking and advisory. SP4 —
        six `main --json` tests pin both (all six fail on the old code). SP5
        — `roots.pathscan.paths` must be a list of strings, not `""` or `.`,
        and a non-object document is a config error. SP6 — a declared root is
        resolved and must stay inside the repo. SP8 — the README's pathscan
        section documents declared roots. SP9 — the per-window semantics are
        stated in `_scan_file`. SP10 — memprobe's three residuals are stated
        in its docstring. Probed 24 child repos: 2 declare roots and both load
        the same before and after; `secretscan` exits the same in 23, and one
        goes from exit 1 to exit 0, its 974 "blocking" findings all
        allow-marked hits past the cap (SP3's phantom block; none listed then
        or now). No re-check owed: the pass returned no MAJOR (`320/1290`).
      - Noted 2026-12-27 UTC, queue run 79165f65: no decision of the principal's is left here,
        so the 🎯 is off the state line (the board's legend keeps it for a ruling that is owed).
        Owed: no re-check, since the pass returned no MAJOR (`320/1290`).
