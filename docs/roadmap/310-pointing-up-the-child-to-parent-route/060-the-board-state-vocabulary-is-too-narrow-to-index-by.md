- [x] **The board's state vocabulary is too narrow to index work by** —
      `[M][docs]` — **filed from a child (faves) 2026-08-18 by the § *Pointing
      up* route, on Mike's ruling that this is the house's to decide.** Options
      are **offered, not recommended**; atelier may use, adapt, replace or
      decline any of them.
      - ⏭️ Overtaken (estate-health dedupe, 2026-11-14): the `310/160` design
        exercise Mike commissioned 2026-11-09 supersedes the options here
        (`docs/roadmap/310-pointing-up-the-child-to-parent-route/160-design-exercise-how-we-manage-work-on-the-board.md:2`).

      **Mike's ruling, verbatim, which is what makes this an item here rather
      than an edit there:**
      > *"changing the standard on the roadmap content is an atelier job, not
      > something for Faves or any of the child repo's to change or extend. I
      > support the idea of adding more status for the brackets on a job item
      > to make indexing them easier to understand the state of work (e.g. not
      > done, done, claimed, in-flight, declined, supersceeded etc etc) but
      > that is not something Faves or any child repo should try to fix. Faves
      > and any child repo can add problems and opportunities like these with
      > solution options for atelier to consider and remedy as it sees fit or
      > not at all."*

      🔑 **The 2026-07-23 "keep three" answer is not a refusal of the idea, and
      reading it as one is how this stalled.** It answered *should the BRACKET
      carry the disposition* — no, the bracket answers "is work owed?" and the
      disposition goes in prose. Mike's 2026-08-18 words are about **indexing**:
      being able to see, from the generated board, what state a body of work is
      in. Those are different questions and the second was never put.

      **The measured instance, from faves' board (55-venue static site, ~80
      items).** Three items sat as `[ ]` while carrying a finished ruling —
      *parked*, *ruled not to fix*, *superseded*. Two child sessions in one day
      read the index, saw an open checkbox, and treated settled questions as
      takeable work; one of them proposed a local `[-]` bracket, which is the
      overreach this route exists to prevent. **Root cause was not the
      vocabulary** — the child's copy of the legend had dropped the
      *"delivered, superseded, or declined"* clause, so `[x]` read as
      *delivered* and nobody reached for it. **But the vocabulary is why the
      dropped clause was costly**: a disposition that lives only in prose is
      invisible to the index, so the index cannot answer the question Mike is
      asking of it.

      🚩 **A second, independent symptom in the same place:** `board.py` renders
      every `[x]` as **`✅`**. A declined or superseded item therefore wears a
      green tick in the generated index, which reads as *delivered* to anyone
      scanning. **Generator and vocabulary are one question** — any answer below
      that adds meaning to `[x]` without touching the renderer leaves the index
      saying the same thing about all of them.

      **Options, in increasing cost. None is recommended; each is stated with
      what it breaks.**
      1. **Renderer only, vocabulary untouched.** `board.py` reads a leading
         disposition marker from the item's first line (`✅ SHIPPED`,
         `⏸️ PARKED`, `⛔ DECLINED`) and renders *that* glyph instead of `✅`.
         Keeps the tri-state ruling intact; costs a parse of prose, which is the
         fragile part, and gives no machine-checkable guarantee.
      2. **A disposition field, not a bracket.** `[x]` stays one state; the item
         carries a structured `disposition:` line the generator reads. Honours
         *"never a fourth bracket"* literally, is checkable, and adds a field
         every item must now get right.
      3. **More brackets, which is Mike's own phrasing** — *not done · done ·
         claimed · in-flight · declined · superseded*. Answers the indexing
         question most directly and reverses 2026-07-23; note *in-flight* is a
         genuinely new state (a claimed item that has started) which the current
         `[~]` conflates with *claimed*, and that conflation is itself causing
         drift (see `070`).
      4. **Two axes.** Bracket keeps *is work owed*; a second glyph column
         carries the disposition. Most expressive, most to learn, and the widest
         change to every board in the estate.

      ⚠️ **Whatever is chosen reaches ten children at their next pin bump** and
      every existing item is mis-marked until swept. `030` in this section is
      the precedent for costing that reach.

      📎 **The child's local state, so nothing is done twice:** faves has
      **withdrawn** its local extensions of the legend, quotes this repo's four
      states verbatim, and holds one dated, self-removing pending-upstream line
      naming this item. Its own items were re-marked to the *existing* standard
      (disposition in prose) — that is applying the rule, not changing it.
  - [ ] ⚖️ **Mike, 2026-11-09, in his own words** (asked by queue run 722ac2e2, which
        recommended one new status): *"I accept your recommendation but per several
        prior sessions in this or other repos where I mocked up additional statuses
        that I think the board will require. I think we need to expand further than
        just the recommended option for example where child items are a mix of done,
        in-progress, and not-started etc. There may even be a requirement for two
        tiers/classes e.g. a general class of something like "no more work to be done
        on this item and any children" with child classes of "done / work completed",
        "not required", "supersceeded", "duplicate", "a mixed status or an
        in-progress for when there are child pieces of work" etc Run a design exercise
        based on the lived experiences of our past sessions to refine how we manage
        work using the board"*. Design exercise: `310/160`.
  - [ ] 📝 Design exercise done 2026-11-09: `docs/decisions/2026-11-09-board-states-design.md`, a draft (`310/160`). Corrections it found: `310/080`'s claim that he never enumerated states is false, since a tool could not see mid-turn messages until 2026-09-18 (he listed them on 2026-07-22); and the "tri-state ruling" was his pick from offered options, an answer.

      ✅ **Closed 2026-12-14 (queue run 4817868d), superseded by `310/160`.** The design
      exercise he asked for above carries these options and the second symptom; his answer
      is owed there, once.
