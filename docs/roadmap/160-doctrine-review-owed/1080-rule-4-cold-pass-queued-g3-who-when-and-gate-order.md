- [ ] 🎯 **Rule-4 cold pass queued: G3 records who and when on every manifest
      line, runs before the ignore file, and reports unreadable metadata
      (`160/980` applied).** A blocking guard in every child changes what it
      reads and what it accepts, a week before its grace ends. The authoring
      session (a principal-opened Opus 5.5 queue run, session 722ac2e2,
      2026-11-09, in its ruling round, which dispatched the Sonnet worker
      that wrote it) queues this and does not take it. The pass it applies
      found no MAJOR, so this pointer is the orchestrator's call, not the
      cycle rule's: the change adds mechanism beyond wording.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* code and doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/leakscan.py`, `tools/allowmarker.py`,
      `tools/floor.py`, their tests, `tools/README.md`,
      `docs/method/SECRETS.md`, `docs/method/GUARDS.md`, `CHANGELOG.md` and
      the `020/150`, `020/410`, `300/020` records — the commit that applies
      `160/980`, on `main`, 2026-11-09.
      *Questions worth the pass's time:* whether the who/when parse can be
      satisfied by a line that records nothing true; whether gate-before-ignore
      reaches every binary a child tracks; whether an old line can still pass
      silently.
      *Intent record:*
      [`980-rule-4-cold-pass-queued-g3-grace-and-metadata-sets.md`](980-rule-4-cold-pass-queued-g3-grace-and-metadata-sets.md).
      📝 BRIEF WRITTEN 2026-11-09 by session 84e3aa7f (Opus 5.5), a headless
      brief-writer started by coordinating session 74f2b8cd:
      `docs/reviews/2026-11-09-0126-g3-who-when-gate-order-cold.md`, with its
      `.deferred.md` sibling. Neither session may run the pass. Review NOT
      run. The pass waits for a criterion-passing cold Fable session and the
      principal's explicit permission for Fable work.
      🔒 CLAIMED 2026-11-15T21:48Z UTC for the cold pass, in Mike's weekly Fable drain (his
      `/fable-drain` order, 2026-11-16 06:53 NZDT; approval lapses at the reset,
      2026-11-15 23:00 UTC). Orchestrator: a headless Opus 5.5 session started by drain
      session 21a271a5, a rule-4 off-tier orchestrator that holds the context partition,
      forms no finding and writes no severity. Reviewer: Fable 5.1, tier checked at
      selection, spawned by that orchestrator. Neither is a barred session (722ac2e2 and
      what it started, 84e3aa7f, 74f2b8cd). The sibling is held out of the worktree until
      act 1 is committed. The item's "waits for the principal's explicit permission for
      Fable work" is met by that drain order.
      ✅ PASS RAN 2026-11-15T22:27Z UTC (Fable 5.1 reviewer, drain orchestrator as claimed above):
      **PASS-WITH-FINDINGS — 0 MAJOR · 0 MODERATE · 5 minor · 5 notes (10).** No standing
      MAJOR; the cycle closes on the principal's decisions. Verdict, reconcile, folded sibling
      and the reviewer's open review log:
      `docs/reviews/2026-11-09-0126-g3-who-when-gate-order-cold.md`.
      🎯 *Owed to the principal (rule 3), one decision on WM1–WM10, none applied.* WM3 is his
      own call: in a Claude session the manifest stub fills `by=agent` and the loader accepts
      it unprompted, so the recorded kind can understate his involvement; it touches his
      2026-10-03 words and goes with the register redraft (`160/650`, Q3). Recommendation:
      take it there. The rest are code and wording fixes for one application commit;
      recommendation: approve as counselled. WM1 `on=` accepts non-`YYYY-MM-DD` forms on
      newer Pythons and future dates; WM2 the hook's staged-manifest read is cwd-relative
      (fails closed from a subdirectory, wrong diagnosis); WM4 the glob-ignored listing has no
      test; WM7 README's "only unrecorded ways to skip" misses Git LFS pointers. Notes WM5,
      WM6, WM8, WM9 (fields checked for form, not truth, said nowhere) and WM10 (an old
      reason containing `by=` is now a config error): take or leave.
      *Routing:* fixes land in atelier `tools/leakscan.py` and `tools/README.md`; WM3 with
      `160/650`.
      - Repaired 2026-12-20 under 420/060 (approved 2026-12-15): WM1 — `on=`
        is anchored to `YYYY-MM-DD` before the parse, so `20261109` and
        `2026-W46-1` are refused on every interpreter. WM2 — the staged
        manifest read anchors its pathspec at the repo root
        (`:(top,literal)`), with a subdirectory test. WM4 — a test that
        `--binary-entries` lists a glob-ignored tracked binary. WM5 — two
        different who/whens for one line are a config error. WM7 — Git LFS
        pointers named in "What it can't see" and beside the "only
        unrecorded ways" sentence. WM8 — the tracked test runs before the
        binary read. WM9 — README and `GUARDS.md` say the fields are checked
        for form, not truth. WM10 — the README's old-line sentence names the
        `by=` corner. Probed 24 child repos read-only, before and after: 24
        give the same exit code and the same finding count. No re-check owed: the pass
        returned no MAJOR (`320/1290`).
      - Not built 2026-12-20: WM1's second half (refusing an `on=` later than
        today) — a choice: it would newly refuse a manifest the text does not
        say is wrong. WM3 stays a choice, with `160/650`.
