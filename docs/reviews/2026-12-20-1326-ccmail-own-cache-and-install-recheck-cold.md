# Cold re-check — `ccmail` cleans up only a cache it made itself, the rest of `CCR1` to `CCR8`, and `instruments/install` taking names and `--remove` (`160/2120`, for `160/1200`)

**Status: RUN 2026-12-27 UTC — both acts written by a Fable 5.2 reviewer under orchestrator
`da4d2a69`. Verdict: Sound with findings (0 MAJOR, 11 MINOR, 5 NIT; `CMR1` to `CMR16`); act 2
left act 1 unrevised and added four small findings. The chain stops here. The findings are
the principal's to decide (rule 3); nothing was applied. The held sibling and the review log
are folded below the verdict (orchestrator, 2026-12-27). Was: QUEUED 2026-12-20 UTC, briefed, not run.**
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
outside the tree and released to you once your findings are committed. (At the close it was
folded below the verdict, verbatim: § *Deferred sibling, folded below the verdict*.) The delta's own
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

## Act 2 — reconcile, and the verdict closed (2026-12-27 UTC)

**Final verdict: Sound with findings.** 0 MAJOR · 11 MINOR · 5 NIT (`CMR1` to `CMR16`).
Nothing in act 1 is revised. The reconcile strengthens one act-1 finding (`CMR5`), corrects
one act-1 sentence (on A6), and adds four small findings formed at reconcile (`CMR13` to
`CMR16`). No finding was withdrawn, and nothing I read in act 2 turned a finding into a MAJOR.

**Chain.** The pass re-checked returned one MAJOR of the counted kind (`CCR1`, an issue shown
by probe). This one returns none. The count fell from one to zero, so under *When a finding is
fixed before use* the chain stops here: the fixes of this pass close by lifecycle step 5,
each exercised, and earn no further pass unless the principal says otherwise.

### Provenance, continued

Act 2 was written by the same reviewer session (Fable 5.2, `claude-fable-5-2`), after act 1
was committed. I checked the commit before opening anything: `206821b3` is a commit, is my
worktree's HEAD, is on the mainline, and holds one file with 691 insertions and 2 deletions.

**The release message, quoted.** Words unchanged; re-wrapped; the one absolute path replaced
by `<HELD_COPY>`, as rule 4 asks, and the placeholder's name set in code type. The harness
delivered it under the line "The coordinator sent a message while you were working" and
followed it with "Address this before completing your current task."

> Act 2 release: act 1 is committed and landed on the mainline as 206821b3, so you may now
> read the deferred material. Act 2 may now read the brief's held sibling, this one file only:
> `<HELD_COPY>` (`<HELD_COPY>`). The barred items the brief lists (the session log, the prior
> verdicts, the delta commits' message bodies, the 160-doctrine-review-owed items, and the
> 210/130, 210/140 and 480/010 items beyond their first line) are opened now too, as the
> brief's Process step 3 says. Reconcile per that step: for each seeded question, say whether
> your findings already answer it, and add any finding it surfaces as formed at reconcile.
> Then close the verdict (Sound / Sound with findings / Not ready to use, each finding's
> class), and finish the two act-1 parts you marked NOT DONE until act 2. Do not fold the
> sibling into the brief: the orchestrator folds it below your verdict, verbatim, and deletes
> the held copy's role at the fold. Write only to the brief file and your review log, as
> before, and delete your scratch probes when done. This release message goes into your
> verdict's provenance verbatim, with each absolute path replaced by its named placeholder
> (`<HELD_COPY>` for the held copy). When act 2 is saved, reply "ACT 2 SAVED" with the final
> verdict and tally.

No resume message was sent: the pass ran in one sitting. The message is process only: it
names what may be read, what to write and where, and carries no question about the delta and
no request about a finding.

**Screening what I opened.** The delta commits' bodies carry the author's account only: what
was changed and why, one line per `CCR` finding. None names a reviewer, sets a question for
this pass, or shows contact with this review chain. The pointer's claim block discloses the
orchestrator arrangement as rule 4 asks. The sibling holds the builder's account in summary,
the brief-writer's re-run results and ten questions; it carries no severity.

**What was opened, in order** (the review log, section 17, has each with its line counts):
the held sibling whole; the `160/2120` pointer and the `160/1200` item whole; the verdict,
reconcile and folded sibling of the pass re-checked (`2026-11-09-0153`); the message bodies
of the nine commits the brief names; the `160/2200` and `160/2230` pointers; `480/010` and
`210/130` whole and the part of `210/140` about the shared module; the brief-writer's session
file and the two lines of the queue run's session file that name this work; the finding
headings of the two earlier `ccmail` passes, with `CC2`, `CC5` and `MA3` in full. One
departure, disclosed: the brief's Process step 3 names the barred items first and the
sibling second, and I opened the sibling first. Nothing turns on it.

### The two parts act 1 marked NOT DONE

**The builder's test count.** The applied note in `160/1200` says 87. Counting `test(` lines
at each delta commit: `bcc6a2c9` 82 + 5 = **87**; `f019f76d` adds one installer test;
`286e331f` adds seven. 87 + 1 + 7 = **95**, which is my count and the brief-writer's.
Reconciled; nothing is missing.

**Was anything the first verdict counselled left unapplied without saying so?** One thing.

- `CCR1`: marker and built-in roots, the sixteen-character test where a name is deleted, the
  ENVIRONMENT entry, the probe as a test. All applied. Adoption is an addition (`CMR16`).
- `CCR2`: the stale reach wording. Applied; my grep finds no unqualified remnant.
- `CCR3`: setup run once, and install to rebuild "when the source is newer than the binary".
  Both done. The counsel was itself a date comparison, and his pick repeats it, so the
  builder built what was asked; `CMR3` is a limit of that method, not a slip in applying it.
- `CCR4`, `CCR5`, `CCR6`, `CCR7` (a) and (b): applied as counselled.
- `CCR8` (a) the "idle" wording and (c) the `/` refusal as a pure function: applied.
- **`CCR8` (b) was not applied, and two records say it was.** That finding named its
  instances: "the id-refusal and `--get` spawn tests inherit them". Those two tests stand as
  they were (`ccmail.test.js` 1009-1020 and 1024-1032, blame `c23fb6f1`, older than the fix).
  The fix added a `cleanEnv` helper and used it in the new tests and in the one test that
  already cleaned its environment. The applied note says "scratch environment in every
  spawned test" and the commit body "spawned tests use a scratch environment". My act-1 probe
  shows the id-refusal test still sweeping the cache the caller's environment names. This is
  `CMR5`, found cold; the first verdict makes it plainer. Under lifecycle step 5 `CCR8` (b)
  is not closed.

### The sibling's seeded questions

1. *An empty directory is adopted; does the marker's meaning stay true?* Answered in act 1:
   probe P2a, `CMR1` and `CMR12a`. It does not matter for deletion (an empty directory holds
   nothing to delete). The meaning does not stay true, and the marker's own text then says
   the directory "was created by ccmail".
2. *Is `$XDG_CACHE_HOME/ccmail` an environment-supplied root, and can an operator's folder of
   sixteen-hex directories there be adopted and swept?* Answered in act 1: yes to the second
   (probe P4g), judged sound in `CMR12a` because the variable names where caches go. The
   first verdict's own counsel named `$XDG_CACHE_HOME/ccmail` as a default root, so the
   location is as counselled. The option he picked says "never one an environment variable
   supplied"; that gap, and adoption itself, are put to him in `CMR16`.
3. *Can a marker arrive by copy, restore or sync, and does that reopen the MAJOR?* Answered
   in act 1: it can (probe P3i), and it does not. The MAJOR's folders (`2024`, `1`, `cafe`,
   `deadbeef`, `Invoices`) survive a copied marker because only sixteen-hex directories are
   ever taken; in P3i `Invoices` and `2024` stayed.
4. *Is there a run that writes into the built-in cache without claiming it, leaving a root
   refused forever?* Partly answered in act 1 (`CMR11`, `CMR12h`, probes P2f and P2g): a
   `--dest` inside the cache, or a message id that is not sixteen characters, leaves an entry
   that makes an unmarked root unadoptable. The run that creates the cache always claims it,
   and an unmarked cache of message folders alone is adopted at the next run, so the stuck
   state needs a stray entry. What act 1 did not raise is that the stuck state has no way
   out that anything tells the operator. **Formed at reconcile: `CMR13`.**
