- [ ] 🎯 **Rule-4 cold pass queued: a verdict records its method and reasoning.** The authoring
      session (a principal-opened Opus 5.5 session, b27a9a78, 2026-11-15 UTC) queues this and does
      not take it.
      🔒 CLAIMED 2026-11-29T21:21Z by headless orchestrator session 6466fb26 (Opus 5.5, a rule-4 off-tier <!-- leakscan:allow:nz-phone: a session id, not a phone number -->
      orchestrator: it holds the context partition, forms no finding and writes no
      severity), started by drain session 90038f6a under the principal's weekly drain order of
      2026-11-30 NZDT: approved by the principal for this drain (the words are in the drain's
      private record). That order is the approval of Fable this item waits for. Reviewer: a
      fresh Fable session, tier checked at selection; not started or instructed by any barred
      session (b27a9a78 and everything it started or instructed; 8a554ca5). Sibling held out
      of the tree until act 1 is committed.
      ✅ PASS RAN 2026-11-29T21:50Z: **PASS-WITH-FINDINGS**, 0 MAJOR, 5 MODERATE, 8 minor, 2 notes
      (`VM1` to `VM15`, `VM15` formed at reconcile), by one fresh Fable 5.2 reviewer under off-tier
      orchestrator 6466fb26, which formed no finding. Verdict, folded sibling and review log:
      [`../../reviews/2026-11-29-1924-verdict-records-its-method-cold.md`](../../reviews/2026-11-29-1924-verdict-records-its-method-cold.md).
      Both rules capture the substance of the words they quote; the floor re-ran clean.
      **Standing MAJOR:** none.
      🎯 **Owed to the principal (rule 3: the delta is doctrine by function, so every finding is
      his to rule; nothing applied):**
      - MODERATE: `VM1` (the record rule says nothing of what a published record must not hold;
        an issue at reconcile, as most landed verdicts' appended logs carry a home path, a
        segment already on the closed list); `VM2` (the "same verdict" test cannot be secured by
        a re-run; the wording came with his own pasted example); `VM3` (what "incomplete" does
        and who reads for it); `VM4` (the join between the limits section and *A refused call is
        an ask*); `VM5` (the no-restatement rule's reach, and doctrine that already restates).
      - minor `VM6` to `VM12`, `VM15` (the home of his message's second and third paragraphs);
        notes `VM13`, `VM14`: as the verdict's follow-up checklist lists them.
      *Routing:* the fixes are doctrine edits to `REVIEW.md`, `AUTONOMY.md` and their mirrors,
      one application once he rules; `VM1` first, since every verdict published meanwhile is
      bound by it.
      *Tier:* Fable, the principal-named review tier, checked at selection; the pass waits for his
      explicit permission for Fable work.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/REVIEW.md` (the lifecycle's verdict step; the new
      paragraph *A verdict is only as trustworthy as the method behind it*; the *Not a rubber
      stamp* bullet's pointer to it) and `skills/review-brief/SKILL.md` (its mirror under
      *Running it and landing the verdict*): the commit that adds this item, on `main`, and
      the later commit that brings both to the drain's level of detail (below).
      *Principal's words, verbatim, 2026-11-15 UTC (2026-11-16 NZDT), unprompted, asking it be
      added to the doctrine:* *"If its not already in the doctrine I have a thought to add to it -
      a review must have irrefutable integrity to promote trust in the reviwers verdict. So its
      reasoning and methdology are as important as its verdicts"*. A ruling, not an answer: his
      own words, not a pick from offered options.
      *What was already there:* *What review is not* said a verdict earns trust by showing its
      work, but only as a guard against clean rubber stamps; the lifecycle's verdict step listed
      answers, findings and a checklist and asked for no method. A rough sweep found a method or
      coverage heading in 17 of 307 files under `docs/reviews/`; one verdict (`C5R8`) already
      raised a missing method as a finding.
      *Background, where the words came from:* the principal's weekly Fable drain session,
      `21a271a5` (Claude Code transcript, 2026-11-15 17:53 UTC onward, in a private repo; he
      pointed to it, 2026-11-15 UTC, as the place with more background and discussion). The
      sentence first came at 20:15 UTC, while he was discussing a reviewer's working-notes file
      and whether a resumed reviewer keeps its earlier reasoning; at 20:18 he asked for it to be
      passed to atelier verbatim. His full message at 20:15, verbatim: *"Regarding the open
      working-notes file. The main reason I prompted this earlier in the session is a review must
      have irrefutable integrity to promote trust in the reviwers verdict. So its reasoning and
      methdology are as important as its verdicts. Within the realms that calude will allow
      noting the model extraction limitations. / Extending on this point I do also see some value
      in the working-notes file to be able to ensure a resumed reviewer picks up everything from
      before it was interrupted. / Finally none of this can be allowed to reduce the quality and
      integrity of the review, it makes sense that a review is private / secret while its running
      and no other session is allowed to influence or effect that review short of my order as
      principal and for things like a review that is going to crash the system or do something
      harmful. But once the review is complete that veil of secrecy is no longer required"*. This
      delta binds only the first paragraph. His limit on it ("within the realms that calude will
      allow noting the model extraction limitations") and the second and third paragraphs are not
      yet in `REVIEW.md`, so the pass should judge whether they belong in this rule or in their
      own item. The transcript is the principal's record, not this repo's; a cold reviewer reads
      it only after its own findings are written, the same as deferred material.
      *The drain's practice, which the second commit follows:* on 2026-11-15 UTC the principal
      pasted, as his example of what he meant, the drain session's own summary of its reviewer
      log (verbatim): *"Every reviewer's log now records: / Its method: what it examined, in what
      order, for which of the brief's checks, and what it left out and why. / Every check: the
      exact command or file and line, and the result. / Every finding and every non-finding: the
      evidence, and the rule or criterion that decides it. / The test is that a third party could
      re-run the method and reach the same verdict."* The second commit also binds his
      "within the realms" limit: the record is the open account of the work, since a model's
      internal deliberation cannot be extracted. The running log, a review sealed while it runs,
      and its opening at the fold stay outside `REVIEW.md` for the pass to judge.
      *Widened 2026-11-16 UTC, the third commit:* the second commit had written his "within
      the realms" limit into `REVIEW.md` as a restatement of a model constraint. On being
      asked to check that reading, he ruled, verbatim: *"We should not be replicating third
      party or external constraints into the doctrine. For example if Anthropic change then
      the doctrine is drift, and its not my expectation it is theres. Claude is enforcing this
      within their products (either model and/or harness) and they dont need us to reinforce
      that. However the doctrine should help sessions how to navigate when it hits limits
      imposed by the harness or model etc. So that they are managed exceptions and not a fatal
      condition to the work in the session"*. So the third commit takes the restatement out of
      `REVIEW.md`, adds `AUTONOMY.md` § *A limit the tooling imposes is managed, never fatal*
      (how a session meets a model or harness limit), and extends `DOCUMENTATION.md`'s
      vendor-docs seam to the doctrine's own tooling. The same pass covers it: whether the new
      section stays clear of restating any vendor limit itself, whether "change the request,
      never smuggle it" squares with *A refused call is an ask*, and whether its two grounding
      cases carry it.
      *Questions worth the pass's time:* whether the four listed parts of the method record
      capture his words or narrow or widen them; whether "incomplete" needs a consequence the
      doctrine can ground, or would be invented; whether `reviewscan` or another guard should
      check for the record, and whether a heading-keyed check would be gamed; whether the
      paragraph sits in the right section; any other mirror site the sweep missed; whether the
      method record should cite the reviewer's working notes once the review is complete, given
      his point that the secrecy ends then; the "within the realms" question is now settled by his
      2026-11-16 ruling above.
      *Review:* no brief yet. Neither this session nor anyone it starts may write the brief or
      run the pass. The principal's answer, 2026-11-16 00:4x UTC, to the authoring session's
      ask whether to put it in this week's drain, verbatim: *"the next appropriate session can
      write the brief and the next time I run a fable drain this review can be run"*. So: the
      brief goes to the next session that passes rule 4's criterion and is writing briefs (an
      Opus brief-writer, no Fable); the pass is in scope for his next weekly drain, not before,
      and that drain is his to start. An answer, not a ruling: it covers this item only.
      - [x] ✅ **Review:** brief [`2026-11-29-1924-verdict-records-its-method-cold.md`](../../reviews/2026-11-29-1924-verdict-records-its-method-cold.md) — PASS RAN 2026-11-29, PASS-WITH-FINDINGS; findings owed above.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): VM6 VM7 VM8 VM9 VM10 VM11
        VM12 VM14 — text only. The two rules get their missing changelog entries, back-dated
        (VM6). `REVIEW.md` and `AUTONOMY.md` say which lines are his pasted example and which
        are the repo's working-out (VM7). The limits section's grounding cites the session
        record and the prompt file, says the resume came on the principal's word, and says
        which bullets the two cases carry (VM8); says a session a cap has ended leaves the
        naming to whoever resumes it (VM9); and points at the lane rule, the
        interrupted-session section and the decision device (VM10). The method-record
        paragraph has back "written as the reviewer goes: checks and evidence, not a
        transcript of thought", without the vendor limit he had taken out (VM11); says that it
        is the definition and a prompt compresses it (VM12); and points at `EVIDENCE.md` §5
        and §18 (VM14). No re-check owed: the pass returned no MAJOR (`320/1290`).
      - Not landed: VM12's other half, a line in `skills/review/orchestrator-prompt.md`
        pointing at the paragraph, because that file was in use by a running drain. Held for
        the pin-bump batch: VM6's clause in the child's reviews README.
