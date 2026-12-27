# Cold review — `ccapple whatsapp`, the port that brought `ccapple` level with its source, and the Photos library fix (`160/2020`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2020-rule-4-cold-pass-queued-ccapple-whatsapp-and-the-port.md`
**Status:** VERDICT WRITTEN, 2026-12-27 — the cold pass ran on Fable, both acts; its verdict
and reconcile are below the divider: Not ready to use, 1 MAJOR, 8 MODERATE, 8 minor, 4 notes
(`WZ1`–`WZ21`, one formed at reconcile). The held sibling and the review log are folded at the
end. No finding is decided or applied; each waits on the hand rule 3 names.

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
(Since the pass ran, it is folded verbatim below the verdict, under *Deferred sibling, folded
below the verdict*.)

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

### Reconcile (act 2, 2026-12-27 UTC)

Act 1 is committed as `5f552508`, this file alone, and the committed text equals the text I
wrote (`git show 5f552508:<this file>` against my working copy: no difference, checked before
anything below was opened). Nothing in act 1 is revised here. Where act 2 adds or sharpens
something it says so.

**The release message, verbatim.** It reached me in the harness's frame for a message sent
while a task runs. The one absolute path is replaced by the placeholder `<HELD_COPY>` and the
text is re-wrapped to this file's width; nothing else is changed.

