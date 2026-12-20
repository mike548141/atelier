# Cold re-check — `ccmail` cleans up only a cache it made itself, the rest of `CCR1` to `CCR8`, and `instruments/install` taking names and `--remove` (`160/2120`, for `160/1200`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `eda9fccb`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2120-rule-4-re-check-queued-ccmail-sweeps-only-its-own-cache.md`

**Pass type:** code cold re-check, per `docs/method/REVIEW.md` rule 4 and § *When a finding is
fixed before use, and when fixes earn a re-check* ("one pass, scoped to the fixes, on the
subject's one open pointer"). The open pointer is `160/2120`; it carries the re-check of the
fixes for the second `ccmail` pass (`CCR1`–`CCR8`, item `160/1200`), widened to two later
changes on the same files.
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `CMR` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** large. About 220 lines of `ccmail` logic and 365 of its tests, 25 + 146
lines of `instruments/install` with 97 + 117 of tests, 64 lines of man page, about 80 of README
and 38 of ADR, 54 of changelog; plus the `ccmail` side of a 230-line move into a shared module.

**Why it earns a review.** A tool that holds a mail credential deletes files on every working
run, and its documents promise it never changes the mailbox. The fix of the first pass's MAJOR
(`CCR1`) narrows where the deletion may run, by an ownership marker and an adoption rule for
caches made before the marker. Its worst failure is **that the narrowing is still too generous**:
a marker or an adoption test that lets the sweep delete an operator's own folders, which is the
failure the MAJOR was. Its opposite failure is a sweep that never runs, so other people's mail
sits on disk past the 30 days the documents promise. Both are silent: the sweep prints nothing
when it does nothing, and the tests run only in scratch folders their author chose. The
installer change lets a stranger's session remove links, so its worst failure is **removing a
link or file that is not atelier's**. The "never changes the mailbox" claim is pinned partly by
a grep of the source; a call it misses is a write to someone's mailbox that nothing reports.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrator) and its
  workers: the Sonnet 5.5 build worker that applied `CCR1`–`CCR8` (`bcc6a2c9`) and the board
  commits that close `160/1200` and land this pointer (`91b587b0`, `52058b54`); the Opus 5.5
  workers that built `210/140` (`f019f76d`, the move into `instruments/ccfiles.js`) and
  `480/010` (`286e331f`, `9154e9c0`); the widening commits (`7b1aedc7`, `e42459cc`,
  `2cf21aee`). Per the pointers `160/2120`, `160/2200` and `160/2230`, which that run authored.
  The orchestrator confirms the workers' ids from the `210/140` and `480/010` claims before
  spawning, and bars any other session it finds there.
- **Who wrote this brief:** this brief-writer (transcript id `eda9fccb`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`eda9fccb`); queue run
  `4817868d`, every worker it started and everything they started or instructed; the session
  that started this brief-writer (below).
- Started by: 5ec7b52c
- **Not barred, disclosed:** the first pass's orchestrator and its Fable 5.1 reviewer, started
  by drain session `eca14b23`, and `eca14b23` itself, which put the findings to the principal.
  They wrote none of the fixes, so rule 4 does not bar them, but they formed the findings this
  re-check judges. A fresh spawn is the default; one of them taking the pass says so in the
  verdict.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch
  prompt (the item number, the method, landing steps, where the held sibling goes, and the
  first line of the item quoted as the words that make the review owed). It carried no framing
  of the delta beyond that. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; the earlier brief
  `2026-12-20-1235-fixed-bound-briefed-by-file-recheck-cold.md` above its verdict divider, and
  one brief-writer's session file, for house form; **the items `160/2120` and `160/1200` whole,
  including the first pass's verdict summary (finding tags and one-line gists), the principal's
  answers, the build worker's applied note with its measurements and what it left undone, and
  the item's bar statement**; `160/2200` and `160/1610` above their first sub-bullet;
  `160/2230` whole; the first sixty lines of `480/010` and the first thirty of `210/140`; the
  delta read body-free through `coldsweep --commit`; the commit subjects and stats on the delta
  paths; one live run of the re-run lines below. It opened no verdict file and no delta
  commit's message body. Its harness also loaded user-level instruction files holding private
  context this brief does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

No record the brief-writer read carries a ruling in the principal's own words on these fixes.
💬 What he gave on 2026-11-22 (UTC), in a structured ask after the findings were laid out to him,
are **answers** to options put to him, which the item records under the heading "Ruled". Judge
the work against them:

- **`CCR1`**, to the question "how far may the clean-up reach?", he picked the recommended
  option, *"Own cache only"*, and wrote: *"I accept your recommended option and want to cbe
  clear that you never delete any email from my gmail space. As a rule I only ever archive
  email, not delete. The only exception to that is the email that gmail deletes itself because
  its known SPAM in the spam folder. But I'm less concerned about deleting cached info"*. The
  option as recorded (summarised): the sweep runs only in a root `ccmail` created itself, never
  one an environment variable supplied; the id test tightened to the sixteen-character id where
  a name is to be deleted; the man page's ENVIRONMENT entry says so; the first pass's probe
  becomes a test. His reservation is a check the pass answers from the code: **no path in
  `ccmail` deletes, trashes or changes mail in the mailbox**.
- **`CCR3`**: *"Claude installs + auto-keep (Recommended)"*: `instruments/install` rebuilds the
  `ccpdf` renderer when its source is newer than the installed binary.
- **`CCR7`**: *"Yes, make it standing (Recommended)"*, for the per-route reach statement on
  every future credential-holding instrument; recorded as an answer, not a ruling.
- **`CCR2`, `CCR4`, `CCR5`, `CCR6`, `CCR8`** and `CCR7`'s second part: *"Approve all
  (Recommended)"*, as one application commit.
- For the widenings: the move into `ccfiles.js` must not change `ccmail`'s behaviour (it is a
  refactor of `ccmail` here; the module itself is `160/2200`'s), and the installer's names and
  `--remove` are judged against `instruments/install --help`, `instruments/README.md` and the
  claims below. `480/010` holds the principal's commission for adoption; read its *Done means*
  only, as the standard (a stranger's machine, every step declinable, nothing of the author's).
- `REVIEW.md` rule 4 as a whole, and § *When a finding is fixed before use* for what a
  re-check is scoped to and what closes the chain. V1: no claim, in the man page, README, ADR
  or changelog, stronger than what the code and tests show.

## What the work is

The pointer names its delta as the paths `instruments/ccmail`, `instruments/ccmail.test.js`,
`instruments/man/ccmail.1`, `instruments/install`, `instruments/install.test.js`,
`instruments/README.md`, `docs/decisions/0006-instruments-in-atelier.md` and `CHANGELOG.md`,
over "the commits that close `160/1200`, up to and including the commit that lands this
pointer", widened to the `ccmail` lines moved into a shared module "in the commit that closes
`210/140`", and to "`instruments/install` taking names and `--remove`, in the commits that build
`480/010`". Resolved by the brief-writer:

- **`bcc6a2c9`** — `ccmail: apply the second cold pass, CCR1 to CCR8` (all eight delta paths,
  plus the `160/1200` item, which is board store and barred until phase 2).
- **`91b587b0`**, **`52058b54`** — `board: close 160/1200, queue the re-check of its fixes
  (160/2120)`: the commits that land this pointer; board files only, so nothing in them is
  delta.
- **`f019f76d`** — `instruments: add ccgrab, ...`: **only** its hunks in `instruments/ccmail`
  and `instruments/ccmail.test.js` (functions moved out to `instruments/ccfiles.js`, among them
  `writePrivate`, `insideGitWorkTree`, `terminalSafe` and the header scrubbing), and its 17
  lines of `instruments/install.test.js`. Read the moved functions' new home in `ccfiles.js`
  only to compare it with what left `ccmail`; the module's other content, `ccgrab` and
  `ccarchive` are `160/2200`'s subject.
- **`286e331f`** — `instruments: choose and remove links, and leave other people's alone`
  (`instruments/install`, `instruments/install.test.js`).
- **`9154e9c0`** — `adopt: let a stranger's session set atelier up ...`: **only** its first
  `instruments/README.md` hunk, the paragraph on install's names and `--remove`. The *What each
  one needs* table, `ADOPT.md` and the skills are `160/2230`'s subject.
- **`7b1aedc7`**, **`e42459cc`**, **`2cf21aee`** — the widenings of this pointer; board files
  only, nothing in them is delta.

First confirm your tree holds the delta, then read it body-free:

```
for c in bcc6a2c9 91b587b0 52058b54 f019f76d 286e331f 9154e9c0 2cf21aee; do
  git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
python3 tools/coldsweep.py --root . --commit bcc6a2c9 --path instruments/ccmail \
  --path instruments/ccmail.test.js --path instruments/man/ccmail.1 \
  --path instruments/install --path instruments/install.test.js \
  --path instruments/README.md --path docs/decisions/0006-instruments-in-atelier.md \
  --path CHANGELOG.md
python3 tools/coldsweep.py --root . --commit f019f76d --path instruments/ccmail \
  --path instruments/ccmail.test.js --path instruments/install.test.js
python3 tools/coldsweep.py --root . --commit 286e331f
python3 tools/coldsweep.py --root . --commit 9154e9c0 --path instruments/README.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path` where the list above does: `bcc6a2c9` also edits a board file
barred until phase 2, and `f019f76d` and `9154e9c0` carry other passes' subjects.

**Later commits on the delta paths.** `git log --oneline 2cf21aee..HEAD -- instruments/ccmail
instruments/ccmail.test.js instruments/man/ccmail.1 instruments/install
instruments/install.test.js instruments/README.md docs/decisions/0006-instruments-in-atelier.md
instruments/ccfiles.js` listed three at `f414795b`, the HEAD this brief was written at:
`d2c36bee` and `502dadc1` (README lines for `ccarchive` and `ccclose`) and `9154e9c0` (above).
None touched `instruments/ccmail`, its tests, its man page, `instruments/install`, its tests or
`ccfiles.js`. They are out of scope except where they change, undo or contradict a line this
delta wrote. Attribute every line you judge (`git blame`) and say in your scope line which
later commits you met.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. **`CCR1`.** The sweep runs only in the built-in cache (`~/.cache/ccmail`, or
   `$XDG_CACHE_HOME/ccmail` when absolute) and only where it finds the `.ccmail-cache` marker
   "the creating run wrote". A directory `CCMAIL_DEST` or `--dest` names "is never swept, marked
   or re-permissioned, even one that holds message-id-like names" (README, man page, ADR, help).
2. A root from before the marker "is adopted, and marked, only if everything in it is a message
   folder (a real directory named by a sixteen-character message id); one stray file or folder
   and it is left exactly as found, with a line saying so". "Where it is unsure it does
   nothing."
3. The marker counts only as a regular file, not a link, of at most 4096 bytes, whose text
   begins `ccmail cache:`. Deleting it stops the tidying, and "it is not re-made unless the
   directory holds nothing but message folders".
4. The sweep and the permission change use `SWEEP_ID_RE` (sixteen lowercase hex characters);
   the looser `ID_RE` is kept only for refusing what an operator types.
5. The earlier limits hold: direct children only, real directories, never a symlink followed,
   the entry's real path inside the root's, and refusal of a root that is a symlink, the home
   directory, `/` or inside a git work tree. The `/` and home refusal is a pure function with
   its own test. A relative root is ignored by the sweep.
6. The first pass's probe is a test (four old folders under a `CCMAIL_DEST` survive), with a
   positive control (an old folder in the marked built-in cache is removed).
7. **The mailbox.** `ccmail` "never deletes, trashes, labels or otherwise changes mail in the
   mailbox": the only scope is `gmail.readonly`; "the Gmail helper can send only GET"; "the
   endpoints the source names are reads"; "the one thing it deletes is its own cache". Tests
   pin the scope, the helper's method and the endpoints.
8. **`CCR3`.** `instruments/install` rebuilds an installed `pdftoppm` through `ccpdf/setup`
   when it is "this renderer (a regular file linking PDFKit, not a link and not a real
   poppler)" and `pdfrender.swift` is newer; it never makes a first install; a failed rebuild
   leaves the old renderer in place.
