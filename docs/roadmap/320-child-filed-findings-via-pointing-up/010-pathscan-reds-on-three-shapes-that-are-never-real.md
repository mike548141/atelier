- [ ] 🎯 **`pathscan` reds on three reference shapes that are never real, and
      the package-source-root gap is three quarters of it** `[M][tool]` —
      filed from a private child 2026-08-18 via § *Pointing up*, then
      **measured twice at atelier HEAD (`6f54489`)**, because the first
      measurement was wrong. The final classes below are the second pass.
      **Class A — no package-source-root anchor. 34 of the child's 46, and the
      whole story.** In a repo laid out `src/<pkg>/`, prose naming a module as
      `sub/module.py` reds while `src/<pkg>/sub/module.py` resolves. One extra
      resolution root drops the noise by three quarters. **A discrepancy found
      while reproducing:** the failure message names **three** anchors —
      repo-root, the file's own directory, the outermost enclosing `docs/` —
      where the module docstring advertises **four**. A reader trusting the
      docstring is being told the scanner checks something it does not; which of
      the two is wrong is part of this item.
      **Class B — prose shorthand only, and materially LESS severe than this
      item first claimed.** These red: the bare shape `docs/method/RECORD.md`
      with no sibling prefix, and `atelier/docs/method/REVIEW.md` naming the
      sibling without `../`. Both are references written as **prose shorthand
      rather than as paths** — 7 of the child's 45. The **correct relative
      shape `../atelier/docs/method/GUARDS.md` resolves fine**, because the
      repo-root-relative anchor lands on a real file wherever the estate is
      actually laid out as siblings, which is the house shape.
      🔴 **The correction, recorded rather than quietly folded in.** This item
      first claimed the correct relative form reds too, and called that the
      sharp end — *a child obeying the doctrine accrues a finding for obeying
      it*. **That was false, and the cause was an invalid control:** the
      throwaway probe repo had no sibling at the path the reference named, so
      the token had nothing to resolve to and the red was the probe's artefact,
      not the scanner's behaviour. The filing child falsified it from its own
      tree, where five references in exactly that form appear in none of its 45.
      Re-probed with the sibling present and it resolves. **This is the third
      recorded instance of a control not checked comparable before it was used
      to kill or confirm a hypothesis** — the recurring one, and the reason the
      claim is left visible here instead of being edited out.
      **And the child asked not to be credited with a check it did not make**
      (its words, unprompted): *"I only avoided the same class of error by
      accident. I had the real sibling on disk, so my probe was comparable
      without my having reasoned about whether it was."* Recorded because the
      lesson is otherwise the wrong one — **the estate got the right answer here
      from an accident of layout, not from anybody's discipline**, so nothing in
      this exchange demonstrates that the comparability check is being made.
      **Class C — token truncation, and the backtick discriminator this item
      first proposed is FALSIFIED.** Measured at HEAD: a **brace expansion**
      truncates (`docs/COLLECTING-{COMMVAULT,VMWARE}.md` → `docs/COLLECTING-`, <!-- pathscan:allow:missing-path: quotes the filing child's own path, which exists in that repo and not here; added 2026-10-03 by session d0d37dd6 (agent, on Mike's #96 answer) -->
      red) **whether backticked or not**, and a **trailing slash is stripped
      rather than exempting the token** (`docs/client/` → `docs/client`, red).
      A `*` glob is correctly excluded by the existing lookbehind and does not
      red. So the real discriminator is **which wildcard character** — `*` and
      `?` are handled, `{` is not — and backticks are irrelevant. The child's
      original framing, *parse artefacts*, was right in spirit and wrong in
      every detail; its count of 2 stands, its cause did not, and neither did
      this item's first correction of it.
      **Controls, so this is not read as "the scanner is broken":** a genuinely
      present path passed clean and a genuinely absent one was flagged
      throughout. Three specific resolution gaps, not a failed scanner.
      🚩 **Why it earns doctrine attention and not just a tuning ticket.**
      `pathscan` is warn-only, so nothing blocks — *that is the problem*. The
      child reports **46** findings, **0 of them real** (its measurement, in its
      repo, recorded as reported and **not** reproduced here — this session
      verified the three mechanisms, not the tally). A check that prints an
      unactionable page on every commit is the alarm-fatigue failure
      `PROPAGATION.md`'s own drift-check rationale names — *"a check that keeps
      re-surfacing old noise trains sessions to skim it"* — and it is training
      sessions to skim the one output where a real stale path would hide. It
      also fails `GUARDS.md`'s fourth requirement in spirit: at a 0%
      true-positive rate it neither makes a failure cheap nor forbids an act.
      📈 **The tally moved between the measurement and the filing, and that is
      the argument in miniature** (child's amendment, 2026-08-18). It was 45
      when measured and **46 an hour later**, because the child added one board
      item that referenced a path in the same shorthand style and it red
      immediately. Class balance unchanged — the new one is Class A. So **the
      noise floor rises with ordinary authoring**, at roughly the rate the repo
      writes prose about its own code; a fix that only clears today's backlog
      buys back a floor that refills.
      🎯 **What would count as fixed — and the resolution root alone is not
      it.** Class A's true-positive rate is not merely low, it is **zero across
      the whole corpus**, and that stays measurable after any fix. If the
      resolution root lands and the count falls to roughly a dozen with the
      remainder still all false, the check is **quieter but still at 0% true
      positives, and still not earning its place**. The number that vindicates
      it is a **real stale path caught after the noise is gone**. So the
      closing evidence for this item is a re-measurement showing both a lower
      count *and* a non-zero true-positive rate — not a lower count alone. The
      child has offered to file the re-measurement if it is the session that
      runs it.
      **Every child-side hatch is worse than the defect**, which is what makes
      this atelier's and not the child's: `.pathscanignore` blinds the check
      wholesale, 45 per-line markers tax every future author, and a third of the
      hits sit in frozen records that must not be rewritten retroactively.
      **Fix candidates, in the priority the second measurement supports** —
      deliberately not chosen here: add the package source root as a resolution
      root, auto-detected or declared (Class A, 33 of 45, clearly first) · add
      `{` to the wildcard lookbehind and decide whether a trailing slash should
      exempt rather than strip (Class C, cheap) · decide whether bare
      doctrine shorthand should be out-of-scope rather than missing (Class B,
      7 of 45, and the least clear-cut — the shorthand genuinely is not a path).
      🎯→✅ **RULED 2026-09-19 by Mike** (Class A), over the offered options of
      auto-detecting `src/` or leaving it: *"The declared per repo option but
      we make those repos add them by putting the work on their boards, and we
      consider blocking instead of warning"*. **Owed:**
      (1) **atelier** — `pathscan` reads extra resolution roots declared per
      repo in `.atelier-floor.json`, with a test and the config documented;
      (2) **the children** — the three repos with a `src/<package>/` layout
      (found by listing tracked `src/` trees across the siblings, 2026-09-19)
      each carry a board item, filed the same day, to declare their root once
      (1) ships;
      (3) **blocking** — whether `pathscan` should block rather than warn is a
      decision to *consider*, not taken: filed as `320/310` so it is weighed
      once the false-positive classes are gone, not while they still dominate
      the output. Classes B and C are unruled and stay open here.
      ✅ **PART (1) DONE 2026-09-20 — the item stays open for B, C and the
      re-measurement.** `pathscan` reads `roots.pathscan` from
      `.atelier-floor.json` (`{"paths": [...], "why": "..."}`), tried **in
      addition** to the three base anchors, so it can only drop a finding and
      never invent one, and a repo that declares nothing is bit-for-bit
      unchanged. `why` is mandatory; a path that escapes the repo or does not
      exist is a config error at exit 2, the fail-loud contract an unreasoned
      ignore glob already carries. `floor.py` never reads the key — an
      unrecognised top-level key passes through it unexamined (verified), so
      the scanner stays self-contained.
      **The anchor-count discrepancy is settled the honest way round:** the
      runtime message named THREE, the docstring FOUR, and **the message was
      right** — the docs anchor has two mutually exclusive forms, so no single
      resolution ever tries both. The docstring is corrected rather than the
      message rounded up to match a miscount.
      **Part (2)** — the three `src/<pkg>` children were given their own board
      items by the ruling sitting; at least one is confirmed present. **Part
      (3)** is `320/310`, still a decision.
      **What still closes this item:** the re-measurement the item already
      demands — a lower count *and* a non-zero true-positive rate. Classes B
      and C remain unruled.
      *review: ran — part (1)'s code cold pass `160/350` ran 2026-09-26
      (PASS-WITH-FINDINGS, 0 MAJOR, cycle closed); the class C fix below had
      its own pass, `160/490` (PASS-WITH-FINDINGS, 0 MAJOR). This line read
      "queued" until 2026-11-01, corrected by a non-author brief-writing
      session.*
      ---
      ⚖️ **2026-10-03: a class C fix was BUILT and HELD, not merged, as draft
      PR #96 (branch `qr-pathscan-fp`).** A queue run built it before reading
      closely enough that this item records class C as **unruled**, so it is
      offered as a ready option rather than landed. The branch expands a
      brace group and checks each alternative. The alternative named above is
      to exclude `{` the way `*` is excluded, which is a smaller change. On
      atelier's tree the count goes from 57 to 59. The two new findings are
      this item's own illustrative example, line 44 above, expanded into two
      files that do not exist. The trailing-slash question is untouched. 🎯
      Which shape is Mike's call, and the PR is merged, amended or closed on
      the ruling.
      ---
      ✅ **CLASS C FIXED 2026-10-03: expand-and-check, merged from PR #96 on
      Mike's answer** ("I will take your recommendation, but check the
      situation from the session transcript that requested it"). That was an
      answer to a session's options, not a ruling (`420/020`). Checked
      first against the filing child's own transcript (session `87c0ec36`,
      2026-08-18 10:25–10:30Z). The brace token there was **shorthand for
      two real files, and both exist in the child**. The child's stated
      principle was that a path checker must not hide a genuinely stale
      path. So expanding keeps that reference checked and comes up clean
      there, while excluding would silently stop checking it. Atelier's own
      count went from 57 to 59, and both new findings are this item quoting
      the child's example (line 44). That line carries a `missing-path`
      allow-marker, scoped to the one rule and recording who and when. A
      finer, span-level scope does not exist yet (`110/100`).
      **Still open here:** the trailing-slash question, class B, and the
      re-measurement this item names as its close.
      ---
      📏 **RE-MEASURED 2026-11-29 (session ae8b85f3, `atelier-21`, a headless
      Opus work run). The close condition is met: the count is lower, and the
      true-positive rate is not zero.** Read-only, with `tools/pathscan.py`
      at `origin/main` `7efa3001`, each repo's declared `pathscan` scope
      (default `docs`), records excluded by default. Counts only; no child is
      named, and the scratch scripts were not kept.
      - **Atelier:** 0 findings over 310 references (12 suppressed by
        reasoned markers), from 59 on 2026-10-03.
      - **Estate:** 26 repos had a scope on disk; 16 report findings, 803 in
        all. Per repo: 288, 168, 145, 110, 39, then 13 or fewer.
      - **By surface:** 175 on decision records, 383 on open board items, 245
        on live pages.
      - **A mechanical test for "real":** the named path existed in that
        repo's git history and is gone now. 308 of 803 pass it: 131 on
        decision records, 131 on board items, 46 on live pages.
      - **Judged by reading each line:** a seeded sample of 20 of the 46
        live-page hits held **3 clearly real stale paths** (architecture or
        spec text naming a code file that no longer exists), 2 probable, and
        15 written as history ("was", "retired", "is deleted", a quoted
        source, a file in another repo). So roughly 15 to 25% of those 46,
        about 7 to 12 real stale paths estate-wide, about 1% of all findings.
        The decision-record and board hits were not sampled: they are
        point-in-time by kind, which is `320/880`'s question, not this one.
      - **Class A:** 24 findings in 2 repos still resolve under
        `src/<package>/`. Six repos have that layout; one declares
        `roots.pathscan`. Ruling part (2) is the children's to do.
      - **Class B:** 111 findings name a path that exists in atelier (80 of
        them on live pages).
      - **Trailing slash:** 71 findings were directory tokens ending in `/`.
        48 of them are atelier shorthand (class B again) and 15 name a
        directory that once existed and is gone, so they are real-stale
        candidates: exempting a trailing slash would hide them.
      🔎 **Where the noise is now:** 558 of 803 (69%) sit on decision records
      and open board items, which name the tree as it was when written. That
      is `320/880` (parts 2 to 4); the evidence is copied there.
      🎯 **Owed to the principal, unchanged and now measured** (the 🔥 is
      dropped: the 0%-true-positive alarm no longer holds):
      1. **Class B, 111 findings.** Should a child's bare name for an atelier
         path (`docs/method/RECORD.md`) resolve against the atelier sibling,
         as one more anchor that can only drop a finding? Or stay a finding,
         so the author writes `../atelier/…`? *Recommended:* the extra
         anchor. It is a real file, and the trailing-slash count shrinks with
         it.
      2. **Trailing slash, 71 findings.** Keep stripping the slash and
         checking the directory (today's behaviour), or exempt such tokens?
         *Recommended:* keep checking, because exempting hides the 15
         once-real directories.
      Once these are ruled the item can close. Blocking (`320/310`) still
      waits on `320/880`, since most of today's red is records by kind.
      review: not warranted — a read-only measurement recorded on the board;
      no code or doctrine changed.