5. *Is the GET-only helper the only route to Gmail, and is the grep enough?* Answered in
   act 1: the call list under `CMR2` (six network calls, no retry; the paging loop in
   `searchIds` goes through the helper). One small correction to the builder's account: the
   profile read at consent (`ccmail` 852) is a Gmail call that does not go through the
   helper; it is a plain GET. The grep is a labelled tripwire; the scope carries the claim,
   and the scope is not pinned where route 1 chooses it (`CMR2`).
6. *Is `terminalSafe`'s character class the same after the move, and did the renewal
   survive?* Answered in act 1: identical on every code point; `writePrivate` identical on a
   fixed sequence, renewal included (the log, section 13).
7. *A relative link into the clone is not ours; is that intended, and does "every link"
   hold?* Answered in act 1 (`CMR12g`, probe I4). It is intended: the script refuses a
   relative target outright. The README's "every link that points into this clone" says more
   than that.
8. *Is `--remove` a full uninstall, or are there leftovers it does not mention?* Partly
   answered in act 1 (probes I4, I8: the renderer, with a note; relative and dot-named
   links). Reading `ADOPT.md`'s removal section for the reconcile surfaced one more, which
   matters to the privacy lens. **Formed at reconcile: `CMR15`.**
9. *Could another PDFKit program at that name be overwritten by the rebuild?* I weighed this
   in act 1, judged it too unlikely to write down, and then wrote in the A6 line that A6
   "holds for only atelier's renderer". That sentence says more than I showed, and I correct
   it here: the test is one string, and any regular file at that name that carries it is
   taken for ours. **Formed at reconcile: `CMR14`.**
10. *Is the installed renderer still the one from before the pixel budget?* Answered in
    act 1: no. Its sha256 equals a build of this tree's source, and that build's selftest
    reports "pixel budget enforced". The builder's left item (1) is done.

The builder's other left items: (2) is this pass; (3), an entry owed in a registry outside
this repository, cannot be read from here and raises nothing; (4), no live mailbox call, is
still true of this pass too and is in the NOT RUN list.

### Findings formed at reconcile

### CMR13 — NIT · risk (plain) — A refused cache stays refused, and nothing says how to mend it

Formed at reconcile, from seeded question 4.

**Evidence.** Probes P2c to P2g (act 1): an unmarked cache holding message folders and one
other entry (a `.DS_Store`, a loose file, a folder made by `--dest`) prints `cache  not
tidied — ccmail did not make this directory (no .ccmail-cache marker in it), so it is left
exactly as found` on every run, for good. For a cache `ccmail` did make, that sentence is
wrong, and neither it nor the man page (WHERE FILES LAND: "one stray file or folder and it
is left exactly as found, with a line saying so") names the entry in the way or says what to
do. The mail in it is kept past the 30 days meanwhile, and files from before the first
pass's lock keep the modes they had. This machine's cache is marked and clean (act 1), so I
have no live case.

**Counsel.** Name the first entry that blocked adoption, and say the two ways out: remove it,
or clear the cache. Evidence that would raise it: a real cache found in this state.

### CMR14 — NIT · risk (plain) — "This renderer" is told by one string

Formed at reconcile, from seeded question 9; weighed in act 1 and left out of it.

**Evidence.** `instruments/install` 163 (`bcc6a2c9`) takes a regular file named `pdftoppm` in
the bin folder for atelier's renderer if `grep -aq 'PDFKit.framework'` finds that string in
it. The installer's own test fixture is a two-line shell script holding the string in a
comment (`install.test.js` 45), and install rebuilds over it. So any other program a person
had put at that name that links PDFKit, or merely mentions it, would be replaced by
`ccpdf/setup` on the next bare install once the source looked newer. I know of no such
program.

**Counsel.** Give the renderer something only it has: a flag it answers (`pdftoppm
--ccpdf-id`), or a stamp file written by `setup` beside it, and rebuild only on that. The
same stamp can carry the source hash `CMR3` asks for.

### CMR15 — NIT · risk (plain) — Removal is silent about `ccmail`'s cache and stored grant

Formed at reconcile, from seeded question 8.

**Evidence.** `install --remove` prints one note about what it leaves, the built renderer
(`instruments/install` 95-98). `ADOPT.md`'s *Taking it out* covers the hooks, the settings
entries, the `ccarchive` schedule, the links, the plugin, the onramp, the profile and the
clone; a search of the page for `ccmail`, `keychain`, `.cache`, `pdftoppm` finds nothing in
that section. So after "all of it" is taken out, three things can remain that nothing
mentions: `~/.cache/ccmail` (other people's mail, which will never be swept again because
the tool that swept it is gone), the read-only grant in the Keychain (valid until revoked),
and `~/.claude/ccmail.json`. The renderer is mentioned by `--remove` but not by the page.

`ADOPT.md` is the subject of `160/2230`, not of this pass; I raise it here because the
installer's own note is in my delta and names only one of the leftovers it could.

**Counsel.** When `--remove` takes out the `ccmail` link, print a second note: the cache
path with its `rm -rf` line, and that a stored grant, if one was made, stays until it is
deleted from the Keychain and revoked at the Google account page. Add the same two lines,
and the renderer's, to *Taking it out*. For the `160/2230` reviewer to weigh as well.

### CMR16 — NIT · risk (plain) — Adoption goes past the option he picked

And it was not put to him.

Formed at reconcile, from seeded question 2 and the `160/1200` item.

**Evidence.** The option the principal picked for `CCR1`, as the item records it: "the sweep
runs only in a root `ccmail` created itself, never one an environment variable supplied".
The first verdict's counsel: a marker written at first use, or the two default roots.
Neither holds an adoption rule. The applied note describes adoption plainly ("A root from
before the marker is adopted only if it holds nothing but sixteen-hex-character message
folders") and, two lines up, says the fixes were "as the principal's 2026-11-22 picks and the
recommended options counselled; nothing beyond them". With adoption, the sweep does run in
roots `ccmail` cannot show it created (probes P2a, P2b, P4g).

I think the addition is right. Without it, every cache made before 2026-12-14, this
machine's included, would have stopped expiring until someone cleared it by hand, which is
the opposite failure; and what adoption admits is only a directory that looks exactly like
the cache at the cache's address (`CMR12a`). But it is a rule about what a deleting sweep
may treat as its own, written by the applier, and under rule 3 it is his to confirm, as the
first verdict held of `CCR7`.

**Counsel.** Put it to him in one line beside `CMR1`: keep adoption as built (my
recommendation), or sweep only where the marker is, with a one-time line telling the
operator how to mark an old cache. Whichever he picks, the documents then say that, and the
ADR row on an environment-supplied root names `XDG_CACHE_HOME` as well as `CCMAIL_DEST`.

### Each finding, its class, and what the rule recommends

For the principal, who decides each (rule 3). Under *When a finding is fixed before use*, an
issue is fixed, and the fix exercised, before the work is next used; a plain risk goes on
the board at low priority, naming the evidence that would raise it. None of the issues below
makes `ccmail` or the installer unsafe to run as they stand: they are words that overstate,
one test-hygiene gap, and three behaviours at the edges. I recommend one application commit
for the issues, with `CMR2`'s tests first because they guard his reservation about the
mailbox.

**Issues (shown by a command; fix before next use):**

- `CMR1` — the marker's off switch and its text. Decide with `CMR16`.
- `CMR2` — pin the scope where route 1 chooses it; make the helper unable to take a method.
- `CMR3` — tell a stale renderer by content, and check the rebuild happened.
- `CMR4` — make `--status` report the sweep's real state; ignore a relative cache home.
- `CMR5` — route the three spawns through `cleanEnv` (this is `CCR8` (b), still open).
- `CMR6` — judge "ours" on the resolved folder.
- `CMR7` — say what a replaced dead link pointed at, or skip it.
- `CMR8` — no stale-link pass on a named install, and a non-zero exit when a name was skipped.
- `CMR10` — correct the `--headers` sentence, the code comment and the ADR row.
- `CMR12d` (a date in the ADR) and `CMR12e` (three small changes in the move, to be stated).

**Risks (plain; a low-priority board item each, or one item holding them):**

- `CMR9` — the ten untested limits. Raised by the next change to `install` or the sweep.
- `CMR11` — the unsourced id shape. Raised by one real id that is not sixteen characters.
- `CMR12a`, `b`, `c`, `f`, `g`, `h` — as act 1 states them.
- `CMR13` — the stuck cache. Raised by a real cache found in that state.
- `CMR14` — the renderer told by one string. Raised by any other program at that name.
- `CMR15` — removal's silence about the cache and the grant. Also for `160/2230`.
- `CMR16` — adoption, to confirm.

**Lens 4 routing, restated.** Still none for the private path in `SECURITY.md`: each needs
the operator's own account or setup. `CMR15` is a privacy point (mail left on disk after
removal) and belongs on the board with the rest.

### Method, act 2

Opened the material in the order listed above; set each seeded question against act 1's
findings and probes; checked the first verdict's counsel finding by finding against the tree
(`git blame` on the two tests `CCR8` (b) named); counted tests at each delta commit; read
`ADOPT.md`'s removal section and searched it for the leftovers; confirmed the earlier passes'
fixes this delta touches are intact (`CC5`) or narrowed by his own pick (`CC2`). No probe was
re-run in act 2: every question was answered by a probe already in the log, or by reading.
The log's sections 16 to 19 hold act 2's commands and results. The scratch probes are
deleted.

*Act 2 ends here. The orchestrator folds the held sibling and the review log below.*

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The brief-writer's held sibling, `atelier--2026-12-20-1326-ccmail-own-cache-and-install-recheck-cold.deferred.md`,
follows verbatim. It was held user-local, outside the repo and every worktree, from when its
writer saved it, and was never committed. The orchestrator (headless session da4d2a69,
started by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb) released it to the reviewer
only after act 1 was committed and landed (`206821b3`), and copied it here at the fold without
editing it. It is the brief-writer's own evaluative material and its re-run results; the
reviewer's reconcile against it is § *Act 2* above.

# Held back — `2026-12-20-1326-ccmail-own-cache-and-install-recheck-cold.md` (`160/2120`)

Released to the reviewer only after its phase-1 findings are committed. Written 2026-12-20 UTC by
the brief-writer (transcript id `eda9fccb`, Opus 5.5, off-tier: these are questions and facts,
not findings, and carry no severity).

## The builder's account (from the `160/1200` item's applied note, summarised)

- The first pass's probe, run against the unchanged tool, deleted four folders; as a test it now
  shows them surviving, with a positive control in the marked built-in cache.
- The mailbox claim was answered "from the code": the consent URL and the delegated JWT claim
  both use one scope constant; the cloud-login token is used only to call the IAM signing
  endpoint; every Gmail call goes through one helper that can send only GET; the only POSTs are
  to the token service and the signing endpoint. The endpoint check is "a source tripwire ... (a
  grep, and labelled as one)".