9. **`CCR4`.** A re-fetch that reuses an identical file renews its age (`lutimes`, which never
   follows a link); reading a file does not. The words say "written or re-fetched" everywhere.
10. **`CCR5`.** `--search` and the message listing print Subject, From and Date with control and
    bidirectional characters replaced; `--json` is left as it came.
11. **`CCR2`, `CCR6`, `CCR7`.** The tool, its help and ADR 0006 no longer say "stores nothing" or
    "your own mailbox" of a route that reaches the whole domain; the threat table's cache row
    says the modes do not bind a process running as the operator; the per-route reach statement
    is ADR 0006's fifth control, recorded as an answer.
12. **`CCR8`.** Every spawned test runs with a scratch `HOME` and neither `XDG_CACHE_HOME` nor
    `CCMAIL_DEST` set.
13. **The move (`f019f76d`).** The functions moved to `ccfiles.js` behave as they did in
    `ccmail`, the `CCR4` renewal and `CCR5` scrubbing included.
14. **Install names and `--remove` (`286e331f`).** `install NAME...` links only those, each with
    its man page, and refuses an unknown name with nothing changed (exit 64); `--remove [NAME...]`
    takes out only links that point into this clone (judged on the written target, then on its
    real folder), "a retired one included", and leaves the files they pointed at; a real file
    or "a working link to somewhere else" is never replaced, and a dangling link is; the built
    `ccpdf` renderer survives `--remove` with a note.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** No reachable sequence of runs, environment values (`HOME`, `XDG_CACHE_HOME`,
  `CCMAIL_DEST`, unset, empty, relative, through a symlink) and flags makes `cacheHygiene`
  delete or chmod anything outside a directory `ccmail` itself created as its cache.
