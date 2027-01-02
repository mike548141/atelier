---
action: briefs
description: Write every owed review brief across the child repos, and only those that meet the review bar, so the next review drain finds its work ready — one headless Opus brief-writer per brief, each run inside its own repo; the briefing step of a sweep, run alone. Use when the principal asks to "brief every repo", "get the briefs ready for a drain" or "write the owed briefs", or names one repo.
---

# Fleet briefs

The principal commissioned it, 2026-12-05, verbatim: *"we should have a
atelier fleet command that writes the briefs that meet the bar in each repo so
that we are ready for a review drain"*. Until then the briefing of every repo
came only inside `/atelier:fleet sweep` (its healthy item 4, step 6a), bundled
with pin bumps, CI, asks and leftovers.

This action is that step alone, and its one home: `sweep.md` step 6a runs the
steps below. It writes briefs and nothing else. It starts no review, no
review-tier model and no cold pass, bumps no pin, and touches no other
healthy item. Writing a brief is not review work, so the writers run on Opus
without a review approval (`/atelier:review run`, § *Briefs are never left
owed*). What it leaves is the queue `/atelier:review plan` reads, ready for
`/atelier:review run`.

The runner is `instruments/ccfleet`, and the estate stays out of this file,
as for the sweep: read the private config (`$CCFLEET_CONFIG`) and the
rulings file it names (`vars.RULINGS_FILE`) before step 1, and quote the
principal's words from there, never from memory. A repo named after the
action narrows the run to that repo.

## Steps

1. **Find the owed briefs, and answer the bar on each,** with
   `/atelier:review plan` and its step 1a, the one finder
   ([`../review/plan.md`](../review/plan.md) step 1 holds the definition of
   *owed*; nothing here restates it). Its **owed, not yet briefed** list is
   the worklist. Its **review candidates** are not: they go to the principal
   as a list in step 6, and nobody briefs one before his word. Two rows on
   one subject get one brief (REVIEW.md § *Whether work earns a review at
   all*, *One open pass per subject*). A row this session built stays on the
   list, unbriefed, and the report says so. The plan's **sent back** rows
   are not on the worklist either: they wait on the principal.
2. **Show the worklist before any writer starts**, as a table in the reply:
   repo, what each review guards, why it is owed (the pointer, the item's
   words or the principal's), and the count of writers. Where the principal
   typed the command, that is the go-ahead and the run starts. Where a model
   reached this action on a casual phrase, ask once before starting.
3. **Write the jobs file** for [`brief-prompt.md`](brief-prompt.md), one row
   per brief, on Opus, with a unique label (`<repo>-<item>`); the variables
   are in `sweep.md` § *The variables the prompts need*. Give every brief
   the `QUOTE` that makes it owed and, where the principal ordered the pass,
   his words in `NOTE`. `ccfleet check --prompt` before the drive.
4. **Run** `ccfleet --by <session-id> drive <jobs> --serial-per-repo` with
   `run_in_background`: one writer at a time per repo, so two briefs never
   race for one board, in a `kit_dir` of its own (one driver per `kit_dir`).
   The gate, the stop file, the reset cut-off, a settled job and the re-run
   after UTC midnight behave as in `sweep.md` step 5, and so does the
   hourly status update.
5. **Verify each result**, never on the writer's word: the brief at the
   pushed head (`git show origin/<branch>:<path>`), its held sibling in
   `HELD_DIR`, the item pointing at it, and CI green at that head
   (`ccci wait -C <repo checkout> origin/<branch>`: exit 0 is green; 1, 2
   and 124 are not). Then run `/atelier:review plan` again: each written
   brief now sits in the briefed queue, and the owed, not yet briefed list
   holds only the rows reported in step 6.
6. **Report**, outcome first: how many briefs are ready for the next drain,
   then a table per repo (written, skipped, blocked, each with
   its path or reason, and the hook refusals each writer met with what it then
   did, from its `HOOK REFUSALS:` line, `none` stated where there were none).
   A writer a hook refused on content ended `BLOCKED` and quoted the refusal:
   `sweep.md` step 6d says what the orchestrator does with it. Under its
   own heading, every row step 1a answered not owed, with what catches the
   failure, for the principal to
   accept or to order the pass anyway (his order outranks the test). Then
   the review candidates from step 1, and the rows this session built.
7. **Close** as `sweep.md` step 8 does: the session record names every
   writer session id and commit and every hook refusal a writer met, and no
   job worktree is left unaccounted.

## The bar is answered before a writer starts

Plan step 1a answers it, in this session, for every row, and writes the answer
on the item. This section used to give that to each writer, which had read the
subject in full. It cost a paid session per wrong row, and each writer applied
its own standard (`460/110`). So the order is now: answer every row, land the
notes, then write the jobs file from the `owed` rows alone. `ccfleet` refuses a
writer whose item has no such note, or one that says not owed, read from the
repo's mainline.

The writer does not judge the bar again. If, once it has read the subject, it
finds the note rests on something untrue, it writes no brief, names the fact
and ends `BLOCKED`, and this session reopens the note or restarts the writer.
The principal can order any row answered not owed: `reviewbar.py record
--result ordered --words "<his words>" --reopen "principal: <his words>"`.
