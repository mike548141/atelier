- [x] 🔎 **Eight `ccfleet close` tests fail on the operator's Mac and pass in CI** `[S][tool]`.
      Found 2026-12-02 by session 8cb0e068 while running `instruments/` before landing `210/780`.
      All eight are `test_ccfleet.FleetClose` (`test_no_failure_exits_0`, `test_json_output`,
      `test_the_table_the_exit_code_and_the_repos_with_no_record` and five more). Each reports
      "ccclose gave no JSON (exit 1)" with a Python traceback from the test's stand-in `ccclose`
      in a temp directory. **Measured:** the same eight fail on a clean `main` checkout, under
      `/usr/bin/python3` (3.9.6) and under 3.14, and `floor` is green on `main` in CI
      (`56c6de86`), so the fault is in this machine's environment, not in a commit. **Cause not
      diagnosed:** the table truncates the traceback; run the class with the traceback shown
      (`python3 -m unittest instruments.test_ccfleet.FleetClose -v`) and look at what the
      stand-in imports or reads. Low priority until it hides a real failure: the class gates
      nothing on this machine that CI does not. Its `[x]` neighbour `210/740` built `ccfleet
      close`; the pass over it is `160/2000`.

      📏 **Not reproduced, 2026-12-05 (queue run 3649656e):** on `main` at
      `ff4278bd`, `FleetClose` passed 13 of 13 under `/usr/bin/python3`
      (3.9) and under 3.14, and the whole `test_ccfleet` module passed 185
      of 185, all inside a Claude Code session with its usual environment
      (`CCFLEET_CONFIG` set). Not tried: the full `instruments/` discovery
      the finder ran, so an earlier module leaking state into this class
      is still possible; that run waits for a quiet machine. Claim
      released; still low priority, as filed.
      📏 **The finder's own form, 2026-12-05:** the full CI discovery
      (`python3 -m unittest discover -s instruments -p 'test_*.py'`) passed
      twice that day, 419 and then 428 tests, at load up to about 50, in a
      Claude Code session. So it has not reproduced in any form tried; it
      stays open only until it recurs, when the traceback is the lead.
      📏 **Reproduced with a lead, 2026-12-06 (fleet brief-writer
      `7f73ffe4`, at `92375bd9`):** `FleetClose` passed 13 of 13 run
      plainly and failed 8 of 13 run under `nice -n 10`, each with the
      filed symptom. The stand-in `ccclose` calls `os.nice(0)`, and a probe
      showed that call raising `PermissionError` in a process niced 15 (the
      outer 10 plus `close`'s own `nice -n 5`) on this machine. So a test
      run from an already-niced process (a niced session or runner) fails,
      and a plain one passes. Not fixed here: the fix is the item's.

      📏 **A lead, 2026-12-06 (queue run 862b74c2, `atelier-7d`, Opus 5.5 orchestrating Sonnet 5.5 workers, principal-opened by `/atelier:work run`):** a worker's `test_ccfleet` run
      started detached (`nohup sh -c "nice python3 -m unittest …" &`)
      failed the same eight `FleetClose` tests with the stub `ccclose`
      crashing; the same tests passed in the foreground and when the
      harness backgrounded the run. So the trigger looks like how the run
      is detached (stdin, terminal or environment), not the machine. Not
      diagnosed further.

      📏 **Fixed, 2026-12-13 (queue run 7191800f, a Sonnet 5.5 worker, Opus 5.5
      orchestrating):** the stand-in `ccclose` (`FAKE_CCCLOSE` in
      `instruments/test_ccfleet.py`) now reads its niceness with
      `os.getpriority(os.PRIO_PROCESS, 0)` instead of `os.nice(0)`, and so does the
      one test that compared against it; what the tests assert is unchanged. A new
      test, `test_the_stub_reads_its_niceness_without_calling_nice`, runs the stub with
      `os.nice` made to raise `PermissionError`, as the niced process did: it failed
      against the old stub and passes now. Not reproduced on the worker's machine (all
      14 `FleetClose` tests passed under `nice -n 10` before the fix too), so the cure
      rests on the filed probe, not on a failure seen here. After the fix the class
      passes plainly and under `nice -n 10`, under `/usr/bin/python3` (3.9) and
      `python3`.
      review: not warranted (a test stub reads its niceness another way; no tool changed).
