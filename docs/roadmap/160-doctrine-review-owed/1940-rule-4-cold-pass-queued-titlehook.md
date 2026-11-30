- [x] **Rule-4 cold pass queued: `titlehook`, the session-title hook
      (`210/710`).** A new user-level `UserPromptSubmit` hook that runs on
      every prompt in every session the principal opens, so a fault there
      touches every session. The authoring session (session 7e1d3266,
      `atelier-95`, Opus 5.5, principal-opened, 2026-11-29) queues this and
      does not take it. Owed reviews run in the next drain.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* tool cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/titlehook.py`,
      `tools/test_titlehook.py`, the `titlehook.py` section of
      `tools/README.md` (`18540430`, on `main`, 2026-11-29).
      *Intent record:*
      [`../210-instruments-open-features/710-a-session-is-named-for-its-repo-and-run-not-the-command.md`](../210-instruments-open-features/710-a-session-is-named-for-its-repo-and-run-not-the-command.md).
      *Questions for the pass:* can it ever block or slow a prompt (stdin,
      the registry wait, the 5 s timeout); can it overwrite a title the
      principal set by hand; is the state file under the config dir safe
      for a hostile session id; does the command pattern misfire on a
      prompt that merely starts with the prefix.
      - [x] **Review:** brief [`2026-11-29-1927-titlehook-cold.md`](../../reviews/2026-11-29-1927-titlehook-cold.md) — WITHDRAWN, never run: not owed.
        - **Not owed** (bar check before the drain ending 2026-11-29 23:00 UTC,
          drain session 90038f6a, on the principal's order to check each brief against
          `REVIEW.md`'s bar first): the intent record carries no answers to the bar's three questions and no `review:` line, and the pointer's only grounds are reach (it runs on every prompt in every session); the risks it names (blocking a prompt, replacing a hand-set title) all show in normal use, so the floor and normal use catch them. Not run in that drain; the principal rules
          whether it runs, joins another pass, or closes.
        - ✅ **Mike ruled, 2026-11-30 ~01:15 UTC** (drain session 90038f6a, at its close, AskUserQuestion), his pick verbatim: *"Accept both (Recommended)"* (option text: *"Neither runs alone. 1910's subject goes to the 1710 review and 1940 closes as not owed. Saves two Fable reviews. Risk: 1940's change goes unreviewed unless something else turns up a reason."*). Closed as not owed; the pass does not run.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
