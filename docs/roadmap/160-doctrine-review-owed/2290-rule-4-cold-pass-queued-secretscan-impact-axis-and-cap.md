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
