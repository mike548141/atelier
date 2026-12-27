- [~] ⏳ **Rule-4 cold pass queued: leakscan's G3 reads Office and PDF
      metadata, warning until 2027-01-18 (`115/390`).** The authoring session
      (queue run 78ca9153, Opus 5.5, principal-opened, 2026-11-16 UTC, which
      dispatched the worker that wrote it) queues this and does not take it.
      Built on the principal's answer *"Build the reader"*, whose option named
      this review.
      Claim of 2026-11-29T21:59Z released 2026-12-06 by drain session c0427b32: that pass's reviewer did start-up only and its log was withdrawn (the drain's private record); owed again.
      *Tier:* Fable, the principal-named review tier, checked at selection; the
      pass waits for his explicit permission for Fable work.
      *Pass type:* cold pass on a blocking guard's new read surface, per
      `method/REVIEW.md` rule 4: it parses untrusted zip, XML and PDF bytes,
      and children run it at `@main`.
      *Delta, scoped to paths:* `tools/leakscan.py` (the *G3 documents* block),
      `tools/test_leakscan.py`, `tools/test_report.py`, `tools/README.md`: the
      commit that closes `115/390`, on `main`.
      *What to test hardest:* the parsers' bounds (zip directory checked
      before `zipfile` opens it, 1 MiB per part, DOCTYPE and entities refused,
      PDF read in 1 MiB windows under a 64 MiB inflation cap; unreadable reads
      `unknown`, never clean); that nothing new blocks before
      `DOCUMENT_UNTIL`, 2027-01-18; the estate probe (no sibling's blocking
      findings or exit code changed; 53 new warnings in 3 siblings); two
      open choices: Office and PDF Info fields gate only where they name a
      person or organisation while PDF XMP gates every field, and the reader
      is about 700 lines against the 300–450 estimate.
      *Approval:* the principal, 2026-11-17 UTC, through the device at the
      authoring run's close, his pick verbatim: *"API credit if parity"*
      (option text: *"Run them on the API credit lane where a pass can match
      laptop quality; any that can't wait for the drain."*). So: on the API
      credit only, where the pass reaches laptop parity; a pass that cannot
      waits for his next weekly drain. The authoring run (78ca9153) neither
      briefs nor starts it.
      - [ ] ⏳ **Review:** brief [`2026-11-29-1947-office-pdf-metadata-reader-cold.md`](../../reviews/2026-11-29-1947-office-pdf-metadata-reader-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by a subagent worker of headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d
        for the 2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - [~] **Claimed 2026-12-27T16:02Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session 406637a6, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (8a554ca5, 78ca9153, 08cd3b95, c7a1e36e). Reviewer: one fresh Fable
        subagent (the newest version; its exact model id goes in the verdict as it reports it).
        The held sibling is outside the repo (it was never committed) and is released only after
        act 1 is committed.
