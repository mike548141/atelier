# Cold review — `ccapple whatsapp`, the port that brought `ccapple` level with its source, and the Photos library fix (`160/2020`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2020-rule-4-cold-pass-queued-ccapple-whatsapp-and-the-port.md`
**Status:** QUEUED, 2026-12-06 — briefed, not started; waiting on the principal's approval of
the review tier. No pass has run.

Briefed 2026-12-06 UTC by a headless Opus 5.5 brief-writer (transcript `1c299a20`), started by a
fleet health sweep (orchestrator session `5ceec9c9`), writing this brief only. Fable-gated: it
runs only in a drain the principal approves.

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4 (the queue pointer's words).
A read-only instrument that now reads a third party's store of other people's private messages,
and a port that changed how every subcommand reports results, missing stores and truncation.
Findings are recorded; rule 3 decides who rules on them.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Where it can run:** any checkout of this repo for the code, tests and man page. The live reads
below (the real Apple and WhatsApp stores) need the principal's laptop and a terminal with Full
Disk Access; a sandboxed or cloud lane marks them NOT RUN with that ground.
**Size of this pass:** large: two commits on a 2,194-line instrument (about 630 lines changed),
about 760 lines of new tests (188 tests in the module at HEAD), about 165 lines of man page, and
rows in three docs. It is never thinned to fit a budget.
**Finding prefix:** `WZ` (`WZ1`, `WZ2`, …).

## Spawn provenance

- **Authors of the work under review:** headless session `8cb0e068` (Sonnet 5.5), started by
  a work run on the principal's word, built and landed the port and `whatsapp` (`1595f531`,
  2026-12-02) and queued this pass without taking it. Queue run `3649656e` (Opus 5.5
  orchestrating a Sonnet 5.5 worker, principal-opened) built and landed the Photos library fix
  (`75d7bfc2`, 2026-12-05) and widened this pass. The session that put the principal the
  question recorded at `068e8be9` wrote none of the code. The reader the port came from lives
  outside this repo; whoever wrote its changes is barred too.
- **Who wrote this brief:** headless brief-writer `1c299a20` (Opus 5.5), started by the fleet
  health sweep's orchestrator `5ceec9c9`. Neither wrote any part of the subject. **Off-tier for
  review, disclosed: the brief-writer forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `8cb0e068` and the run that started it;
  `3649656e`, its workers and everything it started or instructed; `1c299a20` (this brief's
  writer) and `5ceec9c9`, which started it, with every brief-writer that sweep started.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its
  orchestrator: the item number, a quotation of the item's first line, the house rules for
  writing a brief and where the held sibling goes. It carried no framing of the subject. No
  author session contacted the brief-writer.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): the
  queue pointer `160/2020` whole (its bar answers, questions and test evidence, moved into the
  held sibling, not repeated here); the intent records `210/780` and `210/810` whole (the
  principal's words quoted below come from them; the authors' account in them is held back);
  both landing commits read body-free with `coldsweep`; the two earlier `ccapple` verdicts
  (`160/989`, `160/1000`) by `grep` and the four findings quoted below; one recent brief, for
  house form. Its harness also loaded user-level and repo instruction files, which hold private
  context this brief does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

The principal's words that bear on this pass, verbatim, as the intent records quote them:

- Ordering the port and `whatsapp`, 2026-12-02: *"Start a claude session in atelier with the
  appropriate model and prompt to make the changes necessary so they are built in and not left
  as a PR."*
- On the Photos defect being filed, 2026-12-03: *"yes but to be fair the full resolution photo
  probably is not on disk, only a low res thumbnail"*.
- 💬 His **answer** (a pick from options, so an answer, not a ruling), 2026-12-02, recorded at
  `068e8be9`, to whether the port answers three earlier findings: *"Yes, answered
  (Recommended)"*; the option text he picked: *"The three count as answered by the port. The
  queued review checks the fixes are right. The other open findings from those reviews still
  wait on you."*

