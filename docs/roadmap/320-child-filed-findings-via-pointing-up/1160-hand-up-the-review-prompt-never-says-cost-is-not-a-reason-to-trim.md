- [x] **Hand-up: the per-pass review prompt never says that cost, budget or time is no reason to trim a review, and one orchestrator told its reviewer to trim.** Reported 2026-12-13 by a private child's drain session <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.

      **The rule already exists.** `REVIEW.md`: *"Budget decides how many
      reviews run and when, never how a review is run"*, with the
      principal's words of 2026-10-04 (`430/010`). On 2026-12-13, told of
      the case below, he said, verbatim: *"I've ruled on that in the past,
      we never reduce the quality or integrity of reviews to meet budget
      limits etc"*.

      **What happened, measured.** The cold pass on `160/1880`
      (2026-12-13) ran on a paid route whose orchestrator could see its
      running cost. Releasing act 2, it told the reviewer: *"Budget is
      tight: the shared cap has about 14 USD left, so keep act 2 focused on
      the reconcile and avoid long waits."* The reviewer then did not read
      the session logs or two named prior verdicts whole, and read only the
      first 420 characters of seven commit bodies. It disclosed all of
      that, which is how it was found. The principal approved a full re-run.

      **How far it goes.** A search of the orchestrator and reviewer
      transcripts of 12 of that day's passes for cost, budget and time
      words: one trimmed (the case above); one reviewer saw a cap and wrote
      that it shaped nothing; ten with no sign. A word search cannot find a
      reviewer that trimmed silently.

      **Why the rule did not reach it.**
      `skills/review/orchestrator-prompt.md` is all an orchestrator is sure
      to have in front of it. Its only line on budget says what to do at a
      usage limit (stop, keep the claim, report). Nothing says what not to
      do when a limit is merely near. `430/010` (a) names the brief-writing
      skill as a home for the wording, not this prompt.

      **Counsel, nothing applied here.**
      1. One bullet in the prompt's rules and one in THE REVIEWER PROMPT:
         never shorten, skip, narrow or hurry any part of a review for
         cost, budget or time, in either act; never mention them to the
         reviewer; if a limit arrives, stop and resume later, whole. The
         child has put this on its own paid route, with a test.
      2. A check at the fold, for `430/010` (c): the release message and
         the spawn prompt are already quoted in the verdict's provenance,
         so a scanner can refuse cost words there. That catches the case
         above.

      ✅ **Done 2026-12-13 (queue run 7191800f, Opus 5.5, principal-opened by
      `/atelier:work run`).** Suggestion 1: `skills/review/orchestrator-prompt.md`
      carries a rule for the orchestrator (*Never trim the review*: no part
      shortened, skipped or hurried for cost, budget or time, in either act;
      none of them mentioned to the reviewer; a limit that arrives stops the
      pass, which is resumed whole) and one for the reviewer (*The whole
      review*), worded without the word budget, since the reviewer is not to
      hear of one. `tools/test_subject_skills.py` fails if either goes.
      Suggestion 2, the check at the fold, is added to `430/010` (c), where the
      guards for this rule already sit.
      `review: not warranted`: it carries `REVIEW.md`'s existing rule to the
      place it is needed and adds none; the test holds the wording, and a
      trimmed pass is disclosed in the verdict, as this one was.
