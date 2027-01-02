- [ ] 🎯 **Rule-4 cold pass queued: pathscan and linkscan stream and cap
      (`110/120`).** The run authored this itself (its dispatched workers'
      output counts as the run's authorship). It was queued at landing, and
      the run neither takes it nor spawns a reviewer for it. *Tier:* Fable,
      the principal-named review tier, checked at selection. *Pass type:*
      code cold pass, per `method/REVIEW.md` rule 4. *Delta, scoped to
      paths:* `tools/pathscan.py`, `tools/linkscan.py`, their test files,
      and their `tools/README.md` paragraphs. It landed on `main` on
      2026-10-03, in merge `6b1dc9a`.
      *Intent record:*
      [`../../sessions/2026-10-03-0144-queue-run-handups-and-tool-defects.md`](../../sessions/2026-10-03-0144-queue-run-handups-and-tool-defects.md).
      `[~]` **CLAIMED 2026-10-04 2215 UTC for the review run** (wt: review-1004;
      brief `docs/reviews/2026-10-04-2215-bounded-pathscan-linkscan-cold.md`) by
      a Mike-opened `claude-fable-5-1` session ("Do all cold reviews and any
      other work dependent on fable") that authored none of the delta. Shape,
      disclosed per rule 4: reviewer-plus-orchestrator, both seats Fable — this
      session writes the refs-only brief and holds the `.deferred.md` sibling
      outside the worktree; a fresh Fable subagent it spawns forms every finding
      and severity. The sibling, the intent record and prior verdicts stay
      unopened by the reviewer until its phase-1 findings are committed.
      Provenance and exposure go in the verdict.
      - [ ] 🎯 **The pass RAN 2026-10-04; the cycle CLOSES on this pass (no
            MAJOR) — what remains is decided into the backlog.** The rule-4
            Fable cold pass (taker: a fresh `claude-fable-5-1` subagent under a
            `claude-fable-5-1` orchestrator — the shape disclosed in the claim
            above; the sibling, the intent record and prior verdicts opened only
            after the phase-1 findings were committed) returned
            PASS-WITH-FINDINGS — 0 MAJOR / 4 MODERATE / 5 minor / 2 note →
            [`2026-10-04-2215-bounded-pathscan-linkscan-cold.md`](../../reviews/2026-10-04-2215-bounded-pathscan-linkscan-cold.md)
            (sibling folded in and deleted). BP1: pathscan now reads any stretch
            of 256 KiB or more without an LF as one line, so a lone-CR file with
            a fence at the top went from 60,000 findings and exit 1 to none and
            exit 0. BP2 (a line-scoped allow marker silences a whole lone-CR
            file in enforced linkscan and leakscan) predates the delta and is
            new on record. Findings are the principal's to decide (rule 3);
            nothing was applied.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): BP1 BP2 BP3
        BP4 BP5 BP6 BP8 BP9 BP10 BP11 — pathscan's reader ends a line wherever
        `splitlines()` does, so a lone-CR file is read line by line and a
        form feed before LF counts twice again (BP1, BP6); linkscan's and
        leakscan's readers do the same, so a line-scoped marker stays on its
        line (BP2; secretscan, conflictscan and datescan still split on LF
        alone, unprobed, and the README table says so); linkscan carries
        code-span state from one window to the next, so a cut inside a span
        drops no link (BP3); both tools clip a held finding's text to 512
        characters (BP4); the README and docstrings name the per-window reach
        of a marker or stub cue (BP5) and the 4 KiB token and basename-index
        residuals (BP11); tests pin a continuation window that starts with a
        fence and the exact nested blanking (BP8); the scheme-URL pattern runs
        through `anchoredrx` in linear time, out of `KNOWN_QUADRATIC` (BP9);
        BP10 (a) and (d) were already true at the code of the day (the
        docstring names the registry entry; BL3's dedupe landed at
        `368b8d17`), (b) and (c) are corrected in the README and `GUARDS.md`.
        No re-check owed: the pass returned no MAJOR (`320/1290`).
