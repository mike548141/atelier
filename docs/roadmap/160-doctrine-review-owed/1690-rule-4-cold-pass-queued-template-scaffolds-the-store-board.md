- [ ] 🎯 **Rule-4 cold pass queued: the repo template scaffolds the per-item
      board (`010/240`).** Built by a worker of an orchestrated run (Opus 5.5,
      principal-opened, 2026-11-20 UTC), which queues this and does not take
      it or brief it. **Needs a brief.**
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* doctrine and template cold pass, per `method/REVIEW.md`
      rule 4.
      *Delta, scoped to paths:* `docs/build/templates/docs/ROADMAP.md`,
      `docs/build/templates/docs/roadmap/` (the legend, the starter section
      and the starter item), `docs/build/templates/docs/SESSIONS.md`,
      `docs/build/templates/docs/ARCHITECTURE.md`,
      `docs/build/templates/README.md`, `docs/build/README.md`,
      `docs/build/REPO-STANDARD.md` (the `roadmap/` bullet and both
      processes), `skills/create-repo/SKILL.md` (step 4 and the standardise
      section), `tools/test_templates.py` (`TemplateBoardTest`),
      `CHANGELOG.md`: the commit that closes `010/240`, on its worktree
      branch.
      *What to test hardest:* that a repo scaffolded from the template, by the
      skill's own steps, passes `board.py --check` and the floor with no hand
      edit; that the committed index cannot go stale against the starter
      files without a test failing; that the standardise path cannot
      overwrite an existing board or leave a one-file board in place; and
      that the child-facing legend carries nothing the full legend would
      contradict.
      *Finding prefix:* `TS` (no `TS1` under `docs/reviews/` or
      `docs/roadmap/` on 2026-11-20).
      *Intent record:*
      [`../010-board-store-migration-per-item-files-mik/240-the-repo-template-still-scaffolds-the-old-board.md`](../010-board-store-migration-per-item-files-mik/240-the-repo-template-still-scaffolds-the-old-board.md).
      No brief yet: a brief-writer this run did not start writes it. **Drain
      priority: not set by the principal; this run suggests low.**
      *Claimed 2026-12-13T09:26Z* for the cold pass, in the principal's drain of 2026-12-13 (his words,
      verbatim: *"If we have a working and safe path to use API and/or batch API, there are any
      reviews that are suitable without reducing the integrity or quality of reviews. You can do
      those reviews using Batch and API from now for at least 100 dollars of API credit"*), which
      is the approval this item waits for. Orchestrator: headless session
      a55c596c-7d59-41e5-a2ef-3b6f9223a727 (Opus 5.5, a rule-4 off-tier orchestrator; it holds the
      context partition, forms no finding and writes no severity), started by drain session
      88e24f68-e97d-4145-82fa-e8ed10d5d730 (Opus 5.5), which wrote no brief and no delta. Neither
      is on the brief's barred list. Reviewer: one Fable subagent, the newest version (exact model
      id in the verdict, as it reports it). Held sibling: already outside the tree, never
      committed; released after act 1 is committed.
      - [x] **Review:** brief [`2026-11-29-1932-template-scaffolds-store-board-cold.md`](../../reviews/2026-11-29-1932-template-scaffolds-store-board-cold.md) — PASS RAN 2026-12-13, folded.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; run in the principal's 2026-12-13 drain.
      🎯 **PASS RAN 2026-12-13 (Fable reviewer, `claude-fable-5-2`; headless orchestrator
      a55c596c-7d59-41e5-a2ef-3b6f9223a727, Opus 5.5, off-tier, formed no finding): FAIL,
      8 findings: 1 MAJOR, 2 MINOR, 5 LOW (`TS1`–`TS8`).** Act 1 `df5eba57`; verdict unchanged
      at reconcile, one LOW (`TS8`) formed there; sibling and the reviewer's log folded into the
      verdict. The new-repo path passed every probe; the FAIL sits in the standardise text.
      *Standing MAJOR:* `TS1`, the two standardise cases overlap: a one-file-board repo has no
      `docs/roadmap/`, so "seed the store, then `board.py --rebuild`" applies to it, and in a
      scratch repo the rebuild replaced a four-entry board with an empty one while every check
      read green.
      *Mike's to rule (rule 3; all 8, nothing applied):* MAJOR `TS1` (counsel: make the cases
      disjoint in the skill, the standard and the adoption prompt, saying a one-file board is
      never rebuilt or seeded until its entries are item files; a rebuild that refuses to
      overwrite an unmarked index belongs to the generator's pass `160/1670`); MINOR `TS2` ("the
      store conversion" names an end state, not a procedure, and no tool converts a live
      one-file board), `TS3` (the child legend is an unstamped second copy of atelier's legend,
      already missing the parked status, and no test reads its meaning); LOW `TS4` (two shapes
      for "no board", and the starter placeholder commits green unreplaced), `TS5` (the step-4
      commands name no root, so run elsewhere they rewrite another repo's index), `TS6` (the
      standard's new-repo step 3 names a command that cannot resolve there; fails loudly),
      `TS7` (two legend wordings), `TS8` (the "never overwrite" sentence protects item files
      only; a wholesale copy replaced a store-form repo's own legend).
      *Routing:* fixes, if he rules them, go to a build session that wrote none of this pass or
      the delta; a fixed MAJOR earns a re-check under `REVIEW.md` § *When a finding is fixed
      before use, and when fixes earn a re-check*. The principal's ask is owed: one plain
      briefing over the 8, the MAJOR first, with the verdict's counsel as the recommendation;
      the pass does not wait on it.

      💬 **Answered 2026-12-14 (NZDT): the principal accepted Claude's
      recommendation; this is not a ruling.** `TS1` only: make the two standardise
      cases disjoint, so a one-file board is never rebuilt or seeded before its
      entries are item files. The words, verbatim: *"yes to all but please be clear
      that this is the princiapl accepting your recommendation, not a ruling I've
      made. And as far as informed consent goes you have given me very little
      information (I've only see the 7 numbered bullet points above under the
      heading "Decisions for you", I don't have any other context or information in
      my head to better understand these)"*. The reservation stands beside the yes:
      the principal had seen one line on this, not the findings. Every other finding
      here was not put to the principal and is still owed. The fix goes to a build
      session that wrote none of this, and earns its own re-check.

      **Done 2026-12-14 (UTC), `TS1` only, the accepted recommendation above, by a
      build worker that wrote none of the delta.** The cases are now three, told apart
      by what is on disk, first match wins: a one-file board (a `docs/ROADMAP.md`
      without the generated marker, whatever sits beside it, or a root `ROADMAP.md`
      with no store), the store form, no board. The test has one home,
      `docs/build/REPO-STANDARD.md` § *Process — standardise an existing repo*, step 3;
      `skills/repo/create.md`, `skills/fleet/adopt-prompt.md`, `worker-prompt.md` and
      `sweep.md` point there and carry the one line "never seeded or rebuilt before its
      entries are item files". *Checked in scratch repos, following the text to the
      letter:* (a) no board: seeded, rebuilt, check green; (b) a one-file board of four
      entries: untouched, 4 of 4 kept, still a one-file board when half converted
      (where the `board` check is red and asks for the rebuild), 4 of 4 in the index
      once all four were item files; (c) a store of four: byte for byte unchanged. A
      root `ROADMAP.md` and a half-seeded repo also kept 4 of 4. Control, the old text
      on the same board: 4 entries to 0, exit 0. *Left:* no test reads this wording;
      `board.py` still overwrites an unmarked index (`160/1670`); `TS2`–`TS8` are still
      owed, `TS2` (no written conversion procedure) the nearest. This fix earns its own
      re-check.

      The review bar for the two fixes, `TS1` and `GW1` (their re-check is `160/2100`):
      - **Commitment:** every standardise and adoption run in the fleet tells a board's case by
        this text, and new guards choose how to recognise their own work from it.
      - **Worst failure:** a repo's one-file board is replaced by an empty index while every
        check reads green.
      - **Why the floor misses it:** no test reads the wording, `board.py` still overwrites a
        file with no marker and then checks green, and no scanner finds a forked convention.

      The re-check is briefed on `160/2100`: [`2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.md`](../../reviews/2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.md),
      2026-12-20, waiting on the principal's approval of the review tier.
