- [ ] **Rule-4 cold pass queued: the floor's drift check finds atelier by
      the hooks' tools setting, never `../` (`320/180`), and a reading cost,
      never a length, owes the session index a rotation (`115/330`).** The
      authoring session (queue run 78ca9153, Opus 5.5, principal-opened,
      2026-11-16 UTC, which dispatched the worker that wrote it) queues this and
      does not take it.
      🔒 CLAIMED 2026-11-29T21:36Z by headless orchestrator session 6a429d9d (Opus 5.5, a rule-4 off-tier
      orchestrator: it holds the context partition, forms no finding and writes no
      severity), started by drain session 90038f6a under the principal's weekly drain order of
      2026-11-30 NZDT: approved by the principal for this drain (the words are in the drain's
      private record). That order is the approval of Fable this item waits for. Reviewer: a
      fresh Fable session, tier checked at selection; not started or instructed by any barred
      session (78ca9153, 08cd3b95 and everything either started; 4ce066ba; 8a554ca5 and its
      workers). Sibling held out of the tree until act 1 is committed.
      ⏸️ RESUME POINT 2026-11-29T22:05Z (written on a usage-limit warning): act 1 landed (`a3a76105`,
      unrevised); the held sibling is released to the Fable reviewer and act 2 is running. Owed
      if cut off: act 2's reconcile, then the fold (sibling text, review log, item flip). The
      claim, worktree, held copy and review log stay where they are; a resume or fold after the
      reset runs only on the principal's word.
      Resumed after the reset on the principal's word (finish this pass only); closed below.
      *Tier:* Fable, the principal-named review tier, checked at selection; the
      pass waits for his explicit permission for Fable work.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4; the floor
      region is copied verbatim into every child.
      *Delta, scoped to paths:* `docs/method/PROPAGATION.md` (point 4 and the
      floor's *Source & drift* bullet), `docs/build/templates/CLAUDE.md`,
      `skills/create-repo/SKILL.md`, `tools/README.md`, `tools/test_estate.py`,
      `CHANGELOG.md`, and `docs/method/RECORD.md` § *The session log*: the
      commit that closes `320/180`, on `main`.
      Widened 2026-11-27 by folding `160/1650` here (board `460/040`, one open pass per
      subject; his pick *"Drop 8, merge 6 (Recommended)"*): `docs/method/PROPAGATION.md`
      (§ *Enforcement propagates too*, three new paragraphs) and `docs/method/EVIDENCE.md`
      (§17): the commit that closes `115/440`, `320/040` and `115/410` (`e1534c27`), on
      `main`. Intent records for that part:
      [`../115-guardrail-architecture-mike-commissioned/440-parent-only-checks-versus-the-parent-child-parity-rule.md`](../115-guardrail-architecture-mike-commissioned/440-parent-only-checks-versus-the-parent-child-parity-rule.md),
      [`../320-child-filed-findings-via-pointing-up/040-by-call-resolves-to-a-working-tree-so-fresh-means-whatever-is-on-disk.md`](../320-child-filed-findings-via-pointing-up/040-by-call-resolves-to-a-working-tree-so-fresh-means-whatever-is-on-disk.md),
      [`../115-guardrail-architecture-mike-commissioned/410-evidence-17-says-nothing-inspects-shell-commands-modelguard-does.md`](../115-guardrail-architecture-mike-commissioned/410-evidence-17-says-nothing-inspects-shell-commands-modelguard-does.md).
      The folded item's own notes stay in `160/1650`. It carried no approval of its own,
      so the *Approval* below binds the whole pass unchanged.
      *What to test hardest:* the command now depends on `hooks.atelierTools`
      (or `$ATELIER_TOOLS`) being set, measured absolute in all 22 children on
      2026-11-16; with it unset git fails loud on `/`, which must never read as
      current; whether `ATELIER_ESTATE_ROOT`, rejected here as unset
      everywhere, was the better key; the rotation trigger is the house's
      reading, not a ruling, and must not smuggle back a size limit.
      *Approval:* the principal, 2026-11-17 UTC, through the device at the
      authoring run's close, his pick verbatim: *"API credit if parity"*
      (option text: *"Run them on the API credit lane where a pass can match
      laptop quality; any that can't wait for the drain."*). So: on the API
      credit only, where the pass reaches laptop parity; a pass that cannot
      waits for his next weekly drain. The authoring run (78ca9153) neither
      briefs nor starts it.
      - [ ] 🎯 **Review:** brief [`2026-11-29-1925-floor-drift-by-setting-and-record-rotation-cold.md`](../../reviews/2026-11-29-1925-floor-drift-by-setting-and-record-rotation-cold.md) — PASS RAN, 2026-11-29 UTC.
        **Verdict:** PASS-WITH-FINDINGS — 0 MAJOR, 3 MODERATE, 9 minor, 2 notes (FS1–FS14;
        FS14 formed at reconcile). No standing MAJOR. Act 1 landed unrevised (`a3a76105`); act 2
        reconcile, the folded sibling and the reviewer's log are in the same file. Reviewer: a
        fresh Fable session (it states `claude-fable-5-2`), spawned by headless orchestrator
        6a429d9d, started by drain session 90038f6a.
        🎯 **Owed to the principal (rule 3: doctrine by function, so every finding is his to
        rule; nothing applied):** MODERATE first. FS1: the tools setting promises only a
        directory holding `floor.py`, and `/atelier:repo hook` can write a plugin copy that is in
        no git repo, so the drift check exits 128 there. FS2: point 4 says "absolute", but the
        template's rewire line writes the value sibling-relative, and a relative value fails from
        a worktree. FS3: "stays at the last landed state" was measured untrue (the called checkout
        was 66 commits behind its own `origin/main`). Then minor FS4–FS11 and FS14, and notes FS12
        and FS13, each with a one-line ask in the verdict's *Follow-up checklist*.
        *Recommendation (orchestrator, form only):* rule FS1–FS3 together, since they all concern
        what the setting promises, then send the minors as one doctrine-and-test fix.
        *Also for his eye, outside the findings:* 17 of 25 children still run the old drift
        command. One probe was NOT RUN: the sibling's question 3, with `GIT_DIR` exported, which
        the harness refused three times. It is owed as a probe and has no finding.
        *Routing:* once he decides, fixes land in atelier (`PROPAGATION.md` point 4 and the floor bullet, the
        template, `skills/repo/create.md` and `hook.md`, `tools/test_estate.py`, `EVIDENCE.md`
        §17, `CHANGELOG.md`), and the floor is re-copied to the children by a later sweep.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain. Covers the folded `160/1650`
        part too.
        - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): FS1 FS2 FS3 FS7 FS8
          FS9 FS10 FS11 FS14, in the doctrine text; FS6 in part. `PROPAGATION.md`
          point 4 says what value the drift check needs, that a relative value, the
          plugin copy and an unwired clone all give no result (FS1 FS2 FS7), and that
          the fetch trusts the setting (FS11); the block's spec says `../atelier` is
          for reading, not for the check (FS6). The called gate holds the last state
          pulled, which can be old, with the measurement (FS3), and points here for
          its open residual (FS9). The parent-only paragraph claims no more than the
          workflows do (FS8). The missing changelog entry goes in at the landing
          (FS10). §17's open question is listed on `020/460` (FS14). No re-check owed: the
          pass returned no MAJOR (`320/1290`).
        - Held for the pin-bump batch, as text every child copies: FS2's rewire line
          in the CONTRIBUTING template, FS6 and FS7 in the floor bullet, FS11 in the
          trust note of `tools/pre-commit.sample`.
        - Not landed, tool or skill work: FS4 and FS5 (`tools/test_estate.py`), FS1 in
          `tools/README.md` and `skills/repo/hook.md`, FS6's stale reason in
          `skills/repo/create.md`.
        - Left as they are: FS12 and FS13, notes with no counsel. FS13's census rows
          are dated records.
        - 🔎 FS9 is its own item, `030/150`: nothing measures how far
          the checkout a hook calls sits behind its `origin/main`, and resolving the
          scanners from a ref instead of a path is undecided.
        - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): the four halves left above.
          FS4: two tests in `tools/test_estate.py`, one for a fetch that fails (no stale log,
          non-zero exit), one for a parent parked on a branch behind `origin/main`; each of
          the reviewer's first three changes to the command now fails one. FS5: the tests
          drop an exported `ATELIER_TOOLS`. FS1: `tools/README.md` says the setting may name
          the plugin's copy, where the drift check gives no result; `skills/repo/hook.md`
          keeps a value that already serves that check in a repo that pins a commit, which is
          the second of the verdict's two counsels. FS6: `skills/repo/create.md` no longer
          gives the drift check as the reason for a sibling-relative path. No re-check owed:
          the pass returned no MAJOR (`320/1290`).
        - Left: FS4's three other changes (the environment carrier, the `/..`, the quotes)
          have no test; the verdict asks for the two above.
      - Noted 2026-12-27 UTC, queue run 79165f65: no decision of the principal's is left here,
        so the 🎯 is off the state line (the board's legend keeps it for a ruling that is owed).
        Owed: no re-check, since the pass returned no MAJOR (`320/1290`);
        the copied text waits for the shared-text
        batch.
