# 2026-11-29 07:05 UTC — a session is named for its repo and run, `210/710`

**Session:** `7e1d3266` (messaging name `atelier-95`), Claude Opus 5.5, principal-opened
with a screenshot: every `/atelier:work run` tab in VS Code carried the same generated
title, and he did not want "Atelier" on them. A Sonnet docs subagent read the Claude Code
hook docs; no Fable model and no review-tier subagent ran.

## What was done

- **Measured.** Titles live in the transcript as `ai-title` (generated from the first
  prompt) and `custom-title` (set by `/rename`, `--name` or a hook). Only `SessionStart`
  and `UserPromptSubmit` hooks can set one; a session cannot rename itself mid-turn. A
  probe proved a `UserPromptSubmit` hook fires on a slash-command prompt and its
  `sessionTitle` is recorded.
- **Built `tools/titlehook.py`** (tests `tools/test_titlehook.py`, README, changelog,
  board `210/710`): an `/atelier:<subject> <action>` prompt titles the session
  `<messaging name> · <run>[: <typed brief>]`. A hand-set title is never replaced.
  Proved end to end in a fresh headless session.
- **Wired user-level** beside `idhook` (UserPromptSubmit, the primary checkout's copy).

- **Close-out standard queued as `180/260`.** Mid-session he sent five screenshots of
  recent closes and asked for a standard layout, element by element. Eleven elements and
  four style rules were put to him in one four-question ask; he ticked all of them. Queued,
  not built: it rewrites his prompt's close steps.
- **`/a:` ruled on `450/040`.** He decided `/atelier:` becomes `/a:`; recorded verbatim,
  queued for a later work run. The worktree home stays open.
- **Test note:** one `ccclose` node test (check 15 leg 4) failed in the full run under
  load and passed alone; nothing under `instruments/` changed.

## Open

- `180/260`, the close-out layout, and `450/040`, the `/a:` rename, for later work runs.
- Whether to retitle with the work the run picked: only possible at the principal's next
  typed prompt. Not asked; recorded on `210/710`.
