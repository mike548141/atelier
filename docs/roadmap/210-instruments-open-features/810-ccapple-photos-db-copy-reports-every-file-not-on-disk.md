- [~] 🔎 **Hand-up from a private child: `ccapple photos --db <copy>` reports
      every photo "not on disk"** `[S][tool]`. Found 2026-12-03 reading a day's
      photos; the principal asked for it to be filed (verbatim: *"yes but to be
      fair the full resolution photo probably is not on disk, only a low res
      thumbnail"*). Measured below: here the full-resolution originals were on
      disk, every one.
  - **Why a copy at all:** `ccapple` opens Photos.sqlite with `immutable=1`
    and skips the -wal (its own docstring says so). That day the -wal held
    994 KB, and a live read listed only part of the day's photos. The way
    round it is to copy Photos.sqlite with its -wal and -shm, checkpoint the
    copy (`pragma wal_checkpoint`), and pass `--db <copy>`. With the copy the
    day's 54 photos all listed.
  - **The defect:** `search_photos()` sets
    `library = dirname(dirname(abspath(path)))`, so with `--db` pointing at
    a copy, the library root becomes the copy's folder. Every
    `originals/<dir>/<file>` check then fails, so all 54 rows read
    `original: not on disk` and `view: (no file on disk)`. The CLI has no
    `--library` flag to put the root back, though `search_photos()` takes a
    `library` argument.
  - **Measured, same session:** for each UUID, the live library's
    `originals/<first hex digit>/<UUID>.heic` existed for all 54 (each
    converted with `sips` and read). The live, non-copy run showed the same
    files as `on disk` for the 8 rows it could see. So the files were
    present; the tool looked in the wrong folder.
  - **Cost:** a session that trusts the output decides the photos are
    unreadable, or falls back to low-resolution derivatives. That loses the
    detail a photo read is usually for: serial numbers, labels, meter
    readings.
  - **Fix, one or more:** (1) add `--library PATH` to `photos` (and `status`'s
    count), passing it to `search_photos()`. (2) When `--db` is not inside a
    `.photoslibrary`, default the library to the standard live one and say
    so on stderr. (3) Root cause: offer a `--wal` mode that copies the store
    with its -wal and -shm to a temporary folder, checkpoints the copy and
    reads that, for every store (Messages and Contacts have the same blind
    spot). The paths still resolve against the real library. Add a test: a
    copied database, live originals, rows read `on disk`.

      🔒 CLAIMED 2026-12-05T14:41Z (claimed 2026-12-05-1441, wt:
      atelier-qr-3649-ccapple) by queue run 3649656e: fixes (1) and (2), a
      --library flag and the live-library default, with a test.