```text
Act 2 released: your act 1 is committed and landed on the mainline (commit 5f552508), unrevised.
You may now read the held sibling, this one file: <HELD_COPY> — plus the barred records the brief
names for act 2 (prior verdicts 160/989 and 160/1000, the queue pointer 160/2020, the intent
records 210/780 and 210/810, and both landing commits' message bodies). Append `### Reconcile`
beneath your verdict as the brief says, never revising act-1 text, and do not fold the sibling
in yourself (the orchestrator does the fold). This release message goes into your verdict's
provenance verbatim; the repo is public, so quote it with each absolute path replaced by a named
placeholder (<HELD_COPY> for the sibling's path) and say that was done. Delete your remaining
scratch files when you finish. Reply with the restated overall line and "ACT 2 SAVED".
```

The message is process only: a path, what may now be opened, the shape of this section, the
clean-up. It asks nothing about the delta and nothing about a finding. No resume message exists.

**Read in act 2.** `<HELD_COPY>` whole (114 lines: 7 questions, 10 facts, 4 measured facts, 9
observations). The queue pointer `160/2020` whole. The intent records `210/780` and `210/810`
whole. The message bodies of `1595f531` and `75d7bfc2`, and of the later `dc86dd06`, disclosed, to
settle `WZ20`. Of `160/989`'s review (`2026-11-09-0207-ccapple-cold.md`): the findings, the
checked-and-not-raised list, the re-run ledger, the follow-up list, the reconcile and that pass's
folded sibling (lines 512 to 992), and its heading list. Of `160/1000`'s review
(`2026-11-09-0126-ccapple-filter-first-cold.md`): the findings, ledger, follow-up and reconcile
(lines 348 to 475) and its assumption A8 by grep. Not opened: either earlier pass's review log,
the pointers `160/989` and `160/1000`, the session log. Five further mutations and two probes were
run at reconcile, on crafted stores with an empty scratch `HOME`; they are in the log.

**Against the sibling's seven questions** (a floor, never a fence; act 1 was written and
committed before any was seen):

- *Q1, is attribution right for group, one-to-one and business chats.* → Group: no, `WZ1`,
  reached independently. One-to-one: yes on the live layout. Business: NOT RUN, no such store.
- *Q2, does the exact-name rule hide a second chat.* → It leaves the other matches unmentioned
  (`WZ12`). No live case today: no chat name is a proper substring of another. The live case of
  the neighbouring rule is the name carried by a chat and a status session (`WZ5`).
- *Q3, does `[attachment]` mislabel.* → Yes, `WZ6`.
- *Q4, is the freshness line honest beside a log's worth of newer rows.* → Yes when a search
  succeeds: the log notice prints beside it, and `status` shows both. Neither prints on a
  refusal (`WZ9`).
- *Q5, any exit code or `--json` shape changed beyond what the changelog says.* → Yes: `WZ15`,
  `WZ11`, `WZ19`(c). **Added under `WZ19`, formed at reconcile, prompted by this question:**
  the 2026-12-02 entry also leaves out that `home --homes` now refuses `--room` and `--text`
  (exit 2 where they were ignored; the man page's `home` section does not say it either), that
  Contacts has a second default source, and that reminder rows gained a `store` key. Severity
  unchanged.
- *Q6, can a copy read "on disk" against files that are not that photo, or "not on disk" again.*
  → The first needs the copy's own directory and file name, a UUID, to exist in the live
  library, which means the same library's asset; my act-1 case forced it with identical fixture
  UUIDs. The second: a wrong `--library` value, silently (`WZ16`(b)).
- *Q7, is the default visible enough.* → On standard error it prints every time. A `--json`
  caller reading standard output alone is told nothing (`WZ21`, below). Whether the real layout
  matches the synthetic one: NOT RUN, no search of a real library is allowed; the live `status`
  count of originals on disk is a small share of the assets, which is what optimised storage
  predicts and no more than that.

**Against the authors' account** (the ten facts, the pointer, the intent records, the bodies):

- *Facts 3 and 5, and measured fact 3.* The authors measured a store of 1,331 messages and 32
  chats on 2026-12-02, "as counts and dates only", and recorded that `ZPUSHNAME` was "empty for
  most rows". The brief-writer found no store at the default path on 2026-12-06. On 2026-12-27
  there is a store of 915 messages and 31 chats in which `ZPUSHNAME` is filled on every row with
  encoded strings. So the store was rebuilt in between, and what the app writes changed under the tool
  within 25 days. This **sharpens `WZ1` and softens one sentence of it**: the docstring's
  "observed, not assumed" was true of what the authors measured (tables, dates, the media link,
  push names being empty); the sender-name columns were never among it, and the push-name
  observation no longer holds. `WZ1` stands at MAJOR. The authors' own bar answer names this
  failure: fixtures "from the author's own reading", a layout "measured on one Mac … as counts
  and dates only", and "a wrong attribution looks like an ordinary message".
- *Fact 4.* The authors knew the media link sits on nearly every text row and chose "type
  non-zero and a link" for that reason. Live, the link is on all but 28 rows of any type, so the
  second leg adds nothing. `WZ6` stands at minor.
- *Facts 1, 2, 6.* A three-way merge keeping `YYYYMMDD`: consistent with `WZ11`, where the
  ported all-day code met atelier's own date form and no test joined them. 179 tests at
  authoring, 188 after the widening, 195 at my HEAD: consistent.
- *Facts 7 and 10, the bar.* Both worst failures were probed; the first is `WZ1`.
- *Facts 8, 9.* The Photos report is consistent with the probes; its live figures are NOT RUN.
- *Measured fact 2.* On 2026-12-06 the live `status` exited 1 because the WhatsApp store was
  absent. That is a live instance of `WZ15`; it stays minor.
- *The commit bodies.* `1595f531` says its findings "overlap" the three and that they "stay owed
  to the principal", which is more careful than the CHANGELOG's "answer". `75d7bfc2` matches the
  code. Both name Sonnet 5.5, as the records do.
- *The pointer* calls the principal's pick of 2026-12-02 a ruling; this brief calls it an answer,
  which is what a pick from options is. Not a finding of this delta.
- *`210/810` on `--wal`.* It carries `review: not warranted`, with grounds, and says this brief
  does not cover it. So `WZ20` is not an omission; the decline is on the record and is the
  principal's to weigh. What I can add without having reviewed it: the mode does what ADR
  0006's addendum lists under *Rejected*, the ADR is unchanged, and the man page still cites
  it. `WZ20` stays a note.

**Against the brief-writer's nine observations.** 1 → `WZ2`. 2 → `WZ5`; the live status session
carries the same name as a one-to-one chat, so a row from it reads as a line of that chat. 3 →
`WZ4`, now measured: 5 of 25. 4 → assumption A13 and `WZ9`. 5 → `WZ13`. 6 → `WZ3`. All six were
reached independently in act 1. 7 (`status` and the search default differently for a copy):
confirmed by reading; reachable through the Python API only, as the record says; not raised. 8 →
A10. 9 → `WZ21`.

**Against the two earlier verdicts.**

- The four findings read as this brief quoted them. `160/989`'s own reconcile says `AX6` "adds
  two things" beyond `CA1`: a store laid out differently, and `messages --person` blaming the
  name. The port fixed the first and not the second. So `WZ3` is the part of `AX6` that `CA1`'s
  counsel never reached, and the ask to the principal carries his 2026-12-02 answer beside it.
- **`WZ14` overlaps `AX2` and `AX3`, both still owed to him.** `AX3` (minor) is the raw printing
  of control characters; `AX2` (MODERATE) names third-party text reaching an agent as an unlisted
  threat. This delta carried `AX3` to a new subcommand and to new standard-error lines that
  print names, and wrote a threat list that still leaves `AX2`'s first threat out. `WZ14` is
  that widening, not a separate discovery; it goes to him as one ask with `AX2` and `AX3`.
  Severity unchanged.
- **`WZ17` contradicts an earlier confirmation.** `160/1000` recorded "The test module never
  opens a real store: Confirmed", from reading the process tests. The three older tests that
  call `status()` with partial overrides were in the file at the first landing (`b26d99be`). An
  instrumented run shows them opening real stores. `CA4`, about the same header sentence, was a
  note on its wording; the sentence is wrong in substance.
- **Other earlier findings whose code this delta changed:**
  - `AX1`: the grant now also reaches the WhatsApp containers; the new threat list says any
    session with the shell's access "can run it", not that the stores are open without it.
  - `AX2`: a threat list now exists, in the docstring only; the addendum is unchanged.
  - `AX4`: the docstring and man page now admit the bulk read. The blank filter remains:
    `contacts --name ' '` returns every contact; `messages --person ' '` and `whatsapp --chat
    ' '` now refuse and list every name (`WZ8`); a gate that accepts an empty string still leaves
    every test green.
  - `AX9`: answered (the filter sees the raw notes; pinned). Its second half, recurring events
    dropped when the occurrence table is missing, is unchanged.
  - `AX10`: answered for the cases the new tests pin, at the cost of `WZ11`.
  - `AX11`: unchanged; `locked_count` opening outside the one door still leaves every test green.
  - `AX12`: unchanged, and the new exit-1 messages repeat it ("store not found" for an
    unlistable folder).
  - `AX15`: unchanged; the same one test is red under UTC+14, the delta's zone tests are green.
  - `AX17`: the unquoted identifiers and the fold's memory are fixed.
  - `CA2`, `CA3`: an eighth entry was added to both copies and both chains; the shapes stand.
  - `AX8`, `AX13`, `AX14`, `AX16`, `AX18`, `AX19`, `CA5`: untouched.

**Formed at reconcile** (marked; nothing in act 1 is revised):

**`WZ21` — note; formed at reconcile, prompted by the brief-writer's observation 9 and the
sibling's Q7. What a search resolved to is on standard error only.** The `--json` object carries
no list of the chats or contacts a name resolved to, and no word that `photos` fell back to the
live library. With rows, a caller can read the chat labels and paths from them; with none, a
caller reading standard output alone cannot tell which chat was searched or which library was
checked. *Counsel:* a `resolved` list and, for `photos`, the library root, in the object.

**Under `WZ18`, one more (formed at reconcile):** making the push name the sender whenever it is
set, ahead of every other source, leaves all 195 tests green.

**Severities after reconcile.** `WZ1` MAJOR, unchanged, its evidence sharpened. `WZ2`, `WZ3`,
`WZ4`, `WZ5`, `WZ11`, `WZ14` (one ask with `AX2` and `AX3`), `WZ17`, `WZ18` MODERATE, unchanged.
`WZ6` to `WZ10`, `WZ13`, `WZ15` (a live instance added), `WZ19` (three omissions added) minor,
unchanged. `WZ12`, `WZ16`, `WZ20` notes, unchanged. `WZ21` note, new.

**Additions to the follow-up checklist.**

- [ ] `WZ3` with `AX6` and `CA1`: one ask, his 2026-12-02 answer named in it.
- [ ] `WZ14` with `AX2` and `AX3`: one ask.
- [ ] `WZ1`: re-measure the layout whenever the desktop app rebuilds its store; it moved once
      between authoring and this pass.
- [ ] `WZ20`: weigh `210/810`'s `review: not warranted` on `--wal` against ADR 0006's *Rejected*.
- [ ] `WZ21`: as he sees fit.

**Overall, restated after reconcile: Not ready to use. 1 MAJOR (`WZ1`), 8 MODERATE (`WZ2`,
`WZ3`, `WZ4`, `WZ5`, `WZ11`, `WZ14`, `WZ17`, `WZ18`), 8 minor (`WZ6` to `WZ10`, `WZ13`, `WZ15`,
`WZ19`), 4 notes (`WZ12`, `WZ16`, `WZ20`, `WZ21`). Twenty-one findings, one formed at reconcile
and marked. `AX5` answered in full on its own probe, `AX6` in part, `CA1` in full, `AX7` in full
on its own probe. Every finding is recorded and none is applied; rule 3 decides who rules.**

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The text below is the brief's held sibling,
`2026-12-06-0332-ccapple-whatsapp-and-port-cold.deferred.md`, copied verbatim. Its brief-writer
(`1c299a20`) saved it outside the repo and every worktree when the brief was written; it was
never committed. The per-pass orchestrator (headless session 304587b2, under drain session
6c31d9bd-5900-4cce-9a86-bbf09fc0defb) held it there unread, released its path to the reviewer
only after act 1 was committed and landed at `5f552508`, and folds it here after act 2 was
saved; the reconcile above answers it. The sibling itself says nothing in it is private and that
it folds whole. One form-only change: a datescan allow-marker on one line, so the commit gate
passes; the words are unchanged. The orchestrator formed no finding and wrote no severity.

# Held sibling — `2026-12-06-0332-ccapple-whatsapp-and-port-cold.md` (`160/2020`)

Held back from the reviewer until act 1 is committed (`REVIEW.md` rule 1). Written 2026-12-06
UTC by headless brief-writer `1c299a20` (Opus 5.5), started by a fleet health sweep (orchestrator
`5ceec9c9`). Off-tier: none of this is a finding or a severity; it is material for act 2.

**Private, never folded in:** nothing below names a person, a message, a number or a home path.
Fold all of it in as it stands.

## Deferred — the authors' questions for the pass (7)

From the queue pointer `160/2020` (questions 1–5) and its 2026-12-05 widening by queue run
`3649656e` (6–7):

1. Is sender attribution right for group, one-to-one and business chats (the order the
   fallbacks are tried)?
2. Does the exact-name rule in `--chat` hide a second chat the caller meant?
3. Does `[attachment]` mislabel a message (`ZMESSAGETYPE` and `ZMEDIAITEM` were read together,
   not decoded)?
4. Is the freshness line honest when the store holds only a write-ahead log's worth of newer
   rows?
5. Does the port change any exit code or `--json` shape a caller of the other subcommands relied
   on, beyond what the changelog says?
6. (widening's worst failure) Is the library root right: can a copy read "on disk" against files
   that are not that photo, or "not on disk" again?
7. (widening's floor-miss answer) The tests use a synthetic library and a patched live root, so
   they cannot show the real layout matches; and the default shows only on the copy route, as a
   standard-error line easy to skim. Is that visible enough?

## Deferred — the authors' account (10 facts)

From the intent records `210/780`, `210/810` and the queue pointer:

1. The port was a three-way merge of the source reader's changes since the 2026-11-03 landing
   onto atelier's copy, keeping atelier's own divergences: the filter check ahead of the store
   lookup, `YYYYMMDD` dates, the generic wording, `ccapple` as the program name.
2. The source's "run with python3.14" usage line was not taken; the instrument states 3.8 or
   later, run on 3.9 and 3.14.
3. `whatsapp` was measured on one Mac as counts and dates only: a 1,331-row `ZWAMESSAGE`, 32
   chats, dates in Apple-epoch seconds, a 25 KB write-ahead log beside the store, and a
   `WhatsAppSMB` container holding only a `Library` folder.
4. `ZMEDIAITEM` was found set on nearly every text row, so "has media" became `ZMESSAGETYPE`
   non-zero *and* a media link, never the link alone.
5. `ZPUSHNAME` was found empty for most rows, so a group sender comes from the group-member row
   first.
6. Test evidence at authoring: 179 tests, on 3.9 and the default interpreter; the real WhatsApp
   store was run for counts and dates only.
7. The bar for `210/780`: *Commitment:* a session reads other people's private messages from a
   store the tool does not own and trusts the chat, sender and freshness; the port carries the
   first instrument's privacy limits into a new reader. *Worst failure:* a wrong belief about
   the layout that reads as a right answer (wrong sender, wrong chat, a key column in output).
   *Why the floor misses it:* fixtures from the authors' own reading; layout measured on one
   Mac, counts and dates only; a wrong attribution looks ordinary.
8. `210/810`'s report: with `--db` on a checkpointed copy, all 54 of a day's photos read
   `original: not on disk`; the live library's `originals/<first hex digit>/<UUID>.heic` existed
   for all 54; the live non-copy run listed 8 rows, shown `on disk`.
9. Why a copy at all: `immutable=1` skipped a 994 KB write-ahead log; copying with `-wal`/`-shm`
   and checkpointing the copy listed all 54.
10. The bar for the widening: *Commitment:* a session decides from "on disk" whether a photo's
    full-resolution original exists. *Worst failure:* the library root is wrong. *Why the floor
    misses it:* question 7 above.

## Deferred — measured by the brief-writer (4 facts)

1. `instruments/test_ccapple.py` at `92ee87d3`: 188 tests, OK on Python 3.14.6 (25.9 s) and on
   `/usr/bin/python3` 3.9.6 (27.3 s), 2026-12-06 03:30–03:31 UTC. 188 is the authors' 179 plus
   the widening's 9.
2. Live `ccapple status --json`, 2026-12-06 03:31 UTC, exit 1: every Apple store opened
   read-only (five Contacts sources, Messages, Calendar, three Reminders stores, Notes, Photos,
   Home), and **every one had a non-empty write-ahead log**, from about 0.3 MB to about 20 MB
   (Notes the largest). **WhatsApp: "store not found"**, with two notes: both the personal and
   the business container exist and hold no `ChatStorage.sqlite`.
3. A file listing (names, sizes, dates only) of the personal WhatsApp container: rewritten
   2026-12-06 about 10:09 local time; it holds other app databases (contacts, key-value,
   location, a business-profile store) and a zero-byte restore-marker file, and no
   `ChatStorage.sqlite` at any depth searched (4–6 levels). So the store the authors measured on
   2026-12-02 is not at the default path today: moved by an app update, reset, or awaiting a <!-- datescan:allow: verbatim held-sibling quote; its own date, 2026-12-06, is the 'today' -->
   restore. The brief-writer did not tell which. The reviewer's live layout check may be NOT RUN
   for that reason.
4. `ccapple whatsapp --since 2026-12-05 --limit 1` (no store present, so nothing read) exits 1,
   "cannot read store: WhatsApp store not found".

## Deferred — the brief-writer's observations (9, unverified, not findings)

Formed reading the code at `92ee87d3`; each is a place to probe, not a conclusion.

1. **Ambiguity is per store.** `_wa_matching_chats` runs once per store; a name matching one
   chat in each of two stores is not refused, and the two are unioned (`labels.extend`). The
   `AX7`-class rule may not hold across the personal and business stores.
2. **Session types 2 and 3 take the one-to-one branch.** Only type 1 is a group; a
   status/broadcast session's incoming rows would be attributed to that session's partner name,
   not to their sender. A `--since` or `--text` search with no `--chat` reaches those rows.
3. **Phone matching is `@s.whatsapp.net` only.** A one-to-one chat keyed by another JID form
   (the app has used other suffixes) would not match a number; whether the real store has any is
   unmeasured.
4. **Freshness reads the main file only.** `whatsapp_newest` takes `MAX(ZMESSAGEDATE)` through
   the same `immutable=1` open, so rows only in the log are not counted; the freshness line can
   understate, with the separate log notice the only hint (question 4).
5. **One good store passes `require_store`.** It returns on the first path holding the table; a
   second `--db` that is not that store is then skipped silently by the search's `continue`.
   Same for Contacts and Reminders.
6. **`AX6`'s fourth probe may be unanswered.** `messages --person NAME` with the default
   Contacts store missing: `require_store` guards only an explicit `--contacts-db`, so
   `resolve_person_detail` over no stores raises "no contact … matches", exit 2, blaming the
   name. The man page's EXIT STATUS now says a missing store is "never answered as no matches"
   for every subcommand.
7. **`status` and `search_photos` default differently for a copy.** `photos_extra_counts` falls
   back to the derived root (no live default) when given no library; reachable only through the
   Python API, since the CLI's `status` has no `--db`.
8. **`--json` shape change.** No in-repo caller of a search's `--json` was found by `grep`;
   callers in adopting repos are unknown. The CHANGELOG's adopter line names `.rows`.
9. **The resolved chats reach standard error only.** A `--json` consumer does not see which
   chats `--chat` resolved to; the payload carries no label list, so a substring hit (a short
   name) is visible only on standard error.

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The Fable reviewer's running log, kept outside the repo while the pass ran and appended here
verbatim by the orchestrator at the fold. The file outside the repo is deleted.

# Review log — atelier 160/2020, cold pass on `ccapple whatsapp`, the port and the Photos library fix

Reviewer: fresh Fable session (model id `claude-fable-5-2`), spawned by per-pass orchestrator
`304587b2`. Worktree `<WORKTREE>`, pinned at `163704c7`. Scratch `<SCRATCHPAD>/reviewer/p160-2020`.
All times UTC from `date -u`.

## Start-up (2026-12-27T17:55Z)

- `uptime`: load averages 7.50 12.69 15.02 at start. Suites run under `nice -n 10`, one at a time.
- Review-log path: `ls` returned "No such file" before this file was created. Clean start.
- `git status --short` in the worktree: clean. `git rev-parse HEAD` = `163704c7…`.
- `git merge-base --is-ancestor 75d7bfc2 HEAD`: exit 0 (no MISSING). The delta is in the tree.
- Session-log step skipped (no read of `docs/sessions/`, `docs/SESSIONS.md`). No `ccopen`, no `cclive`.
- Read whole: the brief (355 lines); `docs/method/REVIEW.md` (1,139 lines).
- Interpreters: `python3` = 3.14.6; `/usr/bin/python3` = 3.9.6.
- `git log --format='%h %ad %s' -- instruments/ccapple instruments/test_ccapple.py
  instruments/man/ccapple.1` (subjects only, no bodies): two commits AFTER the brief's delta touch
  the in-scope files: `dc86dd06` (2026-12-14, "ccapple: --wal reads the newest rows, from a copy
  (210/810)") and `475cbab9` (2026-12-15, a changelog restore). The brief said that when briefed
  no commit followed `75d7bfc2` on these files; that no longer holds at my HEAD. Handling: judge
  the files as they stand at HEAD (the brief's instruction), read the two in-scope commits
  body-free with coldsweep, and treat `--wal` itself as the brief's named non-goal (fix 3 of
  210/810) except where it changes code the delta's claims rest on.

## Reading (act 1)

- Read whole, at HEAD: `instruments/ccapple` (2,316 lines; the brief sized it at 2,194 when
  briefed — the growth is the later `--wal` commit).
- Body-free delta read: `python3 tools/coldsweep.py --root <WORKTREE> --commit 1595f531 --path
  instruments/ccapple` saved to scratch (876 lines of subject, stat and diff; no message body).

## Load-bearing assumptions, named by the reviewer before probing (lens 1)

- A1 WhatsApp layout: `ZSESSIONTYPE` 1 is the only multi-sender session kind; `ZGROUPMEMBER`
  names a group row's sender; non-zero `ZMESSAGETYPE` with a `ZMEDIAITEM` link means media.
- A2 A name shown as `from` identifies a person (chat name, member contact name, push name are
  treated alike; a push name is chosen by its sender).
- A3 Resolving `--chat` one store at a time is enough: an ambiguity cannot span two stores.
- A4 The exact-name tiebreak finds the chat the caller meant and hides nothing the caller needs.
- A5 Two contact cards with the same folded display name are one person.
- A6 Listing every matching name on stderr at a refusal is a safe thing to print.
- A7 The WAL notice and the freshness line reach the caller on every path where rows can be
  missing, error exits included.
- A8 One table's presence tells the app's store from a wrong file, and one right file among
  several given is enough.
- A9 A copy of Photos.sqlite is rightly checked against the live library by default, and "is a
  directory" is enough of a check for `--library`.
- A10 The `--json` change from list to object breaks no caller in this repo.
- A11 The `immutable=1` open never writes and never creates `-wal`/`-shm`.
- A12 The fixtures model the real stores (they were built from the authors' reading).
- A13 `MAX(ZMESSAGEDATE)` from the main file is an honest freshness figure.

## Re-run ledger

- 2026-12-27T17:58:34Z–17:59:06Z, load ~10.7 at start: `( cd <WORKTREE>/instruments && nice -n 10
  python3 -m unittest test_ccapple )` (a subshell `cd`, because the module imports the
  instrument by relative path): Python 3.14.6, **Ran 195 tests in 31.848s, OK**.
- 2026-12-27T17:59:06Z–17:59:31Z, load ~12.2: same with `/usr/bin/python3` (3.9.6): **Ran 195
  tests in 23.975s, OK**.
- The brief observed 188 on both at `92ee87d3`; 195 at my HEAD. The seven extra are accounted
  for below against the later `--wal` commit (see the test-module read).
- `git status --short` after the runs: clean.

## Live-behaviour ledger (read-only; counts, column names and fixed constants only)

All reads used `file:<path>?mode=ro&immutable=1` plus `PRAGMA query_only=ON`. No search with a
filter was run against a real store; no store was copied; no row value was printed. Scripts:
`<SCRATCHPAD>/reviewer/p160-2020/scripts/wa_live_*.py` (deleted at pass end; each prints only
integers, column names and types, booleans, character-class patterns of a constant, and JID
server suffixes from a fixed allowlist).

- L1 `<WORKTREE>/instruments/ccapple status --json > scratch/status.json` (2026-12-27T18:00Z):
  exit 0, stderr empty. 14 entries: contacts ×5, messages, calendar, reminders ×3, notes,
  photos, home, whatsapp ×1. All `opens_read_only: true` (the terminal has Full Disk Access).
  `wal_pending_kb` non-zero on all 13 Apple entries (73 to 3,935 KB); 0 on the WhatsApp store.
  WhatsApp entry: counts messages=915, chats=31, group_chats=4; `newest_message` present, dated
  2026-12-25; `notes` holds 1 line (a second container exists and holds no store). Apple row
  counts were seen and are not carried further: no finding rests on them.
- L2 The brief's file listing of the WhatsApp containers is conditional on no container
  holding a store. One does. Not triggered.
- L3 WhatsApp schema, column names: `ZWAMESSAGE` 34 columns incl. `ZTEXT`, `ZISFROMME`,
  `ZMESSAGEDATE` (TIMESTAMP), `ZMESSAGETYPE`, `ZFROMJID`, `ZPUSHNAME`, `ZCHATSESSION`,
  `ZGROUPMEMBER`, `ZMEDIAITEM`, `ZGROUPEVENTTYPE`, `ZFLAGS`, `ZSTANZAID`, `ZTOJID`;
  `ZWACHATSESSION` 25 columns incl. `ZPARTNERNAME`, `ZCONTACTJID`, `ZSESSIONTYPE`, `ZHIDDEN`,
  `ZREMOVED`, `ZARCHIVED`, `ZLASTMESSAGETEXT`; `ZWAGROUPMEMBER` 13 columns incl. `ZCONTACTNAME`,
  `ZFIRSTNAME`, `ZMEMBERJID`, `ZCHATSESSION`, `ZISACTIVE`. Every column the instrument selects
  exists. Also present, unread by the instrument: `ZWAPROFILEPUSHNAME` (`ZJID`, `ZPUSHNAME`; 75
  rows) and `ZWAMEDIAITEM` (24 columns incl. `ZMEDIAKEY`, `ZMETADATA`, `ZTITLE`, `ZVCARDSTRING`).
- L4 Sessions by `ZSESSIONTYPE`: 0→25, 1→4, 2→1, 3→1. Messages by session type: 0→564, 1→350,
  3→1. Session JID server suffix by type: type 0: `s.whatsapp.net` 20, `lid` 5; type 1: `g.us`
  4; type 2: `broadcast` 1; type 3: `status` 1. Messages in the 5 `lid`-keyed one-to-one
  sessions: 58.
- L5 Messages by `ZMESSAGETYPE`: 0→817, 1→14, 2→2, 6→2, 7→16, 10→38, 11→1, 12→2, 14→1, 19→10,
  25→2, 32→1, 34→1, 41→1, 43→3, 59→4. By type × (`ZMEDIAITEM IS NULL`) × (`ZTEXT IS NULL`):
  (0,0,0)=814, (0,1,0)=3, (1,0,1)=14, (2,0,1)=2, (6,1,1)=2, (7,0,0)=16, (10,0,0)=6, (10,0,1)=6,
  (10,1,1)=26, (11,0,1)=1, (12,0,1)=2, (14,0,1)=1, (19,0,1)=10, (25,0,0)=2, (32,0,0)=1,
  (34,0,0)=1, (41,0,0)=1, (43,0,0)=3, (59,0,1)=4. So 814 of 817 plain text rows link a media
  row, and every non-zero type links one except 26 type-10 rows and the 2 type-6 rows.
- L6 Group rows (type 1): not from me 241, all with a member link, none dangling; from me 109,
  none with a member link. No member link outside a type-1 session. No message with a NULL or
  dangling `ZCHATSESSION`.
- L7 Which source the instrument's group rule (`ZCONTACTNAME` or `ZFIRSTNAME` or `ZPUSHNAME` or
  member JID) would use, non-me group rows: first name 238, push name 3, contact name 0.
  Member rows: 16; `ZCONTACTNAME` empty on all 16; `ZFIRSTNAME` empty on 7. The 9 non-empty
  `ZFIRSTNAME` values are ONE value, five characters, class pattern symbol–three
  capitals–symbol, carried by 4 distinct member JIDs (all `lid`), equal to or contained in no
  chat's `ZPARTNERNAME`. Member JID suffix: `lid` 11, `s.whatsapp.net` 5.
- L8 Sender collapse, computed with the instrument's own rule in a script (labels compared, never
  printed): group 0, 1, 2: 1 non-me row each, 1 sender, 1 label. Group 3: 238 non-me rows from 2
  distinct member rows (115 and 123 rows; 2 distinct `lid` JIDs), 1 label. **238 of 241 live
  non-me group rows sit under a label shared by more than one sender.** `ZWAPROFILEPUSHNAME`
  holds 2 rows with 2 distinct names for those member JIDs.
- L9 `ZPUSHNAME` shape: non-empty on all 915 rows; no value contains a space; 501 rows (all
  not-from-me, spanning 23 type-0 sessions, 4 groups and the status session) carry ONE
  four-character value (three capitals and a symbol); every other value is 12+ characters of
  the base64 alphabet (414 rows). No `ZPUSHNAME` on this store reads as a person's name.
  `ZWAPROFILEPUSHNAME.ZPUSHNAME`: 75 rows, 70 distinct, 40 with a space, none base64-shaped.
- L10 One-to-one non-me rows: all 332 take `ZPARTNERNAME`. 25 type-0 names, 25 distinct; 12 are
  digits and punctuation only (a number, not a name). Empty `ZPARTNERNAME`: one type-1 session,
  one type-2 session.
- L11 Chat names: 28 distinct; 1 name is carried by two sessions (one type 0 `s.whatsapp.net`,
  one type 3 `status`); no name is a proper substring of another.
- L12 `ZMESSAGEDATE`: no NULL, none in the future; typeof integer 905, real 10.
- L13 Media rows (type ≠ 0, media link) whose media row has a non-empty `ZTITLE`: 19 with message
  text, 8 without (a `COUNT` over `ZWAMEDIAITEM.ZTITLE IS NOT NULL` only; disclosed as one count
  beyond the brief's list, taken to judge the caption claim).
- L14 `-wal` and `-shm` beside the WhatsApp store existed before the first read and after the
  last; `-wal` is 0 bytes (status reports 0 KB). The reads created nothing.

NOT RUN (the brief's bar, kept): any `whatsapp`, `messages` or `contacts` search with a filter
against a real store; any write; any copy of a real store; `--wal` against a real store (it
copies one).

## Reading, continued

- Read whole at HEAD: `instruments/test_ccapple.py` (2,343 lines), `instruments/man/ccapple.1` (692
  lines). Body-free delta reads saved to scratch: `coldsweep --commit 1595f531 --path
  instruments/test_ccapple.py` (755 lines), `--path instruments/man/ccapple.1` (238), the three
  doc paths (printed), `coldsweep --commit 75d7bfc2` (350), and, for the later commits that touch
  the in-scope files, `--commit dc86dd06` (501; `--wal`) and `--commit 475cbab9` (95; one line of
  the test module's header). No message body was printed by any of them (coldsweep's own footer).
- The hunk list of `1595f531` on the instrument was used to tell delta from prior code: `_typed_day`,
  `_overlap`, `_all_day_span`, `resolve_person_detail`, `require_store`, `_cap`, the whole whatsapp
  section and `wal_pending_kb` are the delta's; `parse_day`'s `YYYYMMDD` branch and the
  `originals/<dir>/<file>` join are older.
- Exposure met in in-scope reading, disclosed: the `CHANGELOG.md` entry of 2026-12-02, which the brief
  puts in scope, ends with the authors' own statement that the port answers `AX5`, `AX6`/`CA1`
  and `AX7`. It was read as a claim to test. The tests' section comment (line 1530) names the
  findings of a cold pass on the source reader by number (F1–F9, F17, F18) with one-line
  descriptions; read as part of the test module.
- Sweep for other texts: the brief's `coldsweep` line, verbatim with `--root <WORKTREE>`: 225
  hits over 951 files, 1,198 files excluded. Outside the three in-scope files the hits are:
  `.github/workflows/ci.yml` (10, 117), `CHANGELOG.md` (1154, 1322–1323, 1354–1376, 3977–3986,
  4292–4319), `docs/build/REPO-STANDARD.md:288`, `docs/decisions/0006-instruments-in-atelier.md`
  (263, 298), `docs/method/TOOLBOX.md:63`, three census files, `instruments/README.md` (32, 46, 70,
  85, 180, 202–204), and two board items outside the barred set. Exposure, disclosed: one hit
  line of `docs/roadmap/420-…/060-the-open-review-findings-sorted.md:249` was printed by the
  sweep (a question about the permission the instrument needs, cut at 330 characters); nothing
  more of that item was read. `--include-barred` was not used.
- Read at HEAD: `instruments/README.md` 66–90, 176–182, 200–206; ADR 0006 255–305; `CHANGELOG.md`
  1150–1158 and 1318–1380; `ci.yml` 112–130; `instruments/install` (grep for the man-page steps).

## Probes on crafted stores (scripts in `<SCRATCHPAD>/reviewer/p160-2020/scripts/`, fixtures from the
## repo's own test module plus small builders; every CLI run is a subprocess with HOME set to a
## scratch home, so no default glob reaches a real store)

### AX6 / CA1 (`p_ax.py`)
- Empty home, a filter given: `contacts --name`, `reminders --text`, `messages --text`, `messages
  --person`, `calendar --text`, `notes --text`, `photos --text`, `home --rooms`, `whatsapp --text`,
  `whatsapp --chat`: all **rc=1**, "cannot read store: <App> store not found". [AX6 probe 1, CA1: answered]
- `Sources/` (contacts) and `Stores/` (reminders) at mode 000: rc=1 "store not found". Store file
  itself at mode 000: rc=1 "unable to open database file". [AX6 probe 2, CA1: answered]
- `--db` at a file with no such table: contacts rc=1 "is not a Contacts store (no ZABCDRECORD
  table)"; reminders rc=1 likewise; a zero-byte file rc=1. [AX6 probe 3: answered]
  - One wrong file beside a right one (`--db other --db c`): **rc=0 "(no matches)"**, nothing on
    stderr about the skipped file (contacts and reminders). [candidate, see WZ13]
- Messages present, Contacts absent, `messages --person alex`: **rc=2 "no contact with a phone or
  email matches 'alex'"**, in three shapes: no AddressBook folder; `Sources/` mode 000; the default
  source lacking the table. Controls: Contacts present rc=0 with the resolved name on stderr; a
  handle rc=0. `messages --text museum` with `Sources/` unlistable: rc=0, sender shown as the raw
  handle, nothing on stderr. [AX6 probe 4: NOT answered -> WZ3]
  Cause: `run()` calls `require_store` for contacts only `if args.contacts_db` (ccapple:2248–2249).

### AX5 (`p_ax5.py`)
- A row committed only to the `-wal` (real WAL-mode store, db and `-wal` copied while the writer
  was open), each subcommand: contacts, messages, calendar, reminders, notes, home, whatsapp,
  photos: all rc=0 "(no matches)" **with** the stderr line naming the store and "5 KB", and
  `wal_pending_kb` in `--json`. [AX5's own probe: answered on all eight]
- Refusal exits with the deciding row in the `-wal`: `whatsapp --chat newchat` (chat only in the
  log) rc=2 "no WhatsApp chat matches 'newchat'", **no WAL line**; `messages --person walonly`
  (contact only in the Contacts log) rc=2 "no contact … matches", no WAL line; `notes --title
  walonly --full` rc=2 "matched 0", no WAL line. Control `whatsapp --chat alex` on the same store
  prints the 9 KB line. Cause: the notices are printed after the `try` (ccapple:2291–2298); both
  `except` arms return first. [-> WZ9]

### AX7 (`p_ax7.py`)
- Two contacts sharing a substring, `--person sam`: rc=2 "'sam' matches 2 contacts (Sam Other, Sam
  Sample); narrow --person, or pass --all-matches". `--all-matches`: rc=0, stderr "resolved to: Sam
  Other, Sam Sample". One match: named on stderr. Same name in two sources: one person, rc=0.
  [AX7's own probe: answered]
- Two different cards with one display name in one source, different numbers: rc=0, both people's
  rows returned, stderr "resolved to: Alex Example" (one name), every row's `from` the same name.
  A person card and an organisation card with one display name: rc=0, rows from a second,
  differently named contact appear under "resolved to: Alex Example". [-> WZ10]
- The refusal list ignores `--limit`: 60 matching contacts, `--limit 1`: rc=2, 60 names on stderr.
  Control `contacts --name person --limit 1`: 1 name. [-> WZ8]

### whatsapp (`p_wa.py`)
- W1 live-shaped group (no contact names, one placeholder first name on two members, encoded push
  names, `lid` members): the two members' rows both read `from: <XXX>`; the others read the push
  token itself (`AAA=`, a 20-character base64 string). [-> WZ1]
- W2 a non-contact member whose push name equals a contact's name: both rows `from: Alex Example`;
  the row's JSON keys are attachments, chat, from, group, id, store, text, when: no sender id.
  [-> WZ1]
- W3 group row with no member link, a dangling link, a member row with only a JID, one with
  nothing, a system row: `unknown`, `unknown`, the JID's number part, `unknown`, `unknown [no
  text]`. No crash, no wrong name. [checked, not raised]
- W4 one-to-one chats: NULL name -> number part as sender and chat; empty name with push name ->
  the push name as sender; `lid`-keyed chat found by name and by full JID, **not by a number**
  (`--chat <lid number part>` rc=2); a number-named chat found by typing the number. [-> WZ4]
- W5 a contact with a per-contact status session of the same name: `--chat 'alex example'` rc=2
  "matches 2 WhatsApp chats (Alex Example, Alex Example)"; `--all-matches` returns the chat line
  and the status row as two lines of one chat label; by number rc=0, the chat only; with no
  `--chat`, the status row is in the result with nothing marking it. [-> WZ5]
- W6 one chat in each of two stores, different people, `--chat sam`, no `--all-matches`: **rc=0,
  both chats' rows**, stderr "resolved to: Sam Other, Sam Sample". Control, the same two chats in
  ONE store: rc=2 refused. Exact-name tiebreak: `--chat sam` with chats "Sam", "Sam Other", "Sam
  and friends" in one store: rc=0, "resolved to: Sam", the other two not mentioned. [-> WZ2;
  tiebreak: WZ12 note]
- W7 media and captions: a caption held in `ZTEXT` is shown and searched; a caption held only in
  the media table reads `[attachment]` and is not searched (as documented); a plain text row
  with a media link reads as text, `attachments: false`; a type-10 and a type-14 row with a media
  link and no text read `[attachment]`; a type-7 row with text has `attachments: true`. No
  sentinel from the media table reached stdout or stderr. [-> WZ6 for the label; key material:
  checked, not raised]
- W8 `--db` pair, one a Messages store: rc=0, the wrong file skipped; the only trace is "the newest
  message in <that file> is unknown". With `--text zzz`: rc=0 "(no matches)". One not SQLite:
  rc=1 "file is not a database". A store with `ZWAMESSAGE` and no `ZWACHATSESSION`: with `--chat`
  rc=2 "no WhatsApp chat matches 'alex'"; without, rc=1 "no such table". [-> WZ13]

### `_cap`, dates, status, writes (`p_misc.py`)
- `_cap`, for contacts, messages, whatsapp, calendar (window and no window), reminders, notes,
  photos, home (accessories, rooms): with N matches, `--limit N-1` gives N-1 rows, truncated
  true, the stderr line, and the kept rows are the right end (newest N-1 for messages and whatsapp,
  first N-1 for the rest); `--limit N` and `N+1` give N rows, truncated false, no line. Two
  whatsapp stores merged: limits 11 of 12, 12, 2 and 1 all keep the newest rows. [checked, not
  raised]
- whatsapp text output across two stores: three rows "Alex Example (Alex Example)", two from the
  business store, one from the personal: no row names its store in text output. [-> WZ7]
- `calendar --since 20260509 --until 20260519`: **rc=1, a Python traceback**, `ValueError: time data
  '20260509' does not match format '%Y-%m-%d'` at ccapple:1126 (`_typed_day`), reached from
  ccapple:1104. Controls: the dashed form rc=0; `messages --since 20260101` rc=0; `notes --since
  20260601 --until 20260602` rc=0. [-> WZ11]
- No store at all: `home --homes --room x` rc=1 "home store not found" (the refusal is rc=2 once a
  store exists); `contacts --phone abc` rc=1; `messages --since yesterday` rc=1. [note, WZ16]
- `status` with all seven Apple stores present and no WhatsApp: **rc=1**, one "CANNOT OPEN (store not
  found)". With a WhatsApp store and an empty business container: rc=0, the note line printed.
  [-> WZ15]
- No write: twelve commands (every subcommand, `status` included) over a scratch home: 14 files
  before, 14 after, SHA-256 of every file unchanged, no new file. [checked, not raised]

### Photos library fix (`p_photos.py`)
- In place: no note, unchanged. A copy outside a library, no `--library`: rc=0, original found in
  the live library, the stderr line names the copy and the live library. `--library <lib>`: rc=0,
  no note. `--library` missing or a file: rc=1 "--library … is not a directory". Upper-case
  `.PHOTOSLIBRARY`: treated as a library. A symlink to an in-library db: treated as outside, said.
  `--library ''`: as if not given, said. [claims hold]
- `--library <a directory that is no library>`: rc=0, every file "not on disk", nothing on stderr
  (the original defect's symptom, now by a wrong flag value). `--text` on a bare copy: rc=1 "unable
  to open database file" (the index is read beside `--db`; the message does not name the index).
  A copy from another library checked against the live one reports the live file "on disk", with
  the stderr line. [notes, WZ16]

### Security probes (`p_sec.py`)
- S1 a chat name holding a newline and a line shaped like the tool's own stderr; a push name
  holding a newline and a line shaped like an output row; an ESC byte in a body: text stdout has 5
  lines for 2 rows, one beginning "2026-03-01 22:10  Boss  (Boss)", one beginning "ccapple: --chat
  'x' resolved to: Someone Else"; the same forged line appears on stderr under `--chat alex`; the
  ESC byte reaches stdout raw. `--json` stays one valid object. [-> WZ14]
- S2 SQL: a chat named `x') OR 1=1 --` is matched as a name and returns only its own rows; the
  query `' OR '1'='1` matches nothing (rc=2); `--text %` is a literal. Every value goes in as a
  bound parameter; the only `%`-built parts are `?` lists, integer entity numbers (cast by
  `int()` in `_photo_ents`), module constants and `_ident`-quoted names (ccapple:975, 1468, 1583,
  1717, 1737, 1773). [checked, not raised]
  A crafted store whose `ZMESSAGEDATE` is text: rc=1 with a Python traceback (`float()` in
  `ts_to_datetime`, ccapple:574), not the "cannot read store" line. [note, WZ16]
- S3 a VIEW named `ZWAMESSAGE`: rc=1 "not a WhatsApp store". [checked, not raised]
- S4 a store under a directory named `a?mode=rwc&x #y%41`: read correctly, directory unchanged; a
  missing `--db` in an empty directory: rc=1, nothing created. [checked, not raised: the URI is
  percent-quoted, ccapple:514]
- S5 a crafted Photos store with `ZDIRECTORY='/etc'`, `ZFILENAME='hosts'`: "original: on disk",
  "view: /etc/hosts [original]". The join at ccapple:1599 predates this delta; the delta added the
  `library` argument beside it. [note, WZ16]

### Tests against real stores (`p_hermetic.py`)
- The whole module run in-process with `open_ro` wrapped to count opens under the real home (role
  only, no path printed): 195 run, 0 red; **8 tests opened real stores**: `Home.test_status_counts_only`,
  `Photos.test_status_counts`, `Status.test_missing_and_unreadable_stores_are_reported_not_raised`
  (older), and five in the `WhatsApp` class this delta added (`test_a_missing_folder_is_not_reported_
  as_an_empty_container`, `test_no_key_material_is_selected_and_none_reaches_any_output`,
  `test_status_counts_newest_message_and_no_content`, `test_status_names_a_container_that_holds_no_
  store`, `test_the_search_writes_nothing`). Each calls `cc.status()` with overrides for some apps
  only, so the rest resolve the default globs: per test up to 5 contacts sources, messages,
  calendar, 3 reminders stores, notes, photos (3 opens, with one `stat` per asset), home, and for
  the three older tests the WhatsApp store (2 opens). Counts only, nothing printed unless an
  assertion fails. The module's header (lines 5–10) says no real store is read. [-> WZ17]
  Consequence for this pass, disclosed: the brief's two re-run lines, and this instrumented run,
  made those count-only reads of the live stores (the class of read `ccapple status` makes).
  Every later test run in this pass (the mutation runs) set HOME to an empty scratch home.

## Mutation checks (`mutate.py`: the instrument, its test module and man page copied to scratch, ONE
## edit applied, the whole module run with HOME at an empty scratch home; 2026-12-27T18:14Z–18:20Z)

Baseline M00: 195 run, 0 red. Fifty-two mutations, each an exact single-site replacement.

Red (a test catches it), 39: M06 own messages not "me" (1 test); M08 attachment = any non-zero type
(1); M09 exact-name tiebreak removed (3); M11 ambiguity never refused (2); M14 `--until` exclusive
(1); M16 resolved chats not on stderr (1); M17 newest-message stderr line dropped (1); M18
`newest_message` dropped from JSON (1); M19 whatsapp `require_store` removed (2); M20 `_cap` keeps
the wrong end for whatsapp (1); M22 unknown chat not a usage error (1); M23 media table joined
(2); M24 store label (1); M25 status newest message (1); M26 contacts stores left out of the WAL
report (1); M27 psi left out (1); M28 WAL notice for Home only (10); M29, M30 `require_store`
removed for contacts, reminders (2 each); M31 wrong `--contacts-db` unchecked (1); M32 several
contacts never refused (2); M33 same name in two sources counted twice (1); M34 resolved contact
not named (3); M35 `--json` a bare list (25); M36 truncation line dropped (8); M37 filter on the
clipped notes (1); M38 all-day not settled by date (3); M39 identifiers unquoted (1); M40
`sqlite3.Warning` uncaught (1); M41 `--homes` ignores `--room` (1); M42 top-level Contacts store
not a default (1); M43 the old Photos defect (2); M44 live-library note dropped (2); M45
`--library` need not be a directory (1); M46 `--library` ignored (3); M47 in-library db defaults
to live (4); M48 `immutable=1` dropped (3); M51 note cap 64 MiB (1); M52 container note dropped
(1).

**Survived (195 run, 0 red), 13, all in `whatsapp`:**
- M01 group sender: push name BEFORE contact name.
- M02 group sender: `ZFIRSTNAME` ignored.
- M03 group sender: no fallback to the member JID.
- M04 one-to-one sender: push name BEFORE the chat's name.
- M05 every non-zero session type treated as a group.
- M07 attachment = any media link, type ignored.
- M10 exact-name tiebreak applied when several chats are named exactly.
- M12 a number also matches group JIDs (the phone-server-suffix test removed).
- M13 a full JID matches as a substring.
- M15 `--text` also searches the push name.
- M21 merged rows not cut to the limit across stores.
- M49 status counts every non-zero session type as a group.
- M50 a chat name matches as a prefix only.

## Further checks (2026-12-27T18:20Z–18:30Z)

- `tools/checklist.py --root <WORKTREE> --brief <the brief> --commit 75d7bfc2`: 7 shared lines (V1–V7), 0
  local lines ("None declared" in `.atelier-floor.json`), 3 sections from the brief. Worked through
  in the verdict.
- `mandoc -T lint instruments/man/ccapple.1`: no output, exit 0.
- `ast.parse(source, feature_version=(3, 8))`: parses; as 3.7 it does not (the walrus at line 2268).
  The "Python 3.8 or later" claim is checked for syntax only: no 3.8 interpreter is on this
  machine, so a run on 3.8 is NOT RUN.
- `--help` for the top level and all nine subcommands printed and read against the man page's
  SYNOPSIS and OPTIONS, flag by flag: every flag `--help` prints is in the page (the repo's own
  test pins that). The page's SYNOPSIS omits `--wal` and `--contacts-db` (both are in OPTIONS);
  `--wal` is the later commit's.
- Man page against the code, line by line; mismatches found: FILES lists nine default paths and
  omits the top-level `AddressBook-v22.abcddb` that `DEFAULT_PATTERNS["contacts"]` (ccapple:374–375)
  reads since the port; `.TH` is dated 2026-12-02 though the page changed on 2026-12-06 and
  2026-12-14; EXIT STATUS 1 says a missing or wrong store "is never answered as no matches" for
  every subcommand (see WZ3, WZ13); `whatsapp` says a phone number matches one-to-one chats (WZ4),
  that group messages name their sender (WZ1), and that rows with no text and no media are the
  `[no text]` ones (WZ6); OPTIONS `--all-matches` says several chats without it "is a usage
  error" (WZ2); "every search is capped by --limit" (WZ8). Matches: exit codes 0/1/2 otherwise,
  the `--json` object's keys (`rows`, `truncated`, `wal_pending_kb`, `wal_read_kb`, and
  `newest_message` for whatsapp; probe output above), `status` exit 1 when any store cannot be
  opened, `--library` rules, `--limit` at least 1, the `--until` day being inclusive.
