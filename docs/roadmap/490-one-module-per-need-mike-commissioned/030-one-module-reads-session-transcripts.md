- [ ] 💡 **One module reads session transcripts; the eight instruments that
      read them call it** `[M][build]`. Mike commissioned the class, 2026-12-05
      (words in this section's README). Filed 2026-12-05 by session bb956ba7.

      `ccfleet`, `cclimitwatch`, `cclive`, `ccarchive`, `ccclose`, `ccopen`,
      `ccrepo` and `cctranscript` each find and parse `~/.claude/projects`
      themselves. A format change in Claude Code's transcripts today has to be
      found and fixed eight times, and a copy missed reads wrong without
      failing.
      **What it owns:** finding a session's transcript and its subagents' by
      id or repo, parsing records tolerant of unknown kinds, the model and
      cost per turn, and the archive fallback.
      **Done means:** the eight call it, a fixture suite for the format lives
      with it, and `040`'s check holds the line. Waits on `010`.
