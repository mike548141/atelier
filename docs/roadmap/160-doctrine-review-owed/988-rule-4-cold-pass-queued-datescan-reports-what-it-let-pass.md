- [ ] 🎯 **Rule-4 cold pass queued: datescan's blockquoted lines report
      their dating without blocking (`115/090`).** This is a response tier
      on a blocking guard, the second built to Mike's answers on the item.
      So the authoring session (a principal-opened Opus 5.5 queue run,
      session 4c65083c, 2026-11-03, which dispatched the Opus worker that
      wrote the code and the text) queues this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/datescan.py`,
      `tools/test_datescan.py`, `tools/datescan.off-rules.design.md`,
      `tools/floor.py`, `tools/test_floor.py`, `tools/README.md`,
      `CHANGELOG.md` (the commits that land `115/090`'s datescan dial, on
      `main`, 2026-11-03).
      *Intent record:*
      [`../115-guardrail-architecture-mike-commissioned/090-give-every-guard-a-second-dial-mike-s-2026-07.md`](../115-guardrail-architecture-mike-commissioned/090-give-every-guard-a-second-dial-mike-s-2026-07.md).
      📝 BRIEF WRITTEN 2026-11-09 by session d4a0fcf3 (Opus 5.5, headless,
      started by coordinating session 74f2b8cd; neither authored this delta):
      `docs/reviews/2026-11-09-0207-datescan-blockquote-reports-cold.md`, with
      its `.deferred.md` sibling. Pass size: medium. Review NOT run: this pass
      waits for a criterion-passing cold Fable session and the principal's
      explicit permission for Fable work. Neither named session may run it.
      🔒 CLAIMED 2026-11-29T20:04Z (wt: atelier-160-988-2002, detached HEAD) by headless session
      c7fe381b (Opus 5.5), started by drain session 3df9970b, to run the pass on the review tier
      (Fable). **Off-tier orchestrator, disclosed (rule 4):** it spawns one fresh Fable reviewer,
      holds the context partition, releases the held-back sibling after act 1 is committed and
      commits the records; it forms no finding and writes no severity. Neither it nor 3df9970b
      wrote any part of the delta or the brief; neither is a barred session. Approved by the
      principal for this drain (the words are in the drain's private record).
      ✅ PASS RAN 2026-11-29 UTC: a fresh Fable 5.2 reviewer, spawned by orchestrator c7fe381b
      (off-tier, formed no finding). **Verdict: PASS-WITH-FINDINGS, 0 MAJOR, 2 MODERATE,
      5 minor, 4 notes** (`DQ1` to `DQ11`; DQ11 formed at reconcile), in
      `docs/reviews/2026-11-09-0207-datescan-blockquote-reports-cold.md`, sibling and review log
      folded in. No MAJOR stands; the blocking set is unchanged across 27,872 generated documents.
      🎯 **Owed to the principal (rule 3: every finding is his to rule; none applied):**
      - **DQ1 (MODERATE):** "pinned" overclaims; nine of ten one-line narrowings of what blocks
        leave the suite green. Options: add mutation-shaped pins, or narrow the wording.
        Reviewer's counsel in the verdict.
      - **DQ2 (MODERATE):** nothing shows the report-only count being read (estate counts only
        grew in 26 days). Options: route the count to an owner or the fleet view, or accept it
        as a residual.
      - **DQ4 (minor, security) — routing ask:** `REVIEW.md` sends a security finding in shipped
        tooling to the private path in `SECURITY.md`; the verdict is already public. The
        orchestrator landed it, judging the class already public (`floor.py`'s own comment) and
        the effect confined to a non-blocking count. The reconcile found the same hole is
        `160/860`'s undecided AV1, so one ruling closes both. Recommendation: rule AV1 and DQ4
        together; no private advisory needed.
      - **DQ7 (minor):** the hook-plane report of bare `today` needs the principal's go and has
        no open ask; put it to him with DQ11's figures.
      - DQ3, DQ5, DQ6 (minor) and DQ8 to DQ11 (notes): small fixes and notes, per the
        verdict's follow-up checklist.
      *Routing:* rulings to the principal; fixes follow each ruling (a fresh pass reviews any
      fix to the blocking set).
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): DQ4 — the same fault as
        `160/860` AV1, repaired once there: a second count line forged by a file name
        reads -1 (🔴), not zero. No re-check owed: the pass returned no MAJOR (`320/1290`).
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): DQ1 DQ3 DQ5
        DQ6 DQ8 DQ9 DQ10 — `BlockingSetPinned` pins nine edge fixtures, each
        killing one of the nine surviving narrowings (checked by mutation),
        and the four surfaces say it pins fixtures, not every check (DQ1); a
        softened check's board line keeps ⚠️ and says its count is the
        report-only list only (DQ3); the docstring and README name the two
        `>` cases that still print nothing (DQ5); tests pin `blocked` under
        `--warn` and the `--warn` notice on a report-only run (DQ6); the
        spellscan README no longer says it mirrors datescan's blockquote
        rule (DQ8); the count line is built by `report.advisory_count_line`,
        pinned in `test_report` (DQ9); any response but `advisory` blocks
        (DQ10). No re-check owed: the pass returned no MAJOR (`320/1290`).