- Grep of the instrument for `subprocess|os.system|popen|eval(|exec(|socket|urllib.request|http.|
  pickle|osascript`: no call (three docstring mentions of osascript). File-writing calls: only in
  the `--wal` class (`mkdtemp`, `copyfile`, `rmtree`; ccapple:432–504), none in the delta.
- SQL assembled with `%`: lines 857–859 and 975 (`?` lists), 1468 (integers from a module
  constant), 1583 (entity numbers cast by `int()`, `?` list), 1717 and 1737 (`_ident`), 1773 (a
  constant tuple of table names), 1866, 1910, 1916 (module constants). No value read from a store
  or typed by the caller is interpolated.
- Callers of `ccapple … --json` in this repo outside the instrument, its tests and its man page:
  `grep -rnE 'ccapple[^|\`]*--json'` with the barred paths filtered out: none. Other repos: NOT
  CHECKED (outside the worktree).
- The two resolvers (`p_res.py`): `messages --person 'example alex'` rc=0 (every word, any order);
  `whatsapp --chat 'example alex'` rc=2 "no WhatsApp chat matches" (one substring); two spaces
  rc=2. `--all-matches` with no `--chat` is accepted and does nothing. A chat NAME holding an at
  sign is read as a JID (rc=2). A group shown by its number part (when unnamed) cannot be found by
  typing that number (rc=2); only the full JID finds it, and no output prints a JID. [-> WZ12]
