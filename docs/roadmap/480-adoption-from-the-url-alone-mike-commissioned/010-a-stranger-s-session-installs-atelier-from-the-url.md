- [~] (claimed 2026-12-14-1348, wt: atelier-qr-4817-adopt) 🎯 **A stranger's Claude Code session, given only the repo URL, installs
      atelier with their permission at each step, and their later sessions run
      by it** `[L][build]`. Mike commissioned this, 2026-12-02 (words in this
      section's README). Filed 2026-12-02T09:21Z by session 75ab06e1.

      **Done means:** on a machine and account with nothing of the author's,
      a fresh session told "adopt atelier from
      https://github.com/mike548141/atelier" ends with the plugin installed,
      the instruments it chose on PATH, an instance profile in the adopter's
      own name, and a new session that loads the onramp unprompted. Every
      install step was put to the adopter and could be declined. Nothing in
      their setup names the author.

      **Work owed.**
      - [ ] **Inventory.** List every part an adopter could want (plugin and
            skills, instruments and man pages, the pre-commit hook, the
            instance profile, the user-level onramp, the session-open prompt,
            the statusline, settings and hooks) with, for each: how it is
            installed today, what it needs (OS, Python, Node, `gh`), and
            whether it assumes the author's machine, accounts or estate.
            Mark each core, optional or author-only.
      - [ ] **An entry point the session reads first.** Decide where a
            session that is handed the URL looks (README top, a root
            `ADOPT.md`, `CLAUDE.md`) and write it for that session as reader:
            what atelier is in three lines, then "ask the user before each
            step" and the steps. Note the trap: atelier's own `CLAUDE.md` is
            the author's onramp, and a stranger's session must not take its
            rules (commit and push grants, the author's board) as its own.
      - [ ] **One guided install.** A skill or script (likely
            `/atelier:session adopt` or similar, once the plugin is in) that
            walks the inventory's core and optional parts, asks per part with
            what it does and what it changes, and is idempotent and
            reversible. It fills the instance profile from the adopter's
            answers and writes nothing of the author's.
      - [ ] **Portability fixes the inventory turns up.** Author-only paths,
            macOS-only tools, hard-coded names: fix, make optional, or say
            plainly they are out of scope.
      - [ ] **A clean-room test.** Run the whole journey in a throwaway
            account or container with no author config, record the
            transcript, and treat every question the session had to guess at
            as a defect. Repeat it after changes, ideally as a CI check on the
            non-interactive parts.
      - [ ] **Uninstall.** One documented way back out.

      *Review:* the entry point and guided install change what strangers'
      sessions do on their machines, so they earn a rule-4 cold pass when
      built. Queue it then, not now.
