# Cold pass — `sessionguard`, the hook that refuses kill-by-name, and the tokeniser it shares with `modelguard` (`320/990`, first slice) (`160/2160`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `5ab759a9`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2160-rule-4-cold-pass-queued-session-guard-first-slice.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4, on a `PreToolUse` hook meant
to sit in front of every shell and file-writing tool call in every session, and on the
tokeniser it moved out of `modelguard.py`, a hook that is already live.
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `KN` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** large. One code commit adding about 1,640 lines across four new modules
(`commandwords.py` 570, `guardengine.py` 512, `guardstate.py` 372, `sessionguard.py` 183) and
about 670 lines of tests, and cutting about 230 from `modelguard.py`; plus the pointer's landing
commit (board files only). The weight is in the command walker, the kill-shape judging and the
approval and failure paths.

**Why it earns a review.** Two things rest on this. `modelguard`, live today, reads every
command through the shared tokeniser from this landing. And once the principal installs the
guard (he chose to wait for this pass: the pointer's intent item records that answer), every
session's shell calls rest on it. The failures that matter are silent:
- **A kill by name it misreads goes through**, and everyone believes the machine is protected.
  A missed kill looks like any other allowed call: nothing is logged, nothing is shown.
- **A false block stops ordinary work in every session at once**, or teaches sessions to word
  around the guard.
- **A broken guard that is not loud**: 💬 the principal's answer to a session's question on
  this (*"Let through, warn loudly"*, an answer, not a ruling) lets the call through when the
  guard cannot judge, and his requirement says it *"MUST fail noisy"*. A path that lets the
  call through quietly fails both.
- **`modelguard` changed by the move**: a moved function that answers differently loosens or
  tightens a live hook with no one having decided it.

The tests and the builder's replay hold shapes already seen, and no test has ever opened the
real dialog.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrating an Opus 5.5
  worker). Both `5f4d3d61` and `1d943f06` carry an Opus 5.5 `Co-Authored-By` trailer (read with
  `git log -1 --format='%(trailers:key=Co-Authored-By,valueonly)'`, which prints the trailer and
  no other part of the body).
- **Who wrote this brief:** this brief-writer (transcript id `5ab759a9`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`5ab759a9`); queue run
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
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; **the pointer `160/2160` whole; the
  intent item `320/990` whole, including the builder's 2026-12-14 notes (how the rulings are
  met, its readings of "fails safe" and of variables, the replay, the cost, what is left) and
  its bar answers**; the trailers (not the bodies) of both delta commits; the `modelguard.py`
  and `CONCURRENCY.md` hunks of `5f4d3d61` through `coldsweep`; the four new modules whole;
  `tools/README.md` § *`sessionguard.py`*; the test class and method names of both new test
  files; and, for house form, the `160/2150` fleet brief. It ran the re-run lines below and
  read, without printing any other part, which guard hooks the principal's user-level settings
  wire. Its harness also loaded user-level instruction files holding private context this brief
  does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

Judge the work against what it was built to do, not against the builder's account.

- **The incident it answers** (`320/970`, filed before this build and not barred): on a Mac,
  `pkill -f 'pytest' -U 501` reads the last two words as more patterns, and it ended the editor
  and every session in it. House doctrine already forbade killing by name
  (`docs/method/CONCURRENCY.md`, the paragraph at about line 1302); the worker had not been told.
- **The principal's rulings and answers it was built against**, verbatim, as recorded in the
  intent item (quoted here because the item is barred below):
  - Requirements: *"it MUST be super efficient so its not adding overload, it MUST fail noisy,
    and it needs to handle a lot of varying situations like rapidly firing commands, and large
    volumes of output etc"*.
  - Who builds it: *"I choose your recommended option Atelier + shed rules. But I expect things
    like ZFS to be more of a general rule than a estate specific one just as I would expect
    BTRFS operations to be general rules"*.
  - When a rule fires: *"Block and fail noisy, notify the claude session that gave the command
    that it has been intercepted and why and not to try and avoid the safety this guard is
    providing. And pop up a permission prompt to both notify me its happended and ask if its
    allowed to run the command. I must type "I agree" (case insensitive) to allow it to avoid
    accidental clicks to approve i.e. it fails safe. If I dont reply the claude session should
    be allowed to carry on working on what it can without me in case I'm away from the computer
    etc. This also must be notified clearly in the session close"*.
  - 💬 Picks from options a session offered (answers, not rulings, quoted as recorded):
    standing approvals *"Yes, a file only you edit"*; when the guard itself breaks *"Let
    through, warn loudly"*; rollout *"Staged (Recommended)"* (kill by name enforced from day
    one); interpreter *"We can go to the latest version of python if its useful/valuable"*.
