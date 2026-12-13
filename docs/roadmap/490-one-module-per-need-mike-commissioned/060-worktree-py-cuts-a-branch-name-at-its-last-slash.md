- [~] (claimed 2026-12-13-1216, wt: atelier-qr-7191-small) 🔎 **`worktree.py` cuts a branch name at its last slash, so `remove --delete-branch` cleared an unmerged worktree and deleted a different branch** `[S][tool]`.
      Found 2026-12-13 by the census of repeated code (queue run 7191800f, `490/010`,
      `docs/method/census/2026-12-13-1155-repeated-code.md`, which holds the runs).
      *Need 2.* Measured on a throwaway repo: `fleet/job-120000` is read as
      `job-120000`. With an unrelated merged branch of that short name,
      `remove` printed a tick, removed the unmerged branch's worktree and deleted
      the unrelated branch. The commits survived. `list` showed the same unmerged
      branch as having nothing to report. The default branch is cut the same way.
      Two more in the same file: a worktree git cannot read is treated as clean
      (`list` measured, `remove` read only), and `list` takes git's optional
      locks, so it writes to other sessions' index files.
      **Done means:** only `refs/heads/` (and `refs/remotes/<remote>/`) is
      stripped; an unreadable worktree reads as unreadable and `remove` refuses
      it; git is called with `--no-optional-locks` for reads and with
      `filewalk.other_repo_env` where it looks at another repo; a test for each.
