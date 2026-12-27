- [ ] 🎯 **Reinforce in doctrine that a review is never cut down to fit a
      budget, and guard it in code where a guard can reach**
      `[M][doctrine][code]`. Mike commissioned this, 2026-10-04. Verbatim:

      > I don't think the following point is well understood as several
      > sessions are offering to decay brief and review work to save money.
      > Add a job to the board to reinforce the following point in the
      > doctrine and make it policy as code if we can find a way to do so
      > e.g. how to write a brief and the review process in macro and micro
      >
      > My point:
      > "Remember that review work / sessions are never allowed to down grade
      > the integrity or quality of the review process to meet a budget.
      > Quality is more important than cost.
      > If we run out of budget then we will resume the work when the budget
      > replenishes"

      **The filing session's reading, beneath his words and not a
      substitute for them.** Budget may decide how many reviews run and
      when. It never decides how a review is run. When the allowance runs
      out, the work pauses and resumes after it replenishes.
      **Evidence, one instance measured.** The session that filed this
      offered him, in a structured ask on 2026-10-04, an option to share
      one reviewer across several small queued passes "for roughly 15–25%
      of a week" in place of one reviewer per pass. He did not take it and
      then stated the rule. He reports several sessions doing the same; the
      filing session has seen only its own, so the count across sessions is
      unmeasured.
      **What the house says today, and where it pulls the other way.**
      - `ECONOMICS.md` § the self-check: the cap never moves work
        down-tier, and at the cap the choice is delay or pay. That covers
        the reviewer's tier. It does not cover a review's shape, depth or
        brief.
      - `ECONOMICS.md` § *Match the ceremony to the risk* calls review
        gates spend, to be applied in proportion to the cost of being
        wrong. A session under a tight allowance can read that as licence
        to thin a review. The two need reconciling: risk sets whether a
        review is owed and of what kind; once owed, budget does not shrink
        it.
      - `REVIEW.md` says how a review runs and has no sentence on budget.
      **Owed, not built:**
      - (a) the doctrine wording and its home, quoting him. Candidates:
        `REVIEW.md` (a rule beside rule 4), `ECONOMICS.md` (both sections
        above), and the review-brief skill, which is where a brief-writer
        is reading at the moment the temptation arises.
      - (b) a definition of the process that may not be decayed, at both
        scales he names. Macro: one fresh reviewer per pass, the named
        tier, the brief-and-sibling split, both phases, every re-run on
        the list. Micro: what a brief must contain. Without a stated
        whole, "downgrade" has nothing to be measured against.
      - (c) policy as code, as far as a guard can reach. Candidates only,
        none chosen: `reviewscan` requiring a brief's fixed parts (the four
        lenses, a re-run list, the deferred-reading bar, spawn provenance
        with the tier); one brief per queue pointer and one verdict per
        brief; a verdict's re-run ledger covering every line of the
        brief's re-run list; a paused pass recorded as paused, never
        closed. What a guard cannot see is an offer made in conversation,
        so that half stays with the wording at the point of use.
      - (d) the resume path: how a pass that stops at the cap is recorded
        and picked up, so pausing is the easy route.
      **Review.** This is doctrine about review written by sessions that
      run reviews, so its wording earns a rule-4 pass before it binds.
      🚫 2026-11-02: a design-pass brief on this item was written and
      WITHDRAWN by Mike the same night, before any pass ran: the line above
      asks only for a pass on the wording once it exists. Kept at
      [withdrawn/2026-11-01-1154-review-never-thinned-for-budget-cold](../../reviews/withdrawn/2026-11-01-1154-review-never-thinned-for-budget-cold.md).
      - 🔀 Tidied 2026-11-16 (C0557, verified high; Mike approved 2026-11-16):
        not an ask of Mike. He commissioned this on 2026-10-04 in his own words
        (lines 3-16); what is owed (line 41 on) is the doctrine wording and its
        guards, agent work. The brief he withdrew (lines 63-66) was for a design
        pass, not a question to him. Nothing above was changed; the original
        text is as it was. To revert: delete this line (its commit is listed in
        `docs/sessions/2026-11-16-0534-asks-tidy-applied.md`).
      - 🔀 2026-11-16 (C0557): removed the 🎯 marker from this item's first line,
        because this ask is not Mike's (tidy line above). Original: that line
        began `- [ ] 🎯`. To revert: git revert this repo's marker commit (listed
        in `docs/sessions/2026-11-16-0534-asks-tidy-applied.md`).
      🔒 CLAIMED 2026-11-16T11:02Z (claimed 2026-11-16-1102, wt: qr-78ca-review) by queue-run
      session 78ca9153 (Opus 5.5, principal-opened).
      🧩 2026-11-16 (queue run 78ca): slice 1 of (a) landed. `docs/method/REVIEW.md`,
      the paragraph *Budget decides how many reviews run and when, never how a
      review is run*, quotes his words and points at `ECONOMICS.md` § *Know the
      marginal cost of the running model* for the tier version instead of
      repeating it. Still owed: `ECONOMICS.md` and the review-brief skill
      wording, (b) the macro and micro definition, (c) the guard in code, (d)
      the resume record, and the rule-4 pass on the wording.
      🔒 CLAIMED 2026-11-20T07:40Z (claimed 2026-11-20-0740, wt: atelier-qr-08cd-review) by queue-run
      session 08cd3b95 (Opus 5.5, principal-opened). Scope: slice 2: ECONOMICS.md and review-brief wording, the macro and micro definition (b).
      🧩 2026-11-20 (queue run 08cd): slice 2 landed, the rest of (a) and all
      of (b). `docs/method/ECONOMICS.md` § *Match the ceremony to the risk*
      now says risk sets whether a review is owed and of what kind and budget
      never shrinks one that is owed; § *Know the marginal cost of the running
      model* and § *Triggering reviews* point at the `REVIEW.md` paragraph
      rather than restating it. The review-brief skill says it where a
      brief-writer decides whether a review is owed and where it starts the
      brief, pointing at the same paragraph. The child template's
      `docs/build/templates/docs/ECONOMICS.md` carries one line to match, the
      V3 mirror. (b) is in `docs/method/REVIEW.md` beneath the slice-1
      paragraph, *The whole process, at both scales*: each macro and micro
      line cites the rule that already requires it, and adds none. One element
      this item lists is not required anywhere on its own: one reviewer per
      pass is practice, and the review-drain skill's shape, but no rule states
      it with budget out of the picture; the text says so and leaves it to the
      rule-4 pass and the principal. Still owed: (c) the guard in code, (d)
      the resume record, and the rule-4 cold pass on the wording of both
      slices, which a Fable session this run did not start must take.
      🔓 2026-11-20 UTC: queue run 08cd3b95 releases its claim with slice 2
      landed; (c) the guard in code, (d) the resume record and the rule-4
      passes (`160/1490`, `160/1630`) remain, open to any session.
      🧩 2026-12-13 (queue run 7191800f, from `320/1160`): one more candidate for
      (c), with a measured case behind it. The spawn prompt and the act 2
      release message are quoted in the verdict's provenance, so `reviewscan`
      can refuse a verdict whose quoted messages carry cost, budget or time-left
      words. On 2026-12-13 that would have caught the one pass of twelve whose
      orchestrator told its reviewer *"Budget is tight"*. It cannot see a
      reviewer that trims in silence. The prompt itself now bars the words
      (`skills/review/orchestrator-prompt.md`).
      🔎 2026-12-13 (queue run 7191800f): **the candidate above does not work as
      put.** A drain's approval is usually a sentence about a budget and a
      deadline, and the pass prompt told the orchestrator to hand it to the
      reviewer, so nearly every quoted spawn prompt would carry the words.
      That hand-over was itself the leak: the prompt now says only that the
      principal approved the pass, and when. **Better place for the guard:**
      `ccfleet`, as a pass ends. It already reads the pass's own transcript for
      `models=`, so it can read what was really sent (the `Agent` and
      `SendMessage` inputs) and not a later quotation of it, and name a pass
      whose messages carry cost, budget or time-left words on its `END` line,
      as a thing to look at, never a verdict.
      🧩 2026-12-13 (queue run 7191800f, from the 2026-12-13 notes above): the `ccfleet`
      guard for (c) is built. When a pass, resume or fold ends, `ccfleet` reads the
      session's own transcript for what the orchestrator really sent: the `prompt` of each
      `Agent` call and the `message` of each `SendMessage` call, nothing else (the
      `content` copy in a `SendMessage` call is cut at 50 characters, so it is not used).
      A phrase that addresses the reader, in a sentence with no negation before it, adds
      `told=budget,cost,time` (any of the three, `-` for none) to the `END` line and
      `<log>.end`, prints one `TOLD` line, and is listed by `ccfleet status`. It changes
      no exit code, `RESULT` or bad-end count. **Measured** over the 163 per-pass
      orchestrator transcripts on this machine (11 sent nothing): 79 are named, 84 are
      not. 3 of the 79 are direct pressure (a budget called tight with a figure left, a
      budget called new that the principal wants conserved, a budget window that
      closes). The other 76 are the approval hand-over this item found: the principal's
      drain order quoted to the reviewer ("before budget expires", "approval lapses at
      the reset", "drain the weekly budget"). **False positives:** none found in the 79
      (every distinct matched phrase was read in context). One came close while
      tuning: a bare "drain ... budget" pattern matched a review of the drain's own
      budget meter, so the pattern now needs the verb form ("drain the weekly budget").
      The 9 passes whose subject is a spend tool are all unnamed. **Missed on purpose:**
      7 passes quote the principal's "other than my weekly budget" (no pressure in it),
      and the resume notices and the stop rule name the weekly limit (a fact and a
      protocol, not pressure). **Left:** the phrase list comes from one machine's
      transcripts, so a new wording gets through until it is added; the guard cannot see
      a reviewer that trims in silence; `reviewscan` (the other candidate in (c)) is
      untouched.
      review: not warranted for the guard (it reports and changes no result; a missed
      phrase leaves the review rules as they stood). Still owed on this item: (d), a
      paused pass recorded as paused, and the rule-4 passes `160/1490` and `160/1630`.
      🧩 2026-12-14 (queue run 4817868d): (d) is written. `docs/method/REVIEW.md`, after
      the budget paragraph, says how a pass the allowance cuts off is recorded as paused and
      who may pick it up. It states what the drain's Mode 2 already does and adds no
      requirement. review: not warranted — a restatement of practice already in the skill,
      which is the surface a resume follows. Still owed here: the rule-4 passes `160/1490`
      and `160/1630`.
      ⏳ **Review:** brief written 2026-12-20 UTC by a fleet brief-writer (transcript id
      `60e76294`, started by orchestrator session `5ec7b52c`, a fleet health sweep):
      [`2026-12-20-1638-paused-pass-recorded-not-failed-cold.md`](../../reviews/2026-12-20-1638-paused-pass-recorded-not-failed-cold.md),
      a rule-4 doctrine pass on (d), the paused-pass paragraph `3b251fb6` landed in
      `docs/method/REVIEW.md` after the 2026-12-13 pass, and the two lines it edited above it.
      Queued, waiting on the principal's approval of the review tier. The pass the 2026-12-14
      line names as still owed already ran: `160/1630` was folded into `160/1490`, whose pass ran
      2026-12-13 and whose findings `PT1`–`PT16` wait on his rulings there.
      - **Claimed 2026-12-27T13:43Z** for the cold pass on (d), brief
        `2026-12-20-1638-paused-pass-recorded-not-failed-cold.md`, in the weekly drain for the
        budget ending 2026-12-27 23:00 UTC, approved by the principal for this drain: Mon
        2026-12-28 ~00:10 NZDT, typing the review run command with no further words, his standing
        form for ordering the weekly drain. That order is the approval of the review tier this
        item and its brief wait on. Orchestrator: headless Opus 5.5 session 98e20585, started for
        this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier
        orchestrator, holds the context partition, commits the records, forms no finding and
        writes no severity. Neither it nor the drain session wrote the brief or the delta, and
        neither was started by a barred session (60e76294, 4817868d, 78ca9153, 08cd3b95,
        5ec7b52c; and, from this item's history, 7191800f, which built the `ccfleet` guard claim
        1 rests on). Reviewer: one fresh Fable subagent (the newest version; its exact model id
        goes in the verdict as it reports it). The held sibling is outside the repo (it was
        never committed) and is released only after act 1 is committed.
      - ✅ **PASS RAN 2026-12-27 UTC — Not ready to use, 1 MAJOR · 6 MINOR · 5 NOTE (`RPA1`–`RPA12`).**
        Reviewer: one fresh Fable subagent (`claude-fable-5-2`), both acts; act 1 committed
        `f6b99c53` before the held sibling was released; sibling and review log folded below
        the verdict in the [brief](../../reviews/2026-12-20-1638-paused-pass-recorded-not-failed-cold.md).
        The verdict is narrow: the pause rules that protect a review hold; one sentence, the
        closing "already does" claim and the two edited status lines are not to be relied on.
        **Standing MAJOR:** `RPA1`, the item's dated "paused" line the paragraph promises is
        written by nothing (three of three traced cut-offs left none). MINOR: `RPA2` (nothing
        stops a part-run pass's findings being reported), `RPA3` ("each is done at the time"
        untrue of two bullets), `RPA4` (the unreachable reviewer unsaid), `RPA5` (the resume
        gate worded wider than Mode 2's), `RPA6` (two homes for one rule, already differing),
        `RPA10` (the 2026-12-14 "not warranted" line rests on "adds no requirement", untrue).
        NOTE: `RPA7`, `RPA8`, `RPA9`, `RPA11`, `RPA12`. Nothing applied (rule 3).
      - 🎯 **Owed ask (principal's, rule 3: house doctrine on review):** rule on `RPA1`–`RPA12`,
        each fix or decline, from the verdict's *Final findings* and *Follow-up checklist*.
        `RPA1` has two routes, his choice: build the pause record (the claim line extended in
        place, `· at: paused <date>, act N, reviewer <agent id>`, written by the drain session
        or the orchestrator, and the review plan listing held passes), or strike the sentence
        and say what is true (the kept claim and the pass's `BUDGET EXHAUSTED` result are the
        record). Recommendation, the reviewer's reading of class: fix the three issues
        (`RPA1`, `RPA2`, `RPA10`) before the paragraph is next relied on; the risks wait on
        evidence or ride the same small edit. Until `RPA1` is settled, the pause goes back
        among what is owed on the two edited lines. Routing: the fix is a doctrine edit for a
        session that is none of the delta's authors; because `RPA1` is a MAJOR fixed before
        use, one re-check of the fixes is owed on this item, in a drain he orders. `RPA11`
        adds a mark owed on `160/1490` (`PT11`, `PT14`), to rule with these.
