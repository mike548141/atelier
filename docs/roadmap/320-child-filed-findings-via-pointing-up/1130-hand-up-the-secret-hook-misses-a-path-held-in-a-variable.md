- [~] (claimed 2026-12-13-1127, wt: atelier-qr-7191-secret) **Hand-up: `secretguard.py` lets a secret file be printed when its path is held in a shell variable, and the common loop form is one of the misses.** Reported 2026-12-12 by a private child <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing up*.

      **What happened.** A review agent read two `*.env` files in a loop and
      the hook let it through; the same read with the path written out was
      refused. The agent disclosed it and reports no secret printed.

      **Reproduced** at `54d20746` by feeding the hook's own JSON payload
      dummy paths (no file existed, nothing was read):

      | Command | Verdict |
      |---|---|
      | `cat /x/a.env` | refused |
      | `for f in a b; do cat /x/$f.env; done` | refused |
      | `for f in /x/*.env; do cat "$f"; done` | **allowed** |
      | `D=/x/a.env; cat "$D"` | **allowed** |
      | `F=a.env; cat /x/$F` | **allowed** |

      **Why.** The hook judges each pipeline stage on its own text, and the
      secret name sits in an earlier stage (the assignment or the `for` list).
      The docstring calls the hook a seatbelt and names `python -c` as not
      caught; it does not name this. Unlike `python -c`, a loop over files is
      an ordinary reflex, which is what the hook exists to stop.

      **A possible shape, not a ruling.** Where a printing stage names a
      variable, judge it on the values the same command gave that variable
      (assignments and `for` lists). If it is left as it is, say so in the
      docstring. `320/990` may absorb this hook; the cases above would then
      belong in that guard's tests.
