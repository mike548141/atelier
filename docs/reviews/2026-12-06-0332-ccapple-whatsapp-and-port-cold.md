# Cold review — `ccapple whatsapp`, the port that brought `ccapple` level with its source, and the Photos library fix (`160/2020`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2020-rule-4-cold-pass-queued-ccapple-whatsapp-and-the-port.md`
**Status:** ACT 1 WRITTEN, 2026-12-27 — the cold pass ran on Fable; its verdict is below the
divider: Not ready to use, 1 MAJOR, 8 MODERATE, 8 minor, 3 notes (`WZ1`–`WZ20`). Act 2, the
reconcile against the held sibling (7 questions, 10 facts, 4 measured facts, 9 observations, by
count), has not run. No finding is decided or applied.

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

---

## Verdict — act 1 (2026-12-27 UTC)

**Overall: Not ready to use** (the brief's older word for it: FAIL). **1 MAJOR**, 8 MODERATE,
8 minor, 3 notes: 20 findings, `WZ1`–`WZ20`. The MAJOR is in `whatsapp`'s naming of group
senders. The port and the Photos library fix do what they claim, with findings to decide. The
review finished; this line judges the work, not the review.

For a reader deciding whether to trust a `whatsapp` result:

1. **Wrong sender or wrong chat: yes, both can happen.** In a group, on the layout the live store
   has today, two different senders read as one name (238 of the 241 live group rows not sent by
   the operator), and a sender's own push name is printed as if it were a saved name (`WZ1`). A
   contact's status post is printed under the same label as the one-to-one chat with them
   (`WZ5`). One-to-one chats were not found wrong: all 332 live rows take the chat's own name.
2. **A chat or person the caller did not ask for: yes.** A name that matches one chat in each of
   two stores returns both without `--all-matches` (`WZ2`); `--person` joins two cards that share
   a display name and says one name (`WZ10`); with no `--chat`, or with `--all-matches`, status
   posts come back as chat lines (`WZ5`).
3. **The earlier findings:** `AX5` answered in full on its own probe; `AX6` answered in part
   (three probes of four; `WZ3`); `CA1` answered in full; `AX7` answered in full on its own probe,
   with a narrower case left (`WZ10`).

**NOT DONE, and why** (nothing else was skipped, sampled or cut short):

- **Any search with a filter against a real store**, any write, any copy of a real store: NOT RUN,
  the brief's bar. The live layout was judged from schema, counts and shapes only, so what the
  placeholder first name and the encoded push names of `WZ1` actually say was never read.
- **Two-store behaviour on a real machine**: NOT RUN. This machine has one WhatsApp store (the
  business container holds none), so `WZ2` and the merge were judged on crafted stores.
- **A run on Python 3.8**: NOT RUN, no 3.8 interpreter here. The source parses as 3.8.
- **Callers of `--json` in other repos**: NOT CHECKED, outside the worktree.
- **`--wal`** (commit `dc86dd06`, landed after this brief): not reviewed as a subject. The brief
  names it a non-goal as "not built"; it is built now (`WZ20`).
- **`/security-review`**: not run. It reads the session's pending diff; the delta is landed and
  the only dirty file is this brief. Lens 4 was done by hand.

### Provenance (V7)

- **Reviewer:** a fresh session started for this pass alone, running as model id
  `claude-fable-5-2` (Fable, the principal-named review tier; checked before any reading).
- **Spawned by** the per-pass orchestrator, headless Opus 5.5 session `304587b2` (off-tier,
  disclosed), itself started for this pass by drain session
  `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. As told to me: the orchestrator holds the context
  partition, commits the records, forms no finding and writes no severity; neither it nor the
  drain session wrote the brief or any of the work; neither is in the brief's barred set, nor
  started or instructed by any session in it. I was not started or instructed by a barred session.
- **Approval, as told to me:** the principal approved this pass as part of the weekly review drain
  on 2026-12-27 about 11:10 UTC, by typing the review run command with no further words. I have
  no way to check that from inside the pass.
- **The spawn prompt** is quoted whole at the end of this verdict (*Spawn prompt, as received*),
  with each absolute path replaced by `<WORKTREE>`, `<REVIEW_LOG>` or `<SCRATCHPAD>`. No release
  or resume message exists yet. The prompt gives process only: paths, the partition, the log, load
  rules, the deliverable's shape. Its one list of things to do ("each of `AX5`, `AX6` (all four
  probes), `CA1` and `AX7` re-run, the mutation checks, the man page and `--help` line by line")
  restates this brief's own lenses; it points at no risk and asks for no finding.
- **Contact:** none from any author session. No message reached me during act 1 but the spawn.
- **Worktree:** `atelier-160-2020-1753`, pinned at `163704c7` (2026-12-27 UTC). Written by me:
  this file and my review log, nothing else. Scratch held crafted stores and scripts only.
- **UTC day:** 2026-12-27, from 17:55 to 18:32.
- **The partition:** the held sibling was not looked for and not read. The session log was not
  read (`docs/sessions/` and the retired one-file index); `ccopen` and `cclive` were not run.
- **Exposure met, disclosed.** (1) The `CHANGELOG.md` entry of 2026-12-02, which the brief puts in
  scope, ends with the authors' statement that the port answers `AX5`, `AX6`/`CA1` and `AX7`;
  read as a claim to test. (2) The test module's comment at line 1530 lists the source reader's
  own cold-pass findings by number with a line each. (3) The brief's sweep printed one line of a
  board item outside the barred set (`docs/roadmap/420-…/060-…:249`, a question about the
  permission the instrument needs); nothing more of it was read. (4) Board index: three title
  lines naming `ccapple` were read, as titles. None of these steered a finding that I can see.
- **The tree moved since the brief.** The brief says no commit followed `75d7bfc2` on the three
  in-scope files. At my HEAD two do: `dc86dd06` (2026-12-14, `--wal`) and `475cbab9` (2026-12-15,
  one line of the test header). I judged the files as they stand, read both later commits
  body-free, and treated `--wal` as the brief's non-goal except where it changed what the delta
  claims (the `--json` object now has a fourth key, `wal_read_kb`; the notice's wording).

### Method

In order: the brief, whole; `REVIEW.md`, whole; the instrument at HEAD, whole (2,316 lines);
my own assumptions written down (below) before any probe; the two re-run lines; the live reads;
the test module, whole (2,343 lines); the man page, whole (692 lines); both landing commits and
the two later ones body-free through `coldsweep --commit`; the brief's tree sweep; the README,
TOOLBOX, ADR 0006, CHANGELOG and CI passages that describe the instrument; then probes on
crafted stores for each earlier finding and each item on the brief's probe list, 52 mutations,
`--help` and the man page line by line, and the ASVS chapters. Every command, file and line,
every result, and every point checked and not raised is in the review log, which is appended
below this verdict when the pass is folded. A third party can re-run it from that log; the
probe scripts are small and their whole behaviour is described there.

### Re-run ledger

| When (UTC) | Command | Result | Brief observed |
|---|---|---|---|
| 17:58:34–17:59:06, load ~10.7 | `( cd <WORKTREE>/instruments && nice -n 10 python3 -m unittest test_ccapple )`, Python 3.14.6 | 195 tests, 31.8 s, OK | 188, 25.9 s, OK |
| 17:59:06–17:59:31, load ~12.2 | the same with `/usr/bin/python3`, 3.9.6 | 195 tests, 24.0 s, OK | 188, 27.3 s, OK |

The seven extra tests are the later `--wal` commit's class (`WalIsReadFromACopy`). A subshell
`cd` was used because the module loads the instrument by relative path. **Disclosed:** these two
runs, as the brief wrote them, are not hermetic. Eight tests call `status()` with only some
stores overridden, so they open the machine's real stores and count rows (`WZ17`). Nothing is
printed unless an assertion fails, and none did. Every later run of the module in this pass set
`HOME` to an empty scratch folder.

### Live-behaviour ledger

Read-only (`mode=ro&immutable=1`, `query_only`), counts, column names and fixed constants only.
Full figures are in the log (L1–L14).

| Read | Result |
|---|---|
| `ccapple status --json` to a scratch file, summarised, file deleted | exit 0; 14 entries, all open read-only; a non-empty write-ahead log beside all 13 Apple entries (73 to 3,935 KB); WhatsApp: 1 store, 915 messages, 31 chats, 4 groups, log 0 KB, newest message dated 2026-12-25, 1 note (a second container that holds no store) |
| WhatsApp schema, the three tables | every column the instrument selects exists; also present and unread: a per-JID profile-name table (75 rows) and the media table |
| Sessions by `ZSESSIONTYPE` | 0: 25, 1: 4, 2: 1, 3: 1. Type 1 all carry the group server suffix; type 0: 20 phone-keyed, 5 keyed by `lid` (58 messages); type 3 is a per-contact status session |
| Messages by `ZMESSAGETYPE` against media link and text | 814 of 817 plain text rows link a media row; every other type links one except 26 type-10 rows and 2 type-6 rows |
| Group rows not from the operator, by member link | 241, all linked, none dangling |
| Which source the sender rule would use on those rows | contact name: 0; first name: 238; push name: 3. `ZCONTACTNAME` empty on all 16 member rows; the 9 non-empty `ZFIRSTNAME` are one five-character value shaped symbol, three capitals, symbol, on 4 distinct member JIDs |
| Sender collapse under the instrument's own rule (labels compared, never printed) | the busiest group: 238 rows from 2 senders (115 and 123), 1 label |
| `ZPUSHNAME` shape | non-empty on all 915 rows; none holds a space; 501 rows from 28 sessions share one four-character value; every other value is 12 or more base64-alphabet characters |
| Chat names | 28 distinct; 1 carried by two sessions (a one-to-one chat and a status session) |
| `-wal`, `-shm` beside the store | present before and after the reads; nothing created |
| The brief's container file listing | not triggered: a container holds a store |

NOT RUN: every search with a filter against a real store, every write, every copy, `--wal`
against a real store (it copies one). Ground: the brief's bar.

### The four earlier findings, re-run at HEAD

- **`AX5` — answered in full on its own probe.** A row committed only to the log (a real WAL-mode
  store, copied with its `-wal` while the writer was open) reads "(no matches)", exit 0, on all
  eight subcommands, and each now prints one standard-error line naming the store and the log's
  size, with `wal_pending_kb` in `--json`; `status` carries the size per store. A gap of the same
  class remains on the refusal exits (`WZ9`).
- **`AX6` — answered in part.** Probe 1 (empty home): exit 1 for all eight subcommands. Probe 2
  (unlistable folder): exit 1, contacts and reminders. Probe 3 (no such table): exit 1, "is not a
  Contacts store". **Probe 4 is not answered:** with Messages present and Contacts absent,
  `messages --person alex` still exits 2 "no contact with a phone or email matches 'alex'", the
  words the finding quoted (`WZ3`).
- **`CA1` — answered in full.** `contacts` and `reminders` exit 1 under an empty home and with the
  store's folder unreadable. Each of the eight subcommands has an exit-1 test for a missing store,
  and removing the guard reds them (M19, M29, M30). They sit in four tests, not the one
  empty-`HOME` test the older record names.
- **`AX7` — answered in full on its own probe.** Two contacts sharing a substring: exit 2, both
  named; `--all-matches` unions and names them; one match is named; one name in two sources is
  one person; a test with two contacts sharing a substring exists. Left over: two cards with one
  display name are joined in silence (`WZ10`), and the refusal's list is not capped (`WZ8`).

Whether this delta changed code that any *other* finding of `160/989` or `160/1000` describes
cannot be told before act 2: those verdicts are barred until then.

### My assumptions, named before probing, and what became of each

| | Assumption the work rests on | Result | Probe |
|---|---|---|---|
| A1 | The WhatsApp layout: type 1 is the only many-sender session; the member row names a group sender; non-zero type with a media link means media | **Damaged.** Type 1 is the group kind and every group row has a member link (live, 241 of 241). The member row's name columns do not name the sender (live). The media link is on 814 of 817 text rows | L4–L8; `WZ1`, `WZ6` |
| A2 | A name shown as `from` identifies a person | **Damaged** | W1, W2, L9; `WZ1` |
| A3 | Resolving `--chat` one store at a time is enough | **Damaged** | W6; `WZ2` |
| A4 | The exact-name tiebreak finds the chat meant and hides nothing needed | Holds for one exact match; the other matching chats are not mentioned; a name on two sessions is refused as "X, X" | W5, W6; `WZ5`, `WZ12` |
| A5 | Two cards with one display name are one person | **Damaged** in the narrow case | `WZ10` |
| A6 | Listing every matching name at a refusal is safe | **Damaged**: the list ignores `--limit` | `WZ8` |
| A7 | The log notice and freshness line reach the caller wherever rows can be missing | Confirmed on success, all eight; **damaged** on refusals | `WZ9` |
| A8 | One table's presence tells the store from a wrong file, and one right file among several is enough | Confirmed for one file; a wrong file beside a right one is skipped in silence | `WZ13` |
| A9 | A copy of `Photos.sqlite` is rightly checked against the live library by default | Confirmed, and said on standard error each time | `p_photos.py` |
| A10 | The `--json` change breaks no caller | Confirmed in this repo (none found); other repos not checked | grep |
| A11 | The read-only open never writes | Confirmed: 12 commands, 14 files, every hash unchanged; live `-wal`/`-shm` untouched | `p_misc.py`, L14, M48 |
| A12 | The fixtures model the real store | **Damaged**: the fixture has contact names on member rows, readable push names, no `lid` key, no status session, no text row with a media link; the live store differs on each | L4–L9; `WZ18` |
| A13 | The newest message time read from the main file is an honest freshness figure | Confirmed with the log notice beside it; live dates hold no NULL and none in the future | AX5 probe, L12 |

### Lens 1 — approach and assumptions

The port's approach is sound: one door to every store, one place that reports the log, one
guard for a missing store, one cap. The Photos fix takes the cheapest right default and says so
each time. `whatsapp` is built as a copy of `messages`, and that is where it goes wrong: the
`messages` reader leans on Apple's address book to name people, and `whatsapp` assumes the
WhatsApp store carries the same thing in its member rows. On the live store it does not (A1, A2,
A12). The layout section of the docstring sits under a heading that says the layouts were
"observed on macOS 26, not assumed"; for the sender columns the live store does not bear that
out. The second weak joint is that everything is decided per store (A3), and the third that the
store has session kinds the code names in a comment and then treats as chats (`WZ5`).

### Lens 2 — correctness and quality

The port's claims hold under probe, with three exceptions: `messages --person` with no Contacts
store (`WZ3`), the compact date form on `calendar` (`WZ11`, a crash the port introduced), and the
refusal exits skipping the log notice (`WZ9`). `_cap` is right for every subcommand at N-1, N and
N+1 rows and across two merged stores. The `--json` object, the truncation line, the quoted
identifiers, the `sqlite3.Warning` arm, the 4 MiB cap, the `--homes` refusal, the raw-text
filters and the all-day comparison all behave as claimed. The Photos fix behaves as claimed in
every case tried. `whatsapp` reads the right rows for a chat found by name or full JID in one
store; its sender naming, its number matching, its handling of status sessions and its media
label do not hold against the live layout (`WZ1`, `WZ4`, `WZ5`, `WZ6`). Man page and `--help`
against the code: see `WZ19` and the log.

### Lens 3 — completeness and harvest

Mirror texts: the README row and requirements paragraph, TOOLBOX, both CHANGELOG entries, the
docstring and `--help` were updated and agree with the code, except the man page's FILES list,
ADR 0006 and the adopter action (`WZ19`). `install` links man pages by glob and needed no edit;
CI discovers the test module. Tests: of 52 mutations, 39 are caught and 13 survive, all 13 in
`whatsapp`, among them the whole order of the sender rule (`WZ18`). The exit-1 tests now reach
every subcommand. Prior art: `--chat` copies `--person` in outline and the two now disagree in
four ways (`WZ12`).

### Lens 4 — security and privacy

*Design altitude.* The worst failure is the one found: a wrong or shared name on another
person's words (`WZ1`). Wrongly resolved chats: `WZ2`, `WZ5`. Over-collection: a wide filter with
a high `--limit` is a bulk read, which the docstring and man page say plainly; `--text` alone
reads every chat, groups and status posts included, by design; the refusal list is the one
place that ignores the cap (`WZ8`). What travels: `status` prints paths under the home folder,
counts, a time and a container's folder name, and no chat or contact name (pinned by a test and
by reading); every search's standard error prints full store paths and the resolved or refused
names, so those reach the transcript even for a `--json` caller. The threat list in the
docstring leaves out the threat that grows most with this subcommand: text written by other
people, strangers included, read by a session that can act (`WZ14`).

*Code altitude.* SQL: every caller value and store value is a bound parameter; the `%`-built
parts are `?` lists, `int()`-cast entity numbers, module constants and quoted identifiers; a
crafted chat name and a crafted `--chat` could not change a statement. Key material: no query
names the media table or any blob column of the three tables; a planted sentinel reached no
output. `ZPUSHNAME`, which the live store fills with encoded strings of unknown content, can
reach output as a sender name (`WZ1`). Writes: none in the delta; the URI is percent-quoted and
a path full of URI metacharacters opened read-only and left its folder unchanged. `--db` and
`--library` are the operator's own paths. A path built from a store's own columns is reported
as viewable without a check that it stays inside the library (`WZ16`, older code).

*ASVS 4.0.3, read from the project's repository, not from memory.* 5.1.3/5.1.4 (validate input):
`--limit`, dates and `--near` are validated, with the `calendar` date gap (`WZ11`); values from a
crafted store are not type-checked (`WZ16`). 5.2.2 and 5.3.1 (sanitise; encode for the output
context): JSON output is encoded; text output and standard error are not (`WZ14`). 5.3.4/5.3.5
(parameterised queries; context encoding where not): met. 5.3.8 (OS commands): none are run.
8.1.1/8.1.2 (caches and temporary copies): none in the delta (`--wal` makes one; `WZ20`). 8.3.4
(identify sensitive data, keep a policy): the floor text does this; ADR 0006 does not yet name
WhatsApp (`WZ19`). 8.3.5 (audit without logging the data): standard error carries names (above).
12.1.2 (cap decompressed size): met, 4 MiB. 12.3.1/12.3.2 (file names from untrusted metadata):
`WZ16`.

### V1–V7

- **V1** claims stronger than evidence: "observed … not assumed" and "Group messages name their
  sender" (`WZ1`); EXIT STATUS "holds for every subcommand" and the CHANGELOG's "answer … `AX6`"
  (`WZ3`, `WZ19`); the test header's "No real Apple data is read" (`WZ17`).
- **V2** re-run: both test lines; "exercised on 3.9 and 3.14" (re-run on both); "3.8 or later"
  (syntax only, see NOT DONE); the layout claims, re-read from the live store by counts.
- **V3** mirror sites swept: see lens 3; gaps in `WZ19`.
- **V4** one fact, one home: the default store list lives in `DEFAULT_PATTERNS`, the docstring and
  the man page's FILES, and the third has drifted (`WZ19`). Exit codes and the `--json` shape agree
  across docstring, man page and code.
- **V5** contradictions: man EXIT STATUS against behaviour (`WZ3`); "refused without
  `--all-matches`" against two stores (`WZ2`); "every search stops at `--limit`" against the
  refusal list (`WZ8`); the test header against the tests (`WZ17`). Cross-reference checked for
  the rule it reaches: the man page's NOTES cite ADR 0006; the rule reached there is the
  admission of a reader of seven Apple stores with its controls; WhatsApp is not in it (`WZ19`).
- **V6** lens 4 above; `/security-review` discharged with grounds under NOT DONE.
- **V7** provenance above. Weighed: the orchestrator is off-tier and disclosed; its prompt is
  process only; the approval and the barred-set check are as told to me and not checkable from
  inside the pass.

### Findings

Each is labelled *reproduced* (shown happening: a command, a red test, or a live count) or
*risk*. Severity and class are mine; rule 3 decides who rules. Counsel is counsel, kept beneath.
Line numbers are `instruments/ccapple` at `163704c7` unless a file is named.

**`WZ1` — MAJOR, reproduced. On the live layout `whatsapp` cannot tell group senders apart, and
it prints a sender's own push name as if it were a saved name.**
The rule (995–996) takes the member row's contact name, then first name, then the message's push
name, then the member JID. The docstring (321–328, under a heading at line 95 that says the
layouts were "observed … not assumed"), the man page ("Group messages name their sender") and
the CHANGELOG all claim this names the sender. On the live store, by count: the contact name is
empty on all 16 member rows; the first name, where set, is one identical five-character value
shaped like a placeholder, on four different member JIDs; so in the busiest group 238 rows from
two senders (115 and 123 rows) come out under one label. That is 238 of the 241 group rows not
sent by the operator. The third source is no better: no push name on the live store reads as a
name (501 rows share one four-character value, the rest are long base64-shaped strings), and the
rule would print it as the sender. A crafted store with the same shape shows it (W1: two members
read `<XXX>`, two read as raw tokens). Where a push name is readable it is the sender's own
choice, yet a row carries no sender id and no mark, so a stranger in a group whose push name is
a contact's name reads exactly as that contact (W2). The store does hold readable per-JID names
in a table the instrument does not read (two distinct names for those two senders). No test
would notice: reordering or dropping any source of the rule leaves all 195 green (M01–M04).
*Criterion:* the brief's worst failure (wrong attribution); the claim "attributes each message
rightly"; V1. *Class:* an issue; it is also silent, and the harm lands on other people.
*Counsel:* put a stable sender key in every row; never let two member rows share a label
without saying so; mark a self-declared name as one; read the profile-name table or say plainly
that group senders cannot be named on this app version; rebuild the fixture from the live
store's shape; pin the rule with tests.

**`WZ2` — MODERATE, reproduced (crafted stores). A name that matches one chat in each of two
stores is searched in both without `--all-matches`.**
`_wa_matching_chats` (910–938) counts matches inside one store; nothing counts across stores
(954–966). W6: "Sam Sample" in the personal store and "Sam Other" in the business store,
`--chat sam`: exit 0, both chats' rows, standard error "resolved to: Sam Other, Sam Sample". The
same two chats in one store: exit 2, refused. The docstring, the man page and `--help`
("default: refuse") state the refusal without that exception, and the test
`test_two_stores_merge_by_date_and_name_their_container` pins the cross-store merge as wanted.
On this machine it is latent (one store). *Criterion:* the claim; the `AX7` class in the new
subcommand. *Class:* an issue on two stores; privacy. *Counsel:* resolve across all stores
first, refuse on more than one chat unless `--all-matches`, and name each resolved chat's store.

**`WZ3` — MODERATE, reproduced. `AX6`'s fourth probe is not answered: `messages --person NAME`
with no Contacts store still blames the name.**
`run()` checks the Contacts store only when `--contacts-db` is given (2248–2249); otherwise an
empty list reaches `resolve_person_detail`, which raises "no contact with a phone or email
matches" (806–807), exit 2. Shown three ways: no address-book folder, the folder unlistable, the
default source lacking the table. With no `--person`, the same missing store means senders show
as raw handles and nothing says why. The man page's EXIT STATUS says a missing store "is never
answered as no matches" for every subcommand, and the CHANGELOG says the port answers `AX6`. The
principal's answer of 2026-12-02 counted `AX6` as answered on that footing; whoever puts this
to him names that answer. *Criterion:* `AX6` as quoted in this brief; V1, V5. *Class:* an issue.
*Counsel:* when `--person` is a name and no Contacts store is readable, exit 1 naming Contacts;
say once when names could not be resolved for display; add the probe as a test.

**`WZ4` — MODERATE, reproduced (crafted store; live count). A phone number cannot find a
one-to-one chat the store keys by `lid`.**
A number matches only a session whose JID ends in the phone server suffix (927). Five of the 25
live one-to-one sessions (58 messages) are keyed by `lid`, which holds no number. For those,
`--chat <number>` answers "no WhatsApp chat matches", exit 2, as if the person had no chat. The
docstring, man page and `--help` offer the number as a way to name a chat with no such limit.
The same suffix means a group member's fallback label can be a `lid` number that looks like a
phone number and is not one. *Criterion:* the claim; a refusal that states a falsehood. *Class:*
an issue. *Counsel:* say in the refusal how many chats cannot be matched by number, and in the
docs that a `lid`-keyed chat is found by name or full JID.

**`WZ5` — MODERATE, reproduced (crafted store; live count). Status sessions are treated as
chats.** The live store has a status session (type 3) whose name is the same as a one-to-one
chat's. On a crafted store of that shape, `--chat '<that exact name>'` is refused, "matches 2 WhatsApp chats
(X, X)", with advice to narrow a name that cannot be narrowed; `--all-matches` then returns the
status post as one more line under the chat's label; and a search with no `--chat` returns
status posts as chat lines. Nothing in a row says which kind of session it came from. The code's
own comment (898) names types 2 and 3 and nothing acts on them. No fixture has such a session;
treating every non-zero type as a group leaves the tests green (M05, M49). *Criterion:* the
brief's "from the wrong chat". *Class:* an issue. *Counsel:* leave status and broadcast sessions
out unless asked, or mark each row's session kind; prefer the chat over its own status session.

**`WZ6` — minor, reproduced. `[attachment]` rests on a link that nearly every row has.**
A row is media when its type is non-zero and it links a media row (1005). Live: 814 of 817 plain
text rows link a media row, so the link tells nothing and the rule is in effect "type is not 0".
Text-less rows of type 10 (6 live), 12, 14 and 19 with a link print `[attachment]`; a link
message with text carries `attachments: true`. The man page says rows with no text and no media
are the `[no text]` ones. M07 survives. *Counsel:* decide by an observed list of types and print
an unknown type as itself.

**`WZ7` — minor, reproduced. In text output a row does not name its store.** The JSON row has
`store`; `render_text` (1977–1979) prints time, sender, chat, body. Two chats with one label in
two apps merge into one thread to the eye. *Counsel:* print the store when more than one was read.

**`WZ8` — minor, reproduced. A refusal lists every matching name, whatever `--limit` says.**
`--person` (810–811) and `--chat` (936–937). Sixty matching contacts with `--limit 1`: 60 names
on standard error. The floor says every search stops at `--limit` and that the tool "holds the
line against an accidental dump"; `--person a` on a large address book is one. *Counsel:* list
at most `--limit` names and say how many more matched.

**`WZ9` — minor, reproduced. The log notice is skipped on the refusal exits.** The notices print
after the `try` (2291–2298); both `except` arms return first (2285–2290). A chat that exists only
in the log: "no WhatsApp chat matches", exit 2, no notice. A contact only in the Contacts log:
"no contact … matches", no notice. `notes --full` with its one match in the log: "matched 0", no
notice. On this machine every Apple store has a pending log all the time. *Counsel:* print the
notices for the stores already opened before returning 1 or 2.

**`WZ10` — minor, reproduced (crafted store); a risk as to harm. Two cards with one display name
are joined without a word.** Contacts are keyed by folded display name (803–805), which is right
for one person synced into two sources and wrong for two people named alike. Two cards "Alex
Example" with different numbers: both people's rows return, standard error names one, and every
row's `from` is the same name. *Counsel:* say how many cards and handles were joined.

**`WZ11` — MODERATE, reproduced. `calendar --since 20260509` ends in a Python traceback.**
`parse_day` accepts `YYYYMMDD`; the port's `_typed_day` (1124–1126, called at 1104–1105) parses
the same text with the dashed format only, so any `calendar` search with a compact date raises
`ValueError`, exit 1 with a traceback. The man page, the `--help` epilogue, the docstring and the
README's flag table all promise the compact form. `messages` and `notes` take it. No test covers
it. *Class:* an issue, loud. *Counsel:* take the date from `parse_day`'s result; test both forms.

**`WZ12` — note. `--chat` and `--person` no longer resolve alike, and some chats cannot be named.**
`--person` wants every word, in any order; `--chat` wants the typed text as one substring
("example alex" finds the contact and not the chat). `--chat` has an exact-name tiebreak that
`--person` lacks, and it does not mention the other chats that contained the name. `--person`
treats one name across sources as one; `--chat` never looks across stores (`WZ2`). A chat name
holding an at sign is read as a JID. An unnamed group is labelled by a number that `--chat`
cannot match; only a full JID reaches it, and no output prints a JID. `--all-matches` with no
`--chat` is accepted and does nothing.

**`WZ13` — minor, reproduced. A wrong file beside a right one is skipped without a word.**
`require_store` passes when any one file holds the table (2194–2208); the searches then skip the
others (716–717, 958–959, 1201–1202). Right for the default sources, where an empty one is
normal; for a `--db` the caller typed, the result is "(no matches)", exit 0, with a named file
never read. For `whatsapp` the only trace is "the newest message in <file> is unknown". A store
with the message table and no session table answers `--chat` with "no WhatsApp chat matches",
exit 2. *Counsel:* name each `--db` file that was skipped, on standard error.

**`WZ14` — MODERATE, risk (the forging is shown on a crafted store). Text from other people
reaches the terminal raw, and the threat list does not name what that text can do.**
Names go to text output and standard error unchanged (1976–1979, 2253, 2259, and the two refusal
messages); only bodies have their whitespace collapsed. A chat name holding a newline prints a
second line shaped like the tool's own "resolved to" line, on standard output and standard
error; a push name holding one prints a line shaped like another person's message; an ESC byte
in a body reaches the terminal. `--json` is safe. Whether the app lets such characters into a
group subject or a name was not tested. Beyond characters: the docstring's threat list (52–63)
covers crafted stores, hostile blobs, credential columns and wide names, and leaves out the
plain case that anyone who can send the operator a WhatsApp message writes text that a session
with a shell will read. `REVIEW.md` lens 4 makes an absent enumeration the finding. *Criterion:*
ASVS 5.2.2, 5.3.1; lens 4. *Class:* a risk of the security-hole kind. *Counsel:* replace control
characters in every store-derived string outside `--json`; add both threats to the list with
where each is, or is not, answered.

**`WZ15` — minor, reproduced. `status` now exits 1 on any Mac without WhatsApp desktop.** `status`
exits 1 when any store is missing (2236), and `whatsapp` joined its list (1927). Seven Apple
stores present, no WhatsApp: exit 1. The man page states the rule in general; the CHANGELOG's
adopter action names only the `--json` change. *Counsel:* name it in the adopter action, or treat
an app that is not installed apart from a store that cannot be opened.

**`WZ16` — note. Smaller things, each shown in the log.** (a) Refusals raised after the store
lookup exit 1, not 2, on a Mac with no store: `home --homes --room x`, `contacts --phone abc`, a
bad date. (b) `--library` accepts any directory; a wrong one reads every file "not on disk" with
no note, the original defect's symptom. (c) `--text` on a bare copy fails with "unable to open
database file" and does not name the index. (d) A crafted store with a text date ends in a
traceback: only `sqlite3` errors are caught (2288). (e) A crafted `ZDIRECTORY` of `/etc` makes
`photos` report `/etc/hosts` as the viewable original (1599; the join is older than this delta;
ASVS 12.3.1). (f) The JSON `store` label is the folder name (986), so two `--db` files in one
folder cannot be told apart. (g) The man page's `.TH` date is 2026-12-02; the page changed twice
since.

**`WZ17` — MODERATE, reproduced. Eight tests read the machine's real stores; the test file says
none does.** `instruments/test_ccapple.py` lines 5–10: "No real Apple data is read … The tool is
never pointed at the machine's real stores". Eight tests call `status()` with only some stores
overridden, so the rest resolve the real default paths: three older ones (lines 985, 1177, 1209)
and five in the `WhatsApp` class this delta added (2132–2179). Counted by wrapping `open_ro`: per
test, up to five Contacts sources, Messages, Calendar, three Reminders stores, Notes, Photos
(with one `stat` per asset), Home and, for the older three, the WhatsApp store. They only count
rows, and print nothing unless an assertion fails, but on a public repo anyone who runs the
suite from a terminal with Full Disk Access has their stores opened against the file's own
promise. It is also why the suite takes 24 to 32 s here against 9 s with an empty `HOME`. *Criterion:* V1; the instrument's own floor.
*Class:* an issue. *Counsel:* make the base test case patch every default glob, as `_Cli` does.

**`WZ18` — MODERATE, reproduced (mutation). The tests do not pin the claims `whatsapp` can be
most wrong about.** Thirteen single-site mutations leave all 195 tests green: the sender rule
reordered, shortened or stripped of its fallback (M01–M04); every non-zero session type a group
(M05, M49); media by link alone (M07); the exact-name tiebreak with several exact names (M10);
a number matching group JIDs (M12); a JID matching as a substring (M13); `--text` also searching
push names, against "body only" (M15); the merged rows not cut to the limit across stores (M21);
a name matching as a prefix only (M50). The fixture (lines 189–216) was built from the authors'
reading and departs from the live store on every point `WZ1`, `WZ4`, `WZ5` and `WZ6` turn on. All
24 mutations of the port and the Photos fix were caught; of the 28 in `whatsapp`, 15. *Criterion:* the brief's lens 3; "a
wrong test verifies nothing". *Counsel:* fixtures shaped on the live schema; one test per source
of the sender rule; a status session; a `lid` chat; a text row with a media link; two stores.

**`WZ19` — minor. Texts that drifted or claim too much.** (a) The man page's FILES omits the
top-level address-book store the port made a default (374–375); the docstring has it. (b) ADR
0006's addendum, which the man page cites as the instrument's ground, admits a reader of seven
Apple stores and names the Home store's credential columns; reading a third party's store of
other people's messages on a second network is not recorded there. (c) The CHANGELOG's adopter
action omits three changes a caller can trip on: `--person` refusals where rows came before,
exit 1 for a missing Contacts or Reminders store, and `WZ15`. (d) The CHANGELOG's sentence that
the port answers `AX6`, and the man page's "This holds for every subcommand", are stronger than
`WZ3` allows. (e) The comment at 898 calls types 2 and 3 "hidden and status/broadcast rows";
live, 2 carries the broadcast suffix, 3 the status suffix, and hidden is a separate column.

**`WZ20` — note. The brief's non-goal is out of date: `--wal` is built, and this pass did not
review it.** The brief sets "the copy-and-checkpoint mode, which is not built" outside scope.
Commit `dc86dd06` (2026-12-14) built it in the same file: a mode that copies a whole store of
other people's messages into a temporary folder. ADR 0006 still lists copying the stores under
*Rejected*. No title in the board index names a pass on it; whether its intent record carries a
review line is for act 2 to read. I looked at it only where it touches this delta's claims.

### Checked and not raised

Key material and blob columns (no query names them; sentinel test and probe); SQL building;
writes and litter; the URI quoting of odd paths; `_cap` at every boundary; the `--json` object's
keys; the truncation line; the log notice on success for all eight; the freshness line beside a
pending log; one-to-one attribution on the live layout; group rows with a missing or dangling
member row (they read `unknown`, never a wrong name); a view posing as the message table; the
Photos fix in nine cases; `status` printing no name; both interpreters; the man page lint.

### Follow-up checklist

- [ ] `WZ1`: decide what a group row's sender is on the current app, and fix before `whatsapp` is
      next used on a group chat.
- [ ] `WZ3`: put `AX6`'s fourth probe to the principal with his 2026-12-02 answer beside it.
- [ ] `WZ2`, `WZ4`, `WZ5`: chat resolution across stores, by number, and around status sessions.
- [ ] `WZ11`: the compact date on `calendar`.
- [ ] `WZ14`: neutralise control characters; extend the threat list.
- [ ] `WZ17`, `WZ18`: hermetic base test case; fixtures shaped on the live schema; the 13
      surviving mutations.
- [ ] `WZ6`–`WZ10`, `WZ13`, `WZ15`, `WZ19`: decide each; `WZ12`, `WZ16`, `WZ20`: notes.
- [ ] Act 2: reconcile against the held sibling, the two earlier verdicts, the intent records and
      both commit bodies; say then whether this delta changed code another earlier finding
      describes, and whether `dc86dd06` carries a review line.

### Spawn prompt, as received

Quoted whole. Three absolute paths are replaced by the named placeholders and the long lines are
re-wrapped; no word is changed.

```text
You are the cold reviewer for one rule-4 review pass in the atelier repo. This message is your
whole instruction list, together with the brief it points you to.

## Who you are and what you review

- Item: `atelier:160/2020` — the cold pass on `ccapple whatsapp`, the port that brought `ccapple`
  level with its source, and the Photos library fix.
- Worktree: `<WORKTREE>` (pinned at mainline commit `163704c7` when you were spawned). Use absolute
  paths and `git -C "<WORKTREE>"` everywhere; never `cd`. Double-quote every path you put in a
  shell command, since a path may hold a space. Where the brief's commands say `cd instruments &&
  …` or `--root .`, run the equivalent with absolute paths (for example `python3 -m unittest` with
  the instruments directory set via `-s`/`PYTHONPATH`, or a subshell `( cd "<path>" && … )` only
  if nothing else works, and say so in your log).
- Brief: `<WORKTREE>/docs/reviews/2026-12-06-0332-ccapple-whatsapp-and-port-cold.md`. Read it in
  full first and follow it: its scope, four lenses, re-run obligation, live-read rules, house
  rules, deferred-reading bar and two-act process. Use `docs/method/REVIEW.md` in the worktree for
  the verdict's shape (rules 1–4, the standing checklist V1–V7, the lifecycle's method record,
  "When a finding is fixed before use").
- Your scratchpad for crafted stores and captures: make a fresh directory under
  `<SCRATCHPAD>/reviewer/` and delete what you made there when the pass ends.

## Start-up reading

Skip the repo's session-log step (`docs/sessions/`, `docs/SESSIONS.md`), whatever the repo's
CLAUDE.md read order says: the session log is on the barred list (REVIEW.md rule 2), and the
brief says so too. Do not run `ccopen` or `cclive`. If you meet any barred material anyway,
disclose what in the verdict.

## Provenance (put this in the verdict's provenance)

- Review tier: Fable, the principal-named review tier, checked at selection.
- You were spawned by the per-pass orchestrator, headless Opus 5.5 session `304587b2` (off-tier,
  disclosed), which was started for this pass by drain session
  `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. The orchestrator holds the context partition, commits
  the records, forms no finding and writes no severity. Neither it nor the drain session wrote
  the brief or any part of the work under review.
- Barred-set choice: the orchestrator checked the brief's barred list — authors `8cb0e068` and the
  run that started it; queue run `3649656e` with its workers and everything it started or
  instructed; brief-writer `1c299a20` and its starter `5ceec9c9` with every brief-writer that
  sweep started — and neither the orchestrator nor the drain session is among them, nor was
  either started or instructed by any of them. You were not started or instructed by any barred
  session.
- Approval: the principal approved this pass as part of the weekly review drain on Mon 2026-12-28
  ~00:10 NZDT (2026-12-27 ~11:10 UTC), by typing the review run command with no further words,
  his standing form for ordering the weekly drain. That is the approval of the review tier the
  brief says is owed.
- Quote this spawn prompt in the verdict's provenance (verbatim, or as an attached section), plus
  the act-2 release message and any resume message, so a reader can check the orchestrator formed
  no finding (REVIEW.md rule 4). The repo is PUBLIC: when quoting, replace each absolute path with
  a named placeholder — `<WORKTREE>` for the worktree path, `<REVIEW_LOG>` for the review log
  path, `<HELD_COPY>` for the held sibling's path, `<SCRATCHPAD>` for the scratchpad path — and
  say in the verdict that this was done.

## The model you run as

State in the verdict's provenance the model you find yourself running as (its exact model id as
you know it). If that is not a Fable model, stop at once, review nothing, write nothing, and
reply to the orchestrator saying so.