- OWASP ASVS 4.0.3, fetched from the project's repository (V5, V8, V12 chapter files) and read for
  5.1.3, 5.1.4, 5.2.2, 5.3.1, 5.3.4, 5.3.5, 5.3.8; 8.1.1–8.1.6, 8.3.1–8.3.8; 12.1.1–12.1.3,
  12.3.1–12.3.6. Mapping in the verdict's lens 4.
- The older record `CA1` describes (`CHANGELOG.md` 3977–3988): its sentence "A search that does have
  a filter but no store still exits 1" now holds for all eight subcommands (probe above). Its
  sentence that the test module "runs all seven subcommands under an empty HOME to pin both
  statuses" is still wider than the test: the empty-HOME process test pins exit 1 for messages,
  notes, photos and home, a second pins calendar, and contacts, reminders and whatsapp are pinned
  in-process with the default globs patched (mutations M19, M29, M30 red).
- Board index titles only (`grep ccapple docs/ROADMAP.md`): three queued-pass titles (989, 1000,
  2020). No title in the index names `--wal` or 210/810, so this pass cannot see a queued pass
  for commit `dc86dd06`. The index was read no further than those title lines.
- Live capture `status.json` deleted from scratch at 2026-12-27T18:23Z.

## Act 1: candidate findings, the evidence and the criterion that decides each

