- [~] ⏳ **Rule-4 cold pass queued: leakscan's G3 reads Office and PDF
      metadata, warning until 2027-01-18 (`115/390`).** The authoring session
      (queue run 78ca9153, Opus 5.5, principal-opened, 2026-11-16 UTC, which
      dispatched the worker that wrote it) queues this and does not take it.
      Built on the principal's answer *"Build the reader"*, whose option named
      this review.
      🔒 CLAIMED 2026-11-29T21:59Z by headless orchestrator session 65cffc88 (Opus 5.5, a rule-4 off-tier
      orchestrator: it holds the context partition, forms no finding and writes no
      severity), started by drain session 90038f6a under the principal's weekly drain order of
      2026-11-30 NZDT: approved by the principal for this drain (the words are in the drain's
      private record). That order is the approval of Fable this item waits for, and the drain is
      the lane the *"API credit if parity"* pick sends a pass to. Reviewer: a fresh Fable
      session, tier checked at selection; not started or instructed by any barred session
      (8a554ca5 and its workers; 78ca9153 and everything it started; 08cd3b95; c7a1e36e).
      Sibling held out of the tree until act 1 is committed.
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
