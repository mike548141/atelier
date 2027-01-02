- [ ] 🎯 **Rule-4 cold pass queued: `sessionguard`, the hook that refuses kill-by-name, and
      the tokeniser it shares with `modelguard` (`320/990`, first slice).** Authored
      2026-12-14 by queue run 4817868d (Opus 5.5 orchestrating an Opus 5.5 worker), which
      queues this and neither briefs nor takes it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/sessionguard.py`, `tools/guardengine.py`,
      `tools/guardstate.py`, `tools/commandwords.py`, `tools/modelguard.py`,
      `tools/test_sessionguard.py`, `tools/test_commandwords.py`: the commit that builds the
      first slice of `320/990`, up to and including the commit that lands this pointer.
      *Intent record:* [`990-hand-up-the-session-guard-is-the-houses-to-build.md`](../320-child-filed-findings-via-pointing-up/990-hand-up-the-session-guard-is-the-houses-to-build.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1431-sessionguard-kill-by-name-and-shared-tokeniser-cold.md`](../../reviews/2026-12-20-1431-sessionguard-kill-by-name-and-shared-tokeniser-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `5ab759a9`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `5f4d3d61` (the pointer commit `1d943f06` is board only). Queued,
        waiting on the principal's approval of the review tier; the held sibling is outside the
        tree.
      - **Claimed 2026-12-27T16:15Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session 1066c7fc, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (the brief-writer `5ab759a9`, `5ec7b52c`, queue run `4817868d` and its
        worker). Reviewer: one fresh Fable subagent (the newest version; its exact model id goes
        in the verdict as it reports it). The held sibling is outside the repo (it was never
        committed) and is released only after act 1 is committed.
      - ✅ **PASS RAN 2026-12-27 UTC — Not ready to use, 1 MAJOR · 10 MINOR · 3 NOTE
        (`KN1`–`KN14`).** Reviewer: one fresh Fable subagent (`claude-fable-5-2`), both acts; act 1 committed
        `d51937b5` before the held sibling was released; sibling and review log folded below the
        verdict in the [brief](../../reviews/2026-12-20-1431-sessionguard-kill-by-name-and-shared-tokeniser-cold.md).
        **Standing MAJOR:** `KN1` (security) — a command the guard has decided to refuse can
        still run: a time limit, a nesting limit or a stalled file turns the refusal into
        "broken, let through", one stalled-log route with no word at all. It is fix-before-use,
        so one re-check pass scoped to its fixes is owed before the guard is switched on. MINOR:
        `KN2` (one typed approval let two calls through), `KN3` (the own-files rule misses most
        writers), `KN4` (kill shapes in the claimed reach that pass), `KN5` (case and built
        spellings unread), `KN6` (the family and limits are wider than said), `KN7` (refuses a
        cwd scope the doctrine allows), `KN8` (the move gave the live `modelguard` a new silent
        failure), `KN9` (the close notice rests on the session remembering), `KN10` (two fields
        shown unescaped; length counted in characters), `KN14` (no threat enumeration; formed at
        reconcile). NOTE: `KN11`–`KN13`. Sound: the tokeniser move — `modelguard` answers as
        before (0 differing answers over the replayed history under Python 3.14.6 and 3.9.6).
        Nothing applied (rule 3).
      - 🎯 **Owed ask (principal's, rule 3: house machinery every session runs under):** rule on
        `KN1`–`KN14`, each fix or decline, from the verdict's *Final tally and what is the
        principal's* and *Follow-up checklist*. The reviewer names three rulings as his alone:
        (1) `KN1` (b) — when the guard cannot read a command holding a rule's word (too deep, too
        slow), refuse, or let through loudly as now (his "Let through, warn loudly" was given for
        a guard that breaks); (2) `KN7` — is a kill scoped by the worktree's cwd allowed in one
        command, as doctrine says, and are kills in a container or on another host in the
        family; (3) `KN6` — which other programs join the family now (`launchctl`, `osascript`
        quit, `tmux kill-server`) and whether the skill-command route is wired. Recommendation,
        the reviewer's: fix `KN1`–`KN5` and `KN8`–`KN10` before switching on; `KN14` written
        before the fixes; `KN11`–`KN13` record and small repairs.
      - 🎯 **Owed ask, disclosure routing (principal's):** `KN1`, `KN3`, `KN4` and `KN5` are
        security findings in tooling this repo ships, so REVIEW.md routes them to `SECURITY.md`'s
        private path as well. The reviewer judged a private advisory protects nothing here (the
        party that would use them is the adopter's own session, which the block message already
        tells not to; no outsider gains a way in) and recommends no advisory plus one README line
        in § *`sessionguard.py`*, "under cold review; do not rely on it yet", until `KN1`'s fix
        and its re-check land. Fact for the ruling: act 1 was pushed at `d51937b5` under the
        drain's procedure before he could rule, so the ruling now can only confirm or order
        follow-up; a push cannot be retracted. Recommendation: take the reviewer's (orchestrator's
        recommendation on form only; it formed no finding).
        Routing: the fixes he picks become build items under `320/990` (the guard's intent item);
        `KN8` touches the live `modelguard`; switching the guard on stays his, after the re-check.
      - 🔧 **Repairs, 2027-01-02** (queue run 94708ddd; the principal approved the plain repairs).
        In `tools/sessionguard.py`, `guardengine.py`, `guardstate.py`, their tests and README section:
        - `KN1` (a), (d), (e): repaired. The house's rules are judged before any of the guard's files
          is opened, the refusal is held from then on, and every file is left to a second process
          that is waited for and then ended. A named pipe in place of the log, the standing
          approvals, the rules, the typed approval and the spare log, each alone or all together:
          deny, in under 5 seconds. The README's wiring gives the hook 30 seconds, not 10.
        - `KN1` (b): left as it was, a choice. A command the guard cannot read goes through, loudly.
        - `KN2`, `KN3`, `KN9`, `KN10`, `KN11`, `KN13`, `KN14`: repaired. Of `KN9`, a hook that
          prints the log at the close is not built: the docs now say so. Of `KN13`, an approval
          still does not bind the working folder; `guardstate.py` says when that would matter.
        - `KN4`, `KN5`: the rule's half repaired (searches followed through files, `echo`, `set --`
          and `xargs`; the two exemptions narrowed; names read without case; escapes in a payload).
          Words built as the command runs stay unseen, listed in the README and pinned in the tests.
        - Deferred: what needs `tools/commandwords.py` and `tools/modelguard.py`, held for another
          review. That is `KN1` (c) and its recursion on wrappers, the other half of `KN4` and
          `KN5`, and `KN8`'s wrapped import. `KN8`'s Python 3.9 check and README text are done.
        - `KN6`, `KN7`: the principal's, not built. The README's list of threats names the programs
          left out. `KN12`: nothing to do.
        - Newly refused, from a replay as text of 504,382 past shell calls: 18 commands, 16 of them
          written by sessions building or reviewing this guard (a script that names its files), and
          two kills fed from a search.
      - The re-check of these fixes is `160/2350`. The bar, asked of the fixes:
        - Commitment: every session's shell commands rest on this guard once it is switched
          on.
        - Worst failure: a kill by name runs and ends every session while everyone believes
          they are protected.
        - Why the floor misses it: the tests and the replay hold shapes already seen, a
          missed kill looks like any other call, and no test opens the real dialog.
