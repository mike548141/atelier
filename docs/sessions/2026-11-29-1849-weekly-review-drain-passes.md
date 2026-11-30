# 2026-11-29 18:49 UTC: weekly review drain, the passes run here

A weekly review drain, ordered by the principal (`/atelier:review run`), run from the
estate root by session `3df9970b` (Opus 5.5; ccfleet drivers A and B). This file is
`run.md` § *Close* step 1 for this repo. The drain's full record is in the estate root.

Every pass below ran claim, act 1, act 2 and the fold on main, and its END line names the
Fable reviewer tier.

| Item | Session | Verdict | Fold |
|---|---|---|---|
| `160/989` ccapple | `d8c4d9bb` | PASS-WITH-FINDINGS, 1 MAJOR (AX1) | `6431d442` |
| `160/991` cctranscript notifications | `6c006055` | PASS-WITH-FINDINGS, 0 MAJOR | `2f2ebe74` |
| `160/988` datescan blockquote | `c7fe381b` | PASS-WITH-FINDINGS, 0 MAJOR | `d7fc6b49`, `565f40cd` |
| `160/986` | `07693811` | PASS-WITH-FINDINGS, 0 MAJOR | `8641773b`, `5c6842ba` | <!-- leakscan:allow:nz-phone: a session id, not a phone number -->
| `160/1240` | `419b4473` | **FAIL**, 1 MAJOR (CB1) | `64a48629` |

- `160/1240` was cut by the weekly usage limit at 22:06Z, after act 1 was saved. It
  resumed on the principal's word after the reset and finished.
- `160/1460` was taken by driver A at 20:23Z and stopped by the drain before its
  reviewer started. Its brief came from a brief-writer the same drain had started, and
  the queue's names-session guard does not see the starter. A second drain session ran
  it (`50ea815f`). That gap and four others are filed as hand-up PR #150 (`210/730`).
- The floor shows "cancelled" on several of these heads: later pushes superseded those
  runs. `origin/main` is green.
