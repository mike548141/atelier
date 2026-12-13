- [ ] **Measure `ccfleet`'s governor on the first real drain or sweep that uses it, and set its thresholds from what is read** `[S][build]`. Filed 2026-12-13 by queue run 7191800f.

      The governor landed at `320/980` with thresholds from its design: strain at a CPU
      speed limit under 90, calm at a load under 60% of the gate's limit and 10 points
      of memory above its floor, one move every 5 minutes. Its tests fake the clock and
      every reading, so none is measured.
      **Do:** after the run, read its log's `governor:` and `pace:` lines against the
      meter's and the machine's readings. Did it ease down before a person would have?
      Did it climb back, or sit at 1? Did `--finish-by` reach its figure on time?
      **Done means:** each threshold kept or changed, with the reading that decides it.
