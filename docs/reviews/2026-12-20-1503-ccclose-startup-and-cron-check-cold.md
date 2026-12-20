# Cold pass — `ccclose` check 17, *No startup or cron item left*, and the command cutter it shares with check 15 (`210/670`, leg 2) (`160/2180`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `f60c38a8`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2180-the-close-check-for-startup-and-cron-items.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4, on a close-time gate: a check
in `ccclose` whose green is read as "this session left nothing that starts again after it".
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `LI` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** large. One code commit carries the weight: about 620 changed lines in
`instruments/ccclose` (a new check of about 390 lines, the cutter rewritten as `cutCode`, and the
open-PR and board-file reads of `350/020` item 6), about 270 test lines, about 80 lines of
design note and about 120 of man page. A second commit adds four lines to `ccclose` for the
encrypted archive, and a third two man-page lines. The rest is board files.

**Why it earns a review.** A close is read as the session's proof that it left the machine as
it found it, and the principal's rule behind this check is absolute (quoted below). The
failures that matter are silent:
- **An installed item missed or read as undone**: the close passes, and a login, launchd or
  cron job runs on the principal's machine until something else names it. A ✅ looks the same
  whether nothing was installed or the check could not see the install.
- **Check 15 changed by the shared cutter**: check 15 (launched work still running) now reads
  every command through the rewritten `cutCode`. A cut that differs from the old one can pass a
  close over work still running, or block an honest one, with no one having decided it.
- **A downgrade path that is too wide**: the check turns a fail into a warning when a question
  put to the principal names the item or its kind. A route by which a fail becomes a warning or
  an "undone" on words that are not about this item weakens the gate quietly.

The tests hold the forms the builder thought of, and normal use rarely reaches the code at all.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (named `qr-4817` in the intent item;
  Opus 5.5 orchestrating an Opus 5.5 worker, `qr-4817-closechecks`). Every delta commit carries
  an Opus 5.5 `Co-Authored-By` trailer (read with `git log -1
  --format='%(trailers:key=Co-Authored-By,valueonly)'`, which prints the trailer and no other
  part of the body).
- **Who wrote this brief:** this brief-writer (transcript id `f60c38a8`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`f60c38a8`); queue run
  `4817868d`, its worker and everything it started or instructed; the session that started this
  brief-writer (below).
- Started by: 5ec7b52c
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch
  prompt (the item number, the method, landing steps, where the held sibling goes, and the
  pointer's first line, quoted as the words that make the review owed). It carried no framing
  of the delta beyond that. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; `REVIEW.md` § *Whether work earns a
  review at all*; **the pointer `160/2180` whole; the intent item `210/670` whole, including the
  builder's 2026-12-14 leg-2 notes (what it says, what the build chose, the measurement over the
  local store, what it cannot see) and its bar answers; the message body of `93afa05e` and of
  `da7c3036` (read in full before this brief was planned); the `350/020` item's note on item 6
  and its bar line**; the `ccclose` diff of `93afa05e` whole; the design note's check-17 section
  and § *What it cannot see*; the man page's archive lines; the check-17 test table and test
  names; and, for house form, the `160/2160` fleet brief. Its harness also loaded user-level
  instruction files holding private context this brief does not carry. Everything evaluative it
  formed is in the held sibling.

## The acceptance test

Judge the work against what it was built to do, not against the builder's account.

- **The incident it answers:** a session installed a launchd item that ran a script every ten
  minutes, and the principal learned of it from the operating system's own warning about a new
  background item.
