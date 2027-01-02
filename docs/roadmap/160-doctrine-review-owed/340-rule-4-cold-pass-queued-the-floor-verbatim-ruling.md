- [ ] **Rule-4 cold pass queued — the floor is copied verbatim (`115/030`):
      one doctrine change and the scanner half that enforces it.**
      Self-authored, queued at landing by its author (the run's dispatched
      worker counts as the run's authorship), who may not take it. *Tier:*
      Fable, the principal-named review tier — checked at selection; a
      session that cannot honour the bar stops rather than takes.
      *Pass type:* doctrine + code cold pass, per `method/REVIEW.md` rule 4.
      *Delta — scoped to paths:* `docs/method/PROPAGATION.md` (the fourth
      boundary bullet in § *The standard child doctrine block*, the
      *may compress* sentence beneath it, and the carve-out in § *One
      statement, stamped copies — never three originals*) ·
      `tools/stampscan.py` (`FLOOR_SOURCE`/`FLOOR_REGION`, `_is_floor_block`,
      the floor branch in `evaluate_block`, the module header section, the
      selftest cases) · `tools/test_stampscan.py`. Landed on `main`,
      2026-09-20.
      **The lens that matters most here:** whether the pair match is the
      right identity for "the floor" — a child repo stamps the same
      `source=` string, but a renamed doctrine file or a second copy of the
      region would slip the check — and whether the doctrine now reads
      consistently about who may compress what.
      *Intent record:*
      [`../../sessions/2026-09-19-0038-queue-run-the-morning-rulings.md`](../../sessions/2026-09-19-0038-queue-run-the-morning-rulings.md).
      `[~]` **CLAIMED 2026-09-25 0705 UTC for the review run** (wt:
      review-batch-0925; brief
      `docs/reviews/2026-09-25-0715-floor-verbatim-cold.md`) by a Mike-opened
      `claude-fable-5-1` session ("Please deliver all fable dependent work, and
      work that would be best delivered using fable") that authored none of the
      delta. Shape, disclosed per rule 4: reviewer-plus-orchestrator, both seats
      Fable — this session writes the refs-only brief and holds the
      `.deferred.md` sibling outside the worktree; a fresh Fable subagent it
      spawns forms every finding and severity. The sibling, the intent record
      and prior verdicts stay unopened by the reviewer until its phase-1
      findings are committed. Provenance and exposure go in the verdict.
      - [ ] 🎯 **The pass RAN 2026-09-26; the cycle CLOSES on this pass (no
            MAJOR) — what remains is decided into the backlog.** The rule-4
            Fable cold pass (taker: a fresh `claude-fable-5-1` subagent under a
            `claude-fable-5-1` orchestrator — the shape disclosed in the claim
            above; the sibling, the intent record and prior verdicts opened only
            after the phase-1 findings were committed) returned
            PASS-WITH-FINDINGS — 0 MAJOR · 3 MODERATE · 4 minor · 4 note →
            [`2026-09-25-0715-floor-verbatim-cold.md`](../../reviews/2026-09-25-0715-floor-verbatim-cold.md)
            (sibling folded in and deleted). FV1 (MODERATE): the scanner
            identifies the floor by the literal spelling of the doctrine path,
            so four in-root respellings of the same file let narrow= on a
            genuinely narrowed floor pass clean; FV2/FV3 (MODERATE): a
            stampscan:allow line inside the block skips the verbatim check and
            the tool's own footer recommends it, and nothing automated reaches a
            child's block; FV11 (minor) formed at reconcile. Findings are the
            principal's to decide (rule 3); nothing was applied.
      ⚖️ **Mike, 2026-11-09, in his own words** (asked by queue run 722ac2e2 about
      repos' copies of the core rules drifting, offered a report only, blocking,
      or hand-checking): *"The approve the report only option for 1 month and then
      we move to blocking per option 2"*. Option 1 read: a fleet report of which
      repos' copies are out of date, no blocking. Option 2 read: block any repo
      whose copy differs. So report-only until 2026-12-09, then blocking.
      ✅ FV1, FV2, FV5 applied 2026-11-09 by queue run 722ac2e2; the rest with the rule-copy report.
      ✅ The rule-copy report is built in `tools/pins.py`, comparing each child to its own pin; report-only until 2026-12-09, then blocking. FV3, FV11 done; FV4, FV6, FV8, FV9 remain. Cold pass `160/1240`.
      💬 **Mike's answer, 2026-11-09 (to options queue run 722ac2e2 offered; an answer,
        not a ruling):** *"Bar both"*: an allow-marker inside a floor stamp is barred (FV2, confirming what a worker had applied without his say-so), and a repo may not fully `disabled` the board-design check either, from the same date as the report-only bar. Also *"Require a stamp by 9 Dec"*: from 2026-12-09 a live child with no stamp on its floor copy counts as out of date.
      ✅ `disabled` on the board-design check is barred from 2026-12-09 and an unstamped, no-reference or malformed live copy counts from the same date; an archived repo is exempt, read from GitHub. FV4, FV6, FV8, FV9 remain. Cold pass `160/1240`, whose delta includes these.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): FV6 FV9 — `tools/README.md` and
        the repo-creation skill say the floor copy is never narrowed (the template's comment,
        which every child copies, is held for the pin-bump batch); a NUL byte in `source=` is
        the config error `missing-source`, exit 2, not a traceback. No re-check owed: the
        pass returned no MAJOR (`320/1290`).
      - Noted 2026-12-27 UTC, queue run 79165f65: no decision of the principal's is left here,
        so the 🎯 is off the state line (the board's legend keeps it for a ruling that is owed).
        Owed: no re-check, since the pass returned no MAJOR (`320/1290`).
        The template half of `FV6` also waits for the
        shared-text batch.
