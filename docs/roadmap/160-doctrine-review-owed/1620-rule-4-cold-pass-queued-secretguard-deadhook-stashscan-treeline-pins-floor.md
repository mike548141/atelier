- [ ] 🎯 **Rule-4 cold pass queued: `secretguard`, `deadhook`, `stashscan`,
      `treeline` and `pins.py --floor` (`450/010` rows 6–10).** A hook that
      denies Bash commands, a line every child's floor run now prints, and a
      new verdict mode on the pin tool, built by workers of session
      84b7932e (Opus 5.5, principal-opened, 2026-11-18), which queues this
      and does not take it or brief it.
      *Tier:* the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/secretguard.py`,
      `tools/test_secretguard.py`, `tools/deadhook.py`,
      `tools/test_deadhook.py`, `commands/install-hook.md`,
      `tools/stashscan.py`, `tools/test_stashscan.py`, `tools/treeline.py`,
      `tools/test_treeline.py`, `tools/floor.py`, `tools/pins.py`,
      `tools/test_pins.py`, `docs/method/CONCURRENCY.md`,
      `docs/method/GUARDS.md`, `tools/README.md`, `CHANGELOG.md` (commits
      `262658e0`, `cdfadc75`, `ef4972e6`, `603378f4`, on `main`,
      2026-11-18).
      *Intent record:*
      [`../450-one-home-and-one-command-prefix-mike-commissioned/010-one-command-prefix-and-the-homing-sweep.md`](../450-one-home-and-one-command-prefix-mike-commissioned/010-one-command-prefix-and-the-homing-sweep.md).
      No brief yet: a brief-writer that is not session 84b7932e writes it.
      **Drain priority: low (principal, 2026-11-18).**
      - [ ] 🎯 **Review:** brief [`2026-11-29-1934-secretguard-deadhook-stashscan-treeline-pins-floor-cold.md`](../../reviews/2026-11-29-1934-secretguard-deadhook-stashscan-treeline-pins-floor-cold.md) — PASS RAN 2026-12-20 UTC (below).
        Briefed 2026-11-29 by a subagent worker of headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d
        for the 2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - [x] **Claimed 2026-12-20T14:36Z** for the 2026-12-21 NZDT weekly drain, under the principal's
        drain order of 2026-12-20 ~23:30 NZDT, verbatim: *"Start with one review at a time for now
        but we will ramp that up shortly I think"* (widened about 00:10 NZDT; those words are in the
        drain's private record). That order is the approval of the review tier this item and its
        brief wait on. Orchestrator: headless Opus 5.5 session 9dc87997, started for this pass by
        drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3; it is a rule-4 off-tier orchestrator,
        holds the context partition, commits the records and forms no finding and writes no
        severity. Neither it nor the drain session wrote the brief or the delta, and neither was
        started by a barred session (8a554ca5, 84b7932e). Reviewer: one fresh Fable subagent (the
        newest version; its exact model id goes in the verdict as it reports it). The held sibling
        is outside the repo (it was never committed) and is released only after act 1 is committed.
      - [ ] 🎯 **PASS RAN 2026-12-20 UTC** (Fable, `claude-fable-5-2`; reviewed at HEAD `00d6dd60`,
        act 1 committed unrevised as `5161ab84` before the sibling opened). Verdict: **Not ready to
        use (FAIL in the brief's words), 2 MAJOR · 6 MODERATE · 9 minor · 6 notes (`SG1`–`SG23`,
        `SG23` formed at reconcile).** **Standing MAJORs, both reproduced:** `SG1`, `secretguard`:
        one count or digest pipe anywhere in a command (`cat .env; ls | wc -l`) allows every read in
        it, and the wired hook let a dummy file print; `SG2`, `deadhook --status` prints "all set:
        commits here are scanned" over another tool's `exit 0` pre-commit, and a secret-shaped line
        then committed (the suite's own fixture asserts that sentence on such a hook). **Owed to the
        principal (rule 3, every finding is his to decide; nothing applied):** `SG1` and `SG2`
        first, then the MODERATEs `SG3`–`SG6` (`secretguard`: globs, unlisted verbs and a verb by
        path pass; `$( )` is allowed on a false ground; a repo file or the session can lower the
        user-level protection; raw-value flags refused only into a listed sink), `SG7`
        (`stashscan` is silent at session open on a same-day peer stash) and `SG8` (15 of 21
        deliberately broken tool copies leave the suites green); then the minors `SG9`–`SG17` and
        notes `SG18`–`SG23` as the verdict lists them. `SG16`'s first half is the `160/1590`
        pass's `FB3` (awaiting his ruling), so rule the two together. Plus two asks:
        **(a) disclosure** — `REVIEW.md` routes a security finding in shipped tooling to
        `SECURITY.md`'s private path as well as the review record. The orchestrator landed the
        verdict publicly (the guard restrains the user's own session and already documents a full
        bypass, `python -c`, so the repros give an attacker nothing new; the reviewer's counsel
        said the same); whether to also file a private advisory for `SG1` and `SG3`–`SG6`, or
        hold such records until a fix in future, is his call. Recommendation: no advisory; fix
        `SG1` and `SG3`–`SG6` together as one build item. **(b) A6** is damaged only for a tools
        copy lacking `treeline.py` (a passing floor run exits 1; no child known to run one).
        Routing: fixes are Opus build work on `secretguard.py`, `deadhook.py`, `stashscan.py`,
        `treeline`'s import in `floor.py`, `pins.py` wording, their tests, `tools/README.md`,
        `skills/repo/hook.md` and the changelog, after his ruling; `SG10` to the pass that owns
        `019ac090`. NOT RUN, disclosed: the deny in permission modes other than bypass, the
        harness's behaviour when a hook outruns its time limit, the live `SessionStart` output,
        and `/security-review` (landed delta, clean tree; code-altitude read done by hand).
        Live proof: `pins.py --floor` over 25 children read 24 `identical`, 1 `no-reference`, no
        fetch. Orchestrated by headless Opus 5.5 session 9dc87997, started by drain session
        ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3 (off-tier, formed no finding); sibling and review log
        folded into the brief:
        [verdict, reconcile, folded sibling and review log](../../reviews/2026-11-29-1934-secretguard-deadhook-stashscan-treeline-pins-floor-cold.md).
      - **Repaired 2027-01-02 (Opus 5.6 build worker, queue run 94708ddd).** The plain repairs of the
        findings below; each has a test that fails without it.
        `SG1`: a count or digest excuses only the read whose own pipeline, or whose group's, ends in
        it. `SG2`: `--status` reads the armed hook; only the shipped copy earns "commits here are
        scanned", a hook that calls no floor exits 1. `SG3`: a verb by path, the display programs, and
        globs, braces and defaults that name a secret; what stays out of reach is listed in the
        docstring. `SG6`: a raw-value flag with no pipe after it, and `--flag=value`. `SG8`: the
        fifteen broken copies each fail a suite now (the three of `pins` by tests only). `SG9`,
        `SG10`, `SG11`: as found; `SG10`'s pattern is gone. `SG12`, `SG13`, `SG14`, `SG15`: as found.
        `SG17`: the README names what a child's own verifier did that `--floor` does not. `SG18`:
        `deadhook --status` prints the tree line. `SG19`: the README's list, the `EVIDENCE.md`
        sentence, and a config with one bad byte. `SG22`: the floor runs isolated and on an ASCII
        terminal. `SG23`: said in the README.
        *Deferred, needs `tools/pins.py`, held for its review:* `SG18`'s tree line for `--floor`, and
        `SG23`'s closing sentence in the tool.
        *Left, a choice inside a repair:* `SG6`'s counsel to name the safe consumers and refuse every
        other (a consumer not on the list is still trusted), and `SG3`'s recursive greps, `xargs`,
        copies and `git diff`. *Left, the principal's:* `SG4`, `SG5`, `SG7`, `SG16`. *Nothing owed:*
        `SG20`, `SG21`, and the census rows `SG19` names, which are dated records.
        *Built and not landed yet:* `SG22`, and `SG8`'s three cases of `pins`. They touch
        `tools/floor.py` and `tools/test_pins.py`, which two queued reviews are about to read
        (`160/1920`, `160/2060`), so they wait on a branch of queue run 94708ddd.
      - The re-check of `SG1` and `SG2` is `160/2320`. The bar, asked of the fixes:
        - Commitment: every session's belief that reading a secret file is refused, and the proof
          that commits are scanned.
        - Worst failure: a read that is excused or not recognised prints a credential into a kept
          transcript.
        - Why the floor misses it: a miss is silent, the tests hold only shapes someone thought of,
          and real commands rarely name a secret file.