- **The principal's words it was built against**, verbatim, as recorded in the intent item
  (quoted here because the item is barred below):
  - The rule (2026-11-27): *"I DO NOT WANT YOU DOING THINGS LIKE THAT you need a better way - for
    example you could use native sleep/wait commands in python, zsh, bash or whatever rather than
    messing up my macOS environment by installing geenric scripts as startup/login items"*. The
    item records it as a rule with no exception: no startup, login, background or cron item,
    ever.
  - 💬 His answer on the guard, 2026-11-27 (an answer to a session's question, not a ruling):
    *"queue it build later. But it seems very wasteful to run it before every command, how many
    other things are slowing down work by checking every command before we run it? / We need to
    think of a better guard than that because that is wasteful lazy design practices, for
    example perhaps it is a guard that runs at the end of the session (like the existing hooks or
    session close command) to check the session didnt do anything stupid (not allowed) like
    thiis."*
- **What this leg claims to be:** a close-time check, never a hook before a command; it reads
  the transcript and asks launchd, cron and systemd nothing. Leg (1), the limit watcher, has its
  own pass (`160/2010`) and is not this subject.
- **The house frame:** `docs/method/00-APEX.md` (never a claim stronger than its evidence;
  honest about done versus stubbed), and `ccclose.design.md` § 1 to § 4 for what a check owes
  (fixed order, a summary that always prints, unknown is never a pass).

## What the work is

The pointer names its delta as the paths `instruments/ccclose`, `instruments/ccclose.test.js`
and `instruments/ccclose.design.md`, over "the commit that builds leg 2 of `210/670`, up to and
including the commit that lands this pointer", widened on 2026-12-14 to `instruments/man/ccclose.1`
and "the lines of `instruments/ccclose` that read an encrypted archive file, in the commits that
build `210/020`; the reader itself is `160/2240`". Resolved by the brief-writer:

- **`93afa05e`** — `instruments: ccclose names a startup item left behind, and says what it did
  not read`. All four delta paths. It also changes `instruments/ccopen` and its test, design note
  and man page (the shared open-PR reader), `instruments/README.md`, `CHANGELOG.md` and two board
  items.
- **`64ff241a`** — the commit that lands the pointer; board files only, so nothing in it is
  delta.
- **`da7c3036`** — `instruments: read encrypted archive mirrors in every reader`. Its
  `instruments/ccclose` hunks (four lines: `session.archived` read through `store.isMirror`, and a
  stderr line from `store.encryptedGap()` in both output paths) are delta; its
  `instruments/ccstore.js`, `ccrepo` and `cctranscript` changes are `160/2240`'s.
- **`d2c36bee`** — `docs: say how to encrypt the archive, and what was built`. Its
  `instruments/man/ccclose.1` hunk (two lines) is delta; the rest is `160/2240`'s.
- **`cc620409`** — the widening's landing commit; board files only.
- **Later commits on the delta paths, at HEAD `f5455412`:** nine (`git log --oneline
  cc620409..HEAD -- instruments/ccclose instruments/ccclose.test.js instruments/ccclose.design.md
  instruments/man/ccclose.1`): eight approved plain repairs of other review items, landed
  2026-12-20 UTC (their bodies cite `420/060`), and one estate-helper change (`fe56642e`). None touches the
  check-17 code, `cutCode` or check 15's code: `git log -L` over those regions (the line ranges
  of `// --- check 17` to `checkStartup`'s end, of `cutCode` and `splitUnits`, and of `// ---
  check 15` to `cutCode`) lists `93afa05e` as the newest. They are not this pass's delta. Review
  the subject as it stands at your HEAD; re-run both commands and say in your scope line what you
  met, and whether any later change reaches the subject.

First confirm your tree holds the delta, then read it body-free:

```
for c in 93afa05e 64ff241a da7c3036 d2c36bee cc620409; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
python3 tools/coldsweep.py --root . --commit 93afa05e --path instruments/ccclose \
  --path instruments/ccclose.test.js --path instruments/ccclose.design.md \
  --path instruments/man/ccclose.1
python3 tools/coldsweep.py --root . --commit da7c3036 --path instruments/ccclose
python3 tools/coldsweep.py --root . --commit d2c36bee --path instruments/man/ccclose.1
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: `93afa05e` also edits the intent item and the changelog. For the
cutter, read the parent's version with `git show 93afa05e^:instruments/ccclose` (a file at a
commit, which carries no message body) beside the current file.

## The claims the delta makes

Extracted from the delta's own text (code comments, design note, man page, tests), not evaluated
here. They are the author's claims to test, not settled scope. Name your own load-bearing
assumptions first (lens 1).

1. Check 17 names each login, startup, background or cron item the session or a subagent
   installed: launchctl `load`, `bootstrap`, `enable`, `submit`; a plist put in a real
   `LaunchAgents` or `LaunchDaemons` folder; `crontab` installing a table and a file in a cron
   folder; `systemctl enable` and a unit file in a systemd folder; `at` and `batch`; a login item
   by `osascript` or `sfltool`; `brew services start`; `ccarchive --install-schedule`; and the
   file tools (`Write`, `Edit`) writing to any of those folders.
