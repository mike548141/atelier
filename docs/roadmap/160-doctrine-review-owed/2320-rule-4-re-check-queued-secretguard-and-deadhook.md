- [ ] ⏳ **Rule-4 cold re-check queued: `secretguard` excuses only the read a count belongs
      to, and `deadhook --status` reads the hook it vouches for (`160/1620` `SG1`, `SG2`).**
      Authored 2027-01-02 UTC by queue run 94708ddd (Opus 5.6 orchestrating an Opus 5.6
      worker), which queues this and neither briefs nor takes it. Owed reviews run in the
      next drain.
      *Scope:* one pass, scoped to the fixes (`method/REVIEW.md` § *When a finding is fixed
      before use, and when fixes earn a re-check*): `SG1` and `SG2` first, then the other
      repairs recorded on `160/1620` and `160/2090`, which rewrote the same code.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/secretguard.py`, `tools/test_secretguard.py`,
      `tools/deadhook.py`, `tools/test_deadhook.py`, `tools/stashscan.py`,
      `tools/test_stashscan.py`, `tools/treeline.py`, `tools/test_treeline.py`,
      `tools/README.md`: the commits that record the repairs on `160/1620` and `160/2090`,
      up to and including the commit that lands this pointer.
      *Live:* `secretguard` is wired for every session, so these fixes are in use before
      this pass runs. A read it refused before is still refused, by replay of past commands,
      so waiting would leave the worse version in force.
      *Intent record:*
      [`1620-rule-4-cold-pass-queued-secretguard-deadhook-stashscan-treeline-pins-floor.md`](1620-rule-4-cold-pass-queued-secretguard-deadhook-stashscan-treeline-pins-floor.md).
  - **Review bar:** owed · 2027-01-02 · by 94708ddd · at 45a20746
    - Covers: the SG1 and SG2 fixes and the repairs landed with them
    - Commitment: every session's belief that reading a secret file is refused, and the
      proof that commits are scanned
    - Worst failure: a read that is excused or not recognised prints a credential into a
      kept transcript
    - Why the floor misses it: a miss is silent, the tests hold only shapes someone thought
      of, and real commands rarely name a secret file
