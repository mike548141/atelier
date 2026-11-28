- [x] ✅ 🔎 **`ccclose` counts a resumed session's own MCP server as live launched work, so
      the close reads ❌ over a process the session did not start** `[S][tool]`. Found
      2026-11-27 by session a2097e54 (`atelier-b2`) at its close. *Launched work finished*
      reported `live process: pid … · Python …/instruments/browser-fetch/server.py`, "carries
      this session's id; stop it by its pid". It is a direct child of the session's own
      `claude` process: the harness started it as an MCP server. Two conditions in the
      helper exclusion (`instruments/ccclose`, the `helper` set) both miss it:
      1. *Started before the first prompt*: the session was resumed after an editor crash,
         so its harness process and helpers started ~11 h after the transcript's first
         prompt, which is the time the test compares against.
      2. *Named as MCP* (`MCP_CMD`): the server's command line is `Python …/server.py`, with
         no `mcp` word in its first four argv words.
      **Owed:** judge "early" against the current harness process's own start, not the
      transcript's first prompt (a resumed session has a new harness), or read the
      harness's MCP config for its server commands; a test with a resumed session's
      timings. Until then the line is named at close, not fixed by killing the server.
      **Not fixed in passing:** filed under `CLAUDE.md`'s rule that a tool defect is
      reported first.
      **2026-11-28 done:** chose the first route (the harness's own start), the smaller one.
      In `instruments/ccclose` leg 1, "early" is now judged against the later of the
      transcript's first prompt and the helper's own parent's start (+10 s slack), so a
      resumed session's new harness and the servers it starts just after it are excluded
      whatever their command line; an ordinary session is unchanged (first prompt is the
      later). `MCP_CMD` is left as it was. A process the session launched later is still
      reported. Test added in `instruments/ccclose.test.js`; `instruments/ccclose.design.md`
      leg 1 updated. The second route (reading the harness's MCP config) was not needed.
      review: not warranted — the exclusion widens only to the first ten seconds of
      the harness process's own life, the same slack the old test gave the first
      prompt; a resumed session can launch nothing in that window, because a launch
      needs a prompt turn that the new harness has not yet run. An ordinary session's
      reading is unchanged, and the new test reds if a later launch is ever excluded.
