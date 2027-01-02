- [ ] 🎯 **Rule-4 cold pass queued: the generated board index becomes a
      summary table and the unfinished items only, with a dated grace for
      the previous form (`010/210`).** A generator change that every child
      runs from `main`, behind a check that blocks. Built by a worker of an
      orchestrated run (Opus 5.5, principal-opened, 2026-11-20 UTC), which
      queues this and does not take it or brief it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code and doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/board.py`, `tools/test_board.py`,
      `tools/README.md`, `docs/roadmap/README.md` (the new index paragraph
      and the review-queue sentence), `docs/method/RECORD.md` (§ *The
      roadmap*), `CHANGELOG.md`, and the regenerated `docs/ROADMAP.md`: the
      commit that closes `010/210`, on `main`.
      *What to test hardest:* what counts as unfinished (a `[x]` line still
      carrying `⏳` stays listed); the four summary counts against the item
      files; that the grace accepts only this board's own full form and ends
      on its date on both planes; and every reader of the index named in the
      intent record.
      *Finding prefix:* `BI` (no `BI1` under `docs/reviews/` or
      `docs/roadmap/` on 2026-11-20).
      *Intent records:*
      [`../010-board-store-migration-per-item-files-mik/210-the-index-lists-every-finished-item.md`](../010-board-store-migration-per-item-files-mik/210-the-index-lists-every-finished-item.md),
      [`../010-board-store-migration-per-item-files-mik/250-remove-the-full-form-index-grace-after-its-date.md`](../010-board-store-migration-per-item-files-mik/250-remove-the-full-form-index-grace-after-its-date.md).
      No brief yet: a brief-writer this run did not start writes it. **Drain
      priority: not set by the principal; this run suggests medium.**
      *Claimed 2026-12-13T05:26Z* for the cold pass, in the principal's drain of 2026-12-13 (his words,
      verbatim: *"If we have a working and safe path to use API and/or batch API, there are any
      reviews that are suitable without reducing the integrity or quality of reviews. You can do
      those reviews using Batch and API from now for at least 100 dollars of API credit"*), which
      is the approval this item waits for. Orchestrator: headless session
      fde4bcf3-5a57-43ab-86c5-a13350bca848 (Opus 5.5, a rule-4 off-tier orchestrator; it holds the
      context partition, forms no finding and writes no severity), started by drain session
      0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5), which wrote no brief and no delta. Neither
      is on the brief's barred list. Reviewer: one Fable subagent, the newest version (exact model
      id in the verdict, as it reports it). Held sibling: already outside the tree, never
      committed; released after act 1 is committed.
      - [x] **Review:** brief [`2026-11-29-1925-board-index-summary-open-only-cold.md`](../../reviews/2026-11-29-1925-board-index-summary-open-only-cold.md) — PASS RAN 2026-12-13, folded.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      🎯 **PASS RAN 2026-12-13 (Fable reviewer, `claude-fable-5-2`; headless orchestrator
      fde4bcf3-5a57-43ab-86c5-a13350bca848, Opus 5.5, off-tier, formed no finding):
      PASS-WITH-FINDINGS, 8 findings: 0 MAJOR, 2 MINOR, 6 NOTE (`BI1`–`BI8`).** Act 1
      `1aa9fc74`; sibling and the reviewer's log folded into the verdict.
      *Standing MAJOR:* none.
      *Mike's to rule (rule 3; all 8, nothing applied):* MINOR `BI1` (the review count and the
      listing rule read the queued glyph anywhere on line one, so two items whose titles mention
      it are counted: 30 against 28 by `pointerscan`'s state rule; the fix also sweeps
      `ccclose`), `BI2` (a `[x]` line with the glyph is "unfinished" to the board and "done" to
      the guard; overlaps open item `130/040`); NOTE `BI3` (the claim step for a pass drops the
      glyph, so the count falls while a pass runs, against the legend), `BI4` ("they overlap Open
      and Claimed" is not true of every listed item), `BI5` (the table-cell encoder covers three
      characters; hygiene, no trust boundary crossed), `BI6` (the changelog's line counts are two
      out at their own commit), `BI7` ("one click from its section's narrative" is loose), `BI8`
      (hook and CI planes can run two tool versions during a dated grace; for the next generator
      change, formed at reconcile).
      *Routing:* no MAJOR, so no re-check is owed. Fixes, if he rules them, go to a build session
      that wrote none of this pass; `BI3` is the drain's claim step, not the generator. The
      principal's ask is owed: one plain briefing over the 8, MINOR first, with the verdict's
      counsel as the recommendation; the pass does not wait on it.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): BI3 — the review
        orchestrator's claim step keeps any `⏳` on the state line (`[~] ⏳`), as the legend
        says; BI4, legend half — `roadmap/README.md` says an item in the glyph columns may
        also count under open or claimed, or neither; BI6 — the docstring drops the line
        count and the CHANGELOG reads 818 to 472; BI7 — the legend, its template and the
        docstring say "in its section's folder". No re-check owed: the pass returned no
        MAJOR (`320/1290`).
      - BI4, generated half, not built 2026-12-20: changing the index's summary sentence
        makes every committed index stale; 23 of 24 child repos carry it and would newly
        fail `board --check` until rebuilt, so it needs a grace whose date is his.
      - BI5 not built 2026-12-20: stripping backticks and encoding a backslash in a table
        cell changes the rendered index of 3 of 24 child repos, which would newly fail
        `board --check` (probe by exit code, CI plane); it needs a grace whose date is his.
      - BI8 is a choice (420/060); BI1 and BI2 were already fixed or moot.
