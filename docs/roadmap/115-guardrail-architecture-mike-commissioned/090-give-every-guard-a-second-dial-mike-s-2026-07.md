- [ ] **Give every guard a second dial — the standing consequence of Mike's
      2026-07-28 correction, carried across the whole fleet.** The
      scanner-precision track was opened on the premise that a false positive on
      a correct line trains someone to write an allow-marker, and that is how a
      scanner's output stops being read. Mike corrected the premise itself:
      *"it assumed one dial. Precision is only forced to trade against coverage
      while a scanner's sole response is block."* That correction has been
      applied to the credential scanner's tier and nowhere else systematically.
      **Why it is the cheapest real win available.** The case-file's worst
      outcome is not noise, it is silent coverage loss: with block as the only
      response, the only way to stop crying wolf is to shrink detection. The
      credential scanner did exactly that, and the record names the failure shape
      — *a coverage narrowing settled at tool altitude*, recorded in a code
      comment where it never reached the principal. Every guard still holding a
      single dial can reach the same outcome the same way, and nothing on the
      board would show it.
      **How it composes with the evidence-window rule above.** The window
      predicate explains why the false positives exist; the one-dial defect
      explains why they turn into damage rather than friction. Both are needed:
      widening a window without a second dial still forces the trade, and adding
      a tier to a guard that cannot see its licensing context still fires
      constantly, just more quietly.
      **Not started here.** Scoped as an audit first — which registry entries
      have a response tier separate from detection, and which conflate them —
      because the estate's own rule is that recurrence earns the check, and the
      recurrence count for this class has never been taken.

      🔎 **The audit, run 2026-10-16** (a read-only Sonnet pass over the
      code and the README. The orchestrator re-checked its four sharpest
      citations against the code before recording it). A guard has a
      *second dial* when a finding's response, block or report-only, is set
      separately from detecting it. The registry's `advisory=` field is a
      different dial: it switches the whole scanner, so it was counted
      apart.
      - **Tally.** Of the 16 registered guards, **2 have two dials**
        (secretscan, whose only advisory rule is `low-variety-entropy`, and
        sizescan). **13 have one.** `board` is N/A: it checks exact
        equality, so there is nothing to trade. Of the 3 unregistered
        guards, blockscan has two dials, and stampscan and signscan have
        one.
      - **The recurrence count this item asked for.** 9 of the 15 one-dial
        guards carry a code comment recording coverage that was narrowed,
        or declined, to stop false positives: leakscan, linkscan,
        reviewscan, publishscan, datescan, wrapscan, spellscan, harvestscan
        and pathscan. Two of them record a principal's ruling: harvestscan's
        scope cut and wrapscan's scope. The other seven were settled at
        tool altitude, which is the shape Mike's correction named.
      - **Ranked by what is lost silently today:**
        1. **leakscan.** It has no advisory tier (`leakscan.py:346`), yet
           rules were withdrawn or narrowed for noise: the `diagnosis` key,
           ipv6 and nz-address. A child may `--disable` a whole rule class,
           and the README suggests that for networking repos. Its
           `severity` field is computed but never used for the response.
        2. **datescan.** It blocks, and its docstring names a deliberate
           silent miss: a bare "today" with no date cue now passes
           (`datescan.py:117-121`). Every `>` line is exempt.
        3. **harvestscan.** It is warn-only, and was still cut to 6 of 429
           roadmap commits in scope, because the only lever left was scope.
        4. Lower: publishscan (path classes left out rather than demoted),
           spellscan and wrapscan (excluded surfaces), licenscan (cheapest:
           the severity data already exists), linkscan and pathscan (named
           residuals).
      - **Code and text disagree in three places.** These are filed
        separately as `115/290`, not fixed here.

      🎯 **What is left is Mike's call.** Which guards get a second dial,
      and in what order, is a posture choice on blocking guards. leakscan
      is the personal-data boundary, where `SECRETS.md` § *The boundary's
      posture* says to over-flag. The audit's recommendation is leakscan
      first, then datescan. licenscan's dial comes almost free with
      `115/290`.

      ✅ **Answered 2026-10-16, at the close of the queue run: leakscan
      first.** The device question set out the audit's ranking and what
      each choice changes. It offered leakscan first, datescan first, or
      not now, and Mike picked "leakscan first", the recommended option.
      That is his *answer*, recorded as such. **The build is owed:** a
      report-only tier in leakscan for its low-confidence rules. The
      audit's candidates are `ipv4`, `nz-address`, `nz-phone`,
      `coordinates`, `nz-ird`, and the withdrawn `diagnosis` key. Those
      rules would then report rather than be disabled, and a child's
      `--disable` of a whole class should be weighed against that. It
      uses `severity`, which leakscan already computes. It is first-of-kind
      on the personal-data boundary, so it gets a design note and the
      capable tier, and its blast radius is measured across the children
      before landing. datescan and harvestscan follow.

      🛑 **Build held 2026-10-16 (1501 UTC queue run): the answer meets an
      earlier ruling it was not briefed on.** Before claiming the build, the
      run read `docs/method/SECRETS.md` § *The boundary's posture*. It says
      `leakscan` "gains no advisory form, and that asymmetry is now decided
      rather than incidental — the fit being that a leak of personal data is
      the one exposure no rotation undoes." That sentence is Mike's ruling on
      finding EI6, 2026-07-29 ("RULED: accept all three", in
      `docs/reviews/2026-07-29-1243-e6-intent-cold.md`), landed in
      `68b7e9b`. The same section says the blocking set never shrinks. The
      audit above ranked leakscan first without citing either, and the device
      question that carried its ranking did not mention them. So the
      2026-10-16 answer was given unbriefed on the point that decides it.
      Mike can change his ruling; he has to be told he would be. Two readings
      of a build exist, and they differ on exactly that point:
      - **additive only:** rules that are withdrawn or switched off today
        (the `diagnosis` key, a child's `--disable` of a whole class) come
        back as report-only, and nothing that blocks today stops blocking.
        This widens coverage but is still the advisory form EI6 ruled out.
      - **demotion:** low-confidence rules that block today (`ipv4`,
        `nz-address`, `nz-phone`, `coordinates`, `nz-ird`) report instead.
        This shrinks the blocking set on the personal-data boundary.
      🎯 **Owed to Mike, re-briefed, at the run's close:** keep EI6 (no
      leakscan dial; datescan becomes the first second dial), lift it for the
      additive-only form, or lift it fully. Nothing is built until then.

      ✅ **Answered 2026-10-16, re-briefed, at the 1501 run's close:
      report-only for rules that are off, nothing demoted.** The device
      question set out the EI6 ruling (2026-07-29: leakscan gains no
      advisory form, because leaked personal data cannot be rotated), said
      that the 2026-10-16 question had not shown it, and offered three
      options: report-only for off rules, keep EI6, or demote noisy rules
      too. Mike picked "Report-only for off rules", the recommended option.
      That is his *answer*, recorded as such. It lifts EI6 for this narrow
      case only. **The build is owed, first-of-kind, capable tier, design
      note first:** rules that are off today (withdrawn ones such as the
      `diagnosis` key, and a child's `--disable` of a whole class) report
      without blocking. Nothing that blocks today stops blocking. A test
      pins that, so the blocking set cannot shrink. `SECRETS.md`
      § *The boundary's posture* is amended in the same landing to state
      the narrowed asymmetry, and that landing queues its own rule-4 pass.
      Measure the blast radius across the children before landing.

      ✅ **leakscan landed 2026-11-03 (queue run 4c65083c): rules that are
      off report without blocking.** Built to the re-briefed answer above. A
      rule a repo turns off with `--disable`, and the withdrawn
      `diagnosis-key`, still run; each hit is listed and counted on every
      run, the board carries the count, and none moves the exit code.
      Nothing was demoted, and `test_leakscan.BlockingSetPinned` pins every
      rule that blocked. Design note: `tools/leakscan.off-rules.design.md`.
      `SECRETS.md` § *The boundary's posture* is amended in the same
      landing. Blast radius, measured before landing over the estate's 30
      repos (34 runs): no exit code or blocking count moved; new
      report-only counts in 6 repos, the largest 2,662 (the design note's
      2,652 in a disabled class plus 10 `diagnosis-key` in the same repo:
      one measurement, two sums; noted 2026-12-20, `160/994` LO8). The
      rule-4 pass is
      queued as `160/994`. **Still open here: datescan and harvestscan,**
      which the first 2026-10-16 answer said follow. Not started. Their
      order and posture have not been put to Mike.
      ✅ **Answered 2026-11-03, through the decision device at queue run
      4c65083c's close: "Carry on to datescan".** The question said this run
      had built leakscan's tier, and asked whether the 2026-10-16 "leakscan
      first" answer carries on to datescan and harvestscan or each needs its
      own go; the options were each its own go (recommended), carry on to
      datescan, or stop at leakscan. That is his *answer*, recorded as such.
      It covers datescan, built the same way: nothing that blocks today stops
      blocking. harvestscan is not covered by it and still needs its own go.
      ✅ **datescan landed 2026-11-03 (queue run 4c65083c): what a
      blockquoted line let pass now reports without blocking.** Built to the
      answer above, the same way as leakscan. Every check now runs on a `>`
      line; each hit is listed and counted on every run, the board carries
      the count, and none moves the exit code. Nothing was demoted, and
      `test_datescan.BlockingSetPinned` pins every check that blocked. The
      bare "today" with no date cue is **left out**: about 2,650 hits across
      the estate, nearly all the "currently" sense, so as a report it would
      be a flood. Design note: `tools/datescan.off-rules.design.md`, which
      also names a hook-plane-only report of it as an untried option. Blast
      radius, measured before landing over the estate's 30 repos (31 runs):
      no exit code or blocking count moved; new report-only counts in 5
      repos, the largest 28. The rule-4 pass is queued as `160/988`.
      **Still open here: harvestscan, which waits for Mike's own go.** The
      2026-11-03 answer did not cover it.
