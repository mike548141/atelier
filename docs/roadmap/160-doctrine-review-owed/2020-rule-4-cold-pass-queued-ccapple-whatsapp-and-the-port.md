- [~] ⏳ **Rule-4 cold pass queued: `ccapple whatsapp` and the port that
      brought `ccapple` level with the reader it came from (`210/780`).** The
      new subcommand reads another app's store of other people's messages,
      and the port changed how every subcommand's results, missing stores and
      truncation behave. The authoring session (headless Sonnet 5.5, session
      8cb0e068, started by an estate-root work run on the principal's word,
      2026-12-02 UTC) queues this and does not take it, and does not write
      its brief: the brief comes from a session that neither wrote nor was
      started by this one. Owed reviews run in the next drain. **Overlaps the
      two earlier passes on this subject, both run:** `160/989` (verdict
      `AX1`–`AX19`, findings still owed to the principal) and `160/1000`
      (`CA1`–`CA5`); the port answers `AX5`, `AX6` with `CA1`, and `AX7`
      in code, which this pass should check against those findings, not
      re-derive.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `instruments/ccapple`,
      `instruments/test_ccapple.py`, `instruments/man/ccapple.1`, its row in
      `instruments/README.md` and its `CHANGELOG.md` entry (the commit
      that lands `210/780`, on `main`, 2026-12-02, up to and including the
      commit that lands this pointer).
      *Intent record:*
      [`../210-instruments-open-features/780-ccapple-level-with-shed-reader-and-whatsapp-subcommand.md`](../210-instruments-open-features/780-ccapple-level-with-shed-reader-and-whatsapp-subcommand.md).
      *The bar, answered.* What rests on it: a session reading someone
      else's private messages from a store the tool does not own, and
      trusting the sender, the chat and the "newest message" it is shown;
      plus the privacy limits the port carries over (read-only opens, filter
      first, no key column). Worst failure: a wrong belief about the store's
      layout that reads as a right answer — a message attributed to the wrong
      sender, a media row shown as plain text-less, a chat resolved to the
      wrong person — or a key-material column reaching output. Why tests and
      use would not surface it: the fixtures are built from the author's own
      reading of the layout, so a wrong reading passes; the layout was
      measured on one Mac, as counts and dates only, because the content is
      private; a wrong attribution looks like a normal message.
      *Questions for the pass:* is sender attribution right for group,
      one-to-one and business chats (the order the fallbacks are tried);
      does the exact-name rule in `--chat` hide a second chat the caller
      meant; does `[attachment]` mislabel a message (`ZMESSAGETYPE` and
      `ZMEDIAITEM` were read together, not decoded); is the freshness line
      honest when the store holds only a write-ahead log's worth of newer
      rows; does the port change any exit code or `--json` shape a caller of
      the other subcommands relied on, beyond what the changelog says.
      *Test evidence at authoring:* `instruments/test_ccapple.py` (179) on
      3.9 and the default interpreter; the real WhatsApp store was run for
      counts and dates only.
      ✅ **2026-12-02, Mike's ruling on `AX5`, `AX6` (with `CA1` of `160/1000`) and `AX7`:** asked
      through the decision device whether the port that landed `210/780` answers them, his
      pick, verbatim: *"Yes, answered (Recommended)"* (option text: *"The three count as
      answered by the port. The queued review checks the fixes are right. The other open
      findings from those reviews still wait on you."*). So these three are answered by
      that change, and `160/2020` checks the fixes rather than re-deriving the faults. Every
      other finding here still waits on his ruling. Recorded by a session in a private child
      that put the question; it wrote none of the code.
      **Widened 2026-12-05 by queue run 3649656e** (Opus 5.5 orchestrating a
      Sonnet 5.5 worker, principal-opened; it neither briefs nor takes this),
      one open pass per subject: `instruments/ccapple`,
      `instruments/test_ccapple.py`, `instruments/man/ccapple.1` and
      `CHANGELOG.md`, the commit that lands `210/810` fixes (1) and (2), on
      `main`. Intent record:
      [`../210-instruments-open-features/810-ccapple-photos-db-copy-reports-every-file-not-on-disk.md`](../210-instruments-open-features/810-ccapple-photos-db-copy-reports-every-file-not-on-disk.md).
      Commitment: a session decides from "on disk" whether a photo's
      full-resolution original exists, for the detail a photo read is for.
      Worst failure: the library root is wrong, so a copy reads "on disk"
      against files that are not that photo, or "not on disk" again.
      Why the floor misses it: the tests use a synthetic library and a
      patched live root, so they cannot show the real layout matches; the
      default shows only on the copy route, as a stderr line easy to skim.
      **Brief written 2026-12-06 UTC:**
      [`../../reviews/2026-12-06-0332-ccapple-whatsapp-and-port-cold.md`](../../reviews/2026-12-06-0332-ccapple-whatsapp-and-port-cold.md),
      covering both landing commits (`1595f531`, `75d7bfc2`) and checking
      `AX5`, `AX6`/`CA1` and `AX7` against the port. Its held-back sibling
      (7 questions, 10 facts, 4 measured facts, 9 observations) is held
      user-local, outside the repo, every worktree and every scratchpad.
      Written by headless brief-writer `1c299a20` (Opus 5.5), started by a
      fleet health sweep (orchestrator `5ceec9c9`); neither wrote any part
      of the subject, and both are barred from running the pass. No pass
      run: queued, waiting on the principal's approval of the review tier.
      - [~] **Claimed 2026-12-27T17:53Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
        approved by the principal for this drain: Mon 2026-12-28 ~00:10 NZDT, typing the review
        run command with no further words, his standing form for ordering the weekly drain. That
        order is the approval of the review tier this item and its brief wait on. Orchestrator:
        headless Opus 5.5 session 304587b2, started for this pass by drain session
        6c31d9bd-5900-4cce-9a86-bbf09fc0defb; it is a rule-4 off-tier orchestrator, holds the
        context partition, commits the records, forms no finding and writes no severity. Neither
        it nor the drain session wrote the brief or the delta, and neither was started by a
        barred session (authors `8cb0e068` and the run that started it, queue run `3649656e`
        with its workers, brief-writer `1c299a20` and its starter `5ceec9c9`). Reviewer: one
        fresh Fable subagent (the newest version; its exact model id goes in the verdict as it
        reports it). The held sibling is user-local, outside the repo (never committed), and is
        released only after act 1 is committed.
