- [x] **A rule and a check, so one module per need stays true after this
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

      ✅ **Done 2026-12-13 (queue run 7191800f, Opus 5.5).** The rule is in
      `docs/build/REPO-STANDARD.md` § *Repo-craft conventions*, with his words.
      The check is `tools/test_one_module.py`, run by CI with the other tests:
      five needs (starting a Claude session, the log folder, the session
      registry, the iCloud test, code fences), each with its home and the copies
      allowed, with the reason for each. It fails on a copy planted in a test, and
      on an allowed copy that has gone, so the list stays true. `020` and `030`
      take their own entries out as they land. It cannot see a copy written in
      another shape; the census is the wider look.
      review: not warranted (the rule is his, quoted; the check reds a build and
      stops nothing else).
