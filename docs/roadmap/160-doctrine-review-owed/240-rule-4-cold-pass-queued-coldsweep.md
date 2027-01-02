- [ ] 🛑 **The coldsweep pass RAN 2026-08-17 and the cycle stays OPEN — three
      MAJORs stand; SW1–SW11 await Mike's ruling round.** The rule-4 Fable code
      cold pass (taker: a cold session Mike opened 2026-08-17 1321 UTC on the
      Fable tier, running the brief a *different* cold session wrote at 0955
      UTC, under a Fable-orchestrator-held context partition — reviewer and
      orchestrator both on the named tier) returned PASS-WITH-FINDINGS —
      3 MAJOR / 5 MODERATE / 2 minor / 1 note after reconcile (SW11 MODERATE
      added at reconcile from a seeded question and verified in code; SW9
      raised note → minor on a live instance one day after landing) →
      [`reviews/2026-08-17-1000-coldsweep-cold.md`](../../reviews/2026-08-17-1000-coldsweep-cold.md).
      The happy path — repo-root `--root`, relative excludes, atelier's layout,
      no nested repos — is correct: selftest OK, Python 1,344 / node 235, both
      floor planes green, the 289 barred-file count reproduced at the landing
      commit. Off that geometry **the bar silently does not apply while the
      provenance line says it did**, and that class is all three MAJORs:
      SW1 — an absolute, `..`, case-different or mistyped `--also-exclude`
      excludes nothing, no warning, and the absolute machine path is echoed
      into the paste-into-verdict line (this run's own reviewer instructions
      say "absolute paths everywhere"); SW2 — `--root` at a subdirectory or at
      a child whose floor config relocates `docs` bars zero files, exit 0;
      SW3 — nested harness worktrees under `.claude/worktrees/` (596 barred-by-
      name files from the main checkout, two live siblings) and all gitignored
      material are searched. MODERATEs: SW4 (doctrine, rule 3) — the tuple is
      the only statement of the four-path set; rule 2's prose bars prior
      reviews only, and onramp step 4 collides with the cold bar unstated
      (corroborated: the CMF verdict already recorded the exclusion as
      undefined in doctrine); SW5 — provenance line and banner on stdout after
      the hits break the claimed pipeline contract; SW6 — an unreadable file is
      silently skipped and counted as swept, exit unchanged; SW8 — the tool is
      named on no reviewer-facing surface but rule 2, and no child invocation
      story; SW11 — `--include-barred` silently drops every `--also-exclude`.
      Corpus ↔ instances at reconcile: the released verdicts carry **two**
      `./`-prefix instances (AA and RG, same 0710 run) and the selftest pins
      exactly that shape; the earlier "instances" were a different class
      (pending-diff exposure), and one prior pass excluded `.claude` by hand —
      practice the tool dropped (SW3). Findings on the tool's code may carry
      the author's `[rejected: grounds]` escape but the author was not the
      taker; SW4 is the principal's outright. Reviewer disclosures stand in
      the verdict: swept with the tool under review (circularity stated),
      landing commit read via `--stat`, board items `250` and `010/110` opened
      after sweeps surfaced them, `python3 -m unittest tools.test_coldsweep`
      fails on import (noted, not a delta defect).
      *Delta:* `tools/coldsweep.py` · `tools/test_coldsweep.py` ·
      `tools/README.md` § *`coldsweep.py`* · `docs/method/REVIEW.md` rule 2's
      sweep clause · `CHANGELOG.md` (landed `613132e`, wt: `rulings-0817`).
      *Intent record:* board item
      `290-ruling-round-2026-08-17-the-cold-run-find/040-build-the-cold-sweep-guard.md`.
      Brief written 2026-08-17 by a non-author Fable cold session (its three
      disclosures stand in the verdict); sibling folded in and deleted; wt:
      cold-run-0817-1321.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): SW2 — the
        barred and board paths are read under the records tree the floor
        config declares (`docs`), a config that cannot say exits 2, and a
        default bar that covers no file warns on stderr (the subdirectory
        `--root` was already refused at HEAD). SW3 — a directory below the
        root holding a `.git` gets the bar again at its top, from its own
        config, so a nested worktree's records are excluded and counted.
        Same fault as `160/410` `LW2`, recorded there too. Gitignored files
        are still searched (the remedy's other shape, not built). Probed 24
        child repos read-only: none gets the no-match warning, one now bars
        files inside a nested repository. Re-check owed, in a drain he
        orders.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): SW5 SW6 SW7 SW10 SW11 —
        `tools/coldsweep.py`: a sweep prints its hits alone on stdout, with the provenance
        line and the `--include-barred` banner on stderr, the banner before the hits; a file
        it cannot read is named and the run exits 2, and is no longer counted as swept;
        `--include-barred` lifts the default bar only, so an `--also-exclude` beside it still
        holds and is named; a test for each, and a passing selftest prints no error lines.
        SW10's two overclaims are true now: the pipeline one by SW5, the absolute path one by
        `160/930` BF4. Re-check owed, in a drain he orders.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): SW8, the `tools/README.md`
        half — the entry gives the command for a child repo. Already fixed: the skill half
        (`skills/review/brief.md` item 1 names the sweep command and its `--also-exclude`
        lines). Not landed: the line in the reviews template README, which every child copies;
        it waits for the pin-bump batch. Re-check owed, in a drain he orders.
      - **Re-check briefed 2027-01-02 UTC, review NOT run; waiting on the principal's approval of
        the review tier:**
        [`2027-01-02-1317-coldsweep-major-fixes-recheck-cold.md`](../../reviews/2027-01-02-1317-coldsweep-major-fixes-recheck-cold.md),
        finding prefix `KS`. It covers `SW2` and `SW3`, the MAJORs, and every other repair recorded
        above, as they stand at `4834d18e`. Its held-back sibling is user-local, outside the repo,
        every worktree and every scratchpad. Written by headless Opus 5.6 brief-writer `dc29e22f`,
        started by a fleet health sweep (orchestrator session
        c569bb71-4321-4a72-949f-63b12b8cb34e). Neither may run it, nor may any session this item
        names or any that wrote part of the subject.
        - It tells the reviewer that it relies on this tool too, and gives checks by git and by
          planted files that do not rest on it, to be run first.
        - It names the reviewer's effort as `high` and gives the command that reads it back from
          the reviewer's transcript. A verdict at any other effort is not accepted.
        - Outside it: the guards `--commit` already had, which paths rule 2 bars (`SW4`), and
          whether plain `grep` should be blocked, which are his to decide.
      - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: coldsweep's fixes SW2 and SW3
        - Commitment: every cold reviewer's independence rests on this command
        - Worst failure: a barred record is shown, and the output says it was not
        - Why the floor misses it: the reviewer cannot tell what it was not meant to see
