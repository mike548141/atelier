- [ ] **Hand-up: the floor block tells a private repo not to name itself in a commit *subject*; the rule it summarises covers the whole commit message.** Filed 2026-12-27 UTC, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      Reported by a private child's session over the cross-session channel on
      2026-12-27 UTC, and filed here for it by queue run 79165f65.

      **What is wrong.** The floor's *Doctrine problems point up* bullet says a
      private repo never names itself or its contents "on the branch, PR title,
      commit subject, PR body or item". `PROPAGATION.md` § *The route*, rule 2,
      says commit messages, "subject and body alike". A session that has read
      only its floor block could name a repo in a commit body, and a push cannot
      be recalled. No leak was seen; the reporter read both texts at `2600287f`.

      **The same gap is already half recorded.** `160/1050` HU1 is the approved
      repair, and its floor half is held for the next batch of shared text, since
      every child copies that block. This item lands with that batch and closes
      with it.
