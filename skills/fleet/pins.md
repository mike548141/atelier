---
action: pins
description: Fleet view of child-repo atelier pins — who is stale, by how much, and the commits they'd inspect.
argument-hint: "[--child <repo>] [--log] (optional; default: all discovered children)"
---

Show which child repos are behind the atelier doctrine SHA they pin, and by how
much. Zero-dependency stdlib Python, bundled in this plugin at
`${CLAUDE_PLUGIN_ROOT}/tools/pins.py` — nothing to install.

**What a pin is** (`PROPAGATION.md`): every child repo carries a doctrine block
stamped with the atelier SHA it was last reconciled against. Doctrine propagates by
**pin bump**, not by editing N copies — so a stale pin is a child that has not yet
picked up a doctrine change. This command is the fleet-wide drift view over those
pins.

Run it against your atelier checkout (the tool defaults `--atelier` to the repo it
lives in — inside the plugin that is the bundled tree; pass `--atelier <path>`
explicitly to point at your **live** atelier checkout when running from the plugin,
so the SHAs compare against real history). Pass `$ARGUMENTS` through:

- **default** — fetch the atelier checkout, then discover children under its
  parent dir and report each one's pin status (current / stale, and by how many
  commits) against the published mainline, `origin/main`, the same reference a
  child's own drift check uses. A failed fetch exits 2: it is no result, not no
  drift:
  `python3 "${CLAUDE_PLUGIN_ROOT}/tools/pins.py" [--atelier <live-atelier>]`
- **`--head`** — offline: measure against the checkout's local HEAD instead.
- **`--child-ref remote`** — read each child's pin at the child's own published
  mainline, not its working tree: per child, `git fetch --quiet origin` (remote
  refs only: no pull, no change to the child's branch or tree), the default branch
  from `origin/HEAD` (else `origin/main`), `CLAUDE.md` read there. Use it during
  or after a sweep, whose workers push from worktrees and leave the child's own
  checkout on its old pin; the default (the working tree, offline) then reports
  gaps already closed. A child whose remote cannot be read is `remote-unread`,
  never the local value, and the run exits 2. Either way a child whose local pin
  differs from the published one is marked (`pin_differs` in `--json`); do not
  pull a checkout to make it agree.
- **`--child <repo>`** — report only that child (repeatable; bypasses discovery). A
  path is taken as given. A bare name that is a directory here is that directory. Any
  other bare name is looked up under `--root`, else under atelier's parent folder (one
  folder deeper in a grouped estate), and stderr names the path used; a name found
  nowhere is `not found`, with every place tried. From inside a child's worktree, pass
  the worktree's path to check the tree you are changing.
- **`--log`** — also print the commits each stale child would need to inspect.
- **`--check`** — exit 1 if any child is stale (for CI / hooks).

Then report: which children are current, which are stale and by how much, and — for
a stale child — that reconciling it is a **pin bump** (re-stamp the block at the new
SHA after reviewing the intervening doctrine commits), not a blind edit. Don't
recommend bumping a pin you haven't shown the intervening commits for.

The report is for the principal and names the repos. A **public** record does not:
how far behind a private repo's pin is, is its state, so it goes by type there ("a
private child was behind"; `docs/method/RECORD.md` § *The record is public*).
