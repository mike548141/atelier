- [~] 🔧 **Bring `ccapple` level with the estate-root reader it was ported from, and add a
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
      🔒 CLAIMED 2026-12-02T03:30Z (claimed 2026-12-02-0330, wt: atelier-ccapple-whatsapp) by
      headless session 8cb0e068 (Sonnet 5.5), started by an estate-root work run on the
      principal's word.
