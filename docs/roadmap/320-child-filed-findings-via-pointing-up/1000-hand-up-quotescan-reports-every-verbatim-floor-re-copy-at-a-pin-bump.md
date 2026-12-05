- [x] **Hand-up: `quotescan` reports every child's word-for-word floor re-copy at a pin bump as a change to the always-confirm floor, and from 2027-05-31 that blocks every pin bump** Reported 2026-11-29 by a public child's headless work run, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a public child, under `PROPAGATION.md` § *Pointing up*.
      Options are offered and none is recommended. Considering and fixing it
      are atelier's job.

      **The incident (evidence).** A child bumped its pin and re-copied the
      `floor` region word for word from `PROPAGATION.md` at the new pin. The
      only change was the canonical one sentence about how a hand-up branch is
      named. Both instruments said the copy was exact: `pins.py --floor
      --child .` exited 0 (*"identical"*), and the child's hand-run diff
      printed no drift. The commit's message plane then printed:

      > `🟡 quotescan: CLAUDE.md changes the always-confirm floor, and the
      > message quotes no one (advisory, never blocks).`

      The principal said nothing about the change, and nothing needed his
      words: no authority widened, and the copy now matches the house text
      exactly. The only way to satisfy the check is to quote someone who did
      not speak, or to add `quotescan:allow:`, which no pin-bump procedure
      mentions.

      **The class.** A guard that exists to catch *widening* reads *any*
      change inside a stamped floor copy as widening. That includes the one
      change the house requires of every child at every bump. Two
      consequences:
      1. **Until 2027-05-31** (`QUOTE_WARN_UNTIL` in `tools/quotescan.py`)
         every pin bump across the estate prints an advisory that is
         noise. A check that always fires on routine work is one nobody
         reads, so a real unquoted floor edit at a bump would hide behind it.
      2. **From 2027-05-31** every child's pin-bump commit is blocked at the
         `commit-msg` hook unless it carries a quotation or an allow marker.
         That is the moment a session is most tempted to invent a quotation
         to get through.

      **Options (offered, not ranked).**
      - (a) `quotescan` compares a changed stamped copy with the canonical
        region at the copy's own pin, the comparison `pins.py --floor`
        already makes, and passes a copy that is exact at its pin. Cost: it
        needs the atelier checkout from the child, which `pins.py` already
        resolves. Risk: a copy exact at a pin the child should not have
        moved to still passes. That is the pin's own question, not this
        guard's.
      - (b) The pin-bump procedure (`PROPAGATION.md`, and any fleet sweep
        brief) tells the bumping session to add `quotescan:allow: verbatim
        floor re-copy at pin <sha>`. Cost: a doc line. Risk: the marker is a
        blanket pass on that commit, so a real edit riding in the same commit
        goes through. A bump commit that touches only the stamp narrows that.
      - (c) Record only, and accept the advisory as noise until the block
        date, deciding then.

      **Checked:** `git grep quotescan` over `skills/`, `instruments/` and
      `docs/method/PROPAGATION.md` at `81437eb` finds no mention of the
      marker or of pin bumps. **Not checked:** whether any other child has
      hit it (only one bump was observed), and whether `--selftest` covers a
      verbatim re-copy. Nothing beyond the one incident is evidenced.

      ✅ **Done 2026-12-05 by queue run 3649656e (Opus 5.5 worker and
      orchestrator), option (a).** `tools/quotescan.py` no longer reports a
      changed stamped floor copy in a `CLAUDE.md` when the copy is word for
      word the floor at the pin its file names (`pins.check_copy` against
      `pins.floor_region_at`, the comparison `pins.py --floor` makes), its
      heading names that pin, the file stamps the floor once, and every
      placeholder fill but the pin is unchanged. Anything that cannot be
      shown reports as before. `PROPAGATION.md`'s own region is never
      narrowed. The two "not checked" points: `--selftest` did not cover a
      re-copy and now does; CI's atelier checkout is full-history, so the
      pin comparison runs there too. Option (a) was the orchestrator's pick
      among the three offered: (b) was a blanket pass on the whole commit,
      and (c) left the block date to arrive unanswered. Cold pass: `160/2040`.
      Commitment: whether a child's edit to its always-confirm floor copy
      is flagged at the commit hook and in CI, and blocked from 2027-05-31.
      Worst failure: a real unquoted edit to a child's floor passes as an
      exact re-copy, through a gap in the copy comparison's normalisation
      or a placeholder value that hides an edit.
      Why the floor misses it: a wrong pass prints nothing, which reads as
      success; the tests cover the edit shapes the author imagined; atelier's
      own CI never runs it, since atelier's `CLAUDE.md` carries no stamp.
