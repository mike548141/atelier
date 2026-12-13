- [x] **Hand-up: `ccfleet`'s two big runs, the review drain and the fleet sweep, have no load, heat or pace governor; the old drain kit's gates did not move with the drain.** Reported 2026-11-28 by a private child's queue run, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.
      One finding, from a cold pass. Measured by reading; no incident yet.

      **What was found.** The weekly review drain moved to
      `/atelier:review run` on `ccfleet` on 2026-11-26. The child's earlier
      drain kit carried a load gate, a memory and disk gate, a heat gate
      (the machine's thermal state), and a pace planner that tapers the
      running count so a budget reaches its target shortly before it resets
      while every started review still finishes. None of that moved with the
      drain: `ccfleet` runs a fixed ceiling. A cold pass on the child's drain
      ranking gate rated this MAJOR. For the next drain the child runs its
      old planner read-only as an adviser to `ccfleet`'s ceiling, a stopgap
      the principal accepted while saying, verbatim: *"this seems like a big
      hole in the design and logic that we need to fix properly."*

      **The scope the principal set, verbatim, the same day:** *"Both of
      those are big operations that need things like heat and load
      (CPU/NPU/GPU, memory, storage, network etc) monitoring and pace
      management to scale up and down"*. "Both" are `/atelier:review run`
      and `/atelier:fleet sweep`, which both launch their headless sessions
      through `ccfleet`.

      **Asked:** one governor in `ccfleet`, used by both runs, that
      (a) measures load and heat across CPU, NPU, GPU, memory, storage and
      network; (b) scales the running count up and down from those
      readings, never stopping a session it started; and (c) for the drain,
      paces the running count to a budget target taken from the instance's
      config (the targets and rulings are the child's and stay there).
      Prior art: the old kit's gates and its pace planner with a replay
      test, which the child can hand over on request; a cold pass listed
      open defects in that planner, so it is a starting point, not the
      design. Neither designed nor ruled; the design is the house's call.

      Related: `210/470` (the ccfleet and skill fixes) and `320/970` (the
      kill rule; a heavy run's load is also how a machine gets pushed into
      failure).

      **A further measurement, from `210/750` (2026-11-30):** a review drain
      on 2026-11-30 peaked at load about 340, with heat capping the CPU at
      37–64% most of the morning, and needed a watching session to lower the
      ceiling by hand. Since then `ccfleet`'s gate is re-read each loop
      (`210/730` gap 3), so a governor can now steer it live; the governor
      itself is still owed here, for `sweep` as well as `review run`.

      **Part of (c) built, 2026-12-12 (`210/840`):** a drain can be held to a spend
      limit (a share of the weekly budget, a meter reading, or dollars), and
      `ccfleet` now reads the weekly meter itself (`ccfleet meter`). Still owed here:
      the load and heat governor, the taper to a target time, and the same for
      `sweep`.
      🧩 2026-12-13 (queue run 7191800f): the governor is built in `instruments/ccfleet`
      and both loops, `drive` (so `sweep`) and `drain`, use it. **Built:** a fourth gate
      key, `min_cpu_speed_pct` (default 70), holds a start while the CPU speed limit
      is under it; a machine that reports none is not held. A `Governor` keeps a
      working ceiling between 1 and the `max` in force: down by one when the gate
      refuses the reading or the speed limit is under 90, up by one when the
      machine is calm and the ceiling is what holds a start back, at most one move
      every 5 minutes, one log line per move, on by default (`"governor": false`
      turns it off). It only withholds starts; it never touches a running session.
      `ccfleet status` shows the working ceiling beside the maximum, and why, when they
      differ. `drain --finish-by UTC` (and `limits.finish_by`, live) tapers the running
      count so the weekly meter reaches its limit at that time. **Measured:** the GPU's
      use reads without root in about 0.04 s from `ioreg` (the busiest accelerator's
      "Device Utilization %"), so it is in the machine reading and the status text as a
      figure only. NPU and network use are not read: these sessions compute remotely,
      so neither limits when a session may start. **Left:** nothing here has run on a
      real drain. The tests fake the clock and every reading, so the thresholds (90, 60%,
      10 points of memory, 5 minutes) are the design's and not yet measured; the first
      heavy drain should be watched with `ccfleet status`. The taper uses the median of
      the completed passes in the kit's history, read once when the drain starts.
      review: not warranted (it only withholds starts, every move is a log line and
      shows in `ccfleet status`, and `"governor": false` undoes it; a ceiling stuck low
      or a missed finish time is plain to the session watching the run). The first
      drain's readings are owed at `210/850`.
