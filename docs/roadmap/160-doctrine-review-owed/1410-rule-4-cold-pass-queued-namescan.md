- [ ] 🎯 **Rule-4 cold pass queued: `namescan`, private names in branch names and commit titles, warn-first (`160/360` NP2, `320/810`).** The authoring session (a
      principal-opened Opus 5.5 queue run, session d0ca5d24, 2026-11-09 UTC,
      which dispatched the worker that wrote it) queues this and does not
      take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/namescan.py`, `tools/test_namescan.py`, its registry entry in `tools/floor.py` — the commit that adds it, on `main`.
      *Questions worth the pass's time:* whether its name sources can leak through the check itself; whether a private repo's own name in its own history is correctly out of scope.
      *Intent record:* `160/360`, `320/810`.
      📝 BRIEF WRITTEN 2026-11-14 by session 51ccf0f9 (Opus 5.5), a headless
      brief-writer started by an estate health sweep, orchestrator session
      58027096: `docs/reviews/2026-11-14-0239-namescan-private-names-branches-titles-cold.md`,
      with its `.deferred.md` sibling. Neither session may run the pass. Review NOT
      run. The pass waits for a criterion-passing cold Fable session and the
      principal's explicit permission for Fable work.
      ✅ PASS RAN 2026-11-15 UTC in Mike's weekly Fable drain: a Fable 5.1
      reviewer, spawned by a headless Opus 5.5 orchestrator started by drain
      session 21a271a5 (off-tier, held the partition, formed no finding).
      Verdict **FAIL**, 14 findings: 2 MAJOR (NS1, NS2) · 4 MODERATE (NS3–NS6)
      · 4 minor (NS7–NS10) · 4 note (NS11–NS14, two formed at reconcile).
      Verdict, reconcile and folded sibling:
      `docs/reviews/2026-11-14-0239-namescan-private-names-branches-titles-cold.md`.
      *Standing MAJORs, both bearing on the 2027-05-03 flip:* NS1, the match
      cannot see a listed name in the shapes a branch name takes (`_`, digits,
      case changes, multi-word terms); NS2, pull-request titles, refs named at
      push and rebase or cherry-pick replays are read nowhere the term list
      lives, and the claim sites do not say so.
      🎯 *Owed to Mike (rule 3: the author applies nothing; every finding is
      his to rule).* Plainly: this check is meant to stop a private repo's or
      client's name showing up in a public repo's branch names or commit
      titles, and on 2027-05-03 it starts blocking commits by itself. The
      review found it misses the commonest branch-name spellings and never
      looks at pull-request titles, while its wording suggests full cover.
      Options: (a) fix NS1 and state NS2's gaps before the flip date, keeping
      the date; (b) hold the flip until NS1 and NS2 are fixed; (c) let it flip
      as built. Recommendation (the reviewer's counsel): (a), with NS3–NS10 as
      one follow-up batch. Nothing is applied until he rules.
      *Routing:* fixes are atelier tool work (`tools/namescan.py`,
      `tools/commitmsg.py`, `PROPAGATION.md` NS10); NS6 (two forge-public
      children undeclared) is a floor scope-key item; NS7 and NS8 touch
      shared helpers that `quotescan` inherits.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): NS9 — the range plane reads
        history as stored, so a `#`-led title is read; the same fault as `160/1390` MP1, fixed
        once there. Re-check owed, in a drain he orders.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): NS1 — titles and branch names
        are also read for the listed terms with `_`, digit, punctuation and camel-case seams
        opened into spaces. Probed over 24 child repos, 2,877 recent titles and ref names: no
        new hit. Re-check owed, in a drain he orders.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): NS2, the wording half only —
        the docstring, README, floor comment and changelog state the places read nowhere
        (pull-request titles, refs named at push or renamed, rebase and cherry-pick replays,
        clones without the hook). Reading any of them is the unread-places half, under his open
        choice 2 (420/060), not built; no date changed. Re-check owed, in a drain he orders.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): NS7 — `commitmsg.commits` reads
        a `--range` spec as revisions only (`--end-of-options <spec> --`); the same fault as
        `160/1420` QT4, fixed once there. Re-check owed, in a drain he orders.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): NS3 NS4 NS5 NS8 — the docstring
        and README say the CI plane holds no term list and sees shapes, not names; an exemption
        is read from the body only, its reason on the marker's own line; the branch and range
        tests assert the finding line; the unparseable-marker note stops at the colon for a
        marker that takes no scope, so it no longer echoes a name. No message in 24 child repos
        or here carries the marker, so no exemption changed. Re-check owed, in a drain he
        orders.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): NS10, the `PROPAGATION.md` half
        — § *Pointing up* says `namescan` reads the title and branch at the commit, and what
        nothing reads. The same section's reference to `GUARDS.md`, which held no such text, is
        gone. Re-check owed, in a drain he orders.
      - Already fixed, checked 2026-12-27 under 420/060 (approved 2026-12-15): NS7 and NS9, each
        by the entry above; their tests pass.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): NS3 and NS10, the
        `tools/floor.py` halves — the registry comment says the CI plane holds no term list and
        sees shapes, not names; the check's declaration cites `PROPAGATION.md` § *The route*,
        whose rule 2 keeps a private repo's names off branches, titles and bodies. Re-check
        owed, in a drain he orders.
      - **Re-check briefed 2027-01-02 UTC, review NOT run; waiting on the principal's approval of
        the review tier:**
        [`2027-01-02-1230-namescan-major-fixes-recheck-cold.md`](../../reviews/2027-01-02-1230-namescan-major-fixes-recheck-cold.md),
        finding prefix `NR`. It covers `NS1`, the wording half of `NS2`, and every other repair
        recorded above, as they stand at `6350adee`. Its held-back sibling is user-local, outside
        the repo, every worktree and every scratchpad. Written by headless Opus 5.6 brief-writer
        `d293351f`, started by a fleet health sweep (orchestrator session
        c569bb71-4321-4a72-949f-63b12b8cb34e). Neither may run it, nor may any session this item
        names or any that wrote part of the subject.
        - It names the reviewer's effort as `high` and gives the command that reads it back from
          the reviewer's transcript. A verdict at any other effort is not accepted.
        - Outside it: whether to read the places `NS2` names, his open choice (`420/080`), and how
          the message plane decides which lines git keeps (`160/1390`, briefed on its own).
      - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: namescan's fixes NS1 and NS2
        - Commitment: no private name in a public repo's branches and titles
        - Worst failure: a private name is published and cannot be taken back
        - Why the floor misses it: names take open-ended shapes, and a miss prints clean
