- [x] **ccarchive: bring back a schedule, as a real calendar schedule, not
      a run at every login** (Mike, 2026-10-05, mid-run, after `210/190` removed
      the installer)

      His words: *"--install-schedule option should not be adding it to login
      items. As I said in the prior session that makes not sense as it is not a
      schedule, it is event based. We should fix that feature so it sets up an
      actual schedule - whatever is suitable on macOS for managing runnign
      scheduled software. I don't know if macOS has something better than cron
      perhaps?"*

      **What the removed installer did:** a launchd agent with `RunAtLoad` (run
      at every login) and `StartInterval` 86400 (every 24 h counted from load).
      The login run is the event-based part he objects to.

      **Researched at filing:** launchd is macOS's own scheduler and Apple's
      replacement for cron. A `StartCalendarInterval` agent runs at a clock time
      and, unlike cron, runs once on the next wake if the Mac slept through it.
      Cron on current macOS is unreliable and needs Full Disk Access. Any
      launchd agent, scheduled or not, is listed under System Settings → Login
      Items → *Allow in the Background*, the allowlist of background jobs, not
      *Open at Login*. So a calendar schedule still shows there, named after
      the program it starts.

      **Conflict to settle before building:** Mike's standing machine-local
      rule since 2026-10-03 is no launchd agent whose program is an interpreter
      running a script. ccarchive is `node` running a script, and `210/190`
      removed the installer on that rule.

      **Mike's ruling, verbatim (2026-10-05):** *"For my install we will keep it
      manual. For re-developing the code in ccarchive --install-schedule
      feature that should use launchd's calendar timer on macOS as you
      described. On ccarchive on Linux we should use whatever is suitable for
      Linux scheduling, again not sure if it has something better than cron"*.
      So: the conflict is settled by his own machine staying manual. The tool
      regains `--install-schedule` for other installs: launchd
      `StartCalendarInterval` on macOS, with no run at login, and the
      Linux-native equivalent on Linux, which is a systemd user timer with
      `OnCalendar` and `Persistent=true`. That catches up a missed run the way
      launchd does after sleep.

      ✅ **Built and merged 2026-10-05, merge `eade807`** (`72e0093`).
      `--install-schedule [--at HH:MM]`, `--schedule-status` and
      `--uninstall-schedule` are back. macOS uses a `StartCalendarInterval`
      agent with no `RunAtLoad`, `StartInterval` or `KeepAlive`. Linux uses a
      systemd user timer with `Persistent=true`, and prints a cron line where
      no user manager exists. Uninstall also removes an old-style login plist.
      Every scheduler call goes through one seam that the tests hold shut,
      guarded by decoy binaries. No real scheduler ran, and the owner's
      LaunchAgents were checked clean after the merge. Review widened into
      `⏳ 160/670`. Record:
      [`2026-10-04-2329-ccarchive-hardening.md`](../../sessions/2026-10-04-2329-ccarchive-hardening.md).

      🛑 **2027-01-02, his words again:** *"ccarchive runs on schedule and or timers but not user login
      event for fuck sake. The only event I can imagine ccarchive would relate to would be when a
      session is closed"*. The `Persistent=true` named above was this item's choice and not his, and on
      Linux it did run at login after a missed slot; it is gone (`115/580` item 9). **Never ask him
      about logins and `ccarchive` again.** The session-close event is a thought of his, not a
      commission.
