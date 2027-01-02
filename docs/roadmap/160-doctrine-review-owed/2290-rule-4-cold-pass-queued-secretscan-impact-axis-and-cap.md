- [ ] ⏳ **Rule-4 cold pass queued: `secretscan` weighs what a credential opens (`020/140` E6d), and names every blocking finding past its cap (`320/1210`).**
      Authored 2026-12-27 UTC by queue run 79165f65 (Opus 5.6 orchestrating Opus 5.6
      workers), which queues this and neither briefs nor takes it.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/impact.py`, `tools/secretscan.py`, the `impact`
      parts of `tools/floor.py`, their tests, and the *Impact* text in
      `tools/README.md`, `docs/method/SECRETS.md`, `docs/method/GUARDS.md` and
      `docs/build/REPO-STANDARD.md`: the commits that build `020/140` E6d and close
      `320/1210`.
      *Intent record:* the two items, and the bar's three answers here.
      - What rests on it: the credential gate of every repo, on the commit and in CI.
      - Worst failure: a finding that blocked now only reports, or a declaration that
        looks live and matches nothing.
      - Why it would not surface: both print a clean line; the probe of 25 repos covers
        only repos that declare nothing.
      - **Brief WRITTEN 2027-01-02 UTC, review NOT run; waiting on the principal's approval of the
        review tier:**
        [`2027-01-02-0930-secretscan-impact-axis-cap-and-exempt-key-fixes-cold.md`](../../reviews/2027-01-02-0930-secretscan-impact-axis-cap-and-exempt-key-fixes-cold.md),
        finding prefix `SI`. It judges the impact axis, the cap and the exempt-file key reader as
        they stand at `17e147fc`. Its held-back sibling is user-local, outside the repo, every
        worktree and every scratchpad. Written by headless Opus 5.6 brief-writer `b7c657f2`,
        started by a fleet health sweep (orchestrator session
        c569bb71-4321-4a72-949f-63b12b8cb34e). Neither may run it, nor may any session that wrote
        part of the subject.
        - It names the reviewer's effort as `high` and gives the command that reads it back from
          the reviewer's transcript. A verdict at any other effort is not accepted.
        - `160/1040`'s owed re-check joins it: that item's `XK1` and `XK2`, and its other repairs,
          are confirmed in act 2. One pass, one verdict.
      - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: secretscan weighing what a credential opens, with XK1 and XK2
        - Commitment: the credential gate of every repo
        - Worst failure: a live key is let through with a clean line
        - Why the floor misses it: both halves print clean, and the probed repos declare
          nothing
