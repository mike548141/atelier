# The dispatch brief — what every worker prompt carries

An orchestrator that dispatches a worker writes it a prompt: the item, its
evidence, its bounds. The item part changes every time. The bounds below do
not, and before they were kept here they lived only in doctrine prose, so a
prompt written from memory dropped them (`180/120`). Start every dispatch
from this block, fill the `<…>` placeholders and keep every line.

This is house text, not the principal's: it changes like any other doctrine,
and it holds no rule of its own. Each line points at the rule in
[`../CONCURRENCY.md`](../CONCURRENCY.md) that grounds it (table below). It
carries bounds only, never a relaxation of standing doctrine.

```text
## Bounds (binding)
- Work only in <absolute worktree path> (branch <branch>), a worktree
  named <repo>-qr-<session id, first four>-<slug>. Absolute paths
  throughout; never edit the shared primary checkout.
- Scratch: <absolute scratch directory, unique to this worker>, which is
  <orchestrator scratchpad>/<worker-name>/; create it. Every temporary
  file goes there and nowhere else.
- A long check: redirect its output to a file in your scratch directory
  and append an exit-code line that is written whether it passes or fails
  (`<cmd> > <file> 2>&1; echo "exit=$?" >> <file>`), then poll that file
  yourself in a bounded loop. This holds whether the shell moves the command
  to the background or you start it there: the completion notice may go to
  the orchestrator and not to you. Start any agent you need in the foreground,
  for the same reason. Never end your turn while a command or agent you
  started is still running: the end of your turn is your report.
- Waits must be able to end. Never poll with `pgrep -f` on a pattern your
  own loop contains (bracket one character, `[m]ake`, or wait on the PID);
  never wait for a line the watched command does not itself print; give
  every wait a timeout. Leave no background process running when you finish.
- To wait for CI at a commit, run `ccci wait` from the repo: it widens the
  SHA, keeps its own clock and says when no run exists. Never hand-roll it
  with `gh run list -c <short sha>` (it lists nothing) or `timeout` (macOS
  has none).
- Stage explicit paths only, never `git add -A`, and commit by pathspec
  (`git commit -- <paths>`).
- Run only the test modules for what you changed, under `nice`, one after another.
  If you change a file other tools share, also run the modules that pin shared
  contracts: `tools/test_allowmarker.py`, `tools/test_report.py`,
  `tools/test_templates.py`, `tools/test_floor.py`. Never the full suite: the
  orchestrator or CI runs it, at the landing. Writing a review brief, run
  each of its re-run lines once the same way, except a full-suite line:
  name that one in your report for the orchestrator to run.
- Do not push, merge or open pull requests. Commit in your worktree and
  hand back.
- Stop only processes you launched, by their PID or by your own worktree's
  cwd. Never kill by name pattern (`pkill -f`): it reaches other sessions.
- Write no review pointer: the orchestrator writes it when it lands your
  work. Where your item or any record you commit names your change, cite it
  by path and by the item it closes, never by branch name or commit hash.
  Your report names the path and item as well as the hashes; the ban does
  not reach the report or the WORKER DONE line below.
  In your report, answer the review bar's three questions for your change (what will
  rest on it, its worst failure, why the tests, the floor and normal use would
  not surface that failure), so the orchestrator can write its review line.
- End your final reply with the line: WORKER DONE: <branch>@<final sha>
```

| Line | Grounding in `CONCURRENCY.md` |
| --- | --- |
| Worktree, its name, absolute paths | § *The substrate*; § *Orchestrated queue runs*: worktree names carry the session's short id (`180/160`); absolute on the cwd hazard, in the scratch rule |
| Scratch directory | § *Orchestrated queue runs*: the worktree is the isolation, the scratch space is not |
| Long-check poll, never end the turn waiting | § *Orchestrated queue runs*: a long check is the worker's to poll (`320/680`, `320/1040`) |
| Waits that can end | § *Orchestrated queue runs*: a wait the worker writes must be able to end (`210/690`) |
| CI wait by `ccci wait` | `RECORD.md` § the floor at head; the one CI wait (`320/1030`) |
| Explicit staging, pathspec commit | § *The trigger*: the index is a shared surface too (`320/350`); § *Claiming work*: one worktree per worker, or forbid `git add -A` |
| No push or merge | § *Orchestrated queue runs*: what a worker inherits is bounded (QR3), and a push is publication on a public repo; teardown merges a worker that never pushed from the worktree's own path |
| Test-run bound | § *Orchestrated queue runs*: a worker's test runs are bounded too, and the full suite is the orchestrator's (`180/200`); a brief-writing worker's re-run lines (`320/910`) |
| Kill scope | § *Orchestrated queue runs*: the machine is shared too (`320/700`) |
| No pointer; cite by path and item; answer the bar | § *Orchestrated queue runs*: the orchestrator writes the review pointer, at the landing (`180/190`), after asking `REVIEW.md`'s bar (`460/020`) |
| Terminal marker | § *Orchestrated queue runs*: teardown waits for the worker to stop |

What the block leaves to each dispatch: the item and its evidence, the
reading the worker owes first, the checks the change must pass, the board
bookkeeping, and what the report back holds.
