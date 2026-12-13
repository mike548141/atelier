- [x] 🔎 **`ccopen` and `ccfleet` disagree about whether the same machine is busy, and `ccopen` cannot see memory** `[S][tool]`.
      Found 2026-12-13 by the census of repeated code (queue run 7191800f, `490/010`,
      `docs/method/census/2026-12-13-1155-repeated-code.md`, which holds the runs).
      *Need 7.* At load 18 on 12 cores `ccopen` says do not start and `ccfleet`
      starts another session. At load 2 with 8% of memory free `ccfleet` holds and
      `ccopen` passes. The limits may differ on purpose; the reading should not.
      `ccfleet status` gives one reading (load, memory, swap, heat, disk) and says
      why when it cannot read a value.
      **Done means:** `ccopen`'s machine line is taken from that reading, holds on
      low memory too, and still prints its own load line when `ccfleet` or
      Python is missing.
      Note 2026-12-13 (queue run 7191800f): built. `ccfleet status --machine [--json]`
      reads only the computer (`read_machine`, the reading the gate takes): no
      meter (which may start a Claude call), queue, run or history, and it takes no
      other flag. `ccopen`'s machine line now comes from it: load by `ccopen`'s own
      limit (the 5- and 15-minute averages against the cores or
      `$CCOPEN_MAX_LOAD`), and free memory under `$CCOPEN_MIN_MEM_PCT` (default 25,
      the gate's own) holds too; swap, heat and disk are said, not held on; an
      unreadable memory figure asks for a look. If `ccfleet` or Python is missing,
      gives no answer in eight seconds, exits non-zero or prints what cannot be
      read, the line is `ccopen`'s own load reading as before and says why. Tests
      use a stand-in `ccfleet`; one test runs the real one. Left: disk does not
      hold (the item named memory only), and `cclive` still prints the load beside
      its view from `os.loadavg()` (the census said that line can stay).
      ✅ **Landed 2026-12-13.**
      review: not warranted (an advisory line, tested against the real `ccfleet`,
      with the old reading behind it).
