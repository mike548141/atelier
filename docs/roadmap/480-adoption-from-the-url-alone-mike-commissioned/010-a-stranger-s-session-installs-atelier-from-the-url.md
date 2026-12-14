- [ ] 🎯 **A stranger's Claude Code session, given only the repo URL, installs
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
      - [x] **Inventory.** List every part an adopter could want (plugin and
            skills, instruments and man pages, the pre-commit hook, the
            instance profile, the user-level onramp, the session-open prompt,
            the statusline, settings and hooks) with, for each: how it is
            installed today, what it needs (OS, Python, Node, `gh`), and
            whether it assumes the author's machine, accounts or estate.
            Mark each core, optional or author-only.
      - [x] **An entry point the session reads first.** Decide where a
            session that is handed the URL looks (README top, a root
            `ADOPT.md`, `CLAUDE.md`) and write it for that session as reader:
            what atelier is in three lines, then "ask the user before each
            step" and the steps. Note the trap: atelier's own `CLAUDE.md` is
            the author's onramp, and a stranger's session must not take its
            rules (commit and push grants, the author's board) as its own.
      - [x] **One guided install.** A skill or script (likely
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
      - [x] **Uninstall.** One documented way back out.

      *Review:* the entry point and guided install change what strangers'
      sessions do on their machines, so they earn a rule-4 cold pass when
      built. Queue it then, not now.

      **Built, 2026-12-14T14:10Z** (worker of the queue run holding the claim).

      - **Entry point: both files, one pointing at the other.** The address
        shows `README.md`, so its first lines send a session to `ADOPT.md`,
        which holds every step, in and out. `CLAUDE.md` has the same pointer for
        a session that opened a clone. `/atelier:session adopt` opens that page
        and holds no step.
      - **Inventory.** The parts table in `ADOPT.md` (8 core, 22 optional, 6
        author-only, counting each tool and hook once) and, per tool,
        `instruments/README.md` § *What each one needs*.
      - **Install and uninstall.** The clone comes first and feeds the plugin,
        the tools and the onramp. `instruments/install` takes names and
        `--remove`. The adopter's `CLAUDE.md` imports
        `skills/session/user-onramp.md`, which says the author's grants are not
        theirs.
      - **Clean-room run, the non-interactive half.** `tools/test_adopt.py` takes
        the commands out of `ADOPT.md` and runs them in a made-up home: in, in
        again, out, then compares. Passed on macOS in bash and zsh, under Python
        3.9 and 3.14, and once on a true clone with the real `claude plugin`
        commands. Left behind: empty folders, two empty keys in `settings.json`,
        Claude Code's own plugin cache.
      - **Found by running it, and fixed.** The commit hook refused every commit
        on a machine with no private word list, and `/atelier:repo hook` did not
        say so. The installer replaced other people's links of the same name,
        and ignored its arguments. `/atelier:repo hook` would have replaced hooks a
        repo already had. An adopter's session following the onramp would have
        taken the author's commit and push grant as its own.

      Commitment: strangers' sessions run these steps on machines the author never sees, and every later session of theirs opens with `user-onramp.md`.
      Worst failure: a stranger's session takes the author's grants as its person's (commits, pushes or installs unasked), or an install or removal step damages files that were theirs.
      Why the floor misses it: the test runs the commands, never a session reading the prose, so wording that a model takes as permission passes every check, and nobody in normal use here is a stranger.

      **Left.**
      - [ ] **The interactive half is unproven.** No live session has been given
            the address, so nobody has seen one ask before each step, or a new
            session load the onramp unprompted. It needs a signed-in Claude Code
            account with none of the author's setup, after this is on `main`. Arranging
            that account is the principal's.
      - [ ] **Linux is unproven** beyond the tests CI runs there, the new one
            included once pushed. Windows under WSL is untried.
      - [ ] **An adopter has no session-open prompt of their own.**
            `/atelier:work run` and `/atelier:session close` run the author's
            text from the clone. Editing it there makes the next update refuse
            to fast-forward.
      - [ ] **`/atelier:repo create` gives Claude leave to commit and push** in
            the repo it makes, through the stamped floor block. `ADOPT.md` warns
            of it; the block has no form for someone who wants to be asked.
      - [ ] **A scaffolded repo's CI follows this repo's `main`.** `ADOPT.md`
            says so; a pinned form for adopters is not offered.
      - [ ] **`ccarchive` writes to a Mac-only iCloud folder by default, on
            Linux too** (`instruments/ccstore.js`). Another worker held that file.
      - [ ] **`cclive` lists the author's claims** to anyone whose clone sits
            beside their repos.
      - [ ] **`ccrepo` shows New Zealand dollars by default.** Documented, not
            changed.
