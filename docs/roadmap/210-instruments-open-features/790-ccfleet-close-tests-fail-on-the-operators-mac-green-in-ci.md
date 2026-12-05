- [~] 🔎 **Eight `ccfleet close` tests fail on the operator's Mac and pass in CI** `[S][tool]`.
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

      🔒 CLAIMED 2026-12-05T13:56Z (claimed 2026-12-05-1356, wt: none) by queue
      run 3649656e: diagnosis by the orchestrator.
