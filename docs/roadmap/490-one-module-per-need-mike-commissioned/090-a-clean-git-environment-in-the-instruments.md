- [~] (claimed 2026-12-13-1216, wt: atelier-qr-7191-small) 🔎 **Started inside a git hook, `ccfleet`, `ccclose`, `cclive` and `worktree.py` answer about the wrong repo** `[S][tool]`.
      Found 2026-12-13 by the census of repeated code (queue run 7191800f, `490/010`,
      `docs/method/census/2026-12-13-1155-repeated-code.md`, which holds the runs).
      *Need 6.* `320/1110` fixed the tools in `tools/` that read another repo, with
      `filewalk.other_repo_env`. These four still hand git the environment they
      were given. Measured with `GIT_DIR` set: `cclive` reported atelier's nine
      worktrees under a scratch repo's name, and `ccfleet`'s unlanded-work check
      counted 2,016 uncommitted paths. They are seldom started from a hook, so
      it is rare; the answer reads as normal when it is wrong.
      **Done means:** the two Python files use `other_repo_env`; the Node runners
      drop the same names, held to `filewalk.REPO_ENV` by one test.