So this pass **checks the fixes against the findings, and does not re-derive the faults**. The
findings, as their reviewers wrote them (both verdicts are on the barred list until act 2; these
are the reviewers' words, not the authors'):

- **`AX5`** (`160/989`, MODERATE): "An unread write-ahead log is announced for Home and for
  nothing else." A row committed only to the log read as "(no matches)", exit 0, nothing on
  standard error. Counsel: the same line on standard error for every store.
- **`AX6`** (`160/989`, MODERATE): "A Contacts or Reminders store that is missing, unlistable or
  laid out differently reads as '(no matches)', exit 0." Four probes: an empty home directory;
  an unlistable address-book folder standing in for a privacy refusal; a store without the
  expected table; and, with Messages present and Contacts absent, `messages --person alex`
  exiting 2 "no contact with a phone or email matches", blaming the name.
- **`CA1`** (`160/1000`, MODERATE): the record claimed "a search that does have a filter but no
  store still exits 1" for all seven subcommands; `contacts` and `reminders` exited 0 "(no
  matches)" under an empty home and with the store's folder unreadable. Counsel included
  extending the exit-1 test to every subcommand.
- **`AX7`** (`160/989`, MODERATE, privacy): "`--person NAME` unions every contact the name is a
  substring of, and says nothing." Counsel: refuse and list the names, or match whole words; a
  test with two contacts sharing a substring.

Judge the work against those words and against what it claims of itself (below). Every other
finding of `160/989` and `160/1000` stays owed to the principal and is out of scope here, except
where this delta changes the code a finding describes: say so if it does.

## What the work is

Two commits on `main`, read body-free:

| Commit | Subject | In scope |
|---|---|---|
| `1595f531` | `ccapple: port the estate-root reader's fixes and add a whatsapp subcommand (210/780)` | `instruments/ccapple`, `instruments/test_ccapple.py`, `instruments/man/ccapple.1`, its rows in `instruments/README.md` and `docs/method/TOOLBOX.md`, its `CHANGELOG.md` entry |
| `75d7bfc2` | `ccapple: photos reads a Photos.sqlite copy's files from the right library` | `instruments/ccapple`, `instruments/test_ccapple.py`, `instruments/man/ccapple.1`, its `CHANGELOG.md` entry |

The queue pointer's path list omits `docs/method/TOOLBOX.md`; the first commit changed its
`ccapple` row, so it is in scope here.

First confirm the tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 75d7bfc2 HEAD || echo MISSING
python3 tools/coldsweep.py --root . --commit 1595f531 --path instruments/ccapple
python3 tools/coldsweep.py --root . --commit 1595f531 --path instruments/test_ccapple.py
python3 tools/coldsweep.py --root . --commit 1595f531 --path instruments/man/ccapple.1 \
  --path instruments/README.md --path docs/method/TOOLBOX.md --path CHANGELOG.md
python3 tools/coldsweep.py --root . --commit 75d7bfc2
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff,
and reading is atomic (rule 1). `coldsweep` leaves the board store and the session log out by
default; do not name the queue pointer or either intent record with `--path`. Judge the files as
they stand at your HEAD, not only the diff: when briefed (at `92ee87d3`), the instrument, its
tests and its man page had no commit after `75d7bfc2`; `CHANGELOG.md` and
`instruments/README.md` had later commits by other work.

**What it was built against.** Third-party on-disk formats, read and not owned: the WhatsApp
desktop app's `ChatStorage.sqlite` (`ZWAMESSAGE`, `ZWACHATSESSION`, `ZWAGROUPMEMBER`, and
the media table it says it never joins), and the Apple stores the port touches (Contacts,
Reminders, Calendar, Notes, Photos with its `originals/` tree and `search/psi.sqlite`, Home);
SQLite's `immutable=1` open and its `-wal` file; and the source reader the port merged from,
which is not in this repo (judge the port as code here, not as a diff against that source).

## The claims the work makes

Extracted from the code, man page, `--help` and CHANGELOG entries, not evaluated. They are the
authors' claims to test, not settled scope. Name your own load-bearing assumptions first
(lens 1).

