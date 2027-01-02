- [ ] 🎯 **Rule-4 cold pass queued: `pdlistscan`, personal data in a public repo stands only where the closed list names it (`160/630`, slice 3 of `320/810`).** The authoring session (a
      principal-opened Opus 5.5 queue run, session d0ca5d24, 2026-11-09 UTC,
      which dispatched the worker that wrote it) queues this and does not
      take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/pdlistscan.py`, `tools/test_pdlistscan.py`, its registry entry in `tools/floor.py`, `tools/README.md` — the commit that adds `tools/pdlistscan.py`, on `main`.
      *Questions worth the pass's time:* whether a repo with no visibility key is rightly out of scope; whether a listed string in a file its entry does not name can be missed.
      *Intent record:* `160/630`, `320/810`, `260/050`.
      📝 BRIEF WRITTEN 2026-11-14 by session fb2c22e6 (Opus 5.5), a headless
      brief-writer started by an estate health sweep, orchestrator session
      58027096: `docs/reviews/2026-11-14-0238-pdlistscan-closed-list-cold.md`,
      with its `.deferred.md` sibling. Neither session may run the pass. Review NOT
      run. The pass waits for a criterion-passing cold Fable session and the
      principal's explicit permission for Fable work.
      🔒 CLAIMED 2026-11-15T19:53Z UTC for the cold pass, in Mike's weekly Fable drain
      (his `/fable-drain` order, 2026-11-16 06:53 NZDT; approval lapses at the
      reset, 2026-11-15 23:00 UTC). Orchestrator: a headless Opus 5.5 session
      started by drain session 21a271a5, a rule-4 off-tier orchestrator that
      holds the context partition, forms no finding and writes no severity.
      Reviewer: Fable 5.1, tier checked at selection, spawned by that
      orchestrator. Neither is a barred session (fb2c22e6, 58027096, d0ca5d24
      and what it started). The sibling is held out of the worktree until act 1
      is committed. The fleet probe over local child checkouts is read-only and
      reported by count and exit code only, naming no child. The item's "waits
      for the principal's explicit permission for Fable work" is met by that
      drain order.
      ✅ PASS RAN 2026-11-15 UTC (Fable 5.1 reviewer, both acts; sibling folded into
      `docs/reviews/2026-11-14-0238-pdlistscan-closed-list-cold.md`). Verdict **FAIL**:
      2 MAJOR (PN1, PN2), 4 MODERATE (PN3 to PN6), 4 minor (PN7, PN8, PN9, PN13), 4 notes
      (PN10, PN11, PN12, PN14); PN13 and PN14 formed at reconcile. Probes, re-runs and the
      fleet probe are in the verdict; the fleet is reported by count only.
      🛑 Standing MAJORs. PN1: a public repo that declares no visibility is out of scope and
      the floor's cross-check only goes partial, never red, so such a repo is unguarded; two
      public children were in that state on the day. PN2: a list written in any shape but
      atelier's exact grammar parses to zero entries and the run reports clean.
      🎯 Owed to Mike (rule 3: every finding is on self-authored guard code; none is applied
      by the building session). Plain ask, recommendation first:
      (1) PN1, how a repo comes into scope. Options: keep the declared visibility as the only
      key and make "nothing declared but GitHub says public" red in the floor; or let CI use
      GitHub's own answer, keeping the declaration for the offline hook. Recommended: both,
      ruled with the overlapping queued pass `160/1180` in view.
      (2) PN2: approve that an unreadable or empty list fails loud (a broken scan, not a clean
      one) and that children get a list template. Recommended: yes.
      (3) PN4: the standard says a repo with no list holds no exceptions; the scanner makes a
      missing list a blocking finding. Which rule stands? Recommended: decide one and sweep the
      standard, the child template and the scanner to match before the 2027-03-08 flip.
      (4) Approve PN3, PN5, PN6, PN7, PN8, PN9 and PN13 as one queued build item (narrow the
      exemption, refresh the stale fleet record and board a dated probe before the flip, read
      markers through leakscan's grammar, the minors). Recommended: yes. PN10, PN11 are
      floor-wide and go on the board against their class; PN12, PN14 are notes.
      Routing: the fixes are atelier build work for a fresh session (not the authoring queue
      run d0ca5d24); a re-pass triggers when they land.
      - Not landed 2026-12-20 under 420/060 (approved 2026-12-15): PN2 — reproduces at
        `e2e9ff37` (a list in another shape, or empty, parses to zero entries and the run
        is clean). The repair built (a list with no entry, or an entry with no `Data` or
        no `May stand in` bullet, exits 2) newly fails 1 of 24 child repos probed by exit
        code (23 the same). The class: a public child whose list is a deliberate
        "nothing is granted" list with no entry, which the standard's "a repo with no such
        file holds no exceptions" reads as allowed. So whether an empty list is a broken
        scan or a valid declaration is a choice, tied to PN4: his ruling first. The half
        that fails an entry missing a field newly fails none, and waits with it.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): PN3 — the `tools/` and
        `instruments/` exemption covers markers only and is keyed on `pins.looks_like_atelier`,
        not on one file by `leakscan`'s name, so a listed string there is a finding; the
        docstring and README say what atelier's own test checks and this does not. No
        re-check owed: the pass's MAJORs, `PN1` and `PN2`, are not fixed, and only their
        fixes can earn one (`320/1290`).
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): PN5 — the README's stale fleet
        sentence is gone. The dated probe it asked for already stands on `320/810` (*What
        remains: the flips and their probes*, 2027-03-08). No re-check owed: the pass's
        MAJORs, `PN1` and `PN2`, are not fixed, and only their fixes can earn one
        (`320/1290`).
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): PN6, in part — the marker is
        read by `leakscan.parse_allow`, so a mention in a code span is not one, and an unscoped
        marker over a blocking personal-data shape in a file no entry names is counted and named
        on every run. Probed over 24 child repos by exit code, today and with the date patched
        past the flip: no change. No re-check owed: the pass's MAJORs, `PN1` and `PN2`, are
        not fixed, and only their fixes can earn one (`320/1290`).
      - Not landed 2026-12-27 under 420/060 (approved 2026-12-15): PN6, making that unscoped
        marker a finding — a choice. It would fail atelier itself from 2027-03-08 on two lines
        that hold no person's data (a placeholder address and GitHub's own public one), and one
        public child on 15, and only he grants an entry.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): PN7 PN8 PN9 PN10 PN11 — binary
        files and paths that would not open are counted (the oversize half was fixed under
        `350/020`); the fixture list wraps a field, so a broken continuation reader fails the
        suite; an unknown `visibility` exits 2; a finding's path is printed through
        `report.safe_text`, a symbolic link is read as its target path, and undecodable names no
        longer raise; each finding carries its namespaced ID. No re-check owed: the pass's
        MAJORs, `PN1` and `PN2`, are not fixed, and only their fixes can earn one
        (`320/1290`).
      - Not landed 2026-12-27 under 420/060 (approved 2026-12-15): PN14 — the docstring and
        README now say that a file any entry names may carry any personal-data marker. Narrowing
        that changes what is stopped, so it is a choice.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): PN13 — `pdlistscan --staged`,
        which the floor's hook line now passes, judges every tracked file and the list as the
        commit will hold them, reading from the index where the working copy differs. No
        re-check owed: the pass's MAJORs, `PN1` and `PN2`, are not fixed, and only their
        fixes can earn one (`320/1290`).
