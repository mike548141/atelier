- [ ] 🎯 **Rule-4 cold pass queued: `ccapple whatsapp` and the port that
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
      - **Claimed 2026-12-27T17:53Z** for the weekly drain for the budget ending 2026-12-27 23:00 UTC,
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
      - ✅ **PASS RAN 2026-12-27 UTC — Not ready to use, 1 MAJOR · 8 MODERATE · 8 minor · 4 note
        (`WZ1`–`WZ21`, `WZ21` formed at reconcile).** Reviewer: one fresh Fable subagent
        (`claude-fable-5-2`), both acts; act 1 committed `5f552508` before the held sibling was
        released; sibling and review log folded below the verdict in the
        [brief](../../reviews/2026-12-06-0332-ccapple-whatsapp-and-port-cold.md). **Standing
        MAJOR:** `WZ1` — on the layout the live WhatsApp store has today, `whatsapp` cannot tell
        group senders apart (by count, 238 of 241 group rows not sent by the operator read as one
        sender for two people) and prints a push name as if it were a saved name; no test pins the
        sender rule; fix before `whatsapp` is next used on a group chat. MODERATE: `WZ2` (a name
        matching a chat in each of two stores searches both without `--all-matches`), `WZ3`
        (`AX6`'s fourth probe unanswered: `messages --person` with no Contacts store still blames
        the name), `WZ4` (a phone number cannot find a `lid`-keyed chat), `WZ5` (status sessions
        treated as chats), `WZ11` (`calendar --since YYYYMMDD` tracebacks, from the port), `WZ14`
        (names reach text output raw; the threat list omits text written by others), `WZ17` (eight
        tests read the machine's real stores), `WZ18` (13 of 52 mutations survive, all in
        `whatsapp`). minor: `WZ6`–`WZ10`, `WZ13`, `WZ15`, `WZ19`; notes: `WZ12`, `WZ16`, `WZ20`,
        `WZ21`. Earlier findings: `AX5` answered in full, `AX6` in part, `CA1` in full, `AX7` in
        full on its own probe (a narrower case left, `WZ10`). The port and the Photos library fix
        otherwise do what they claim. Nothing applied (rule 3).
      - 🎯 **Owed ask (principal's, rule 3; the earlier `160/989` and `160/1000` findings this
        delta touches are already his):** rule on `WZ1`–`WZ21`, each fix or decline, from the
        verdict's *Findings*, *Follow-up checklist* and the reconcile's additions. The reviewer
        names these as his and as joined asks: (1) `WZ1` — what a group row's sender is on the
        current app, fixed before the next group read; (2) `WZ3` with `AX6` and `CA1` as one ask,
        with his 2026-12-02 answer ("Yes, answered (Recommended)", that the port answers the
        three) beside it, since the pass found `AX6` only partly answered; (3) `WZ14` with `AX2`
        and `AX3` (both still owed) as one ask; (4) `WZ20` — weigh `210/810`'s `review: not
        warranted` on the since-built `--wal` against ADR 0006 still listing it under *Rejected*.
        `WZ17` also contradicts `160/1000`'s confirmed assumption A8. The reviewer's follow-up
        checklist puts `WZ1` first (fix before use), then `WZ2`–`WZ5`, `WZ11`, `WZ14`,
        `WZ17`–`WZ18`, the minors to decide, the notes as he sees fit; its counsel per finding is
        in the verdict.
      - 🎯 **Owed ask, disclosure routing (principal's):** REVIEW.md routes a confirmed security
        finding in tooling this repo ships to `SECURITY.md`'s private path. The verdict's lens 4
        names `WZ1`, `WZ2`, `WZ5` and `WZ14` (the last labelled a *risk*) and does not say whether
        any is a security finding under that routing. Fact for the ruling: act 1 was pushed at
        `5f552508` under the drain's procedure before he could rule, so a ruling now can only
        confirm or order follow-up. Recommendation (orchestrator's, on form only; it formed no
        finding): put the classification to him with the verdict's lens 4 in front of him.
        Routing: the fixes he picks become build items under `210` (the instruments' features
        section, beside `210/780` and `210/810`).
      - ✅ **2027-01-02 UTC — findings repaired (queue run 94708ddd, an Opus 5.6 build worker),** on
        the principal's approval of the plain repairs (`420/060`). In `instruments/ccapple`, its
        tests and its man page, on synthetic stores only; no real store was opened.
        - *Repaired:* `WZ1` (the sender's id tells senders apart and is in every row; a name a
          person chose for themselves is printed as that, with the id; no name means
          `unidentified sender`, never a guess); `WZ2`, `WZ5` (a chat is resolved over every store
          at once; status posts never stand in for the chat, and are marked); `WZ3` (a name with no
          readable Contacts store exits 1); `WZ4` (a refusal counts the chats a number cannot
          find); `WZ6` (an attachment by message type: image, video, voice, file; any other prints
          its number); `WZ7`, `WZ8`, `WZ9`, `WZ10`, `WZ11`, `WZ13`, `WZ18`, `WZ21`; `WZ14` (the
          threat list and `--json`; text output was already made safe under `AX3`).
        - *Already fixed, now pinned:* `WZ17`. Since 2026-12-27 the tests load the tool with a
          HOME that does not exist. The module now fails if any test opens a database outside the
          temporary folder.
        - *Repaired in part:* `WZ12` (`--chat` takes every word in any order, a name with an at
          sign, and an unnamed chat's JID; an exact name counts the longer ones it left out).
          `--all-matches` with no name still does nothing. `WZ15` and `WZ19` in the man page and
          ADR 0006; the older changelog entry is left as written and answered by the new one.
        - *Left as a choice:* whether `status` should exit 0 on a Mac that does not have WhatsApp
          (`WZ15`); the page now says it exits 1.
        - *Nothing to do:* `WZ16`, `WZ20`.
        - *Not settled without a live read:* whether the app ever gives a one-to-one chat the name
          its other person chose. `name_source` says `chat` there, and the page says the store does
          not tell. One count settles it: one-to-one sessions whose `ZPARTNERNAME` equals the
          `ZWAPROFILEPUSHNAME` name for the same JID, for people not in Contacts.
      - The re-check of these fixes is `160/2340`. The bar, asked of the fixes:
        - Commitment: a session trusts who said what in other people's messages.
        - Worst failure: words are put in the wrong person's mouth because the store is not
          laid out as believed.
        - Why the floor misses it: the test stores are built from the review's counts and
          not from a live read, and a wrong name looks like an ordinary message.
