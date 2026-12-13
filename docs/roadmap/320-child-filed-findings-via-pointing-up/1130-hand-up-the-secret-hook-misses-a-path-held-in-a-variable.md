- [x] **Hand-up: `secretguard.py` lets a secret file be printed when its path is held in a shell variable, and the common loop form is one of the misses.** Reported 2026-12-12 by a private child <!-- wrapscan:allow: a state line carries the whole state in one line so the index reads true -->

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

      ✅ **Done 2026-12-13 (queue run 7191800f, an Opus 5.5 worker, Opus 5.5
      orchestrating):** `tools/secretguard.py` now judges a path held in a
      variable on the values the same command gave it: plain assignments,
      `for` lists with a glob taken as its text, values that hold earlier
      variables, and the `%` and `#` trims. All five rows are refused. A loop
      that counts, lists, copies, digests or names the files still passes. A
      later plain value replaces an earlier one; a value set inside `if`,
      `case`, a loop or after `&&` is judged beside it. Past 50,000 characters
      of expanded text a variable is not judged, as before.

      **Measured.** Old and new were run over 14 days of real Bash calls on
      one machine: 54,796 calls, 15 refused by each, no verdict changed and no
      error. About 9,700 of the commands had a variable to judge. Because no
      real command hit, the resolver was also checked with a stand-in pattern
      (`*.md` called secret): 40 of 1,641 added hits were read, and all 40 gave
      the variable's true value; 39 were file reads and one a search pattern.
      Time per call, 60 runs each on a loaded machine: median 206 ms before,
      212 ms after, nearly all of it interpreter start.

      **Not caught, and said so in the docstring:** `while read`, command
      substitution, `eval`, arrays, `+=`, a function's `$1`. A loop that tests
      the name and skips the secret one is refused, because tests are not
      followed.

      🔎 **Found beside it, not fixed here:** a `|` inside quotes splits the
      stage, so `grep -E 'A|B' /x/a.env` passes, with the path written out or
      in a variable. It was so before this change. The replay held a real
      loop of that shape over two `*.env` files, which may be the read this
      item reports; it still passes.
      The review is `160/2090`, with `320/1180`, which closed the gap above.
