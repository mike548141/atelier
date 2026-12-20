- [ ] ⏳ **Rule-4 cold re-check queued: `pointerscan` asks for a recognised fixed bound
      (`MB1`), and finds a briefed pass by its file (`BV1`, `RB1`).** Authored 2026-12-14 by
      queue run 4817868d (Opus 5.5 orchestrating a Sonnet 5.5 worker), which queues this and
      neither briefs nor takes it. Owed reviews run in the next drain.
      *Scope:* one pass, scoped to the two fixes (`method/REVIEW.md` § *When a finding is
      fixed before use, and when fixes earn a re-check*).
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/pointerscan.py`, `tools/reviewscan.py`,
      `tools/test_pointerscan.py`, `tools/README.md`, `docs/method/REVIEW.md` rule 4: the
      commits that fix `MB1` and `BV1`, up to and including the commit that lands this
      pointer. Widened 2026-12-14: also `docs/method/REVIEW.md`'s *One list, assembled*
      paragraph, in the commit that closes `200/060`; the script it names is `160/2190`.
      *Intent records:* [`1930-rule-4-cold-pass-queued-pointer-bound-names-no-symbolic-ref.md`](1930-rule-4-cold-pass-queued-pointer-bound-names-no-symbolic-ref.md) and [`2080-rule-4-second-full-cold-pass-queued-the-review-bar.md`](2080-rule-4-second-full-cold-pass-queued-the-review-bar.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md`](../../reviews/2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `4b11d85a`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        One pass for the re-check `160/1930` and `160/2080` owe. Queued, waiting on the
        principal's approval of the review tier; the held sibling is outside the tree.
