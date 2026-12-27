- [x] 🔎 **Hand-up: a cross-estate question gets answered from one repo's
      tree, and "it does not exist" goes back to the principal**
      `[S][doctrine]`. Handed up by a private child's orchestrated queue run
      on 2026-10-17, under `PROPAGATION.md` § *Pointing up*. **Evidence, as
      the child records it** (its own item carries the full incident): the
      principal asked whether an issue he had raised was captured for future
      sessions. A session ran `grep` over `docs/` in its own repo, found
      nothing, and told him the issue existed nowhere and that he should
      re-supply it. It was in fact tracked in a sibling repo's board, and the
      original words sat in that sibling's session transcripts (a broader
      `grep` over the transcript store found them in seconds). The session
      then called it "not lost, just not in the repo", and the principal
      rejected that framing: a record no session will ever look in is lost,
      and downgrading the loss removes the reason to build a remedy.
      **The gap — three parts, none of them a single repo's to fix:**
      1. **No cross-repo findability convention.** An item filed in the right
         repo is invisible from the wrong one, so an estate-wide question is
         answered from one tree with false confidence.
      2. **No rule against a negative wider than its search.** "Not in this
         repo's `docs/`" and "nowhere" are different claims; doctrine and
         memory cover "never generalise a negative from a sample", but not
         the scope of a *where* search specifically.
      3. **Capture at the moment of speaking.** A requirement, issue or
         correction the principal states is written to a findable record in
         the same session, not left in a transcript, which is unsearchable in
         practice and impermanent by design.
      Shapes the child can name but has not evidenced: an estate-wide search
      helper (boards plus records across the operator's repos) cited in the
      toolbox; a line in the ask doctrine that an "it does not exist" answer
      states its search scope. Whether any becomes doctrine, and in which
      shape, is for the ruling round.
      🔎 **Verified at HEAD 2026-10-16** (1501 UTC queue run, a read-only
      Sonnet worker): ✅ confirmed, three gaps (incident child-side). No
      cross-repo findability convention, no rule on the scope of a *where*
      negative, no capture-at-speaking rule; `cctranscript --search` exists
      but is transcripts only. The "doctrine covers never generalise a
      negative" aside is not in atelier's docs. Overlaps `320/230`, `320/220`.
      🧩 2026-12-14 (queue run 4817868d): parts 2 and 3 are written. `EVIDENCE.md` § 18 says
      a "does not exist" answer is never wider than its search and states where it looked;
      `RECORD.md` § *What the principal said arrives three ways* now covers an issue or a
      correction he states in passing, not only a rule. review: not warranted — both bind
      a session's wording and filing, and a miss is seen the next time he asks.
      **Left:** part 1, finding an item from the wrong repo. `cctranscript --search` reads
      every repo's transcripts; nothing reads every repo's board, and that helper is a
      build of its own.
      ✅ **2026-12-27, part 1 built; nothing is owed** (queue run 79165f65).
      `cclive --search <text>` (`instruments/cclive`) lists every board item, in
      every repo under its roots, that holds the text: repo, item, state, title. It
      says how many board files in how many repos it searched and names each repo it
      could not, so "no match" never stands without its scope; with no board
      readable it exits 2. The flag is `--search`, not a new word, because
      `cctranscript` and `ccmail` use it for the same operation. `EVIDENCE.md` § 18
      names it where a session answering "is this recorded?" reads. Not covered, and
      printed on every run: session files, other docs, open branches, unfetched work.
