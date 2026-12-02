# 2026-12-02 03:22 UTC — `ccapple` brought level with its source reader, and a `whatsapp` subcommand

**Session:** `8cb0e068` (messaging name `atelier-ccapple-parity-whatsapp`), Claude Sonnet 5.5,
headless, started by an estate-root work run on the principal's word. No Fable model; no review
was run.

## What was done

- **Claimed `210/780`** on `main` before any work, then worked in
  `atelier-ccapple-whatsapp`.
- **Ported the estate-root reader's changes** since the 2026-11-03 landing as a three-way merge
  (the version the port came from, atelier's copy, the reader's current copy). Everything the
  reader's cold-pass fixes added is in; atelier's own divergences stay (filter check before the
  store lookup, `YYYYMMDD` dates, generic wording, `ccapple` as the name). Its "run with
  python3.14" usage line was not taken: the instrument states its own range (3.8 or later).
- **Added `ccapple whatsapp`** (chat first, `--since`, `--until`, `--text`, `--all-matches`), a
  `status` row with counts, the newest-message time and a note for a container that holds no
  store, tests on synthetic fixtures, the man page, the `instruments/README.md` row and a
  `CHANGELOG.md` entry. Tried on the real store for counts and dates only; no text, name or
  number was printed.
- **Review.** Answered the bar's three questions in `210/780` and queued the cold pass as
  `160/2020`, by pointer only: this session wrote the code, so it neither writes the brief nor
  runs the pass. Overlap with the two earlier passes (`160/989`, `160/1000`) is named in both
  items; their findings stay owed to the principal.

## Decisions and caveats

- The port answers `AX5`, `AX6`/`CA1` and `AX7` in code, on the principal's order to bring
  `ccapple` level. `160/989` and `160/1000` are not closed by it. The principal may want to say
  whether he counts them as ruled; that is his call, not recorded here.
- `ZMEDIAITEM` is set on nearly every text row of the measured store, so "has media" needed
  `ZMESSAGETYPE` too; `ZPUSHNAME` is mostly empty, so a group sender comes from the
  group-member row. Both are in the item.
- The one WhatsApp store measured is one Mac's. Business-app stores were not seen (the
  `WhatsAppSMB` container held only a `Library` folder), so that path runs on a synthetic
  fixture only.

## Left open

- `160/2020`: the cold pass, owed to the next drain; its brief is for a session that did not
  write this change.
