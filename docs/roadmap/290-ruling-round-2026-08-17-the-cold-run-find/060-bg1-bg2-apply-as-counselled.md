- [x] **RULED 2026-08-17 (second sitting, 1045 UTC) — BG1/BG2: "Apply as
      counselled."** Mike chose the recommended option as offered: *one code
      change + a resolution-matrix test; lands with a queued cold pass. Fixes
      the flip-flop and the `python3 /board.py` failure.* The counsel (BG
      verdict, `reviews/2026-08-17-0730-board-generator-child-truth-cold.md`):
      decide the emitted spelling from the **repo** (is `tools/board.py` a
      tracked file of `root`?) rather than from the tool's location; emit the
      hook's **whole** resolution expression (env → git config → in-repo
      `tools/`); and add a test that resolves the hook's expression and the
      emitted one under the same env/config matrix and asserts they agree.
      - [ ] **FUNDED, untaken** — a code change in `tools/board.py` (+
            `test_board.py`, `--selftest`), landing with its own rule-4 code
            cold pass queued in the landing commit. Not applied by the ruling
            session (a cold reviewer session that had just orchestrated the BG
            pass; the fix belongs to a working session). BG3 (the wrapscan
            property) and BG4 (the README/CHANGELOG sweep) ride with it or
            with the next BG ruling — BG3 re-opens the generated-file
            exemption question the author withdrew, and needs Mike's own
            answer.
      ✅ **Closed 2026-12-14 (queue run 4817868d).** The last part owed, the
      resolution-matrix test, is `EmittedCommandAgreesWithTheHook` in
      `tools/test_board.py`: it reads the resolution lines out of
      `.githooks/pre-commit`, so neither copy is restated, and runs them and the emitted
      command under each mix of the variable and the config, with the spelling that broke
      as its control. The code half was already in, and BG3 and BG4 closed with the cycle
      in `160/220`. review: not warranted — a test only; no behaviour changes.