- **`whatsapp` reads the right rows.** `--chat` is the first filter: a name matched accent- and
  case-insensitively as a substring of the chat name, where a chat named exactly as asked wins
  over longer names; a phone number matched on its last nine digits against one-to-one chats; a
  full JID matched exactly. No match is exit 2; several matches are exit 2 unless
  `--all-matches`. Then `--since`, `--until` (inclusive of that day) and `--text` (body only, a
  caption not searched).
- **`whatsapp` attributes each message rightly.** Own messages read "me"; a group message's
  sender comes from the group-member row's contact name, then first name, then the push name,
  then the member JID; a one-to-one message's from the chat's partner name, then the push name,
  then the sender JID. Session type 1 is a group; the code's comment names 2 and 3 as hidden
  and status/broadcast rows.
- **`[attachment]` and `[no text]`.** A row is media when its type is non-zero *and* it links a
  media row; a text-less row that is not media is `[no text]`.
- **No key material.** The media table is never joined and no column of it is selected; every
  query names its columns.
- **Freshness is reported.** Every search prints each store's newest message time on standard
  error and in `--json` as `newest_message`; `status` shows it; a container that exists but
  holds no store is named, never assumed.
- **Two stores merge.** The personal and the business app's stores are both searched, merged by
  date, each row naming its container.
- **The port, for every subcommand.** A pending write-ahead log beside any store a search opens
  is one standard-error line per store and `wal_pending_kb` in `--json` and `status` (`AX5`).
  A missing or wrong Contacts or Reminders store exits 1, never "(no matches)" (`AX6`, `CA1`).
  `--person` naming several distinct contacts is exit 2 listing them unless `--all-matches`; one
  match is named on standard error; one name in two address-book sources is one person (`AX7`).
  `--json` for a search is `{rows, truncated, wal_pending_kb}` (plus `newest_message` for
  `whatsapp`), not a bare list; a search cut at `--limit` says so. Filters see past the
  400-character clip on calendar and reminder notes; all-day events compare by date; a name read
  from a store is quoted before it goes back into SQL; a `sqlite3.Warning` is a store error; the
  note cap is 4 MiB; `home --homes` refuses `--room` and `--text`; Contacts also reads the
  top-level "On My Mac" store; a threat list sits in the docstring.
- **The Photos library fix.** `photos --library PATH` names the `.photoslibrary` whose files a
  `--db` copy is checked against; without it, a `--db` not inside a `.photoslibrary` checks
  the live library and says so on standard error; a `--library` that is not a directory exits 1.
  A `--db` inside a `.photoslibrary` is unchanged. `status()` takes the root through its Python
  API only. The search index is still read beside `--db`.
- **Docs.** The CHANGELOG entries' adopter action (a `--json` caller must read `.rows`), the man
  page's EXIT STATUS ("This holds for every subcommand, Contacts and Reminders included"), the
  README and TOOLBOX rows, and the `--help` digest agree with the code.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
real behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the findings of `160/989` and `160/1000` other than `AX5`, `AX6`, `CA1` and
`AX7` (still owed to the principal), except where this delta changed the code they describe;
fix (3) of `210/810`, the copy-and-checkpoint mode, which is not built; the source reader the
port came from.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Among the places to look: that the WhatsApp layout the code reads (which column names a
   group sender, what each `ZSESSIONTYPE` means, what `ZMESSAGETYPE` non-zero with a
   `ZMEDIAITEM` link means) holds on the app's current version, when the fixtures were built
   from the authors' own reading of it; that a substring match on a chat name with an
   exact-name tiebreak finds the chat the caller meant and never hides a second one; that the
   ambiguity rule holds when the matches sit in different stores; that "newest message" read
   from the main file is an honest freshness line when newer rows sit in the log; that a copy's
   files are rightly checked against the live library by default; that changing `--json` from a
   list to an object is safe for every caller.
