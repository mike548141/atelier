- [x] **Sweep monolith-era board wording across the doctrine surface.** The
      load-bearing docs moved with the mechanism (RECORD, CONCURRENCY,
      CLAUDE, the board README); a residue of incidental references to
      editing `ROADMAP.md` directly or harvesting to `ROADMAP-DONE.md` may
      survive elsewhere (REVIEW.md's generic "ROADMAP ⏳" wording was checked
      and still reads true). One grep-led pass, fixing only what now
      mis-describes the mechanism — history and archive mentions stay
      verbatim.

      ✅ **Swept 2026-09-18, nothing to fix.** `git grep -i` for
      `ROADMAP-DONE` and `harvest` across `docs/method`, `docs/build`,
      `tools/README.md` and instrument docs: every hit is either history, the
      scanners' own subject, or monolith-board wording that is still
      **current for the children** — the split board is atelier's alone until
      `010/030`'s fleet rollout, so `REPO-STANDARD.md`'s spill rule and the
      template's ROADMAP header describe what a child actually runs.
      `RECORD.md` already states both modes. The one line worth a second look
      when `010/030` lands: `CONCURRENCY.md` § *Orchestrated queue runs*'s
      "the roadmap harvest" in the close litany, which becomes a no-op on a
      split board rather than a wrong instruction.

      **Addendum 2026-12-20 (`160/540` HM10): what this sweep could not see.**
      It was word-led (`ROADMAP-DONE`, `harvest`) and accepted a hit that
      read as history, a scanner's subject, or current for the children. Two
      residues the 2026-08-15 board-store pass had handed it were live
      contradictions on that basis: `skills/queue-run/SKILL.md`'s "roadmap
      harvest" and `CONCURRENCY.md`'s "the roadmap harvest", both fixed on
      2026-10-03 by `200/100` C3 (`b218f1e`). The template `ROADMAP.md`
      header was passed the same way, and its trigger disagrees with the
      gate (`160/540` HM4). So "nothing to fix" above means nothing the
      words found, not that the surfaces were right.