| ID | Severity, label | Evidence (above) | Criterion |
|---|---|---|---|
| WZ1 | MAJOR, reproduced | L7, L8, L9; W1, W2; M01–M04 survive; ccapple:995–996, docstring 321–328 under the line-95 heading | the brief's worst failure (wrong attribution); the claim "attributes each message rightly"; V1 |
| WZ2 | MODERATE, reproduced (crafted) | W6; ccapple:910–938, 954–966; the two-store merge test | docstring, man and `--help` state the refusal with no exception; AX7's class |
| WZ3 | MODERATE, reproduced | AX6 probe 4, three shapes; ccapple:2248–2249, 806–807; man EXIT STATUS | AX6 as quoted in the brief; V1, V5 |
| WZ4 | MODERATE, reproduced (crafted; live count) | L4 (5 of 25, 58 messages); W4; ccapple:927 | the number route is documented with no limit; the refusal states a falsehood |
| WZ5 | MODERATE, reproduced (crafted; live count) | L4, L11; W5; M05, M49 survive; ccapple:898, 917, 992–998 | the brief's "from the wrong chat" |
| WZ6 | minor, reproduced | L5; W7; M07 survives; ccapple:1005 | man page's "no text and no media" |
| WZ7 | minor, reproduced | p_misc two-store text output; ccapple:1977–1979 | the claim that each row names its container |
| WZ8 | minor, reproduced | p_ax7 (60 names at --limit 1); ccapple:810–811, 936–937 | the floor's "every search stops at --limit" |
| WZ9 | minor, reproduced | p_ax5 refusal exits; ccapple:2285–2298 | AX5's class; the docstring's "says so on every store" |
| WZ10 | minor, reproduced (crafted), risk as to harm | p_ax7 same-name cards; ccapple:803–805 | AX7's class, narrower |
| WZ11 | MODERATE, reproduced | p_misc calendar; ccapple:1104–1105, 1124–1126 | man OPTIONS, `--help` epilogue, docstring line 89, README flag table promise the form |
| WZ12 | note | p_res | lens 3, prior art |
| WZ13 | minor, reproduced | AX6 probe 3 pair; W8; ccapple:2194–2208, 716–717, 958–959, 1201–1202 | man EXIT STATUS "never answered as no matches" |
| WZ14 | MODERATE, risk | S1; ccapple:1976–1979, 2253, 2259; docstring 52–63 | ASVS 5.2.2, 5.3.1; REVIEW.md lens 4, absent enumeration |
| WZ15 | minor, reproduced | p_misc status; ccapple:1927, 2236; CHANGELOG adopter action | a behaviour change not named for adopters |
| WZ16 | note | p_misc, p_photos, p_sec S2, S5 | small items, each shown |
| WZ17 | MODERATE, reproduced | p_hermetic (8 tests); test lines 5–10, 985, 1177, 1209, 2132–2179; hermetic run 8.8 s against 24–32 s | V1; the instrument's own floor |
| WZ18 | MODERATE, reproduced | 13 surviving mutations; fixture lines 189–216 against L4–L9 | lens 3; a wrong test verifies nothing |
| WZ19 | minor | man FILES against ccapple:374–375; ADR 0006 lines 261–300; CHANGELOG 1371–1376; ccapple:898 against L4 | V1, V3, V4, V5 |
| WZ20 | note | commit `dc86dd06`; ADR 0006 *Rejected*; board index titles | the brief's non-goal is stale |

