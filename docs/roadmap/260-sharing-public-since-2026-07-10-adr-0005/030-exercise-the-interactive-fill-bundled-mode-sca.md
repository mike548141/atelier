- [ ] **Exercise the interactive fill + bundled-mode scaffold end-to-end**
      — owed post-ship; both flagged unexercised (model-prose, proven at
      use) in the CHANGELOG's own honesty note. Per VA2 (2026-07-23) the
      exercise now includes the **plugin-update case**: install 0.2.0,
      scaffold bundled-mode, update the plugin, observe whether the stamped
      `<plugin-path>` tracks, dangles, or goes stale — then reconcile
      `commands/install-hook.md`'s dangling-path wording and make the
      variant's drift bullet state what a missing path means. No text change
      before the observation (the honest fix is the exercise, not a guessed
      sentence).

      2026-12-14 — exercised (worker, queue run). **Run:** `/atelier:repo create`
      followed step by step as an invented adopter (example.com address, a synthetic
      HOME, a local bare repo standing in for the `gh repo create` remote). Two plugin
      versions stood in as two `git archive` copies of this repo, one directory per
      commit, laid out as the README and `hook.md` describe a GitHub install; I could
      not confirm Claude Code's real layout from here (the real `~/.claude` was off
      limits), so the update case rests on that stand-in. Bundled mode from v1: the
      profile fill, the 8-file template check, the stamp, the board rebuild and check,
      the hook install, the first commit, a planted fake key (blocked by `secretscan`)
      and a planted name and address (blocked by `leakscan`). Then v1's directory
      removed, one commit, `hook.md` re-run from v2. Then a local-clone install.
      **Observed.** (1) The scaffold works end to end, and nothing of the author is
      in the result except one word in the seeded `.gitignore` ("Mike ruled") and
      the `mike548141/atelier` reusable-workflow address in `floor.yml`, which has
      to stay. (2) The first commit was blocked twice, neither said by `create.md`:
      no `leakscan` term list on the machine (`--require-terms`, exit 2), and
      `wrapscan` on lines the long absolute plugin path pushed past 85 columns.
      (3) The plugin has no `version` (plugin.json since 2026-10-18), so
      `<VERSION>` has nothing to read and the step 5 bundled check
      (`grep '"version"'`) prints nothing, exit 1. `stampscan` exits 2 on the
      bundled stamp ("1 unverified at the pin") and is not on the hook plane; on the
      CI plane (warn-only) it calls the canonical bundled heading drift. (4) Step 5
      says to stamp `git remote` prints nothing, but step 7 then adds `origin`, so
      the stamped check is false from the first push. (5) The first commit also
      prints a warn-only `pathscan` red, 10 findings, because the seeded
      `docs/ECONOMICS.md`, `docs/decisions/*` and `docs/roadmap/README.md` name
      `docs/method/...` paths a child does not have. **Update case.** The stamped
      path does not track: `hooks.atelierTools` names v1's `tools` directory and
      dangles. The next commit is blocked: `pre-commit: floor.py not found under
      <v1>/tools — BLOCKING (fail closed).` exit 1, `deadhook.py --status` ❌. Re-running
      `hook.md` steps 2–3 from v2 clears it and a clean commit passes (the tracked
      hook files were identical across the two commits, so nothing to commit but the
      README edit). It does not touch the 7 lines in `CLAUDE.md` that name v1 (the `atelier@<v1>`
      pin among them), the 4 in CONTRIBUTING or the 2 in `docs/reviews/README.md`; they keep naming the
      removed directory, and the stamped `grep` fails with "No such file", exit 2.
      **Local clone** (`/plugin marketplace add <path>`): the path does not move, the
      clone advanced three commits, the hook passed unchanged.
      **Fixed** (wording or a plain bug, each from the above): `create.md` step 0
      (profile read before it is resolved), the `~` in `workspace_root`, the signing
      line's exit 1, which `ci-<type>` files exist, `SECURITY.md` only when public,
      the bundled `<VERSION>` and `<atelier-path>` rules and the bundled check lines,
      the visibility check form, the leakscan term list; `hook.md` (b) now quotes the
      blocked commit and what the re-run leaves; `docs/build/templates/gitignore`
      drops the principal's first name. **Left, not mine:** (a) whether to put a
      `version` back in plugin.json, or what the bundled pin should mean now, is the
      principal's call (`PROPAGATION.md` SY6); the skill now stamps the directory
      name and says so. (b) Done by the orchestrator: the variant's drift bullet in
      `docs/method/PROPAGATION.md` now says what a missing path means, as VA2 asked,
      after the observation and not before it. (c) `stampscan` does not
      know the bundled variant (a tool change). (d) The hook's blocked-commit message
      says `<atelier-path>/tools`, which a plugin adopter has no such thing as; it
      should name `/atelier:repo hook` (`.githooks/pre-commit`, a tool). (e) No action
      re-points the stamped doctrine paths or bumps the pin after an update. (f) The
      seeded templates' `docs/method/...` references (the `pathscan` red above).
      (g) Not covered: live mode and standardise-existing, a real `gh` remote, a
      signing machine.
      review: not warranted — wording and one shell fix to prose a session follows,
      each tied to an observed run, changing no check and no stamped floor text; the
      open choices are listed above for the principal rather than decided here.

      2026-12-27 — (d) and (f) built (worker of queue run 79165f65). **(d)** The
      `pre-commit` hook that finds no `floor.py` now names `/atelier:repo hook` first,
      for someone who has the plugin and no checkout, then the `git config` line; the
      tracked copy and its sample stay the same file. It turns nothing red: `floorfleet`
      reads a child's hook against the sample at that child's own pin, so a child reads
      `drifted` only once its pin moves past this and until its hook is copied again,
      which the sweep does. That mark is amber and changes no exit code. (`floorfleet`'s
      own tests read the sample from disk and the tool read it from the main checkout, so
      any change to it was red in a worktree; both now read the same one.) The
      `commit-msg` hook prints the same old message; it is reached only when
      `pre-commit` has already passed, so it is left. **(f)** The seeded
      `docs/ECONOMICS.md`, `docs/decisions/` (both files), `docs/reviews/README.md` and
      `docs/roadmap/README.md` name atelier's files by name and not by a path a child
      does not have; a test in `tools/test_templates.py` holds it. A new scaffold gets
      it; no check compares these files with an existing child, so nothing there
      changes. Left out of (f): the stamped floor's own `method/TOOLBOX.md`, which every
      child copies and `pathscan` does not report.
      **Still open here:** (a), the principal's call; (c); (e); (g). And two more
      `pathscan` lines a new scaffold still prints, seen while measuring (f): `CLAUDE.md`
      and `CONTRIBUTING.md` name `docs/PERSONAL-DATA.md`, which is written only when a
      repo first holds an exception.
      review: not warranted — one message line in a hook that already refused, and file
      names in seeded prose; no check, verdict or stamped text changes.
