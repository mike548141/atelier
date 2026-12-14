- [ ] ⏳ **Rule-4 cold re-check queued: the fixes for two MAJOR findings, how a guard's
      own-work convention is held (`GW1`) and how a standardise run tells a one-file board
      from no board (`TS1`).** Authored 2026-12-14 by queue run 4817868d (Opus 5.5
      orchestrating an Opus 5.5 worker), which queues this and neither briefs nor takes it.
      Owed reviews run in the next drain.
      *Scope:* one pass, scoped to the two fixes (`method/REVIEW.md` § *When a finding is
      fixed before use, and when fixes earn a re-check*). The findings still owed on
      `160/1510` and `160/1690` are not in it.
      - **Commitment:** every standardise and adoption run in the fleet tells a board's case by
        this text, and new guards choose how to recognise their own work from it.
      - **Worst failure:** a repo's one-file board is replaced by an empty index while every
        check reads green.
      - **Why the floor misses it:** no test reads the wording, `board.py` still overwrites a
        file with no marker and then checks green, and no scanner finds a forked convention.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/GUARDS.md` § *Where a guard recognises its own
      work by a convention*, `docs/build/REPO-STANDARD.md`, `skills/repo/create.md`,
      `skills/fleet/adopt-prompt.md`, `skills/fleet/worker-prompt.md`,
      `skills/fleet/sweep.md`, `CHANGELOG.md`: every commit on `main` after `0631eff1` up to
      and including the commit that lands this pointer.
      *Intent records:* this item (the bar's answers above),
      [`1510-rule-4-cold-pass-queued-guard-convention-and-point-of-use-wording.md`](1510-rule-4-cold-pass-queued-guard-convention-and-point-of-use-wording.md)
      and
      [`1690-rule-4-cold-pass-queued-template-scaffolds-the-store-board.md`](1690-rule-4-cold-pass-queued-template-scaffolds-the-store-board.md).