Tally: 1 MAJOR, 8 MODERATE, 8 minor, 3 notes. Overall: Not ready to use.

Points checked and not raised: key material and blob columns; SQL building; writes and litter;
URI quoting; `_cap` at N-1, N, N+1 for every subcommand and across two stores; the `--json` keys;
the truncation line; the log notice on success for all eight; the freshness line beside a
pending log; one-to-one attribution on the live layout (332 of 332 by the chat's name); group
rows with a missing or dangling member row; a view posing as the message table; the Photos fix
in nine cases; `status` printing no name; both interpreters; `mandoc -T lint` clean.

## Act 1 saved (2026-12-27T18:31Z)

- Status line of the brief updated; verdict appended below a `---` divider (lines 359–988 of the
  brief at save). Scans run over the brief, from the worktree root (a `cd` into the worktree was
  used for this one command, since the scanners take repo-relative paths): leakscan clean,
  secretscan clean, conflictscan clean, linkscan clean (no links), reviewscan clean, datescan
  clean, attribscan clean; wrapscan, spellscan and sizescan excuse the file by their ignore
  lists; pathscan (warn-only) reports two paths on the brief's own line 297, none of mine.
- Scratch: crafted stores and the mutation copy deleted; the live `status.json` deleted earlier.
  Kept until act 2 ends: the probe scripts, the six body-free commit reads, the two draft parts.
- `git status --short`: one modified file, the brief. Nothing committed, nothing pushed.
- Not opened: the held sibling, any prior verdict, any `160` item beyond its title, the two
  intent records, either commit's message body, the session log.

## Act 2 (2026-12-27T18:32Z)

- Release message received from the orchestrator at 18:32Z (quoted in the reconcile, the held
  sibling's path replaced by `<HELD_COPY>`).
- Checked before any barred reading: `git cat-file -t 5f552508` = commit; its subject is "reviews:
  act 1 of the 160/2020 cold pass (ccapple whatsapp and the port)"; it changes one file (the
  brief, +635 −2); `git show 5f552508:<brief> | diff -q - <WORKTREE>/<brief>` reports no
  difference, so act 1 is committed unrevised. The worktree's HEAD is now `5f552508`.
- Barred records opened only from here on, in this order: the held sibling; the queue pointer
  `160/2020`; intent records `210/780` and `210/810`; both landing commits' message bodies; the
  prior verdicts `160/989` (`docs/reviews/2026-11-09-0207-ccapple-cold.md`) and `160/1000`
  (`docs/reviews/2026-11-09-0126-ccapple-filter-first-cold.md`).
- Held sibling read whole (114 lines). Queue pointer `160/2020`, intent records `210/780` and
  `210/810` read whole. `git log -1 --format=%B` for `1595f531`, `75d7bfc2` and, disclosed, the
  later `dc86dd06` (to settle WZ20). `160/989`'s review: heading list by grep, lines 512–992 read
  (findings, checked-and-not-raised, re-run ledger, follow-up, reconcile, the head of its folded
  sibling). `160/1000`'s review: heading list, lines 348–475 read, assumption A8 by grep. Not
  opened: either earlier pass's review log, the pointers 989 and 1000, the session log.
- Checks run at reconcile (crafted stores, HOME at an empty scratch home):
  - `p_recon.py`: `contacts --name ' '` rc=0, all 3 named contacts returned (AX4's blank filter
    stands); `messages --person ' '` rc=2 listing every contact with a handle; `whatsapp --chat
    ' '` rc=2 listing all 4 chats; `whatsapp --text ' '` rc=0, 7 rows.
  - Four test classes under `TZ=Pacific/Kiritimati` (Calendar, AllDayEventsAreDates, WhatsApp,
    Messages): 38 run, 1 red: `Calendar.test_window_returns_oneoffs_allday_and_cached_
    occurrences_not_tasks` (AX15 unchanged; the delta's zone tests green).
  - `git show <rev>:instruments/test_ccapple.py | grep 'cc.status('` at `b26d99be`, `8ff5d373`,
    `1595f531^`, `1595f531`: the three partial-override calls (photos, home, the
    missing-and-unreadable test) are in the file at the first landing; `1595f531` adds five more
    in the WhatsApp class. So `160/1000`'s A8 ("never opens a real store: Confirmed") did not hold
    when it was written.
  - `mut2.py`, five more mutations, whole module each: R1 `locked_count` opens with plain
    `sqlite3.connect`: 195 run, 0 red (AX11 one door, unchanged). R2 `whatsapp_newest` opens with
    plain connect: 1 red (`WhatsAppCli.test_a_pending_wal_is_reported_in_stderr_and_json`, by
    way of its fake `-wal` file). R3 `status` adds a chat name to the whatsapp entry: 1 red. R4
    the filter gate accepts an empty string: 0 red (AX4's M9, unchanged). R5 the push name used
    as the sender whenever set: 0 red (one more survivor under WZ18).
  - `grep` of the saved body-free diff of `1595f531`: the `--homes` refusal and the reminder
    rows' `store` key are additions of that commit; the CHANGELOG entry names neither.
- Reconcile outcomes: no act-1 severity changed. WZ1 sharpened (the store was rebuilt between
  2026-12-02 and this pass; the authors' record has push names "empty for most rows", the store
  now has them filled and encoded on every row; the sender-name columns were never among what
  was measured). WZ14 marked as the widening of AX2 and AX3 (one ask). WZ15 gains a live
  instance (the brief-writer's 2026-12-06 `status`, exit 1, store absent). WZ17 contradicts
  `160/1000`'s A8. WZ19 gains three omissions. WZ20: `210/810` carries `review: not warranted`
  for `--wal`; recorded, stays a note. WZ21 (note) formed at reconcile from the brief-writer's
  observation 9 and the sibling's Q7.
- Act 2 saved 2026-12-27T18:39Z: `### Reconcile` appended beneath the verdict; Status line
  updated; `git diff HEAD` on the brief removes only the four Status lines (act-1 text
  unrevised). Scans over the brief: leakscan, secretscan, conflictscan, reviewscan, datescan,
  attribscan clean; pathscan (warn-only) the brief's own two paths on line 297.
- Scratch `<SCRATCHPAD>/reviewer/p160-2020` deleted whole at the end of act 2. Nothing committed
  or pushed by the reviewer. The sibling was read at `<HELD_COPY>` and not copied, moved or
  folded.
