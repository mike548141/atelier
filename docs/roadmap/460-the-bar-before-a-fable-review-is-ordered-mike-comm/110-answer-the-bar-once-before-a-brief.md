- [x] **Whether a review is owed is answered once, on the item, before a brief is paid for**
      `[M][doctrine][tool]`. The principal, 2027-01-02, typed mid-turn in a private
      child's brief-writing session (c569bb71), verbatim: *"Why are you not checking if it
      meets the bar of needing a review before spending all my time and money writing a
      brief and running a review. I have ruled on this multiple times before"* · *"It
      needs to be fixed properly so it actually works in future, everytime I run briefs
      and reviews I get mixed answers on if it meets the bar for a review"*.
  - **What happened.** That session lined up 34 brief-writers from items that said a
    review was owed. Ten had been paid for when he asked whether they met the bar. Read
    against it, four clearly failed and two were not ready.
  - **Why it kept happening**, after `460/010` to `460/090`:
    1. `skills/fleet/briefs.md` gave the bar to each writer, so it was applied after the
       writer was started. `review plan` called a row owed because its item said so.
    2. Only a "no" was ever recorded. Author, plan, writer and drain each judged afresh.
    3. The bar and the re-check rule were two tests, and one fix could pass one and fail
       the other. "Re-check owed" stood on 100 items (`320/1290`).
    4. No tool stopped an unanswered one. `pointerscan` warns, and only on new pointers.
  - **Built:** `tools/reviewbar.py`; the guard in `instruments/ccfleet`; `REVIEW.md`
    *Answered once*; `review plan` step 1a and the actions that start from it.
  - **The repo's reading, not his words:** that the note is final until the subject
    changes, and that a re-check must meet the bar on the fix itself.
  - **Review:** `160/2310`.
