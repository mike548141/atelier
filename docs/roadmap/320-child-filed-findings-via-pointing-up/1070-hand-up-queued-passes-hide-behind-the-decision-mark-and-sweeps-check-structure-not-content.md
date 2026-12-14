- [~] (claimed 2026-12-14-1259, wt: atelier-qr-4817-sweep) 🎯 **Hand-up: 79 of atelier's 134 open "cold pass queued" items carry 🎯, not ⏳, on their state line, and 21 carry neither, so a count of the queue by its glyph reads 34. A fleet sweep proves each child's board and session-log *structure* but not that items follow the board's state-line conventions, which is less than the principal expects a sweep to guarantee.** Reported 2026-12-06 by a private child's fleet sweep, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.
      The principal asked for it, his words verbatim on 2026-12-06, about the
      first finding: *"Pass this up to atelier to look into"*.

      **1. The queued glyph is missing on most of atelier's own queue.**
      Measured at `origin/main` on 2026-12-06 by reading the first line of
      every open item file under `docs/roadmap/` whose state line says a
      cold pass, re-check or review is queued: **134 open; 34 wear ⏳, 79 wear
      🎯 instead, and 21 wear no mark.** The sweep's atelier worker found the
      same independently (it counted 116 queued, 36 by glyph, 80 under 🎯).
      `pointerscan`'s `state` rule flags exactly this: *"its title says a
      review is queued … but the state line is not the queued glyph — a
      session counting the queue misses it"*. It reported 21 such lines on
      one commit's hook run that day. That rule is warn-only, so nothing
      makes the lines change.
      What was checked of the impact: the child's drain reader takes an
      item's state from its checkbox (`- [ ]` open), not from ⏳, so in that
      estate every briefed one of these still ranked. What was not checked:
      any reader that sizes the queue by ⏳, as the board legend says a session
      does (`130/020`). Those undercount by about 100. Whether 🎯 is
      deliberate (the pass waits on the principal's approval of the review
      tier, which is a decision of his) or drift is atelier's to settle. The
      two marks mean different things, and the legend gives one line one
      state.

      **2. A sweep proves structure, not conventions, and the principal
      expects both.** The principal, verbatim, on 2026-12-06, after the sweep
      reported *"the structure is right everywhere, and the content only
      where a tool enforces it"*: *"My expectation is a fleet sweep makes sure
      every repo complies with the expected way of working as I change
      things. Like roadmap being broken into multiple smaller files per work
      item in a sub-folder etc.. Same for Sessions files and folders per
      doctrine structure"*.
      What the sweep did prove, read from every child's remote default
      branch: in 25 of 25 repos the board is one file per item in section
      sub-folders with a generated index and a legend, `docs/sessions/`
      holds the session files, and no retired one-file store
      (`SESSIONS.md`, `SESSIONS-ARCHIVE.md`, `ROADMAP-DONE.md`) is left.
      What no step proves: that each item's state line follows the legend
      (finding 1 is the example, and one child had seven open items with no
      checkbox), and that each session wrote its record. `worker-prompt.md`
      runs `board.py --check`, `archivecut` and the stale-restatement greps,
      but not `pointerscan` or any state-line check, and `pointerscan` is
      warn-only.
      Suggested (the design is atelier's): the sweep's conformance step
      runs the board's state-line rules (`pointerscan`'s `state` and
      `grammar`, and a checkbox-present check) and reports each child's
      count as a finding the worker fixes mechanically where the fix is
      unambiguous and lists where it is not. A rule a sweep cannot enforce is
      named in its report as not checked, never left out.

      **Not fixed in passing:** reported first. No child or atelier state
      line was changed.
