- [ ] ⏳ **Rule-4 cold re-check queued: `leakscan` reads every PDF and every revision, bounds
      what a document costs, and skips only a real browser version (`160/1600` `DR1` to
      `DR3`, `160/1640` `UA1` and `UA4`).**
      Authored 2027-01-02 UTC by queue run 94708ddd (Opus 5.6 orchestrating an Opus 5.6
      worker), which queues this and neither briefs nor takes it. Owed reviews run in the
      next drain.
      *Scope:* one pass, scoped to the fixes (`method/REVIEW.md` § *When a finding is fixed
      before use, and when fixes earn a re-check*): the five serious fixes first, then the
      other repairs recorded on `160/1600` and `160/1640`, which rewrote the same code.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/leakscan.py`, `tools/test_leakscan.py`,
      `tools/board.py`, `tools/test_board.py`, `tools/test_scanner_rules.py`,
      `tools/README.md`: the commits that record the repairs on `160/1600` and `160/1640`,
      up to and including the commit that lands this pointer.
      *Intent record:*
      [`1600-rule-4-cold-pass-queued-office-pdf-metadata-reader.md`](1600-rule-4-cold-pass-queued-office-pdf-metadata-reader.md).
  - **Review bar:** owed · 2027-01-02 · by 94708ddd · at 5360af55
    - Covers: the DR1 to DR3, UA1 and UA4 fixes and the repairs landed with them
    - Commitment: every repo's check that no name, address or document author is published
    - Worst failure: a document or an address still reads as clean and is published, or a
      false block stops many repos at once
    - Why the floor misses it: a miss prints the same clean line, the fixtures are ones the
      builder made, and few repos track documents