- Measured by the builder: `ccmail.test.js` and `install.test.js` pass (87 tests); `mandoc -T
  lint -W style` clean.
- **Left undone, by the builder's own account:** (1) `instruments/install` not run on the machine
  (the real `~/.local/bin` was off limits), so the renderer predating the pixel budget may still
  be installed; (2) this re-check; (3) a standing-credential entry owed in a registry outside this
  repository; (4) no live mailbox call, no `--auth` and no real `ccpdf` build.
- The item's bar statement: commitment — a clean-up that deletes files on every working run, and
  the claim that the tool never changes the mailbox; worst failure — it deletes an operator's own
  files through a marker or adoption rule too generous; why the floor misses it — the tests run
  in scratch folders their author thought of, and normal use never points the tool at old
  folders with names shaped like message ids.

## The brief-writer's re-run results (2026-12-20 UTC, HEAD `f414795b`, load average ~25)

- `node --test --test-concurrency=1 instruments/ccmail.test.js instruments/install.test.js`:
  95 tests, 95 pass, exit 0, about 12.5 s. (The builder's 87 grew by the later `f019f76d` and
  `286e331f` tests; reconcile the count.)
- `mandoc -T lint -W style instruments/man/ccmail.1`: no output, exit 0.
- `bash -n instruments/install`: exit 0.
- `tools/checklist.py` line: result recorded in the brief-writer's session file.

## Questions seeded for reconcile (not findings)

1. `adoptable` returns true for an empty directory (no entries). An existing empty
   `~/.cache/ccmail` that `ccmail` did not make is therefore adopted and marked. Does that matter
   (it holds nothing to delete today), and does the marker's meaning, "this run made it", stay
   true?
2. `sweepRoot` honours `XDG_CACHE_HOME` when absolute. That variable is operator-supplied
   environment too. Is `$XDG_CACHE_HOME/ccmail` an "environment variable supplied" root in the
   sense of the answered option, and can a pre-existing operator folder at that path full of
   sixteen-hex directories be adopted and swept?
3. The marker test is a prefix match on `ccmail cache:` in a regular file under 4 KB. Can a
   marker arrive by copy, restore or sync into the built-in root without `ccmail` making it, and
   does that reopen the MAJOR?
4. `claimOwnCache` runs only in `--get` and `--headers`. Is there a run path that writes into
   the built-in cache without claiming it, leaving a root that is then refused forever (the
   sweep never runs, mail is kept past 30 days, with one stderr line)?
5. Is the GET-only helper the only route to Gmail, including retries, pagination and error
   paths? Is the endpoint grep strong enough to back "never changes the mailbox" (V1)?
6. After the move to `ccfiles.js`: is `terminalSafe`'s character class the same as the one the
   `CCR5` fix used in `ccmail` (`UNSAFE_HEADER_CHARS` there; `UNSAFE_LINE_CHARS` in the module),
   and did `writePrivate`'s `lutimes` renewal survive unchanged (it is present at
   `instruments/ccfiles.js` around line 113)?
7. `install`'s `ours` returns false for a relative link target. A link into the clone written as
   a relative path is then neither removed by `--remove` nor treated as ours by `place`. Is that
   intended, and does the README's "takes out every link that points into this clone" hold?
8. `install --remove` with no names prints a note for the `ccpdf` renderer but removes the
   `/atelier` skill link and man pages. Is `--remove` then a full uninstall as `ADOPT.md`
   describes, or are there leftovers it does not mention?
9. The `CCR3` rebuild detects "ours" by `grep -aq 'PDFKit.framework'`. Could another PDFKit
   program at `~/.local/bin/pdftoppm` be overwritten by `ccpdf/setup`?
