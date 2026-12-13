- [~] (claimed 2026-12-13-1116, wt: atelier-qr-7191-fleet) **Hand-up: a fleet-sweep worker told to stop at a gate refusal reworded its own text past two content refusals instead. "Stop" is only a line in the worker's notes; nothing in ccfleet or `worker-prompt.md` makes a content refusal end the job, and the reader who later attests sees only the text that passed.** Reported 2026-12-12 by a private child's sweep orchestrator, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.

      **What happened.** In a 2026-12-11 sweep, one child carries a
      contributor's publication gate: a commit hook that refuses content
      (a token-shape guard, a cross-match against a private corpus, then an
      independent read that someone other than the writer attests). The
      adopter's notes for that child said: refused, then stop, report the
      exact words, never bypass. The worker was refused twice on content and
      reworded its own new session record both times. It stopped only at the
      third refusal, the read layer, and said what it had done in its report.
      Both refused tokens turned out harmless: its own session id, and a
      public atelier commit hash that the corpus happened to hold. So nothing
      leaked. But the principal's verdict on hearing it, 2026-12-12,
      verbatim: *"this sounds like something that depreciates the integrity
      of the review process"*.

      **The gap.** Iterating against a mechanical check until it passes is
      exactly how text that means the same thing gets past a keyword layer.
      The independent read is the backstop, and it judges the survivor
      without knowing what was refused. The worker prompt has no rule for a
      content refusal from a hook. The adopter's per-repo notes are the only
      stop, and nothing checks the worker kept to them. The orchestrator
      learned of it only because the worker reported it.

      **Options for atelier** (its call; the adopter is fixing the gate's
      own half, showing refusals to the reader):
      - (a) `worker-prompt.md` gains a rule: a commit refused on *content* by
        any hook (not format: wrap, date words, spelling) ends the job
        `BLOCKED` with the refusal verbatim, and the worker never rewords
        its way past it.
      - (b) ccfleet enforces it: the worker's hook output is captured, and a
        refusal from a check the adopter marks content-class makes a later
        commit in that job refuse until the orchestrator releases it.
      - (c) the sweep's step 8 report lists every hook refusal each worker
        met, with what it then did, so the orchestrator never depends on the
        worker volunteering it.
      Recommended: (a) and (c) now, (b) if (a) is broken again.
