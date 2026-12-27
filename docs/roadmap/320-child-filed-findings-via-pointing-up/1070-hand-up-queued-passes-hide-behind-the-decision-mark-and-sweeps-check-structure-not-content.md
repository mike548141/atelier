- [x] **Hand-up: 79 of atelier's 134 open "cold pass queued" items carry 🎯, not ⏳, on their state line, and 21 carry neither, so a count of the queue by its glyph reads 34. A fleet sweep proves each child's board and session-log *structure* but not that items follow the board's state-line conventions, which is less than the principal expects a sweep to guarantee.** Reported 2026-12-06 by a private child's fleet sweep, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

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

      **Finding 2 built 2026-12-14 (`CHANGELOG.md`; finding 1 untouched, no
      mark changed).** The sweep's worker now runs `pointerscan` and
      `board.py --check` read-only (`skills/fleet/worker-prompt.md` step 2a,
      `skills/fleet/sweep.md` step 6e), reports counts by rule, fixes only
      `state:done`, lists the rest, and the report ends in `Not checked:`.
      `pointerscan` gained a `by rule:` line and `--json` `counts`
      (`state:unglyphed`, `state:landed`, `state:done`, `grammar`, `cycle`,
      `bar`). **The checkbox check already existed:** `board.py --check`
      fails an item file with no state line, so none was built; the
      child with seven checkbox-less items was therefore either red already
      or outside that check's reach (not found; the five checked below had
      none). Neither tool is wired to turn a child red.
      Measured read-only on 2026-12-14, counts only: atelier 22
      `state:unglyphed`, 11 `grammar`; five other children: three
      clean, one 2 `state:landed`, 15 `grammar`, 14 `cycle`, one
      2 `state:done`, 5 `grammar`, 1 `cycle`; no child had an item with no
      state line; `bar` 0 everywhere.
      **Not checked, named in the sweep text:** that each session wrote its
      record (no existing tool proves it: `ccclose` reads one live session,
      `archivecut` proves a cut, `reviewscan` and `board.py` do not read
      sessions); that a mark is true; item files nested below a section
      folder, which `board.py` skips (one child holds one, a deliberate
      frozen archive). **Left:** finding 1 (may a queued review wear 🎯);
      a tool that can prove session records, if the principal wants it;
      the 22 here are the principal's to settle with finding 1.
      review: not warranted — a count in a report and a prompt step; no exit code moves, and
      the one edit it allows a worker needs a recorded verdict first.
      🎯 **Not owed, for the principal** (bar check by a fleet brief-writer,
      orchestrator session 5ec7b52c, 2026-12-20): the third answer fails for
      the built leg. The `pointerscan` half (`by rule:` line, `--json`
      `counts`) is an output shape on an already-reviewed tool its tests
      cover, a loud failure on the never-a-pass list; the sweep half adds a
      read-only count and one edit (`state:done`) that the worker makes only
      after reading the verdict on file, and lists unfixed otherwise, so the
      sweep report shows any wrong count or edit. Finding 1 is an open
      question with nothing built, so there is nothing to review yet: the
      change that settles it answers the bar itself. The plan's finder listed
      this item because it matched this item's description of *other* items'
      queued passes (finding 1's measurement), not because of any review pointer.
      The principal rules whether it runs, joins another pass, or closes.
      - **Closed** (2026-12-27 UTC, queue run 79165f65). Finding 2 was built on 2026-12-14, and
        the brief-writer's check says no review of it is owed. Finding 1 is answered by the
        board's legend (`docs/roadmap/README.md`): ⏳ says a review is queued, the commit that
        lands its verdict takes ⏳ off, and 🎯 then means a ruling is owed. The same day the 🎯
        came off the items that owe only a re-check.