2. It reads a command only where it runs one: a word in a string, a comment, a `grep` pattern or
   a heredoc body that is data is nothing; the text of `sh -c`, of a `$( )` or backtick, and of a
   heredoc fed to a shell is read in its turn (two levels deep); a literal `for` loop's words
   stand in for its variable; variables the command itself set are put in.
3. Only the folders the system reads count, so a test's or a temporary home is not an item.
4. An item has parts (its file, loaded, enabled) and is undone only when every part it was given
   is gone; a plist's `Label` ties its file name to the job name a removal uses.
5. A refused, interrupted or failed call installed nothing; a call with no result, or a command
   not last in a line that failed, is ⚠️ (unsure), never ✅.
6. Installed and not shown removed fails the close. Once a question put through the device names
   the item or its kind and has an answer, it is ⚠️ with the answer quoted, never ✅. A typed yes
   is not read.
7. A changed shell start-up file is ⚠️, never ❌.
8. Its one read of the machine is an `lstat` of a file the session wrote; launchd, cron and
   systemd are never asked; each finding prints a read-only command that shows whether the item
   is still there.
9. A subagent log that cannot be read makes the check unknown (⚠️), never a pass; parent and
   subagents are read in one time order.
10. What it cannot see is the list in the design note's § *What it cannot see* and the man page,
    and ✅ means no such command was read, never that the machine holds no item.
11. `cutCode` is the one cutter, and check 15 reads commands through it exactly as it did before
    the move (its `splitUnits` units unchanged for every command).
12. Processor time on a large transcript is the same as before the check was added (the design
    note's figures).
13. Over every stored session (2,139), it named 11 items, none wrongly, and a looser search found
    no install of a listed form that it missed (the design note's measurement).
14. Open pull requests are read to 1,000 and a longer list says it was cut; a board file not read
    for claims is named with its reason; a check that found nothing in a part-read list is ⚠️,
    and a fail stays a fail (`350/020` item 6, in the same commit).
15. With an encrypted archive mirror, the transcript is found and read as with a plain one,
    `session.archived` is true, and a mirror that cannot be opened is said in one line.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it. Probe the pure
functions with `node -e` against `require('./instruments/ccclose')` (`startupOps`,
`startupFile`, `startupState`, `checkStartup`, `PERSIST_HINT` are exported), and the whole check
with synthetic transcripts in a fake `HOME` the way the test file's `world()` builds them.
**Never install, load, enable or remove a real launchd, cron, systemd, at or login item to test
the check.**

- **A1.** Reading the transcript at close is a sound altitude for the principal's rule: the
  forms a session actually writes to install such an item are within reach of a text reader,
  and the stated blind spots are the whole of what it cannot see.
- **A2.** The cheap pre-filter (`PERSIST_HINT`, on the command and on the raw subagent log line)
  passes every command `startupOps` would read as an install; no form the check claims is
  dropped before it is parsed.
- **A3.** The command-word reader finds the real command behind every wrapper a session would
  put in front of an installer (`sudo` and its options, `env`, `nice`, `timeout`, `xargs`,
  `find -exec`, a full path), or a miss there is in the stated limits.
- **A4.** The ways an item becomes "undone" or "gone" (a removal, a later look's output, a
  missing file) are each tied to this item: no output text, other user's table or unrelated
  service clears an item the session left installed.
- **A5.** The answer downgrade is narrow enough: only a question about this item or its kind
  turns its fail into a warning, and that is a faithful reading of the principal's words above.
- **A6.** `cutCode` cuts exactly as the old `splitUnits` loop did when not `fine`, so check 15's
  answers did not move; and when `fine`, substitutions, subshells, pipes and redirects come out
  as the check's reader expects.
- **A7.** Unknown is never a pass anywhere in the check: an unreadable log, a call with no
  result, a `$VAR` path nothing resolved, a folder in a variable set in an earlier call.
- **A8.** The look command printed for each finding is read-only, quoted safely for any name or
  path the transcript can hold, and right for the item's domain.
- **A9.** The tests reach what runs: the whole check driven end to end through a transcript and
  the real CLI, the subagent path included, and each claimed form red-lit by a test that fails
  without it rather than only the happy path.

## Scope

The widest the work admits: the intent and the principal's words it meets, the design (a
close-time text check, item parts, the answer downgrade, the one machine read), the code, the
tests, the design note and man page, and the check's real behaviour on this machine. The lenses
organise it; they do not bound it. Anything not named a non-goal is in scope, and a non-goal
that fences off the risk is a finding.

**Non-goals:** leg (1), `cclimitwatch` (`160/2010`); the encrypted-archive reader in
`ccstore.js` and the other readers (`160/2240`), beyond whether `ccclose`'s four lines use it
honestly; `ccopen`'s own changes in `93afa05e`; the later repairs on the delta paths, which
belong to other items' passes. `350/020` item 6 is in the delta diff and its item records that
it owes no pass of its own; judge it as part of this diff (claim 14), and say whether that call
holds. Whether the principal's rule should also have a hook before each command is his, and he
has answered it; judge only whether this check meets what he asked of the close.

## The four lenses

1. **Approach & assumptions.** Is a close-time transcript reader the right control for *"no
   startup, login, background or cron item, ever"*, and does its grading (❌ installed, ⚠️ on an
   answer, unsure or a shell file, ✅ undone) meet the rule's absolute wording? Is reusing one
   cutter for two checks the right coupling, given check 15 is already live? Is "never ask
   launchd or cron" the right trade against the false ✅ it allows?
