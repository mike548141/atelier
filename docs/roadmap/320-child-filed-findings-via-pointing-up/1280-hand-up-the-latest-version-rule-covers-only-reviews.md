- [ ] **Hand-up: "use the latest version of the model" is doctrine for
      reviews only, and the principal means it for every seat.**

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing
      up*. Filed 2026-12-28 UTC by a drain session (Opus 5.6), on his word
      to suggest it here instead of writing it into the child: *"File a PR
      to atelier to ensure it is clear that we always use the latest version
      of a model (e.g. fable 5.2 vs 5.1 or opus 5.6 vs 5.5) unless we have a
      good reason to do otherwise"*.

      **What the house says now.** `REVIEW.md` rule 4 has the newest model
      of the review tier, on every route. `ECONOMICS.md` has the cheapest
      model that can do a good job, for every job. Neither says which
      version a building, orchestrating or fan-out seat uses.

      **What he said, 2026-12-28, verbatim,** asked whether future review
      drains should be run by Opus 5.6: *"We use the latest version of each
      model at all times unless we have a good reason to do something else.
      Right now that means reviews use fable 5.2 and sessions use opus 5.6
      sonnet 5.6 etc.. But as per doctrine we do each job with the cheapest
      model that cando a good job so some work might use Haiku, sonnet or
      others. Fable is expensive and a constrained resource so we only use
      that where necessary and alot of the time I use opus by default. There
      is also the effort factor that we need to take into account"*.

      **What the gap let happen.** A review drain ran all its orchestrators
      on Opus 5.5 after 5.6 was out, because its config named 5.5 in full.
      Nothing prompted anyone to check. An older command-line client hid it
      further: there the short names `opus` and `sonnet` still meant 5.5. A
      session can also be moved to an older model part-way by a safeguard,
      and its helpers then inherit it.

      **A possible shape, for atelier to weigh:**

      - One sentence in `ECONOMICS.md` beside his 2026-09-19 rule: within the
        tier a job needs, the latest version, unless there is a stated good
        reason. The versions of the day stay out of the text, as `REV43` in
        the census already has it for reviews.
      - A check that a config naming a full model id names the newest of its
        tier, at the start of a drain or a sweep.
      - His last sentence, on effort, is `1270`.

      **Written, 2027-01-02** (queue run 94708ddd): one paragraph in
      `docs/method/ECONOMICS.md` § *Match the model to the job*, straight
      after his 2026-09-19 rule: within the tier a job needs, the latest
      version, in every seat, unless a reason is stated. His words are
      quoted once and no version is named. The check on a config that names
      a full model id is not built.
      **Left open for that check only.** It belongs in `ccfleet`, which a queued review
      is about to read (`160/2250`).
