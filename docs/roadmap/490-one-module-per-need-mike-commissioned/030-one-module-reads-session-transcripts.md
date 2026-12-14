- [x] 💡 **One module reads session transcripts; the eight instruments that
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

      **2026-12-14, built (worker, queue run 4817).** Six commits, smallest risk first; the shared
      reads now sit in `instruments/ccstore.js` and the small Python half `instruments/ccstore.py`,
      both held to the fixtures in `instruments/fixtures/store/` (`cases.json`):
      - *Record parse and a message's text*: `parseRecord`, `extractText`; ccclose, cctranscript,
        ccrepo, cclive call them.
      - *One message on several lines*: `messageKey`, `keepRicher` (ccrepo's billing rule, moved
        verbatim with its comment).
      - *Subagent logs*: `subagentLogs`, `subagentMeta`; cctranscript, ccclose, cclive call them.
      - *First directory and tail*: `cwdFromLog`, `firstCwdRecord`, `tailLines`, `gunzipHead`;
        ccrepo, cctranscript, cclive call them.
      - *Archive fallback*: `findSessionLog`, `lineReader`, the reserved folder names; ccclose and
        cctranscript read the mirror of a pruned session and say so (`session.archived` in JSON).
      - *Python*: `ccstore.py` (config folder, a session's logs, registry files, subagent logs,
        tolerant records, last record), called by `ccfleet` and `cclimitwatch`; it sits beside
        `claudecall.py` as a non-executable module, so `install` skips it as it skips that one, and
        a test runs both tools through a symlink from another folder.
      - `tools/test_one_module.py` (`040`) gained five needs (the subagent folder, a log's first
        directory, one-message-once, the archive folders, the Python half) with planted copies.

      **Measured.** Every tool's output was captured before editing and diffed after each slice, on a
      frozen copy of the real store and on the live one. ccrepo JSON and CSV were byte-identical on the
      real store, live and archive; the old and new subagent reads agree on all 2139 sessions (4831
      agent logs); the old regex and the new line read of a log's first directory agree on 2139 of
      2139 live logs; the Python reads and `find_stopped` agree on all 2139. Each slice ran every
      loading instrument's test suite.

      **Differences found, each a fix or a new capability.** ccrepo reads a mirror's prefix for the
      label, as cctranscript did, instead of unzipping it whole (differs only for a damaged mirror).
      A block whose `text` is not a string now adds nothing, in every tool. The Python tail read splits
      on a newline only (`splitlines()` also split on U+2028, a latent mis-read). cclimitwatch's config
      folder is now absolute. Python registry and log lists are sorted. cctranscript's finished-agent
      count needs the `agent-` prefix (same counts on the real store).

      **Left, with evidence.** Not real duplicates: ccrepo's `walkSessionFiles` (an any-depth walk that
      prices every log; its totals are money), ccarchive's walk (copies bytes by class and never reads
      a record), and cclive's tail read (wants the last directory and title, not the first). The
      top-level log listings (cctranscript, cclive, ccrepo) are three different shapes. The model and
      cost per turn stay in ccrepo, the only tool that prices; nothing else needs them. The real
      archive held five archived-only sessions, all evicted from the local disk, so the ccclose archive
      fallback is proved on a synthetic mirror only. One ccclose test (`490/080` quiet-time text) and
      `test_claudecall.py` flake under the machine's load (50 to 170) and pass alone, on the base too.
      ✅ **Closed 2026-12-14 (queue run 4817868d, which read the diff and landed it).** One change on
      landing: the Python read that answers "when did this session last write" takes a log at any depth
      under `subagents/`, as the code it replaced did. The new one took only `agent-*` one level down, so a
      session whose agents log deeper would have read as quiet while it worked.
      review: not warranted — the change moves reads that already existed, and the priced output was
      byte-identical on the real store before and after; nothing here deletes, sends or approves, and a wrong
      answer is put right by running the tool again.