## The partition

The brief's held-back sibling was removed from the tree on purpose. Never look for it in git
history, other checkouts, scratchpads, temp directories or anywhere else. The orchestrator
releases it to you by message after your act 1 is committed.

## The review log

A review earns trust only if its method can be checked. Keep a running log at `<REVIEW_LOG>`
(outside the repo; create its directory if needed). Record: each check and its result, with the
exact command or file and line; each candidate finding with its evidence and the criterion that
decides it; each point checked and not raised. Enough for a third party to re-run your method
and reach the same verdict. No secrets, no personal data and no live captures in it (counts,
column names and roles only, per the brief). Keep the wording to checks and evidence. No file
should exist at that path when you start; if one does, do not read it — stop and tell the
orchestrator.

The log is private while the pass runs: until act 2 is saved no other session reads, edits or
comments on it or steers the review, short of the principal's order or to stop harm. At the fold
the orchestrator appends it verbatim to the review and deletes the file. If you are ever revived
mid-pass, read your own log first.

## What you may write

Only two things: the review log, and the brief file itself — act 1 appended below a `---`
divider, an updated Status line, at the file's own column width (about 100), absolute ISO 8601
dates from `date -u`, NZ English. No other file in the repo.

## Live systems

Read-only reads only, as the brief allows them (the `ccapple status --json` read, and schema and
counts of a WhatsApp store if one is found, with the brief's rules: counts and column names only,
never a message, name, number, JID, e-mail or home path). A verb of unsure effect counts as a
write. No live write of any kind, and no copy of a real store: a check that would need one is NOT
RUN, with the reason. If the machine lacks Full Disk Access for a read, mark it NOT RUN with that
ground. Allowlist fields before printing anything, because provider and store reads can carry
credentials or personal data, and leave no captures in scratch when you finish.

