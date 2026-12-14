- [ ] 🎯 **Every guard declares the purpose it answers to, and proves it fires
      on its own grounding incidents — Mike's call, and it is the answer to the
      question he actually asked.** The axis is not narrow versus wide. It is
      what a guard is *organised around*: a detectable feature, or the purpose
      the feature proxies for. Neither is safe. Feature-based guards do not
      erode — they are born aimed off, and `datescan` is the measured case. But
      `stampscan` is the most purpose-shaped guard in the tree and enforces the
      **inverse** of its own doctrine, so purpose-shaped is not protective
      either. A purpose-based guard formalised wrongly is worse, because it
      looks principled and nobody re-derives it.
      **The defect is that the organising principle is undeclared.** Every
      registry entry already carries a `why`. It is printed and never compared
      to anything, and the asymmetry is the finding: **the estate demands a
      reason for weakening a guard and no reason for building one.** Read as
      purpose statements the sixteen strings split — some name an outcome, some
      restate the check's own mechanism in a purpose's clothes. The second kind
      has nothing to be tested against.
      **The one time a guard was tested against its purpose it found what eight
      rule-level findings had all missed.** That section labelled itself
      *(reviewer, mandatory)* and is mandated nowhere; it appears in one of 109
      review files.
      **Four fields, each with a working precedent in this tree:** the rule it
      serves, **by citation, never restated** — which would have caught the
      inversion on day one; the grounding incidents plus **a replay proving the
      check fires on them**, already mechanised in two scanners as canary
      suites; the **purpose gap** — what the rule needs that the check does not
      measure — already a convention in 7 of 15 docstrings; and the evidence
      window from item `010`.
      **Citation is not catch.** The accepted review of the inverted guard
      verified that it named its source correctly, and passed the tool.
      **External grounding, and it is unusually strong.** Reward-hacking theory
      gives a near-impossibility result: over all stochastic policies, two
      objectives can be non-divergent only if one of them is constant. A
      non-trivial proxy that can never drift from its goal essentially does not
      exist. So the answer is never a better proxy — it is measuring the gap.
      Property-based testing supplies the empirical half: hand-seeded fault
      studies rank validity-style properties worst, missing five bugs of eight,
      because a suite that only checks *the shape is well-formed* is satisfied
      by an implementation that throws all the data away.
      **A mandatory rationale field is shipped prior art, not a proposal.**
      Clippy requires a *"Why is this bad?"* section on every lint, with a
      *"Known problems"* slot beside it for the scope limits — which is exactly
      the purpose-gap field above. Sonar's rule format goes further: *"Why is
      this an issue?"* is its **only mandatory section**, and a validator errors
      on a rule that omits it. ESLint is the instructive outlier — it enforces
      document *structure* in continuous integration while mandating no
      rationale, and it is also the project that deprecated 77 rules in one
      stroke once their reason for existing had moved to another tool.
      **And the replay has a name in the literature: defect injection.** The
      established way to grade a rule set is to inject the defect class the
      rules exist to catch and count what they miss — every miss is a rule bug,
      and there is no ambiguity, because the injected defect is real by
      construction. The cheap first diagnostic from the same work is one this
      estate could run tomorrow: **what fraction of rules has even one test
      case that exercises it?** It caught two mature analysers at 79% and 73%.
      **A drift definition worth adopting with it.** Large-scale practice
      defines an *effective* false positive as a report nobody acted on,
      whether or not it was correct — so a guard has drifted when it is still
      right and still ignored. That is measurable here, and it is the bar the
      section's cost item says the estate currently has no positive branch for.
      **The honest cost is the same one item `010` names:** on this evidence at
      least four current guards fail the bar today.
      **FOLDED 2026-08-23 (Mike's PT1 ruling):** this item now also carries
      the homing of `GUARDS.md`'s fourth requirement — one declaration
      standard, not two, over the same registry entry: the slot beside the
      `why` field, its format (cheap-failure or forbids-the-act, alongside
      this item's wider fields), and the check that reads it land together
      as this item's build.
  - [ ] 💬 **Mike's answer, 2026-11-09 (to options queue run 722ac2e2 offered; an answer,
        not a ruling):** *"Everything, on every check now"* (not the recommended option): each check states all four fields now, purpose and proof it fires included, even where existing checks fail the bar. Also answers `115/010`, `300/040`. Not yet built.
  - [ ] ✅ **Design done 2026-11-09, build owed** (queue run d0ca5d24).
        `docs/method/GUARDS.md` § *What every check declares* states the standard
        and `docs/decisions/2026-11-09-1334-check-declaration-standard.md` gives
        the registry schema, the readers, the warn-first report, the split by
        check group, and the census of all 16 registry checks. All 16 fail the
        bar on at least one field and 56 of 80 fields are owed. No check changed.
        **Owed:** step 0, then groups A to D, then group E, in series on
        `tools/floor.py`. Group A needs the allow-marker question answered first.
  - [ ] ✅ **Step 0 landed 2026-11-10** (queue run d0ca5d24). `Declares` beside
        `why` on all 21 registry checks, `tools/floor.py`'s reader, `--list`
        column, `--declarations`, the `--json` key and the CI and `floorfleet`
        line. Warn-only, no exit code moved. Probe in `tools/test_floor.py`
        (`DeclarationSurfaceTest`) and on five children, one at a time.
        **What is stated:** Rule ✅ on the census's five resolves; the other
        rules, and each field below without a ✅ in the census, are `Unmet`
        with the reason. The open allow-marker question (`GUARDS.md` § *Before
        building a check*) is carried, not settled: `leakscan`, `sizescan`,
        `datescan` and the checks in Group E that lean on a marker state
        `window` as `Unmet` naming it. The five checks new to the registry
        since the census (`attribscan`, `pdlistscan`, `sweepscan`, `namescan`,
        `quotescan`) state their fields from their own docstrings and tests;
        none declares a posture, so each is `Unmet` there.
        **Owed:** groups A to D, Group E's remaining local checks; `reviewed`
        (a verdict reading each cited rule against its check) is what takes
        any rule from `resolves` to `met`.
  - [ ] 💬 **The allow-marker question is answered, 2026-11-12 UTC.** 💬 Mike's pick,
        2026-11-12 UTC, from options session d0ca5d24 offered: "Yes, reason required
        (Recommended)". An answer, not a ruling.
        A reasoned allow-marker brings the missing context inside the evidence
        window; `GUARDS.md` § *Before building a check* now says so. Group A is no
        longer waiting on it.
  - 📝 **Groups A to D landed 2026-12-14** (worker `qr-4817-declare`; no Fable review run).
        All 16 checks in the four groups now state grounding, purpose gap, window and posture, and
        13 cite a rule that resolves; `reviewed` is still empty, so no rule reads `met`. Counts across all 22 registry checks, before to after: rule resolves 8 to 16,
        grounding 4 to 17, purpose gap 14 to 21, window 5 to 19, posture 2 to 16. Each replay was
        shown to fail when its detection is broken. Five new replay classes, synthetic data only.
        **Left `Unmet`, with the reason written:** `linkscan` and `wrapscan` rules (no doctrine text
        states them; the rule lives in the tool's docstring and in the invariant-candidates record),
        and `pathscan`'s rule, which no doctrine text states and whose source, S2, exempts
        inline-code examples where the check reads backtick spans as live claims.
        **Checks whose behaviour does not match the rule they cite:** `datescan` cannot fire on the
        incident its rule is grounded in (a valid date stamped from local time); `sizescan` reads an
        unrecognised scope word on its marker as unscoped, where `GUARDS.md` says a scoped typo fails
        closed (kept until `115/230` is ruled); `pathscan` cannot see a bare top-level directory
        outside its known list (post-method B11). **Stale text found, fixed at landing:** `conflictscan`'s
        registry comment says tool-call markup never blocks, where its docstring and tests say it has
        since 2026-11-29; `leakscan`'s docstring cites a `REPO-STANDARD.md` heading that does not
        exist.
        **Held back by** `160/1300` (EW13, EW14) and `160/1430` (CD1, CD13): board-item and path
        citations are used where no other home states a rule, and are exposed to the archive move
        (EW14); a path incident passes for any existing file (CD13), so each replay was proven by
        hand instead of by the reader. **Also touched:** `test_floor`'s marker-question guard asserted
        that `leakscan`, `sizescan` and `datescan` keep an `Unmet` window, which this item resolves.
        **Still owed:** group E, and `reviewed`.
        review: not warranted — `--declarations` is a report that gates nothing, and the
        `reviewed` field is the pass that will read each rule against its check.
