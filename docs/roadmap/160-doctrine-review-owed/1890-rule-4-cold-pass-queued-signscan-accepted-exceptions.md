- [ ] 🎯 **Rule-4 cold pass queued: `signscan` accepts named commits by full id, and
      `SIGNING.md` says how a hosted session hands its work back (`115/520`).** The
      authoring session (9c5fa72c, `atelier-fa`, Opus 5.5, principal-opened by
      `/atelier:work run`, whose Opus worker wrote it) queues this and neither briefs nor
      takes it.
      *Tier:* Fable, the principal-named review tier, checked at selection; it runs only on
      his approval (the general Fable hold), at the next drain by default (`460/060`).
      *Pass type:* code, per `method/REVIEW.md` rule 4: an exception list a security guard
      reads.
      *Delta, scoped to paths:* `tools/signscan.py`, `tools/test_signscan.py`,
      `.signscanaccept`, `.github/workflows/ci.yml`, `docs/method/SIGNING.md`: every commit
      on `main` after `3d3ded90` up to and including the commit that lands this pointer.
      *Intent record:*
      [`../115-guardrail-architecture-mike-commissioned/520-hosted-session-commits-fail-signscan.md`](../115-guardrail-architecture-mike-commissioned/520-hosted-session-commits-fail-signscan.md).
      - **Review:** brief [`2026-11-29-1952-signscan-accepted-exceptions-cold.md`](../../reviews/2026-11-29-1952-signscan-accepted-exceptions-cold.md) — run 2026-12-27 (below).
        Briefed 2026-11-29 by a subagent worker of headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d
        for the 2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - **Claimed 2026-12-27T16:23Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session 971bc7a4, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (the brief-writer `8a554ca5` and its workers, `9c5fa72c` with everything
        it started, and `608d8123`). Reviewer: one fresh Fable subagent (the newest version; its
        exact model id goes in the verdict as it reports it). The held sibling is outside the
        repo (it was never committed) and is released only after act 1 is committed.
      - ✅ **PASS RAN 2026-12-27 UTC — Sound with findings (PASS-WITH-FINDINGS), 0 MAJOR ·
        5 MODERATE · 4 minor · 5 note (`SX1`–`SX14`; `SX14` formed at reconcile).** Reviewer:
        one fresh Fable subagent (`claude-fable-5-2`), both acts; act 1 committed `65b6f5e0`
        before the held sibling was released; sibling and review log folded below the verdict
        in the [brief](../../reviews/2026-11-29-1952-signscan-accepted-exceptions-cold.md). The
        list itself holds: it excuses exactly the 29 ids it names and every malformed shape
        built failed closed. No standing MAJOR, so no re-check of fixes is owed. MODERATE:
        `SX1` ("not a self-attestation hole" is worded stronger than it holds; probes pass a
        blocking scan with a tip commit that adds its own key, and a signed merge that keeps
        foreign-signed commits; the server-plane limb repeats BY1 of 2026-10-17 in part),
        `SX2` (the hand-back rule is stated where no starting session reads it, and nothing
        checks it), `SX3` (a failing commit landed after the ruling has no remedy), `SX4` (four
        children hold 35 hosted-session commits of the same class; the child workflow passes no
        list; never put to the principal), `SX5` (outside the delta: `signfleet --check` reads
        the old boundary form and evaluates no child). minor: `SX6` (five mutants survive the
        tests), `SX7` (an id after a Unicode line separator in a comment parses as an entry),
        `SX8` (a bare `#` counts as a reason), `SX9` (the ruling quotes "the 28", the list holds
        29; the 29th first appears in the recording session's build note). note: `SX10`–`SX13`,
        `SX14` (the list's cut-off date is prose only). NOT DONE, named in the verdict:
        `/security-review` (delta already landed; code read by hand), the server-plane limb and
        sibling Q3 live (each needs a write to GitHub). Nothing applied (rule 3).
      - 🎯 **Owed ask (principal's, rule 3: doctrine by function, a security guard's exception
        list and a landing rule):** rule on `SX1`–`SX14`, each fix or decline, from the
        verdict's *Follow-up checklist, as it stands after reconcile*. The reviewer names as
        decisions: the self-attestation wording in both homes (`SX1`, against G7 and BY1); where
        a hosted session meets the rule and whether merge commits stay enabled (`SX2`); the
        remedy for a post-ruling failing commit and who grants it (`SX3`); the children's 35,
        before any child's flip (`SX4`); whether the 29th entry is confirmed (`SX9`).
        Recommendation, the reviewer's reading: `SX5` becomes a board item for `signfleet`'s
        boundary reader; `SX6`–`SX8` and `SX14` are tests and two refusals in `load_accepted`;
        `SX10`–`SX13` notes, low priority or none. Fact for the ask, on form only (the
        orchestrator formed no finding): the reviewer wrote the security-lens probes in this
        public file and raised no private routing; act 1 was pushed at `65b6f5e0` under the
        drain's procedure, so a routing ruling now can only confirm or order follow-up.
        Routing: the fixes he picks become build items under `115`; `SX4` and `SX5` touch the
        fleet tools and the children.
