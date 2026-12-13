- [x] **A standard close-out layout for every session, ruled element by
      element.** The principal, 2026-11-29, verbatim, with five screenshots
      of recent closes from two child repos: *"I would like to take the
      valuable parts of these in a standard close out for any session. The
      close outs do vary a bit but are fairly consistent, Have a look at them
      to see what you think are the valuable bits for every session to do
      consistently and give me the option to approve/deny/alter each one. The
      idea here is to make it easier for me to quickly scan the close out and
      1. see anything unusual or issues that I should read properly 2. Get a
      good feel of the work the session did and what went well or badly 3.
      have the detail there if I need or want it"*. He called out: *"A large
      heading saying something like "[icon] Session Ready to Close:
      [session-id]" The icon should be a large green tick assumign the
      session is ready to close. If there are issue that heading and the icon
      should change of course"* · *"A single line synopsis of the session as
      a sub-heading - the TLDR for the session"* · *"A summary of the work
      organised by topic/subject"* · *"The questions and decisions or actions
      open for me"* · *"Recorded where future sessions will find it. At the
      heading level should be a large icon and Yes or No, Again like all the
      icons in this green ticks, amber warning triangle signs or red cross
      for a issue icons help. I dont find the target icon useful in any of
      these. Follow that with the bulleted/numbered points"* · *"ccclose
      findings and the sessions response to each as a table"* · *"Where you
      give me files/web links or whatever making them clickable is helpful.
      Also smaller icons on the individual lines of text help too e.g. a
      green tick at the start of a long sentence tells me it went well
      before I read it, a red cross at the start of a bullet or long sentence
      tells me something went wrong so I should read the detail etc."* ·
      *"The identifiers block"* · *"Put this on the board as work to do
      later"*.
      **His picks** (session 7e1d3266, AskUserQuestion, four multi-select
      questions, options Claude's, every one ticked; answers, not rulings in
      his words): in this order, top to bottom:
      1. **Status heading**: large `✅ Session ready to close: <messaging
         name>`; `⚠️` (ready, with things to read) or `❌` (not ready, and
         why) when that is true.
      2. **One-line TL;DR** as the sub-heading.
      3. **"Needs your eye"**: only the ❌/⚠️ items worth reading properly,
         or "Nothing unusual".
      4. **Summary by topic**, each line icon-led.
      5. **Went well / went badly**: the session's own slips named, and what
         went notably well.
      6. **Open for you**: questions, decisions and actions that are his,
         then the existing one-at-a-time walk-through.
      7. **Queued next**: work left for later sessions, one line each, apart
         from his questions.
      8. **Recorded? Yes/No** heading with a large icon, then the bullets
         (decisions, evidence, learnings, queued work).
      9. **`ccclose` table**: finding | what the session did about it.
      10. **Checks line**: the last full test and CI result and the commit it
          ran on.
      11. **Identifiers block**, last.
      Style across the whole close: **fixed order** (above); **clickable
      links** for every file, page and URL; **icon-led lines** (✅ ⚠️ ❌ at
      the start of a line that carries a verdict); **no 🎯 in closes**;
      **tables** for anything with more than one dimension.
      **Build:** the close is his session-open prompt's *Ending the session*
      steps (principal-owned text, `180/090`): rewrite them to this layout,
      quoting this item as his say-so, and keep
      `tools/test_work_run_single_source.py` and the template tests green.
      Check that `/atelier:session close` (which runs that text) needs no
      change of its own, and whether `ccclose` can print its findings
      already shaped as rows for item 9.
      ✅ **Built 2026-12-13 (queue run 7191800f, Opus 5.5, inline).** The layout
      is now in the prompt's *Ending the session* section, after the three
      steps, as eleven parts in his order plus the style line (icon-led lines,
      clickable links, tables, no 🎯). **Nothing of his was cut or reworded:**
      the steps stand as they were and the layout is added below them, so no
      trim is owed to him for a look. `/atelier:session close` needs no change:
      it runs that section from the committed copy, and its 17 tests pass, as do
      `work run`'s 13 and the template file's 58. `ccclose` prints no
      ready-made rows: each finding is already one labelled line, and the
      table's second column, what the session did, is only the session's to
      write. `review: not warranted`: it sets how a report is laid out, from
      his own ticked picks; he reads every close, so a wrong part shows at the
      first one, and no gate or other work rests on it.
