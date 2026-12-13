- [x] **Hand-up, the principal's words: a review that finds major issues has not failed. `FAIL` is the house's verdict word for exactly that, and `FAILED` is the run word for a pass that gave no verdict.** Reported 2026-12-13 by a private child's session at his request <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.

      **His words, 2026-12-13, verbatim**, after a session reported three
      finished reviews to him as "failed": *"To me a review has not "failed" if
      it found major issues - that is its purpose to find risks, issues and
      improvements. To say a review failed would mean something like it failed
      to produce a verdict or something"*. Then: *"Pass my last onto Atelier to
      consider updating in atelier repo and doctrine as required"*. So the
      change is asked for; its shape is atelier's to consider.

      **What the tree says today** (read at `origin/main`, 2026-12-13):

      - `skills/review/brief.md`, the closing-verdict paragraph: a pass closes
        with **PASS**, **PASS-WITH-FINDINGS** or **FAIL**, "the house's usual
        verdict words". A review that did its job and found a MAJOR closes on
        the third.
      - `skills/review/orchestrator-prompt.md`, the final-output block: the run
        ends `RESULT: <DONE|SKIPPED|BUDGET EXHAUSTED|FAILED>`. Here `FAILED`
        means what he means by it: no verdict was produced.
      - So one finished pass reads `RESULT: DONE` and `VERDICT: FAIL`, and a
        session relaying it says "the review failed". The verdict is on the
        work; nothing on the word says so.
      - `docs/method/REVIEW.md` § *The lifecycle* asks for a verdict and does
        not define the words. No surface found says how to report one to him.

      **Options, not decided here:**

      1. Rename the verdict words so they judge the work and cannot be read as
         the run, for example *sound*, *sound with findings*, *not ready to
         use*. Define them once in `REVIEW.md`, and point `brief.md` at it.
      2. Keep the words in the files, define them in `REVIEW.md` as the verdict
         on the work, and add a reporting rule: to the principal, say the
         review finished and what it found; "failed" is kept for a run with no
         verdict.
      3. Both: new words from a date, and the reporting rule.

      The filer leans to (3), because (2) alone leaves every reader to
      translate. Records already written keep their words. A rename has
      readers to check first: `tools/pointerscan.py` matches
      `PASS-WITH-FINDINGS` by name, and briefs already queued carry the
      old three.

      🧩 **Option 2 done 2026-12-13 (queue run 7191800f, Opus 5.5,
      principal-opened by `/atelier:work run`).** `REVIEW.md` § *The
      lifecycle* step 3 defines the three words as a judgement on the work,
      and says how a report to him puts one: the review finished, and what it
      found; "failed" only for a pass with no verdict. `skills/review/brief.md`
      and the drain report step in `skills/review/run.md` point at it. The
      definition follows what the records do: about 180 of the verdict lines
      that count MAJORs say PASS-WITH-FINDINGS with one or more, so the word is
      the reviewer's judgement and not a count.
      `review: not warranted`: it defines words already in use and carries his
      own sentence; a wrong report is seen by him the moment he reads it.
      ✅ **The words changed, 2026-12-13.** Asked whether new reviews should use
      clearer words, the principal picked *"Yes, new words (Recommended)"* (option text
      Claude's: *"New reviews say Sound, Sound with findings, or Not ready to use. Each
      describes the work, so it can't be mistaken for the review breaking. Old records
      keep their words"*). An answer to options offered, not a ruling in his words.
      Built the same day: `REVIEW.md` § *The lifecycle* step 3, `brief.md`, `run.md`, and
      `tools/pointerscan.py`, which reads both sets. No other tool here reads a verdict
      word. Briefs already queued stay as written.
      `review: not warranted`: three words swapped one for one, in a definition he read
      and picked.
