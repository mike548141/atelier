- [ ] 🎯 **A hand-up from a private child carried the filer's messaging name, which spells
      the private repo's name, into this public repo, and no floor scanner flagged it**
      `[S][guard]`. Found 2026-11-27 by session 9c5fa72c (`atelier-fa`) landing the
      `210/670` filing, which landed with the name replaced by "a child queue run".
      `PROPAGATION.md` § *The route* rule 2 says the reporter never names itself on any
      surface the filing creates. The PR's floor run was green, and the local hook's
      `leakscan` was clean on the item too: the user-local term list does not carry that
      repo's name, and `namescan` reads only a branch and a title, not an item's text.
      The filing's own commits were pushed before landing, so the name was published
      there; a push cannot be retracted. **Owed:** decide where the guard sits:
      (a) the user-local term list gains every private repo's name (and the session
      messaging names built from them), so `leakscan` catches it on every plane that
      holds the list; or (b) `namescan` reads added item text from a child's filing
      for the estate's private repo names, read from the estate's own list. (a) is the
      smaller change; whether the term list is the right home is the owner's of that
      list. Class only here, by rule 2.
      📏 **Measured 2026-12-05 by queue run 3649656e, to size option (a):**
      atelier's own tracked tree already names private children, whole-word,
      on about 1,150 lines in roughly 450 file hits, most of them one name
      used throughout the doctrine's grounding (over 600 lines) and the
      estate root's name (about 200). So adding every private repo name to
      the term list would red the whole tree, and in every child that cites
      a sibling, not just the next hand-up; it would need either a scoped
      allowance per repo or (b). (b) reads only the item text a filing adds,
      so it carries none of that cost. Which to build is the term list
      owner's call, so it goes to the principal at the run's end.
      🔁 **The principal's answer, 2026-12-05 (queue run 3649656e, decision
      device), his words, verbatim:** *"So we have a leakscanner thats
      supposed to stop this and its hasnt because we have 1150 polluted
      lines? And your recommendation is weaken the leakscanner further? I
      think we need to have a look at the design here because what we have
      is clearly not working. Also public repo's can be named as they are
      public. Also I worry about where we have generic names that are a
      commonly used word like shed as you cant simply do a word search, you
      need to read the context the word is used in"*.
      **So the owed work is now a design review, not a pick of (a) or (b):**
      1. Audit the ~1,150 lines: the count was a raw whole-word match, so it
         mixes real leaks of a private repo's identity with ordinary words
         that happen to spell a repo name, and names of repos that are
         public (which may be named). Split them, by reading each in
         context.
      2. Design a guard that judges a repo name by its context, not by a
         word list, and that knows which repos are public.
      3. Answer the question the counts raise about the doctrine itself:
         where atelier's own records name a private child (its grounding,
         its records), is that allowed, and if so, by what rule.
      (b) was offered as an addition to `namescan`, not a change to
      `leakscan`; that is recorded here because the ask read it as a
      weakening.
      📐 **Design review done 2026-12-14 (queue run 4817, worker); nothing is
      wired.** The design, the audit table and the ask are in
      [the design](../../decisions/2026-12-14-1339-repo-name-guard-design.md).
      - **Audit** (job 1): 1,257 lines hold a repo name. 33 are ordinary
        words, 282 name only public repos, 629 name a private repo neutrally,
        313 put one beside its state, security or client. All 975
        private-name lines were read singly; a blind second reader agreed on
        129 of 130 as to whether it is a reference, 117 of 130 on the class.
      - **Guard** (job 2): one `leakscan` rule with a machine-local list that
        knows visibility. Prototype on the held-out half: precision 0.995,
        recall 0.931. The join check (`030/070`) reaches only 0.52 and 0.67,
        so it may warn and never block.
      - **Policy** (job 3): put as a question to the principal, § 10, three
        options, one recommended. Not decided here.
      - **Left:** his answer; then the build (about one session, warn first),
        the live-surface clean-up (108 lines at most), a cold review before it
        blocks, and the pull-request-body check as its own slice.
      ⚖️ **The principal's ruling, 2026-12-20 (queue run 4817868d, close walk-through; typed in his own words
      to the question "May atelier, which is public, keep naming your private repos in new writing?",
      offered with three options), verbatim:** *"Never name any child repo that is private and correct where
      they have been named in the past"*. So: no private child repo is named in atelier from now on, the
      origin repo included (the design's option B exception does not stand), and past naming is corrected.
      What "the past" reaches, the tracked files and records only or also the published git history, is
      asked next and recorded here.
      🔁 **Set aside by the principal, 2026-12-20, in his own words, answering the next question (how far
      back the correction reaches):** *"Put aside my answer to your previous question as I think it needs to
      be more nuanced than this. You will need to ask it again."* So the ruling above is **not in force**
      and nothing is built or reworded on it. The question is asked again, in parts, from `420/070`
      question 1. Until then the rule on naming a private child is unchanged.
