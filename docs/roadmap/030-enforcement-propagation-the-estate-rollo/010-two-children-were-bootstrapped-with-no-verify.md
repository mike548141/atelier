- [x] **Two children were bootstrapped with `--no-verify`** — the gate they were
      installing already failed on their pre-existing content, so it blocked its
      own installation. Once is the honest resolution; twice would not be. Both
      commits say so in full and list what was found. **Their reds are now their
      own work**: broken internal links (repo-root-relative paths written inside
      `docs/` files two levels deep), decision records with no review line, and
      in one case a credential-shaped string repeated across records that needs
      eyes rather than an exemption. Deliberately not fixed by the rollout —
      another repo's records are its own call.
      ✅ **Closed 2026-12-27** (queue run 79165f65). Both repos have since cleared
      the gate they once stepped past: in the estate's daily conformance run
      (`floorfleet --from-github --status --check`), read 2026-12-27 from the run of
      2026-12-26, each one's floor is green on its default branch, with links,
      decision records and secrets checked. What each did with the credential-shaped
      string is in its own records.
