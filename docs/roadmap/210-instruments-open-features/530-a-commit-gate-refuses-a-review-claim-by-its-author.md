- [x] **Not built, on the measurement below.** **A commit gate refuses a `⏳` review claimed by the session that
      authored, started or instructed the work.** From the principal's
      2026-11-22 ask, quoted on `210/520`, to move what can run as code out of
      the session-open prompt. The prompt's guard rail "Take a ⏳ review only
      if you are a session its author neither started nor instructed" is
      `REVIEW.md` doctrine for every session, so a gate fits whether or not
      the prompt was used. Every pointer already names its authoring session
      ("The authoring session (12a41aa2, …) queues this and does not take
      it"), and a claim names the claiming session's id. A pre-commit check
      that reads a pointer gaining `[~]` and refuses when the claim's session
      id is one the pointer names as author would make the rule hold without
      the prompt. Ground the two id forms against the board before building;
      "started or instructed" (a worker dispatched by the author) needs the
      author's dispatch record, so say what the gate cannot see.

      **Measured 2026-12-13 (queue run 7191800f).** The board's history for the 40 days
      to then holds 155 commits that took an open `⏳` or cold-pass item to claimed.
      In 143 the claim or its message names a session. None was claimed by a session
      its own pointer names as author. Three matched by id: two name the claimer as
      the drain that had started the brief-writer, and one is the author's id, kept on
      the state line when another session claimed.
      So the gate would have fired on no real breach, and would have wrongly stopped
      two claims unless it told "authored" from "started by" in prose. What it could
      not see is the half that matters more, a worker the author started. The
      queue reader the drains claim through already refuses a pass to any session its
      brief bars: the brief's writer, the work's authors, and whoever started them.
      The guard rail stays in the prompt. If an author ever does claim its own review,
      reopen this: the hook can read the session's id from `CLAUDE_CODE_SESSION_ID`.
      review: not warranted (nothing built).