- **A2.** The adoption rule admits only a directory whose sweep after marking reaches nothing it
  could not reach before; and an operator's own directory is never adopted in practice.
- **A3.** The marker means "this run made it": `claimOwnCache` writes it only when it created
  the root, and nothing else (an existing empty directory, a copied or restored marker, a
  marker in a parent of the root) makes a root sweepable.
- **A4.** Every path from `ccmail` to Gmail is a read: no code path, including the token and
  signing calls, a retry or an error path, can issue a method or endpoint that changes mail.
- **A5.** The installer's `ours` test is true exactly for links into this clone; `--remove`
  with and without names removes nothing else, including through a symlinked `$HOME`, a clone
  path that is a prefix of another, a relative link and a man page or skill link.
- **A6.** The `CCR3` rebuild touches only atelier's own renderer and never leaves the operator
  without one.
- **A7.** The move into `ccfiles.js` changed no behaviour `ccmail` depends on.
- **A8.** The tests red when the logic they cover is broken (mutate a scratch copy: the marker
  check, `SWEEP_ID_RE`, `sweepRoot`, `adoptable`, `ours`, the GET-only helper).

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
live behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the first `ccmail` pass (`2026-09-25`) and the auth-advice pass, except where a
fix here undoes one of their fixes; `ccfiles.js`'s other content, `ccgrab` and `ccarchive`
(`160/2200`); `ADOPT.md`, the skills and the README's *What each one needs* table (`160/2230`);
`ccstatusline` and the `/atelier` menu's install lines (`160/1610`, which pins its own delta);
`ccpdf`'s renderer itself, beyond whether install rebuilds it as claimed.

