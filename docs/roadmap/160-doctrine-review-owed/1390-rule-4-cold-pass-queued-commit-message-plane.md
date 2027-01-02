- [ ] 🎯 **Rule-4 cold pass queued: the commit-message plane: a `commit-msg` hook and `floor.py --plane msg` (`320/810`).** The authoring session (a
      principal-opened Opus 5.5 queue run, session d0ca5d24, 2026-11-09 UTC,
      which dispatched the worker that wrote it) queues this and does not
      take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code cold pass, first of its kind, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `.githooks/commit-msg`, `tools/commit-msg.sample`, `tools/commitmsg.py`, the plane handling and refused flags in `tools/floor.py`, `skills/create-repo/SKILL.md`, `docs/method/GUARDS.md`, `tools/README.md` — the commit that adds the hook, on `main`.
      *Questions worth the pass's time:* whether the fail-closed hook can stop a commit for a reason a user cannot clear; whether a child can pass the boundary through `flags`.
      *Intent record:* `320/810`, `320/550`.
      📝 BRIEF WRITTEN 2026-11-14 by session 3e2239de (Opus 5.5), a headless
      brief-writer started by an estate health sweep, orchestrator session
      58027096: `docs/reviews/2026-11-14-0258-commit-message-plane-cold.md`,
      with its `.deferred.md` sibling. Neither session may run the pass. Review NOT
      run. The pass waits for a criterion-passing cold Fable session and the
      principal's explicit permission for Fable work.
      🔒 2026-11-22T21:07Z: claimed for the Fable pass by a headless per-pass
      orchestrator, session 21422696 (Opus 5.5, rule-4 off-tier orchestrator:
      it holds the partition and forms no finding), started by drain session
      eca14b23; the reviewer is a Fable 5.1 subagent, tier checked at
      selection. Neither is barred by the brief. The approval this item waits
      for is his drain order of 2026-11-23, verbatim: *"Start a fable drain or
      whatever it is called now. Target 100% of weekly budget by 11.30am NZT
      todat"*. The held-back sibling is partitioned out of the review tree
      until act 1 is committed.
      ✅ PASS RAN 2026-11-22 UTC (Fable 5.1 reviewer; orchestrator session 21422696
      for drain session eca14b23; act 1 `74d733a0`). Verdict **FAIL —
      1 MAJOR, 2 MODERATE, 4 minor, 2 notes** (MP1–MP9; MP9 formed at reconcile), in
      `docs/reviews/2026-11-14-0258-commit-message-plane-cold.md`.
      **Standing MAJOR, MP1:** a title or line that starts with the comment character (`#`) is
      read by neither plane, because the reader strips those lines as git's editor cleanup does,
      while `-m`/`-F` commits keep them; such a commit lands unread.
      🎯 **Owed to the principal (rule 3: plane is doctrine by function, the author applies
      nothing).** One bulk ask, recommendation first: *approve fixing MP1–MP9 as the reviewer's
      counsel says, in a fresh build session, then a Fable re-check of MP1–MP3 before the
      2027-05-03 and 2027-05-31 flips (Recommended)*; or rule per finding; or hold. MP1–MP3 bear
      on whether those flips should happen on the plane as built: MP1 (MAJOR, above); MP2
      (MODERATE) a child's `flags: ["--help"]` turns a msg check into a silent exit 0; MP3
      (MODERATE) a child's `scope` with a missing path skips a msg check, exit 0. Minor: MP4
      refusal untested, MP5 hook's `python3` guard lacks pre-commit's remedy, MP6 GUARDS.md omits
      the paths the plane misses, MP7 four mirror sites; notes MP8, MP9.
      Routing: the fixes are atelier build work (`tools/commitmsg.py`, `tools/floor.py`,
      `.githooks/commit-msg`, docs); nothing routes to a child.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): MP1 — `commitmsg` drops
        comment lines from the hook's file only when git will (`GIT_EDITOR=:` means no editor,
        so git keeps them; `commit.cleanup` honoured), and reads history as stored; the same
        fault as `160/1420` QT2 and `160/1410` NS9. Probed before landing over 24 child repos,
        76 checks: no exit code and no finding count moved. Re-check owed, in a drain he orders.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): MP2 — `forbidden_flags` judges
        `-h`, `--help` and its prefixes, so a child's `flags` cannot turn a check into its usage
        text; MP3 — a `scope` on a message-plane check is refused at load, since it could only
        skip the check. Probed before landing over 24 child repos, 72 config loads (hook, ci and
        msg planes): no exit code moved, and no child declares either. The counsel's further
        step, failing a msg check that exits 0 without its count line, is not built. Re-check
        owed, in a drain he orders.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): MP4 (the refusal test asserts
        its own text and that nothing ran), MP5 (the `commit-msg` hook and its sample carry
        pre-commit's `python3` remedy), MP7 (b) to (d) (the hook skill names all three hooks,
        the sweep step says the hook plane prints a line, the hook header carries the trust
        note; (a) was already met by `floorfleet`'s `MSG_SHIM_PATH`), MP8 (`commit_files`
        passes only a full sha, then `--`), MP9 (the note's docstring says "on each commit").
        Re-check owed, in a drain he orders.
      - Noted 2026-12-27 UTC, queue run 79165f65: the 🎯 stays for one thing, the second half of
        `MP2` (whether a message check that exits clean without its count line should fail). It
        needs a recommendation first (`420/080`). The re-check is owed as well, in a drain he
        orders.
      - **Re-check briefed 2027-01-02 UTC, review NOT run; waiting on the principal's approval of
        the review tier:**
        [`2027-01-02-1144-commit-message-plane-fixes-recheck-cold.md`](../../reviews/2027-01-02-1144-commit-message-plane-fixes-recheck-cold.md),
        finding prefix `GK`. It covers `MP1` and every other repair recorded above, as they stand at
        `e4f7e9dc`. Its held-back sibling is user-local, outside the repo, every worktree and every
        scratchpad. Written by headless Opus 5.6 brief-writer `200fb17f`, started by a fleet health
        sweep (orchestrator session c569bb71-4321-4a72-949f-63b12b8cb34e). Neither may run it, nor
        may any session this item names or any that wrote part of the subject.
        - It names the reviewer's effort as `high` and gives the command that reads it back from
          the reviewer's transcript. A verdict at any other effort is not accepted.
        - Outside it: the second half of `MP2`, his open choice, and `namescan`'s own repairs in
          the shared commit (`160/1410`).
      - **Review bar:** borderline · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: the commit-message plane's fix MP1
        - Commitment: a gate that starts blocking commits in May
        - Worst failure: a title it never read lands
        - Why the floor misses it: an unread line prints nothing
        - Unclear, so it runs: whether the new tests cover every way git keeps such a line
