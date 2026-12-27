- [ ] 🔎 **A floor `disabled` entry carries a reason but no end date, so it
      cannot meet the rule that a check may be lowered only declared, reasoned
      and expiring (`020/170`).** Found by queue run 722ac2e2 on 2026-11-09 when
      it applied that rule. **Shape:** a build in `tools/floor.py` and the fleet
      view, warn-first so no child goes red. Also open: whether narrowing a
      check with `scope` or `flags` counts as lowering it (ruled a permanent
      fact on 2026-07-28; his to revisit).
      - **2026-11-10, warn-first build landed:** a floor `disabled` entry
        takes the legacy string or `{"why", "review-by"}`, the shape `advisory`
        uses. A missing or passed `review-by` warns on the floor line and the
        `floorfleet` board (🟡 undated, 🔴 passed with its age) and never
        changes an exit status; the 2026-12-09 bar on `disabled` board-design
        checks is untouched and still bites whatever date is declared. Read-only
        probe over the sibling repos' floor configs: no outcome changed. `scope`
        and `flags` narrowing is left as it was (the principal's to revisit).
        `tools/README.md` and `GUARDS.md` updated where they describe `disabled`.
      - [ ] **Open: turning this from a warning into a block: date and fleet
        probe owed.** Kept open on purpose: the rule (`020/170`; 💬 his answer
        to an ask, not a ruling in his own words) says a lowering must expire, and a warning does not enforce that.
        **Fleet probe 2026-11-29** (headless Opus work run a8aa51a3,
        `atelier-50`; read-only): of the 25 `.atelier-floor.json` files under
        the estate root, one child's lists anything under `disabled`. It has one
        entry, a `licenscan` disable in the legacy string form, fully reasoned
        (the scanner cannot read that repo's proprietary licence) and
        **undated**. So a block today would red exactly that child, and it
        clears by adding a `review-by` (or by `licenscan` growing the
        proprietary mode its reason waits on). Not filed on the child's
        board: it had several live sessions at the time, and the fix is its
        own. 🎯 **Owed to the principal:** the date the warning becomes a
        block. Once it is set, the child needs a `review-by` before that date.
