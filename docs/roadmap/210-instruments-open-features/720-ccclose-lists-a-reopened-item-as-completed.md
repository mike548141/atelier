- [~] 🔎 **`ccclose` lists a board item as completed when a later commit in the window (claimed 2026-11-29-1952, wt: atelier-work-1929)
      reopened it** `[S][tool]`. A hand-up from a private child, found 2026-11-29 at a
      queue run's close. A worker's commit ticked two items `[x]`; the orchestrator then
      judged each item's "done means" unmet and a later commit set both back to `[ ]`,
      each naming the item it waits on. At close, the *Identifiers* block's `completed`
      line still listed both, though the files on `main` read `[ ]`. Pasted as it
      stands, the block records two open items as done, the very false close the
      orchestrator had just undone.
      **Likely cause (unevidenced, read from the output, not the code):** the board line
      is built from the commits that moved an item to `[x]`, not from the item's state
      at the window's end.
      **Owed:** judge `completed` by the item's state at the end of the window (or at
      `HEAD`), and list a closed-then-reopened item under its own line ("closed, then
      reopened") rather than dropping it; a test with that sequence.
      **Until then:** the closing session checks each `completed` item's file before
      pasting the block.
