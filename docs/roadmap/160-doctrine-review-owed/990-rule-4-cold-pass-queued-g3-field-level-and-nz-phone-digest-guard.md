- [x] **Rule-4 cold pass queued: G3 keeps image metadata (Exif, GPS,
      IPTC, XMP, PNG text) field by field, with a dated migration for
      type-level lines, and `nz-phone` skips digit runs inside hex digests
      (`020/450` parts 1 and 2, `320/470`).**
      `leakscan` is a blocking guard every child runs, and a too-wide skip or
      a misread tag is silent by construction. So the authoring session (a
      principal-opened Opus 5.5 queue run, session 4c65083c, 2026-11-03,
      which dispatched the Sonnet worker that wrote the code) queues this and
      does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/leakscan.py`, `tools/test_leakscan.py`,
      `tools/test_report.py`, `tools/README.md`, `CHANGELOG.md` (commits
      `7bc0f87` and `29021b9`, which close `320/470` and land `020/450`
      part 1, widened by `1297df4`, part 2; all on `main`, 2026-11-03).
      *Intent records:*
      [`../020-policy-as-code-programme-five-tracks-mik/450-g3-keeps-image-metadata-field-by-field-not-by-data-type.md`](../020-policy-as-code-programme-five-tracks-mik/450-g3-keeps-image-metadata-field-by-field-not-by-data-type.md),
      [`../320-child-filed-findings-via-pointing-up/470-leakscan-nz-phone-matches-digit-runs-inside-hex-digests.md`](../320-child-filed-findings-via-pointing-up/470-leakscan-nz-phone-matches-digit-runs-inside-hex-digests.md).
      📝 BRIEF WRITTEN 2026-11-09 by session d4a0fcf3 (Opus 5.5, headless,
      started by coordinating session 74f2b8cd; neither authored this delta):
      `docs/reviews/2026-11-09-0207-g3-field-level-nz-phone-digest-cold.md`,
      with its `.deferred.md` sibling. Pass size: large. Review NOT run: this
      pass waits for a criterion-passing cold Fable session and the
      principal's explicit permission for Fable work. Neither named session
      may run it.
      🗒️ Noted 2026-11-09: `29021b9`, cited above, is a pre-rebase hash that
      is not on `main`; the landed part 1 commit is `2ba261b`.
      🔒 CLAIMED 2026-11-15T19:55Z UTC for the cold pass, in Mike's weekly Fable drain
      (his `/fable-drain` order, 2026-11-16 06:53 NZDT; approval lapses at the
      reset, 2026-11-15 23:00 UTC). Orchestrator: a headless Opus 5.5 session
      started by drain session 21a271a5, a rule-4 off-tier orchestrator that
      holds the context partition, forms no finding and writes no severity.
      Reviewer: Fable 5.1, tier checked at selection, spawned by that
      orchestrator. Neither is a barred session (d4a0fcf3, 74f2b8cd, 4c65083c
      and what it started). The sibling is held out of the worktree until act 1
      is committed. The item's "waits for the principal's explicit permission
      for Fable work" is met by that drain order.
      ✅ PASS RAN 2026-11-15 UTC, Fable 5.1 reviewer under Mike's drain order;
      orchestrator as claimed above (off-tier, formed no finding). Verdict
      **PASS-WITH-FINDINGS**: 0 MAJOR · 1 MODERATE (GF1) · 3 minor (GF2–GF4) ·
      5 notes (GF5–GF9, GF9 formed at reconcile). No MAJOR stands. Act 1 was
      committed before the sibling was released; the sibling is folded into
      the brief below the verdict. Re-runs green (422 + 110 + selftest, whole
      suite 3134 OK).
      🎯 Owed to Mike (rule 3, doctrine by function; every finding is his,
      nothing applied):
      - **GF1 (MODERATE), time-sensitive:** from 2026-12-18 `leakscan` blocks
        every child's whole-set image-metadata line (`exif`, `iptc`, `xmp`,
        `png-text`), and the code, README and CHANGELOG say no setting can
        move that date. The date was the authoring run's choice and was never
        put to him (his 2026-11-08 ruling made only the earlier 2026-11-18
        grace firm). Options: (a) confirm 2026-12-18 as a fleet mandate;
        (b) keep it warn-only until he rules, as the guard's who/when warning
        already does. Reviewer's counsel: put it to him in plain words and
        label whose date it is on the constant, README and CHANGELOG once he
        has spoken (one line each).
      - Minor, bulk-approvable: GF2 (a bare `unknown` after a named field is
        read as the whole unknown set), GF3 (the older `x:xapmeta` XMP root
        reads as unknown; verify the spec first), GF4 (a stale docstring).
      - Notes, no fix asked: GF5 (pin the hex-run floor with a 15/16 test
        pair), GF6 (the empty-block remedy is never printed), GF7 (the
        nz-phone narrowing was the author's pick of three options; a one-line
        confirmation), GF8, GF9 (recorded residuals).
      Routing: fixes land in `tools/leakscan.py`, its tests and README once he
      rules; verdict and reconcile in
      `docs/reviews/2026-11-09-0207-g3-field-level-nz-phone-digest-cold.md`.
      💬 **Answered 2026-11-20 UTC** through the device at queue run 08cd3b95's
      close. GF1, asked with both cut-offs and their reach, his answer verbatim:
      *"Move both to blocking from today"*; applied the same hour as `115/480`.
      GF2–GF4, his pick verbatim: *"Fix all three (Recommended)"* (option text:
      *"A worker fixes them in a future run. The XMP one is checked against
      the format's spec first."*). So GF2–GF4 are approved and owed, unclaimed;
      GF3 verifies the XMP spec before it changes anything. Answers to asks,
      not rulings in his own words.
      🔧 **GF2 and GF4 applied, GF3 not made, 2026-12-14 UTC (queue run qr-4817, worker qr-4817-leakscan).**
      Not yet landed or closed; the orchestrator closes the item.
      - **GF2:** `parse_scope` now refuses a bare `unknown` after a `set:Field` as ambiguous, where the
        set also has an `unknown` field (exif, iptc, xmp, png-text, office-props, office-custom,
        pdf-info), and says the two spellings: `exif:unknown` for the field, or `unknown,exif:Model` to
        name the set first. Refused, not guessed: either reading would change what a manifest line keeps.
        Where the set has no such field (`gps`) the word has one reading and still parses as the set.
        README says so in one sentence. Test: `BinaryFieldLevel.test_a_bare_unknown_after_a_field_is_refused_as_ambiguous`
        (five sets; fails on the old code) with a control that the neighbouring good spellings parse as before.
      - **GF4:** the `inspect_media_fields` docstring names the sets it reads now. One test pins that it
        no longer says "so far".
      - **GF3, not made, because the specification does not say it.** Checked 2026-12-14: Adobe's XMP
        Specification Part 1 (April 2012, the copy shipped in Adobe's XMP-Toolkit-SDK repository,
        `docs/XMPSpecificationPart1.pdf`), section 7.3.3 *x:xmpmeta element*: "An optional x:xmpmeta
        element may be placed around the rdf:RDF element. The element's namespace URI shall be
        "adobe:ns:meta/"", and a processor "should tolerate an x:xmpmeta element in any input". The
        name `xapmeta` appears nowhere in Part 1; Part 3 (storage in files) names only `x:xmpmeta`. The
        ISO text (16684-1:2019) is paywalled; its public preview shows the same section number and
        title and does not mention `xapmeta`. So the reviewer's recollection that the specification asks
        readers to accept `x:xapmeta` is not borne out by the published text. What does exist: Adobe's
        reference toolkit (`XMPCore/source/XMPMeta-Parse.cpp`, `PickBestRoot`) also looks for an element
        named `x:xapmeta` beside `x:xmpmeta`, as a leniency in code, not a rule in the specification.
        Left as it is: such a packet reads as `xmp:unknown`, which fails closed. Open for the principal
        only if a child holds a real `x:xapmeta` file; the fix would then be one line and one test, and
        would rest on Adobe's code, not on the specification.
      - **Measured:** `leakscan --root . .` over this repo before and after: exit 0 and byte-identical
        output. `test_leakscan`: 493 tests OK (exit 0).
      ✅ **Closed 2026-12-14 (queue run 4817868d).** `GF1` was applied as `115/480`; `GF2` and
      `GF4` are fixed; `GF3` was approved on the condition that the format's specification
      supports it, and it does not, so it is not made. `GF5` to `GF9` asked for nothing.
      review: not warranted for `GF2` and `GF4` — one refuses a line it used to misread, and
      says so; the other is a docstring. The digest change beside them is `160/2150`.
