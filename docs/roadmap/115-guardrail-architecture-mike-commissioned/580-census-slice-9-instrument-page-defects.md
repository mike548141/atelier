- [ ] 🔎 **Defects the enforcement census found in slice 9, in the instruments'
      page and the `ccfleet` manual.** Found 2026-12-27 UTC by `020/220` slice 9
      (`docs/method/census/2026-12-27-1600-instruments-page-ccfleet-manual-resweep.md`);
      reported, not fixed in passing. Line numbers are of that day's tree.
      1. **Two flags carry a second meaning, against the page's own rule** ("same
         word, same meaning, no exceptions", `instruments/README.md:120`).
         `--since` is a local day, `YYYYMMDD`, judged on each message (the table
         at line 90); in `ccfleet` it is a UTC time judged on a log or a run
         (`instruments/ccfleet:5404`, `5446`). `--fresh` takes minutes in `cclive`
         (`instruments/cclive:75`) and is a bare "read now" switch in `ccfleet`
         (`:5402`). The page explains where other tools avoid a borrowed word and
         never mentions `ccfleet` there. The page itself gives `--dest` two
         meanings: where the archive lives (the table) and where files land
         (line 83).
         **For the principal:** he ratified the rule, so whether these words are
         renamed or the rule gets a named exception is his to say.
      2. **"No fetch" is wrong for `ccclose`** (`instruments/README.md:524`). Its
         pin check runs `tools/pins.py`, which fetches in the atelier checkout.
         The tool's header (`instruments/ccclose:30`) and its man page
         (`instruments/man/ccclose.1:1280`) both state the exception.
      3. **`ccfleet.1`'s *EXIT STATUS* leaves out code 6** (from
         `instruments/man/ccfleet.1:2861`): a spend limit left room for no pass.
         The code returns it, the README and `ccfleet --doc` list it, and the page
         names it only inside the `drain` entry. No test compares the page's list
         with the code, as `test_ccci.py` does for its tool. Beside it, the test
         that every command is on the page has a hand-kept list with no `meter` in
         it (`instruments/test_ccfleet.py:3013`).
      4. **The page says two man pages are still to come**
         (`instruments/README.md:58`: "`cctranscript` and `ccrepo` follow"). Both
         ship, and a test holds each to its `--help`.
      5. **The *Schema caveat* is out of date** (`instruments/README.md:980`). It
         names `ccrepo` and `cctranscript` as the log readers and says each
         isolates its own parsing. Seven tools read the logs now, and the parsing
         is in `ccstore.js` and `ccstore.py`, as the page's opening says.
      6. **A jobs file field with no `=` is dropped without a word**
         (`instruments/ccfleet:2614`; stated at `instruments/man/ccfleet.1:1532`).
         A field typed `MODEL opus` starts a paid session on the repo's or the
         default model and nothing says so. The same slip on the command line,
         `--set` with no `=`, is refused with exit 64.
      7. **"Fails closed" says more than `ccclose`'s launched-work check does**
         (`instruments/README.md:525`). With a process table it cannot read, the
         check warns and the close exits 0; the test pins that
         (`instruments/ccclose.test.js:2882`).
      8. **`ccarchive`'s report does not have the same fields on every run**
         (`instruments/README.md:629`). A dry run leaves out `manifestEntries`,
         `signed` and `keyId`, and the test that is named for the claim excuses
         them (`instruments/ccarchive.test.js:3410`).
      9. **On Linux `ccarchive`'s schedule can run at login.** The timer it writes
         sets `Persistent=true` (`instruments/ccarchive:2657`), and
         `systemd.timer(5)` says such a timer fires at once when it is activated
         after a missed slot. A user's timers are activated when that user's
         session starts, unless lingering is on, which the tool does not turn on
         (`instruments/man/ccarchive.1:591`). So a slot missed while logged out
         runs at the next login. The page (`instruments/README.md:740`), the man
         page (`:537`) and the tool's own output deny it. Read, not run: no Linux
         login was tried.
         **For the principal:** `210/230` holds his objection to a run at login.
         Dropping the catch-up keeps to it and loses a missed day; keeping it
         needs his yes and an honest sentence.
      10. **Two stale facts.** `ccfleet.1:3028` says Python 3.8 or later, tested on
          3.9 and 3.14 only; the README says 3.9 or later (line 161) and CI runs
          the suite on 3.12. `instruments/README.md:950` says the PDF renderer is
          about 120 lines; it is 165.

      Not defects, and listed in the census as guard candidates: twelve promises
      in the two files that hold in the code and that no test asserts.

      **2026-12-27: 2, 3, 4, 5, 7, 8 and 10 done** (queue run 79165f65).
      In `instruments/README.md`: the pin check's fetch is named (2); the page says which
      commands have no man page (4); the *Schema caveat* names the seven log readers and
      the shared modules (5); an unreadable process table is said to warn and not block
      (7); a `--dry-run` is said to leave three fields out (8, the page and not the tool);
      the renderer's line count is gone (10). In `ccfleet.1`: exit code 6, and Python 3.9
      or later, tested on 3.9, 3.12 and 3.14 (3, 10). In `test_ccfleet.py`: the page's and
      `--help`'s exit codes are compared with the code's, and the command list is read
      from `--help`.
      **Left:** 6, and `instruments/ccfleet`'s own two lines that still say Python 3.8 (its
      `--help` and `--doc`), both waiting for that file to be free; 1 and 9, which are the
      principal's.

      💬 **Item 1, answered 2027-01-02** (queue run 79165f65, close walk-through, decision device; an option's label): *"Rename both (Recommended)"*. Owed:
      new names in `ccfleet` for `--since` and `--fresh`, the old ones refused by an error that names
      the new, with its man page, README and tests.

      ✅ **Item 9, fixed 2027-01-02, and it should not have been asked.** His words, verbatim: *"IVE
      TOLD YOU MANY TIMES IT HAS NOTHING TO DO WITH USER LOGIN EVENTS SO IT SHOULD NOT EVEN BE A
      QUESTION, CCARCHIVE HAS NO RELATIONSHIP TO USER LOGINS. STOP ACTING LIKE IT DOES."* and *"ccarchive
      runs on schedule and or timers but not user login event"*. `210/230` already held them from
      2026-10-05, so this was a defect, not a choice. The systemd timer no longer sets
      `Persistent=true`; the man page and the tool's own output say a missed run waits for the next
      day's. Tests hold it out.

      Item 1's answer was confirmed the same day, with its cost shown in the box: *"Yes, rename both
      (Recommended)"*.
