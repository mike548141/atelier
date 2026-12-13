- [~] (claimed 2026-12-13-1247, wt: atelier-qr-7191-registry) 🔎 **`cclive` cannot see an open session that is waiting for its principal: it left out three of seven running** `[S][tool]`.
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
