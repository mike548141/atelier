- [~] (claimed 2026-12-13-1148, wt: atelier-qr-7191-census) 🔎 **Census: every need that more than one atelier tool, instrument,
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
