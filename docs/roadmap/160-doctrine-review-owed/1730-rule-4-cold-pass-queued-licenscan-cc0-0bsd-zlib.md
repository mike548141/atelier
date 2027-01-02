- [ ] 🎯 **Rule-4 cold pass queued: `licenscan` reads CC0-1.0, tells 0BSD
      from ISC, and reads Zlib (`320/890`).** A guard's recognition table
      changed, and a wrong signature is a silent misread (a licence named
      as another), so the change earns its own pass. The authoring session
      (c7a1e36e, Opus 5.5, a principal-opened queue run, 2026-11-23 UTC,
      which wrote the change inline) queues this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/licenscan.py`,
      `tools/test_licenscan.py`: the commit that closes `320/890`, on
      `main`.
      *Intent record:*
      [`../320-child-filed-findings-via-pointing-up/890-licenscan-cannot-read-a-cc0-licence.md`](../320-child-filed-findings-via-pointing-up/890-licenscan-cannot-read-a-cc0-licence.md).
      *What to test hardest:* signature order and overlap across every
      entry, not only the three touched (a body that carries two families'
      phrases, a licence quoted inside another's text); whether a
      single-phrase CC0 signature can fire on a file that merely mentions
      CC0; that a 0BSD body can no longer pass an `--expect ISC`.
      *Approval:* none yet; owed to the principal before the pass runs.
      💬 **Answered 2026-11-23 ~12:35 UTC (session c7a1e36e, AskUserQuestion), his pick:** *"Next drain (Recommended)"*, for this pass and
      the widened `160/1710` and `160/1680`: they wait for his next weekly
      drain.
      - [x] **Review:** brief [`2026-11-29-1950-licenscan-cc0-0bsd-zlib-cold.md`](../../reviews/2026-11-29-1950-licenscan-cc0-0bsd-zlib-cold.md) — ran 2026-12-20 UTC; verdict below.
        Briefed 2026-11-29 by a subagent worker of headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d
        for the 2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - [x] **Claimed 2026-12-20T11:10Z** for the 2026-12-21 NZDT weekly drain, under the
        principal's drain order of 2026-12-20 ~23:30 NZDT, verbatim: *"Start with one review at a
        time for now but we will ramp that up shortly I think"*. Orchestrator: a headless Opus 5.5
        session started for this pass by drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3; it is
        a rule-4 off-tier orchestrator, holds the context partition, commits the records and forms
        no finding and writes no severity. Neither it nor the drain session wrote the brief or the
        delta, and neither was started by a barred session. Reviewer: one fresh Fable subagent (the
        newest version; its exact model id goes in the verdict as it reports it). The held sibling
        is outside the repo (it was never committed) and is released only after act 1 is committed.
      - [ ] 🎯 **PASS RAN 2026-12-20 UTC** (reviewer `claude-fable-5-2`, effort high; orchestrated
        as claimed above): **FAIL** ("Not ready to use") on the brief's scope, the whole
        recognition table; on the delta's own lines alone PASS-WITH-FINDINGS. Unchanged at
        reconcile. **Tally: 1 MAJOR, 4 MODERATE, 4 minor, 3 notes** (`LC1`–`LC12`; cite as
        `160/1730 LC<n>`, the prefix collides with an earlier licenscan pass).
        [Verdict, reconcile, folded sibling and review log](../../reviews/2026-11-29-1950-licenscan-cc0-0bsd-zlib-cold.md).
        **Standing MAJOR:** `LC1`, pre-dating the delta: the publishers' own GPL-3.0 and MPL-2.0
        texts read as `AGPL-3.0` and EPL-2.0 as `GPL-2.0`, so a correctly declared GPL-3.0 repo is
        blocked and declaring AGPL turns it green.
        **The principal's to rule (rule 3, all twelve; nothing applied):** `LC1` (MAJOR; a fix
        and a re-check scoped to it, on the reviewer's classing); MODERATE `LC2` (0BSD needle lacks
        its closing stop, so an ISC-style grant with another condition reads as 0BSD), `LC3` (CC0
        matched by name alone; the ask names the deed-only trade-off), `LC4` (stub fixtures, 9 of 15
        table mutants stay green), `LC5` (presence not identity, 197 foreign SPDX texts read as a
        table id); minor `LC6`–`LC9` (`LC9`'s ask names the 2026-08-06 decision on its class);
        notes `LC10`–`LC12`.
        **Routing:** a fix session for whatever he accepts, then a rule-4 re-check scoped to
        those fixes; the item stays open until he rules.
      - **Plain repairs, 2027-01-02 UTC** (queue run 94708ddd, Sonnet 5.6), `tools/licenscan.py` and its
        tests. Repaired: `LC1` (a copyleft text is read by its title, the name with its version
        straight after it, before any loose phrase), `LC2` (0BSD's sentence now ends at its full
        stop), `LC4` (every id has a passage in the tests; `--selftest` covers the look-alikes;
        whole third-party texts are not vendored, short exact passages instead), `LC6` (Zlib also
        needs "appreciated but is not required"; the `Cube` text, which asks no more than Zlib in
        that sentence, still reads as Zlib), `LC7` (CC0's classifier is read from a pyproject;
        three spellings added), `LC11` (a run that excused something names the licence). `LC8`:
        the changelog entry is added at the landing. Left as the principal's choices: `LC3`, `LC5`,
        `LC9`. Nothing to do: `LC10`, `LC12`. Not seen: a licence with a clause added or removed
        outside the phrases matched still takes the licence's name (part of `LC5`).
      - **Review bar:** not-owed · 2027-01-02 · by 94708ddd · at 8af4b298
        - Covers: the licenscan repairs of 2027-01-02, LC1 first
        - Commitment: a repo's declared licence is checked against its text before it is
          published
        - Worst failure: a licence text is read as another and a wrong declaration passes
        - Caught by: the tests hold a passage for every claimed licence and its look-alikes;
          the orchestrator re-ran old against new over all 831 SPDX texts and every changed
          reading is a correction; each run prints the licence it read
