- [ ] 🎯 **Rule-4 cold pass queued — the bounded-guard-layer conversion: fourteen
      tools streamed, capped or measured, plus the measurement harness they
      all rest on.** Self-authored by the run (its dispatched workers count as
      the run's authorship), queued at landing; the run neither takes nor
      spawns it. *Tier:* Fable, the principal-named review tier — checked at
      selection; a session that cannot honour the bar stops rather than
      takes. *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta — scoped to paths:* `tools/memprobe.py` and
      `tools/test_memprobe.py` (the isolation rewrite) · the streaming
      conversion in `tools/leakscan.py`, `conflictscan.py`, `sizescan.py`,
      `datescan.py`, `wrapscan.py`, `spellscan.py`, `linkscan.py`,
      `reviewscan.py`, `pathscan.py`, `licenscan.py`, `stampscan.py` · the
      size-gate additions in `tools/blockscan.py`, `pins.py`,
      `floorfleet.py`, `signfleet.py` · every corresponding `test_*.py`
      `BoundedMemory` class. Landed on `main`, 2026-09-20; separate from
      `160/350`, which covers the first two scanners only.
      **The lenses that matter most here:** whether any per-line window or
      per-file cap can silently drop a finding a reader needed (each is meant
      to count and report, never truncate quietly); whether the caps'
      groundings are in the file *class* rather than fitted to a measurement;
      and whether ten copies of `_walk_files` have already drifted from each
      other on the day they were written.
      *Intent record:*
      [`../../sessions/2026-09-19-0038-queue-run-the-morning-rulings.md`](../../sessions/2026-09-19-0038-queue-run-the-morning-rulings.md).
      `[~]` **CLAIMED 2026-09-25 0705 UTC for the review run** (wt:
      review-batch-0925; brief
      `docs/reviews/2026-09-25-0715-bounded-guard-layer-cold.md`) by a
      Mike-opened `claude-fable-5-1` session ("Please deliver all fable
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
            PASS-WITH-FINDINGS — 0 MAJOR · 2 MODERATE · 6 minor · 5 note →
            [`2026-09-25-0715-bounded-guard-layer-cold.md`](../../reviews/2026-09-25-0715-bounded-guard-layer-cold.md)
            (sibling folded in and deleted). BL1 (MODERATE): datescan, spellscan
            and wrapscan, all enforced on both planes, exit 0 on a finding past
            the 8 KiB per-line cap and the truncation shows only in the prose
            tally, so a cap turns a blocking guard green; BL2 (MODERATE): the
            hook plane every commit runs is unbounded — leakscan and
            conflictscan --staged still buffer the whole staged diff, so the
            CHANGELOG's every-guard claim overclaims (blame confirms the run's
            own close commit wrote it); BL13 (note) formed at reconcile.
            Findings are the principal's to decide (rule 3); nothing was
            applied.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): BL3 —
        `leakscan`'s overlong-line windows dedupe by offset, as `secretscan`'s
        now do (`160/350` SP1): the first overlap is listed once, two
        same-shape tokens both stay, and a local term is one finding per line;
        three tests fail on the old code. The `linkscan` half is not built: its
        reader and link iterator carry no offsets, and the README's new table
        states the double listing. BL4 — `tools/README.md` gains a bounded-
        memory table (tool, mechanism, constant, what is lost) and the
        sentence that a new scanner ships bounded; the CONTRIBUTING template
        half is left, as text every repo copies. BL5 — `memprobe.py` has a
        command line (`--selftest`, or `-- CMD` measured) and exits 2 on
        anything else. BL6 — `sizescan`'s docstring no longer claims a count
        it does not keep, and `stampscan` counts distinct truncated lines. BL7
        — `linkscan`'s single-line growth bound is the class's grounded 8 MB,
        not 100 MB; the `pointerscan` half is not built: grounding its
        per-item bound needs a per-item memory account nobody has made, and
        restating 8 KiB with a story would be the fitted number dressed up.
        BL8 — `signfleet` reports an oversized `floor.yml` as an error, not a
        skip. BL13 — the overlap fixtures it asks for are in the suite under
        SP4 and BL3; the truncation-tail fixture goes with BL1. No re-check owed: the pass
        returned no MAJOR (`320/1290`).
      - Repaired in part 2026-12-20 under 420/060 (approved 2026-12-15): BL1 —
        `datescan` and `wrapscan` fail closed on a content line past the
        8 KiB read cap (a finding of its own in `datescan`, a wrap finding in
        `wrapscan`, whose prefix-judged exemptions no longer apply to it), and
        `datescan`, `spellscan` and `wrapscan` put `lines_truncated` in their
        `--json`; tests fail on the old code. Probed the CI plane of 24 child
        repos with each one's own rendered argv: 0 change exit code for
        `datescan` and `wrapscan`. **Not landed: `spellscan`'s fail-closed
        half** — it would newly fail 1 of 24 child repos (one over-long line
        in a doc inside its enforced scope), so it waits for that line to be
        fixed or for his call. Not built: `stampscan`'s half (it is warn-only;
        a region with a truncated line still compares on the prefix). BL12
        not built: a choice — both counsels change when the suite goes red on
        a timeout (a skip in place of a failure, or a ceiling that moves with
        the host). No re-check owed: the pass returned no MAJOR (`320/1290`).
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): BL3's
        `linkscan` half, left above — its reader now gives each window's
        offset in the line, and `iter_links_from_path` yields a link in the
        overlap once; a test fails on the old code (3 listed for 2 links).
        No re-check owed: the pass returned no MAJOR (`320/1290`).
