# 2026-12-14 10:11 UTC — queue run: accepted fixes, honest scanners, two designs, and the open findings sorted

**Session:** `4817868d` (messaging name `atelier-b1`), Claude Opus 5.5, an orchestrated queue run the
principal opened with `/atelier:work run` and no extra brief. Workers: Opus 5.5 and Sonnet 5.5
subagents in their own worktrees, each read by the orchestrator before landing. No review-tier
model, review or cold pass was run, and none of this run's work was reviewed by its own authors.

## What landed

| Topic | Items | What changed |
|---|---|---|
| Fixes he had already accepted | `160/1930`, `160/2080`, `160/1200`, `160/990`, GW1, TS1 | Review pointers need a fixed upper bound and a brief is found by its file; `ccmail`'s second pass applied; a one-file board is no longer taken for none; `leakscan` refuses a bare unknown |
| Scanners that say what they know | `020/040`, `350/020` | Every scanner tells "clean" from "all accepted"; seven checks that compared or read less than they claimed now compare in full or say so |
| One module per need | `490/030` | One reader for session transcripts, used by the Node tools and the Python ones |
| Guards | `320/990` (first slice), `320/140`, `320/100`, `320/810`, `210/670` (leg 2) | `sessionguard` refuses kill-by-name (built, not switched on); one value can be vouched for in `secretscan`; `attribscan` has fewer false hits; the commit-message hook is checked per repo; the close names a startup item left behind |
| Declarations | `115/120` groups A to D | Each check states what it proves, where it is true, and says where it is not |
| Reviewer's checklist | `200/060`, `200/080` | One assembled list, and a repo may add lines to it |
| Tools | `210/140`, `210/770` | `ccgrab` reads a public recorded webinar; `ccrepo`'s Actual column is worked out month by month |
| Rules | `440/010`, `350/010`, `320/400`, `320/480`, `320/590`, `320/640`, `320/970` | Effective then efficient; compare in full; correct a figure by sweep; cite a hash only once pushed; look in the estate root before asking |
| Fleet | `320/1070` (leg 2), `320/440` | The sweep reports each child's state lines by rule |
| Designs, nothing built | `320/960` with `390/010`; `320/950` with `030/070` | One repo holding the record for a group; a guard that judges a private repo name by its context |
| A stranger's way in | `480/010` | `ADOPT.md` and `/atelier:session adopt`: another person's Claude session can set atelier up and take it out again; the installer takes names and `--remove` |
| Scaffold | `260/030` | `/atelier:repo create` run end to end for the first time; the page now says what the run showed |
| Dead code | `160/1190` | The grace period for malformed allow markers is deleted; scanner output is the same before and after |
| Archive | `210/020` | `ccarchive` can encrypt the archive in the standard `age` format. Off until the operator sets it up; the live archive was not touched |

## The open findings, sorted

Three readers checked every open finding on the board against the tree, and one sorted them:
700 plain repairs (22 serious, 142 middling, 536 small) and 205 choices; 19 wait on one ruling, 46 need
nothing, 6 were never checked, and 23 were already fixed or moot. The sort is `420/060`. Nothing in it is approved.

## Reviews this run queued

`160/2100` to `160/2240`, fifteen pointers. None is briefed or started by this session, which is
barred from all of them. They run in a drain the principal orders.

## What went wrong, and what it cost

- **`main` was red for about eight minutes** (`9889a519`): the `attribscan` change landed without
  the tests that depend on it. Fixed in `938edaec`. After that, dependent tests ran before every
  landing.
- **`main` was red a second time** (`cc620409`): five new encryption tests needed the real `age` program, which
  this machine has and CI does not. The full suite here could not show it. Fixed in `6cea05bf`, and the whole
  Node suite was run with no `age` on the machine before that push.
- **The "keep both sides" merge of the changelog** twice duplicated or emptied an entry. Found by
  reading the diff, put back in `b4913064` and `475cbab9`.
- **Claims pushed on their own cancelled the CI run before them** several times, so some commits
  were judged only by the run that followed. Later work landed as one branch.
- **A design cell was wrong.** It said `harvestscan` misses a deleted board on CI. It does not: the
  probe's shell had passed two arguments as one. Caught by reproducing it before filing a defect.
- **Workers stamped the local date.** It was already the 15th in New Zealand while UTC was the 14th; found and
  corrected before landing.
- **A bookkeeping script truncated an item before reading it.** The diffstat showed it; restored
  from git before any commit.

## CI

`floor` passed at `bf6e5d6d`, `bd7cf473`, `6aeafb50` and `6cea05bf`, the last commit with a code change.
It failed at `cc620409`, described above. The full suite, 91 modules, passed on this machine before that push;
its one non-zero exit is `test_support_verdict.py`, a helper that holds no tests of its own.

## Left open

- **His answers:** the findings sort (`420/060`), the ten choices under it, switching on the session guard
  (`320/990`), repo groups (`320/960`), naming private repos (`320/950`), and the archive's set-up (`210/020`).
- **Buildable next, no answer needed:** the enforcement census slices and the defects they found (`020/220`,
  `115/450` to `115/540`), the last declaration group (`115/120` group E), `260/030`'s leftovers, `450/010`
  row 12.
- **Why it stopped:** economics. The run was past four hours and its context had been compacted more than
  once; the remaining work is many small items that a fresh session does as well for less.

## The close walk-through (2026-12-15 to 2026-12-20)

Three questions were put after the close. His answers: all 700 plain repairs, serious first (`420/060`);
the session guard waits for its review (`320/990`); and on naming private repos he gave a ruling in his own
words, then set it aside as needing more nuance (`320/950`). He then asked for every remaining question on
the board so the session could close: twenty, in `420/070`, each with its item and a recommendation.
