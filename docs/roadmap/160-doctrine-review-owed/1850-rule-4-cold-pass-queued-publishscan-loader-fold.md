- [~] **Rule-4 cold pass queued: `publishscan`'s ignore loader folded into `allowmarker` (`210/590`).** The authoring session (f8dd3843,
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
      - [~] **Review:** brief [`2026-11-29-1954-publishscan-loader-fold-cold.md`](../../reviews/2026-11-29-1954-publishscan-loader-fold-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by a subagent worker of headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d
        for the 2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
