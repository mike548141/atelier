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
