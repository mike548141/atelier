- [~] (claimed 2026-12-13-1145, wt: atelier-qr-7191-closeout) **Hand-up: `run.md` Mode 2's "un-claim" releases the queue claim but says nothing about the board's `[~]` claim line the pass's orchestrator wrote, so an un-claimed pass stays claimed on the board and every later drain skips it.** Reported 2026-12-06 by a private child's drain session, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.

      **What happened.** A drain's usage limit cut two passes whose reviewers
      had done start-up only. The drain session un-claimed both as Mode 2
      says (queue claim released, review log moved to `withdrawn/`) and its
      record said "released". The board items kept their `[~]` state and the
      `🔒 CLAIMED` line that `orchestrator-prompt.md` step 2 had landed, so the
      adopter's queue read both as claimed for a week and the next plan could
      not offer two owed passes. Found by the next `/atelier:review plan`;
      fixed by hand (`[~]` back to `[ ]`, claim line replaced by a dated
      release note) in `1ff86b89`.

      **The gap.** The claim has two halves: the queue's claim (the launcher
      takes and releases it) and the board's claim line (the orchestrator
      writes it, and releases it only on a clean `SKIPPED`). Mode 2 names
      only the first. Nothing in `run.md`, `orchestrator-prompt.md` or
      `ccfleet` takes the board line off for a pass un-claimed after an
      unclean end. Evidence: `run.md` Mode 2's un-claim paragraph;
      `orchestrator-prompt.md` steps 2 and the usage-limit rule ("leave the
      claim ... as they are").

      **Options for atelier** (its call): (a) Mode 2's un-claim step says to
      land the board release too (state back to `[ ]`/`⏳`, a dated release
      note), and the close's step 4 checks no board claim is left for a pass
      not held for Mode 2; (b) ccfleet does it, e.g. a `queue.unclaim_board`
      hook or a close check that lists board `[~]` lines naming a drain
      session whose passes have all ended; (c) both, (a) now and (b) later.
