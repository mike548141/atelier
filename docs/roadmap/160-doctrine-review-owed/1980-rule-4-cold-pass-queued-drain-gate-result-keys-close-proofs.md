- [ ] ⏳ **Rule-4 cold pass queued: the drain's live gate, per-brief result
      files, per-unit launch proofs and the drain's per-session close check
      (`210/730` gaps 2, 3, 5; `210/740`).** `ccfleet` paces every review
      drain and writes the verdict files its close counts; `ccclose` decides
      whether a session's launched work is proven finished; the review run's
      Close step is doctrine every drain follows. The authoring session
      (queue run 73f853c9, `atelier-19`, Opus 5.5 orchestrating Sonnet 5.5
      workers, principal-opened, 2026-11-30 UTC) queues this and does not
      take it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code and doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccfleet`,
      `instruments/man/ccfleet.1`, `instruments/test_ccfleet.py` (the commit
      that builds `210/730` gaps 2 and 3); `instruments/ccclose`,
      `instruments/ccclose.design.md`, `instruments/man/ccclose.1`,
      `instruments/ccclose.test.js` (the commit that builds gap 5);
      `skills/review/run.md` § *Close* step 6 (the commit that builds
      `210/740`'s first bullet). All on `main`, 2026-11-30.
      *Intent records:*
      [`../210-instruments-open-features/730-five-review-drain-tooling-gaps-from-a-two-drain-run.md`](../210-instruments-open-features/730-five-review-drain-tooling-gaps-from-a-two-drain-run.md),
      [`../210-instruments-open-features/740-the-review-drains-close-checks-each-launched-sessions-close.md`](../210-instruments-open-features/740-the-review-drains-close-checks-each-launched-sessions-close.md).
      *The bar, answered.* What rests on it: drain pacing, the verdict files
      a drain's close reads, and whether a close trusts launched work ended.
      Worst failure: a gate edit loosens pacing unseen; a resume or fold
      writes over another pass's verdict; `ccclose` clears a still-running
      launch (a wrong unit cut, or an END line tied to the wrong unit by
      label). Why tests and use would not surface it: the tests use fake
      sessions, synthetic transcripts and extreme gates; a wrongly cleared
      launch looks exactly like a clean close.
      *Questions for the pass:* can the unit cut and the scan's count agree
      while assigning a proof to the wrong unit (heredocs, subshells, nested
      quotes); is a label-tied END line too weak to count; does a resume of
      a middle pass in a chain of briefs write over the newest pass's file
      (the worker judged it rare and left it unguarded); is the tightened
      pid rule (one pid no longer clears several launches) a false-fail
      risk worth it; is run.md step 6's id and repo source exact.
      *Test evidence at authoring:* `instruments.test_ccfleet` and
      `test_ccfleet_dp` (180 tests), `ccclose.test.js` (172),
      `tools/test_subject_skills.py` (45), `tools/test_templates.py` (58),
      blockscan clean, `mandoc -T lint -W style` clean on both man pages;
      run niced at load 50 to 145.
