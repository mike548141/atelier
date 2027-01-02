- [ ] ⏳ **Rule-4 cold re-check queued: `sessionguard`: a refusal once decided cannot be
      undone (`160/2160` `KN1`).**
      Authored 2027-01-02 UTC by queue run 94708ddd (Opus 5.6 orchestrating an Opus 5.6
      worker), which queues this and neither briefs nor takes it. Owed reviews run in the
      next drain.
      *Scope:* one pass, scoped to the fixes (`method/REVIEW.md` § *When a finding is fixed
      before use, and when fixes earn a re-check*): `KN1` first, then the other repairs
      recorded on `160/2160`. The guard stays off until this pass has run: switching it on
      is the principal's, and he has said after its review.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/sessionguard.py`, `tools/guardengine.py`,
      `tools/guardstate.py`, `tools/test_sessionguard.py`, `tools/README.md`: the commits
      that record the repairs on `160/2160`, up to and including the commit that lands this
      pointer.
      *To be widened:* three more repairs, in `tools/commandwords.py` and
      `tools/modelguard.py`, are built and wait on a branch for `160/2250` to run. They join
      this delta when they land.
      *Intent record:*
      [`2160-rule-4-cold-pass-queued-session-guard-first-slice.md`](2160-rule-4-cold-pass-queued-session-guard-first-slice.md).
  - **Review bar:** owed · 2027-01-02 · by 94708ddd · at 67865d1d
    - Covers: the KN1 fix and the repairs landed with it
    - Commitment: every session's shell commands rest on this guard once it is switched on
    - Worst failure: a kill by name runs and ends every session while everyone believes they
      are protected
    - Why the floor misses it: the tests and the replay hold shapes already seen, a missed
      kill looks like any other call, and no test opens the real dialog
