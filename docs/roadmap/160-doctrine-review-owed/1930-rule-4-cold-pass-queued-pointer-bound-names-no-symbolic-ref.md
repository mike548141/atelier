- [ ] ⏳ **Rule-4 cold pass queued: a pointer spells its upper bound as the commit that
      lands it, and `pointerscan` flags a symbolic one (`320/420` part (b)).** The
      authoring session (4c77ea94, `atelier-73`, Opus 5.5, principal-opened by
      `/atelier:work run`, whose Sonnet worker wrote it) queues this and neither briefs nor
      takes it.
      *Tier:* Fable, the principal-named review tier, checked at selection; it runs only on
      his approval (the general Fable hold), at the next drain by default (`460/060`).
      *Pass type:* code and doctrine, per `method/REVIEW.md` rule 4: a sentence in rule 4
      and a grammar check on every queued pointer.
      *Delta, scoped to paths:* `docs/method/REVIEW.md`, `tools/pointerscan.py`,
      `tools/test_pointerscan.py`, `tools/README.md`, `CHANGELOG.md`: every commit on
      `main` after `3899e84a` up to and including the commit that lands this pointer.
      *Its own pass, not a widening of `160/1460`:* that pass shares `REVIEW.md` but has a
      different subject (a verdict records its method) and the principal's own terms for
      it (briefed by the next session, run at his next drain), so it is not widened.
      *Intent record:*
      [`../320-child-filed-findings-via-pointing-up/420-a-queued-review-pointer-may-name-a-moving-bound.md`](../320-child-filed-findings-via-pointing-up/420-a-queued-review-pointer-may-name-a-moving-bound.md).
      - [ ] ⏳ **Review:** brief [`2026-11-29-1930-pointer-bound-no-symbolic-ref-cold.md`](../../reviews/2026-11-29-1930-pointer-bound-no-symbolic-ref-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
