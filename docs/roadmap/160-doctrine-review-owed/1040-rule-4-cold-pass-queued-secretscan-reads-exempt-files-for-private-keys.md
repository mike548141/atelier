- [ ] 🎯 **Rule-4 cold pass queued: `secretscan` still reads a file its
      `.secretscanignore` exempts, for real private-key material, as an
      advisory (`115/380`).** It changes what the publish-safety guard reads
      inside its own exemptions, in every child at `floor.yml@main`. The
      authoring session (a principal-opened Opus 5.5 queue run, session
      722ac2e2, 2026-11-06, which found the gap at its landing of `320/790`
      and dispatched the Sonnet worker that wrote the code) queues this and
      does not take it. **Approved by the principal, 2026-11-06,** through
      the device at the authoring run's close: asked whether the fresh
      session he opens for `160/1030` should review this too, he picked
      **"Yes, both in that session"** (the recommended option). That
      session takes both, on the same terms as `160/1030`: API credit where
      it reaches parity, else Fable locally. Barred sessions: 722ac2e2 and
      anything it started.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/secretscan.py`,
      `tools/test_secretscan.py`, `tools/README.md`, `CHANGELOG.md`,
      `.secretscanignore` (the commit that closes `115/380`, on `main`,
      2026-11-06).
      *Questions worth the pass's time:* the fragment-joining state machine
      in `exempt_key_hits` (what real shapes it misses, and whether any input
      makes it slow); whether the private-key outline test can match a
      non-key; the staged path reading added lines only.
      *Intent record:*
      [`../115-guardrail-architecture-mike-commissioned/380-the-scanners-exempt-test-files-hold-a-promise-nothing-checks.md`](../115-guardrail-architecture-mike-commissioned/380-the-scanners-exempt-test-files-hold-a-promise-nothing-checks.md).
      ⏳ **BRIEF WRITTEN 2026-11-06** by session `782f8a66` (Opus 5.5, off-tier,
      forms no finding; started by drain session `850e2a78`, which authored
      neither delta): `docs/reviews/2026-11-06-2027-secretscan-exempt-private-keys-cold.md`,
      with its `.deferred.md` sibling (11 seeded questions, one results set, two
      held facts); review NOT run. Fable 5.1 on the laptop, checked at
      selection; `850e2a78` orchestrates, holds the sibling and forms no
      finding. Barred from reviewing: `722ac2e2` and its workers, `782f8a66`,
      `850e2a78`.
      `[~]` **CLAIMED 2026-11-06-2115** (wt: atelier-160-1040-2115; cold pass: a
      fresh Fable 5.1 reviewer, not the one that ran `160/1030`, tier
      checked at selection, run locally through Claude Code, not the API
      harness, which stays stopped until its own review's findings are
      ruled; orchestrator: drain session `850e2a78`, Opus 5.5, a rule-4
      off-tier orchestrator that holds the context partition, forms no
      finding and writes no severity; it authored neither delta nor the
      brief, and was not started or instructed by `722ac2e2`). Runs under
      the principal's 2026-11-06 approval quoted above.
      ❌ **PASS RAN 2026-11-06** (a fresh Fable 5.1 reviewer on the laptop,
      under the off-tier orchestrator drain session `850e2a78`, which formed
      no finding; act 1 at `7c6b781`, act 2 and the folded sibling in
      `docs/reviews/2026-11-06-2027-secretscan-exempt-private-keys-cold.md`).
      **FAIL — 2 MAJOR · 4 MODERATE · 6 minor · 4 notes** (XK1–XK16;
      XK13–XK16 formed at reconcile). **Standing MAJORs:** **XK1** the
      escape strip removes `+`, a base64 character, so a one-line
      `\n`-escaped PEM (a JSON-encoded key) is missed for every DER-form key;
      **XK2** the one-line regex is quadratic in BEGIN markers and the
      trailer pattern is slow on padded lines, though the comment says
      bounded. MODERATE: **XK3** a bare OPENSSH body is never read, unstated;
      **XK4** a decoded private key sits in the advisory tier by a
      tool-altitude decision; **XK5** open item `115/050` is untouched;
      **XK12** six hits in one child's exempt file (known dead keys held as
      recorded debt, per the author's account).
      🎯 **The principal's (rule 3, a guard is doctrine by function):** every
      finding, nothing applied. XK1 and XK2 first (the fix). Then XK4, XK9
      and XK12 as one decision: advisory with a queued flip to blocking, or
      blocking now, given that recorded debt sits in an exempt file and the
      rule has no escape hatch. Then XK5 (amend or close `115/050`) and XK6
      (read traditional encrypted blocks, or record their exclusion).
      Recommended routing: XK1–XK3, XK6–XK8, XK10, XK11 and XK13–XK16 to one
      fix item on `secretscan` with a re-pass on the fix; XK4, XK9 and XK12
      to a ruling item; XK5 to `115/050`.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): XK1 — the
        one-line body strip no longer removes `+` (a base64 character); the
        `"..." + "..."` operator goes as a quote-to-quote unit, so the
        `\n`-escaped form `json.dumps` writes is read for every key form.
        XK2 — the one-line search finds each label's END once with
        `str.find` (linear, was quadratic in BEGIN markers), and the two
        trailer patterns end in one `\s*` and an optional group (linear on a
        padded line). Tests: JSON and `repr` shapes for five forms, `+`
        joins on one line, and a time budget on the three hostile shapes.
        Probed 24 child repos read-only, before and after: 24 give the same
        exit code and the same advisory count. XK3 and the choices (XK4 XK5
        XK6 XK9 XK12) untouched. Re-check owed, in a drain he orders.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): XK3 — a
        bare base64 run that decodes to `openssh-key-v1\0` is a hit (form
        `OPENSSH`), with a test per shape (one string, fragments, dict value,
        76-column raw). Probed 24 child repos read-only, before and after:
        24 give the same exit code and the same advisory count. XK7 —
        `--help` and the README's `--disable` list name
        `exempt-private-key`; the known-gaps list has one home (the README)
        and the code comment points there. XK8 — tests for M4, M5, M12 and
        M8, each shown to fail on its mutant; M7 is now an equivalent mutant
        (XK2 made the patterns linear), and the cost test gains two lines past
        `EXEMPT_LINE_MAX`. XK10 — the `kind` comment names `exempt`; the
        README says the 2026-11-06 keys were written, caught before `main`.
        XK11, XK15 — the two first-character variants and exempt binary files
        named in the gap list. XK13 — a dated note on `115/380` that its
        child count has no recorded method. XK14 — the human output gains a
        `secretscan advisory by rule:` line beside the count. XK16 — the
        CHANGELOG heading's date is the UTC one. Re-check owed, in a drain he
        orders.
      - Not built 2026-12-20: XK14's board half (the floor board carrying the
        per-rule breakdown is a new board field, beyond what the text says).
        XK4, XK5, XK6, XK9, XK12 stay choices.
      - Correction, 2026-12-27 UTC, queue run 79165f65: `XK5` is done. `115/050`, which it calls
        untouched, is closed. The rest, `XK4` `XK6` `XK9` `XK12`, is question 19 of `420/080`.
      - **Re-check briefed 2027-01-02 UTC, NOT run:** it joins `160/2290`, one pass and one verdict
        ([`2027-01-02-0930-secretscan-impact-axis-cap-and-exempt-key-fixes-cold.md`](../../reviews/2027-01-02-0930-secretscan-impact-axis-cap-and-exempt-key-fixes-cold.md),
        § *The fixes to confirm*). It covers `XK1` and `XK2`, and every other repair listed above
        with them. Waiting on the principal's approval of the review tier. `XK4`, `XK6`, `XK9` and
        `XK12` stay open as his choices.
