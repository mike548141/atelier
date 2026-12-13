- [~] (claimed 2026-12-13-1304, wt: atelier-qr-7191-folders) 🔎 **`cctranscript` guesses the wrong log folder for a repo under a dotted path, and labels a copied log with the repo it began in** `[S][tool]`.
      Found 2026-12-13 by the census of repeated code (queue run 7191800f, `490/010`,
      `docs/method/census/2026-12-13-1155-repeated-code.md`, which holds the runs).
      *Need 3, the cheap first step before `030`'s module.* `ccrepo` has both
      rules right. Measured: the guess never exists for such a repo, so the tool
      opens the head of every log in the store (2,112 logs, 4.4 seconds), and 106
      of 2,082 logs get a label their folder does not bear out.
      Beside it: `ccrepo` asks about iCloud one process per file where
      `cctranscript` and `ccarchive` batch 400 (about 70 seconds on each
      `--from-archive` run, worked out and not timed); and `ccclose`,
      `cctranscript`, `ccrepo`, `cclive` and `ccopen` ignore
      `CLAUDE_CONFIG_DIR`, so on a moved store `ccrepo` would total the wrong
      store's spend with no warning.
      **Done means:** one folder rule, one label check, one batched iCloud test
      and one config-folder reading, each in one place and loaded by the rest,
      with tests. Say in `030` what is left for the module.

      ✅ **Done 2026-12-13 (queue run 7191800f, Opus 5.5):** `instruments/ccstore.js`
      holds the config folder, the folder-name rule, the label test, the archive's
      place and the batched iCloud test, and `ccrepo`, `cctranscript`, `ccarchive`,
      `ccclose`, `cclive` and `ccopen` load it. **Measured on this machine:**
      `ccrepo --from-archive` with a warm cache went from 35 seconds to 3, with
      the same numbers; 107 of 2,118 logs changed label in `cctranscript`, each to
      the name another log in its folder proves; a repo under a dotted path
      is found by name, with no search of the store. A log elsewhere that merely
      names the current directory no longer stands in for it. The tools' own files
      (price table, billing, signing key) stay under `~/.claude`.
      review: not warranted (one rule each, moved from the copy that was right, with
      `ccrepo`'s totals unchanged on the whole archive).
