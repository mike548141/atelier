- [x] 🔎 **The review drain's close checks how each session it launched closed, not only
      that it ended** `[M][tool][doctrine]`. A hand-up from a private child, found
      2026-11-30 at a weekly drain's close. The drain session reported every launched
      session finished, on its END lines (`rc=0`), its verdict lines and its folds on main.
      Then the principal asked whether the transcripts themselves had been checked, rather
      than relying on exit codes or vanished processes. They had not been, for the review
      passes. Running `ccclose --session <id> --root <repo>` on each one then found that
      `run.md` § *Close* step 1 (*"A session record in each repo touched"*) had been done
      only in the estate root. Four repos had no record of their passes. Nothing in the
      skill or in `ccfleet` makes that check, so it rests on the closing session's memory.
      **Owed:**
      - `run.md` § *Close* gains a step: for every pass and resume in
        `<kit_dir>/logs/*.json`, run `ccclose --session <session_id> --root <its repo>`.
        Fix each ❌ or name it, before the drain's own close. The same applies to any
        other headless session the drain started (brief-writers, work runs).
      - Better as a tool: a `ccfleet close` that walks the drain's logs, runs that check
        per session, and lists each repo touched that has no session record in the
        window (step 1). It prints one table the closing session works through.
      - It pairs with `210/730` item 5 (ccclose does not read ccfleet's END files).
      A change to `run.md` is doctrine, so it earns its own rule-4 pass.

      **First bullet built, 2026-11-30 (queue run 73f853c9):**
      `skills/review/run.md` § *Close* step 6 runs `ccclose --session` for
      every pass, fold and resume, and every other headless session the drain
      started. Cold pass queued at `160/1980`.

      **Second bullet built, 2026-11-30 (queue run 73f853c9):** `ccfleet
      close` walks a kit's logs, runs `ccclose --session` on each session
      one at a time, and prints one table plus every repo with no session
      record; read-only, exit 1 when a session fails. Cold pass queued at
      `160/2000`. **Closed 2026-11-30:** nothing more is owed here; the
      pairing with `210/730` gap 5 is built too.
