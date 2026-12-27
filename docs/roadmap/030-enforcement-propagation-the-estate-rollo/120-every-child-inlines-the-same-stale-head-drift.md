- [x] **Every child inlines the same stale-`HEAD` drift bullet — a fleet
      sweep is owed.** The defect sits in the canonical floor region, so every
      repo that inlined that region carries it: `ros`, `tiki`, `docker-heap`,
      `shed`, and the rest of the thirteen. Each is one stale local checkout
      away from a doctrine check that reports clean while the house doctrine
      moves underneath it. The staler the checkout, the quieter the check —
      the wrong direction for a guard, since the case it most needs to catch
      is the one it most reliably misses. Sequence: fix the canonical region
      first (the item above), then apply at each child's next pin bump, the
      cadence the floor-template rollout already uses. `floorfleet` holds the
      child list, so the sweep's scope needs no fresh survey. Worth checking
      at the same time whether a child's pin can be *ahead* of its local
      atelier checkout, which is the exact state faves was left in before the
      pull. Raised by Mike, 2026-08-16, from a faves session's pin bump.
      ✅ **Closed 2026-12-27** (queue run 79165f65). The sweep is complete. Read
      2026-12-27, of 25 repos that pin atelier, 24 carry a stamped floor block whose
      drift command fetches first and then reads `<SHA>..origin/main`; the one
      without is archived. One child still prints the old `<SHA>..HEAD` form, in its
      account of this very defect. The side question answers itself: the fetch means
      a pin ahead of the local checkout no longer matters, because the checkout's
      branch is not what is read.
