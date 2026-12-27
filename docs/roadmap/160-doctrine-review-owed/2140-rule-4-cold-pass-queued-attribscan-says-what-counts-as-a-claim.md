- [ ] 🎯 **Rule-4 cold pass queued: `attribscan` decides what counts as a claim and what
      counts as its evidence (`320/100`).** Authored 2026-12-14 by queue run 4817868d (Opus
      5.5 orchestrating a Sonnet 5.5 worker), which queues this and neither briefs nor takes
      it. Owed reviews run in the next drain; worth running before 2027-02-08, when the check
      is due to block.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/attribscan.py`, `tools/test_attribscan.py`,
      `tools/README.md`: the commits that raise its precision, up to and including the commit
      that lands this pointer.
      *Open sibling:* `160/1330`, the pass on the check as first built, has run and returned
      its verdict; its findings wait for the principal, and this delta is later work.
      *Intent record:* [`100-unquoted-attribution-is-invisible-to-quotescan-and-a-corroboration-for-070.md`](../320-child-filed-findings-via-pointing-up/100-unquoted-attribution-is-invisible-to-quotescan-and-a-corroboration-for-070.md).
      - [x] **Review:** brief [`2026-12-20-1346-attribscan-claim-and-evidence-precision-cold.md`](../../reviews/2026-12-20-1346-attribscan-claim-and-evidence-precision-cold.md) — PASS RAN 2026-12-27, folded.
        Briefed 2026-12-20 by a headless brief-writer (transcript `12cc1c6f`, Opus 5.5) started
        by a fleet health sweep (orchestrator session `5ec7b52c`); both are barred from the pass.
        Delta pinned to `b43eb0bc` and `68de5a95` (the pointer commit `40902b81` is board only).
        Queued then, waiting on the principal's approval of the review tier, which the weekly
        drain's order gave (claim below).
      - [x] **Claimed 2026-12-27T21:46Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session 12143eed, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a barred
        session (the brief-writer `12cc1c6f`, its starter `5ec7b52c`, queue run `4817868d` with
        its worker, session `d0ca5d24`). Reviewer: one fresh Fable subagent (the newest version;
        its exact model id goes in the verdict as it reports it). The held sibling is outside the
        repo (never committed) and is released only after act 1 is committed.
      - [ ] 🎯 **PASS RAN 2026-12-27 — Not ready to use, 1 MAJOR / 3 MODERATE / 7 minor / 2 notes**
        (`AQ1`–`AQ13`; act 1 was 1 MAJOR / 4 MODERATE / 4 minor / 2 notes before the reconcile).
        [Verdict](../../reviews/2026-12-20-1346-attribscan-claim-and-evidence-precision-cold.md),
        by one fresh Fable reviewer; act 1 landed as `e4df227e` before the held sibling was
        released; the sibling and the reviewer's log are folded verbatim below the verdict.
        Orchestrator: session 12143eed (off-tier, formed no finding, wrote no severity).
        **Standing MAJOR — `AQ1`:** the widened evidence window clears a claim on nearby text
        that is not about it (12 of 22 sampled evidence-cleared hits on live board items,
        doctrine and tool docs), so a green run cannot be read as a supported attribution.
        **The principal's to rule (rule 3; nothing is applied):** `AQ1` with the prior pass's
        standing `AT1` (`160/1330`) — the reviewer counsels tying evidence to the claim's own
        sentence; `AQ2` (the narrowing drops real claims, mainly a decision line whose ruler is
        named only in its heading); `AQ3` (whether `decisions` directories stay exempt; counsel:
        read them); `AQ4` (claim 10 false: most rules held by no test); `AQ8` (whether "by
        selection from" may clear a pick written as a ruling); and the minors `AQ5`–`AQ7`,
        `AQ9`, `AQ10`, `AQ12`. Whether the 2027-02-08 block stands was not judged; the verdict
        says its warnings can bear a block but its silence cannot be read as a pass.
        **Routing, owed ask:** `AQ6` (the scan goes quadratic on four crafted input shapes) is a
        low-severity denial-of-service finding in tooling this repo ships, so `REVIEW.md`'s
        security lens also routes it to `SECURITY.md`'s private path; the verdict is already
        public on push. Options: (a) leave it public and fix it as an ordinary finding, as
        earlier regex-timing findings in `docs/reviews/` were; (b) also file a private advisory.
        Recommendation: (a), the input is the committer's own text and the harm a stalled job.
        **Not done, named in the verdict:** the read-only fleet extension (machine load too
        high), so the owed fleet probe by exit code and whether every child's `decisions`
        directory is a decision record stay unchecked; every sampled window read by one reader.
