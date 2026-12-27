- [ ] 🎯 **Rule-4 cold re-check queued: `ccmail` cleans up only a cache it made itself, and
      the rest of `CCR1` to `CCR8`.** Authored 2026-12-14 by queue run 4817868d (Opus 5.5
      orchestrating a Sonnet 5.5 worker), which queues this and neither briefs nor takes it.
      Owed reviews run in the next drain.
      *Scope:* one pass, scoped to the fixes (`method/REVIEW.md` § *When a finding is fixed
      before use, and when fixes earn a re-check*).
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccmail`, `instruments/ccmail.test.js`,
      `instruments/man/ccmail.1`, `instruments/install`, `instruments/install.test.js`,
      `instruments/README.md`, `docs/decisions/0006-instruments-in-atelier.md`,
      `CHANGELOG.md`: the commits that close `160/1200`, up to and including the commit that
      lands this pointer. Widened 2026-12-14: also the lines of `instruments/ccmail` that
      moved out to a shared module, in the commit that closes `210/140`; the module itself
      is `160/2200`. Also `instruments/install` taking names and `--remove`, in the
      commits that build `480/010`, whose item holds the answers for that part.
      *Open sibling:* `160/1610` shares `instruments/install` and is briefed, and a brief pins
      its delta, so this is its own pass.
      *Intent record:*
      [`1200-rule-4-cold-pass-queued-ccmail-cache-and-recorded-reach.md`](1200-rule-4-cold-pass-queued-ccmail-cache-and-recorded-reach.md).
      - [x] **Review:** brief [`2026-12-20-1326-ccmail-own-cache-and-install-recheck-cold.md`](../../reviews/2026-12-20-1326-ccmail-own-cache-and-install-recheck-cold.md) — PASS RAN 2026-12-27, folded.
        Briefed 2026-12-20 by a headless brief-writer (transcript `eda9fccb`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass,
        as are queue run `4817868d` and its workers. Delta pinned to `bcc6a2c9`, the `ccmail`
        side of `f019f76d`, `286e331f` and one README paragraph of `9154e9c0`. Queued, waiting
        on the principal's approval of the review tier; the held sibling is outside the tree.
      - [x] **Claimed 2026-12-27T17:39Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session da4d2a69, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (the brief-writer `eda9fccb`, its starter `5ec7b52c`, queue run `4817868d`
        with every worker it started). Per the brief, the orchestrator read the `210/140` and
        `480/010` items for session ids only: neither keeps a claim line naming a build worker;
        the two ids they name, `08cd3b95` and `75ab06e1`, are added to the barred set. Reviewer:
        one fresh Fable subagent (the newest version; its exact model id goes in the verdict as
        it reports it). The held sibling is outside the repo (never committed) and is released
        only after act 1 is committed.
        Claim spent at the fold.
      🎯 **PASS RAN 2026-12-27 (Fable reviewer, `claude-fable-5-2`; headless orchestrator da4d2a69,
      Opus 5.5, off-tier, formed no finding): Sound with findings, 16 findings: 0 MAJOR, 11 MINOR,
      5 NIT (`CMR1`–`CMR16`; `CMR13`–`CMR16` formed at reconcile).** The first pass's MAJOR
      (`CCR1`) is closed: its probe deletes nothing and the control still deletes; no path in
      `ccmail` changes mail in the mailbox. Act 1 `206821b3`; no act-1 finding changed or re-rated
      at reconcile; sibling and the reviewer's log folded into the verdict.
      *Standing MAJOR:* none. The re-check returns no counted MAJOR against one (`CCR1`) in the
      pass it re-checks, so the chain stops here unless the principal says otherwise.
      *Mike's to rule (rule 3; all 16, nothing applied).* The reviewer counsels one application
      commit for the issues, `CMR2`'s tests first, as they guard his reservation about the mailbox.
      Issues (fix before next use): `CMR1` (deleting the marker does not stop the tidying, though
      the man page and the marker's text say it does; decide with `CMR16`), `CMR2` (the tests do
      not pin the scope route 1 chooses at run time; two mutants survive), `CMR3` (install tells a
      stale renderer by file time, so a checkout makes it rebuild a current one), `CMR4`
      (`--status` says `swept: true` on a cache it refuses to sweep), `CMR5` (one spawned test
      still sweeps the caller's `XDG_CACHE_HOME` cache; this is `CCR8` (b), still open though the
      applied note says done), `CMR6` ("ours" is judged on a link's text, so a link to
      `<clone>/../x` is removed and replaced), `CMR7` (someone else's dead link is replaced without
      a word), `CMR8` (a named install removes other links into the clone and exits 0 when the
      named one was skipped), `CMR10` (the man page's "the 30-day sweep covers it" for `--headers`
      is untrue under `CCMAIL_DEST`), `CMR12d` and `CMR12e` (a date in the ADR; three small
      changes in the move, to be stated). Plain risks (a low-priority board item each, or one
      holding them): `CMR9` (ten limits have no test that reds when removed, among them "never
      replaces a real file"), `CMR11` (the sixteen-hex id shape is unsourced), `CMR12a/b/c/f/g/h`
      (small parts, such as no owner check on the cache root and `mimeType` printed raw),
      `CMR13` (a refused cache stays refused and nothing says how to mend it), `CMR14` ("this
      renderer" is told by one string), `CMR15` (removal is silent about `ccmail`'s cache and
      stored grant; also for the `160/2230` reviewer), `CMR16` (adoption goes past the option he
      picked and was not put to him; the reviewer recommends keeping it, his to confirm).
      *Routing:* fixes, if he rules them, go to a build session that wrote none of this pass or
      the delta. With no MAJOR, the fixes close by `REVIEW.md` § *The lifecycle* step 5 with no
      further pass; `CMR15` also goes to the `160/2230` pass.
