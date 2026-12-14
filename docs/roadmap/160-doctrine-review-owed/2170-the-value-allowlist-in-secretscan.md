- [ ] ⏳ **Rule-4 cold pass queued: `.secretscanvalues`, the digest that vouches for
      one value in `secretscan` (`320/140`).** Authored 2026-12-14 by queue run
      4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which queues this and
      neither briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/secretscan.py`, `tools/allowmarker.py`,
      `tools/floor.py`, `tools/test_secretscan.py`, `tools/test_allowmarker.py`,
      `docs/method/GUARDS.md`: the commit that builds `320/140`, up to and
      including the commit that lands this pointer.
      *Intent record:* [`140-secretscan-has-no-suppression-unit-for-generated-json.md`](../320-child-filed-findings-via-pointing-up/140-secretscan-has-no-suppression-unit-for-generated-json.md).