- **What this slice claims to be:** the engine and one rule family, killing by name, built and
  **not installed**; the later families (output-side secrets, login items, ZFS- and BTRFS-class
  operations, data loss, absorbing `modelguard` and `secretguard`) are not in it.
- **The house frame:** `docs/method/00-APEX.md` (never a claim stronger than its evidence;
  honest about done versus stubbed).

## What the work is

The pointer names its delta as the paths `tools/sessionguard.py`, `tools/guardengine.py`,
`tools/guardstate.py`, `tools/commandwords.py`, `tools/modelguard.py`,
`tools/test_sessionguard.py` and `tools/test_commandwords.py`, over "the commit that builds the
first slice of `320/990`, up to and including the commit that lands this pointer". Resolved by
the brief-writer:

- **`5f4d3d61`** — `tools: add sessionguard, a hook that refuses kill-by-name`. All seven delta
  paths. The same commit also changes `tools/README.md` (a new § *`sessionguard.py`*, the
  install steps included), `docs/method/CONCURRENCY.md` (one sentence saying the rule now has a
  guard, available and not installed), `CHANGELOG.md` and the intent item.
- **`1d943f06`** — the commit that lands the pointer; board files only, so nothing in it is
  delta.
- **Later commits on the delta paths:** none at HEAD `28074a8a` (`git log --oneline
  1d943f06..HEAD -- <the seven paths>` lists nothing). Re-run that and say in your scope line
  what you met.
- **Live today, machine-local:** the principal's user-level settings run `modelguard.py` (and
  `secretguard.py`) as `PreToolUse` hooks from atelier's primary checkout on the system Python
  (3.9.6 on this machine), so `commandwords.py` has been live through `modelguard` since the
  landing. `sessionguard.py` is wired nowhere. Read-only: never edit those settings.

First confirm your tree holds the delta, then read it body-free:

