- [x] 💡 **A fleet command that writes only the owed briefs, ready for a review
      drain** `[S][skill]`. The principal, 2026-12-05, verbatim, after a session told
      him there was no briefs-only fleet command: *"we should have a atelier fleet
      command that writes the briefs that meet the bar in each repo so that we are
      ready for a review drain"*. Until then fleet briefing lived only inside
      `/atelier:fleet sweep` step 6a, bundled with pin bumps, CI, asks and leftovers.
      **Built 2026-12-05 (session bb956ba7):** `skills/fleet/briefs.md`, the action
      `/atelier:fleet briefs`. It takes `/atelier:review plan`'s owed, not yet
      briefed list, shows it, then drives one headless Opus brief-writer per brief
      (`brief-prompt.md`, one writer at a time per repo), verifies each brief at the
      pushed head, and re-runs the plan so the drain finds them. It is now the one
      home of fleet briefing: sweep step 6a runs its steps.
      **The bar, the part he named:** `brief-prompt.md` method step 2 gains skip (d),
      a clear fail of REVIEW.md's bar judged after reading the subject in full, never
      for a pass he ordered, borderline briefed (REVIEW.md § *Whether work earns a
      review at all*). The writer adds a `🎯 Not owed, for the principal` line under
      the pointer, the form the 2026-11-30 bar check used, and the report lists it.
      **A defect found on the way, fixed in the same change:** `brief-prompt.md`
      defined *owed* as the item's text or the principal's words only, leaving out
      the review pointer that `/atelier:review plan` step 1 counts first. Its
      sentence now names the pointer and cites the plan.
      Commitment: a skill that decides, unattended in every child, which owed
      reviews get a brief and which are sent back as not owed.
      Worst failure: a writer reads a review that is owed as a clear fail and sends
      it back, so a pass that should run never reaches a drain.
      Why the floor misses it: the tests pin the wording only; a wrong send-back
      reads as a clean `SKIPPED (d)` and is caught only if the principal reads the
      report's not-owed list closely.
      **Folded into the one finder, same day:** the first build kept the rule that
      a sent-back row is not briefed again in `briefs.md` alone, a second copy of
      finder logic that `/atelier:fleet plan` and `/atelier:review plan` did not
      share. It now lives in `/atelier:review plan` step 1 (rows **sent back**,
      shown in step 5), and every caller takes it from there.
      Cold pass: joins the open, unbriefed `160/2000` on `skills/fleet/` (one open
      pass per subject), whose delta now names these paths.
