# Cold re-check — `ccmail` cleans up only a cache it made itself, the rest of `CCR1` to `CCR8`, and `instruments/install` taking names and `--remove` (`160/2120`, for `160/1200`)

**Status: ACT 1 WRITTEN 2026-12-27 UTC — provisional verdict Sound with findings (0 MAJOR,
11 MINOR, 1 NIT), below the divider, by a Fable 5.2 reviewer under orchestrator `da4d2a69`.
Act 2 (reconcile against the deferred material) not yet run. The findings are the principal's
to decide (rule 3). Was: QUEUED 2026-12-20 UTC, briefed, not run.**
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

---

# Verdict, act 1 (provisional): Sound with findings

**Written 2026-12-27 UTC by the cold reviewer, before any deferred material was opened.** Act 2
(reconcile against the barred items and the held sibling) closes the verdict and may add
findings; until then this is provisional.

**Provisional verdict: Sound with findings.** 0 MAJOR · 11 MINOR · 1 NIT (eight small parts).
The first pass's MAJOR (`CCR1`) is closed: its probe no longer deletes anything, the control
still deletes, and I could not make the sweep delete or re-permission anything outside a
directory that is, or looks exactly like, `ccmail`'s own cache. No path in `ccmail` changes
mail in the mailbox. The installer removes nothing that points elsewhere, save one contrived
link shape. What I found is narrower: words that say more than the code does, checks that pass
without checking, and a few small behaviours an operator would not expect.

**Chain (rule: *When a finding is fixed before use*).** This re-check returns no MAJOR, so no
MAJOR of the counted kinds. The pass it re-checks returned one. The count is falling and, on
act 1's findings, the chain stops here.

## Provenance (rule 4, V7)

- **Reviewer:** one fresh session, model **Fable 5.2, id `claude-fable-5-2`**, as the harness
  names it. On tier. It was started for this pass alone and had read nothing of the repo
  before its spawn prompt.
- **Spawned by:** the per-pass orchestrator, headless Opus 5.5 session `da4d2a69`, itself
  started for this pass by drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. Off-tier,
  disclosed: it holds the context partition and commits the records; it formed no finding and
  wrote no severity. Nothing it sent me holds a question about the delta, a pointer to where
  risk lives, or a request to change a finding (its words are quoted below so this can be
  checked).
- **Barred set, as the orchestrator gave it** (I was started or instructed by none of them):
  the brief-writer `eda9fccb`; its starter `5ec7b52c`; queue run `4817868d`, every worker it
  started and everything they started or instructed; and `08cd3b95` and `75ab06e1`, two session
  ids the orchestrator found when it read the `210/140` and `480/010` items for session ids
  only.
- **Approval:** the principal approved this pass as part of the weekly review drain on
  2026-12-27 about 11:10 UTC (2026-12-28 about 00:10 NZDT), by typing the review run command
  with no further words. The board claim is commit `4325e1c0`.
- **Contact:** none from any author session. All I received is the spawn prompt below, the
  harness's own start-up context, and the results of my own tool calls (among them the text
  of the `/security-review` skill; see *Exposures*).
- **Review worktree:** the pass's own worktree (folder `atelier-160-2120-1738`, `<WORKTREE>`
  below), HEAD pinned at
  `4325e1c0040ed70023db4847f6cd25e8ca354eaf`, clean when I started and clean until I wrote this
  section. I wrote to this file and to my review log (`<REVIEW_LOG>`, outside the repo) only.

**The spawn prompt, quoted.** Words unchanged; re-wrapped to this file's width; each absolute
path replaced by its placeholder (`<WORKTREE>`, `<REVIEW_LOG>`, `<HELD_COPY>`), as rule 4 asks
of a public repo. In the first three bullets the placeholder names are set in code type and
the two paths they stood for are marked as replaced.

