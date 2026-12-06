- [x] 🔎 **`docs/method/ECONOMICS.md` cites `ROADMAP-DONE.md` § *Third-seat executor trial* as its evidence, a file `010/220` cut into the store.** Found 2026-12-06 by a fleet health sweep's worker in atelier, which reports it and does not patch it (atelier's own rule: a defect quietly patched leaves no trace). <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      **Where.** `docs/method/ECONOMICS.md` line 335, in the paragraph that
      makes the mid tier the standing executor: *"four recorded runs, nine
      dispatched items, one failure: `ROADMAP-DONE.md` § *Third-seat executor
      trial*, runs of 2026-07-23"*. The cite is code-formatted text, not a
      link, so `linkscan` cannot see it and `archivecut`'s link re-pointing did
      not reach it. A reader who follows it finds no file.

      **Where the evidence lives now.** The heading survives verbatim in
      `docs/roadmap/990-done-before-the-split/README.md` (line 940 when found:
      *"Third-seat executor trial — runs 1–4, promotion landed (done
      2026-08-03)"*), with its entries cut into that section's item files.

      **Owed:** re-point the cite to the archive section (a link, so the
      floor checks it from then on). Then one grep for other code-formatted
      cites of a section of the old file (`ROADMAP-DONE\.md` followed by `§`)
      across `docs/method`, `docs/build` and `tools/README.md`; at filing only
      this one was found. `010/040`'s 2026-09-18 sweep predates the cut, and
      `010/260` reworded `RECORD.md` only, so neither covered it.

      ✅ **Done 2026-12-06 (queue run 862b74c2, inline):** the cite is now a
      reference-style link, `[third-seat-trial]`, to the heading in
      `990-done-before-the-split/README.md`, so `linkscan` checks it,
      anchor included (probed: a one-character change to the anchor is
      reported `missing-anchor`). The grep for other code-formatted section
      cites of the old file across `docs/method`, `docs/build`,
      `tools/README.md`, `instruments/README.md`, `skills/` and the root
      `README.md` found none; the other mentions name the file as a store,
      not a section of it. review: not warranted — a one-line citation
      repair, now checked by the floor itself.
