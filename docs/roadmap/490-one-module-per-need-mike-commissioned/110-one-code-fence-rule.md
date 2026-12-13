- [~] (claimed 2026-12-13-1247, wt: atelier-qr-7191-fence) 🔎 **Five tools and `ccclose` read an example quoted inside a longer code fence as live text** `[S][tool]`.
      Found 2026-12-13 by the census of repeated code (queue run 7191800f, `490/010`,
      `docs/method/census/2026-12-13-1155-repeated-code.md`, which holds the runs).
      *Need 10.* The right rule (a fence closes only on a run at least as long as
      its opener) is in nine scanners. `pointerscan`, `sizescan`, `reviewscan`,
      `floor.py` and `ccclose`'s `parkOf` flip on any fence. Measured: a quoted
      pointer read as live, a quoted done item counted, a quoted parked mark read
      as a park. `floor.py` knows no `~~~` fence. Low harm.
      **Done means:** one helper beside `tools/allowmarker.py` used by the Python
      tools with the naive rule (the nine right ones move when next touched), the
      same rule in `ccclose`, and a test of the awkward cases.
