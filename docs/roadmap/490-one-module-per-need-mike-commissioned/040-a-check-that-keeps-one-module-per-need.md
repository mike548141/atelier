- [~] (claimed 2026-12-13-1403, wt: atelier-qr-7191-onemod) 💡 **A rule and a check, so one module per need stays true after this
      section closes** `[S][build]`. Mike's word "sustainable" (README).
      Filed 2026-12-05 by session bb956ba7.

      **Rule:** in `docs/build/REPO-STANDARD.md`, before writing code for a
      need, find whether a module already meets it; extend it, never copy
      it. A second copy found later goes on the board as a defect (the same
      shape `/atelier:review plan` already states for its finder: "a second
      copy is a defect to fold back in here").
      **Check:** a test in the floor that fails when a known need is met
      outside its module: for the first two, any `claude -p` or SDK launch
      outside `020`'s module, any read of `~/.claude/projects` outside
      `030`'s. Each new module adds its own line, so the check grows with the
      census.
      **Done means:** the rule is in the standard with Mike's words, and the
      check reds on a planted copy in a test.

      **2026-12-13, from the census (`010`):** the check needs a named list of
      allowed copies, each with its reason: the hooks stay free of shared
      imports, and `030` keeps one Python reader. Match a launch, not the words
      `claude -p`, or the guards that read commands go red.
