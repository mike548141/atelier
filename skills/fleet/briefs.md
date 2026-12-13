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

1. **Find the owed briefs** with `/atelier:review plan`, the one finder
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
   then a table per repo (written, sent back, skipped, blocked, each with
   its path or reason, and the hook refusals each writer met with what it then
   did, from its `HOOK REFUSALS:` line, `none` stated where there were none).
   A writer a hook refused on content ended `BLOCKED` and quoted the refusal:
   `sweep.md` step 6d says what the orchestrator does with it. Under its
   own heading, every row a writer sent back as failing the bar, with the
   answer that failed and what catches the failure, for the principal to
   accept or to order the pass anyway (his order outranks the test). Then
   the review candidates from step 1, and the rows this session built.
7. **Close** as `sweep.md` step 8 does: the session record names every
   writer session id and commit and every hook refusal a writer met, and no
   job worktree is left unaccounted.

## The bar is the writer's to apply

Each writer reads the subject in full before it writes, so the writer, not
this orchestrator, applies REVIEW.md's bar (§ *Whether work earns a review at
all*) to its row: `brief-prompt.md` method step 2 says how. A pass the
principal ordered is briefed whatever the answers. A borderline row is
briefed. Only a clear fail, a third answer that names what catches the
failure or a change on the never-a-pass-of-its-own list, is sent back: the
writer writes no brief, adds a `🎯 Not owed, for the principal` line under
the item's pointer with its grounds (the form the 2026-11-30 bar check
used), and reports it. A row sent back keeps its pointer until the principal
rules; `/atelier:review plan` lists it as **sent back**, not owed, while
that line waits on him, so no later run briefs it again.
