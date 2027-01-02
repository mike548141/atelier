- [ ] 🎯 **Rule-4 cold pass queued: two `PRINCIPLES.md` bullets — say what
      being interrupted looks like before a long operation starts (§1,
      `340/010`), and SHA-2 or stronger for every hash we emit (§5,
      `330/010`).** The authoring session (queue run 78ca9153, Opus 5.5,
      principal-opened, 2026-11-16 UTC, which dispatched the worker that wrote
      them) queues this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection; the
      pass waits for his explicit permission for Fable work.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/PRINCIPLES.md`: the commit that
      closes `340/010`, on `main`.
      Widened 2026-11-27 by folding `160/1580` here (board `460/040`, one open pass per
      subject; his pick *"Drop 8, merge 6 (Recommended)"*): `docs/method/PRINCIPLES.md`
      (new §11; §10's cross-reference) and `docs/method/README.md` (its index line): the
      commit that closes `160/150` (`de1049b3`), on `main`. Intent record for that part:
      [`150-elevate-the-first-principles-doctrine-to-ateli.md`](150-elevate-the-first-principles-doctrine-to-ateli.md).
      The folded item's own notes stay in `160/1580`. It carried the same approval as
      this one (*"API credit if parity"*, 2026-11-17), so the terms below hold unchanged.
      *What to test hardest:* both are the principal's commissions of
      2026-08-22 worded by an agent; the §1 threshold ("longer than a session,
      or data whose loss is not recoverable elsewhere") was "plausibly" in the
      item and is now stated as the rule; the §5 bullet's exemptions (upstream
      checksums, git ids, format-mandated CRCs) and its placement in
      `PRINCIPLES.md` rather than `CONVENTIONS.md` are the worker's choices.
      *Approval:* the principal, 2026-11-17 UTC, through the device at the
      authoring run's close, his pick verbatim: *"API credit if parity"*
      (option text: *"Run them on the API credit lane where a pass can match
      laptop quality; any that can't wait for the drain."*). So: on the API
      credit only, where the pass reaches laptop parity; a pass that cannot
      waits for his next weekly drain. The authoring run (78ca9153) neither
      briefs nor starts it.
      *Claimed 2026-12-13T00:19Z* for the cold pass, in the principal's drain of 2026-12-13 (his words,
      verbatim: *"If we have a working and safe path to use API and/or batch API, there are any
      reviews that are suitable without reducing the integrity or quality of reviews. You can do
      those reviews using Batch and API from now for at least 100 dollars of API credit"*), which
      is the approval this item waits for. Orchestrator: headless session
      760bd378-0825-4a99-885f-dbdad03daaca (Opus 5.5, a rule-4 off-tier orchestrator; it holds the
      context partition, forms no finding and writes no severity), started by drain session
      0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5), which wrote no brief and no delta. Reviewer:
      one Fable subagent, the newest version (exact model id in the verdict, as it reports it).
      Held sibling: already outside the tree, as the brief says; released after act 1 is committed.
      - [x] **Review:** brief [`2026-11-29-1925-principles-interruption-hashes-first-principles-cold.md`](../../reviews/2026-11-29-1925-principles-interruption-hashes-first-principles-cold.md) — PASS RAN.
        Folded 2026-12-13T00:33Z. Fable reviewer (exact model id in the verdict), orchestrated by
        headless session 760bd378, started by drain session 0c4e71bc; act 1 committed before the
        sibling opened.
        Covers the folded `160/1580` scope (§11) too.
      🎯 **Owed: the principal's rulings on `PH1`–`PH19`** (rule 3: self-authored doctrine, so
      every finding is his; nothing applied). **Verdict: PASS-WITH-FINDINGS, 0 MAJOR, 5 MODERATE,
      10 minor, 4 notes.** No MAJOR stands, so no re-check is owed. The MODERATEs first:
      `PH1` §1's threshold cannot be applied by a reader at the start of an operation; `PH4` §5's
      "what we verify against" exemption covers relying on a vendor's MD5 when a stronger digest
      is offered; `PH8` a scoped `Impossible` grade is a terminal, unwatched "no" on a state of the
      world; `PH9` the five grades fit few rejections in atelier's own decision records; `PH10` §11
      names one owed adoption gap of four, and none is on an open board item. Privacy, his to
      rule: `PH14` (the child §11 describes by class is named one hop away) and `PH19` (an older
      record holds a public figure's name not on the closed list). The rest (minors and notes,
      `PH17` formed at reconcile) are in the verdict's follow-up checklist. Routing: bring the
      findings to him as one grouped ask; fixes, once ruled, go to a build session that is not
      the author (78ca9153).
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): PH1 PH2 PH3 PH4 PH5
        PH6 (a and b) PH7 PH11 PH12 PH13 PH15 PH16 PH18 — text only, `PRINCIPLES.md`.
        §1: one line a reader can test at the start replaces three that disagreed, in
        the shape the verdict offers (PH1; the re-check should judge whether it still
        means what the examples meant); it is marked as the house's reading (PH2);
        pointers to where the agent-loop case lives (PH3). §5: a download is checked
        against the strongest digest its source offers (PH4); a cut digest, a bare
        hash and a password are named (PH5); the exemptions are one test with
        examples, protocols and our own earlier output included (PH6); where stated
        preferences live (PH7); the scanner question is answered with `330/010`'s
        measurement (PH16). §11: neither §10 nor §11 is a rung (PH12); a `Forbidden`
        row is registered, not watched (PH11), and is a prevention chosen on purpose
        (PH18); the teaching case is a paraphrase (PH15); the promise about the
        child's record is gone (PH13). No re-check owed: the pass returned no MAJOR
        (`320/1290`).
      - Choices found while building, not built: PH6 (d), the bullet's heading bars
        MD5 and SHA-1 outright while its body bars them "by default", and either way
        of matching them changes what is asked; PH6 (c), whether a non-cryptographic
        checksum may be picked for speed; PH7's second half, that an unstated
        preference is chosen and declared and not asked about.
      - Not landed: PH17, `tools/secretguard.py` letting a secret through to a bare
        `shasum`, which computes SHA-1. That is tool code, not wording.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): PH17 —
        `tools/secretguard.py` takes `shasum` as a digest only where `-a` names a SHA-2
        size; a secret file read into a bare `shasum` is refused, and the refusal names
        `sha256sum`. It stops nothing ordinary: replayed over one machine's own session
        history (777 distinct commands naming `shasum`, 36 that leaned on a bare one), no
        command is newly refused, and 34 everyday commands pass, as a test. The other
        findings on this hook (`160/1620`, `160/2090`) are not approved and not touched.
        No re-check owed: the pass returned no MAJOR (`320/1290`).