2. **Correctness & quality.** For each of `AX5`, `AX6` (all four of its probes), `CA1` and
   `AX7`: re-run the finding's own probe against the code at HEAD and say whether it is answered
   in full, in part, or not. Drive `search_whatsapp` and the CLI on crafted stores in your
   scratchpad: a status/broadcast session, a group whose member row is missing, a one-to-one
   chat whose partner name is empty, a name matching one chat in each of two stores, a media
   row with a caption, a store whose only newer rows are in its `-wal`, a `--db` pair where one
   file is not a WhatsApp store. Check `_cap`'s off-by-one for every subcommand (the extra row
   is first for messages and `whatsapp`, last for the rest). Check the man page and `--help`
   against the code line by line: exit codes, `--json` shapes, the FILES list.
3. **Completeness / harvest.** Every other text that describes `ccapple` (V3, V4, V5): the
   README row and requirements paragraph, TOOLBOX, both CHANGELOG entries, the docstring and the
   man page, `install`. The test module: which of the claims above no test would red on if it
   broke (mutate the code and see), and whether the `AX6`/`CA1` exit-1 tests now cover every
   subcommand. Prior art: `messages --person`'s resolver, which `--chat` copies; whether the
   two now disagree.
4. **Security & privacy**, mandatory. This repo is public. At design altitude: a session reading
   other people's messages, with wrong attribution or a wrongly resolved chat as the worst
   failure; over-collection (what a wide filter with a high `--limit` returns; whether
   `--all-matches` or `--text` alone across every chat reaches beyond what was asked); what
   `status` and the standard-error lines print (paths, chat names, contact names) and where
   that travels. At code altitude: every SQL statement built with `%` (identifiers, `IN`
   lists, the quoted join-table names) for injection from a crafted store; whether any column
   of the media table or any key or blob column can reach output; whether anything writes (the
   `immutable=1` open, no `-wal` created); `--db` and `--library` as paths. Check against OWASP
   ASVS (V5 validation, V8 data protection, V12 files) rather than memory. `/security-review`
   reads the session's pending diff, not a landed commit: discharge it in one line with grounds
   and do this lens by hand. Never run it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran these once, 2026-12-06 03:30–03:31 UTC at `92ee87d3`,
load average about 9 on 12 cores. Check `uptime` first: other sessions run on this machine.

```
cd instruments && python3 -m unittest test_ccapple
cd instruments && /usr/bin/python3 -m unittest test_ccapple
```

Observed: on Python 3.14.6, 188 tests in 25.9 s, OK; on `/usr/bin/python3` (Python 3.9.6), 188
in 27.3 s, OK. The instrument says it runs on 3.8 or later and was exercised on 3.9 and 3.14.

**Live reads**, read-only, on the principal's laptop, with Full Disk Access:

- `./instruments/ccapple status --json`, written to a file in your scratchpad and summarised to
  counts, `wal_pending_kb`, `newest_message` and the number of notes per store. The
  brief-writer ran it at 03:31 UTC; the result is in the held sibling. It prints store paths
  under the home directory: cite counts and roles only.
- If a WhatsApp store is found: its schema (`.schema` of the three tables, column names and
  types only), counts by `ZSESSIONTYPE` and by `ZMESSAGETYPE`, the count of rows by
  `ZMESSAGETYPE` against `ZMEDIAITEM IS NULL`, and of group rows with no member link. Counts
  and names of columns only; never a message, a name, a number or a JID. If none is found,
  say so, judge the layout claims from the code and fixtures, and mark the live layout check
  NOT RUN with that ground.
- A file listing (names and sizes, never content) of the WhatsApp group containers, if the
  status read shows none holds a store, to tell a moved store from an absent one.

**NOT RUN, and stay not run in the pass:** any `whatsapp`, `messages` or `contacts` search with
a filter that returns a real person's content; any write to a real store, its `-wal` or its
container; a copy of a real store (a copy of another person's messages is a new place for them
to sit). The layout claims are judged from schema and counts, which the authors also used.

## House rules for this run