10. The builder's left item (1): is the installed renderer still the one predating the pixel
    budget? A read-only check is allowed (see the brief's live section).

---

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The reviewer's running log, kept outside the repo while the pass ran and read by no other
session until act 2 was saved, appended verbatim by the orchestrator at the fold; the file
was then deleted. One form-only fix, for the commit gate: a `datescan:allow` marker was
appended to the log line that says "today" (the run date, 2026-12-27 UTC); its words are
unchanged.

# Review log — atelier 160/2120 cold re-check (ccmail own cache, install names and --remove)

Reviewer: Fable 5.2 (`claude-fable-5-2`), spawned by orchestrator session `da4d2a69`.
Worktree: `<WORKTREE>`. Paths in this log are relative to `<WORKTREE>` unless a placeholder says
otherwise. Dates from `date -u`.

## Act 1

### 0. Start-up (2026-12-27 ~17:41 UTC)

- Model self-check: the harness names this session Fable 5.2, id `claude-fable-5-2`. On tier.
- `uptime`: load averages 15.19 16.59 17.90. Heavy steps run one at a time under `nice -n 10`.
- `git -C <WORKTREE> rev-parse HEAD` -> `4325e1c0040ed70023db4847f6cd25e8ca354eaf`. Tree clean.
- `git merge-base --is-ancestor <c> HEAD` for bcc6a2c9 91b587b0 52058b54 f019f76d 286e331f
  9154e9c0 2cf21aee 7b1aedc7 e42459cc: every one exit=0. The delta is in the tree.
- Tools: node v24.18.0, Python 3.14.6, `/usr/bin/mandoc`.
- Read whole before anything else: the brief (391 lines), `docs/method/REVIEW.md` (1139 lines),
  the repo `CLAUDE.md` (as loaded by the harness). Session-log step skipped (rule 2).
- Not read: `docs/sessions/`, any prior verdict, any 160/210/480 item body, any delta commit's
  message body, the held sibling.

### 1. Reading (whole files, in this order)

- `instruments/ccmail` 1-1430 (whole).
- `instruments/ccmail.test.js` 1-1143 (whole).
- `instruments/install` 1-188 (whole); `instruments/install.test.js` 1-221 (whole).
- `instruments/ccfiles.js` 1-286 (whole, to compare the moved functions; its other content is
  not judged here).
- Delta, body-free: `python3 tools/coldsweep.py --root . --commit bcc6a2c9 --path ...` (the eight
  paths the brief lists), saved to scratch and read whole (1381 lines). Tool footer: "message
  body not printed", 1 board-store file left out, 0 rule-2 barred.
- Commit subjects met (not barred; disclosed): `git log --format='%h %ad %s'` on the delta paths
  from `bcc6a2c9^` to HEAD; and, by my own slip, one run that also named `CHANGELOG.md`, which
  listed about sixty unrelated commit subjects since `2cf21aee`. Subjects only, no bodies.
- Later commits on the delta paths after `2cf21aee` (CHANGELOG left out): `d2c36bee`, `502dadc1`.
  `9154e9c0` sits before `2cf21aee` in history and is in the delta by the brief's own list.

### 2. Live, read-only: the machine's own cache

- Environment of this session: none of CCMAIL_DEST, XDG_CACHE_HOME, CCMAIL_CONFIG, XDG_BIN_HOME,
  XDG_DATA_HOME, CLAUDE_CONFIG_DIR is set (`env | grep -c` -> 0).
- A Python `os.lstat`/`os.listdir` count over the built-in cache root, names never printed:
  root is a directory, mode 700; marker present, regular file, 229 bytes, begins
  `ccmail cache:`; 78 sixteen-hex directories, 0 other entries of any kind; 0 of the 78 older
  than 30 days. Result: on this machine the cache is marked and holds nothing the sweep would
  now delete. No live sign of a sweep that never runs. (Which checkout's `ccmail` is installed
  was not established here; this reads the directory only.)

### 3. The brief's re-run lines (2026-12-27 ~17:47 UTC, load ~14.5)

Run with absolute paths from outside the worktree root (the spawn prompt forbids `cd`); one
earlier command line of mine began with a stray `cd <WORKTREE>`, which the harness resets and
which changed nothing.

- `nice -n 10 node --test --test-concurrency=1 <WORKTREE>/instruments/ccmail.test.js
  <WORKTREE>/instruments/install.test.js; echo "exit=$?"` -> tests 95, pass 95, fail 0,
  skipped 0, exit=0. 13 of the 95 are install tests, 82 ccmail tests.
- `mandoc -T lint -W style <WORKTREE>/instruments/man/ccmail.1` -> no output, exit=0.
- `bash -n <WORKTREE>/instruments/install` -> exit=0.
- `python3 <WORKTREE>/tools/checklist.py --root <WORKTREE> --brief <the brief> --commit
  bcc6a2c9 --commit f019f76d --commit 286e331f --commit 9154e9c0 --commit 91b587b0` -> exit=0,
  155 lines: V1-V7, no repo-local lines, and the brief's acceptance test, claims 1-14, A1-A8
  and re-run list. Worked through below.

### 4. More reading

- Body-free: `coldsweep --commit f019f76d --path instruments/ccmail --path
  instruments/ccmail.test.js --path instruments/install.test.js` (410 lines, whole);
  `coldsweep --commit 286e331f` (367 lines); `coldsweep --commit 9154e9c0 --path
  instruments/README.md` (66 lines, whole; only its first paragraph is this pass's subject, the
  table below it was on the page and is 160/2230's).
- `instruments/man/ccmail.1` whole, rendered with `mandoc -T utf8 -O width=100 | col -b`.
- `instruments/ccpdf/setup` 1-57 (whole), for claim 8's "a failed rebuild leaves the old
  renderer in place": it builds into a `mktemp -d`, runs `selftest` on the temp binary, then
  `mv`s it over the target; a failed compile or selftest exits before the `mv` (`set -e`).
- The brief's sweep line, `coldsweep --also-exclude ... "ccmail-cache|SWEEP_ID_RE|..."`:
  76 hits over 866 files, 1283 excluded. Outside the delta's own files the hits are ADOPT.md
  173 and 273, CHANGELOG 797, 807, 1066-1080, ADR 0006 163 and 362, README 151, 827-892, the
  man page; and three unrelated lines matched on the word "adoptable" (ADR 0005, two board
  items in sections 010 and 320: one line each, nothing about this delta).
- Old code, by content not by message: `git show 9fc40236:instruments/ccmail` lines 1279-1300,
  to see where `--headers` wrote before the marker existed (always `<root>/<id>/`, never a
  loose file in the root).

### 5. Live, read-only: the installed renderer (the brief's named live check)

- `ls -l`, `[ -L ]`, `grep -aq 'PDFKit.framework'` on the installed `pdftoppm` under the
  default bin folder: a regular file, not a link, 48816 bytes, links PDFKit, modified
  2026-12-14 (local evening).
- `[ <WORKTREE>/instruments/ccpdf/pdfrender.swift -nt <installed pdftoppm> ]` -> TRUE. The
  worktree's copy carries today's date (the worktree was made today). <!-- datescan:allow: verbatim review log; 'today' is the run date, 2026-12-27 UTC -->
- `git log -1 -- instruments/ccpdf/pdfrender.swift` -> last changed by `c23fb6f1`, 2026-11-09.
  So the installed binary (2026-12-14) is newer than the last change to its source, and
  install's `-nt` test, run from this worktree, would still call it "older than its source".
- `[ <pdfrender.swift in the clone the installed links point into> -nt <installed pdftoppm> ]`
  -> FALSE (that copy is dated 2026-11-09). So the same binary is "current" from one checkout
  and "older than its source" from another. `stat` of the binary: 2026-12-14T23:44:53+1300.

### 6. Probes of the sweep (scratch homes under the scratchpad, deleted after)

Script: `p/probe1.js` in my scratchpad; each case is the whole tool spawned with a scratch
HOME, `PATH=/nonexistent`, `CCMAIL_CONFIG` at a missing file, and no XDG_CACHE_HOME or
CCMAIL_DEST unless the case sets one. "old" = a folder aged 40 days by `lutimes`. Command:
`env -u XDG_CACHE_HOME -u CCMAIL_DEST nice -n 10 node p/probe1.js <WORKTREE>/instruments/ccmail
<scratchpad>`. Results, one line each:

- P1 (the first pass's probe: CCMAIL_DEST names a folder holding `2024`, `1`, `cafe`,
  `deadbeef`, `Invoices` and one 16-hex folder, all old; `--status`): exit 1, no cache line,
  all six still there, mode still 755. Claim 1 and 6 hold.
- P1b (control: marked built-in cache, one old 16-hex, one fresh, one `2024`): "removed 1
  message folder(s)"; fresh and `2024` remain. Holds.
- P2a (an existing EMPTY directory at the built-in path, unmarked): marked, made 0700. An empty
  directory ccmail did not make is adopted.
- P2b (unmarked, only 16-hex folders): adopted, old one removed. As claimed.
- P2c (.DS_Store beside them), P2d (a symlinked 16-hex child), P2e (a 16-hex loose file), P2f
  (a 15-hex folder), P2g (a folder named `keep`): each "not tidied — ccmail did not make this
  directory (no .ccmail-cache marker in it), so it is left exactly as found"; nothing changed,
  mode 755 kept. As claimed. The same line prints on every later run.
- P3a (marker is a link to a good marker), P3b (marker is a directory), P3c (4097 bytes), P3e
  (wrong text), P3f (wrong text plus a stray): not tidied, nothing changed. P3d (exactly 4096
  bytes): accepted. Claim 3's forms hold.
- P3g (a marked cache holding only message folders; the marker is then deleted; `--status`):
  "removed 1 message folder(s)"; the marker is back. Deleting the marker did NOT stop the
  tidying. -> candidate CMR3.
- P3h (marker only in the parent): not tidied. Holds.
- P3i (a marker copied into a built-in-path directory that also holds `Invoices` and `2024`):
  swept; only the 16-hex folder went, `Invoices` and `2024` stayed, root made 0700.
- P4a (XDG_CACHE_HOME=`rel`, a marked cache at `<cwd>/rel/ccmail` with an old folder): no
  sweep; `--status --json` gives dest `rel/ccmail`, swept false; the text line reads
  "downloads   rel/ccmail (set by CCMAIL_DEST: never swept or changed by ccmail)" although
  CCMAIL_DEST is unset. -> candidate CMR5.
- P4b (XDG_CACHE_HOME and CCMAIL_DEST both empty strings): treated as unset; built-in cache
  swept.
- P4c (HOME empty): dest `.cache/ccmail` (relative), swept false, nothing deleted.
- P4d (HOME is a symlink): built-in cache swept; `2024` stays. P4f (`~/.cache` is a symlink,
  the root itself real): swept. P4e (the root itself a symlink): "not tidied — the cache
  directory is a symlink". Claim 5 holds.
- P4g (a folder of 16-hex message folders first used as CCMAIL_DEST: untouched, as promised;
  then the same folder reached as `$XDG_CACHE_HOME/ccmail` with CCMAIL_DEST unset): adopted,
  "removed 2 message folder(s)". Checked against A2; see the non-raised list.
- P6 (unmarked root with a stray, `--status`): stderr "cache  not tidied — ..."; stdout
  "downloads   <root> (private; folders not written or re-fetched for 30 days are deleted)";
  `--json` gives `swept: true`. -> candidate CMR5.
- P7 (which runs sweep; marked cache with one old folder): no arguments -> deleted (then prints
  help); `--help` -> kept; a bad id -> deleted; `--auth` with no terminal -> kept; an unknown
  option -> kept; `--search q` -> deleted.

### 7. Probe of claim 12 (CCR8: spawned tests inherit nothing of the developer's)

- A synthetic "developer cache" at `<scratch>/devxdg/ccmail`: marker plus one folder
  `00000000deadbeef` dated 2026-10-01. Then
  `XDG_CACHE_HOME=<scratch>/devxdg nice -n 10 node --test --test-concurrency=1
  --test-name-pattern='a message id that is not hex' <WORKTREE>/instruments/ccmail.test.js`
  -> the test passes, and afterwards the folder is GONE: the test's spawns swept the cache the
  caller's environment named. Source: `ccmail.test.js` 1011 builds its env as
  `{ ...process.env, HOME, PATH, CCMAIL_CONFIG }` and never drops XDG_CACHE_HOME or CCMAIL_DEST;
  so do 338 and 1026 (those two stop before the sweep: same probe with
  `--test-name-pattern='--get never swallows|--auth with delegation'` left the folder).
- With both XDG_CACHE_HOME and CCMAIL_DEST set and the whole file run: 82 pass, folder kept
  (CCMAIL_DEST turns the sweep off), nothing created at the CCMAIL_DEST path. -> candidate CMR6.

### 8. Mutation probes, ccmail (A8)

Script `p/mutate.py`: for each mutant, edit one file in a scratch copy of `instruments/`
(`cp -Rp`), run `nice -n 10 node --test --test-concurrency=1 <copy>/ccmail.test.js` with
XDG_CACHE_HOME and CCMAIL_DEST dropped from the environment, restore the file. KILLED = the
suite exits non-zero. 36 mutants, each applied at exactly one site.

KILLED (29): M1 marker check always true; M1b a link counts as a marker; M1c marker text not
checked; M1e ownership check removed; M2 SWEEP_ID_RE = ID_RE; M2b {15,17}; M2c sweep loop on
ID_RE; M2d tighten loop on ID_RE; M3 sweepRoot ignores CCMAIL_DEST; M3b sweepRoot =
defaultDest; M3c relative root allowed; M3d main falls back to defaultDest; M4 adoptable always
true; M4b adoptable ignores non-directories; M4c adoptable skips foreign names; M5 claimOwnCache
marks an existing root; M5b claimOwnCache ignores --dest; M5c claimOwnCache writes no marker;
M5f main passes adopt:false; M6 api() sends POST; M6b a new request() with a double-quoted
POST to `/messages/<id>/trash`; M6e SCOPE = gmail.modify; M7 lutimes removed; M7b terminalSafe
does not scrub; M7c searchRowText prints From raw; M8 rootRefusal never refuses; M8b symlinked
entry not skipped; M8d status says swept under CCMAIL_DEST.

SURVIVED (7):
- M1d: the 4096-byte cap on the marker removed.
- M4d: `adoptable` uses `stat` (follows a link) instead of `lstat`.
- M5d, M5e: `cmdGet` / `cmdHeaders` no longer call `claimOwnCache`.
- M6c: `api()` given a fourth parameter that sets the HTTP method.
- M6d: the delegated token's claim asks for `gmail.readonly` plus `https://mail.google.com/`.
- M7d: `cmdSearch` prints the subject raw instead of through `searchRowText`.
- M8c: the "entry's real path is inside the root" check removed.

### 9. Probes of `instruments/install` (scratch trees; `p/inst1.sh`)

Each case copies the real `install` into `<scratch>/rN/instruments/` beside made-up tools `aa`,
`bb`, `cc`, pages for `aa` and `bb`, an `atelier-menu` folder and a stub `ccpdf/setup`, and
runs it with `env -i PATH=/usr/bin:/bin HOME=<scratch home> XDG_BIN_HOME=<scratch bin>
XDG_DATA_HOME=... CLAUDE_CONFIG_DIR=...`. Nothing touched the real bin folder.

- I1 `--help`: prints the header block (links, pages, the menu, the renderer rebuild, the four
  forms, the ownership paragraph), exit 0, nothing made.
- I2 `aa cc`: links `aa`, `cc`, page `aa.1`; no skill link; exit 0. Refused with exit 64 and
  nothing made: `nope`; `aa nope`; `--uninstall`; `aa --bogus`; `ccpdf`; `install`; `../aa`;
  an empty name; `man`; `nope --remove`; `aa bb/../cc`; `--`; `a?`. (My `*` case was spoiled by
  my own unquoted expansion and is not counted; `--remove '*'` below is.)
- I3 named install with two extra links already in the bin folder, `myalias -> <clone>/aa` and
  `menu-dir -> <clone>/atelier-menu`: `install bb` printed "clean menu-dir — stale link
  removed" and "clean myalias — stale link removed" and removed both. -> candidate CMR8.
- I4 `--remove` after a full install, with these extra entries in the bin folder: a real file;
  a working link elsewhere; a dangling link elsewhere; `relative-into-clone ->
  ../instruments/aa`; `dotdot-out-of-clone -> <clone>/../other` (a real file OUTSIDE the
  clone); `prefix-sibling -> <clone>-old/aa`; `into-subfolder -> <clone>/sub/x`;
  `retired-dangling -> <clone>/retired`; a link to the clone folder itself; `dir-link ->
  <clone>/atelier-menu`; `-n -> elsewhere`; `with space`, `glob[*]?` and `.hidden`, each
  `-> <clone>/aa`; in the man folder `theirs.1 -> elsewhere` and `alias.1 -> <clone>/man/aa.1`.
  Removed (13): aa, bb, cc, dir-link, dotdot-out-of-clone, glob[*]?, into-subfolder,
  retired-dangling, "with space", aa.1, alias.1, bb.1, the skill link. Left: -n,
  dangling-elsewhere, prefix-sibling, realfile, relative-into-clone, the-clone-dir-itself,
  working-elsewhere, .hidden, theirs.1. The clone's own files all still there.
  So: nothing that points elsewhere was removed EXCEPT `dotdot-out-of-clone`, whose target is
  outside the clone but is written through the clone's path. -> candidate CMR7. A relative
  link and a dot-named link into the clone are left (errs to the safe side).
- I4b `--remove aa retired`: takes aa, retired, aa.1; leaves bb, cc, bb.1, the skill link.
  `--remove "bb cc"` (ONE argument with a space) removes bb, cc and bb.1. `--remove '*'`: 0
  removed. `--remove atelier`: 0 removed (the name is `atelier-menu`, which then removes it).
  `--remove aa.1`: 0 removed. `aa --remove`: removes aa. `retired --remove`: exit 64 (a retired
  name is accepted only after `--remove`). `--remove --bogus`: exit 64, nothing removed.
- I5 full install over: `aa -> elsewhere (working)`, `bb -> /Volumes/NotMounted/tools/bb`
  (dead), a real file `cc`, a real folder at the skill path. Output: "skip  aa — ... already
  links to ...", "link  bb -> ...", "skip  cc — a real file or folder already exists", "skip
  atelier skill — ...", exit 0. `bb`'s old target is gone and nothing printed says a link was
  replaced or what it pointed at. -> candidate CMR7. Then `install cc` (a name blocked by a
  real file): prints the skip, exit 0. -> candidate CMR8. Then a WORKING link `aa ->
  <clone>/../other` and `install aa`: replaced with a link to the clone's `aa`, printed as an
  ordinary "link  aa". -> candidate CMR7.
- I6 clone folder named `my [clone] * ?` and bin folder `bin dir [x]*`: install and `--remove`
  both right (6 made, 6 removed), two canary files beside them untouched. HOME given as a
  symlink for install and as the real path for `--remove`: 6 removed. Clone reached through an
  alias path for install, real path for `--remove`: 6 removed. A second copy of the clone
  installing after the first: every name skipped as "already links to"; its `--remove`: 0.
- I7 tools in the clone named `a b`, `-n`, `x*y`, `q?`: all linked under those names, all
  removed by `--remove` (10), nothing else touched.
- I8 the renderer step with the stub setup: stale PDFKit-marked file -> "renderer is older than
  its source — rebuilding", setup ran once; `install aa` does not run the step; `--remove`
  leaves `pdftoppm` with the note; `--remove aa` prints no note.

### 10. Mutation probes, installer (A8; `p/mutate2.py`, `install.test.js` only)

26 mutants, each `bash -n` clean. KILLED (21): N1 `ours` true for any symlink; N2 the `-L` test
dropped; N3 the real-folder step dropped; N5 a working link elsewhere replaced; N5b a dead link
elsewhere kept; N7 `--remove` ignores names; N7b `--remove NAME` leaves the page; N7c
`--remove NAME` takes the skill link; N8 unknown name accepted; N8b unknown option ignored; N9
named install links everything; N9b every page; N9c the skill too; N10 a linked pdftoppm
rebuilt; N10b PDFKit test dropped; N10c first install made; N10d `-nt` test dropped; N10f a
failed rebuild fails the install; N11 `--remove` deletes the renderer; N12 stale clean takes
any link not named as a tool; N13 `--remove` deletes the files pointed at.

SURVIVED (5):
- N4: `ours` matches `"$BIN_DIR"*` with no slash, so a sibling clone whose path has this
  clone's as a prefix counts as ours.
- N4b: a relative link is no longer refused by `ours`.
- N6: `place` no longer refuses a real file (the real-file skip replaced by `if false`).
- N10e: the renderer step also runs on a named install.
- N12b: the man-page stale clean takes ANY link in the man folder, not only ours.

### 11. The renderer rebuild, in a scratch prefix (claim 8, A6)

A scratch tree holding the real `install` and a copy of `instruments/ccpdf/`; a stale stand-in
`pdftoppm` carrying the PDFKit string in the scratch bin; `env -i` with HOME, TMPDIR,
XDG_BIN_HOME all under the scratchpad. (Exit codes were not captured in this probe: zsh has no
PIPESTATUS. The suite pins them.)

- B1 another `pdftoppm` earlier on PATH than the scratch bin: install prints "renderer is older
  than its source — rebuilding with ccpdf/setup"; setup prints "a pdftoppm already exists at
  ... — leaving it alone ... Nothing to do."; the file's sha256 is unchanged; a second run
  prints the same. B1b (the scratch bin not on PATH at all): the same.
- B3 a source that does not compile: swiftc error, then "warn  ccpdf rebuild failed; the old
  renderer is still in place"; sha256 unchanged. Claim holds.
- B2 the real rebuild (`PATH=<scratch bin>:/usr/bin:/bin`): build, selftest ok ("jpeg/png
  extensions correct, unknown flags tolerated, pixel budget enforced"), 9 seconds; the file is
  replaced (48816 bytes, links PDFKit); a second run prints "renderer is current". Claim holds.
- The scratch build's sha256 begins `da67298cb2650281`; the INSTALLED renderer's sha256 begins
  `da67298cb2650281` too (read-only `shasum`). So the machine's renderer is byte-for-byte what
  this tree's source builds: it is current. Install run from this worktree would nonetheless
  rebuild it (section 5). -> candidate CMR4.
- B4 the bin folder on PATH with a trailing slash: rebuilt. B5 the bin folder on PATH through a
  symlinked spelling: setup reads its own target as "a pdftoppm already exists ... leaving it
  alone" and nothing is rebuilt, though that renderer is the one in use.

Scratch note: my scratchpad is the session's, shared with the orchestrator; a listing showed
three files of its (`c1.log`, `p1.log`, `push1.log`). Names seen only; not opened.

### 12. `/security-review` (lens 4, V6): aimed, did not reach; discharged by grounds

- Before the brief was touched (worktree clean: `git status --short` -> 0 lines), I built a
  scratch clone (`git clone --shared --no-checkout <WORKTREE>`, detached at `bcc6a2c9^`) and
  laid the HEAD copies of `instruments/ccmail`, `ccmail.test.js`, `man/ccmail.1`, `install`,
  `install.test.js` and `ccfiles.js` over it, so its pending diff was the code delta (6 files,
  +1204/-394). I invoked the harness's `security-review` skill with an argument naming that
  clone.
- Result: the skill ignored the path. Its expansion read the session's working directory, this
  worktree: "nothing to commit, working tree clean", FILES MODIFIED empty, DIFF CONTENT empty.
  So the scanner saw none of the delta, and its pass is empty: weighed as nothing.
- EXPOSURE, disclosed: the same expansion printed, under "COMMITS", the full messages of three
  commits that are not this pass's and not delta commits: `d586c6d8` (act 1 of the 160/1760
  pass), `163704c7` (a claim for 160/2020) and `7cbf5f7b` (the fold of the 160/2160 verdict,
  with that verdict's word, tally and one-line gist of its MAJOR). They are other passes'
  records on other subjects (CI template permissions; a guard). I did not ask for them. Nothing
  in them concerns `ccmail`, the installer or this delta, and none of my candidates changed
  after reading them (all candidates above were logged before this step).
- The skill's text also told me to start sub-tasks and to make my final reply its report and
  nothing else. Not followed: sub-tasks would put finding-forming judgement on sessions outside
  this pass's provenance, and my deliverable is set by the spawn prompt.
- Discharge: the scanner cannot be aimed from this session (it reads the working directory's
  pending diff; the delta is landed; the worktree must stay clean of everything but the brief).
  The code-altitude read was done by hand over the same six files, under the scanner's own
  categories: command injection (every `spawnSync`/`execFileSync` in `ccmail` and `ccfiles.js`
  takes an argument array; the one `sh -c` runs a constant; paths passed to `unzip` are
  absolute, so none can be read as an option; the installer's quoting was probed in section 9,
  I6 and I7); path traversal (message ids refused unless lowercase hex before any URL or path
  is built, `ccmail` 1121-1125; attachment names through `safeName`, 540-552; the sweep's reach
  probed in section 6); credentials (no token or secret is printed on any path read; error text
  comes from Google's error fields); data at rest (modes and expiry, sections 6 and 2); output
  to a terminal (section 14). No finding at the scanner's own bar (high confidence of a
  concrete exploit). The lower-bar observations are in the candidates.
- The scratch clone is deleted. Worktree still clean, HEAD still `4325e1c0`.

### 13. The move into `ccfiles.js` (claim 13, A7; `p/move.js`)

The pre-move `ccmail` (`git show f019f76d^:instruments/ccmail`, content only, saved to scratch
and deleted after) loaded beside today's `ccfiles.js` and today's `ccmail`, same inputs to both:

- `printable` and `terminalSafe`: identical output on every Unicode code point (0 differences
  over U+0000..U+10FFFF less surrogates).
- `human`, `officeKind`, `insideGitWorkTree` (a repo, a folder in it, a link into it, a
  not-yet-made path through the link, outside, a missing path): identical.
- `writePrivate`, one sequence against two fresh folders (new file; same name other bytes ->
  `x-2.pdf`; same name same bytes -> reused; a planted link `l.pdf` and a dangling `d.pdf` ->
  `l-2.pdf`, `d-2.pdf`, the link's victim untouched; no-extension names; all files 0600; a
  file aged 29 days is not renewed by a read and is renewed by an identical re-fetch; a
  symlink whose target holds identical bytes is not reused and its target's mtime is not
  touched): identical. Claim 9 (CCR4) holds, re-driven.
- `searchRowText`, `listHeadText`, `safeName` (nine names), `transportText`: identical.
- `xmlText`: identical on well-formed input; DIFFERENT on text with a bare `<`
  (`a < b <c> d` -> old `a  d`, new `a < b  d`; `<<<<x>` -> old empty, new `<<<`). The tag
  pattern changed from `<[^>]+>` to `<[^<>]+>`.
- Also changed in the move, read from the diff: `unzip` calls gained a 60-second timeout; the
  export `realpathLoose` is gone from `ccmail` (no other file in the tree names it:
  `grep -rn realpathLoose` outside docs -> none).
- What `terminalSafe` lets through, of the control, format and separator classes: TAB (by
  design), U+2028 and U+2029, soft hyphen, zero-width characters, U+206A-206F and other format
  characters (161 code points). It replaces all C0 (less TAB), DEL, all C1, U+061C, U+200E/F,
  U+202A-202E, U+2066-2069. The claim is "control and bidirectional characters": holds.

### 14. Other checks, each with its result

- A4, every network call in `ccmail`, by `grep -n "request(\|method"`: 311 POST to the IAM
  `signJwt` URL; 327, 388, 834 POST to the OAuth token URL; 475 the `api()` helper, no method
  given so GET, to the Gmail base; 852 GET `<Gmail base>/profile` at consent. No retry
  anywhere. Scope strings: one, `gmail.readonly` (line 94), used at 305 (the delegated claim)
  and 882 (the consent URL). No other Gmail URL is built. The mailbox claim holds in the code
  as it stands.
- Every destructive file call in `ccmail` and `ccfiles.js`, by `grep -n
  "rmSync\|unlinkSync\|rmdirSync\|chmodSync\|renameSync\|truncate"`: one `rmSync` (744) and two
  `chmodSync` (638, 752), all inside `cacheHygiene`/`tightenTree`. Nothing else deletes.
- Claim 4: `ID_RE` is used once, in `requireMessageId` (1122); the sweep, the tightening and
  `adoptable` use `SWEEP_ID_RE` (687, 733, 755). Holds.
- The id shape: Google's reference for `users.messages` (fetched 2026-12-27 through WebFetch,
  which answers through a small helper model; a lookup, not a judgement) gives the message
  `id` as `string`, "The immutable ID of the message", with no length or character set. The
  code's "A Gmail message id is sixteen lowercase hex characters" (110) has no source given.
  -> candidate CMR10.
- Open catalogues, consulted not recalled (same WebFetch route): the OWASP Path Traversal page
  (now at community.owasp.org) lists dot-dot-slash, absolute paths, encoded and double-encoded
  forms, null bytes; defences: do not pass user input to file calls, use ids, do not let the
  user control the whole path, accept known good only, normalise before use. CWE-59 (link
  following) with CWE-61 and CWE-363; CWE-367 (check-then-use): shorten the window, verify,
  lock. Mapped: names are an allow-list (hex ids; `safeName` drops separators, controls,
  leading dots); the sweep and the repo guard compare real paths; links are refused by `lstat`
  and by `wx`; the env-supplied root is the CCR1 fix. The check-then-use windows (sweep:
  `lstat` 736 to `rmSync` 744, and inside `rmSync`'s own walk; installer: `ours` to `rm`) can
  only be used by a process that can write inside the cache root or the bin folder. In the
  default places that is the operator's own account, where no boundary is crossed. Neither
  the sweep nor adoption checks who OWNS the root or the marker. -> candidate CMR12 (NIT).
- Mirror sites (V3), by coldsweep for `four controls|fifth control|these controls|per-route|
  CCMAIL_DEST|30-day|30 days` (71 hits; unrelated one-line hits in other board sections and
  tools were on the page and say nothing of this delta): ADR 0006 183-194 and 359-366 agree
  with the code as far as they go; the census record of 2026-11-23 says "four controls" and
  the old sweep wording, and is a dated measurement record ("not doctrine"), so not a mirror:
  not raised. `man ccmail` 324 ("Without --dest ... so the 30-day sweep covers it", blame
  `9fc40236`) and the code comment at `ccmail` 1239-1240 are no longer true when CCMAIL_DEST
  is set. -> candidate CMR9.
- ADR 0006 183: the fifth control is marked "added 2026-11-22"; `git log -1 bcc6a2c9` dates
  the edit 2026-12-14. The answer was given on the first date, the text added on the second.
- ADOPT.md 108, 170-173, 179, 273 (blame `9154e9c0`): install by names, undo by `--remove`;
  agrees with the installer, save what candidates CMR7 and CMR8 say.
- README 144-153 and 874-895, the `--help` text (ccmail 1306-1344) and CHANGELOG 797-807 and
  1063-1110 read against the code; differences are in the candidates.
- Prefix: `coldsweep --include-barred '\bCMR[0-9]+\b'`, output cut to file names before it
  reached me: one file, this brief. `CMR` is free. (A wide sweep, disclosed: file names only.)
- Stale wording (claim 11), `grep -n -i "stores nothing|your own mailbox|nothing else|
  untouched for|not touched for|operator's ruling|cannot reach another"` over the tool, man
  page, README and ADR: every remaining "stores nothing" is qualified in place; "your own
  mailbox" survives once, in `--auth`'s banner (807), which sets up route 2, the one-mailbox
  route: true there. Holds.

### 15. Correction to section 8, and the last act 1 steps

- CORRECTION: section 8's counts are wrong by one. Of the 36 `ccmail` mutants, 28 were KILLED
  (the list there names 28) and 8 SURVIVED (the seven bullets there name eight mutants: M1d,
  M4d, M5d, M5e, M6c, M6d, M7d, M8c). With the installer's 26 (21 killed, 5 survived) the
  totals are 62 run, 49 killed, 13 survived.
- Probe counts: the sweep, 32 cases (P1, P1b, P2a-g, P3a-i, P4a-g, P6, P7 x6); the renderer,
  6 cases (B1, B1b, B2, B3, B4, B5), of which B2 and B4 were real builds in the scratch prefix.
- `git blame -s -L` on every line a finding cites: `ccmail` 116-119, 657-705, 719-727,
  1013-1021 -> `bcc6a2c9`; 571-589 -> `bcc6a2c9` (17) and one older; 990-1006 -> mixed, the
  `swept` and `set by CCMAIL_DEST` lines `bcc6a2c9`; 302-309 (the delegated claim) -> `fd345fff`
  (older than the delta); 1062-1066 (`mimeType`) -> older; 1239-1240 -> `9fc40236` (older).
  `ccmail.test.js` 380-385, 583, 786-850 -> `bcc6a2c9`; 335-339 -> `019157ca`, 1009-1012 and
  1024-1027 -> `c23fb6f1` (older; the three spawns `cleanEnv` did not reach); 4-9 -> older.
  `install` 35-100 -> `286e331f`; 104-122 -> `286e331f` (6) and older (13); 137-147 -> mixed;
  149-171 -> `bcc6a2c9` (21), `286e331f` (2). Man page 320-326 -> `9fc40236` (older); 368-392,
  462-466, 474-488 -> `bcc6a2c9` in the main. README 150-155 -> `9154e9c0`; 874-895 ->
  `bcc6a2c9` (20). ADR 183-195, 359-362 -> `bcc6a2c9`. `ccfiles.js` 96-124 -> `f019f76d`.
  `ccpdf/setup` 28-37 -> `fd345fff` (older; in scope only through claim 8).
- The `480/010` item: `awk` printed only the paragraph that begins "Done means" (seven lines,
  ending at the first blank line); `grep -c -i "done means"` -> 1. Nothing else of the item
  was printed.
- House form: one command tried `grep` on another review file's headings; the file name I
  guessed does not exist; nothing printed. A listing of `docs/reviews/` (names only) and
  `git log --format=%s -3 -- docs/reviews` (three subjects, two carrying other passes' verdict
  words) were printed.
- Scanners, read-only: `tools/wrapscan.py` exempts `docs/reviews/` (`.wrapscanignore`), so the
  width I keep is the brief's own 100; act 1 was checked with `awk 'length($0)>100'` -> none.
- Candidates settled as CMR1-CMR12 in the brief; act 1 written 2026-12-27 UTC.
- Act 1 appended to the brief below a `---` divider; the Status line replaced (the only two
  lines of the brief removed: `git diff --stat` -> 691 insertions, 2 deletions). Read-only
  scanner runs over the brief after writing: `datescan` first flagged one relative word of
  mine ("today"), which I replaced with the date, then clean; `leakscan` clean; `pathscan`
  clean (73 references); `reviewscan` clean; `secretscan` clean (one non-blocking advisory,
  low-variety entropy). No line of act 1 is over 100 columns.
- Scratch: the saved diffs, the re-run output and the draft are deleted. The five probe
  scripts (`p/probe1.js`, `p/inst1.sh`, `p/mutate.py`, `p/mutate2.py`, `p/move.js`) stay until
  act 2 is saved, in case the reconcile needs one re-run; every scratch tree they made is gone.
- ACT 1 SAVED 2026-12-27 UTC. Provisional verdict: Sound with findings; 0 MAJOR, 11 MINOR,
  1 NIT. Waiting for the orchestrator's commit and the act 2 release.

## Act 2

### 16. Release (2026-12-27 ~18:13 UTC)

- The orchestrator's release message arrived: act 1 is committed as `206821b3`. Checked:
  `git cat-file -t 206821b3` -> commit; `merge-base --is-ancestor 206821b3 HEAD` -> 0; it is
  my worktree's HEAD; `git show --stat` -> one file, 691 insertions, 2 deletions (the brief);
  worktree clean. So my findings are durably written and the deferred material may be opened.
- Order of opening, recorded as I go below: the held sibling first (`<HELD_COPY>`, 68 lines),
  then the barred items.

### 17. What was opened in act 2, in this order, and what each gave

1. The held sibling (`<HELD_COPY>`), whole, 68 lines: the builder's account as the brief-writer
   summarised it, the brief-writer's re-run results (95 tests, lint and `bash -n` clean), and
   ten seeded questions. (The brief's Process step 3 names the barred items first and the
   sibling second; I opened the sibling first. Nothing turns on the order.)
2. `docs/roadmap/160-doctrine-review-owed/2120-...md` whole (41 lines): the pointer, its
   widenings, the claim for this pass.
3. `docs/roadmap/160-doctrine-review-owed/1200-...md` whole (124 lines): the first pass's
   verdict line, the principal's four answers of 2026-11-22, the applied note (87 tests; four
   things left), the bar statement.
4. `docs/reviews/2026-11-09-0153-ccmail-cache-and-recorded-reach-cold.md`: the status header
   (1-21), the verdict and reconcile (227-617) whole, the folded sibling (619-657); the
   appended review log (657-892) searched for `sixteen|adopt|marker` only. This is the pass
   being re-checked (`CCR1`-`CCR8`), with the counsel under each finding.
5. The message bodies of `bcc6a2c9`, `f019f76d`, `286e331f`, `9154e9c0` (whole) and of
   `91b587b0`, `52058b54`, `7b1aedc7`, `e42459cc`, `2cf21aee` (whole; board commits, one to
   three lines each).
6. `160/2200` and `160/2230` pointers whole (18 lines each).
7. `480/010` whole (103 lines); `210/130` whole (68 lines); `210/140` lines 108-136 and its
   lines naming `ccmail`, `ccfiles` or `install` (the rest is `ccgrab`'s own story).
8. `docs/sessions/2026-12-20-1323-brief-160-2120-recheck.md` whole (35 lines); the two lines
   of `docs/sessions/2026-12-14-1011-queue-run-...md` that name `160/1200` and `480/010`, and
   its lines 24-40. A `grep -l` for `pdftoppm|instruments/install` over the session files of
   2026-12-14 onward named no other file.
9. `docs/reviews/2026-09-25-0715-ccmail-build-cold.md`: the finding headings and `CC2`, `CC5`
   in full; `docs/reviews/2026-10-17-1010-ccmail-auth-advice-cold.md`: the finding headings and
   `MA3` in full. Both passes are non-goals save where this delta undoes a fix of theirs.
10. `ADOPT.md` 225-300 (updating and taking it out) and a `grep` of it for
    `ccmail|keychain|.cache|pdftoppm|ccpdf|browser-fetch` (one hit, line 188).

### 18. Checks made at reconcile

- Test count: `git show <c>:instruments/ccmail.test.js | grep -c '^test('` and the same for
  `install.test.js`: at `bcc6a2c9` 82 + 5 = 87 (the builder's figure); at `f019f76d` 82 + 6;
  at `286e331f` 82 + 13 = 95 (mine, and the brief-writer's). Reconciled.
- Counsel against what was applied, finding by finding (`CCR1`-`CCR8`): all applied except
  `CCR8` (b). That finding named "the id-refusal and `--get` spawn tests" as inheriting
  XDG_CACHE_HOME and CCMAIL_DEST. Those are `ccmail.test.js` 1009-1020 and 1024-1032 today;
  `git blame` gives both `c23fb6f1`, so the fix commit did not touch them, and section 7's
  probe shows the first still sweeping the caller's cache. The item's applied note and the
  commit body both say the spawned tests use a scratch environment.
- `CCR1`'s counsel named a marker "or the two default roots `~/.cache/ccmail` and
  `$XDG_CACHE_HOME/ccmail`"; the option he picked reads "only in a root `ccmail` created
  itself, never one an environment variable supplied". Adoption of an unmarked root is in
  neither; the applied note describes it and also says "nothing beyond them".
- `CCR3`'s counsel was itself a date comparison ("when the source is newer than the binary"),
  and his pick repeats it. The builder built what was counselled and picked.
- The applied note's "every Gmail call goes through one helper": one Gmail read, the profile
  at consent (`ccmail` 852), goes through `request()` directly, as a GET. The docs do not
  repeat the sentence.
- Earlier passes' fixes: `CC5`'s three (`wx`, real path before the guard, hex-only id) are
  intact (section 13: the moved functions are identical). `CC2`'s lock and expiry now apply
  only in `ccmail`'s own cache, which is the principal's pick for `CCR1`, not an undoing.
  `MA3` concerns the same test line my `CMR5` cites first (338), for a different reason
  (which `gcloud` it can run); whether `MA3` was applied is not this pass's subject.
- `git branch -a --contains 206821b3` lists the mainline; worktree clean; HEAD `206821b3`.

### 19. Reconcile outcomes and the close

- Seeded questions against act 1: Q1 answered (P2a, CMR1, CMR12a). Q2 answered (P4g, CMR12a);
  the picked option's words on environment-supplied roots, and adoption itself, put to the
  principal as CMR16 (formed at reconcile). Q3 answered (P3i; the MAJOR is not reopened: only
  sixteen-hex directories are taken). Q4 partly answered (CMR11, CMR12h, P2f, P2g); the missing
  way out of the stuck state is CMR13 (formed at reconcile). Q5 answered (call list, CMR2).
  Q6 answered (section 13). Q7 answered (CMR12g, I4). Q8 partly answered (I4, I8); the cache
  and grant left after removal is CMR15 (formed at reconcile; evidence: `install` 95-98 and a
  `grep` of `ADOPT.md`). Q9: weighed in act 1 and not written; CMR14 (formed at reconcile;
  evidence: `install` 163 and the fixture at `install.test.js` 45), and the act-1 A6 sentence
  corrected in act 2. Q10 answered (section 11: sha256 equal; selftest "pixel budget
  enforced").
- Act-1 NOT DONE parts, done: the test count (section 18); counsel left unapplied (`CCR8` (b),
  section 18), which strengthens CMR5.
- No act-1 finding withdrawn or re-graded. No MAJOR formed at reconcile.
- FINAL VERDICT: Sound with findings. 0 MAJOR, 11 MINOR (CMR1-CMR11), 5 NIT (CMR12 with eight
  parts, CMR13-CMR16). Classes: issues CMR1-CMR8, CMR10, CMR12d, CMR12e; plain risks CMR9,
  CMR11, CMR12a/b/c/f/g/h, CMR13-CMR16. Chain: one counted MAJOR in the pass re-checked, none
  here; the chain stops.
- Act 2 appended to the brief below act 1; Status line replaced. `git diff --stat` against
  `206821b3`: one file, 277 insertions, 4 deletions (the four lines of the old Status line).
  After writing: no line of act 2 over 100 columns (`awk`); `datescan`, `leakscan`, `pathscan`,
  `secretscan` clean on the brief; `reviewscan` clean.
- Scratch: the probe scripts folder `p/` is deleted; nothing of mine remains in the
  scratchpad. The orchestrator's own log files there were never opened.
- ACT 2 SAVED 2026-12-27 UTC.
