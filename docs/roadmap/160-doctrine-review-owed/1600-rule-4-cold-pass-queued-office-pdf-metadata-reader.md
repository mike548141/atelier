- [ ] 🎯 **Rule-4 cold pass queued: leakscan's G3 reads Office and PDF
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
      - [x] **Review:** brief [`2026-11-29-1947-office-pdf-metadata-reader-cold.md`](../../reviews/2026-11-29-1947-office-pdf-metadata-reader-cold.md) — PASS RAN 2026-12-27, folded.
        Briefed 2026-11-29 by a subagent worker of headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d
        for the 2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - [x] **Claimed 2026-12-27T16:02Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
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
        Claim spent at the fold.
      🎯 **PASS RAN 2026-12-27 (Fable reviewer, `claude-fable-5-2`; headless orchestrator 406637a6,
      Opus 5.5, off-tier, formed no finding): Not ready to use (FAIL), 17 findings: 3 MAJOR,
      5 MODERATE, 5 minor, 4 notes (`DR1`–`DR17`; `DR17` formed at reconcile).** Act 1
      `d13f8575`; no act-1 finding withdrawn or re-rated at reconcile; sibling and the
      reviewer's log folded into the verdict.
      *Standing MAJORs:* `DR1`, a PDF with no NUL byte in its first 8 KiB is judged text and never
      reaches the reader, so a PDF with an `/Author` scans clean (reproduced; one of the estate's
      27 tracked PDFs is in that state today); `DR2`, the Info dictionary is read from one
      revision only, so an author removed by an incremental save still sits in the bytes and reads
      clean (reproduced; no live instance today); `DR3`, a zip part compressed with bzip2, LZMA or
      zstd is inflated without limit (reproduced: a 503-byte file took peak memory from about
      22 MiB to 153 MiB).
      *Mike's to rule (rule 3, doctrine by function; all 17, nothing applied):* MAJOR `DR1`
      (counsel: dispatch the reader on magic bytes before the NUL test, both planes), `DR2`
      (counsel: gate the union of every revision's Info; say stripping must rewrite the file),
      `DR3` (counsel: refuse any member not stored or deflate before opening it, with a test per
      method); MODERATE `DR4` (a Zip64 locator hidden behind a full-length archive comment
      bypasses both zip caps), `DR5` (the caps bound bytes, not work: a 3.4 KiB PDF cost 68 s of
      CPU), `DR6` (PDF forms the signature search misses read as clean, not `unknown`), `DR8`
      (23 single-change mutants survive the suite, the fail-closed branch and all three XML
      refusals among them), `DR17` (Office body text, the census's rank-1 item, is not read and
      no record says it was cut); minor `DR7` (control bytes from a member name reach the
      terminal), `DR9` (contract text stronger than the code; two stale texts), `DR10` (no
      CHANGELOG entry for the landing), `DR11` (person-naming carriers neither read nor named as
      unseen), `DR12` (zip structure variants that read clean); notes `DR13` (the gating line
      differs by carrier: XMP gates every field, Info and Office only people fields), `DR14`
      (about 660 lines against 300–450, never put to him), `DR15` (the estate figure's counting
      unit was unstated; re-derived at reconcile), `DR16` (caps and field lists restated by
      value).
      *Routing:* fixes, if he rules them, go to a build session that wrote none of this pass or
      the delta; fixed MAJORs `DR1`–`DR3` earn one re-check scoped to their fixes under
      `REVIEW.md` § *When a finding is fixed before use, and when fixes earn a re-check*. The
      principal's ask is owed: one plain briefing over the 17, the three MAJORs first, with the
      verdict's counsel as the recommendation, and `DR17` with `DR13` put as one question (is
      metadata-only what he chose, and where the gating line sits); the pass does not wait on it.
      - Correction, 2026-12-27 UTC, queue run 79165f65: the title and pointer say this reader
        warns until 2027-01-18. It has **blocked since 2026-11-20**, on his answer *"Move both
        to blocking from today"* (`115/480`; `DOCUMENT_UNTIL` in `tools/leakscan.py`). So `DR1`
        to `DR3` are faults in a check that is live.
      - **Repaired 2027-01-02 UTC (queue run 94708ddd, worker, Opus 5.6), in `tools/leakscan.py`,
        `tools/test_leakscan.py` and `tools/README.md`.** Each finding was shown on the old code first,
        and each repair was removed in turn to see a test fail.
        `DR1` a PDF is known by its header on both planes, NUL byte or none, and its text lines are
        still scanned. `DR2` every copy of the Info dictionary is read and the set is their union; the
        report and README say that stripping means writing the whole file out. `DR3` only a stored or
        deflated zip member is opened. `DR4` the Zip64 locator is read from the file and the
        directory's entries are counted. `DR5` each stream, copy and packet is worked once, with
        budgets for parsing, XML elements and text; no clock deadline, because a busy machine would
        then give a different verdict. The 68 s file takes 0.05 s; the worst shape found, about 9 s.
        `DR6` what is seen and not read is `unknown`; strings an Info value refers to are followed,
        because macOS writes them so and `unknown` would have stopped every such PDF. `DR7` a part's
        name is printed without controls. `DR8` a test per cap, refusal and fail-closed branch.
        `DR9` texts corrected, here and in `115/390`. `DR10` the changelog entry goes in at this
        landing. `DR11` the unread carriers are named. `DR12` every content-types part, either slash,
        a leading slash, bytes before the zip, and an end record inside another's comment.
        `DR15` the counting unit is stated. `DR16` a test ties the README's figures to the code.
        *Left, the principal's to choose:* `DR13` and `DR17`; in `DR11`, reading a PDF comment's author;
        in `DR12`, `unknown` for an Office file with no properties part. `DR14` needs nothing.
        *Newly stopped:* read-only over 31 repos with each one's floor arguments, 1 goes from passing
        to blocked (`binary-metadata`, `binary-unlisted` and `email`, one each), on two PDFs the old
        reader passed in silence: so `DR1` and `DR6` each had a live instance.
      - The re-check of these fixes is `160/2330`. The bar, asked of the fixes:
        - Commitment: every repo's check that no name, address or document author is
          published.
        - Worst failure: a document or an address still reads as clean and is published, or
          a false block stops many repos at once.
        - Why the floor misses it: a miss prints the same clean line, the fixtures are ones
          the builder made, and few repos track documents.
