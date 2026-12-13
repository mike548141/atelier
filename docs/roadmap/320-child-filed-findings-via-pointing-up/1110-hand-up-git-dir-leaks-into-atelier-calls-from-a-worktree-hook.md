- [~] (claimed 2026-12-13-1055, wt: atelier-qr-7191-gitenv) **Hand-up: in a commit hook run from a linked worktree, `GIT_DIR` is set, so git calls a check aims at the atelier checkout (`git -C <atelier> …`) read the child's repository instead. One visible symptom: `quotescan` flags pin-only floor re-copies on the hook plane, while the CI plane passes the same commit.** Reported 2026-12-12 by a private child's sweep orchestrator, class only <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.

      **Evidence.** On the 2026-12-11 sweep every worker committed its pin
      bump from a linked worktree. Eight children's workers reported a
      `quotescan` advisory on a commit whose only floor-block change was the
      two pin SHAs, after `320/1000`'s fix (`9e5d513f`) should pass exactly
      that. Re-run on the ci plane (`quotescan.py --range <sha>^..<sha>`),
      one of those commits is clean. One child reproduced the cause and
      holds it on its own board: with `GIT_DIR` exported by git into the
      hook, `git -C <atelier>` resolves to the child's repo. So the check
      cannot read atelier's floor region, and it treats the re-copy as an
      edit.

      **Options for atelier:** (a) every tool that runs a git command
      against another repository clears `GIT_DIR`, `GIT_INDEX_FILE` and
      `GIT_WORK_TREE` from that call's environment (one helper in the shared
      tools); (b) a selftest that runs the hook plane from a linked worktree.
      Recommended: both. `quotescan` blocks from 2027-05-31, and this would
      then refuse pin bumps made from worktrees.
