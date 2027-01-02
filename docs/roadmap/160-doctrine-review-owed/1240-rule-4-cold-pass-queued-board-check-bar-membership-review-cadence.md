- [ ] 🎯 **Rule-4 cold pass queued: the report-only switch barred on the board
      check (`160/790`), membership read as own or control (`160/020`), the
      transcript review (`200/030`), the archive's rollback check (`160/670`) and
      the rule-copy report (`160/340`).** The authoring session (a principal-opened Opus 5.5
      queue run, session 722ac2e2, 2026-11-09, in its ruling round, which
      dispatched the worker that wrote it) queues this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection; the
      pass waits for his explicit permission for Fable work.
      *Pass type:* code and doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/floor.py`, `floorfleet.py`, `report.py`,
      `sizescan.py`, `stampscan.py`, `pins.py`, `allowmarker.py`, their tests,
      `instruments/ccarchive` and its tests and man page, `docs/method/`
      (`GUARDS`, `PROPAGATION`, `CONCURRENCY`, `GLOSSARY`, `TOOLBOX`, `00-APEX`,
      `AUTONOMY`), `docs/build/templates/`, `skills/session-onramp/SKILL.md`,
      `CHANGELOG.md` — the commits that close those items, on `main`, 2026-11-09.
      *Questions worth the pass's time:* whether the rollback record can be
      silently reset; whether comparing a child to its own pin hides real drift;
      what goes red on 2026-12-09.
      *Intent record:* the items named above.
      📝 BRIEF WRITTEN 2026-11-14 by session a2c067e3 (Opus 5.5, headless, started by
      an estate health sweep, orchestrator session 58027096; neither authored this
      delta): `docs/reviews/2026-11-14-0052-floor-bars-copy-report-rollback-membership-cold.md`,
      with its `.deferred.md` sibling. The delta is nine commits, `be217b1a` to
      `d1189996`, the last two landed after this pointer. Pass size: large. Review
      NOT run: it waits for a criterion-passing cold Fable session and the
      principal's explicit permission for Fable work. Neither named session may run it.
      🔒 CLAIMED 2026-11-29T20:20Z by headless orchestrator session 419b4473 (Opus 5.5, a rule-4 off-tier
      orchestrator: it holds the context partition, forms no finding and writes no
      severity), started by drain session 3df9970b under the principal's weekly drain order of
      2026-11-30 NZDT: approved by the principal for this drain (the words are in the drain's
      private record). That order is the approval of Fable this item waits for. Reviewer: a
      fresh Fable session, tier checked at selection; not started or instructed by any barred
      session (a2c067e3, 58027096, 722ac2e2 and everything it started). Sibling held out of the
      tree until act 1 is committed.
      ✅ PASS RAN 2026-11-29T23:10Z (fresh Fable 5.2 reviewer under orchestrator
      session 419b4473, which held the partition and formed no finding; act 2 resumed once
      after a usage-limit cut). Verdict **FAIL**: 1 MAJOR, 12 MODERATE, 10 minor, 3 notes
      (`CB1`–`CB26`), in `docs/reviews/2026-11-14-0052-floor-bars-copy-report-rollback-membership-cold.md`, with
      the sibling and the review log folded in. Standing MAJOR, CB1: a rollback placed behind
      a symlink at the archive's own name is adopted as current (`--verify`, `--audit` and a
      plain run exit 0), because the local record is keyed by the resolved path.
      🎯 Owed to the principal (rule 3; doctrine by function, so every finding is his): CB1
      first; then the MODERATEs CB2–CB7, CB9–CB13 and CB24 (CB24 and CB5 as one ask: what the
      sizescan gate checks, and whether the board design gets its own check); CB26 with CB16
      (his confirmation on HF8 and three applied sets, two attributions to correct); the
      minors and notes as one batch. ⏳ CB6 is dated: two `test_pins` tests turn atelier's
      own CI red on 2026-12-09 UTC with no change to the tree. The reviewer's checklist marks
      CB1 fix-before-use and CB6 dated, so those two lead the asks. Routing: each ruled finding
      becomes its own atelier board item; nothing is applied until he rules.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): CB1 — `ccarchive`
        keeps the local record of the last save under two ids, the destination as
        named and the path it resolves to, writes both and believes the higher save
        number, so a rollback behind a renamed folder and a link at the old name
        reads `rolled-back` again (`--verify` and `--audit` exit 1, a run exits 2); a
        test replays that shape and fails on the old code. The old resolved-path
        record is still read, so no record is lost. Not built from the counsel: an
        archive identity in the signed bytes (re-signs, beside held CB3) and refusing
        a destination that resolves through a link (a new refusal, a choice). CB2 to
        CB4 not touched. Re-check owed, in a drain he orders.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): CB8 CB9 CB17 CB22, and
        CB14's `pins` half — in `tools/pins.py`: the report names the git repos under the
        search root that carry no pin, as not checked; it prints what a child put in each
        slot of its floor copy, says when a `<SHA>` fill is not the pin, and `--json`
        carries the fills whole; the GitHub remote pattern is anchored at both ends, so a
        look-alike host or path cannot borrow another repo's archive state; `--head`,
        `--check` and the README say what they do (the `gh` lookup, the copy gate, the
        `skipped` row no floor copy reads). No state and no exit code moved. A test now
        judges a second floor stamp in one file; the eight-line bound already had one.
        Re-check owed, in a drain he orders.
      - Not landed 2026-12-27 under 420/060 (approved 2026-12-15): CB9, giving each slot a
        shape that fails the copy — that is a new refusal, and one slot is ruled to take any
        fill (`320/370`, `320/620`), so it is a choice.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): CB10 — the child's name is
        out of the quoted answer in `GUARDS.md`, the tools README, `floor.py` and its tests,
        forward only; git history and the dated records keep it, and the changelog line is
        reworded with them. Re-check owed, in a drain he orders.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): CB12 CB18 CB19 CB20 CB21
        CB23 — text, and one small function. `PROPAGATION.md` says where the mining pass
        files an item and that a public board cites evidence by session id and class, that
        nothing reminds anyone a pass is due, and that `scope` and `flags` require a `why`
        only on a check with no `advisory` form (`GUARDS.md`'s row too); `CONCURRENCY.md`
        lets the private fallback board name its target; the glossary's *Child* covers one
        not yet wired; `report.safe_text` drops U+2028 and U+2029. Not built from CB23:
        anything that surfaces a due date, which would be a new duty or a timer. Re-check
        owed, in a drain he orders.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): CB2 — `--verify` and
        `--audit` ask the same question a run does, so a signature with no index beside it
        fails both; one test covers index, signature and mirrors kept or gone, for all
        three. CB4 — `--accept-rollback` clears a rollback, keeps the signing key, and saves
        the accepted index past both save numbers, so another archive under the key still
        reports its own rollback; it refuses every other state, and the messages point to
        it.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): CB14, the two `ccarchive`
        mutations — a test moves a newer save number onto an older pair and it is refused,
        and a test holds a dry run to writing no local record; both fail on the mutated
        code. CB15 — a run that finds no local record it can read says so as it starts one,
        and a new archive stays quiet. CB25 — the local record keeps each clear by hand (its
        date, the state cleared, the option used) across saves and key rolls, and `--verify`
        prints them without failing. CB3 not touched: held for one re-signing. Re-check of
        these and of CB2 and CB4 owed, in a drain he orders.
      - **Re-check briefed 2027-01-02 UTC, review NOT run; waiting on the principal's approval of
        the review tier:**
        [`2027-01-02-1255-ccarchive-rollback-fixes-recheck-cold.md`](../../reviews/2027-01-02-1255-ccarchive-rollback-fixes-recheck-cold.md),
        finding prefix `RJ`. It covers `CB1`, the MAJOR, and every other repair recorded above,
        as they stand at `f5503e43`. Its held-back sibling is user-local, outside the repo, every
        worktree and every scratchpad. Written by headless Opus 5.6 brief-writer `7418f396`,
        started by a fleet health sweep (orchestrator session
        c569bb71-4321-4a72-949f-63b12b8cb34e). Neither may run it, nor may any session this item
        names or any that wrote part of the subject.
        - It names the reviewer's effort as `high` and gives the command that reads it back from
          the reviewer's transcript. A verdict at any other effort is not accepted.
        - Outside it: encryption at rest (`160/2240`, its own pass), `CB3` (held for one
          re-signing), and what the floor gates should bar (`CB5`, `CB7`, `CB11`, `CB13`, `CB16`,
          `CB24`, `CB26`), which are his to decide.
      - **Review bar:** owed · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: ccarchive's fix CB1, a rolled-back archive believed
        - Commitment: the archive's own claim that nothing was removed
        - Worst failure: a rolled-back copy is accepted as current
        - Why the floor misses it: both checks exit clean on it
