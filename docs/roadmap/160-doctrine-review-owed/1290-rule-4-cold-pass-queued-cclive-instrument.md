- [ ] 🎯 **Rule-4 cold pass queued: `cclive`, a machine-wide view of live work (`360/020`).** The authoring session (a
      principal-opened Opus 5.5 queue run, session d0ca5d24, 2026-11-09 UTC,
      which dispatched the worker that wrote it) queues this and does not
      take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code cold pass, first of its kind, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/cclive`, `instruments/cclive.test.js`, `instruments/cclive.design.md`, `instruments/man/cclive.1`, the `ccclose` export line, `instruments/README.md`, the `CONCURRENCY.md` § *Beyond the repo* sentence — the commits that close `360/020`, on `main`.
      *Questions worth the pass's time:* whether a quiet line can still read as nothing happening; whether its repo matching can credit a session to the wrong repo; whether it stays read-only on every path.
      *Intent record:* `360/020`.
      📝 BRIEF WRITTEN 2026-11-14 by session c4d93896 (Opus 5.5), a headless
      brief-writer started by an estate health sweep, orchestrator session
      58027096: `docs/reviews/2026-11-14-0158-cclive-machine-wide-live-work-cold.md`,
      with its `.deferred.md` sibling. Neither session may run the pass. Review NOT
      run. The pass waits for a criterion-passing cold Fable session and the
      principal's explicit permission for Fable work.
      🔒 2026-11-22T20:14Z: claimed for the Fable pass by a headless per-pass
      orchestrator, session 35fdc260 (Opus 5.5, rule-4 off-tier orchestrator:
      it holds the partition and forms no finding), started by drain session
      eca14b23; the reviewer is a Fable 5.1 subagent, tier checked at
      selection. Neither is barred by the brief. The approval this item waits
      for is his drain order of 2026-11-23, verbatim: *"Start a fable drain or
      whatever it is called now. Target 100% of weekly budget by 11.30am NZT
      todat"*. The held-back sibling is partitioned out of the review tree
      until act 1 is committed.
      ✅ PASS RAN 2026-11-22T20:52Z (both acts, Fable 5.1 reviewer; orchestrator
      35fdc260 for drain session eca14b23 formed no finding): **FAIL**, 2
      MAJOR, 4 MODERATE, 5 minor, 3 notes (`LV1`–`LV14`; `LV12`–`LV14`
      formed at reconcile). Verdict, reconcile, folded sibling and the
      reviewer's log are in the brief. Standing MAJORs: `LV1`, every claim
      the drain writes (`🔒 <date>: claimed for …`, a later paragraph) reads
      as undated and quiet, because the stamp reader knows one writer's
      grammar; `LV2`, `--json` is cut at 64 KiB when piped, so the man page's
      own `| jq` example fails.
      🎯 Owed to the principal (rule 3: each changes what the view says;
      nothing applied): `LV1` (fix the reader, the drain's claim form, or
      both; link `320/450`) and `LV2` first, then `LV3`, `LV4`, `LV5`,
      `LV8`, then `LV6`, `LV7`, `LV9`, `LV12`, `LV13`; notes `LV10`,
      `LV11`, `LV14` need no ruling. Routing: a build session in atelier
      applies what he rules, then a fresh cold re-check of the reader.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): LV2 — cclive sets
        `process.exitCode` instead of calling `process.exit(0)`, so a `--json` larger
        than a pipe buffer arrives whole; LV1 is a choice and was not built. Re-check
        owed, in a drain he orders.
