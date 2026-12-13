- [x] 🔎 **Hand-up from a private child: `ccapple photos --db <copy>` reports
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

      ✅ **Fixes (1) and (2) done 2026-12-05 by queue run 3649656e (Sonnet 5.5
      worker, Opus 5.5 orchestrator):** `photos --library PATH`; a `--db`
      outside a `.photoslibrary` now looks for files in the live library and
      says so on stderr; a `--library` that is not a directory exits 1 like
      a wrong `--db`. `status` takes the root through its Python API only
      (it has no `--db` flag). The search index is still read beside `--db`,
      so `--text` on a bare copy needs `search/psi.sqlite` copied too
      (documented). Cold pass: widens `160/2020`.
      **Still owed:** fix (3), the `--wal` copy-and-checkpoint mode for every
      store, which removes the need for a hand-made copy.

      ✅ **Fix (3) done 2026-12-13 (queue run 7191800f, Opus 5.5):** `--wal` on every
      search. Each store with a log beside it is copied, log and all, to a private
      temporary folder; the log is folded into the copy and the copy is read, so the
      newest messages and photos are found, and photos still resolve against the
      real library. A store that changed while it was copied is copied again, three
      times at most, then refused. The folder goes when the search ends or a signal
      ends it; what a `kill -9` leaves is cleared by the next `--wal`. The output says
      which stores were read that way (`wal_read_kb`). Never the default: it is a
      second copy of other people's messages while it runs. **Run for real** on this
      Mac: Home 0.4 s, Messages with Contacts 3 s, Photos 10 s, nothing left behind.
      195 tests. No option is needed on `status`.
      review: not warranted (asked for by a flag, the stores are only read, and each way
      it could leave a copy or read a mixed one has its own test). `160/2020`'s brief
      covers the commits it names and not this one.
