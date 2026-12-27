- [x] **`assigned-secret` findings in service configuration.** Self-hosted
      service configs with credential-shaped assignments. Same tree; the usual
      right answer is a secret-store or env reference, plus rotation if the value
      was ever real.
      ✅ **Closed 2026-12-27** (queue run 79165f65). No finding stands: in the
      estate's daily conformance run (`floorfleet --from-github --status --check`),
      read 2026-12-27 from the run of 2026-12-26, `secretscan` passes in every repo
      whose floor runs, and no child softens or disables it. Taking real values out
      of service configuration, and rotating any that were real, is the owning
      repo's work and is carried on its own board. This closes atelier's rollout
      item; it is not a statement that every value has been rotated.
