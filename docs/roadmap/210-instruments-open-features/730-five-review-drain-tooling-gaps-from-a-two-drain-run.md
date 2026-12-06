- [x] 🔎 **Five review-drain tooling gaps, found running two drains at once**
      `[M][tool]`. A hand-up from a private child, found 2026-11-30 during a weekly
      review drain in which one session started brief-writers and a second drain session
      ran the briefs they wrote. Each gap is described by its class. Evidence is from the
      run's logs unless marked otherwise.
      1. **The queue's names-session guard misses the session that started the writer.**
         The queue refuses a brief only when the brief names the asking session's id.
         A brief-writer started by a drain session names only itself, so that drain's
         runner took one of those briefs (`160/1460`). It was stopped before its reviewer
         spawned. The run worked around it with per-driver skip lists. **Owed:** the
         brief-writer's dispatch or the brief template records "started by <id>", or the
         queue reads a starter field.
      2. **Result files overwrite within a chained item.** `results/<date>/<repo>-<item>.md`
         is keyed by item, so the second to fourth passes of an item with several briefs
         overwrote the earlier verdict text. The verdicts survive in the briefs. **Owed:**
         key the result file by brief (or append).
      3. **The load gate is not live.** ccfleet reads `<kit_dir>/max` live, but it reads
         `gate` (max_load, min_mem_pct, min_disk_gb) only once, at start. A gate set too
         low held every start for about 30 minutes, and could be raised only by starting a
         second driver on a second kit_dir. **Owed:** read `gate` each loop, as `max` is.
      4. **The seal is one per reset across drains.** A second drain's seal replaces the
         first's stamp. Unseal-on-close ends only its own, so whichever drain closes last
         must check by hand. **Owed:** a seal per drain, or a close that names every
         sealer still open.
      5. **ccclose cannot clear a multi-launch command without pids.** When one shell
         call starts several `nohup … &` runs, only a pid read proves them ended. The
         `pgrep -f` and result-file proofs are read for single launches only
         (`e.units === 1`), and ccfleet's own `.json.end` files (`END … rc=0`) are not
         read at all. Three launches stayed ❌ although every run they started had
         ended. **Owed:** accept the proofs per unit, and read ccfleet's END files.

      **Gaps 2 and 3 built, 2026-11-30 (queue run 73f853c9)** in
      `instruments/ccfleet`: the gate is live (`<kit_dir>/gate`, re-read each
      loop; a bad file keeps the last good gate), and a pass on another brief
      moves the earlier result to `<repo>-<item>~<brief>.md` so each pass
      keeps its verdict. Gaps 1 and 4 are the queue's side and stay open.

      **Gap 5 built, 2026-11-30 (queue run 73f853c9)** in `instruments/ccclose`:
      a command that starts several runs is proven ended per unit (each unit
      on its own pid, pattern, result file or ccfleet END line), and
      ccfleet's END lines count as proof. Cold pass queued at `160/1980`.
      **Still owed:** gaps 1 and 4 (the queue's starter field and one seal
      per drain).

      ✅ **Gaps 1 and 4 done on atelier's side 2026-12-06 (queue run 862b74c2, `atelier-7d`, Opus 5.5 orchestrating Sonnet 5.5 workers, principal-opened by `/atelier:work run`):** the
      queue contract (`man ccfleet` *The seal*, `skills/review/run.md`) now
      says a brief carries `Started by: <session id>` (written by
      `skills/fleet/brief-prompt.md`) and `next`/`take` refuse it to its
      writer and its starter; and a seal is held per drain, keyed by
      `--by`, never replaced by a second drain's, `unseal` ending only the
      caller's, with `ranked` and `unseal` naming every other open sealer
      (`ccfleet` logs that line). The reference queue keeps both, with
      tests. **An adopter's own queue owes the same contract**; the
      changelog's adopter line says so. Nothing else owed here.
      Commitment: the gate that stops a drain running briefs its own
      writers landed, and two drains' gates.
      Worst failure: a refusal that never fires, which looks like one never
      needed.
      Why the floor misses it: the tests drive only the reference queue.
      review: queued, `160/2060`.
