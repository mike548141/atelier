- [ ] 🎯 **Rule-4 cold pass queued: a pointer spells its upper bound as the commit that
      lands it, and `pointerscan` flags a symbolic one (`320/420` part (b)).** The
      authoring session (4c77ea94, `atelier-73`, Opus 5.5, principal-opened by
      `/atelier:work run`, whose Sonnet worker wrote it) queues this and neither briefs nor
      takes it.
      *Tier:* Fable, the principal-named review tier, checked at selection; it runs only on
      his approval (the general Fable hold), at the next drain by default (`460/060`).
      *Pass type:* code and doctrine, per `method/REVIEW.md` rule 4: a sentence in rule 4
      and a grammar check on every queued pointer.
      *Delta, scoped to paths:* `docs/method/REVIEW.md`, `tools/pointerscan.py`,
      `tools/test_pointerscan.py`, `tools/README.md`, `CHANGELOG.md`: every commit on
      `main` after `3899e84a` up to and including the commit that lands this pointer.
      *Its own pass, not a widening of `160/1460`:* that pass shares `REVIEW.md` but has a
      different subject (a verdict records its method) and the principal's own terms for
      it (briefed by the next session, run at his next drain), so it is not widened.
      *Intent record:*
      [`../320-child-filed-findings-via-pointing-up/420-a-queued-review-pointer-may-name-a-moving-bound.md`](../320-child-filed-findings-via-pointing-up/420-a-queued-review-pointer-may-name-a-moving-bound.md).
      *Claimed 2026-12-13T06:14Z* for the cold pass, in the principal's drain of 2026-12-13 (his words,
      verbatim: *"If we have a working and safe path to use API and/or batch API, there are any
      reviews that are suitable without reducing the integrity or quality of reviews. You can do
      those reviews using Batch and API from now for at least 100 dollars of API credit"*), which
      is the approval this item waits for. Orchestrator: headless session
      5c06674e-2167-4eb1-8687-4b5b2d6feba8 (Opus 5.5, a rule-4 off-tier orchestrator; it holds the
      context partition, forms no finding and writes no severity), started by drain session
      0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5), which wrote no brief and no delta. Neither
      is on the brief's barred list. Reviewer: one Fable subagent, the newest version (exact model
      id in the verdict, as it reports it). Held sibling: already outside the tree, never
      committed; released after act 1 is committed.
      - [x] **Review:** brief [`2026-11-29-1930-pointer-bound-no-symbolic-ref-cold.md`](../../reviews/2026-11-29-1930-pointer-bound-no-symbolic-ref-cold.md) — PASS RAN 2026-12-13, folded.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      🎯 **PASS RAN 2026-12-13 (Fable reviewer, `claude-fable-5-2`; headless orchestrator
      5c06674e-2167-4eb1-8687-4b5b2d6feba8, Opus 5.5, off-tier, formed no finding):
      PASS-WITH-FINDINGS, 10 findings: 1 MAJOR, 7 MINOR, 2 NOTE (`MB1`–`MB10`).** Act 1
      `732a61b2`; verdict unchanged at reconcile, no finding formed there; sibling and the
      reviewer's log folded into the verdict.
      *Standing MAJOR:* `MB1`, the check knows seven spellings of a moving ref and reads every
      other moving bound as clean ("up to and including HEAD", `<sha>..`, `..@`,
      `..upstream/main`, a delta with no upper end, which is live on open pointer `160/1780`).
      *Mike's to rule (rule 3; all 10, nothing applied):* MAJOR `MB1` (counsel: turn the leg
      round to warn when no recognised fixed bound is found, or at least widen the list and say
      it is examples); MINOR `MB2` (the self-referential words silence every ref in their
      sentence, a mixed bound included; tests do not pin it), `MB3` (no stated resolver for
      "the commit that lands this pointer": the hand-up's own `--diff-filter=A` command returns
      nothing for a pointer added in a merge, and a widened pointer has no named form), `MB4`
      (`CONCURRENCY.md` teaches a different form, not reconciled), `MB5` (the leg reads only
      `is_pointer` items, 35 of 146 open review items), `MB6` (false positives on ordinary
      prose; its only two hits on real text are both false), `MB7` (sixteen behaviour-changing
      regex mutations leave the tests green), `MB8` (warn-only where the hand-up asked for a
      red; the new-pointer block gate could carry it); NOTE `MB9` (a landed stamp skips the
      leg, a re-check queued on the same pointer included), `MB10` (five lists of the flagged
      forms, none complete).
      *Routing:* fixes, if he rules them, go to a build session that wrote none of this pass or
      the delta; a fixed MAJOR earns a re-check under `REVIEW.md` § *When a finding is fixed
      before use, and when fixes earn a re-check*. The principal's ask is owed: one plain
      briefing over the 10, the MAJOR first, with the verdict's counsel as the recommendation;
      the pass does not wait on it.

      💬 **Answered 2026-12-14 (NZDT): the principal accepted Claude's
      recommendation; this is not a ruling.** `MB1` only: the check warns when it
      finds no recognised fixed bound, in place of knowing seven spellings of a
      moving one. The words, verbatim: *"yes to all but please be clear that this is
      the princiapl accepting your recommendation, not a ruling I've made. And as
      far as informed consent goes you have given me very little information (I've
      only see the 7 numbered bullet points above under the heading "Decisions for
      you", I don't have any other context or information in my head to better
      understand these)"*. The reservation stands beside the yes: the principal had
      seen one line on this, not the findings. Every other finding here was not put
      to the principal and is still owed. The fix goes to a build session that wrote
      none of this, and earns its own re-check.

      🔧 **Fix built 2026-12-14 (queue run 4817, worker `qr-4817-pointer`; Sonnet-tier
      worker that wrote none of the pass or the delta; no re-check run, none started).**
      `MB1` only, the one accepted on the recommendation. `tools/pointerscan.py` now warns
      when a pointer's delta clause carries no recognised fixed bound (`fixed_bound`:
      a hash range; a commit or merge hash that is not only a start; "the commit that
      lands this pointer" / "the commit that closes `NNN/NNN`" and the other board events;
      a dated landing), and names no list of moving spellings. Every counter-example the
      verdict named is a test and warns; a delta of paths alone warns; a pointer with no
      delta line is not read (a wait that names no delta is not a review pointer, per
      `skills/review/plan.md`). Measured on the board's 917 distinct pointer texts: the
      old leg flagged 0; the new one flags 113 (73 on the split board, 40 in the one-file
      era), each read: all true (a delta of paths only, "the commits citing X", a branch
      or worktree name, an open end); 4 of today's 30 queued pointers (`160/1760`,
      `1770`, `1780` by citation, `2090` paths only), and two historic items in the section README (paths only). Four false flags met while
      iterating were fixed (a verb the form list lacked, the title's "delta" taken for
      the label, a bold run cutting the clause, an emphasis run read across two). Left: `MB2` (a moving ref beside a
      fixed form reads as bounded), `MB3`–`MB10` untouched; `160/1930`'s own re-check
      under `REVIEW.md` § *When a finding is fixed before use* is still owed.
      The re-check is briefed on `160/2130`: [`2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md`](../../reviews/2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md),
      2026-12-20, waiting on the principal's approval of the review tier.

      The bar, for the `MB1` fix (its re-check is `160/2130`):
      - **Commitment:** every child's authors take a quiet `pointerscan` as proof that a
        review's scope is fixed.
      - **Worst failure:** a moving bound read as fixed, so a reviewer passes commits the
        author never queued, or misses ones they did.
      - **Why the floor misses it:** the fixtures hold only the spellings someone thought of,
        the check only warns, and a miss prints exactly what a clean pointer prints.
