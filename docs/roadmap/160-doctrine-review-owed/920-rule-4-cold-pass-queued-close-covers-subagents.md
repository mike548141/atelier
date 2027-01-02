- [ ] 🎯 **Rule-4 cold pass queued: the close declaration covers subagents
      (`020/420`).** Doctrine text and a check whose green is read as "safe to
      close the tab", so the authoring session (a Mike-opened Opus 5.5 queue
      run, 2026-10-18, wt atelier-qr-020-420, which dispatched the Sonnet
      worker that wrote the code) queues this and does not take it.
      (claimed 2026-10-25-2151, wt: atelier-cold-160-920; cold pass: a Fable 5.1
      reviewer under an Opus 5.5 orchestrator, session 52e11d15, which holds
      the context partition, forms no finding and writes no severity)
      ✅ **PASS RAN 2026-10-25 (UTC)**, acts 1 and 2, by a Fable 5.1 reviewer
      under that orchestrator, which held the deferred sibling out of the tree
      until act 1 was saved, then folded it below the verdict.
      [`reviews/2026-10-18-0506-close-covers-subagents-cold.md`](../../reviews/2026-10-18-0506-close-covers-subagents-cold.md).
      **PASS-WITH-FINDINGS — 0 MAJOR / 6 MODERATE / 9 minor / 4 notes
      (CV1–CV19).** No input showed subagents finished while one was live.
      CV19 is charged MODERATE because its root (the truncated `--since`
      walk) is already open at MAJOR under `160/870`; the verdict says it is
      a MAJOR, and the line a FAIL, if the principal rules this delta owns it.
      🎯 **Mike to rule (rule 3, doctrine and the tool encoding it):** all
      nineteen, CV19's ownership first. Nothing applied.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine and code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/method/RECORD.md` (the agents bullet
      under *The all-clear carries its evidence*) and `docs/method/CONCURRENCY.md`
      (the close-out measurement), commit `089fcdc`; `instruments/ccclose`,
      `instruments/ccclose.test.js`, `instruments/ccclose.design.md`,
      `instruments/man/ccclose.1` and `instruments/README.md`, commit
      `a738f85`; both on `main`, 2026-10-18; and, widened by the same session
      (AW6), `ccclose --identifiers` in the same four instrument files,
      commits `4142efb` and `8b30ee6` (`210/280`); and commit `bdb1aba`
      (`210/300`, the plain run ends with the block).
      *Intent record:*
      [`../020-policy-as-code-programme-five-tracks-mik/420-the-close-declaration-does-not-cover-subagents.md`](../020-policy-as-code-programme-five-tracks-mik/420-the-close-declaration-does-not-cover-subagents.md).
      **Brief WRITTEN 2026-10-18, review NOT run** —
      `docs/reviews/2026-10-18-0506-close-covers-subagents-cold.md` with a
      `.deferred.md` sibling. Written by an Opus brief-writer that authored
      none of the delta (dispatched by the Mike-opened Opus 5.5 queue run, wt
      atelier-qr-briefs-1018); its exposure is disclosed in the brief. The
      pass stays queued for a criterion-passing cold Fable session.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): CV19 — the same fault
        as `160/870` CL1, repaired once there: ccclose walks the history with
        `--since-as-filter`, so a back-dated commit no longer hides window commits.
        No re-check owed: the pass returned no MAJOR (`320/1290`).
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): CV3 — the same fault as
        `160/870` CL22, repaired once there: a gh that does not answer in 20 s is written as
        that, never as "not installed", in the checks and the identifiers block. No re-check
        owed: the pass returned no MAJOR (`320/1290`).
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): CV1 CV4 CV6 CV9 CV10 CV11
        CV12 CV14 CV15 CV16 — check 12 says when the meta's `finished` flag disagrees with
        the transcript (CV1) and calls a meta with no `requestShape` shape-unknown rather
        than background (CV11); reads a nested foreground agent's launch result from the
        other agents' files (CV6); reads a `completed` notice with nothing after it as
        reported, by notification, over a trailing partial (CV16); the agents field tells
        "no agents directory" from "none launched" (CV12); the `~/` rewrite matches a home
        with a trailing separator or a link, and check 1 uses it too (CV4); the design note
        names the carrier prefix's fragility (CV9); fixtures for the store's real cut shapes
        (`tool_use`, `max_tokens`) and meta shapes (CV10, CV14), and for a closed item
        reworded in the window (CV15). No re-check owed: the pass returned no MAJOR
        (`320/1290`).
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): CV7 — `CONCURRENCY.md`'s
        close-out measurement names the reader of "the live agent list": `ccclose`'s
        *Subagents finished* check. No re-check owed: the pass returned no MAJOR
        (`320/1290`).
