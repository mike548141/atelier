- [ ] **Hand-up: a review drain pushes security findings in the public
      tools before the principal can rule on where they go.**

      A hand-up from a private child, under `PROPAGATION.md` § *Pointing
      up*. Filed 2026-12-27 UTC by a drain session (Opus 5.6). Evidence,
      not inference.

      **The two texts disagree.** `REVIEW.md` says a confirmed security
      finding in tooling this repo ships also routes to the private path in
      `SECURITY.md`. `skills/review/orchestrator-prompt.md` step 5 commits
      act 1 as soon as it is saved, and the landing pushes it to the public
      mainline. Nothing between the two asks whether act 1 holds such a
      finding. So by the time the question is put to the principal, the
      evidence is public and his ruling can only confirm or order follow-up.

      **Where it happened, one drain (2026-12-27 UTC).** Each of these items
      records it in its own words:

      - `160/2150`: `WD1`, `WD5`, `WD7`, `WD8`, `WD9`. The reviewer said the
        routing was the principal's to overrule before the file was pushed.
        It had been pushed at `e0082429`.
      - `160/2160`: `KN1`, `KN3`, `KN4`, `KN5`, pushed at `d51937b5`.
      - `160/1890`: `SX1`'s probes, pushed at `65b6f5e0`.

      `160/1620`'s pass, a week earlier, met the same question.

      **What limits the harm.** Each reviewer judged that its findings hand
      an outsider nothing new. Nobody has shown otherwise. The gap is that
      the judgement is made by the reviewer and cannot be checked before it
      takes effect.

      **A possible shape, for atelier to weigh (untested):** a reviewer whose
      act 1 holds a confirmed security finding in shipped tooling says so in
      its `ACT 1 SAVED` line. The orchestrator then commits act 1 locally
      without pushing, releases act 2 as normal, and leaves the landing for
      the principal's word. The order of the two acts is still proven by the
      local commit.

      - Not done here: no change to the prompt, the doctrine or any verdict.
