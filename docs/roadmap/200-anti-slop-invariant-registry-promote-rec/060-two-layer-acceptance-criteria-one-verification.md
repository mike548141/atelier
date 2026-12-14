- [x] **Two-layer acceptance criteria, one verification pass.** (Build item —
      waits on the 🎯 rulings above; the mining record's "how the registry
      would be checked" section holds the proposal.) Per-change
      criteria (task-specific) + the invariant catalogue (loaded automatically)
      assemble into ONE checklist a verifier runs. The author need not remember
      the org rule — the catalogue enforces it unasked. Invariants are
      declarative rules with conditions (path globs, exemptions), e.g. "writes
      to `users` must go through the repository; exempt migrations; glob
      `src/**/*.go`".

      **Built 2026-12-14** (queue run, an Opus 5.5 worker), with `080`'s open half.
      `tools/checklist.py` prints one list: V1 to V7 read from `REVIEW.md`, the
      lines the repo under review adds, and the brief's own claims and re-run
      sections. It is a script because three things here are work prose does
      not do: picking a repo's lines by the paths a commit changed, refusing a
      malformed declaration, and failing when `REVIEW.md`'s list stops parsing.
      An invariant is a `checklist` entry in `.atelier-floor.json`: `rule`,
      `why`, `paths`, `exempt`.
      **The build's choices, not the principal's:** the script, the file, the
      key names, and that a brief's section is found by its heading's words.
      **Measured:** every brief in this repo dated after 2026-11-09 reads (73
      of 73); most older ones used other headings and exit 2.
      **Not done:** atelier declares no line of its own, since no
      repo-specific rule was grounded for one, so no real declaration has run.

      Closed 2026-12-14. Its cold pass, with `080`'s, is queued as `160/2190`.

      Commitment: each cold reviewer's checklist, in every repo, is the one this script
      prints.

      Worst failure: a line that should have run is left out, and the review reads as
      complete.

      Why the floor misses it: the tests hold the parse of `REVIEW.md`, the globs and the
      refusals, and a line left out is printed with its globs; a wrong glob that its reader
      does not question, or a local line whose words loosen a shared one, shows nowhere.
