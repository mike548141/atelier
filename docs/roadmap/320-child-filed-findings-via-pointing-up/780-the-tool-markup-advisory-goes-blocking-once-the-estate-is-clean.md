- [~] **Turn `conflictscan`'s tool-markup rule from advisory to blocking (claimed 2026-11-29-2015, wt: atelier-work-1929)
      once no child's tree carries the leak.** Follow-up to `320/490`, filed
      2026-11-03 by queue run 4c65083c. The rule landed advisory (`92dd817`)
      because a read-only probe found the leaked closing markup in frozen
      records of three children besides this repo; a blocking rule would have
      redded their next CI run. Each child sees the advisory count in its own
      floor output, and cleaning or exempting its records is that child's
      work, not this repo's. **Done when** a fresh probe of every child finds
      no unexempted `tool-markup` finding, and the flip (one edit, named in
      `tools/README.md`) lands with a CHANGELOG notice.
      **Probed again 2026-11-06 (queue run 722ac2e2), still blocked.**
      `conflictscan --root . .` over every git repo under the estate root
      (32 repos): this repo clean, three children carry 8 unexempted
      `tool-markup` findings between them (2, 3 and 3), none in the rest.
      None of the three had an item for it, so each now has one queued on
      its own board, naming its paths, a per-finding judgement (a live-file
      leak to delete, or a frozen record to exempt by named path) and this
      item as the deadline; the filer fixed nothing there. Re-run the same
      probe to see which are still open; flip when it reads zero.
      **Probed again 2026-11-23 (queue run c7a1e36e), still blocked, and
      narrower.** The same read-only probe over every git repo under the
      estate root: this repo and every other child clean; one child carries
      3 unexempted `tool-markup` findings, all in two frozen review records
      (down from 8 across three children). Its own board item, filed
      2026-11-06, still owns them. Flip when the probe reads zero.
