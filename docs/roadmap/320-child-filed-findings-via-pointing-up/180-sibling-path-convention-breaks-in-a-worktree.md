- [x] **REPORT — the `../<sibling>` path convention every child inherits
      resolves only from a main checkout, so it breaks in the worktree the
      concurrency doctrine tells sessions to take by default — and the house's
      own drift-check instruction is one of the things that breaks**
      `[M][tools]` — filed from a private child, 2026-09-06, via § *Pointing
      up*. Reproduced here in a clean probe before filing.

      ## Reproduced, with a control that was checked rather than assumed

      A throwaway repo with a **real sibling directory on disk**, one file
      containing one relative reference to a file in that sibling, committed;
      then `git worktree add` elsewhere and the same scanner run twice.

      - from the **main checkout** — clean, the reference resolves;
      - from the **worktree** — one finding, the reference "does not exist";
      - the two copies of the file are **byte-identical** (`diff` clean).

      Same tool, same content, opposite verdict. The control is stated because
      [`320/010`](010-pathscan-reds-on-three-shapes-that-are-never-real.md)
      records an invalid control on this exact scanner — a probe repo with no
      sibling present, where the red was the probe's artefact. Here the sibling
      exists and the main-checkout run proves it.

      The reporting child measured the same thing in its own tree first: the
      same scan returning **8** findings from its primary checkout and **10**
      from a worktree, 2026-08-23, the two extra both `../atelier/…`
      references. Re-confirmed 2026-09-06 at its current content — the same two
      references are still red from a worktree and clean from the primary
      checkout.

      ## The noise is the small half — an instruction fails silently

      The canonical floor region's **Source & drift** bullet tells every child
      to run `git -C "<atelier-path>" log --oneline <SHA>..HEAD` at session
      start, and § *The standard child doctrine block* names the
      sibling-relative form as the house shape for that path. Run from a
      worktree, that command **fails** instead of printing nothing. Verified in
      the reporting child, 2026-09-06:

      - from a worktree: exit 128, `fatal: cannot change to '../atelier': No
        such file or directory` — **on stderr, with stdout empty**;
      - from the primary checkout: exit 0, one commit line.

      🛑 **A session that reads empty stdout as "no output, no drift" concludes
      the house doctrine is current when it has not checked at all.** That is a
      silent pass in the one check that keeps an inlined floor honest — and the
      floor it is meant to keep honest is the one item
      [`160`](160-stampscan-cannot-stamp-across-a-repo-boundary.md) reports
      cannot be stamped. The two failures compound: nothing mechanically
      compares a child's floor to its source, and the manual check that would
      have caught it fails open in the environment doctrine prefers.

      ⚠️ **The ratio gets worse the more the house rule is followed.** Every
      session that takes a worktree — the default for write-heavy work — adds
      phantom findings to a warn-only check, which is how a check stops being
      read.

      ## It is a class, not a scanner bug

      Every tool that resolves a sibling path inherits it.
      [`210/110`](../210-instruments-open-features/110-pins-py-enumerates-cwd-relative-and-lies-from-a-worktree.md)
      is the same shape one level up — an instrument enumerating from the
      caller's working directory and reporting a wrong denominator from a
      worktree, silently. That item's fix is per-tool. This one asks for the
      convention, because a per-tool fix leaves the next tool to rediscover it.

      ## Options, unranked — the trade is real

      - **Resolve `../<sibling>` against the repo's MAIN worktree.**
        `git rev-parse --git-common-dir` names the main checkout's git
        directory from inside any worktree, so its parent is where the siblings
        live. One shared resolution helper fixes every tool at once. **But it
        fixes the scanners only** — the onramp command above is still broken
        unless it is re-keyed too, and that is the half that fails silently.
      - **Resolve siblings through a configured value** — a git config entry or
        environment variable, the way the floor already locates atelier's tools
        from anywhere. This mechanism exists and works from a worktree, and it
        is the only option that fixes the *instruction* as well as the checks.
      - **Place worktrees beside the primary checkout** rather than in a
        central worktrees directory, so the relative path keeps resolving.
        Cheap and needs no code, but it scatters worktrees through the estate
        root and it is a convention nothing enforces.

      Consideration and remediation are atelier's; the reporting child stops at
      this report.

      - 2026-11-09 — ✅ **Tools half done; the instruction half is still open.**
        `tools/estate.py` is the shared helper this item asked for:
        `main_checkout` finds the main checkout from any linked worktree through
        `git rev-parse --git-common-dir`, and `landings` reads a path that leaves
        the repo the way the main checkout would. `pathscan` and `linkscan` use
        it, and the private twins in `pins.py` and `floorfleet.py` now call it.
        `pathscan` resolves `../<sibling>` from a worktree as it does from the
        main checkout; `linkscan` gives the same `outside-root` verdict, so an
        allow marker scoped to that rule holds in both. `tools/test_estate.py`
        drives both with a real `git worktree add` on a fixture and fails without
        the fix (7 of its tests fail against the previous scanners).
        Probed old against new, one repo at a time: both scanners over 29 child
        main checkouts changed nothing, and in the 4 child worktrees that exist,
        `pathscan` findings only fell (by 1 to 10; exit code unchanged) and
        `linkscan` did not change.
      - 🛑 **Owed, and blocked from here.** The onramp command is what fails
        silently, and none of this touches it: `git -C "<atelier-path>" log
        --oneline <SHA>..HEAD` inside the verbatim floor still exits 128 from a
        worktree. It wants the setting-based form (`ATELIER_ESTATE_ROOT`, or a
        command keyed to it) in the canonical floor, then each child's next pin
        carries it. That edit is a floor change and is not made here. Until it
        lands, this item stays open. See `320/660` for the setting and the
        children's own references.
      - 2026-11-16 — ✅ **Instruction half done; the item is closed.** The
        canonical floor's **Source & drift** bullet (`PROPAGATION.md`, stamped
        byte-identical in `docs/build/templates/CLAUDE.md`) now finds the
        parent through the hooks' tools setting, `ATELIER_TOOLS` or else
        `hooks.atelierTools`, then fetches and logs as before. That setting
        names atelier itself, is absolute in every child measured (`320/660`),
        and lives in the config every worktree of the child shares.
        `ATELIER_ESTATE_ROOT` was not used: it names the folder, not atelier,
        and unset (the default) it would need a `../` fallback, the thing that
        broke. With no setting the path is `/` and git fails on stderr with a
        non-zero exit, so the check cannot read as current. Point 4 of
        § *The mechanism* and `create-repo`'s stamp check carry the same form.
        `tools/test_estate.py` runs the command as the floor prints it, from a
        real main checkout and a linked worktree: drift prints from both, no
        drift is empty and exit 0, and no setting fails loudly (two of the three
        fail against the old text). Each child takes it at its next pin bump;
        the children's own `../atelier` references stay with `320/660`.
      🔒 CLAIMED 2026-11-16T11:22Z (claimed 2026-11-16-1122, wt: qr-78ca-record) by queue-run
      session 78ca9153 (Opus 5.5, principal-opened).
      - Noted 2026-12-20 (`160/1360` SB8, under 420/060): one part of this item's symptom
        is not closed. A token naming an ignored, untracked path present only in the main
        checkout (`.claude/worktrees/`) still resolves there and not from a worktree, so
        the two disagree over byte-identical files. It is not a `..` token; `estate.py`'s
        stated residual now names it.