- **Live systems:** read-only, and counts only. No content of any real store reaches the
  verdict, a log or a commit. No copy of a real store. Crafted stores go to your scratchpad and
  are deleted when the pass ends. No push beyond the orchestrator's own landing of the records,
  no write to GitHub.
- **Never print a secret** or any personal data: no message, name, number, JID or e-mail
  address from a real store, and no home path. Cite counts, column names and roles.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside
  your worktree and scratchpad.
- One heavy process at a time, foreground, with a long timeout.
- This pass is pending while you run it: anything you write to a pointer or a commit subject
  before act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This
  repo is PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Review deep, not fast: a finding needs a probe or a re-derived figure behind it, and says
  whether it is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a finding is fixed
  before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever
your spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway,
disclose what. Do not run `ccopen` at start-up: it prints session-file names.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every
prior verdict in `docs/reviews/` (the four findings this pass checks are quoted above), every
item under `docs/roadmap/160-doctrine-review-owed/` beyond its title (the queue pointer carries
the authors' bar answers and questions), both landing commits' message bodies, and beyond their
first line:

- `docs/roadmap/210-instruments-open-features/780-ccapple-level-with-shed-reader-and-whatsapp-subcommand.md`
- `docs/roadmap/210-instruments-open-features/810-ccapple-photos-db-copy-reports-every-file-not-on-disk.md`

(the intent records, carrying the authors' account and measurements; the principal's words that
bear on this pass are quoted above from them). The board index, `docs/ROADMAP.md`, lists items
by title; read no further in it than a title. Do not read the authoring sessions' transcripts.

**This brief's held sibling is not in the tree.** Its file name is
`2026-12-06-0332-ccapple-whatsapp-and-port-cold.deferred.md`. Whoever orchestrates the pass
holds it outside the repo and every worktree and releases it to you only after your act 1 is
committed; by count it holds 7 questions, 10 facts of the authors' account, 4 measured facts and
9 observations of the brief-writer's. Never look for it in git history, other checkouts,
scratchpads or temporary directories. Run by hand with no orchestrator, you open it yourself, as
a deliberate second act, after act 1 is committed, and disclose when.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/780-ccapple-level-with-shed-reader-and-whatsapp-subcommand.md \
  --also-exclude docs/roadmap/210-instruments-open-features/810-ccapple-photos-db-copy-reports-every-file-not-on-disk.md \
  --also-exclude docs/ROADMAP.md \
  "ccapple|whatsapp|WhatsApp|ChatStorage"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first: the re-run lines, then the live reads. Work the lenses
and your own assumptions. Append your verdict below a `---` divider in THIS file: provenance
repeated (how you were spawned, your tier and the model you find yourself running as, any
orchestrator with its spawn prompt, what you read, the UTC day, the HEAD you pinned), per-lens
answers, a line each for `AX5`, `AX6`, `CA1` and `AX7` saying answered in full, in part or not,
with the probe, V1–V7 each answered or discharged with grounds, each load-bearing assumption
damaged or confirmed with its probe, findings with stable IDs (prefix `WZ`), severities (MAJOR /
MODERATE / minor / note) and the *reproduced* / *risk* label, an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts and the MAJOR count first, a re-run ledger, a
live-behaviour ledger (each NOT RUN with its grounds), the method record `REVIEW.md` § *The
lifecycle* requires, and a follow-up checklist. Then STOP: act 1 is committed, unrevised,
**before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen both landing commits' bodies. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions,
the authors' account and the brief-writer's observations, any finding formed at reconcile
marked as such with a `WZ` id after your last, and the overall line restated, MAJOR count
first. Never revise act-1 text. Then the sibling is folded in below the reconcile, minus
anything private it names (it says what).

Record every finding and apply none; rule 3 decides who rules on each. Counsel per finding is
welcome, labelled as counsel and kept beneath it. Under the overall verdict, say plainly in
three lines, for a reader deciding whether to trust a `whatsapp` result: whether a message can
be shown under the wrong sender or from the wrong chat; whether a search can return a chat or
person the caller did not ask for; and whether `AX5`, `AX6`/`CA1` and `AX7` are now answered.
