- [ ] ⏳ **Rule-4 cold pass queued: whether a review is owed is answered once, before a brief (`460/110`).**
      Authored 2027-01-02 UTC by a private child's session c569bb71 (Opus 5.6), which
      queues this and neither briefs nor takes it.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/reviewbar.py` and its test, the guard in
      `instruments/ccfleet` and its tests, `docs/method/REVIEW.md` § *Whether work earns a
      review at all* (*Answered once*) and the re-check paragraph, `skills/review/plan.md`,
      `skills/review/brief.md`, `skills/review/run.md`, `skills/fleet/briefs.md` and
      `skills/fleet/brief-prompt.md`: the commits that close `460/110`.
      *Intent record:* [`460/110`](../460-the-bar-before-a-fable-review-is-ordered-mike-comm/110-answer-the-bar-once-before-a-brief.md).
  - **Review bar:** owed · 2027-01-02 · by c569bb71 · at d5383735
    - Covers: the bar's one recorded answer, its tool, the ccfleet guard and the rules that
      use them
    - Commitment: every repo decides from this whether any review runs at all
    - Worst failure: work that needed a review is recorded as not owed, once, and no later
      session may look again
    - Why the floor misses it: a review that never runs leaves no trace, and the tests check
      that an answer exists, never that it is right
