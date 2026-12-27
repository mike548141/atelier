- [~] 🔎 (claimed 2026-12-27-2210, session 79165f65, wt: atelier-qr-7916-lag) **Nothing measures how far the checkout that every child's hook runs from sits behind `origin/main`**

      From `160/1540` FS9, taken out as its own item on 2026-12-27 (queue run
      79165f65). A child's pre-commit hook runs atelier's scanners from the
      checkout its `atelier.tools` setting names, so that checkout's age is the
      age of the gate. On 2026-11-29 it was 66 commits behind `origin/main`,
      with six files under `tools/` differing, and every hook run that day used
      the older scanners without saying so. `PROPAGATION.md` now states the lag
      as open. CI takes its scanners from a ref and is the backstop.

      **What is owed:** a reading, and somewhere a session meets it. Candidates,
      none chosen: the hook prints one line when the checkout is behind its last
      fetched `origin/main` (no network at commit time); `ccopen` reads the same
      thing at open, where it already fetches; or `floorfleet` reports it beside
      the pins. A warning, not a refusal: a stale scanner still scans.

      Resolving the scanners from a ref instead of a path would close it fully.
      That is a change to the call mechanism and is not this item.
