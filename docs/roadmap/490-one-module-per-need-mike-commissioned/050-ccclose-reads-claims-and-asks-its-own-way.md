- [x] 🔎 **`ccclose` passes a session that still holds a claim when the claim's stamp wrapped to the item's second line, and counts 🎯 its own way** `[S][tool]`.
      Found 2026-12-13 by the census of repeated code (queue run 7191800f, `490/010`,
      `docs/method/census/2026-12-13-1155-repeated-code.md`, which holds the runs).
      *Need 1.* `checkClaims` reads one physical line; `cclive`'s `parseClaims`
      follows the wrap (`010/170`'s fix) and `ccclose` can already load it. A
      false pass at close leaves a claim that blocks everyone else. Its 🎯 count
      reads the flag anywhere on the line, so a title that names the glyph counts
      (the reading `130/040` corrected in `board.py` and `pointerscan`).
      **Done means:** a wrapped claim of the session's own fails the close; the
      🎯 count `ccclose` and `ccopen` print equals `board.py`'s on atelier's
      board; both held by tests. A JSON reading from `board.py` is the longer
      fix and is not needed for this one.

      ✅ **Done 2026-12-13 (queue run 7191800f, Opus 5.5):** `checkClaims` reads a
      claim's whole paragraph through `cclive`'s `claimHeads` (split out of
      `parseClaims`, so the wrap rule has one owner), and takes the session from
      the state line or from inside the `(claimed …)` stamp; a session named in
      passing after the bracket is not the claimant. The 🎯 reading now follows
      `pointerscan`'s state flags (the symbols before the title's first word), in
      one function `ccopen` shares. A test runs both languages over the same
      lines. `ccopen` and the board's index both say 126 waiting on this board.
      review: not warranted (two reports' readings, each held by a test against
      its owner's rule).