> You are the cold reviewer for one rule-4 review pass in the atelier repo. Placeholders, for
> when you quote this prompt in the verdict (the repo is PUBLIC; replace each absolute path
> with its placeholder and say you did):
> - `<WORKTREE>` = *(an absolute path, replaced)*
> - `<REVIEW_LOG>` = *(an absolute path, replaced)*
> - `<HELD_COPY>` = (given to you later, in the act 2 release message)
>
> **Who you are and what to do.** Item: `atelier:160/2120` (rule-4 cold re-check: `ccmail`
> cleans up only a cache it made itself, the rest of `CCR1`–`CCR8`, and `instruments/install`
> taking names and `--remove`). Worktree: `<WORKTREE>`. Brief:
> `<WORKTREE>/docs/reviews/2026-12-20-1326-ccmail-own-cache-and-install-recheck-cold.md`. Use
> absolute paths and `git -C "<path>"` everywhere; never `cd`. Double-quote every path in a
> shell command (a path may hold a space). Read the brief in full first and follow it, with
> `docs/method/REVIEW.md` for the verdict shape. Read the repo's `CLAUDE.md` too.
>
> **Start-up reading.** Skip the repo's session-log step (`docs/sessions/`), whatever the
> repo's read order says: the log is on the barred list (REVIEW.md rule 2), and the brief says
> so too. Honour every other item on the brief's deferred-reading list until act 2.
>
> **Provenance (put it in the verdict).** Review tier: Fable, the newest version, checked at
> selection. You were spawned by the per-pass orchestrator, headless Opus 5.5 session da4d2a69,
> which was started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The
> orchestrator holds the context partition, commits the records, forms no finding and writes
> no severity. Barred set (you were not started or instructed by any of them): the
> brief-writer `eda9fccb`; its starter `5ec7b52c`; queue run `4817868d`, every worker it
> started and everything they started or instructed; and `08cd3b95` and `75ab06e1`, the two
> session ids the orchestrator found when it read the `210/140` and `480/010` items for
> session ids only (neither keeps a claim line naming a build worker), added to the barred set
> as the brief asks. The principal approved this pass as part of the weekly review drain on
> Mon 2026-12-28 ~00:10 NZDT (2026-12-27 ~11:10 UTC), by typing the review run command with no
> further words, his standing form for ordering the weekly drain. The board claim landed as
> commit `4325e1c0`. Quote in the verdict's provenance what the orchestrator told you — this
> spawn prompt, the barred-set choice above, the act 2 release message and any resume message
> — verbatim or as an attached section (REVIEW.md rule 4), with the absolute paths replaced by
> the placeholders above, and say that was done.
>
> **The model you run as.** State in the verdict's provenance the model you find yourself
> running as (exact id as you know it). If it is not Fable, stop at once, review nothing,
> write nothing, and reply to the orchestrator saying so.
>
> **The partition.** The brief's held sibling was removed from the tree on purpose. Never look
> for it in git history, other checkouts, scratchpads, temp directories or anywhere else. It
> is released to you after act 1 is committed.
>
> **The review log.** A review earns trust only if its method can be checked, so keep a
> running log at `<REVIEW_LOG>` (outside the repo; create the directory if needed). Log each
> check and its result, with the exact command or file and line; each candidate finding with
> its evidence and the criterion that decides it; each point checked and not raised. Enough
> for a third party to re-run the method and reach the same verdict. No secrets or live
> captures in it. Keep the wording to checks and evidence. Until act 2 is saved nobody else
> reads, edits or comments on it, except on the principal's order or to stop harm. At the fold
> the orchestrator appends it verbatim to the review and deletes the file. If you are ever
> revived mid-pass, read your own log first.
>
> **What you may write.** The review log, and otherwise only the brief file: act 1 below a
> `---` divider, an updated Status line, the file's own column width (≤ 100), absolute dates
> from `date -u`. Scratch probes go in your own scratchpad, deleted when done.
>
> **Live systems.** Read-only reads as the review needs them. A verb of unsure effect counts
> as a write. No live write of any kind: a check that needs one is NOT RUN, with the reason.
> Allowlist fields before printing anything from a provider read, because such reads can carry
> credentials, and leave no captures in scratch. The brief's NOT RUN list (install against the
> real `~/.local/bin`, any `ccmail` call reaching Google, a real `ccpdf/setup` build outside a
> scratch prefix) stands; say in the verdict what each would have shown and why it was not
> run. Never read the Keychain or a cloud CLI's login file.
>
> **Load.** Several review passes run at once on this machine. Check `uptime` first. Run any
> test suite under `nice -n 10`, one suite at a time, single process (`--test-concurrency=1`,
> no parallel runners), foreground with a long timeout, and prefer the targeted tests a
> finding needs over the whole suite (the brief's re-run lines are still run as written).
>
> **The whole review.** Do every part the brief and REVIEW.md ask for in full, in both acts:
> each file read whole where the brief says to read it, each re-run line run, each probe the
> lenses name. Nothing skipped, sampled or cut short to finish sooner. A part that truly
> cannot be done is named NOT DONE, with the reason, beside the verdict, never left for a
> reader to infer.
>
> **What you must not do.** Commit or push (the orchestrator commits); open GUI apps; print a
> secret; write to a live system; read barred material before act 2.
>
> **Public repo.** Refer to orchestrators by session id only; never write a private repo's
> name or path, a child repo's name, an estate fact, an email address or a home path (use the
> placeholders).
>
> **How to finish act 1.** Write act 1 (findings `CMR1`…, each with evidence, class and
> counselled fix; method; your provisional verdict) below a `---` divider in the brief, update
> its Status line, then reply with: the verdict, the tally, the brief path, and the words "ACT
> 1 SAVED". Then wait: the orchestrator commits act 1 and sends you the release for act 2 (the
> barred items and the held sibling). Act 2 reconciles per the brief's Process step 3 and
> closes the verdict; finish it by replying "ACT 2 SAVED".

The act 2 release message, and any resume message, are quoted in act 2.

**Exposures, disclosed (rule 2).** None was sought, and none changed a finding: every
candidate was already in my log when each happened.

1. **Three commit messages of other passes.** I aimed the harness's `/security-review` at a
   scratch clone. It ignored the path, read this worktree, and printed under "COMMITS" the
   full messages of `d586c6d8`, `163704c7` and `7cbf5f7b`: record commits of three other
   passes of this drain, one of them naming another verdict's word, tally and the gist of its
   MAJOR. Their subjects are CI templates and a guard, not this delta.
2. **Commit subjects.** `git log` on the delta paths showed subjects (never bodies). One run
   of mine named `CHANGELOG.md` too and so listed about sixty unrelated subjects. The
   harness's own start-up context listed the five newest subjects, two of which carry
   another pass's verdict word and MAJOR count.
3. **One wide sweep, names only.** To confirm the `CMR` prefix is free I ran `coldsweep
   --include-barred`, with its output cut to file names before it reached me. The only file
   it named is this brief. `CMR` is free.
4. **Stray lines.** Two coldsweep runs printed single lines from unrelated board items (in
   sections `010`, `020`, `180` and `320`) and tools that matched a search word; a listing of
   `docs/reviews/` showed file names; one command of mine tried to print another review
   file's headings for house form, named a file that does not exist, and printed nothing.
