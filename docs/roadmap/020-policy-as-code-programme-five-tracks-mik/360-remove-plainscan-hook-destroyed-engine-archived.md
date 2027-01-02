- [x] 🎯→✅ **Remove
      plainscan: the reply hook destroyed, the engine archived** — Mike's
      mid-session ask and ruling, 2026-09-18.
      Mike, verbatim: *"What is the impact of completly removing plainscan? I
      had so much trouble with it prior I ordered it be "unwired""* and *"I
      think as a guard its possibly more dangerous than it is beneficial"*.
      Impact measured before the ask: the reply hook was already unwired
      (machine settings carry no reference to it) with a Fable DESTROY verdict
      awaiting his ruling (`290/070`); the floor scanner is warn-only in every
      repo, no child promotes it, and it prints ~6,050 findings on every
      commit — noise that buries a genuinely new red.
      **Ruled via the question device**, in his own words over the offered
      options: *"Remove the hook and archive the engine in case we ever want
      the code again"*.
      Delivery: delete `tools/hooks/plain-reply.py`; take `plainscan` off the
      floor registry; remove the engine and its tests from the live tree,
      archived under the git tag `archive/plainscan-2026-09-18` (the last
      commit carrying both), named in `tools/README.md` so it can be found;
      rewrite the `COMMUNICATION.md` passage that says `plainscan` checks the
      committed prose plane. Settles `290/070` (destroy) and `020/310`.

      ✅ **DELIVERED 2026-09-18** (`1568228`, merged from
      `plainscan-removal-0918`): hook, engine and tests deleted; registry
      entry, mixed-root list and a stale `pathscan` comment removed;
      `tools/README.md` names the archive tag. Tag
      `archive/plainscan-2026-09-18` → `3a6ae81`, pushed. Four links in two
      review records now point at deleted files and carry scoped
      `linkscan:allow:missing-file` markers naming this ruling — annotation,
      not a rewrite of the records. `COMMUNICATION.md`'s passage now says the
      scanner was removed and why (*checkable is not worth a guard*). Review
      rides `160/310`, widened in the same commit. Settles `290/070` and
      `020/310`; `120/010` is moot (its flaky tests were the hook's own).

      🧹 **2027-01-02: what was left of it is out of everything a session reads.** The tool had gone and
      about 65 lines arguing for it and telling its history had stayed in `COMMUNICATION.md`. His words,
      verbatim: *"remove or clean this up as I've told you to in past sessions when I ordered plainscan
      removed because it made the issues it was there to stop so much worse than they were. I expect this
      is doing the same thing"*. Out of `COMMUNICATION.md`, `MECHANISMS.md`, `RECORD.md` and
      `tools/README.md`; two short rules stay in its place. Reviews, sessions, the census and the
      changelog keep their text as records. The text removed from `COMMUNICATION.md`, word for word, the
      wrong figures in its *Why the correction was owed* paragraph included (`020/300` has the right ones):

      > - **Some of it is enforceable, and the split is not where it looks.** This
      >   doc said until 2026-08-09 that write-time discipline was the *only* control.
      >   That was true of the calibration **document** and was read as true of the
      >   **prose it governs**, which was the error. The document is still beyond
      >   reach: it lives in the person-level layer, where the house's own reviews are
      >   barred by design. The prose is not. Anything a machine can decide without
      >   judgement — a reference code used before anything says what it points at, an
      >   acronym never expanded, a sentence past a stated length, a bracketed aside
      >   buried mid-sentence — is checkable. `plainscan` checked it on the committed
      >   prose plane through the floor registry from 2026-08-09 until **2026-09-18,
      >   when Mike ruled it removed**: warn-only in every repo, it printed ~6,050
      >   findings on every commit that nobody acted on, burying any genuinely new
      >   red. *Checkable* is not the same as *worth a guard*: a check nobody reads
      >   protects nothing, and it teaches sessions to skim the output real guards
      >   share. The engine is archived at git tag `archive/plainscan-2026-09-18`.
      >
      >   🛑 **The reply plane is UNWIRED (Mike, 2026-08-15), and how it failed is the
      >   more useful half.** A second plane ran from 2026-08-09: a `Stop` hook that
      >   blocked the agent's own reply and demanded a rewrite. This clause said the
      >   rewrite happened before the principal read the reply. It never did. A `Stop`
      >   hook fires *after* Claude Code has streamed the reply to the terminal, so a
      >   block cannot retract anything — it appends a second full copy of a long
      >   verdict below the first. Twelve hours of live sessions: 29 turns blocked, 6 of
      >   them twice, ~123,500 characters reprinted. **A rule that is machine-decidable
      >   can still have no machine-deliverable remedy**, and that is the lesson to
      >   carry: before enforcing a rule, establish that the enforcement point can
      >   actually deliver the fix, not merely detect the fault. Detection was sound
      >   throughout; the remedy was the part nobody checked. Mike ruled it
      >   destroyed, 2026-09-18 (board `020/360`).
      >
      >   **The second rule this earned lives elsewhere, and that is deliberate.** The
      >   same failure earned *an approval is not the whole ruling* — the principal
      >   approved the guard **with reservations**, the record kept the approval and
      >   none of the reservations, and the objections that would have predicted this
      >   failure were never tested against the build. That rule governs how approvals
      >   are recorded everywhere, not how prose is written here, so it sits in
      >   `RECORD.md` § *An approval is not the whole ruling* with its class in
      >   `GUARDS.md` § *A rule with no home is not a rule* (the principal's ruling,
      >   2026-08-17). This clause keeps the **instance**, because the instance is the
      >   evidence; it is not the rule's home. That the rule spent two days stated only
      >   in a commit message is itself the grounding for the `GUARDS.md` entry.
      >
      >   **Each plane was scoped to its reader (ruled 2026-08-10), until the removal
      >   above.** The reply plane covered everything, because every reply is written
      >   to the principal; that scoping would carry to any collector built in its
      >   place. The repo plane covered only the prose the principal reads — doctrine,
      >   ruling asks, review briefs, the live roadmap. Session records
      >   (`SESSIONS.md`, `docs/sessions/`, `ROADMAP-DONE.md`) were excluded by ruling:
      >   they are append-only history written for the next session's agent, and
      >   rewriting them would be dishonest — so a warning there had no possible fix
      >   and was pure noise. Measured at the ruling: records carried 3,377 of
      >   atelier's 7,817 advisory findings. The principal's opening position was to
      >   remove the repo plane altogether on this audience argument, and the scoping
      >   was the accepted counter — keep the floor where the human reads, drop it
      >   where none does — until 2026-09-18, when his opening position is what
      >   happened.
      >
      >   **Why the correction was owed rather than optional.** The unenforced half was
      >   measured on 2026-08-09 across 6,704 replies in 1,094 transcripts. The rules
      >   above were broken in 37% to 67% of replies depending on the rule, and the
      >   rate did **not** fall after they were written down — reference-code density
      >   rose over the month while the rule against it sat in this file. That is the
      >   same shape `floor.py` opens with: a policy nobody could reach was assumed to
      >   be working because it was written. Writing a rule is not a control, and a doc
      >   that claims write-time discipline is the only available one should first
      >   check whether the rule is machine-decidable.
      >
      >   **What stays judgement, honestly.** Ordering, dosage of tone, whether an icon
      >   is apt or noise, whether a survey should have been a recommendation — none of
      >   that is checkable, and no scanner should pretend otherwise. At HEAD no gate
      >   covers even the mechanical floor of readability (the prose plane was removed
      >   on 2026-09-18, above), so the calibration carries the whole load. A reply can
      >   follow every rule here and still land badly; the maintained instance above
      >   is what catches that.
