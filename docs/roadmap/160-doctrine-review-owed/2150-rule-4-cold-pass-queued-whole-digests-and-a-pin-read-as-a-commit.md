- [ ] 🎯 **Rule-4 cold pass queued: `leakscan` compares a binary's whole digest, and the
      floor workflow reads the trust list at a pin resolved as a commit (`350/020`, 1 and
      2).** Authored 2026-12-14 by queue run 4817868d (Opus 5.5 orchestrating a Sonnet 5.5
      worker), which queues this and neither briefs nor takes it. Owed reviews run in the
      next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/leakscan.py`, `tools/test_leakscan.py`,
      `.github/workflows/floor.yml`, `tools/test_templates.py`: the commits that fix
      `350/020` numbers 1 and 2, up to and including the commit that lands this pointer.
      *Intent record:* [`020-fix-the-checks-that-compare-less-than-they-claim.md`](../350-verification-must-be-exact-not-probable-mike-comm/020-fix-the-checks-that-compare-less-than-they-claim.md).
      - [ ] ⏳ **Review:** brief [`2026-12-20-1420-leakscan-whole-digest-and-trust-pin-as-commit-cold.md`](../../reviews/2026-12-20-1420-leakscan-whole-digest-and-trust-pin-as-commit-cold.md) — BRIEF ONLY, not yet run.
        Briefed 2026-12-20 by a headless brief-writer (transcript `88170952`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `6f7f893f` (the pointer commit `75fb96a9` is board only). Queued,
        waiting on the principal's approval of the review tier; the held sibling is outside the
        tree.
      - **Claimed 2026-12-27T15:18Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session 8e113ca2, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (88170952, 4817868d, 5ec7b52c). Reviewer: one fresh Fable subagent (the
        newest version; its exact model id goes in the verdict as it reports it). The held
        sibling is outside the repo (it was never committed) and is released only after act 1
        is committed.
      - ✅ **PASS RAN 2026-12-27 UTC — Sound with findings, 0 MAJOR · 2 MODERATE · 10 MINOR ·
        1 NOTE (`WD1`–`WD13`).** Reviewer: one fresh Fable subagent (`claude-fable-5-2`), both
        acts; act 1 committed `e0082429` before the held sibling was released; sibling and
        review log folded below the verdict in the [brief](../../reviews/2026-12-20-1420-leakscan-whole-digest-and-trust-pin-as-commit-cold.md).
        No standing MAJOR, so no re-check of fixes is owed. MODERATE: `WD1` (set lines are
        still matched on a digest prefix, with no warning and no end date; the silent kind),
        `WD2` (the short-entry grace does not fit what children hold: many short lines, a
        capped warning list, and repos that scan clean now block on 2027-03-15, a date no one
        ruled). MINOR: `WD3` (expiry messages misstate), `WD4` (rename hint says "same bytes"
        on a prefix), `WD5` (`signfleet`, `stampscan`, `pins` still read the trust list by
        name), `WD6` (tests do not pin the full-id read or the commit filter), `WD7` (the three
        ref refusals add nothing beyond the full-id read), `WD8` (the step reads the pin unlike
        `pins.read_pin`), `WD9` (any git failure becomes a green skip), `WD10` (README examples
        still 16-character; the end date has two homes), `WD11` (the delta's parent does not
        parse, unrecorded; raised from NOTE at reconcile), `WD12` (short stamps still the
        default). NOTE: `WD13` (formed at reconcile: the bar's "ordinary runs never reach the
        new code" is wrong for the digest). Nothing applied (rule 3).
      - 🎯 **Owed ask (principal's, rule 3: floor machinery every child runs):** rule on
        `WD1`–`WD13`, each fix or decline, from the verdict's *Final verdict and what it means
        for use* and *Follow-up checklist*. The reviewer names four rulings as his alone: the
        end date and the path to it (`WD2`, with `160/990` GF1 and his 2026-11-20 answer
        "Move both to blocking from today" in front of him); whether the three ref refusals
        stay (`WD7`); whether an unresolvable pin is an error (`WD9`); and the delta's own open
        question on `secretscan` advisories over manifest digests (claim 7 gives the count).
        Recommendation, the reviewer's reading of class: fix before next relied on `WD1`,
        `WD3`, `WD4`, `WD5`, `WD6`, `WD8`, `WD9`'s first point and `WD11`; weigh `WD2` (dated,
        due 2027-03-15 whatever is decided), `WD9`'s other points and `WD12` as risks; `WD7`
        is design, his choice; `WD10` documentation; `WD13` record only.
      - 🎯 **Owed ask, disclosure routing (principal's):** the reviewer judged that the
        security-lens findings `WD1`, `WD5`, `WD7`, `WD8` and `WD9` hand an outside party
        nothing new (signature checking is warn-first; each shape needs push access to
        atelier, control of the child's own file, or 2^64 work), so wrote them in this public
        file rather than routing them by `SECURITY.md`'s private path, and said that is his to
        overrule before the file is pushed. Fact for the ruling: act 1 was pushed at
        `e0082429` under the drain's procedure before he could rule, so the ruling now can only
        confirm, or order follow-up; a push cannot be retracted. Recommendation: confirm the
        reviewer's routing (orchestrator's recommendation on form only; it formed no finding).
        Routing: the fixes he picks become build items under `350`; `WD5` touches `signfleet`
        and the fleet tools.
