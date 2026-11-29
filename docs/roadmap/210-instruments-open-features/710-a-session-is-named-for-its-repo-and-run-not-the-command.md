- [x] **A session is named for its repo and run, not for the command that
      started it.** The principal, 2026-11-29, verbatim: *"When I run a session
      using /atelier:work run they all end up with the same tab name in vscode
      which makes the session hard to distibguish. Can we do something so it
      better reflects the work done in the session rather than the command to
      start the work. In particular I dont want the work Atelier on all of
      them because it makes me think of the repo rather than the command /
      skill name"*. Measured the same day (Claude Code 2.1.332): an unnamed
      session takes a generated title from its first prompt, and every run's
      first prompt expands to the same skill text, so `cclive` showed four live
      runs titled "Atelier work plan", "Atelier:work plan", "Atelier work plan
      command" and "Atelier work session runner". Only `SessionStart` and
      `UserPromptSubmit` hooks can set a title (`hookSpecificOutput.sessionTitle`);
      no hook, tool or command lets a session rename itself mid-turn.
      *(claimed 2026-11-29 UTC, session 7e1d3266, inline, worktree titlehook)*
      **Done 2026-11-29.** `tools/titlehook.py`, wired user-level beside
      `idhook`: an `/atelier:<subject> <action>` prompt that says what the
      session is for titles it `<messaging name> · <run>[: <typed brief>]`,
      e.g. `epl-estate-9d · queue run`. A title set by hand is never replaced.
      Proved in a fresh headless session: the transcript recorded the hook's
      custom title for a slash-command prompt.
      **Open:** a title that names the work the run *picked* (its claimed
      items) can only land at the principal's next typed prompt, since that is
      the next moment a hook may set it; the run itself cannot. Put to him
      2026-11-29 whether that later retitle is worth building.