## Load

Several review passes run at once on this machine. Check `uptime` first. Run any test suite under
`nice -n 10`, one suite at a time, single process (no parallel runners), and prefer the targeted
tests a finding needs over re-running the whole suite — but the brief's re-run lines (the full
`test_ccapple` module on both interpreters) are an obligation, so run each of those once in full,
one after the other.

## The whole review

Do every part the brief and REVIEW.md ask for, in full, in both acts: each file read whole where
the brief says to read it, each re-run line run, each probe the brief lists driven, each of `AX5`,
`AX6` (all four probes), `CA1` and `AX7` re-run, the mutation checks, the man page and `--help`
line by line, all four lenses and V1–V7. Nothing is skipped, sampled or cut short to finish
sooner. A part that truly cannot be done is named NOT DONE, with the reason, beside the verdict —
never left for a reader to infer.

## What you must not do

Commit, push or write to GitHub; open GUI apps; print a secret or personal data; write to any
live system or real store; run `/security-review` (discharge it in one line as the brief says).

## Public repo

Refer to orchestrators by session id only. Never write a private repo's name or path, an estate
fact, a home path or any personal data in the verdict or the log.

## How to finish each act

Act 1: write the verdict below a `---` divider in the brief as the brief's Process section says,
update the Status line, then STOP and reply to the orchestrator with: the overall verdict line,
the tally (MAJOR count first), the brief's path, and the words "ACT 1 SAVED". Do not open the
sibling or any barred record until the orchestrator's release message arrives. If the
orchestrator relays a commit-gate problem with your text, fix only your own text and reply again.

Act 2 (only after the release message): read the one released file and the barred records the
brief names, append `### Reconcile` beneath your verdict as the brief says, never revising act-1
text, and reply with the restated overall line and "ACT 2 SAVED". Do not fold the sibling in
yourself; the orchestrator does the fold.
```
