- [~] 🎯 (claimed 2027-01-02-1758, session 94708ddd, wt: atelier-qr-9470-later) **Rule-4 cold pass queued: the plain-tree walk counts what it prunes, and two
      scanners warn on it (`320/900`).** The authoring session (f8dd3843, `atelier-31`,
      Opus 5.5, principal-opened by `/atelier:work run`, whose Opus worker wrote it) queues this
      and neither briefs nor takes it.
      *Tier:* Fable, the principal-named review tier, checked at selection; it runs only on
      his approval (the general Fable hold).
      *Pass type:* code, per `method/REVIEW.md` rule 4: a change to the walk every scanner
      shares. Can the count be wrong in the direction that hides files (a floor reported as
      exact, a git-mode zero passed off as measured), and is git mode's yielded set truly
      unchanged?
      *Delta, scoped to paths:* `tools/filewalk.py`, `tools/report.py`, `tools/secretscan.py`,
      `tools/leakscan.py`, their tests, `tools/README.md`, `CHANGELOG.md`: every commit on
      `main` after `ddba7cde` up to and including the commit that lands this pointer.
      Widened 2026-11-27 by `115/560` (git mode counts what the skip names drop, one open
      pass per subject): the same paths plus `tools/conflictscan.py` and its test, up to
      and including the commit that closes `115/560`. Intent record for that part:
      [`../115-guardrail-architecture-mike-commissioned/560-git-mode-skips-untracked-files-under-skip-named-dirs-uncounted.md`](../115-guardrail-architecture-mike-commissioned/560-git-mode-skips-untracked-files-under-skip-named-dirs-uncounted.md).
      *Intent record:*
      [`../320-child-filed-findings-via-pointing-up/900-hand-up-scanner-walk-prunes-directories-uncounted.md`](../320-child-filed-findings-via-pointing-up/900-hand-up-scanner-walk-prunes-directories-uncounted.md).
      - [ ] ⏳ **Review:** brief [`2026-11-29-1942-pruned-directory-count-cold.md`](../../reviews/2026-11-29-1942-pruned-directory-count-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - **Claimed 2026-12-27T16:18Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session 415900f1, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (the brief-writer `8a554ca5` and its workers, `f8dd3843`, `4ce066ba`,
        their workers and everything they started). Reviewer: one fresh Fable subagent (the
        newest version; its exact model id goes in the verdict as it reports it). The held
        sibling is outside the repo (it was never committed) and is released only after act 1
        is committed.
      - ✅ **PASS RAN 2026-12-27 UTC — Not ready to use (as the publish gate the changelog
        offers), 1 MAJOR · 6 MINOR · 2 NIT (`WP1`–`WP9`).** Reviewer: one fresh Fable subagent
        (`claude-fable-5-2`), both acts; act 1 committed `c87851f0` before the held sibling was
        released; sibling and review log folded below the verdict in the
        [brief](../../reviews/2026-11-29-1942-pruned-directory-count-cold.md). Sound as a count
        of what it names, and it meets the hand-up's ask in full; the yielded set is unchanged
        and exit codes are unchanged. NOT DONE: `/security-review` (discharged on grounds, the
        code-altitude read done by hand).
        **Standing MAJOR:** `WP1` — a zero count does not mean the tree was read: gitignored
        files (git mode) and any directory holding a `.git` file (both walks) are unread and
        uncounted, the output does not say which walk ran, and the changelog offers the count
        to a tree publisher as its gate (shown by command: three scanners exit 0, clean, zero
        pruned, over a synthetic key in a gitignored `.vscode/` and `.env`).
        MINOR: `WP2` (an unreadable directory makes the count a floor printed as exact), `WP3`
        ("a linked worktree is not counted" fails under a skip name; the two walks disagree),
        `WP4` (four mutants that hide files leave the tests green), `WP5` (the pruned part is
        no longer last in `secretscan`'s line since `ba7cb05a`; README and changelog still say
        so), `WP6` (the count names no directory), `WP7` (`skills/repo/scan.md` has no report
        state for a coverage warning). NIT: `WP8` (overlapping targets double-count), `WP9`
        (the homes for "not counted" disagree). Nothing applied (rule 3).
      - 🎯 **Owed ask (principal's, rule 3: the walk every scanner shares and a check read as
        safe):** rule on `WP1`–`WP9`, each fix or decline, from the verdict's *Final verdict*
        and *Follow-up checklist*. The reviewer's counsel: `WP1` and `WP2` are of the silent
        kind and fixed before the count is next offered as a publish gate (reword the adopter
        action and README first; then count `.git`-file directories, ignored entries and
        unlistable directories as their own parts and print which walk ran); a re-check is
        owed for `WP1` alone once fixed. Design calls named as open: one rule for `.git`-file
        checkouts in both walks (`WP3`, counsel: count them, under their own part), and
        whether the fallback reads `.vscode/` and `.idea/` instead of counting them (`WP6`).
        The reviewer routed `WP1` in this public file as a documented limit outside
        `SECURITY.md`'s private path (the README already says those files are not read).
        Also named for the board, outside the delta: the ordinary walk drops an unreadable
        directory in silence; `publishscan` on a plain tree says nothing can be published and
        exits 0. Recommendation (orchestrator, on form only; it formed no finding): take the
        reviewer's checklist order. Routing: the fixes picked become build items under `115`
        (guardrail architecture), with the two outside-the-delta observations filed as their
        own items.
