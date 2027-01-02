- [ ] ⏳ **Rule-4 cold re-check queued: `ccapple whatsapp` tells group senders apart and
      marks a name its owner chose (`160/2020` `WZ1`).**
      Authored 2027-01-02 UTC by queue run 94708ddd (Opus 5.6 orchestrating an Opus 5.6
      worker), which queues this and neither briefs nor takes it. Owed reviews run in the
      next drain.
      *Scope:* one pass, scoped to the fixes (`method/REVIEW.md` § *When a finding is fixed
      before use, and when fixes earn a re-check*): `WZ1` first, then the other repairs
      recorded on `160/2020`.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccapple`, `instruments/test_ccapple.py`,
      `instruments/man/ccapple.1`, `instruments/README.md`: the commits that record the
      repairs on `160/2020`, up to and including the commit that lands this pointer.
      *Intent record:*
      [`2020-rule-4-cold-pass-queued-ccapple-whatsapp-and-the-port.md`](2020-rule-4-cold-pass-queued-ccapple-whatsapp-and-the-port.md).
  - **Review bar:** owed · 2027-01-02 · by 94708ddd · at 57f317a1
    - Covers: the WZ1 fix and the repairs landed with it
    - Commitment: a session trusts who said what in other people's messages
    - Worst failure: words are put in the wrong person's mouth because the store is not laid
      out as believed
    - Why the floor misses it: the test stores are built from the review's counts and not
      from a live read, and a wrong name looks like an ordinary message
