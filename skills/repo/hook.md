---
action: hook
description: Install atelier's git scan hooks (pre-commit, pre-merge-commit, commit-msg) into this repository (secret · leak · link, fail-closed).
---

Install atelier's **git scan hooks** into the current repository: `pre-commit`, with
`pre-merge-commit` beside it for a clean merge, and `commit-msg` for the checks that
read a commit message. Together they block a commit that would put a plaintext
secret or the shape of personal/estate data into history, or leave a broken
internal link, and they **fail closed** — a missing scanner blocks the commit
rather than waving it through.

These are *git* hooks, not Claude Code event hooks: a plugin cannot install them
automatically. The hook files are **tracked in the repo** (`.githooks/`, ADR 0008
decision 4), so they travel with a clone and stay current; git transports no
config, so `core.hooksPath` still has to be set **once per clone / per machine**.

Do this:

1. **Confirm a git repo and find its top level:** `git rev-parse --show-toplevel`.
   Work from there. Then see what is already there: `git config core.hooksPath`,
   any `.githooks/`, and any file in `.git/hooks/` that is not a `.sample`. If the
   repo has hooks of its own (another tool's, or a person's), stop and ask: step 2
   would replace or silence them. Say what `core.hooksPath` was, so that it can be
   put back.

2. **Install the tracked hooks and point git at them** (the same steps as
   `/atelier:repo create` step 6):
   ```sh
   mkdir -p .githooks
   cp "${CLAUDE_PLUGIN_ROOT}/.githooks/pre-commit" .githooks/pre-commit
   # A clean `git merge` makes its commit without running pre-commit; this hook
   # hands the merged tree to the same checks (it needs pre-commit beside it).
   cp "${CLAUDE_PLUGIN_ROOT}/.githooks/pre-merge-commit" .githooks/pre-merge-commit
   # The commit-message plane: git runs pre-commit before the message exists,
   # so the checks that read a commit message run one hook later.
   cp "${CLAUDE_PLUGIN_ROOT}/.githooks/commit-msg" .githooks/commit-msg
   chmod +x .githooks/pre-commit .githooks/pre-merge-commit .githooks/commit-msg
   git config core.hooksPath .githooks
   ```
   Never copy them into `.git/hooks/`: that is untracked, so the hook would
   exist on one machine only, and once `core.hooksPath` is set git stops running
   it while it still sits there looking like the gate (`deadhook.py` names it).
   Remove a hook an earlier install left there.

3. **Point the hook at this plugin's bundled scanners.** Critical: `${CLAUDE_PLUGIN_ROOT}`
   only exists inside Claude Code — at `git commit` time it is undefined. So store
   the **resolved absolute path**, not the literal variable:
   ```sh
   git config hooks.atelierTools "$(cd "${CLAUDE_PLUGIN_ROOT}/tools" && pwd)"
   ```
   (The hook resolves its scanners as: `ATELIER_TOOLS` env → `git config
   hooks.atelierTools` → in-repo `tools/`. The absolute path above is what makes it
   work from a repo that has no scanners of its own.)

   **Do not replace a value that works for the drift check.** The doctrine block in
   a live-mode repo's `CLAUDE.md` (its heading pins a commit, not a plugin version)
   checks for drift by running git in the directory this setting names. The
   plugin's copy need not be in a git repository, and there that check fails. So in
   such a repo, if the present value holds `floor.py` and
   `git -C "$(git config hooks.atelierTools)" rev-parse` succeeds, leave it and say
   so. If there is no such value, set it as above and tell the user that the drift
   check gives no result until the setting names a checkout of atelier.

   **Once per machine, the private word list.** The hook also looks for words only
   this person can name, kept in `~/.claude/leakscan-terms.txt` and never in a repo.
   With no such file, or one holding only comments, it **refuses every commit**. If
   it is missing, say so, and ask for a few words that must never reach a repo (a
   home address, a family member's or client's name). Write the file from their
   answers, one a line; `${CLAUDE_PLUGIN_ROOT}/tools/leakscan-terms.example.txt`
   explains the format.

4. **Prove it once** (don't assume — this is the whole point of the hook):
   - Confirm the scanners are reachable: `python3 "$(git config hooks.atelierTools)/secretscan.py" --selftest`.
   - Ask the clone whether its hooks are on: `python3 "${CLAUDE_PLUGIN_ROOT}/tools/deadhook.py" --status`.
     It names the directory git runs hooks from, whether the hook there runs
     atelier's floor, whether the scanners resolve, and any dead hook left beside
     the live ones (exit 1 if commits would go unscanned or a dead floor hook is
     present).
   - Optionally stage a throwaway line containing a well-formed test secret, attempt
     a commit, and confirm the hook **blocks** it (exit non-zero); then remove it
     and confirm a clean commit **passes**. Report the result honestly.

Tell the user three things after installing: (a) **commit `.githooks/`**, so the
hook files travel with the repo, and that the hook guards **only this clone**
until then — every fresh clone or other machine needs `git config core.hooksPath
.githooks` and the scanner path above, or a re-run of `/atelier:repo hook`;
(b) after a **plugin update or uninstall**, re-run `/atelier:repo hook` in each
repo that has the hook (it also refreshes the tracked copies) — the stored scanner
path names one installed copy's directory (a GitHub install lays out one
directory per version, now per commit), so an update that removes the old
directory leaves it dangling and the hook **blocks** commits rather than waving
them through, by design, until re-pointed. A person sees, on the next commit:
`pre-commit: floor.py not found under <old plugin dir>/tools — BLOCKING (fail
closed).` (exit 1; `deadhook.py --status` shows the same with a ❌). Re-running
steps 2–3 from the new copy clears it (exercised 2026-12-14). It re-points only
the hook: a repo scaffolded in bundled mode also has the old directory written
into its `CLAUDE.md` doctrine block and onramp, CONTRIBUTING and
`docs/reviews/README.md`, and those keep naming a directory that is gone. Find
them with `grep -rn '<old plugin dir>' .`, and tell the principal they are left
as they are, because the pin is bumped deliberately (PROPAGATION.md § *The
bundled-mode variant*), not by a hook re-run; and (c) the escape hatches for a genuine false
positive (inline `…:allow:` markers / `.*scanignore` globs), and
`git commit --no-verify` for a real emergency only.
