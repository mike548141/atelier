# 2026-12-01 11:05 UTC — ccrepo's Actual column filed for the board

**Session:** `3ab245fa` (messaging name `atelier-57`), Claude Opus 5.5, principal-opened.
No worker, no Fable model, no review.

## What was done

- The principal pasted a whole-range `ccrepo` run and asked that its Actual column show
  real spend; mid-turn he asked for it on the board. Filed as **`210/770`** (`cee67879`)
  with four causes read from `instruments/ccrepo` (`actualFor`, `loadBilling`,
  `reconcileSpend`), one open question on the split basis, a shape and a done-when.
  No code was changed.
- Amounts stayed out of the public item. The measurement was read against the
  operator's private billing config and receipts ledger.

## Left open

- `210/770` itself: unclaimed, `[M][tool]`, feeds `440/010`.
