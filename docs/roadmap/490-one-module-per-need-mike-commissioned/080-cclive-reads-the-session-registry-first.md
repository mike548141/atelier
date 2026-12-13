- [x] 🔎 **`cclive` cannot see an open session that is waiting for its principal: it left out three of seven running** `[S][tool]`.
      Found 2026-12-13 by the census of repeated code (queue run 7191800f, `490/010`,
      `docs/method/census/2026-12-13-1155-repeated-code.md`, which holds the runs).
      *Need 5.* It counts a session live when its transcript was written in the
      last ten minutes. Claude Code keeps its own registry of running sessions,
      which `cclimitwatch` and two hooks already read. `ccopen` and `ccclose` take
      their answer from `cclive`, so all three can say nobody else is here when
      somebody is, which is how two sessions end up in one tree.
      Beside it (*needs 1 and 11*): `cclive` needs a mainline called main or
      master, and does not look inside a folder that groups repos though
      `tools/estate.py`'s setting says to.
      **Done means:** a registered session whose process is alive is listed, with
      its quiet time said; file times still find subagents; an unreadable or
      changed registry falls back to today's reading and says so; any default
      branch and grouped repos are read; tests for each.
      Note 2026-12-13 (queue run 7191800f): built. `cclive` now reads Claude Code's
      registry of running sessions first (`readRegistry`, `collectLive`): a session
      whose process is alive is listed, as quiet with its quiet time when its
      transcript is old; a pid that began after the session registered is left out;
      file times still run, so subagents and unregistered sessions are found. A
      missing, unreadable or changed-shape registry falls back to file times and
      says so on a `registry` line, in `ccopen`'s live line and in `ccclose`'s list.
      `ccopen` and `ccclose` take it through `collectLive` and leave out the session
      they are for. The default branch is read as the mainline (origin/HEAD's
      target, else main or master, else the checkout's branch), and a grouped root
      is walked one level when the estate setting is on. The Node reading is a copy
      of `cclimitwatch`'s Python `registry()` and of `estate.root_setting`; a test
      holds each to the same fields. Left: `cclimitwatch`, `idhook` and `titlehook`
      still read the registry in Python each their own way (`idhook` and
      `cclimitwatch` both hold a `pid_alive`): one Python reader is a separate repair,
      and the Node copy would then call it. `ccclose`'s `readProcs` and `ccfleet`'s
      `live_session` use other evidence and are untouched.
      ✅ **Landed 2026-12-13.** Run for real it listed all seven registered
      sessions, the three it used to leave out among them.
      review: not warranted (it only adds sessions to what file times found, and
      says so when the registry could not be used; the worst failure is a closed
      session listed for a moment, which a look settles).
