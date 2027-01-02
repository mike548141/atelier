- [ ] 🎯 **Rule-4 cold pass queued: `publishscan`'s ignore loader folded into `allowmarker` (`210/590`).** The authoring session (f8dd3843,
      `atelier-31`, Opus 5.5, principal-opened by `/atelier:work run`, whose Sonnet worker wrote it)
      queues this and neither briefs nor takes it.
      *Tier:* Fable, the principal-named review tier, checked at selection; it runs only on
      his approval (the general Fable hold).
      *Pass type:* code, per `method/REVIEW.md` rule 4: does every scanner read its ignore file exactly as
      before, and does `publishscan` keep every refusal byte for byte (PA3, C1F3/PA4, PL7).
      The item asked that it join the next scanner cold pass, so a drain may batch it with one.
      *Delta, scoped to paths:* `tools/allowmarker.py`, `tools/publishscan.py`, `tools/test_allowmarker.py`: every commit on `main` after `a033f023` up to and
      including the commit that lands this pointer.
      *Intent record:*
      [`../210-instruments-open-features/590-publishscan-keeps-its-own-ignore-loader.md`](../210-instruments-open-features/590-publishscan-keeps-its-own-ignore-loader.md).
      *Claimed 2026-12-13T03:04Z* for the cold pass, in the principal's drain of 2026-12-13 (his words,
      verbatim: *"If we have a working and safe path to use API and/or batch API, there are any
      reviews that are suitable without reducing the integrity or quality of reviews. You can do
      those reviews using Batch and API from now for at least 100 dollars of API credit"*), which
      is the approval this item waits for. Orchestrator: headless session
      5b28b7e2-7e30-40ee-8b13-a41747fba4a1 (Opus 5.5, a rule-4 off-tier orchestrator; it holds the
      context partition, forms no finding and writes no severity), started by drain session
      0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5), which wrote no brief and no delta. Reviewer:
      one Fable subagent, the newest version (exact model id in the verdict, as it reports it).
      Held sibling: already outside the tree, as the brief says; released after act 1 is committed.
      - [x] **Review:** brief [`2026-11-29-1954-publishscan-loader-fold-cold.md`](../../reviews/2026-11-29-1954-publishscan-loader-fold-cold.md) — PASS RAN.
        Folded 2026-12-13T03:35Z. Fable reviewer (`claude-fable-5-2`, as it reports), orchestrated by
        headless session 5b28b7e2, started by drain session 0c4e71bc; act 1 committed (`eb2e95b7`)
        before the sibling opened. Lane: API credit; the pass used in-repo reads and offline tests
        and scanners only. No tool call refused.
      🎯 **Owed: the principal's rulings on `PF1`–`PF10`** (rule 3: `allowmarker` and `publishscan`
      are doctrine by function, so every finding is his; nothing applied). **Verdict:
      PASS-WITH-FINDINGS, 0 MAJOR, 0 MODERATE, 6 minor, 4 notes.** No MAJOR stands: about 321,000
      generated cases and 114 command-line runs found `publishscan` and every other scanner read
      their ignore files as before the fold. The minors, as the reviewer put them: `PF1` no test
      can see the case-sensitive match lost on a POSIX host; `PF2` the `file_only` docstring says
      only a regular file counts, but a symlink to one is followed; `PF3` `tools/README.md`'s
      ignore-file paragraph describes a grammar `.publishscanignore` does not follow; `PF4` a
      `review-by` date in `.publishscanignore` is never reported, and nothing says whether that is
      meant; `PF5` `same_line_reason` without `refuse_glued_hash` reads `a#b.md # r` as the glob
      `a` (no caller uses it, no test covers it); `PF6` `strip_controls` claims more than C0 and
      DEL protect (the set itself is as ruled, C1F3/PA4). Notes `PF7`–`PF10` are information, in
      the verdict's follow-up checklist. Routing: one grouped ask to him, `PF4` first (the one
      that needs his ruling, not just a wording fix); fixes, once ruled, go to a build session that
      is not an author (f8dd3843 and what it started).
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): PF1 — a test folds case the way
        Windows does and shows `publishscan` still matches case-sensitively; dropping
        `case_sensitive=True` now fails it. PF2 — `file_only`'s docstring says a symlink to a
        file counts, and a test pins it. PF3 — `tools/README.md`'s ignore-file paragraph says
        how `.publishscanignore` is read differently, and the `publishscan` section says the
        reason sits on the glob's own line. PF5 — `same_line_reason`'s docstring says it does
        not refuse a glued `#` alone, a test pins `a#b.md # r` reading as `a`, and the module
        docstring no longer claims every combination is pinned. PF6 — `strip_controls` and
        `publishscan._strip_controls` state the set (C0 and DEL only, narrower than
        `floor.py`'s) and name `report.broken` as what strips C1 and bidi on the error path.
        PF4 is a choice, not built. No re-check owed: the pass returned no MAJOR
        (`320/1290`).
      - **Briefed 2027-01-02 UTC, NOT run:** the full re-run of this subject at "high" effort is
        `160/2260`
        ([`2027-01-02-0447-full-rerun-publishscan-and-its-ignore-loader-cold.md`](../../reviews/2027-01-02-0447-full-rerun-publishscan-and-its-ignore-loader-cold.md)),
        and it confirms the repairs above. `PF4` stays his to rule on.
