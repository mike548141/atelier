- [x] 🔎 **Census: every need that more than one atelier tool, instrument,
      hook or skill meets with its own code, ranked by return** `[M][audit]`.
      Mike commissioned it, 2026-12-05 (his words in this section's README).
      Filed 2026-12-05T22:08Z by session bb956ba7.

      **Done means:** a census file under `docs/method/census/` that lists,
      per need, every place that implements it (file and function), how the
      copies differ (a fix one has and the others lack counts most), and a
      ranked plan: which module to build, where it lives, which language,
      and which callers move first. Ranked by return: callers, how often they
      run, and the cost when a copy is wrong (silent wrong billing or a missed
      transcript outranks a cosmetic difference).
      **Scope:** `instruments/`, `tools/`, `.githooks/`, `skills/` (a skill's
      method text counts: two skills restating one method is the same defect),
      and the prompts ccfleet launches. The estate's private repos are read
      too, for copies of an atelier-class need; what is found there is
      described here by class only, and any move into atelier is put to Mike
      first (`450`).
      **Seen at filing, to start from:** starting a Claude session in another
      repo (`020`), reading transcripts (`030`). Likely others to test: git
      worktree handling, the load and memory gate, finding the estate's repos,
      reading the board, front matter and markdown parsing, UTC time stamps.
      **Language:** the instruments are Python and Node. The census says, per
      need, whether one module serves both (one language, the other calling
      it as a command) or the callers move to one language.

      **2026-12-13, census written:**
      `docs/method/census/2026-12-13-1155-repeated-code.md` (queue run
      7191800f, an Opus 5.5 worker, Opus 5.5 orchestrating). Eleven needs
      ranked, eleven smaller ones judged, no code changed. In nine, a lagging
      copy gives a wrong or short answer today. The top five of the plan:
      1. Board claims and flags: `ccclose` passes a session whose claim stamp
         wrapped to a second line; extend `tools/board.py`.
      2. Worktrees: `worktree.py` cuts a branch name at its last slash, and so
         cleared an unmerged worktree; fix there, then share the reading.
      3. Transcripts: a Node module carved from `cctranscript` (`030`).
      4. Starting a session: a Python module carved from `ccfleet` (`020`).
      5. Live sessions: read Claude Code's registry first; `cclive` left out
         three of the seven running.
      ✅ **Closed 2026-12-13 (queue run 7191800f).** The small repairs are filed
      one item each: `050` (close check's claims), `060` (worktrees), `070`
      (transcript folder rules), `080` (live sessions), `090` (git environment),
      `100` (fleet prompts), `110` (code fences) and `120` (machine reading). The
      two new modules stay `020` and `030`, whose wait on this census is over.
      The secret hook's heredoc gap was fixed the same night (`320/1180`). Pin
      judging (need 9) and the estate's repo list (need 11) are left unfiled:
      the first is equal today, the second is inside `080`.
      `review: not warranted`: a measurement; each repair is judged again in its
      own item, where a wrong comparison would show as a failing case.
