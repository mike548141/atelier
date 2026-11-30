- [~] **Analyse how sessions use the memory store, measure whether it changes
      behaviour, and propose what should meet the need instead** `[L][doctrine]`.
      Mike commissioned this, 2026-11-30 (words in this section's README).

      **His framing, same day, verbatim** (on being told any cleanup is shown
      to him first): *"agreed. There is probably still a use case for
      memories as Anthropic created it for but I think we are misusing it"*.
      So the question is not whether to drop the store. It is what the store is
      designed for, how the house's use has drifted from that, and how to bring
      it back. Step 1 starts from Anthropic's own account of the feature, read
      from its documentation and not from memory.

      **What the house already says.** `RECORD.md` § *Record and close*:
      *"Nothing reusable is left only in the person's memory store, which no
      future session of the repo will read."* `AUTONOMY.md`: *"Encode the
      policy, don't just remember it"*; a rule that lives only in a session's
      memory *"protects nothing"*. `GUARDS.md` § *A rule with no home is not a
      rule*: name the surface a future session reads a lesson on. So the doctrine already distrusts memory as a
      home for rules. Yet sessions keep writing memories as the place a
      lesson goes, often citing them as "homed".

      **First evidence, from the filing session, not yet a diagnosis.**
      - Scale, counted 2026-11-30: 965 memory files across 48 project folders
        on the principal's machine; one project holds 159. Its index went
        over the harness's load limit that day, so the newest entry was cut
        off and never loaded. The session then shortened 100-odd index hooks
        by a script to fit. Every shortening changes what a later session
        reads, and nobody reviewed it.
      - One case, same day: during a review drain the principal corrected the
        session's pacing ("stay healthy" weighs as much as "don't ease off").
        The session wrote a memory restating a rule that its estate's rulings
        file **already held**. The rule was in force, and the session broke it
        anyway, twice. The memory added no protection. Its wording ("two heat
        readings at 60 or more") also read backwards to the principal: the
        number is a CPU speed cap, where higher means cooler. That is the
        "mis-interpret" risk he names, shown in one line.
      - The pattern he describes, "we endlessly create memories and then do
        the same thing again", is a claim to test against transcripts, not to
        assume.

      **Work owed.**
      - [ ] **Use case.** What is a memory meant to do that the repo record,
            onramps, rulings files, skills and gates do not? List the real
            needs (for example the principal's personal preferences across
            repos, a cross-repo fact, a lesson learned mid-session), and say
            which have a better home already.
      - [ ] **Transcript study.** Over a sample of past sessions in several
            repos, find each memory write. For each one, check later sessions:
            was it loaded? Was it acted on? Was the same mistake made again
            after it existed? Did it contradict or duplicate a record, a
            rulings file or the principal's own words? Has it gone stale? Give
            counts, with the method stated.
      - [ ] **Audit the stores.** Classify every memory: duplicates a record
            or rule, stale, contradicts a source, paraphrases the principal
            (drift risk), or unique and still true. Read-only: delete nothing
            in this step.
      - [ ] **Impact analysis.** Risks, issues, benefits and costs of each
            option. Options to consider include: keep it but narrow it to
            personal preferences only; memory as a pointer only, never as the
            rule itself; move rules into gates, hooks and onramps, and stop
            writing memories for lessons; scheduled expiry or review; turn the
            store off.
      - [ ] **Recommend** an option for the principal's ruling (an ask with
            options, pros and cons, and a recommendation). Any cleanup of
            existing memories is a bulk deletion from a record store, so it is
            shown to him first (the floor).

      *Review:* the finished analysis and recommendation are a doctrine
      change, so they earn a rule-4 cold pass. Queue it when the analysis
      lands, not now.

      🔒 CLAIMED 2026-11-30T11:32Z (claimed 2026-11-30-1132, wt: atelier-qr-73f8-memory-store) by
      queue run 73f853c9: steps 1-4 (use case, transcript study, audit, impact); recommendation to follow.
