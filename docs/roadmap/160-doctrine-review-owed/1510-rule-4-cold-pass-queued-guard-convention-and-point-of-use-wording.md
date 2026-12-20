- [ ] 🎯 **Rule-4 cold pass queued: a guard's own-work convention is a shared
      invariant (`GUARDS.md`, `370/020`), and a rule is worded for the moment
      of decision (`DOCUMENTATION.md` principle 6, `020/230`).** The authoring
      session (queue run 78ca9153, Opus 5.5, principal-opened, 2026-11-16 UTC,
      which dispatched the worker that wrote them) queues this and does not
      take it.
      *Tier:* Fable, the principal-named review tier, checked at selection; the
      pass waits for his explicit permission for Fable work.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/GUARDS.md` (new subsection after
      the threat model) and `docs/method/DOCUMENTATION.md` (principle 6): the
      commit that closes `370/020`, on `main`.
      *What to test hardest:* principle 6 must not become the preamble
      `020/250` warns against, and must not restate `PROPAGATION.md`'s
      `020/240` floor; both texts say they are agent-drafted, not rulings.
      *Approval:* the principal, 2026-11-17 UTC, through the device at the
      authoring run's close, his pick verbatim: *"API credit if parity"*
      (option text: *"Run them on the API credit lane where a pass can match
      laptop quality; any that can't wait for the drain."*). So: on the API
      credit only, where the pass reaches laptop parity; a pass that cannot
      waits for his next weekly drain. The authoring run (78ca9153) neither
      briefs nor starts it.
      *Claimed 2026-12-13T00:37Z* for the cold pass, in the principal's drain of 2026-12-13 (his words,
      verbatim: *"If we have a working and safe path to use API and/or batch API, there are any
      reviews that are suitable without reducing the integrity or quality of reviews. You can do
      those reviews using Batch and API from now for at least 100 dollars of API credit"*), which
      is the approval this item waits for. Orchestrator: headless session
      568dba15-ce93-4ac0-ac07-3ef1a6c92720 (Opus 5.5, a rule-4 off-tier orchestrator; it holds the
      context partition, forms no finding and writes no severity), started by drain session
      0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5), which wrote no brief and no delta. Reviewer:
      one Fable subagent, the newest version (exact model id in the verdict, as it reports it).
      Held sibling: already outside the tree, as the brief says; released after act 1 is committed.
      - [x] **Review:** brief [`2026-11-29-1932-guard-convention-and-point-of-use-wording-cold.md`](../../reviews/2026-11-29-1932-guard-convention-and-point-of-use-wording-cold.md) — PASS RAN.
        Folded 2026-12-13T00:51Z. Fable reviewer (exact model id in the verdict), orchestrated by
        headless session 568dba15, started by drain session 0c4e71bc; act 1 committed before the
        sibling opened.
      🎯 **Owed: the principal's rulings on `GW1`–`GW13`** (rule 3: self-authored doctrine, so
      every finding is his; nothing applied). **Verdict: PASS-WITH-FINDINGS, 1 MAJOR, 5 MODERATE,
      6 minor, 1 note.** The MAJOR: `GW1` the guard subsection says prevention "has to be
      structural", then prescribes a header comment bound only as a review question, without
      citing the stronger answers the house already holds (one copy, a replay test, a positive
      control). The MODERATEs: `GW2` the claim about `EVIDENCE.md` §18 is wrong (§18 already asks
      for a positive control and lists this guard case); `GW3` `CONCURRENCY.md` § *Beyond the
      repo* rule 1 and the new subsection bind the two sides of one name and neither points at the
      other; `GW6` principle 6 restates the `PROPAGATION.md` floor, unstamped, with no pointer
      back; `GW7` "not keyed to a condition a scanner could evaluate", read literally, forbids the
      form the repo's own hard constraints take; `GW9` principle 6 fails its own findability test
      and nothing brings a rule's writer to it (overlaps `115/500`). Privacy, his to rule: `GW12`
      (the intent record the subsection cites names private repositories; pre-dates the delta).
      `GW13` (minor) shows the class live: two of atelier's own tools hold different patterns for
      one claim stamp. The rest are in the verdict's follow-up checklist. Routing: bring the
      findings to him as one grouped ask; fixes, once ruled, go to a build session that is not
      the author (78ca9153); a MAJOR stands, so the fix earns its own cold re-check.

      💬 **Answered 2026-12-14 (NZDT): the principal accepted Claude's
      recommendation; this is not a ruling.** `GW1` only: the guard subsection
      points at the stronger answers the house already has (one copy, a replay test,
      a positive control), not only a header comment. The words, verbatim: *"yes to
      all but please be clear that this is the princiapl accepting your
      recommendation, not a ruling I've made. And as far as informed consent goes
      you have given me very little information (I've only see the 7 numbered bullet
      points above under the heading "Decisions for you", I don't have any other
      context or information in my head to better understand these)"*. The
      reservation stands beside the yes: the principal had seen one line on this,
      not the findings. Every other finding here was not put to the principal and is
      still owed. The fix goes to a build session that wrote none of this, and earns
      its own re-check.

      **Done 2026-12-14 (UTC), `GW1` only, the accepted recommendation above, by a
      build worker that wrote none of the delta.** `docs/method/GUARDS.md` § *Where a
      guard recognises its own work by a convention*: the subsection now ranks three
      answers above the header comment, strongest first, and points at each one's home
      (one copy: `REPO-STANDARD.md`, *One module per need*, with `tools/allowmarker.py`
      as the case; a replay: § *What every check declares*; a positive control:
      `EVIDENCE.md` §18). The comment stays as the least a guard owes, and the review
      question asks which of the three holds the convention. *Checked:* each pointer
      read at its target; no heading changed; `blockscan` clean. *One sentence of `GW2`
      was touched, because it could not stand beside the new pointer:* the line calling
      `EVIDENCE.md` §18 "a check shown once to display its failing state" that does not
      cover the guard. §18 came out of that sentence; nothing else of `GW2` was applied.
      *Left:* the verdict's counsel also puts "recognise by a fact where one exists"
      first; it is not in the recommendation the principal saw, so it is not in the
      list. `GW2`–`GW13` are still owed, and this fix earns its own re-check.

      The re-check is briefed on `160/2100`: [`2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.md`](../../reviews/2026-12-20-1249-guard-convention-standardise-cases-recheck-cold.md),
      2026-12-20, waiting on the principal's approval of the review tier.
