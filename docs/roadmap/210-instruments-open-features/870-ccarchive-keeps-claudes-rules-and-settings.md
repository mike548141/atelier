- [ ] **`ccarchive` keeps Claude's rules and settings, not only its conversations and memory** `[M][tool]`. The principal, 2027-01-02, verbatim:

      > I am thinking that ccarchive could expand its scope to include things like claude
      > rules and memories.

      **Where it stands, read in the tool's own header 2027-01-02.** Each project's memory
      files and the prompt history are already kept. Nothing keeps the rest of what makes a
      machine's Claude work the way its owner set it up: the user-level `CLAUDE.md` and any
      file it imports, `settings.json`, and personal skills, hooks, agents and commands.

      **Two needs, not to be confused.** Losing a laptop needs a saved copy, which is this
      item. Working the same way from a second laptop needs the current version on both,
      kept in step, which an archive does not give. That half is `240/010`.

      **Do:**
      - List the user-level files by name, as the tool's allowlist does today. An unknown
        file is left out and the report says so.
      - Keep earlier versions, as memory notes do now.
      - Leave out keys, tokens and sign-in files by name, and scan what is kept: settings
        can hold a secret in an environment value.
      - A link that points into a repo is recorded as a link. The repo keeps the content.
      - Prove a restore into an empty folder, by hash.

      Encryption comes first, as for `210/860`: personal rules can hold more private matter
      than a transcript does.