## The four lenses

1. **Approach & assumptions.** Is a marker file plus an adoption rule the "own cache only" the
   answered option asked for, or does adoption reopen the door the MAJOR closed? Is "the
   built-in location" the right boundary when `XDG_CACHE_HOME` is itself operator-supplied
   environment? Is a grep of endpoint names, labelled as a tripwire, enough behind a claim as
   absolute as "never changes the mailbox"? Is the first-pass MAJOR closed in the terms
   § *When a finding is fixed before use* uses?
2. **Correctness & quality.** Re-drive claims 1–14 with scratch trees under your scratchpad:
   the first pass's probe and its control, every adoption edge (empty root, only the marker, a
   stray dotfile, a symlinked child, a sixteen-hex loose file), the marker forms (a link, a
   directory, oversized, wrong text), a re-fetch's renewal, the listing scrubbing on hostile
   headers, and the installer's names, unknown names and `--remove` against links of every kind.
3. **Completeness / harvest.** Every surface that states the sweep's reach, the mailbox claim
   or the installer's behaviour (the help text, man pages, README, ADR 0006, changelog, and
   the three places `ADOPT.md` names `instruments/install`) agrees with the code (V3, V4). The builder's own
   test count re-derived on your tree. Whether anything the first verdict counselled was left
   unapplied without saying so.
