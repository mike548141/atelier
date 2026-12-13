- [x] 🔎 **Hand-up: pdlistscan exempts atelier's own invented test fixtures but no child's, so a public child's synthetic addresses and phones will block its floor from 2027-03-08.** Reported 2026-12-05 by a public child's work run <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a public child, under `PROPAGATION.md` § *Pointing up*.
      The child's principal chose this route on 2026-12-05 (a pick from
      options put to him, not a ruling in his words): hand it up rather
      than rewrite the fixtures or grant a list entry.

      **What was seen.** The child declares `"visibility": "public"`, so
      `pdlistscan` is in scope. It has a closed list (`docs/PERSONAL-DATA.md`)
      with one entry. The scan still reports 12 `unlisted-marker` findings,
      all `leakscan:allow:nz-address` / `nz-phone` markers on **invented**
      venue addresses and phone numbers inside unit-test fixtures (three test
      files). No person's data is involved: the markers exist because the
      leak scanner's shape detectors cannot tell a made-up shop address from
      a real one. They warn now and block from `PERSONAL_DATA_WARN_UNTIL`
      (2027-03-08).

      **Why it is the house's.** `pdlistscan.scan()` skips
      `MECHANISM_PREFIXES` (`tools/`, `instruments/`) only when
      `tools/leakscan.py` exists at the root, i.e. only in atelier, because
      those paths hold the scanners' own invented fixtures (the docstring:
      "A child's `tools/` is read like any other path"). A child's invented
      fixtures are the same class of thing, and the scanner gives it no way
      to say so short of listing synthetic data as a personal-data
      exception, which the list's own premise ("only the principal grants an
      exception") makes the wrong instrument: there is no person to grant
      for. Every public child with address- or phone-shaped test data will
      meet this on the same date.

      **Options (offered, not recommended; the design is atelier's).**
      1. A declared fixture path set in `.atelier-floor.json` that
         `pdlistscan` skips, named and dated like other declared exemptions.
      2. A marker scope that says "invented" (for example a distinct
         `leakscan:allow:synthetic:` reason class) which `pdlistscan` does
         not count as a personal-data marker, while leakscan still requires
         the reason.
      3. Leave the scanner as is; children rewrite fixtures so the shape
         detectors stop matching (costs each child a pass and may weaken
         tests that need realistic shapes).
      4. Leave it as is; children list a "synthetic fixtures" entry (the
         list then carries a non-person, which dilutes what it means).

      The child's item stays open with the date noted, and will follow
      whichever of these atelier adopts.

      ✅ **Done 2026-12-13 (queue run 7191800f, Opus 5.5), option 2, narrowed.** In a
      test or fixture file, told by its name or folder, a marker whose reason begins
      with the word `invented` is counted, printed and not a finding
      (`leakscan:allow:nz-address: invented, a made-up venue`). Anywhere else the
      word changes nothing, and a string the list pins is still a finding in a
      fixture. Chosen over a path set (option 1) because the claim then stands on the
      line it is about. `leakscan` is unchanged: it still wants the reason.
      **What it cannot see:** a real person's data that the writer calls invented.
      The child follows it by starting its twelve reasons with the word.
      review: not warranted (a worded claim on the line, in test files only, with the
      count printed each run; `leakscan` reads the same lines as before).