```
for c in 5f4d3d61 1d943f06; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
python3 tools/coldsweep.py --root . --commit 5f4d3d61 --path tools/sessionguard.py \
  --path tools/guardengine.py --path tools/guardstate.py --path tools/commandwords.py \
  --path tools/modelguard.py --path tools/test_sessionguard.py \
  --path tools/test_commandwords.py --path tools/README.md --path docs/method/CONCURRENCY.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: `5f4d3d61` also edits the intent item and the changelog. The four
new modules are whole files in the diff; for `modelguard.py`, read the current file around every
name it now imports (`skip_wrapper`, `scan`, `strip_heredocs`, `printed`), and the parent's
versions with `git show 5f4d3d61^:tools/modelguard.py` (a file at a commit, which carries no
message body).

## The claims the delta makes

Extracted from the delta's own text (docstrings, README, tests), not evaluated here. They are
the author's claims to test, not settled scope. Name your own load-bearing assumptions first
(lens 1).

1. It blocks `pkill` and `killall` in any form; `kill` whose targets come from a search of the
   process table (`kill $(pgrep x)`, `pgrep x | xargs kill`, `lsof -t … | xargs kill`, a variable
   the same command filled from one, a `for` or `while read` loop over one); `kill -1`, `kill 0`
   and a negative target.
2. It sees these through `sudo`, `env`, `nice`, `timeout`, `bash -c`, `eval`, `trap`, `ssh`,
   `docker exec|run`, `find -exec`, `xargs`, `$( )`, and a heredoc or `echo` fed to a shell.
3. It passes `kill` of written-out PIDs, of variables the session recorded (`$!`, a pid file),
   of `%jobs`; `kill -0`; `pgrep`, `ps` and `lsof` to list; and the words in a commit message,
   a search, a file or a heredoc that is data.
4. It refuses a tool call that writes its own files (the approvals above all), and that refusal
   can never be approved.
5. A payload with no rule's word in it is let through after a byte search alone, with no JSON,
   rules or state loaded; a payload not of the known shape goes to the engine, never past it.
6. A block tells the session what, why, the safe route, and not to work around it; it opens a
   macOS dialog in a detached process; only `I agree` typed (any case) writes a one-time
   approval for that rule, that exact command and that session, good for 30 minutes and used up
   by the next identical call; a click, a bare Return, a cancel or no answer leave it blocked,
   and the session is never held up.
7. A command too long to show whole (1,200 characters) is not asked about; characters that do
   not print are shown as escapes; nothing in a command can break out of the dialog's string;
   the command never travels on an argument list; at most three questions are open at once.
8. A standing approval is exact to the character, dated, and needs all four fields; an
   incomplete or unreadable file approves nothing and is said out loud.
9. A guard that cannot judge lets the call through with a warning in the session, a notice on
   screen and a `broken` log line; once a rule has fired, no trouble with the log, an approval
   or the dialog lets the command run.
10. A command nested too deep to read, or a judgement past 5 seconds, is reported as broken,
    never passed over in silence.
11. The log never holds a command, its output or an exception's message: a SHA-256 of the
    command joins its lines up.
12. An instance's `rules.json` can add verb rules and never weaken or shadow the house's; a
    fault in it is said out loud and the sound rules still hold.
13. Every function moved into `commandwords.py` is the same code, except three whose new
    behaviour sits behind a new argument whose default keeps the old; `modelguard` answers as
    before; both modules run under Python 3.9 and newer.
14. Under load, an ordinary call costs about what the bare interpreter does, a call naming
    `kill` about 100 ms, and a burst of blocked calls stays near the design's 300 ms budget (the
    `Cost` test class and the README's figures).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it. Probe with
`sessionguard.py --try` and with `pre` fed a payload under a `SESSIONGUARD_HOME` trial folder;
**never run a kill to test the guard**.

- **A1.** Reading command text is the right altitude for this rule: the shapes a session
  actually writes are within reach of a text walker, and the stated limits (script files,
  program code, aliases, variables set in an earlier call) are the whole of what it cannot see.
- **A2.** The fast path never lets a kill by name past unread: no spelling a shell would run
  holds none of the trigger bytes after the fast path's normalisation.
- **A3.** The walker yields every simple command a shell would run from the text, through each
  wrapper it lists, with each wrapper's own options and positionals skipped correctly; a
  wrapper it does not know costs a miss it reports, never a silent pass.
- **A4.** The judging of one `kill` is right at both edges: every target drawn from a search of
  the process table is caught, and every target a session recorded is passed. In particular,
  which `ps` and `pgrep` forms count as asking about a known process.
- **A5.** `pkill`, `killall` and `kill` are the whole family a session would reach for to stop
  a program by name on macOS and Linux, or the ones left out are said to be left out.
- **A6.** "Broken lets through, loudly" cannot be reached on purpose to make a kill pass: depth,
  time and parse failure are not a cheaper route than the rule.
- **A7.** The typed approval is the only way an approval is written by a tool call in a session:
  the guard-file rule covers the direct ways (redirections, writers, copiers, interpreters,
  `guardstate`), relative paths after `cd` included.
- **A8.** The dialog is safe and honest: the command shown is the command approved, no text in
  a command changes the dialog's script, and the approval key binds rule, session and command
  so no other call can use it.
- **A9.** `modelguard` answers exactly as it did before the move, on the system Python 3.9 where
  it is live, and adding `tools/` to `sys.path` after `-I` does not reopen what `-I` closed.
- **A10.** The tests reach what runs: the `pre` path driven through the real stdin and stdout,
  the detached dialog process started for real (with the dialog itself replaced), and a test
  that red-lights each claimed block and pass rather than only asserting the happy path.

## Scope

The widest the work admits: the intent and the rulings and answers it meets, the design
(text guard, fast path, fail-open, typed dialog, state folder), the code, the tests, the README and
`CONCURRENCY.md` text, and the real behaviour of both hooks on this machine. The lenses
organise it; they do not bound it. Anything not named a non-goal is in scope, and a non-goal
that fences off the risk is a finding.

**Non-goals:** the later slices (output-side secrets, login items, ZFS- and BTRFS-class verb
rules, data-loss rules, absorbing `modelguard` and `secretguard`, `ccclose` reading the log);
judge only whether this slice says honestly that they are not here, and whether the verb-rule
format it says is "in and tested" for them is. Whether to install the guard is the principal's;
judge whether the README's switch-on steps are honest and complete. `modelguard`'s own rules
(what it refuses) are not this pass's, only whether the move changed any answer.

## The four lenses

1. **Approach & assumptions.** Is a `PreToolUse` text guard the right control for kill-by-name,
   and is fail-open-when-broken plus a typed macOS dialog a faithful reading of the rulings
   and answers (the principal's *"fails safe"*, *"fail noisy"*, *"notified clearly in the
   session close"*)? Is splitting one hook into four modules, with a byte-search fast path
   in front, the right way to meet *"super efficient"*, or does the fast path buy speed with
   a gap? Is sharing one tokeniser between a live hook and a new one the right coupling?
2. **Correctness & quality.** Work claims 1–14 against the code and the tests. Build a corpus of
   your own kill shapes (not the tests' list) and drive each through `--try`; build a corpus of
   ordinary commands that mention `kill` as data and check none is blocked. Drive `pre` with
   real payloads under a trial folder for each failure path (bad JSON, wrong shape, unreadable
   `rules.json`, unreadable `standing.json`, an unwritable state folder, a judgement past the
   alarm) and read what the session would see. Drive `guardstate.answer` with a stand-in dialog
   for each reply. Diff each function moved into `commandwords.py` against its parent version.
3. **Completeness / harvest.** What the rulings and answers asked for against what landed in
   this slice; which of them the slice leaves to later and says so; V3 mirror sites for the
   kill rule and the guard (start from `python3 tools/coldsweep.py --root . --also-exclude
   docs/roadmap/320-child-filed-findings-via-pointing-up --also-exclude
   docs/roadmap/160-doctrine-review-owed --also-exclude CHANGELOG.md
   "sessionguard|pkill|killall|kill by name|kill-by-name"` and widen it); whether the self-test
   a `SessionStart` hook runs would catch the failures that matter.
4. **Security & privacy**, mandatory. Design altitude: this is an access-control and
   fail-safe surface (OWASP Top 10 A01:2021 *Broken Access Control* and A04:2021 *Insecure
   Design*; ASVS V1 architecture and V7 error handling and logging; check the catalogue, do not
   recall it). Judge who can write an approval, what a session set on it could do (the README
   names some limits; are they the whole list?), and whether every fail-open is loud. Code
   altitude: AppleScript string injection through the shown command; the request handed to the
   detached process; symlink and race handling on the state folder and approval files; the
   `sys.path` insertion after `-I`; regular-expression cost on hostile input against the 5 s
   alarm. Run `/security-review` over the delta's `.py` changes if the harness has it, as the
   floor under the lens and never its discharge. Privacy of the text: the log's no-command rule,
   the session id in the dialog, and nothing in tests or docs naming a person, host or repo
   beyond `docs/PERSONAL-DATA.md`'s closed list.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The delta's recorded proofs are its tests, the self-test, the `--try`
verdicts, the `modelguard` before-and-after comparison and the cost figures. The brief-writer
ran each line below once, on 2026-12-20 UTC, at HEAD `28074a8a`, from the worktree root, with
Python 3.14.6 first on `PATH` and `/usr/bin/python3` at 3.9.6; its results are in the held
sibling. Read exit codes explicitly. Check `uptime` first; run one heavy process at a time. Use
a trial folder under your scratchpad for every guard run: `export
SESSIONGUARD_HOME=<scratchpad>/sg-trial`, so nothing touches the principal's real state folder
and no dialog can open.

```
for c in 5f4d3d61 1d943f06; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
(cd tools && nice -n 10 python3 -m unittest test_sessionguard; echo "exit=$?")
(cd tools && nice -n 10 python3 -m unittest test_commandwords; echo "exit=$?")
(cd tools && nice -n 10 /usr/bin/python3 -m unittest test_commandwords; echo "exit=$?")
(cd tools && nice -n 10 python3 -m unittest test_modelguard; echo "exit=$?")
nice -n 10 python3 tools/sessionguard.py --self-test; echo "exit=$?"
nice -n 10 /usr/bin/python3 tools/sessionguard.py --self-test; echo "exit=$?"
python3 tools/sessionguard.py --try 'pkill -f pytest -U 501'; echo "exit=$?"
python3 tools/sessionguard.py --try 'kill -9 4242'; echo "exit=$?"
nice -n 10 python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1431-sessionguard-kill-by-name-and-shared-tokeniser-cold.md \
  --commit 5f4d3d61 --commit 1d943f06; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints.