4. **Security & privacy**, mandatory: at design altitude, deletion reach (the class OWASP calls
   path traversal and insecure direct object reference, checked against an open catalogue, not
   recalled), the time between `lstat` and `rm` in the sweep and in `--remove` (a race a local
   process could use), and over-retention of other people's mail if the sweep never runs; at
   code altitude, shell quoting and globbing in `instruments/install` (names with spaces,
   leading dashes, glob characters), and terminal-escape injection in listings. Aim
   `/security-review` at `instruments/ccmail`, `instruments/install` and the moved functions in
   a scratch clone, as *House rules* says; weigh a clean pass over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-12-20 UTC, at HEAD
`f414795b`, from the worktree root, under `nice`, with Node 24.18.0 and Python 3.14.6 on `PATH`
and macOS's `/usr/bin/mandoc`; its results are in the held sibling. Read exit codes explicitly.
Check `uptime` first (the load average was above 20 when these ran); run one heavy process at a
time, with a long timeout.

```
nice -n 10 node --test --test-concurrency=1 instruments/ccmail.test.js \
  instruments/install.test.js; echo "exit=$?"
mandoc -T lint -W style instruments/man/ccmail.1; echo "exit=$?"
bash -n instruments/install; echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1326-ccmail-own-cache-and-install-recheck-cold.md \
  --commit bcc6a2c9 --commit f019f76d --commit 286e331f --commit 9154e9c0 \
  --commit 91b587b0; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints.

**Live, read-only:** whether the machine's installed `~/.local/bin/pdftoppm` is the PDFKit
renderer and older than `instruments/ccpdf/pdfrender.swift` (`ls -l`, `grep -aq` as install
does; read only). **NOT RUN, and not to be run:** `instruments/install` against the real
`~/.local/bin` (run it with a scratch `HOME` and `DEST` only); any `ccmail` command that reaches
Google (`--auth`, `--search`, `--get`, `--status` with live credentials); a real `ccpdf/setup`
build outside a scratch prefix. Say in the verdict what each would have shown and why it was
not run.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why. No push,
  no write to GitHub, no write to any child, no call to any mailbox.
- **Never print a secret** or any personal data, and never read the Keychain entry or the cloud
  CLI's login file. Probes use synthetic trees under your scratchpad, run with a scratch `HOME`
  and neither `XDG_CACHE_HOME` nor `CCMAIL_DEST` from your own environment, deleted when you
  finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Child repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by
  bare name from `PATH`: run `instruments/<x>` from your worktree.
- `/security-review` reads the session's pending diff, not this delta. Aim it at the code by
  reproducing the diff in a scratch clone, or discharge it by grounds and do the code-altitude
  read by hand, never with this brief or its sibling dirty.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/` (the `ccmail` passes of 2026-09-25, 2026-10-17 and 2026-11-09
among them), every delta commit's message body, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer, `160/1200`,
`160/2200` and `160/2230` included), and these beyond their first line, since their notes carry
the author's account:

- `docs/roadmap/210-instruments-open-features/130-ccmail-rule-4-review-queued.md`
- `docs/roadmap/210-instruments-open-features/140-ccgrab-web-media-capture-instrument.md`
- `docs/roadmap/480-adoption-from-the-url-alone-mike-commissioned/010-a-stranger-s-session-installs-atelier-from-the-url.md`,
  except its *Done means* paragraph, named above as the standard

The held sibling,
`atelier--2026-12-20-1326-ccmail-own-cache-and-install-recheck-cold.deferred.md`, is kept
outside the tree and released to you once your findings are committed. The delta's own
comments, help text, man page, README and changelog lines carry the author's account of why;
they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features \
  --also-exclude docs/roadmap/480-adoption-from-the-url-alone-mike-commissioned \
  "ccmail-cache|SWEEP_ID_RE|sweepRoot|claimOwnCache|adoptable|gmail.readonly|--remove"
```

(The two folder exclusions are wider than the files listed above; that is on purpose, as both
folders hold the authors' notes on these features.) `--include-barred` only with disclosure in
the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor
   and the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered `CMR1`… , each with its evidence and a counselled fix, below a divider in
   this file. Commit them. That commit is the point after which deferred material may be read.
3. Phase 2: open the barred items, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed
   at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3), naming each finding's class (issue, or which kind of risk) as
   § *When a finding is fixed before use* asks. Record your method beside the findings: what you
   examined, in what order, for which check, each with its exact command or file and line and
   its result, and what you left out and why. The findings are the principal's to decide
   (rule 3). Under the same section, the chain stops at a re-check that returns no MAJOR of the
   counted kinds; if that count is not falling, the verdict says so for him.
