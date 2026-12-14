- [x] **Propagate the widened apex floor to the fleet children** — the remaining
  half (the in-repo restatement sweep is DONE, `a4740c4`, →
  [`../990-done-before-the-split/README.md`](../990-done-before-the-split/README.md)). Each child copies the floor block
  statically, so they adopt the
  three-element floor + honesty-precondition clause at their next pin bump /
  harvest, per-child commits. **Ungated 2026-07-23** (apex cycle closed on Mike's
  AWA accept-all). The canonical child floor block now lives at
  `docs/build/templates/CLAUDE.md` (byte-identical to PROPAGATION's inlined
  block) — children align to it. Pairs naturally with the `floor.yml`
  cold-content gate + `pull_request`-trigger adoption already queued below (same
  pin-bump lane). The 2026-08-15 Laws removal rides this same lane: the
  canonical floor block no longer carries a Laws sentence, so children shed
  it at the same alignment.

      ✅ **Closed 2026-12-14 (queue run 4817868d).** Checked at each child's `origin` head:
      every live child carries the three-element floor and the adaptation clause, and none
      carries a Laws sentence. The one repo still on the old text is archived and takes no
      commits.