5. **The `480/010` item.** Its *Done means* paragraph only, as the brief allows, cut out by a
   pattern so the rest never printed.
6. **Instruction files.** My harness loaded the repo's `CLAUDE.md` and user-level
   instruction files holding private context, none of which this verdict carries.
7. **A helper model.** Four public pages (two CWE entries, OWASP's path traversal page,
   Google's `users.messages` reference) were read through the harness's fetch tool, which
   answers through a small model. They are look-ups; no judgement was taken from them.

## Scope

The delta as the brief resolves it, read body-free with `coldsweep --commit`: `bcc6a2c9` (the
eight paths), `f019f76d` (its `ccmail`, `ccmail.test.js` and `install.test.js` hunks),
`286e331f`, and `9154e9c0` (the first hunk of `instruments/README.md`). All nine commits the
brief names are ancestors of my HEAD. Later commits on the delta paths that I met: `d2c36bee`
and `502dadc1`, neither touching a line I judge. Every line a finding cites was attributed with
`git blame`; where the line is older than the delta the finding says so. Out of scope by the
brief's non-goals, and not judged: the rest of `ccfiles.js`, `ccgrab`, `ccarchive`, `ADOPT.md`
and the README's needs table as subjects in their own right, `ccstatusline`, and the renderer
itself.

## My load-bearing assumptions, named before the lenses (rule 1)

Mine, written before I read the brief's list a second time; A1–A8 are answered further down.

- **R1.** "Own cache" has to be decidable by the tool at run time. The work decides it three
  ways at once (a fixed location, a marker file, a look at the contents), so the weakest of
  the three sets the real boundary.
- **R2.** A marker proves something only if nothing but the creating run can produce it.
- **R3.** "Never changes the mailbox" rests on what Google enforces (the scope), not on what
  the source happens to call at any one commit; so the scope must be pinned wherever the
  tool chooses it.
- **R4.** The sweep's name test assumes every Gmail message id has one shape.
- **R5.** A message folder that is not swept is other people's mail kept past the promise, so
  every state in which the sweep stands down has to say so, truthfully, where an operator or a
  session will read it.
- **R6.** The installer's "ours" is a statement about where a link really points, and the
  word "into this clone" must survive odd spellings of a path.
- **R7.** "Newer than its source" must mean newer in content, or the rebuild can run when it
  should not and replace a renderer with an older one.
- **R8.** The tests are the only standing proof of each limit, so a limit no test reds on is
  a limit on paper.

How they fared: R1 holds, with the contents test as the real boundary (`CMR12a`). R2 is false
as designed, harmlessly (`CMR1`, `CMR12a`). R3 holds in the code and is half-pinned (`CMR2`).
R4 is unsourced (`CMR11`). R5 fails in two places (`CMR4`, `CMR10`). R6 fails for one spelling
(`CMR6`). R7 is false (`CMR3`). R8 fails for 13 of the 62 mutants I ran (`CMR2`, `CMR9`).

## Findings

Severity is mine. **Class** follows *When a finding is fixed before use*: an **issue** is a
failure I showed happening (the command is given); a **risk** is not shown, and I name its
kind. The findings are the principal's to decide (rule 3); nothing was applied.

### CMR1 — MINOR · issue — Deleting the marker does not stop the tidying

And the marker says two things about itself that are not true.

**Evidence.** `man ccmail`, FILES (`instruments/man/ccmail.1` 462-466, `bcc6a2c9`): "Delete it
and ccmail stops tidying that directory (it is not re-made unless the directory holds nothing
but message folders)." The marker's own text (`instruments/ccmail` 117-119): "this directory
was created by ccmail" and "It never sweeps a directory that lacks this file."

Probe P3g: a scratch home, a marked cache holding one 40-day-old and one 2-day-old message
folder; delete `.ccmail-cache`; run `ccmail --status`. Result: `cache  made 3 path(s) private;
removed 1 message folder(s) ...`, and the marker is back. A cache `ccmail` made holds nothing
but message folders by design, so the exception in the brackets is the normal case and the
off switch never works where it would be used. Probe P2a: an existing empty directory at the
built-in path, which `ccmail` did not create, is marked on the next run, so the file then
tells its reader the directory "was created by ccmail". Probe P2b: a directory that lacks the
file is marked and swept in one run.

**Criterion.** V1 (no claim stronger than its evidence); brief claim 3.

**Counsel.** Decide which is meant. If an operator should be able to switch the tidying off,
give it a real switch (a second file such as `.ccmail-keep`, or an environment variable) that
adoption respects, and document that. If not, drop the sentence. Either way change the marker
text to what is true of an adopted directory ("ccmail treats this directory as its cache").

### CMR2 — MINOR · issue — The tests do not pin the scope `ccmail` chooses at run time

Class in full: an issue of the silent kind, a check that reads green while not checking, shown
by mutation. The tool itself is right at this HEAD.

**Evidence.** The mailbox claim rests on the scope, which Google enforces. Route 2's scope is
fixed at consent. Route 1's is chosen by `ccmail` on every run, at `instruments/ccmail` 305
(`scope: SCOPE` in the claim it signs). The test "the only Gmail scope asked for, anywhere, is
gmail.readonly" (`ccmail.test.js` 786-791) greps the source for `googleapis.com/auth/...` and
checks the consent URL; it never looks at the delegated claim.

Mutant M6d: change 305 to `scope: SCOPE + ' https://mail.google.com/'` (Gmail's full-access
scope, which is not of the `googleapis.com/auth/` form). The whole suite still passes.
Mutant M6c: give `api()` a fourth parameter that sets the HTTP method. The suite passes; "the
Gmail helper can send only GET" is pinned for the four calls the test makes, not for the
helper.

As the code stands at this HEAD there is no write: I listed every network call (`ccmail` 311, 327,
388, 475, 834, 852) and the only scope string is `gmail.readonly`. The gap is in the proof,
and README 891-894 and ADR 0006 362 both say tests pin the scope.

**Criterion.** The principal's reservation (brief, acceptance test: "you never delete any
email from my gmail space"); brief claim 7; A8; V1.

**Counsel.** Build the delegated claim in a small pure function and assert its `scope` equals
`SCOPE` exactly. Make the source check refuse any scope string but the one (match
`mail.google.com` too). Assert `api.length`, or freeze the helper's options, so a method
cannot be passed. **Recurrence step (lens 4):** any credential-holding instrument tests the
scope at the point the tool chooses it, not only where it is spelt.

### CMR3 — MINOR · issue — install tells a stale renderer by file time, which a checkout resets

**Evidence.** `instruments/install` 165 (`bcc6a2c9`): `[ "$PDF_SRC" -nt "$PDF_BIN" ]`. A file's
time in a git checkout is when it was checked out, not when its content last changed.

Live, read-only, on this machine: the installed `pdftoppm` is a regular file that links
PDFKit, built 2026-12-14. Its sha256 begins `da67298cb2650281`. I built this tree's
`pdfrender.swift` in a scratch prefix (probe B2): the result's sha256 begins
`da67298cb2650281`. The installed renderer is byte-for-byte current. Yet `-nt` run from this
worktree, whose copy of the source is dated 2026-12-27, answers "newer", so `instruments/install`
from here would print "renderer is older than its source — rebuilding" and rebuild a renderer
that is already current. From the clone the installed links point into, the same test
answers "current".

Two things follow that I did not run. A checkout holding an *older* `pdfrender.swift` than the
one the installed renderer was built from would replace the newer renderer with the older
one, under a line saying the opposite. That cannot happen with the history as it stands (the rebuild
step and the last renderer change are in the right order) and becomes possible the next time
the renderer changes. Second, shown in scratch (B1, B5): when `ccpdf/setup` declines (another
`pdftoppm` earlier on `PATH`, or the bin folder on `PATH` under a symlinked spelling), install
has already printed "rebuilding", nothing is rebuilt, no warning follows, and the next run
says the same. In B5 the renderer left stale is the one in use.

What holds: a real rebuild through `setup` works (B2, 9 seconds, selftest passes); a build
that fails leaves the old renderer in place (B3); a link, a non-PDFKit file and a missing
renderer are each left alone (suite, and mutants N10 to N10d killed).

**Criterion.** Brief claim 8 and A6; README 196-199 "when `pdfrender.swift` is newer than the
installed binary, and only then"; V1.

**Counsel.** Compare content, not time: have `setup` record the source's hash beside the
binary (or embed it and print it on a `--source-id` flag) and rebuild when it differs. After
calling `setup`, check that the binary changed, and say so when it did not.

### CMR4 — MINOR · issue — `--status` says two untrue things about the sweep

**Evidence.** `instruments/ccmail` 991-992 and 1004-1006 (`bcc6a2c9`) print the sweep's state
from `sweepRoot() !== null` alone.

- Probe P4a: `XDG_CACHE_HOME=rel` (a relative path), `CCMAIL_DEST` unset. `--status` prints
  `downloads   rel/ccmail (set by CCMAIL_DEST: never swept or changed by ccmail)`.
  `CCMAIL_DEST` is not set. Downloads would land under whatever directory the command was run
  from, unswept, and nothing says so.
- Probe P6: an unmarked root holding a stray folder. Standard error says `cache  not tidied —
  ccmail did not make this directory ...`; standard output of the same run says `downloads
  <root> (private; folders not written or re-fetched for 30 days are deleted)`; `--status
  --json` gives `"swept": true`. A session reading the JSON is told the cache expires when it
  does not.

**Criterion.** V1; V5 (the tool contradicts itself in one run); my R5.

**Counsel.** Have `cacheHygiene` return its state and print that: swept, refused (with the
reason), or off (and why: `CCMAIL_DEST`, or a relative cache home). Give `--json` the same
three-way value. For a relative `XDG_CACHE_HOME`, do what the XDG rule says and ignore it
(fall back to `~/.cache`), so downloads never follow the working directory.

### CMR5 — MINOR · issue — "Every spawned test" is not true; one sweeps the caller's cache

**Evidence.** CHANGELOG (`bcc6a2c9`): "Every spawned test uses a scratch `HOME` with neither
`XDG_CACHE_HOME` nor `CCMAIL_DEST` (a developer's real cache was reachable)". Three spawns
build their environment as `{ ...process.env, HOME, PATH, CCMAIL_CONFIG }` and drop neither
variable: `ccmail.test.js` 338, 1011 and 1026 (lines older than the delta, which the delta's
`cleanEnv` did not reach).

Probe: a synthetic cache at `<scratch>/devxdg/ccmail` with a marker and one folder dated
2026-10-01; then `XDG_CACHE_HOME=<scratch>/devxdg node --test --test-name-pattern='a message
id that is not hex' instruments/ccmail.test.js`. The test passes and the folder is gone: the
test's spawns ran the sweep in the cache the caller's environment named. (The other two stop
before the sweep.)

The harm is small now that the sweep works only in `ccmail`'s own cache: the test run did
what any run of the tool would do there. The claim is still false, and the tests still behave
differently under a developer's environment.

**Criterion.** Brief claim 12; V1.

**Counsel.** Route the three through `cleanEnv`. Add one test that fails if any `spawnSync` in
the file is given an environment not built by it.

### CMR6 — MINOR · issue — "Ours" is judged on a link's text, so `<clone>/../x` counts as ours

**Evidence.** `instruments/install` 41 (`286e331f`): `case "$t" in "$BIN_DIR"/*|"$BIN_PHYS"/*)
return 0`. Any target that *begins* with the clone's path counts, wherever it ends up.

- Probe I4: a link `dotdot-out-of-clone -> <clone>/../other`, where `other` is a real file
  outside the clone. `install --remove` printed `gone  .../dotdot-out-of-clone` and removed
  it. README 152-153: "takes out every link that points into this clone ... and leaves
  everything else."
- Probe I5: a *working* link `aa -> <clone>/../other`; `install aa` replaced it with a link
  to the clone's own `aa` and printed an ordinary `link  aa`. README 153-154: "It never
  replaces ... a working link to somewhere else: it says `skip` and why."

The shape is unusual; I do not claim anyone has such a link. Everything else I tried was
right: a real file, a working link elsewhere, a dead link elsewhere, a sibling clone whose
path has this one's as a prefix, and another person's man-page link all survived `--remove`;
a symlinked `HOME`, an alias path to the clone, and names and folders holding spaces, a
leading dash and glob characters all behaved (I4, I6, I7). A relative link and a dot-named
link into the clone are *not* removed, which errs to the safe side (`CMR12g`).

**Criterion.** Brief claim 14 and A5 ("true exactly for links into this clone"); the brief's
worst failure for the installer.

**Counsel.** Judge on the resolved folder alone: drop the text match, or keep it only for a
target that no longer exists (a retired tool), and refuse a target holding a `..` part.
**Recurrence step (lens 4):** an ownership test that guards a delete compares resolved paths;
a test pins the `..` and the sibling-prefix cases (see `CMR9`).

### CMR7 — MINOR · issue — Someone else's dead link is replaced without a word

And the documented undo does not bring it back.

**Evidence.** `instruments/install` 53-57 (`286e331f`): a link that is not ours is skipped
only if its target exists. Probe I5: `bb -> /Volumes/NotMounted/tools/bb` (a target on a disk
that is not mounted) in the bin folder; a full install printed `link  bb -> .../bin/bb`. The
old target is gone and no line says a link was replaced or where it pointed.

The script's header and `--help` do say it ("A link whose target is gone is replaced: that is
what a moved clone leaves behind"), and so does the changelog. The README paragraph (150-154)
and `ADOPT.md` do not: `ADOPT.md` tells a stranger's session "`skip` means something of
theirs has that name. It was left alone", and names `--remove` as the undo. `--remove` takes
the new link out; it cannot restore the old one. A link is dead for ordinary reasons that
are not a moved clone: an unmounted disk, a share that is offline, a tool mid-upgrade.

**Criterion.** The brief's worst failure for the installer ("removing a link or file that is
not atelier's"); `480/010` *Done means* ("Every install step was put to the adopter and could
be declined").

**Counsel.** Either skip a dead link whose target was never inside a clone of this repo, or
keep replacing but print what was replaced (`replaced  bb (was -> <old target>, which no
longer exists)`), so the act leaves a trace that can be undone by hand. Say it in the README
and `ADOPT.md`.

### CMR8 — MINOR · issue — A named install removes other links, and exits 0 on a skip

**Evidence.**

- Probe I3: the bin folder holds `myalias -> <clone>/aa` (an operator's own second name for a
  tool) and `menu-dir -> <clone>/atelier-menu`. `install bb` printed `clean menu-dir — stale
  link removed` and `clean myalias — stale link removed` and removed both. The stale-link
  pass (`instruments/install` 111-122, mostly older than the delta) runs on every install,
  named or not; README 150 says a named install "links only those", `--help` "link only
  these".
- Probe I5: a real file sits at `cc`. `install cc` printed `skip  cc — a real file or folder
  already exists` and exited **0**. A session that asked for one instrument and reads the
  exit status is told it worked.

**Criterion.** Brief claim 14; `480/010` *Done means* ("the instruments it chose on PATH").

**Counsel.** On a named install, leave the stale-link pass out, or say in `--help` and the
README that it runs. Exit non-zero (say 1) when a named instrument or page was skipped, and
keep 0 for the bare install where a skip is expected.

### CMR9 — MINOR · risk (plain) — Ten limits have no test that reds when they are removed

The README's "tests pin each limit" is the part shown false.

**Evidence.** Mutation, on a scratch copy; each mutant changes one site and the suite still
passes.

Each line: the mutant, the limit it removes, and where that limit is promised.

- **N6** — a real file at an instrument's name is no longer skipped: it is replaced.
  Promised in `--help` and README 153.
- **N4** — a sibling clone whose path begins with this clone's counts as ours. A5.
- **N12b** — the man-page clean-up removes any link in the man folder, not only ours.
  `--help`: "only touches symlinks it owns".
- **N4b** — a relative link is no longer refused by `ours`. A5.
- **N10e** — the renderer step runs on a named install. `--help`: "link only these".
- **M1d** — the 4096-byte cap on the marker. Claim 3.
- **M4d** — adoption follows a link when judging "a real directory". Claim 2.
- **M8c** — "the entry's real path must still sit inside the root's". `ccmail` 608.
- **M5d, M5e** — `--get` and `--headers` no longer mark the cache they create. Claim 1
  ("the creating run wrote").
- **M7d** — `--search` prints the subject without the scrubber. Claim 10.

Of the 62 mutants I ran, 49 were killed, among them every one on the marker check,
`SWEEP_ID_RE`, `sweepRoot` and `adoptable`'s main cases, and `ours` being true for any link.
Thirteen survived: the eleven above and `CMR2`'s two. The shown-false part: README 888 says
of the sweep "tests pin each limit", and `instruments/ccmail` 599-600 says "every limit is
pinned by a test"; M1d, M4d and M8c survive.
Three smaller marks on the tests: `ccmail.test.js` 583 asserts `sweepRoot()` equals itself;
line 770 accepts "(no subject)" *or* "Second line"; and the file's header (4-9) still says
the network surface "is deliberately not mocked", above a test that now mocks it.

**Criterion.** A8; V1 for the two "pinned" sentences.

**Counsel.** Add the tests (N6 first: the promise never to replace a real file is the
installer's oldest and has none). For M8c either inject the check so it can be tested or
drop the line from the list of pinned limits. A risk under the section's rule: a low-priority
board item, raised by the first change to `install` or to the sweep that reaches one of these
lines.

### CMR10 — MINOR · issue — Older sentences the fix made untrue: "the 30-day sweep covers it"

**Evidence.** `man ccmail`, `--headers` (`instruments/man/ccmail.1` 320-326, blame `9fc40236`):
"Without --dest, each lands as transport-headers.txt in the message's own cache folder, so
the 30-day sweep covers it". The code comment at `instruments/ccmail` 1239-1240 says the same.
Since `bcc6a2c9`, with `CCMAIL_DEST` set and no `--dest`, the file lands at
`$CCMAIL_DEST/<id>/transport-headers.txt` and no sweep ever runs there (`sweepRoot()` is
null; probe P1). The files hold other people's addresses. ADR 0006 359, the threat row for
the cache at rest, likewise says "tightened on every run" and "only the expiry bounds the
exposure" with no word that under `CCMAIL_DEST` neither applies and clearing is the
operator's job.

**Criterion.** V3 (a changed rule is swept to every mirror site); my R5.

**Counsel.** Say in each place: "in ccmail's own cache; under `CCMAIL_DEST` or `--dest`
nothing is swept and clearing is yours".

### CMR11 — MINOR · risk (plain) — The sweep's name test rests on an unsourced fact about Gmail

**Evidence.** `instruments/ccmail` 110: "A Gmail message id is sixteen lowercase hex
characters." Google's reference for `users.messages` gives `id` as a string, "The immutable
ID of the message", with no length or alphabet. `requireMessageId` accepts 1 to 64 hex
characters (109, 1122), so `ccmail` will download into a folder of any such length; the
sweep, the tightening and adoption accept exactly 16.

If an id of another length exists (or Google changes the form), its folder is never deleted
and never tightened, no line says so, and in an unmarked cache it blocks adoption for good.
Probe P2f: an unmarked cache with one 15-character folder is "not tidied" on every run. The
suite asserts the same of a marked one (`ccmail.test.js` 487-492). On this machine the cache
holds 78 folders, all 16 characters, so I have no instance of another length: a risk, not an
issue.

**Criterion.** V1; my R4; the brief's "opposite failure" (mail kept past the promise,
silently).

**Counsel.** Let `ccmail` know its own folders instead of inferring them from a name: when it
creates a message folder it drops a small file in it, and the sweep takes folders that carry
it. Short of that, print a line when the cache holds hex-named folders it will not sweep.
Evidence that would raise it: one real message id that is not 16 hex characters.

### CMR12 — NIT · risk (plain) unless marked — Eight small things

- **a. What adoption admits, and what the marker therefore means.** Any directory at the
  built-in path that is empty, or holds only 16-hex directories, is adopted (P2a, P2b),
  including one reached through `XDG_CACHE_HOME`, which is also environment (P4g: a folder
  kept untouched under `CCMAIL_DEST` was swept once the same folder was reached as
  `$XDG_CACHE_HOME/ccmail`). I judge this sound: nothing is deleted that does not look
  exactly like a `ccmail` message folder in a place named for `ccmail`'s cache. But the real
  rule is "the built-in path, and marked *or* nothing but message folders"; the words "the
  cache ccmail made itself" and "the marker ... the creating run wrote" say more. ADR 0006 361
  answers "the sweep's root being supplied from the environment" for `CCMAIL_DEST` only.
- **b. No owner check.** Neither the sweep nor adoption looks at who owns the root or the
  marker. In the default place only the operator can write there. With `XDG_CACHE_HOME` in a
  directory another account can write, that account could pre-make `ccmail/` and the sweep's
  check-then-delete window would be theirs to use. Not shown (it needs a second account).
  Counsel: require the root and the marker to be owned by the current user.
- **c. One sender string still reaches the terminal raw.** The message listing prints each
  attachment's `mimeType` unscrubbed (`instruments/ccmail` 1065, older than the delta); `CCR5`
  scrubbed Subject, From and Date. Whether Gmail would pass a control character in that field
  I could not test without a mailbox call.
- **d. A date.** ADR 0006 183 marks the fifth control "added 2026-11-22". The answer was given
  that day; the text was added by `bcc6a2c9` on 2026-12-14. *(issue: V1)*
- **e. The move was not quite behaviour-neutral.** `xmlText` now treats a bare `<` in text
  differently (`a < b <c> d` gave `a  d`, now gives `a < b  d`); `unzip` calls gained a
  60-second limit; the export `realpathLoose` is gone. None matters to well-formed files, and
  every other moved function is identical on every input I gave it. *(issue for claim 13's
  "behave as they did", shown)*
- **f. Which runs sweep.** The man page says "On every run (except --auth)". `--help` and a
  parse error do not sweep either; a bare `ccmail`, which only prints help, does (P7).
- **g. `--remove` edges.** One argument holding a space is read as two names (`--remove "bb
  cc"` removed both). `retired --remove` is refused where `--remove retired` is accepted. A
  relative link and a dot-named link into the clone are left, though the README says "every
  link that points into this clone".
- **h. `--dest` inside the cache.** A `--dest` that names a message folder of the built-in
  cache is swept with it, and one that names the cache root leaves loose files there for
  good. Both are an operator's own odd choice; the words "a directory `--dest` names is never
  swept" do not allow for them.

**Lens 4 routing.** None of `CMR1` to `CMR12` is a hole an outsider can use: each needs the
operator's own account, the operator's own unusual setup, or a future edit. So I counsel
ordinary handling on the board, not the private path in `SECURITY.md`; `CMR12b` is the
nearest to that line and is the principal's call.

## The four lenses

1. **Approach and assumptions.** *Is marker-plus-adoption the "own cache only" that was
   chosen?* In effect, yes: the first pass's failure cannot be reproduced, and what adoption
   admits is only a directory that already looks exactly like the cache, at the cache's
   address. In its own terms, no: the marker cannot mean "this run made it" once adoption
   exists, and its one documented use (delete it to stop the tidying) does not work (`CMR1`,
   `CMR12a`). *Is the built-in location the right boundary when `XDG_CACHE_HOME` is
   environment?* Yes, because that variable names where caches go, which `CCMAIL_DEST` does
   not; the ADR should say so in the row that raises it. *Is a grep enough behind "never
   changes the mailbox"?* The grep is honestly labelled a tripwire. The claim is carried by
   the scope, and the scope is pinned for one route's spelling but not at the point route 1
   chooses it (`CMR2`). *Is the first-pass MAJOR closed in the section's terms?* Yes: its
   failure was shown by a probe; the fix is exercised by that probe as a test, by its control,
   and by my re-drive (P1, P1b) and mutants M3 to M3d.
2. **Correctness and quality.** Claims 1 to 14 re-driven in scratch trees; table below.
3. **Completeness.** Every surface that states the sweep's reach, the mailbox claim and the
   installer's behaviour was read against the code: `--help` of both tools, the man page, the
   README's two passages, ADR 0006, the changelog's two entries and `ADOPT.md`'s four lines.
   Differences: `CMR1`, `CMR4`, `CMR7`, `CMR8`, `CMR10`, `CMR12d`, `CMR12f`. Test count on my
   tree: 95 (82 in `ccmail.test.js`, 13 in `install.test.js`), all passing. The builder's own
   count, and what the first verdict counselled, sit in barred material: compared in act 2.
4. **Security and privacy.** Design altitude: deletion reach checked against OWASP's path
   traversal page and CWE-59 and CWE-367, consulted 2026-12-27 (names are an allow-list; real
   paths are compared; links are refused; the environment-supplied root is closed for
   `CCMAIL_DEST`). The check-then-delete windows in the sweep and in `--remove` are real and
   are usable only by a process that can already write in the cache or the bin folder
   (`CMR12b`). Over-retention if the sweep stands down: `CMR4`, `CMR10`, `CMR11`. Code
   altitude: quoting and globbing in the installer probed with spaces, a leading dash and glob
   characters in tool names, link names, the clone's path and the bin folder's path, all
   right (I6, I7), save a space inside one `--remove` argument (`CMR12g`); terminal escapes in
   listings scrubbed, save `mimeType` (`CMR12c`). `/security-review`: aimed at a scratch clone
   whose pending diff was the code delta; it ignored the path and read this (clean) worktree,
   so it scanned nothing and its result is weighed as nothing. Discharged by grounds, with
   the code-altitude read done by hand under its categories (log, section 12). The exposure
   it caused is disclosed above.

## The delta's claims, one by one

Each line: the claim, the result, and what it was checked by (probe and mutant names are the
review log's).

1. Sweep only in the built-in cache with the marker; never `CCMAIL_DEST` or `--dest`.
   **Holds**; wording in `CMR12a`, `CMR12h`. By P1, P1b, M3 to M3d.
2. Adoption only if everything is a message folder; a line when not. **Holds.** By P2a to
   P2g, M4 to M4c.
3. Marker forms; deleting it stops the tidying. The forms **hold**; the off switch **does
   not** (`CMR1`). By P3a to P3i.
4. `SWEEP_ID_RE` for the sweep, `ID_RE` only to refuse input. **Holds**; the shape is
   unsourced (`CMR11`). By grep, M2 to M2d.
5. The earlier limits; the pure `/` refusal; a relative root ignored. **Holds**; one limit
   untested (`CMR9`). By P4a to P4f, M8, M8b.
6. The first probe is a test, with a control. **Holds.** By the suite, P1, P1b.
7. Never changes the mailbox. **Holds in the code**; the proof has a gap (`CMR2`). By the
   call list, M6 to M6e.
8. Renderer rebuilt when newer; never a first install; a failure keeps the old one. The
   rebuild and the failure case **hold**; "newer" **misfires** (`CMR3`). By B1 to B5 and the
   live sha256.
9. An identical re-fetch renews; reading does not. **Holds.** By the move probe, M7.
10. Listings scrubbed; `--json` as it came. **Holds** for the three fields; `CMR12c`. By the
    code-point sweep, M7b, M7c.
11. Reach wording corrected; the fifth control recorded as an answer. **Holds**; `CMR12d`.
    By reading and grep.
12. Every spawned test has a clean environment. **Does not hold** (`CMR5`). By probe.
13. The move changed no behaviour. **Holds** but for `CMR12e`. By the move probe.
14. Names, unknown names, `--remove`; real files and working links never replaced. **Holds**
    but for `CMR6`, `CMR7`, `CMR8`. By I1 to I8, N1 to N13.

**The brief's assumptions.** A1 holds: no sequence of `HOME`, `XDG_CACHE_HOME`, `CCMAIL_DEST`
(unset, empty, relative, through a symlink) and flags made the sweep delete or chmod outside a
marked or adoptable built-in root. A2 holds in practice (`CMR12a`). A3 is false as worded (an
empty directory, and a copied marker, each make a root sweepable: P2a, P3i) with no harm
found. A4 holds. A5 holds but for `CMR6`. A6 holds for "only atelier's renderer" and "never
without one", not for "only when stale" (`CMR3`). A7 holds but for `CMR12e`. A8 holds for 49
of 62 mutants (`CMR2`, `CMR9`).

## The standing checklist

- **V1** — raised: `CMR1`, `CMR2`, `CMR3`, `CMR4`, `CMR5`, `CMR9`, `CMR11`, `CMR12d`, `CMR12e`.
- **V2** — re-run: the four re-run lines (95 pass, exit 0; `mandoc` lint clean, exit 0; `bash
  -n` exit 0; the checklist, exit 0); the first pass's probe and its control by hand; the
  changelog's "the machine's own renderer ... needs one run of `instruments/install`", which
  is now discharged (the installed renderer matches a build of this tree).
- **V3** — raised: `CMR10`. Checked and not raised: the census record of 2026-11-23 still
  says "four controls" and the old sweep wording; it is a dated measurement, not a mirror.
- **V4** — the sweep's rule is stated in six places (code comment, `--help`, man page,
  README, ADR, changelog) as copies at the point of use, none stamped; they agree but for
  `CMR1` and `CMR10`. Not raised as a finding of its own.
- **V5** — raised: `CMR4`. Cross-references checked for the rule they reach: `--help` and
  `--status` point to `man ccmail`, AUTHORISATION, which holds "What the routes reach"; the
  man page's WHERE FILES LAND holds the sweep rule; the ADR's "2026-11-09 addendum" holds the
  per-route table; the README's "`ADOPT.md` step 5" is the command-line tools step.
- **V6** — lens 4 above.
- **V7** — the brief states its spawn provenance; this verdict restates it above.

## NOT RUN, and NOT DONE

- **NOT RUN: `instruments/install` against the real bin folder.** It would have shown, from
  this worktree, every link skipped as "already links to" another clone, and the current
  renderer rebuilt for nothing (`CMR3`). A live write; barred.
- **NOT RUN: any `ccmail` command that reaches Google.** It would have shown the write path
  end to end (the creating run marking its cache), real ids' shapes (`CMR11`), whether Gmail
  passes control characters in `mimeType` (`CMR12c`), and Google refusing a write under the
  read-only scope. A live credential and a mailbox; barred.
- **NOT RUN: a real `ccpdf/setup` build outside a scratch prefix.** It would replace the
  installed renderer. The same build was run inside a scratch prefix instead (B2).
- **NOT DONE in act 1, by rule:** comparing the builder's test count, and checking whether
  anything the first verdict counselled was left unapplied. Both need barred material; act 2.
- **Could not be done:** aiming `/security-review` at the delta (above).

## Method

In this order: the brief, `REVIEW.md` and `CLAUDE.md` whole; HEAD pinned and the delta
confirmed (`merge-base --is-ancestor`, nine commits, all 0); `instruments/ccmail`, its tests,
`instruments/install`, its tests and `ccfiles.js` read whole; the four delta commits read
body-free; the man page rendered and read whole; `ccpdf/setup` read whole; a read-only count
of the machine's cache and a read-only look at its renderer; the re-run lines; then probes in
scratch homes (the sweep: 32 cases; the test environment; the installer: 8 groups; the
renderer rebuild: 6 cases, two of them real builds in a scratch prefix); 62 mutants against the two
test files; the moved functions compared before and after on every code point; the mirror-site
sweeps; the catalogue look-ups; `git blame` on every cited line. Machine load was 10 to 17
throughout; every suite ran under `nice -n 10`, one at a time, single process.

Every check, its exact command and its result are in my review log (`<REVIEW_LOG>`), sections
0 to 14, which the orchestrator appends to this file verbatim at the fold. The probe scripts
are named there; the scratch trees are deleted.

**Checked and not raised** (the log has each): the sweep under a symlinked `HOME`, a symlinked
`~/.cache`, a symlinked root, an empty `HOME`, empty variables; marker as a link, a directory,
oversized, wrong text, in the parent; a copied marker (only 16-hex folders went, `Invoices`
and `2024` stayed); the check-then-delete window in the default place; a run deleting a
folder another run is writing to (a failed fetch with a message, nothing lost but cache);
`terminalSafe` passing U+2028, U+2029 and zero-width characters (not controls or bidirectional
overrides); the stale-link pass for a bare install (older than the delta, and documented);
two clones installing in turn; the `ccpdf` note on `--remove`; `setup` declining when a real
poppler is ahead on `PATH` (then ours is not the one in use).

*Act 2 follows below once the orchestrator has committed this act and released the deferred
material.*
