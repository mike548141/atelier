- [x] 🔧 **Bring `ccapple` level with the estate-root reader it was ported from, and add a
      read-only `whatsapp` subcommand** `[M][tool]`. Mike, 2026-12-02, through the estate-root
      run that started this session, verbatim: *"Start a claude session in atelier with the
      appropriate model and prompt to make the changes necessary so they are built in and not
      left as a PR."* After the 2026-11-03 port (PR #126) the estate-root copy kept changing and
      atelier's did not. **Two parts, one change:**
      1. **Port the estate-root fixes** that landed after the port: every store a search opens
         reports a pending write-ahead log (`wal_pending_kb` in `--json` and `status`); `--json`
         prints `{rows, truncated, wal_pending_kb}`; truncation is marked; `--person` naming
         several contacts is refused without `--all-matches`; a missing or wrong Contacts or
         Reminders store exits 1, not "(no matches)"; filters match raw calendar and reminder
         notes; all-day events compare by date; join-table identifiers are quoted; the note
         size cap is 4 MiB with a memoised fold; a threat list in the docstring.
      2. **A `whatsapp` subcommand** for the WhatsApp desktop store: `ZWAMESSAGE` joined to
         `ZWACHATSESSION`, filtered by chat first, then `--since`, `--until`, `--text`; reports
         the store's newest message time and its write-ahead log; `status` gains a WhatsApp row
         (counts only) and says whether a `WhatsAppSMB` container holds a store.
      **Overlap with the open cold pass on `ccapple` (`160/989`, verdict `AX1`–`AX19`):** the
      port's write-ahead-log reporting, missing-store exit and `--person` refusal are the same
      faults as `AX5`, `AX6` (with `CA1` of `160/1000`) and `AX7`. They land here on the
      principal's order above, each recorded against its finding; the rest of the verdict stays
      owed to him as `160/989` records.
      ✅ **DONE 2026-12-02 (headless session 8cb0e068, Sonnet 5.5).** The port was a three-way
      merge of the estate-root reader's changes since the landing onto atelier's copy, so
      atelier's own divergences stay (the filter check ahead of the store lookup, `YYYYMMDD`
      dates, the generic wording, `ccapple` as the program name); the estate root's "run with
      python3.14" usage line was **not** taken, because atelier's instrument states its own
      interpreter range (3.8 or later, run on 3.9 and 3.14). `whatsapp` was measured on one Mac
      as counts and dates only: a 1,331-row `ZWAMESSAGE`, 32 chats, dates in Apple-epoch
      seconds, a 25 KB write-ahead log beside the store, and a `WhatsAppSMB` container holding
      only a `Library` folder. **Two things the measurement changed:** `ZMEDIAITEM` is set on
      nearly every text row, so "has media" is `ZMESSAGETYPE` non-zero *and* a media link,
      never the link alone; and `ZPUSHNAME` is empty for most rows, so a group sender comes
      from the group-member row first. 179 tests (`instruments/test_ccapple.py`); the pass owed
      is `160/2020`.
      **The review bar (`REVIEW.md`), answered for `160/2020`:**
      - Commitment: a session reads other people's private messages from a store the tool
        does not own, and trusts the chat, the sender and the freshness it is shown; the port
        also carries the privacy limits of the first instrument into a new reader.
      - Worst failure: a wrong belief about the layout that reads as a right answer, such as a
        message attributed to the wrong sender or a chat resolved to the wrong person, or a
        key column reaching output.
      - Why the floor misses it: the fixtures come from the author's own reading of the
        layout, so a wrong reading passes the tests; the layout was measured on one Mac and
        only as counts and dates, since the content is private; a wrong attribution looks
        like an ordinary message.
      **Landed on the principal's order, with the overlap named.** The cold pass on `ccapple`
      (`160/989`) left its findings owed to him (rule 3). The port's code answers three of
      them in the same way the estate-root reader's own review did: `AX5` (every store reports
      its write-ahead log), `AX6` with `CA1` (a missing or wrong store exits 1) and `AX7`
      (`--person` naming several contacts is refused). None of those findings is closed on the
      board by this change: `160/989` and `160/1000` stay as they are, for his word, and the
      rest of the verdict (`AX1`–`AX4` and the minors) is untouched here.
