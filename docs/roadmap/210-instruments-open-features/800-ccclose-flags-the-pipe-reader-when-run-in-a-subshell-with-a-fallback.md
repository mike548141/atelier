- [~] 🔎 **Hand-up from a private child: `ccclose` still flags the `grep` its
      output is piped into when it runs inside a subshell with a `||`
      fallback** `[S][tool]`. Found 2026-12-03 at a session close; the
      principal asked for it to be reported (verbatim: *"sounds like something
      to report to atelier as a potential defect to investigate and fix"*).
      The `210/510` fix covers the plain pipe, not this shape.
  - **The command that trips it**, run from the Bash tool:
    `(command -v ccclose >/dev/null && ccclose --root . || <path>/instruments/ccclose --root .) 2>&1 | grep -E "…"`.
    *Launched work finished* fails with one `live process: ugrep -G
    --ignore-files`, about 1 s old, "carries this session's id", a new pid
    each run and gone straight after.
  - **Measured, same session and checkout:** that exact form failed 4 runs
    out of 4. Passed: the plain pipe `ccclose --root . | grep …`, the
    subshell without the fallback `(ccclose --root .) | grep …`, the subshell
    with `&&` only `(command -v ccclose >/dev/null && ccclose --root .) |
    grep …`, and output written to a file. **Unexplained:** the same
    subshell-with-fallback form piped into `tail -60` instead of `grep`
    passed, once (the session's first run), so the reader may matter as
    well as the layering. Not re-run.
  - **Why (measured with `ps` in place of `ccclose`):** with `||` the shell
    cannot exec the last command in place, so the subshell stays as an extra
    layer. In `(true && ps … || false) | cat`, `ps`'s parent was the
    subshell (pid 66654), while `cat`, the pipe reader, was a child of the
    top `zsh -c` (66653), the subshell's sibling. The `210/510` rule excludes
    everything under `ccclose`'s parent shell; here that parent is the
    subshell, so the reader under the top shell is not excluded.
  - **Cost:** the same as `210/510`'s: a close reads ❌ for work that does not
    exist, and a session either goes hunting for it or learns to ignore the
    check. The `||` fallback is a natural way to run `ccclose` where it may
    not be on `PATH` (the close action's own text says to run it by path
    then).
  - **Fix, one of:** walk up from `ccclose`'s parent through shells
    (`zsh`/`bash`/`sh`, not the harness) to the outermost shell below the
    harness, and exclude everything under that, keeping leg 3's reading of
    `&` launches in the same command; or say in `--help` and `man ccclose`
    to call it directly, never inside `( … || … )`. Add the subshell-with-
    fallback case to the check 15 tests beside the `210/510` piped case.

      🔒 CLAIMED 2026-12-05T13:56Z (claimed 2026-12-05-1356, wt:
      atelier-qr-3649-ccclose) by queue run 3649656e: the subshell-fallback
      exclusion and its test.
