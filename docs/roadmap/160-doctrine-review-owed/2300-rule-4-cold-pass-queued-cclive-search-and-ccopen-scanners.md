- [ ] ⏳ **Rule-4 cold pass queued: `cclive --search` (`320/640`) and `ccopen`'s *Hook scanners* reading (`030/150`).**
      Authored 2026-12-27 UTC by queue run 79165f65 (Opus 5.6 orchestrating Opus 5.6
      workers), which queues this and neither briefs nor takes it.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* doctrine cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* the search in `instruments/cclive` and the eleventh read
      in `instruments/ccopen`, with their tests, man pages and design notes: the commits
      that close `320/640` and `030/150`.
      *Intent record:* the two items, and the bar's three answers here.
      - What rests on it: a session telling the principal that something is recorded
        nowhere; a session believing its commits meet the current checks.
      - Worst failure: a false "no match", or a false "current".
      - Why it would not surface: each looks like the true answer. The bar was borderline
        for both, so the pass is owed (`REVIEW.md`: a borderline result counts as owed).
      - **Brief WRITTEN 2027-01-02 UTC, review NOT run; waiting on the principal's approval of the
        review tier:**
        [`2027-01-02-1120-cclive-search-and-ccopen-hook-scanners-cold.md`](../../reviews/2027-01-02-1120-cclive-search-and-ccopen-hook-scanners-cold.md),
        finding prefix `SN`. It judges both readings as they stand at `c91cc9a0`. Its held-back
        sibling is user-local, outside the repo, every worktree and every scratchpad. Written by
        headless Opus 5.6 brief-writer `16c4c568`, started by a fleet health sweep (orchestrator
        session c569bb71-4321-4a72-949f-63b12b8cb34e). Neither may run it, nor may queue run
        `79165f65` or its workers.
        - It names the reviewer's effort as `high` and gives the command that reads it back from
          the reviewer's transcript. A verdict at any other effort is not accepted.
        - `160/1290`'s repairs to `cclive` are outside it, as are the ten other reads of `ccopen`
          (`160/1720`, `160/1780`).
      - **Review bar:** borderline · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: cclive --search and ccopen's hook reading
        - Commitment: he is told that something is recorded nowhere
        - Worst failure: a false no match
        - Why the floor misses it: it looks like the true answer
        - Unclear, so it runs: whether a reader would search another way and find it