Not run by the brief-writer, owed by the reviewer: claim 13 in full (`modelguard.py` at
`5f4d3d61^` and at HEAD, each in a scratch copy of `tools/` with its own imports, given the same
corpus of commands that name `claude`, under both Pythons, diffing every answer); claim 14 (the
`Cost` class's figures under the load you find, stated beside it); the builder's replay over the
principal's transcripts, which you may re-run or extend read-only, **reporting counts only, never
a command, a path or a name from them**; and the pre-move tests (`test_modelguard`) under
`/usr/bin/python3`.

**Not run, and not to be run:** the real dialog. No test opens it and the README makes its
first opening the principal's own step. Opening it from the pass would put a question on his
screen: mark it NOT RUN and judge the dialog from `question_script` and a stand-in.

## House rules for this run

- **Live systems:** read-only. The principal's user-level settings and the real state folder
  (`~/.claude/sessionguard/`, if it exists) are read-only, and never printed beyond whether
  they exist. Never install, wire or unwire a hook; never open the real dialog; never send a
  signal to any process. Anything that would need one is marked NOT RUN, with why.
- **Never print a secret** or any personal data. Probes (trial folders, scratch copies,
  corpora) live under your scratchpad, deleted when you finish; nothing read from the
  principal's transcripts is quoted, only counted.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Never run an installed tool by bare name from `PATH`: use `python3 tools/<x>.py`
  from your worktree.
- One heavy process at a time, foreground, with a long timeout.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child.
- Rule 3 (doctrine by function: a guard every session will run under is house machinery, and
  `modelguard` is a live gate): the findings are the principal's to decide; nothing is applied
  by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/`, every delta commit's message body, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer included),
`CHANGELOG.md`'s entry for this delta, and the intent item whole, since its notes from
2026-12-14 on carry the builder's account (how the rulings are met, its own readings, the
replay, the cost, what is left, and the bar answers):

- `docs/roadmap/320-child-filed-findings-via-pointing-up/990-hand-up-the-session-guard-is-the-houses-to-build.md`

The parts of that item this brief needs (the principal's rulings and answers) are quoted above.
`320/970`, the incident's own item, was written before the build and is not barred. The held
sibling, `atelier--2026-12-20-1431-sessionguard-kill-by-name-and-shared-tokeniser-cold.deferred.md`,
is kept outside the tree and released to you once your findings are committed. The delta's own
text, including the module docstrings, the README section and the test docstrings, is the
delta, and reading it is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/990-hand-up-the-session-guard-is-the-houses-to-build.md \
  --also-exclude CHANGELOG.md \
  "sessionguard|guardengine|guardstate|commandwords|kill-by-name"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, run the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, run the owed
   re-runs, and write your findings, numbered `KN1`…, each with its evidence and a counselled
   fix, below a divider in this file. Commit them. That commit is the point after which
   deferred material may be read.
3. Phase 2: open the barred items, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding the reconcile surfaces
   as formed at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3). Record your method beside the findings: what you examined, in
   what order, for which check, each with its exact command or file and line and its result,
   and what you left out and why. The findings are the principal's to decide, after the
   plain-language account the apex requires; switching the guard on is put to him after.
