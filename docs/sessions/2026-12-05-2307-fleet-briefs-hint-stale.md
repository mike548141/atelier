# 2026-12-05 23:07 UTC — `/atelier:fleet briefs` looked missing in a new session

**Session:** `a785503e` (messaging name `atelier-28`), Claude Opus 5.5, principal-opened,
single-agent, on main. No Fable model; no review was run. No repo change beyond this record.

## What was found

- **The action was not missing.** The principal saw the input box hint read
  `sweep | plan | pins` in a new VS Code tab. `skills/fleet/SKILL.md`'s `argument-hint`
  already names `briefs` (added by `713e4452`, 2026-12-05 21:10 UTC). The new tab's own
  session loaded the action. The editor panel caches the hint per window, from the
  window's first session, which started before `713e4452`. Typing the action runs it;
  *Developer: Reload Window* refreshes the hint.
- **How the plugin loads:** a headless probe (`claude -p --output-format stream-json
  --verbose`, the `init` event's `plugins`) shows atelier loaded straight from the
  in-place checkout, not from the plugin cache.

## What was done

- **Removed the stale plugin cache** (`~/.claude/plugins/cache/atelier/`, an 18 MB copy of
  commit `b12c76d2`, 2026-10-18), on the principal's question what to do about it. Nothing
  referenced it; moved aside first, a fresh probe still loaded atelier with all its
  commands and the cache was not recreated; then deleted. The plugin's install record
  still names the path; left alone as the harness's own file.
- A user-local memory records the hint behaviour and the probe.

## Open

- Nothing. The 🎯 to reload the window is optional; the action works without it.
