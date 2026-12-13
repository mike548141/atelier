- [~] (claimed 2026-12-13-1248, wt: atelier-qr-7191-registry) 🔎 **`ccopen` and `ccfleet` disagree about whether the same machine is busy, and `ccopen` cannot see memory** `[S][tool]`.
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