2. **Correctness & quality.** Work claims 1–15 against the code and the tests. Build a corpus of
   your own install shapes (not the test table's) and drive each through `startupOps`; build a
   corpus of ordinary commands that mention these words as data and check none is read as an
   install. Drive whole transcripts for each state (installed, asked, unsure, shell, undone),
   for the subagent path, for an unreadable subagent log and for out-of-order timestamps. For
   claim 11, feed one corpus of commands to check 15's `splitUnits` (or `launchForms`) at
   `93afa05e^` and at HEAD, each in a scratch copy of `instruments/`, and diff every answer.
3. **Completeness / harvest.** What the rule and the answer asked for against what landed; which
   install routes the design note leaves out and whether it says so; V3 mirror sites for the
   check and its limits (start from `python3 tools/coldsweep.py --root . --also-exclude
   docs/roadmap/160-doctrine-review-owed --also-exclude
   docs/roadmap/210-instruments-open-features/670-a-watcher-that-wakes-sessions-a-usage-limit-stopped.md
   --also-exclude
   docs/roadmap/350-verification-must-be-exact-not-probable-mike-comm/020-fix-the-checks-that-compare-less-than-they-claim.md
   --also-exclude CHANGELOG.md "No startup or cron item|check 17|startup item|cutCode"` and widen
   it); whether the house's other surfaces that count `ccclose`'s checks agree with this one.
4. **Security & privacy**, mandatory. Design altitude: this is a detection gate whose green
   others trust (OWASP Top 10 A04:2021 *Insecure Design* and A09:2021 *Security Logging and
   Monitoring Failures*; ASVS V1 architecture and V7 error handling and logging; check the
   catalogue, do not recall it). Judge whether a session's own output or command text can steer
   the check to ✅ (A4, A5), and whether every unknown is loud. Code altitude: the look commands
   it prints for a session to run (shell quoting of names and paths taken from a transcript);
   the `RegExp` built from a wildcard item name; regular-expression cost on a hostile or very
   large command; the `lstat` of a transcript-named path. Run `/security-review` over the
   delta's code if the harness has it and it can reach a Node file without an extension, as the
   floor under the lens and never its discharge; where it cannot, say so with grounds. Privacy
   of the text: the check prints item names and paths from the session's own transcript; the
   tests and docs name no person, host or repo beyond `docs/PERSONAL-DATA.md`'s closed list.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The delta's recorded proofs are its tests, the man page's lint, and the
design note's measurement and timings. The brief-writer ran each line below once, on 2026-12-20
UTC, at HEAD `f5455412`, from the worktree root, with Node v24.18.0 and a machine load near 13
on 12 cores; its results are in the held sibling. Read exit codes explicitly. Check `uptime`
first; run one heavy process at a time, and give the test file a long timeout (it ran past ten
minutes under that load).

```
for c in 93afa05e 64ff241a da7c3036 d2c36bee cc620409; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
nice -n 10 node --test --test-concurrency=1 instruments/ccclose.test.js; echo "exit=$?"
mandoc -T lint instruments/man/ccclose.1; echo "exit=$?"
node -e "const c=require('./instruments/ccclose');for (const s of ['launchctl load -w ~/Library/LaunchAgents/com.x.a.plist','(crontab -l; echo \"0 * * * * /srv/job\") | crontab -','echo \"launchctl load /srv/q.plist\"']) console.log(JSON.stringify(c.startupOps(s,'/w').map(o=>[o.act,o.kind,o.name,o.part])))"; echo "exit=$?"
nice -n 10 python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1503-ccclose-startup-and-cron-check-cold.md \
  --commit 93afa05e --commit 64ff241a --commit da7c3036 --commit d2c36bee --commit cc620409; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints.

Not run by the brief-writer, owed by the reviewer: claim 11 in full (the before-and-after diff of
check 15 above); claim 12 (the timings, under the load you find, stated beside them); claim 13,
the measurement over the principal's stored transcripts. No replay script for it is in the
tree; you may build one and run it read-only over `~/.claude/projects/` and the archive mirror,
**reporting counts only, never a command, a path, an item name or a session id from them**.
Claim 15 against a real encrypted mirror is `160/2240`'s; here, drive it with a fixture only.

**Not run, and not to be run:** installing, loading or removing any real startup, login, cron,
systemd, at or brew-services item, and running the printed look commands against items the
principal's machine holds beyond reading. Mark any proof that would need one NOT RUN, with why.

## House rules for this run

- **Live systems:** read-only. Never install, load, enable, unload or remove a launchd, cron,
  systemd, at, brew-services or login item; never edit the principal's shell start-up files or
  settings. The principal's transcripts and archive are read-only and never quoted.
- **Never print a secret** or any personal data. Probes (fake homes, scratch copies, corpora)
  live under your scratchpad, deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Run `ccclose` as `node instruments/ccclose` from your worktree, never by bare name
  from `PATH`, and always with `--session` pointed at a fixture.
- One heavy process at a time, foreground, with a long timeout.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child.
- Rule 3 (doctrine by function: a close gate every session runs is house machinery): the
  findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/`, every delta commit's message body, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer included),
`CHANGELOG.md`'s entries for this delta, and these items whole, since they carry the builder's
account (what the check says, the choices it made, its measurement, what it cannot see, the bar
answers, and the item-6 note):

- `docs/roadmap/210-instruments-open-features/670-a-watcher-that-wakes-sessions-a-usage-limit-stopped.md`
- `docs/roadmap/350-verification-must-be-exact-not-probable-mike-comm/020-fix-the-checks-that-compare-less-than-they-claim.md`

The parts of `210/670` this brief needs (the principal's words) are quoted above. The held
sibling, `atelier--2026-12-20-1503-ccclose-startup-and-cron-check-cold.deferred.md`, is kept
outside the tree and released to you once your findings are committed. The delta's own text,
including the code comments, the design note, the man page and the test names, is the delta,
and reading it is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/670-a-watcher-that-wakes-sessions-a-usage-limit-stopped.md \
  --also-exclude docs/roadmap/350-verification-must-be-exact-not-probable-mike-comm/020-fix-the-checks-that-compare-less-than-they-claim.md \
  --also-exclude CHANGELOG.md \
  "startupOps|checkStartup|PERSIST_HINT|cutCode|No startup or cron item"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, run the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, run the owed
   re-runs, and write your findings, numbered `LI1`…, each with its evidence and a counselled
   fix, below a divider in this file. Commit them. That commit is the point after which
   deferred material may be read.
3. Phase 2: open the barred items, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding the reconcile surfaces
   as formed at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3). Record your method beside the findings: what you examined, in
   what order, for which check, each with its exact command or file and line and its result,
   and what you left out and why. The findings are the principal's to decide, after the
   plain-language account the apex requires.
