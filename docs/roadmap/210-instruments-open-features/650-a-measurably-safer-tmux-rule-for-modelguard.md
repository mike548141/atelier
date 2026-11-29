- [x] 🔧 **Look for a measurably safer way for `modelguard` to catch a model-less `claude`
      started inside tmux or screen, without refusing harmless commands (the `DP1` leftover of
      `210/630`).** `210/630` kept tmux's options from swallowing the command and denied the
      seven reviewed shapes again, but did not build the counsel's "any `claude` word after a
      tmux run or send subcommand is a launch", since that refuses `tmux new -d docker logs
      claude` and `tmux send-keys 'cd claude' Enter`. What passes: a bare `claude` word after a
      runner the hook does not know. The risk is a session started on the default model rather
      than a named one (cost and tier), not data loss. Assess first, then build only an option
      that is measurably safer and still lets the job get done; report the measure.
      💬 **His answer, 2026-11-26 ~03:20 UTC (session 5e236e34, `atelier-cd`, AskUserQuestion;
      an answer, not a ruling)**, verbatim: *"With (1) I'm ok with these commands and I
      understand that they carry a risk of data loss etc if the wrong commands are used. If
      there are ways to do this in a way that is measurably safer whilst still be effective
      (i.e. the job gets done well) then I am interested in making those changes. But I am not
      blocking these kinds of commands if there is not a better option."*
      Not on the drain's path: after the 2026-11-29 drain, normal priority.
      **DONE 2026-11-29** (headless Opus work run a8aa51a3, `atelier-50`). *Assessed:* the
      rejected rule ("any `claude` after a tmux run subcommand") is the only way to catch
      every unknown runner, and refuses the two harmless shapes above. What actually
      passed was a bare `claude` after a runner `modelguard` did not know; probed, **20 of
      20** such shapes passed, among them `byobu new -d claude -p x`, `dtach -c sock
      claude` (the docstring wrongly said `dtach` and `abduco` were denied), `script -q
      /dev/null claude` and `zellij run -- claude`. *Built:* the runners are read for the
      command they start: `byobu` as the tmux or screen it fronts, `zellij run` and
      `zellij action new-pane`, `script` (after its typescript file, or `-c`'s value),
      `dtach` and `abduco` past their socket or name (attach modes run nothing), and
      `reattach-to-user-namespace`. *The measure:* the 20 shapes now deny; the two
      harmless shapes and every attach form still pass; over **115,320** distinct real
      Bash commands naming `claude` in this machine's transcripts, old and new
      `modelguard` agree on **every one** (0 changed). Pinned in
      `tools/test_modelguard.py` (BYPASSES and NAMED). Still unseen, stated in the
      docstring: a bare `claude` after a runner not named there (`mosh host claude`).
      Cold pass queued as `160/1960`.
