- [~] (claimed 2026-12-14-1013, wt: atelier-qr-4817-transcripts) 💡 **One module reads session transcripts; the eight instruments that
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

      **2026-12-13, from the census (`010`):** the module is Node, and the two
      Python callers (`ccfleet`, `cclimitwatch`) share one small Python path
      finder and last-record read, held to the same fixtures. `ccopen` already
      reads through `cclive`, and `ccarchive` copies bytes, so it takes only
      the paths and the iCloud test. The module also owns the config folder,
      the folder-name rule and the live-session registry.

      **2026-12-13, what `070` left for this one:** `instruments/ccstore.js` is the
      module's start (paths, folder names, labels, the archive, the iCloud test).
      Still each tool's own: the first-record read for a log's directory
      (`ccrepo`, `cctranscript`, `cclive`), subagent logs, a record's text,
      duplicate records, the archive as a fallback for a pruned session, and the two
      Python callers' path finder.
