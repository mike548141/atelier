- [x] **Make the estate's floor state answer "passing", not just "wired".**
      Two candidate shapes, cheapest first: make `--status` the default for the
      board rather than an opt-in flag, so the honest answer is the one you get
      without asking; or run the fleet board on a cadence and report the deltas.
      Not built here — it changes what a widely-read board says, which is a
      decision, and this session found the state rather than being sent for it.
      ✅ **Closed 2026-12-27** (queue run 79165f65). The second shape is what runs:
      `floorfleet --status --check` over every repo in the account, once a day on
      GitHub's schedule, failing when any floor is missing or not passing. Read
      2026-12-27: every run failed from 2026-07-28 to 2026-12-14; it first passed on
      2026-12-15, failed once on 2026-12-20, and has passed since. So a change now shows as the run turning red. **Not
      built, and said so:** it reports today's state, not what changed since
      yesterday, and a bare `floorfleet` typed by hand still answers only "wired"
      unless `--status` is given.
