- [x] **Structural `leakscan` reds across several private repos.** Expected for
      an estate whose repos legitimately contain address/phone/network shapes as
      *content*. Each needs a scoping or allow decision; leakscan has no advisory
      form by design, so there is no wave-through.
      ✅ **Closed 2026-12-27** (queue run 79165f65). Each repo made its own scoping
      decision: in the estate's daily conformance run (`floorfleet --from-github
      --status --check`), read 2026-12-27 from the run of 2026-12-26, `leakscan`
      passes in every repo whose floor runs. Four children turn named structural
      rules off and two scope the paths it reads, all in `.atelier-floor.json` with
      a written reason, where the board shows it.
