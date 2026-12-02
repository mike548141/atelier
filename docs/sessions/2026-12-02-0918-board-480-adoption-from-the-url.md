# 2026-12-02 09:18 UTC — board `480/010`: adopt atelier from the repo URL alone

**Session:** `75ab06e1` (messaging name `atelier-90`), Claude Opus 5.5, interactive, opened by
the principal. No Fable model; no review was run.

## What was done

- **Filed a new section, `480`,** with the principal's commission recorded verbatim: a
  stranger's ordinary Claude Code session, handed only the public repo URL, asks the adopter's
  permission to install what atelier needs and then runs their sessions by it.
- **Filed `480/010`** with a done-test and six steps: inventory of every installable part,
  an entry point written for the session that is handed the URL, one guided install that asks
  per part, portability fixes, a clean-room test on a machine with nothing of the author's,
  and an uninstall. Grounded in the README's current install section and `instruments/install`:
  today the plugin, instruments, hook, instance profile and onramp each install by a
  different route.

## Decisions and caveats

- Placed as its own section, not under `260` (sharing), because the principal commissioned it
  as a goal of its own; `260/010` and `260/020` are cross-referenced.
- One trap named in the item: atelier's own `CLAUDE.md` is the author's onramp, so a
  stranger's session reading the repo must not take its grants as its own.
- Its cold pass is owed when the entry point and guided install are built, not now.
