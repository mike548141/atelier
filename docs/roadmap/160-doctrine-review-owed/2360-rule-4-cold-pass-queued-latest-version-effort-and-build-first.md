- [ ] ⏳ **Rule-4 cold pass queued: every seat uses the latest version of its model, advice on
      effort, and building before the review when the direction is clear (`320/1280`,
      `320/1270`, `460/100`).** Authored 2027-01-02 UTC by queue run 94708ddd (Opus 5.6
      orchestrating an Opus 5.6 worker), which queues this and neither briefs nor takes it.
      Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/ECONOMICS.md`, `CHANGELOG.md`: the commits that
      record the writing on `320/1270` and `320/1280`, up to and including the commit that
      lands this pointer.
      *To be widened:* the half in `docs/method/REVIEW.md` (`460/100`, and `320/1200` part 1) is
      written and waits on a branch until the review drain that reads that file has ended.
      It joins this delta when it lands, so brief this only after that.
      *Intent record:*
      [`../460-the-bar-before-a-fable-review-is-ordered-mike-comm/100-build-without-waiting-when-the-direction-is-clear.md`](../460-the-bar-before-a-fable-review-is-ordered-mike-comm/100-build-without-waiting-when-the-direction-is-clear.md).
  - **Review bar:** owed · 2027-01-02 · by 94708ddd · at 6dee59fb
    - Covers: the rules on latest version, effort and building before the review
    - Commitment: when every session builds, and which model and effort it uses
    - Worst failure: an unclear direction is called clear and the wrong thing is built, or
      harmful work goes live on weak advice
    - Why the floor misses it: no check reads meaning, and a wrongly clear build looks like
      normal progress
