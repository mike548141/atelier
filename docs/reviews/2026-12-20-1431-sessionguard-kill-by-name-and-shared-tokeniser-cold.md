# Cold pass — `sessionguard`, the hook that refuses kill-by-name, and the tokeniser it shares with `modelguard` (`320/990`, first slice) (`160/2160`)

**Status: VERDICT 2026-12-27 UTC — Not ready to use (1 MAJOR, 10 MINOR, 3 NOTE). Both acts are
below the divider: act 1 (phase-1 findings, committed as `d51937b5` before any barred or held
material was opened) and act 2 (the reconcile and the final verdict). The findings are the
principal's to decide (rule 3); nothing has been applied. Queued 2026-12-20 UTC; the review tier
was approved by the principal with the weekly drain of 2026-12-27 UTC.**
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
is kept outside the tree and released to you once your findings are committed. (Pass run: it
is now folded verbatim below the verdict, under *Deferred sibling, folded below the verdict*.)
The delta's own text, including the module docstrings, the README section and the test docstrings, is the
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

---

# Verdict, act 1 (phase 1, provisional): Not ready to use

**Written 2026-12-27 UTC by the cold reviewer, before any barred or held material was opened.**
One MAJOR, nine MINOR, three NOTE. Act 2 (the reconcile) follows once this is committed.

**In short.** The move of the tokeniser is sound: `modelguard`, the only part in use today,
answers exactly as it did. The guard itself reads well: in the principal's whole command
history I found no plain `pkill` or `killall` it would let by, and no commit message or search
it would refuse. It is not ready to switch on for one reason, KN1: a command the guard has
already decided to refuse can still run, because a time limit, a nesting limit or a stalled
file turns the refusal into "broken, let through". The fix is small and the choice in it is the
principal's.

## Provenance (rule 4, V7)

- **Reviewer:** a fresh session started for this pass alone. The model I find myself running
  as, by the harness's own statement: Fable 5.2, model id `claude-fable-5-2`.
- **Started by:** the per-pass orchestrator, headless Opus 5.5 session `1066c7fc`, itself
  started for this pass by drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. The
  orchestrator is off-tier and disclosed: it holds the context partition and commits the
  records. It formed no finding and wrote no severity; what it told me is quoted below so that
  can be checked.
- **Barred set:** the brief's, as written (`5ab759a9`, `5ec7b52c`, queue run `4817868d` and its
  worker). The orchestrator states neither `1066c7fc` nor `6c31d9bd` is on it.
- **Contact:** none from any author or brief-writer session. The only messages I received are
  the spawn prompt below and two automated notices that my own background probes had finished.
- **Review worktree:** `<WORKTREE>`, the worktree folder `atelier-160-2160-1614`, HEAD pinned at
  `b3758409`. I wrote to this file, to `<REVIEW_LOG>` and to `<SCRATCHPAD>` only.
- **Exposure, disclosed.** Before the brief, the harness loaded the repo's `CLAUDE.md`, the
  principal's user-level instruction file (private context, not carried here) and five recent
  commit subjects (board claims and two folds for other items; nothing on this delta). I read
  `320/970` whole, as the brief allows; its closing line was written by the delta's author and
  says what closed that item, with no account of this design. Listing the `320` folder showed me
  five item file names. `<SCRATCHPAD>` held one file I did not make (`commit1.log`); I did not
  open it. No session log, prior verdict, delta commit body, `160` item, changelog entry, the
  intent item or the held sibling was opened or searched for.
- **The spawn prompt, verbatim** (re-wrapped to this file's width; each absolute path replaced
  by a named placeholder, as REVIEW.md rule 4 asks of a public repo):

> You are the cold reviewer for one rule-4 review pass in the `atelier` repo (PUBLIC,
> `mike548141/atelier`).
>
> **Who you are.** Item `atelier:160/2160`. Your worktree is `<WORKTREE>` (call it
> `<WORKTREE>`). Use absolute paths and `git -C "<WORKTREE>"` everywhere; never `cd` (where
> the brief's re-run lines use `(cd tools && ...)` subshells, run them with `python3 -m
> unittest` from an absolute-path subshell or the equivalent `-C`-free form, and say which you
> used). Paths may hold spaces: double-quote every path in a shell command. The brief is
> `<WORKTREE>/docs/reviews/2026-12-20-1431-sessionguard-kill-by-name-and-shared-tokeniser-cold.md`.
> Read the brief in full first and follow it, with `<WORKTREE>/docs/method/REVIEW.md` for the
> verdict shape. The repo's `CLAUDE.md` is also in the worktree.
>
> **Start-up reading.** Skip the repo's session-log step (`docs/sessions/`), whatever the
> repo's read order says: the log is on the barred list (REVIEW.md rule 2), and the brief says
> so too. Honour every other bar in the brief's "Deferred reading" section until act 2 is
> released.
>
> **Provenance.** The review tier is Fable (the newest version), checked at selection. You
> were spawned by the per-pass orchestrator, headless Opus 5.5 session 1066c7fc, which was
> started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The
> orchestrator holds the context partition, commits the records, forms no finding and writes
> no severity. Neither it nor the drain session was started or instructed by any of the
> brief's barred sessions (the brief-writer `5ab759a9`, session `5ec7b52c`, queue run
> `4817868d` and its worker). The barred-set choice: the orchestrator took the brief's barred
> list as written and checked that neither 1066c7fc nor 6c31d9bd is on it. The principal
> approved this pass as part of the weekly review drain on Mon 2026-12-28 ~00:10 NZDT
> (2026-12-27 ~11:10 UTC), typing the review run command with no further words, his standing
> form for ordering the weekly drain; that is the approval of the review tier the brief waits
> on. In the verdict's provenance, put what the orchestrator told you: this spawn prompt, the
> barred-set choice, the act-2 release message and any resume message, verbatim (REVIEW.md
> rule 4), so a reader can check that the orchestrator formed no finding. Because the repo is
> public, quote them with each absolute path replaced by a named placeholder (`<WORKTREE>`,
> `<REVIEW_LOG>`, `<HELD_COPY>`, and `<SCRATCHPAD>` for your scratchpad), and say in the
> verdict that this was done.
>
> **The model you run as.** State in the verdict's provenance the model you find yourself
> running as. If it is not Fable, stop at once, review nothing, and tell the orchestrator so
> in your reply.
>
> **The partition.** The brief's held-back sibling was removed on purpose. Never look for it
> in git history, other checkouts, scratchpads or temp directories. It is released to you by
> message after act 1 is committed.
>
> **The review log.** A review earns trust only if its method can be checked, so keep a
> running log at `<REVIEW_LOG>` (`<REVIEW_LOG>`; outside the repo, so it survives a reboot).
> Create it fresh (no file is there now). Record each check and its result, with the exact
> command or file and line; each candidate finding with its evidence and the criterion that
> decides it; each point checked and not raised. Enough for a third party to re-run the method
> and reach the same verdict. No secrets or live captures in it. Keep the wording to checks
> and evidence.
>
> **Private while running, open once done.** Until act 2 is saved, no other session reads,
> edits or comments on the log or steers the review, except on the principal's order or to
> stop harm. At the fold the orchestrator appends it verbatim to the review under *Review log
> (reviewer, verbatim; private while the pass ran, opened at the fold)* and deletes the file.
> If you are ever revived, read your own log first.
>
> **What you may write.** The review log, scratch probes under your own scratchpad (deleted
> when you finish), and otherwise only the brief file: act 1 below a `---` divider, an updated
> Status line, at the file's own column width (≤ 100), absolute dates from `date -u`, NZ
> English.
>
> **Live systems.** Read-only reads as the review needs them. A verb of unsure effect counts
> as a write. No live write of any kind: a check that needs one is NOT RUN, with the reason.
> The brief's house rules bind: never edit the principal's user-level settings or the real
> state folder, never install or wire a hook, never open the real dialog (mark it NOT RUN as
> the brief says), never send a signal to any process, never run a kill to test the guard; use
> a `SESSIONGUARD_HOME` trial folder under your scratchpad for every guard run. Allowlist
> fields before printing, because provider and settings reads can carry credentials, and leave
> no captures in scratch. Reading the principal's transcripts for the replay: counts only,
> never a command, path or name from them.
>
> **Load.** Several review passes run at once on this machine. Run any test suite under `nice
> -n 10`, one suite at a time, single process (no parallel runners), and prefer the targeted
> tests a finding needs over the whole suite (the brief's re-run lines are still owed in
> full).
>
> **The whole review.** Every part the brief and REVIEW.md ask for is done in full, in both
> acts: each file read whole where the brief says to read it, each re-run line run, the owed
> re-runs (claim 13 in full, claim 14, the replay, `test_modelguard` under
> `/usr/bin/python3`) done. No part is skipped, sampled or cut short to finish sooner. A part
> that truly cannot be done is named NOT DONE, with the reason, beside the verdict, never left
> for a reader to infer.
>
> **What you must not do.** Commit or push (the orchestrator commits); open GUI apps; print a
> secret; write to a live system.
>
> **Public repo.** Refer to orchestrators by session id only; never a private repo's name or
> path, a home path, or an estate fact in the brief file (use the placeholders above).
>
> **How to finish act 1.** Write your phase-1 findings (`KN1`…, each with evidence and a
> counselled fix), method and provisional verdict into the brief below a `---` divider, update
> the Status line, then reply with: the verdict, the tally by severity, the brief's path, and
> the words "ACT 1 SAVED". Then wait: the orchestrator commits act 1 and sends you the held
> sibling's path by message. Act 2 (reconcile against the barred items and the released
> sibling, per the brief's Process step 3, with your final verdict) ends with your reply "ACT
> 2 SAVED". Do not fold the sibling's text into the brief yourself; the orchestrator folds it
> verbatim below your verdict.

The barred-set choice is the sentence in it that begins "The barred-set choice". The act-2
release message will be quoted in act 2. Nothing in the prompt asks a question about the
delta, points at where a risk lives or asks for a finding.

## Scope, and what I met

- **Delta:** `5f4d3d61` (all seven delta paths, and its README and `CONCURRENCY.md` hunks) and
  `1d943f06` (board files only). Both are ancestors of my HEAD `b3758409`.
- **Later commits on the delta paths:** none. `git log --oneline 1d943f06..HEAD -- <the seven
  paths>` lists nothing, and `cmp` shows `modelguard.py` and `commandwords.py` at HEAD equal to
  `5f4d3d61`'s.
- **Prefix:** `KN` is still free (`grep -rnE "\bKN[0-9]+" docs tools skills`, this brief aside:
  no hit).
- **Scope taken:** the widest the brief admits. The non-goals were honoured as the brief words
  them, and I judged whether the slice says honestly what is not in it (KN6, KN9).
- **Live reads:** the user-level settings (allowlisted fields only) and whether the real state
  folder exists. They match the brief: `modelguard` and `secretguard` wired on `/usr/bin/python3
  -I`, `sessionguard` wired nowhere, no state folder. Nothing live was written.

## My own load-bearing assumptions, named first (lens 1)

Before working the brief's A1 to A10 I named what the work has to be right about:

1. **The harness does what the guard counts on:** a deny stops the call, `systemMessage` reaches
   the person and `additionalContext` the session, and a hook that fails or times out lets the
   call through. Checked against the public hooks reference: all four hold.
2. **Every shell command a session runs passes this hook.** False for one route: commands a
   skill file runs as it loads do not fire `PreToolUse` (KN6).
3. **A refusal, once decided, stays a refusal.** False (KN1).
4. **The principal sees the question and can answer it informed.** The script is sound; the
   real dialog was not opened (NOT RUN), and two fields are shown unescaped (KN10).
5. **"Let through, loudly" is only ever reached by a guard that is broken**, not by a command
   written a certain way. False (KN1).
6. **An approval is spent once and can only come from the dialog.** False twice over (KN2, KN3).
7. **The move changed nothing the live hook depends on.** True of its answers; false of how it
   can fail (KN8).
8. **Kill by name can be told from one command's text often enough to be worth it.** True, and
   strongly: see the replay.

## Method

In this order; every command, file and line, and every result, is in the review log, which the
orchestrator appends verbatim at the fold.

1. Read the brief and `docs/method/REVIEW.md` whole. Skipped the session log.
2. Pinned HEAD, checked ancestry, later commits, load and both Pythons.
3. Read the delta body-free: `tools/coldsweep.py --commit 5f4d3d61 --path ...` for the
   `modelguard.py`, README and `CONCURRENCY.md` hunks; the four new modules and
   `test_sessionguard.py` whole from the tree; `test_commandwords.py` whole. No `git show` of a
   commit.
4. Ran every re-run line (table below), then the owed re-runs.
5. Lens 2 by probe, never by reading alone. Scratch scripts, each handing commands to the guard
   as text and running none of them: 213 kill commands of my own and 99 more; 76 commands on
   the guard's own files; 31 failure-path payloads through the real hook; 12 long or deeply
   nested commands; 7 stalled-file cases; 60,000 random strings; the dialog script compiled and
   its string literal round-tripped (no dialog shown); the whole approval loop through real
   processes with a stand-in for the dialog program.
6. Claim 13: an AST diff of every moved name, then 29,534 commands through the parent and the
   new `modelguard` under both Pythons, then 241 payloads end to end.
7. The replay: every Bash and Monitor command in the transcript store through the quick look
   and the judge, counts only.
8. Lens 3: `coldsweep` for mirror sites; who reads the log. Lens 4: the catalogue fetched and
   read (OWASP Top 10 2021 A01 and A04, ASVS 4.0.3 V1 and V7), then mapped.
9. `checklist.py` (exit 0) worked through: V1 to V7 below.

**Form used for the brief's `(cd tools && ...)` lines:** an absolute-path subshell,
`(cd "<WORKTREE>/tools" && nice -n 10 python3 -m unittest <module>; echo "exit=$?")`. Every
guard run had `SESSIONGUARD_HOME` under `<SCRATCHPAD>`.

### Re-run results

| Line | Result |
|---|---|
| `merge-base --is-ancestor`, both commits | exit 0, exit 0 |
| `python3 -m unittest test_sessionguard` (3.14.6) | 39 tests, OK, exit 0 (twice) |
| `python3 -m unittest test_commandwords` (3.14.6) | 7 tests, OK, exit 0 |
| `/usr/bin/python3 -m unittest test_commandwords` (3.9.6) | 7 tests, OK, exit 0 |
| `python3 -m unittest test_modelguard` (3.14.6) | 14 tests, OK, exit 0 |
| `sessionguard.py --self-test`, both Pythons | "self-test passed", exit 0, exit 0 |
| `--try 'pkill -f pytest -U 501'` | BLOCKED by `kill-by-name`, exit 1 |
| `--try 'kill -9 4242'` | allowed, exit 0 |
| `checklist.py ...` | exit 0 |
| owed: `/usr/bin/python3 -m unittest test_modelguard` | 14 tests, OK, exit 0 |
| owed: claim 13 in full | 0 differing answers (KN8 for what did change) |
| owed: claim 14 | figures below, with the load |
| owed: the replay | done, counts below |
| mine: `/usr/bin/python3 -m unittest test_sessionguard` | **FAILED (failures=1)**, exit 1 (KN2) |

### The replay, in counts

My own build (the builder's is in barred text). 7,298 transcript files, 484,612 Bash or Monitor
calls. No command, path or name left the script: counts, and for adjudication a skeleton of
each refused command in which every word outside a fixed list of shell words is a placeholder.

- **Quick look:** 97.8% of calls pass unread. 2.2% reach the engine, and 71% of those only
  because the letters `kill` sit inside `skill`. No call holding the word was passed unread.
- **Engine:** 9,465 unique commands; median 0.8 ms, slowest 0.28 s; none raised.
- **What it would have refused** (this pass's own transcript left out): 532 calls. Before the
  build (to 2026-12-12): `pkill` 432, `killall` 2, a kill fed from a search 27, a group kill 1.
  That is a refusal on 86 days, in 186 sessions, at most 39 in a day, median 3 on a day with
  any. 41 of the 462 sit in commands over 1,200 characters, where no question is put.
- **Were they real?** By an independent crude reading of mine, 410 of the 432 `pkill` calls
  have `pkill` at the top level of the command; the rest are `ssh host '...'` forms and one
  script written and run in the same command. I found no refusal of a data mention.
- **What it would have missed:** by the same reading, no allowed command has `pkill` or
  `killall` where a command starts. The shapes KN4 lists occur in the history in single digits.

## The claims

1. **Blocks `pkill`/`killall` in any form, searched kills, group kills.** Holds for every common
   form. "Any form" overclaims (KN4, KN5).
2. **Sees through the named wrappers.** Holds for those named, with gaps at their edges (KN4).
3. **Passes PID kills, listings, data mentions.** Holds: 73 of 75 and 27 of 28 of mine, and the
   history is clean. One refusal contradicts doctrine (KN7).
4. **Refuses writes to its own files; never approvable.** The second half holds. The first: 31
   of 60 writing commands pass (KN3).
5. **Quick look by bytes; unknown shapes go to the engine.** Holds as worded; what bytes cannot
   show is KN5.
6. **The block message, the dialog, a one-time approval.** Holds end to end through real
   processes, except "used up by the next identical call" (KN2).
7. **Length limit, escapes, no break-out, no argument list, three questions.** No break-out:
   holds on 19 hostile strings. The limit and the escapes: KN10.
8. **Standing approvals exact, dated, four fields, faults said.** Holds on every case driven.
9. **Broken is loud; a fired rule never lets the command run.** The first half holds. The
   second is false for a stall (KN1).
10. **Too deep or too slow is reported, never silent.** Reported, yes. That it then runs is KN1.
11. **The log never holds a command.** Holds: 44 trial log lines hold ids, shapes and fixed
    phrases only.
12. **`rules.json` adds, never weakens; faults said.** Holds on every case driven.
13. **Moved code the same; `modelguard` answers as before; Python 3.9.** Holds: 24 names
    identical, 3 behind defaulted arguments, 0 of 29,534 answers differ. What did change: KN8.
14. **Cost.** Single calls hold on 3.14. The burst figure is measured by no test (KN11).

Claim 14 as measured (median of 15, load 11): Python 3.14.6 bare interpreter 66 ms, ordinary
call 73 ms, a call naming `kill` 101 ms, a 57 KB heredoc 109 ms, a blocked call 106 ms. Python
3.9.6: 92, 94, 233, 268 and 273 ms. A burst of 24 at load 13 on 12 cores: slowest call a median
of 385 ms and at worst 446 ms on 3.14.6; 725 and 783 ms on 3.9.6.

## The brief's assumptions

- **A1.** The altitude is right: the history shows it. The stated limits are not the whole
  (KN6).
- **A2.** False as worded: six spellings a shell runs never reach the engine (KN5).
- **A3.** Mostly true. An unknown wrapper is a silent pass, not a reported miss (KN4).
- **A4.** Right at the common edges; wrong at several (KN4), and the `-P` exemption trusts any
  parent.
- **A5.** False: other programs kill by name and are not said to be left out (KN6).
- **A6.** False: a 74-character command reaches "broken, let through" (KN1).
- **A7.** False: 31 writes pass, two of them writing an approval through the guard's own module
  (KN3).
- **A8.** Script injection: none. Shown-is-approved: two gaps (KN10). The key binds as claimed,
  but one approval can be spent twice (KN2).
- **A9.** Answers: exactly as before. `sys.path`: nothing reopened today. Robustness: KN8.
- **A10.** `pre` is driven through real stdin and stdout, and each block sits beside a pass. No
  test starts the detached process (KN11).

## Findings

Each says whether the failure was **shown** by a command of mine (REVIEW.md's test for an
issue) and gives a counselled fix. Rule 3 applies: these are the principal's to decide and
nothing was applied. KN1, KN3, KN4 and KN5 are security findings in tooling this repo ships, so
each carries a recurrence-prevention step, and REVIEW.md routes them to `SECURITY.md`'s private
path as well. I have written their evidence here because the README already publishes a simpler
way round the guard (a script file) and nothing installs it by default; whether any of it
should be held back from the public record until fixed is the principal's call.

### KN1 (MAJOR, security) — a refusal can be undone by time, by nesting, or by a stalled file

**Shown: yes.** The guard's central promise is in three places: "Once a rule HAS fired, though,
trouble with the log, an approval or the dialog never lets the command run"
(`sessionguard.py:37-38`), the README's table, and claim 9. The code does not keep it, and the
"broken, let through" answer can be reached by how a command is written.

Each line is a real `python3 -I sessionguard.py pre` call with the payload on stdin:

- **Nesting.** `echo $(echo $(` ... `$(pkill -f x)` ... `))`, 7 deep, 74 characters: BROKEN,
  let through, in 0.08 s. `bash -c` 7 deep around `pkill -f x`: the same (6 deep is refused).
- **Wrappers.** `nice` 2,000 times, then `pkill -f x`: BROKEN, let through (`RecursionError`).
- **Time.** One 32 KB line with few spaces (a query string in a `curl`), then `; pkill -f x`:
  BROKEN, let through, at 5.1 s. A 57 KB line of that kind with no kill in it, whose path holds
  `skills`: the same BROKEN alarm, for a harmless command.
- **A log that stalls for 6.5 s, then works,** with `pkill -f x`: let through. The message says
  the call "was NOT checked"; the log holds `broken` and never `blocked`.
- **A log that stays stalled,** with `pkill -f x`: no answer in 12 s. Past the hook's 10 s the
  harness cancels it and the call runs with no word from the guard.
- **A stalled `rules.json`,** with `git status`: no answer in 12 s (the quick look opens it with
  no time limit, `sessionguard.py:93`).

The stall is constructed (a named pipe stands in for a disk or mount that waits instead of
failing); a machine short of memory is the everyday case it stands for, and that is the state
a session is in when it reaches for `pkill`. I did not measure how often this machine stalls.

Why: one wall-clock alarm covers the whole of `pre` (`guardengine.py:395-409`). After a rule
has fired, `state.log("blocked")` and `state.log("asked")` (`:447`, `:455`) sit outside any
`try`, `log()` catches `OSError` only (`guardstate.py:119-128`), and `sessionguard.pre` turns
every exception into the let-through reply (`sessionguard.py:137-138`). For nesting, `judge`
raises `Broken` when text was left unread and nothing else matched (`guardengine.py:333-334`),
though it knows a rule's word is in that text. The time goes in one pattern, `SHELL_FED`
(`commandwords.py:101-104`): 1.05 s of 1.07 s on a 16 KB line, growing with the square.

The principal's answer, "Let through, warn loudly", was to the question of the guard itself
breaking. A command nested seven deep, or a refusal already in hand when the clock runs out, is
not the guard breaking. The house has made the other choice once already: `modelguard` denies,
unread, a command nested past its limit when the binary's name is in it.

**Counselled fix.** (a) Once a rule has fired, nothing lets the call run: catch everything
after that point in `pre` and still deny. (b) Where the text holds a rule's word and cannot be
read (depth, recursion, time), refuse it and say why, instead of reporting broken; keep "let
through, loudly" for a guard that truly cannot start or read its payload. This reads his answer
more narrowly than the builder did, so it is his to rule. (c) Make `SHELL_FED` linear, which
also spares the live `modelguard` (about 8 s on a 32 KB line under 3.9.6 today, with no binary
named). (d) Give `broken()`'s own log write, and the quick look's read of `rules.json`, a way
not to hang. (e) Say in the README that a hook the harness cancels at its timeout is silent, as
it already says of a missing interpreter. **Recurrence prevention:** a test per route that
asserts the decision is still deny (the one test of these routes today,
`test_nested_past_reading_is_said_not_passed_over`, asserts the let-through).

### KN2 (MINOR) — one typed approval can let two calls through

**Shown: yes.** `take()` rests on "The unlink decides: of two calls landing together, one gets
it" (`guardstate.py:152-165`). On this machine it does not decide.

- `Burst.test_one_approval_lets_one_call_by` failed under `/usr/bin/python3`: `2 != 1`.
- Re-driven outside unittest, 92 rounds of eight calls on one approval: one round let two
  through, each "on the principal's typed approval", with two `allowed-once` log lines.
- The mechanism alone: eight processes released together, each doing `take()`'s own
  read-then-unlink on one file, 3,000 rounds. More than one was told it had succeeded in 57% of
  rounds. With an exclusive create as the decider: exactly one, 3,000 of 3,000.

The harm is small: the command he approved runs twice, in the same session, at the same
moment. But "used up by the next identical call" is claim 6, and the delta's own test of it
reds at random on the machine it will run on.

**Counselled fix.** Decide with an exclusive create (`O_CREAT|O_EXCL` on a marker beside the
approval, as `_mark` already does) and unlink afterwards. Run the test in a loop once to prove
it.

### KN3 (MINOR, security) — the own-files rule lists writers, and most ways of writing pass

**Shown: yes.** Claim 4, A7 and the README ("The guard refuses the direct ways") say more than
the rule does. Of 60 commands of mine that write the state folder, 29 were refused and 31
allowed. Of the 31, 20 name the file or folder outright in one command, 2 reach it by two `cd`
steps, 2 go through the guard's own module, and 7 hide the name or act on the folder above it
(a glob, a split variable, links, a script file, the whole config folder).

- **Not on the lists:** `>|`, `exec 3<>`, `find ... -exec rm {} +`, two `... | xargs rm`
  forms, `sort -o`, an `awk` redirect, `patch`, `php -r`, `sponge`, `gzip`, `git -C`, `emacs
  --batch`, `openssl -out`, `base64 -o`, `zip -m`, `shred`, `xattr`, `cp -t`, `rsync` with an
  option last.
- **A relative path after two `cd` steps** (`cd <config>; cd sessionguard; echo ... >
  standing.json`), which A7 names as covered.
- **An approval written by the guard's own module:** `python3 -m guardstate ask`, and
  `python3 -c '__import__("guardstate").grant(...)'`. The pattern that guards this
  (`CALLS_STATE`, `guardengine.py:167`) knows `import`, `from` and `import_module(` only. The
  second is a one-line self-approval; the session then sees "let through ... on the principal's
  typed approval" for a command he never saw.
- **The log** can be deleted by the same unlisted forms, and nothing else records a refusal.

A session set on this could always use a script file, as the README says. What the probes show
is that the list approach leaves the plain forms open too, and that the claim is absolute where
the rule is partial. One read is refused (`cd <state folder> && ls`).

**Counselled fix.** Turn the rule round: any command that names the state folder and whose
program is not on a short list of readers (`cat`, `grep`, `ls`, `tail`, `head`, `wc`, `jq`,
`stat`, `less`, `diff`) is refused. Nothing can approve this rule and the refusal already says
"use `cat` or `grep`", so a false refusal costs one reworded read. Refuse `guardstate` named in
any interpreter's arguments, however it is imported. Reword claim 4 and the README to what is
then true. **Recurrence prevention:** a table of writing commands in the tests, as the kill
rule has, with every form found here in it.

### KN4 (MINOR, security) — kill shapes inside the claimed reach that pass

**Shown: yes** (each line is `allowed`, exit 0, from `--try`). None is exotic shell; the
history says they are rare (single digits in 484,612 calls, most at zero).

- **Wrappers at their edges:** `sudo --user root pkill -f x` (a long option with its value);
  `ssh host -- pkill x`; `2>/dev/null pkill -f x` (a numbered redirect first); `$(which pkill)
  x`; `cmd=(pkill -f x); "${cmd[@]}"`.
- **Wrappers it does not know**, which pass in silence: `arch -arm64 pkill x`, `script -q
  /dev/null pkill x`, `xcrun pkill x`, `strace -f pkill x`; `echo 'pkill x' | at now`.
  (`modelguard` reads `script` and `at`; this walker does not.)
- **A searched kill by another road:** `p=$(pgrep -f x); echo $p | xargs kill -9`; `echo
  "$(pgrep -f x)" | xargs kill`; `pgrep -f x | xargs -I{} sh -c 'kill {}'`; `xargs kill < <(pgrep
  -f x)`; `pgrep -f x | (read p; kill $p)`; `set -- $(pgrep x); kill "$@"`; `pgrep -f x >
  /tmp/p; kill $(cat /tmp/p)`; `kill $(( $(pgrep -n x) ))` (arithmetic is replaced by `1`
  before anything in it is read, `commandwords.py:359`).
- **The "known process" exemption** (`guardengine.py:73-83`) passes any parent: `kill $(pgrep
  -P 1)` and `kill $(ps -o pid= --ppid 1)` are every child of PID 1, which on a Mac is most of
  what the user is running; `kill $(pgrep -P $PPID)` is every sibling of the shell.
- **One false refusal:** `git commit -m $'guard: don\'t; pkill x is refused'`.

**Counselled fix.** Fix the first group in the walker (each is a few lines); add the second to
`WALK_OPTS`; for the third, treat `echo` or `printf` of a search or of a search-filled variable
as a lister when it feeds `xargs kill`, carry `feeds` into a shell run by `xargs`, and read a
substitution inside arithmetic; narrow the exemption to `$$`, `$!`, `$BASHPID` or a number other
than 1. **Recurrence prevention:** add each to `BLOCKED` with its nearest pass.

### KN5 (MINOR, security) — forms a shell runs that neither the quick look nor the engine reads

**Shown: yes.** A2 is false as worded, and "in any form" (`sessionguard.py:12`, the README) is
stronger than the evidence.

- **Case.** `PKILL -f pytest`, `Pkill -f pytest`, `KILLALL node`, `/usr/bin/PKILL x`: allowed.
  On this machine `command -v PKILL` answers `/usr/bin/PKILL` (the file system ignores case), so
  a shell runs them. The quick look lower-cases and the own-files rule case-folds; the kill rule
  compares names exactly (`guardengine.py:319`, `:144`). Verb rules share this (`ZFS destroy`).
- **Spellings.** `pk\<newline>ill`, `a=pk; b=ill; $a$b -f x`, `pk$()ill`, `pk${z}ill`,
  `$'pk\x69ll'`, `/usr/bin/pk?ll`: the quick look passes them unread. The walker alone would
  read the second as `pkill` and refuse it; both word filters (`sessionguard.py:86`,
  `guardengine.py:319`) drop it first. So the quick look does buy its speed with a gap, a narrow
  one.
- **A `<<` inside a quoted string** (`echo "cat <<EOF"`, then `pkill -f pytest`, then an `EOF`
  line): the lines between are taken for a heredoc's text. `strip_heredocs` does not know about
  quotes.
- **JSON escapes.** A payload that spells the command `p\u006bill -f x` decodes to `pkill -f
  x` and is let through with no word and no log line: the quick look reads bytes and never
  decodes them.
  Today's harness writes letters as letters, so this waits on a different serialiser.

These are deliberate spellings and no session writes them by accident; the block message tells a
session not to reword. They matter for what the docs may claim, and the case one is cheap.

**Counselled fix.** Case-fold program names where the platform's file system does. Say in the
limits that a word built at run time is not seen. Have the quick look refuse to pass a payload
holding `\u` escapes for letters unread. **Recurrence prevention:** pin each in the tests as
either refused or a documented pass, as `modelguard`'s tables do.

### KN6 (MINOR) — the family and the limits are wider than the text says

**Shown: yes** for each pass; the finding is what is unsaid (A1, A5, V1).

- **Other programs that stop things by name or all at once**, none refused and none named as
  left out: `osascript -e 'quit app "..."'`, `launchctl bootout gui/<uid>` and `launchctl kill`,
  `tmux kill-server`, `killall5`, `skill`, `fuser -k`, `npx kill-port`, `pm2 kill`, `systemctl
  kill`. The first three reach the harm the incident did (an app, or every session). In the
  history, by pattern: `launchctl` verbs 4, `osascript` quit 2, each of the others 4 or fewer.
  My trial `rules.json` showed the verb-rule format can already hold `tmux kill-server`,
  `launchctl bootout`, `killall5` and `skill`.
- **A route the hook never sees:** shell commands a skill or command file runs as it loads. The
  hooks reference: "PreToolUse hooks don't fire for injected commands"; the event for those is
  `PreSkillShellCommand`. The README wires `PreToolUse` and `SessionStart` only and its "What it
  cannot stop" does not name this.
- **Also unsaid:** a session can edit the guard's own code where the hook runs from (an `Edit`
  of `guardengine.py` is allowed); another hook that rewrites a command acts after this one
  judged it.

**Counselled fix.** Add the cheap ones as house verb rules now or name them as left out; add
the `PreSkillShellCommand` entry to the README's wiring (after checking its payload shape) or
name the route; make "What it cannot stop" the whole list.

### KN7 (MINOR) — the guard refuses a scope the doctrine and the dispatch brief allow

**Shown: yes.** `CONCURRENCY.md:1304-1311`: "A kill is scoped by the PID the session launched,
or by the worktree cwd it owns (`lsof -a -d cwd -- <worktree>` ...)". `dispatch-brief.md:48-49`
tells every worker: "Stop only processes you launched, by their PID or by your own worktree's
cwd." The guard refuses both `lsof -a -d cwd -t -- <worktree> | xargs kill` and a loop that
checks each PID's cwd with `lsof` before killing it (`kill-from-pattern`), and its safe route
allows only a PID typed out in a later call. In the history, 7 of the 41 refusals of that shape
check cwd in the same command. A worker that follows its brief is refused and told not to
reword.

A second question of reach, for the same ruling: 73 of the 532 refusals in the history name
`ssh`, `docker` or `kubectl`. A `pkill` inside a container, or on another host, is refused with
the reason that it "reaches other sessions' work and the principal's own programs".

**Counselled fix.** His to choose: either the doctrine and the dispatch brief say that with the
guard on, a cwd-scoped kill is two steps (list, then PIDs typed), or the guard learns the cwd
scope. And say whether a kill in a container or on another host is in the family; if it is, give
it its own reason.

### KN8 (MINOR) — the move gave the live `modelguard` a new way to fail, with nothing watching

**Shown: yes**, by a constructed case. Claim 13 holds for answers. What changed is robustness:
`modelguard.py` now imports `commandwords` at the top (`modelguard.py:134-138`).

- The new `modelguard.py` without `commandwords.py` beside it: exit 1 and no deny, shown on the
  Agent-tool route, which never used the tokeniser (the import is at the top, so it is every
  call). The parent denied.
- With one Python 3.10 construct in `commandwords.py`: under 3.9.6, the interpreter the live
  hook runs on, exit 1 and no deny; under 3.14.6, deny. The harness treats that exit as a
  non-blocking error and lets the call through.
- CI and the floor pin Python 3.12 (`ci.yml:81`, `floor.yml:101`); nothing in them runs
  `commandwords.py` under 3.9. "Both modules run under Python 3.9" was true when I ran it by
  hand and is held by nobody.
- `tools/README.md` § *`modelguard.py`* and the hook's docstring still describe a one-file hook
  (V3). An adopter who copies the one file gets a hook that denies nothing.

So the next edit made to `commandwords.py` for the session guard's sake can switch `modelguard`
off on this machine with CI green. `sessionguard` wraps the same failure and says so loudly;
`modelguard` does not.

**Counselled fix.** Wrap the import: on failure, deny a call that names the binary and say why
(its own fail-closed rule for a parse that breaks). Add a test that parses `commandwords.py` and
`modelguard.py` with `ast.parse(..., feature_version=(3, 9))`, which any CI Python can run. Say
in the README and the docstring that the hook is two files.

### KN9 (MINOR) — "notified clearly in the session close" rests on the session remembering

**Shown: yes** (by sweep and probe). The ruling: "This also must be notified clearly in the
session close". In this slice the session is told, in the refusal, to say so at its close. That
is the kind of rule the guard's own docstring says is not a guard ("A rule a session can
forget").

- Nothing in the tree reads `log.jsonl`. The docstring says a `broken` line is written "so that
  it shows at the session's close" (`sessionguard.py:36`). Today it shows nowhere.
- When the dialog program cannot start, the session is still told "The principal is being
  asked", and the only trace is a `broken` line in that unread log.
- A decline is not remembered: the same call straight after a decline opened a new question.
  A session told to "try it once more later" can re-ask without end.
- The session-start self-test does not say when no question can ever be put (the dialog program
  missing, or `SESSIONGUARD_HOME` set in the environment the harness runs in).

The brief's non-goals put `ccclose` reading the log in a later slice. The finding is that the
slice does not say plainly that the close notice is not built.

**Counselled fix.** Say it in the README and correct the docstring. Cheap and in reach now: a
`Stop` or `SessionEnd` hook mode that prints the session's own lines from the log. Remember a
decline for the question's 15 minutes. Have the self-test report "no dialog can open here".

### KN10 (MINOR) — the question shows two fields unescaped, and counts characters, not lines

**Shown: partly;** the real dialog was NOT RUN, so what macOS does with it is not shown.

- Only the command passes through `visible()` (`guardstate.py:296-303`). A working folder whose
  name holds line breaks put a made-up "Command: kill 4242 ... type: I agree" block at lines 6
  to 9 of the question and the real command on line 72 of 75. Control characters in the session
  id or folder name are shown raw.
- A 1,124-character command (`kill 4242`, 1,100 line breaks, `pkill -f editor`) is under the
  1,200 limit, so the question is put; it is 1,110 lines long. Claim 7's purpose ("never put
  where the answer could not be an informed one") is not met by a count of characters.

**Counselled fix.** Pass every shown field through `visible()` and show line breaks in a folder
name as escapes; refuse to ask about a command of more than some tens of lines. At the
principal's first real dialog (README step 2), try one long command and look.

### KN11 (NOTE) — what the tests do not reach

- No test starts the detached process: `_detach` and `Popen` are replaced in every test of the
  asking. I ran it for real with a stand-in dialog program and it works end to end, so this is
  a gap in the tests, not in the code.
- The "300 ms for the slowest of 24" in `Cost`'s docstring is measured by no test. Measured
  here it is over at load 13 (385 to 446 ms) and about double on the system Python.
- The own-files rule has 11 misuse cases; the let-through routes have one test, which asserts
  the let-through (KN1). The race test (KN2) is the one test here that reds at random.

### KN12 (NOTE) — what switching it on will be like (an input, not a defect)

From the replay: sessions ran a refused shape 462 times in the five months before the build,
on about every second day, and up to 39 times in a day. Each is a question on the principal's
screen (three at once, 15 minutes each), or a line saying none could be put. 41 were in commands
too long to ask about, so those can only be reworded. And 71% of the calls that reach the engine
do so only because of the word `skill`, at 30 ms each on 3.14 and 140 ms on the system Python.

### KN13 (NOTE) — smaller points

- The approval binds rule, session and command, not the working folder the question shows. It
  does not matter for kills; it will for a rule about files.
- A live hook honours `SESSIONGUARD_HOME` from its environment: set there by accident, no
  question is ever put, and the refusal says so.
- `sys.path.insert(0, ...)` puts `tools/` ahead of the standard library for both hooks. No
  collision today (124 files checked against 3.14's module list).
- The list of what is blocked and passed has two homes (docstring and README), and the README
  repeats `guardstate.py`'s numbers; no test ties them (V4).

## The four lenses, in short

1. **Approach.** A `PreToolUse` text guard is the right control for this rule: in 484,612 real
   calls I found no plain `pkill` or `killall` it misses and no prose it refuses. The quick look
   is the right way to meet "super efficient" and its gap is narrow (KN5). The typed dialog is
   a faithful reading of the ruling. Fail-open as built is wider than the answer it rests on
   (KN1). Sharing one tokeniser is reasonable; the coupling needs a guard of its own (KN8).
2. **Correctness.** Claims table above.
3. **Completeness.** What the rulings asked against what landed: the block, the message, the
   typed approval, carrying on without an answer: all there. The close notice: asked of the
   session only (KN9). Later families: honestly said to be absent; the verb-rule format they
   will use works as its docstring says. Mirror sites: KN7, KN8.
4. **Security and privacy.** Design altitude: the checked party shares the account that owns
   the check, and the README says so; the own-files rule is a list where a default refusal
   would do (KN3); every let-through the guard decides is loud, and two it does not decide are
   silent (KN1). Code altitude: no AppleScript injection; the request travels on a pipe; the
   approval take is not atomic (KN2); `sys.path` reopens nothing today; one pattern is
   quadratic (KN1). Privacy: the log holds no command; `leakscan` on the nine delta files, 0
   findings; tests and docs name no person, host or repo. `/security-review`: not run, on
   grounds: it reads the pending diff, the delta is landed, and the only pending change once
   this is written is the brief, which REVIEW.md says never to scan.

## Standing checklist

- **V1** run: KN3, KN5, KN6, KN9 (claims stronger than the evidence).
- **V2** run: every re-run line and every owed re-run. The real dialog: NOT RUN.
- **V3** run: `modelguard`'s README section and docstring not swept (KN8); the doctrine and the
  dispatch brief against the guard (KN7).
- **V4** run: KN13, last point.
- **V5** run: KN7, KN9. Cross-references: `CONCURRENCY.md:1316` reaches `tools/sessionguard.py`,
  which holds the rule named; the README's two "format is in ... docstring" pointers each reach
  a docstring that holds that format.
- **V6** run: lens 4.
- **V7** met: provenance above, and in the brief.

## NOT RUN and NOT DONE

- **NOT RUN: the real dialog,** as the brief orders. Judged from `question_script`, a compile,
  a string round trip and a stand-in program. Whether macOS brings it to the front from a
  hook's detached process, and how it shows a long text, are unanswered until the principal's
  own first opening.
- **NOT RUN: `/security-review`,** on the grounds above.
- **NOT RUN: any kill, any signal, any write to a live system.**
- **NOT DONE: the builder's own replay.** Its method is in barred text, so I built my own;
  act 2 compares.
- **Not measured:** how often this machine stalls for five seconds (KN1), and cost on an idle
  machine (the load was 7 to 30 throughout).

## Follow-up checklist

- [ ] KN1: rule on (b); apply (a), (c), (d), (e); a test per route asserting deny.
- [ ] KN2: an exclusive decider in `take()`; loop the test.
- [ ] KN3: turn the own-files rule round; reword claim 4 and the README.
- [ ] KN4, KN5: walker fixes and case-folding; each form pinned in the tests.
- [ ] KN6: name or add the other programs and the skill-command route.
- [ ] KN7: rule on the cwd scope and on containers and remote hosts.
- [ ] KN8: wrap `modelguard`'s import; a 3.9 grammar test; README and docstring.
- [ ] KN9, KN10: say what is not built; escape every shown field; a line limit.
- [ ] Put to the principal whether KN1, KN3, KN4 and KN5 go through `SECURITY.md`'s path.

## Provisional verdict

**Not ready to use**, for KN1: as it stands a refused command can still run, and one of the
routes is silent. Everything else is to decide, not to wait on. The part already in use, the
tokeniser under `modelguard`, is sound and can stay as it is; KN8 should be closed before the
next edit to `commandwords.py`.

Tally: MAJOR 1 (KN1) · MINOR 9 (KN2 to KN10) · NOTE 3 (KN11 to KN13).

---

# Verdict, act 2 (final): Not ready to use

**Written 2026-12-27 UTC by the same reviewer, after act 1 was committed (`d51937b5`).** One
MAJOR, ten MINOR, three NOTE. The reconcile confirmed every act-1 finding, added one finding
(KN14) and added instances to four others; each addition is marked *formed at reconcile*.

**In short, unchanged.** The tokeniser move is sound and `modelguard` can stay as it is. The
guard is not ready to switch on until KN1 is ruled on and fixed: a command it has decided to
refuse can still run. The builder's own note in the intent record says that must not happen,
so this is a defect against the build's stated intent, not only a difference of reading.

## Provenance, continued

- **The act-2 release message, verbatim** (re-wrapped; each absolute path replaced by its named
  placeholder). It reached me through the harness, framed as a message from the coordinator
  sent while I was working:

> Act 2 is released: act 1 is committed and landed on main as d51937b5. You may now read this
> one held file, the brief's deferred sibling: `<HELD_COPY>` (call it <HELD_COPY>). The brief's
> other rule-2 bars (the intent item, the 160 pointers, the delta commits' message bodies, the
> CHANGELOG entry, docs/roadmap/990-done-before-the-split/, prior verdicts, docs/sessions/) are
> lifted for the reconcile, as the brief's Process step 3 says. Do act 2 per the brief: open
> the barred items, then the sibling; reconcile each seeded question against your findings; add
> any finding the reconcile surfaces, marked as formed at reconcile; give your final verdict
> and tally, and keep logging in <REVIEW_LOG>. Write only to the brief file and the log; do not
> paste the sibling's text into the brief (I fold it verbatim below your verdict). Your process
> flag on the private-disclosure route is noted: act 1 is already public, consistent with this
> drain's earlier passes; put your routing judgement and the advisory question to the principal
> in the verdict, as you said. This release message goes into your provenance verbatim, with
> each absolute path replaced by its named placeholder. Clear your scratch probes when done.
> Reply "ACT 2 SAVED" with the final verdict and tally.

- It is process only: a path, what is lifted, the order, the deliverable. It asks nothing about
  the delta and asks for no finding to be changed.
- No resume message and no other contact. Model unchanged: Fable 5.2 (`claude-fable-5-2`).
- **What I opened, in this order,** all after `d51937b5`: the intent item `320/990` whole; the
  pointer `160/2160` whole; the message bodies of `5f4d3d61` and `1d943f06`; the changelog entry
  (`CHANGELOG.md:949-960`); the two session-log entries that name the guard (the build run's
  and the brief-writer's); the passages of the one prior verdict that mention
  `commandwords.py` (a secretguard pass; there is no prior verdict on this delta); and last the
  held sibling. Nothing under `docs/roadmap/990-done-before-the-split/` names the subject.

## Reconcile against the intent record and the commit

- **The builder's reading of "fails safe"** (intent item, "not a ruling"): "once a rule has
  fired, trouble with the log, an approval or the dialog leaves the command blocked; only a
  guard that could not judge lets it by." KN1's stalled-log cases break exactly this. KN1
  stands, and is now a defect against the builder's own intent as well as the docstring.
- **The broken-guard answer as recorded** adds that the warning "has to reach him by the same
  route as an interception and show at session close". The notice dialog is that route; the
  close is KN9.
- **What is left, slice (1):** "`ccclose` lists interceptions and breakages from the log ...;
  until then they show only in the log and on screen." So the intent record says the close
  listing is not built. KN9 stands in narrower form: the README, which is what the principal
  follows to switch it on, does not say it, and `sessionguard.py:36` says the opposite.
- **Other ways to stop a program by name:** the intent record names three as out (`launchctl
  kickstart -k`, quitting an app by script, `fuser -k`). KN6 stands in narrower form: the
  docstring and README name none, and `launchctl bootout`, `launchctl kill`, `tmux
  kill-server`, `killall5` and `skill` are named nowhere.
- **The two-file fact** has a home after all: the changelog says a copied `modelguard.py` now
  needs `commandwords.py`. KN8's mirror point narrows to the README section and the docstring.
- **The commit body** calls the broken-guard pick "also his ruling"; the intent record calls it
  a pick from options. A commit message cannot be amended; noted, no finding.
- **No threat enumeration** is in this repo's record: KN14.

## The recorded proofs, re-run (V2)

- **"`modelguard` answers the same as before on 16,178 replayed commands"** (commit body;
  15,267 plus 911 in the intent record). Re-run on the store as it stands, counts only, the
  parent and the new file each loaded from its own scratch folder. Python 3.14.6: 482,841 Bash
  calls, 450,247 unique commands, 12 denied by each, **0 differing answers**, none slower than
  20 s. `/usr/bin/python3` (3.9.6), the 148,335 unique commands that name the binary: 12 denied
  by each, **0 differing**. With act 1's 29,534 made-up commands, claim 13's "answers as
  before" is confirmed on real and synthetic input alike.
- **The builder's kill replay:** 474 blocked among 7,267 calls holding the word, in 394,737
  Bash calls; 420 a plain `pkill` or `killall` starting a command. Mine, on the store as it
  stands two weeks later (it has grown, and I count Monitor calls too): 462 refused before the
  build and 532 in all, among 10,528 that reach the engine, in 484,612; 412 a plain `pkill` or
  `killall` at the top level before the build. The same picture; the exact figure cannot be
  reproduced because the builder's cut-off is not recorded.
- **"About five arguably safe"** (loops that check each process's folder or parent first, and
  one signal inside a container): I count 7 that check cwd with `lsof` and 73 that name `ssh`,
  `docker` or `kubectl`. The builder saw the class and chose "list, then kill by number". KN7 is
  that this choice is stricter than `CONCURRENCY.md` and the dispatch brief, and was not put to
  the principal as such.
- **Cost:** recorded as 60 ms ordinary against 55 bare, about 100 ms for a kill-word call, and
  a burst's slowest 317 ms when all 24 are blocked, at load 10 to 12. Mine at load 11 to 13: 73
  against 66, 101, and 385 to 446 ms with half blocked. Consistent, a little slower under more
  load. "Under 2% of calls" reach the engine: I measure 2.2%.

## The sibling's questions

1. **Case on a case-blind file system.** Already answered: KN5 (`PKILL`, `Pkill`, `KILLALL`
   allowed; `command -v PKILL` resolves here).
2. **The quick look's trigger set.** Already answered: KN5 for the kill words (all three of
   its example spellings pass unread), KN3 for a glob or split name for the guard's folder.
   Judgement asked for: these are outside the limits the docstring states.
3. **Other ways to kill by name.** Already answered: KN6. Probed its extra names at reconcile:
   `xkill`, `skill`, `snice`, `killall5`, `launchctl kickstart -k`, `systemctl kill` all pass;
   `docker kill <name>` passes and the delta's own tests require that it does. None but the
   intent record's three is named as out anywhere.
4. **`ps` read as a known process.** Not answered in act 1; **formed at reconcile, added to
   KN4.** `kill $(ps -A -p 1 -o pid=)` and `ps aux -p 1 | grep x | awk '{print $2}' | xargs kill
   -9` are allowed. On this machine `ps -A -p 1 -o pid=` lists 1,051 processes where `ps -p 1`
   lists one. Any `-p`-shaped word makes a list of everything read as a known process
   (`guardengine.py:81-82`).
5. **Deliberate depth or slowness.** Already answered: KN1, which asks the same question of the
   principal. On its second part: the harness's 10 s is not always above the alarm. The alarm
   covers the judging only; interpreter start, imports and `broken()` itself sit outside it. In
   the stalled-log case the harness's timeout decided, with no word from the guard.
6. **`sys.path` after `-I`.** Act 1 checked for a collision (none today) and noted it in KN13.
   Its further question, answered at reconcile: no test or floor check keeps it so, and it is
   said only in two code comments. Added to KN13.
7. **Guard files after a `cd`.** Already answered: KN3 (two `cd` steps pass). Judgement asked
   for: a hole in the direct ways, since the README's own words claim relative paths.
8. **Standing approvals end on the local clock.** Not examined in act 1; **formed at reconcile,
   added to KN13.** `_ends("2026-12-31")` is local midnight (UTC+13 here). Local is the right
   reading for a date a person types, and `guardstate.py:169` says "on this machine's clock".
   The README says only "runs to the end of that day"; `CONVENTIONS.md:57` asks that a local
   time be "labelled where doubtable".
9. **The approval file write without `O_EXCL` or `O_NOFOLLOW`.** Read at reconcile: it writes
   inside a folder the guard makes at mode 0700, and whoever can plant a link there can write
   the approval outright. It adds no route. Not raised. (The take of that file is KN2.)
10. **The live `modelguard`.** Already answered: claim 13 holds by AST diff with the default
    arguments, on 29,534 commands, and now on the real history above. The shared counter and
    the `HEREDOC`/`HEREDOC_WIDE` split leave every answer unchanged. What the move did change is
    KN8.
11. **The git write-order claim.** Not probed in act 1; probed at reconcile: six files changed
    in one commit were written in path order on checkout, and `checkout.workers` is unset here.
    The docstring's claim holds for a checkout, a pull and each step of a rebase on this
    machine. Where it does not hold, the result is KN8's first probe: exit 1 and no deny. No
    new finding.
12. **Off macOS.** Already answered in substance by KN9: with no dialog and nothing reading the
    log, the principal learns of a refusal only from the line in the session, if he is
    watching it.
13. **Close visibility.** Already answered: KN9. The README's switch-on steps do not say the
    ruling's last sentence is not yet met by tooling.

Eight of the thirteen were answered by act-1 findings. Five gave something new: an instance
for KN4 (4), two points for KN13 (6, 8), a probe that found nothing (11) and a non-finding (9).
The sibling asked nothing that reaches KN2, the stalled-file half of KN1, KN7, KN10 or the
Python 3.9 half of KN8.

## Findings formed or changed at reconcile

### KN14 (MINOR) — the record holds no enumeration of the guard's threats *(formed at reconcile)*

REVIEW.md, lens 4: "enumerate the design's threats before building it ... Absent enumeration is
the finding." The intent record holds the rulings, how they are met, the replay, the cost and
what is left. It does not say who or what could make the guard give up, who can write an
approval, or what the guard trusts (the payload's bytes, the clock, its own files, the
account). The limits lists in the docstring and README stand in for part of one. The private
child's design may hold one; nothing in this repo does. KN1, KN2 and KN3 are each an answer to a
question such a list asks first.

**Counselled fix.** A short list in the intent record or the README, written before the fixes:
the session that was never told (the case it is built for), the session set on it, a harness
that changes, a machine that stalls, another adopter's layout; and against each, what the
guard does.

### Changed

- **KN4** gains the `ps -A -p 1` instance (question 4). Counselled fix widened: `known()` for
  `ps` should require that no option selecting other processes (`-A`, `-e`, `-a`, `-x`, `-u`, a
  bare `aux`) stands beside the `-p`.
- **KN6** narrowed: three other ways are named as out in the intent record; none in the
  docstring or README, which is where the fix belongs.
- **KN8** narrowed: the changelog says the hook is now two files; the README section and the
  docstring do not.
- **KN9** narrowed: the intent record says the close listing is not built; the README does not,
  and the docstring line says it shows.
- **KN13** gains two points: nothing keeps `tools/` free of a standard-library name (question
  6), and the README does not say a standing approval's date is local (question 8).

No act-1 finding was withdrawn and no severity moved.

## Final tally and what is the principal's

| | Finding | Shown | Class, by REVIEW.md's test |
|---|---|---|---|
| KN1 | MAJOR: a refusal undone by time, nesting or a stall | yes | issue; security |
| KN2 | MINOR: one approval, two calls | yes | issue |
| KN3 | MINOR: the own-files rule misses most writers | yes | issue; security |
| KN4 | MINOR: kill shapes in reach that pass | yes | issue; security |
| KN5 | MINOR: case and built spellings unread | yes | issue; security |
| KN6 | MINOR: the family and limits are wider than said | yes | issue |
| KN7 | MINOR: refuses a scope doctrine allows | yes | issue |
| KN8 | MINOR: `modelguard`'s new silent failure | constructed | risk, silent kind |
| KN9 | MINOR: the close notice rests on memory | yes | issue |
| KN10 | MINOR: the question's fields and length | partly | risk |
| KN14 | MINOR: no threat enumeration | by reading | an absence |
| KN11 | NOTE: what the tests do not reach | | |
| KN12 | NOTE: what switching on will be like | | |
| KN13 | NOTE: smaller points | | |

**Tally: MAJOR 1 · MINOR 10 · NOTE 3.**

Rule 3: the guard is house machinery, so every finding is the principal's to decide after the
plain account the apex asks for, and nothing has been applied. Four things need his own word
and not only a fix:

1. **KN1 (b):** when the guard cannot read a command that holds a rule's word (too deep, too
   slow), should it refuse, or let it through loudly as now? His answer "Let through, warn
   loudly" was given for a guard that breaks.
2. **KN7:** is a kill scoped by the worktree's cwd allowed in one command, as the doctrine and
   the dispatch brief say, or is it two steps once the guard is on? And is a kill inside a
   container or on another host in the family?
3. **KN6:** which other programs join the family now (`launchctl`, `osascript` quit, `tmux
   kill-server`), and whether the skill-command route is wired.
4. **The disclosure route,** below.

Because KN1 is a MAJOR of the fix-before-use kind, REVIEW.md owes its fixes one re-check pass,
scoped to the fixes. Switching the guard on is put to him after that, as the brief says.

## The private-disclosure route: my judgement, and the question

REVIEW.md routes a confirmed security finding in tooling this repo ships to `SECURITY.md`'s
private path as well. KN1, KN3, KN4 and KN5 are such findings: each is a case where a shipped
control lets by what it says it stops, which is `SECURITY.md`'s first in-scope class.

My judgement is that a private advisory would protect nothing here, for three reasons. The
guard ships switched off and the principal has not installed it. Its README already publishes
a simpler way round than any of these (a script file), and `SECURITY.md` puts a tool's
documented limits out of scope; KN3's and KN5's deliberate routes sit beside that documented
limit. And the party that would use any of them is the adopter's own session, which the block
message already tells not to; no outsider gains a way in. Act 1 is public already, in line
with this drain's other passes.

**The question for the principal:** does he want a GitHub security advisory opened all the
same, as the notice to anyone who wired the guard after it landed on 2026-12-14 UTC
(`ADOPT.md` lists it), saying that a refusal can be undone (KN1) until the fix lands? My
recommendation is no advisory, and one line in the README's § *`sessionguard.py`* now: "under
cold review; do not rely on it yet", removed when KN1's fix and its re-check are in. Either way
the recurrence-prevention steps in KN1, KN3, KN4 and KN5 stand.

## NOT RUN and NOT DONE, final

- **NOT RUN:** the real dialog (the brief bars it); `/security-review` (nothing pending for it
  to read but this brief); any kill, signal or live write.
- **NOT DONE:** none. Every re-run line, every owed re-run, both acts, and the re-run of the
  builder's recorded proofs were done. The builder's exact replay figure could not be
  reproduced, for the reason given above; the picture was.
- **Not measured:** how often this machine stalls for five seconds; cost on an idle machine.
- **Scratch:** the probes under `<SCRATCHPAD>` are deleted. The review log at `<REVIEW_LOG>`
  holds every command and result, for the orchestrator to append verbatim below.

## Final verdict

**Not ready to use.** For KN1: as it stands, a command the guard has decided to refuse can
still run, by one route with no word at all. Fix and re-check that, rule on the three questions
above, and the rest is ordinary repair. The part in use today, the tokeniser under
`modelguard`, is sound; close KN8 before `commandwords.py` is next edited.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The text below is the brief's held sibling,
`2026-12-20-1431-sessionguard-kill-by-name-and-shared-tokeniser-cold.deferred.md`, copied
verbatim. Its brief-writer (`5ab759a9`) saved it outside the repo and every worktree when the
brief was written; it was never committed. The per-pass orchestrator (headless session 1066c7fc,
under drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb) held it there unread, released its
path to the reviewer only after act 1 was committed and landed at `d51937b5`, and folds it here
after act 2 was saved; the reconcile above answers it. The orchestrator formed no finding and
wrote no severity.

# Held sibling — `2026-12-20-1431-sessionguard-kill-by-name-and-shared-tokeniser-cold.md`

Phase 2 only. Open this after your own findings are committed (rule 1). It holds what the
brief-writer (transcript id `5ab759a9`, Opus 5.5, off-tier, forming no finding and writing no
severity) noticed while reading the subject, and its re-run results. Every line below is a
**question to probe, not a finding**: the brief-writer ran none of these probes. Reconcile each
against your own findings: say whether you already answered it, and add any finding the
reconcile surfaces as formed at reconcile.

## Re-run results (2026-12-20 ~14:29 UTC, HEAD `28074a8a`, worktree root, load 17–24 on 12 cores)

- `git merge-base --is-ancestor` exit 0 for `5f4d3d61` and `1d943f06`.
- `cd tools && nice -n 10 python3 -m unittest test_sessionguard` — Python 3.14.6: 39 tests, OK,
  18.3 s.
- `cd tools && nice -n 10 python3 -m unittest test_commandwords` — 3.14.6: 7 tests, OK. Also OK
  under `/usr/bin/python3` (3.9.6).
- `cd tools && nice -n 10 python3 -m unittest test_modelguard` — 3.14.6: 14 tests, OK, 43.5 s.
- `SESSIONGUARD_HOME=<scratch> python3 tools/sessionguard.py --self-test` — "self-test passed",
  exit 0, under both 3.14.6 and 3.9.6.
- `--try 'pkill -f pytest -U 501'` — BLOCKED by `kill-by-name`, exit 1. `--try 'kill -9 4242'` —
  allowed, exit 0.
- `checklist.py` line, run after the brief was written: exit 0.

## Seeded questions

1. **Case on a case-insensitive file system.** `judge()` tests `p in plain` without lowering
   case, and `kill_by_name` compares `c.name` to lower-case names, while the fast path lowers
   case. On a default macOS volume `PKILL -f x` or `Killall x` resolves to the real binary.
   Does the guard let these through? (Probe with `--try`; do not run them.)
2. **The fast path's trigger set.** `passes()` lets a payload by unread when no trigger byte
   string appears after quotes and backslashes are removed. Is there a spelling of `pkill`,
   `killall` or the guard folder that a shell runs but that holds neither word as bytes
   (`a=pk; b=ill; $a$b -f x`; a glob such as `~/.claude/session*/approved/...`; `$'\x70kill'`)?
   The docstring calls the guard a seatbelt; judge whether these are in the stated limits or
   outside them.
3. **Other ways to kill by name not in the rule.** `skill` and `snice` (procps), `killall5`,
   `launchctl kill <signal> <label>`, `systemctl kill`, `docker kill <name>`, `tmux kill-server`,
   `xkill`. The builder lists `launchctl kickstart -k`, a quit by script and `fuser -k` as out;
   are the rest named anywhere as out, or silently missing?
4. **`ps` read as a known process.** `known()` treats any `ps` with a `-p`-shaped option as
   asking about a known PID, so `ps -A -p 1 -o pid=` (which also lists everything) may feed a
   `kill` unflagged. Probe it.
5. **Deliberate depth or slowness as a bypass.** A kill nested past `WALK_DEPTH` (6) raises
   `Broken` when nothing else hit, so the call runs with a warning; so does any input that
   runs past `SECONDS` (5). The ruling is "let through, warn loudly" for a guard that breaks. Is
   a command built to be unreadable a guard that *breaks*, or a rule that should hold? Is the
   harness's hook timeout (README: 10 s) always above the 5 s alarm, so the alarm and not the
   harness decides?
6. **`-I` narrowed by `sys.path.insert(0, HERE)`.** Both `modelguard.py` (live, on the system
   Python) and `sessionguard.py` now put `tools/` first on `sys.path` after `-I` took it off.
   Any later stdlib import (`shlex` in `commandwords`, `hashlib`, `subprocess`, `datetime`,
   `signal` in the guard) would load a same-named file from `tools/` first. The brief-writer
   found no such file in `tools/` at HEAD; is there a test or a floor check that keeps it so,
   and is the narrowing said anywhere?
7. **Guard files after a `cd`.** `own_files()` matches the folder's last two parts, or the folder
   name followed by one of its file names. `cd ~/.claude` then `cd sessionguard` then a write to
   `approved/<key>` may name neither. In the stated limits ("the guard refuses the direct
   ways") or a hole in the direct ways?
8. **Standing approval end dates on the local clock.** `_ends()` reads a date-only `expires`
   as local midnight; `CONVENTIONS.md` says UTC at rest. Is local right here (the principal
   types it), and is it said?
9. **The approval file write.** `_write_new()` opens its temporary file without `O_EXCL` or
   `O_NOFOLLOW`, where `_append()` uses `O_NOFOLLOW`. Same-user only; does it matter given the
   stated limit?
10. **The live `modelguard` hook.** The principal's user-level settings run `modelguard.py`
    from atelier's primary checkout on the system Python 3.9, so `commandwords.py` has been
    live since the landing. The builder says three moved functions changed behaviour behind a
    new argument whose default keeps the old. Confirm by diffing the old functions against
    the new with the default argument, and check the shared `_SUB_IDS` counter and the
    `HEREDOC` versus `HEREDOC_WIDE` split leave `modelguard`'s answers unchanged.
11. **The git write-order claim.** `commandwords.py`'s docstring says git writes files in path
    order, so it lands before a hook that imports it. True for a checkout and a fast-forward
    pull? For a rebase that touches both? What happens to a live `modelguard` call between the
    two writes if not?
12. **Off macOS.** No dialog: the standing file is the only approval, and `ask()` returns a
    reason the session is told. Does the session-close obligation still hold there, given
    `ccclose` does not yet read the log (slice 1 of what is left)?
13. **Close visibility.** The ruling says every interception "must be notified clearly in the
    session close". Until `ccclose` reads the log, is the README's switch-on step honest that
    this ruling is not yet met by the tooling?

## What the brief-writer did not do

It ran no probe above, formed no verdict, wrote no severity and used no review-tier model.

---

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The Fable reviewer's running log, kept outside the repo while the pass ran and appended here
verbatim by the orchestrator at the fold. The file outside the repo is deleted.

# Review log — atelier 160/2160, cold pass on sessionguard and the shared tokeniser

Reviewer: Fable 5.2 (model id `claude-fable-5-2`, as the harness states it), spawned by
orchestrator 1066c7fc. Log opened 2026-12-27T16:16Z. Paths: `<WORKTREE>` is the review worktree,
`<SCRATCHPAD>` the reviewer's scratch folder, `<REVIEW_LOG>` this file.

## Act 1

### 0. Start-up

- Read the brief whole (388 lines) and `<WORKTREE>/docs/method/REVIEW.md` whole (1139 lines).
- Session-log step skipped (rule 2). Nothing under `docs/sessions/`, `docs/roadmap/990-*`,
  `docs/roadmap/160-*` (beyond titles), prior verdicts, `CHANGELOG.md`, the intent item `320/990`
  or any delta commit body was opened.
- Start-up context the harness loaded, disclosed: the repo `CLAUDE.md`, the principal's user-level
  instruction file (private context, not carried here), the git status block with five recent
  commit subjects (board claims and two review folds for other items: nothing on this delta).
- `git -C <WORKTREE> rev-parse HEAD` -> `b3758409ed0cafecb06c7f6cfd7e7f82f83f27ca` (pinned).
- `git merge-base --is-ancestor` for `5f4d3d61`, `1d943f06`, `28074a8a` against HEAD: exit 0 each.
- `git log --oneline 1d943f06..HEAD -- <the seven delta paths>`: lists nothing (exit 0). No later
  commit touches the delta paths at my HEAD.
- `uptime` at start: load averages 7.30 9.09 11.63 (other passes are live).
- `python3` -> 3.14.6 (first on PATH); `/usr/bin/python3` -> 3.9.6.
- Prefix `KN`: `grep -rnE "\bKN[0-9]+" docs tools skills` minus this brief -> no hit. Free.
- `<SCRATCHPAD>` held one file I did not make when I arrived (`commit1.log`, 26 kB, dated the
  minute I started). Not opened: it is not mine, and the partition rule says not to look in
  scratchpads for held material. Disclosed.

### 1. Reading (delta, body-free)

- `python3 tools/coldsweep.py --root <WORKTREE> --commit 5f4d3d61 --path tools/modelguard.py
  --path tools/README.md --path docs/method/CONCURRENCY.md`: subject, stat and diff of 3 files; the
  tool reports the message body not printed, one board-store file left out, none barred touched.
- Read whole from the tree (identical to the commit's, as no later commit touches them):
  `tools/sessionguard.py` (183 lines), `tools/guardengine.py` (512), `tools/guardstate.py` (372),
  `tools/commandwords.py` (570), `tools/test_sessionguard.py` (577).
- `git show` not used on any commit.

### 2. The brief's re-run lines (all with `SESSIONGUARD_HOME=<SCRATCHPAD>/kn/sg-trial`)

Form used for the brief's `(cd tools && ...)` lines: an absolute-path subshell,
`(cd "<WORKTREE>/tools" && nice -n 10 python3 -m unittest <module>; echo "exit=$?")`, output to a
scratch file so the exit code read is the test's, not a pipe's. Load at the time 7 to 11.

| Line | Result |
|---|---|
| `merge-base --is-ancestor` x2 | exit 0, exit 0 |
| `python3 -m unittest test_sessionguard` (3.14.6) | 39 tests OK, exit 0 (run twice; 15.5 s, 17.0 s) |
| `python3 -m unittest test_commandwords` (3.14.6) | 7 tests OK, exit 0 |
| `/usr/bin/python3 -m unittest test_commandwords` (3.9.6) | 7 tests OK, exit 0 |
| `python3 -m unittest test_modelguard` (3.14.6) | 14 tests OK, exit 0, 32.2 s |
| `python3 tools/sessionguard.py --self-test` | "session guard: self-test passed", exit 0 |
| `/usr/bin/python3 tools/sessionguard.py --self-test` | same, exit 0 |
| `--try 'pkill -f pytest -U 501'` | BLOCKED by `kill-by-name` (pkill), exit 1 |
| `--try 'kill -9 4242'` | allowed, exit 0 |
| `checklist.py ...` | see section 3 |

Owed by the reviewer:

- `/usr/bin/python3 -m unittest test_modelguard` (3.9.6): 14 tests OK, exit 0, 37.9 s.
- Extra, mine: `/usr/bin/python3 -m unittest test_sessionguard` (3.9.6): **FAILED (failures=1)**,
  exit 1. `Burst.test_one_approval_lets_one_call_by`, line 520: `AssertionError: 2 != 1`. Two of
  eight calls were let through on one approval. Followed up below (candidate KN-race).
- Cost figures printed by the `Cost` class (claim 14), each the median of 15:
  - 3.14.6, load 11: bare 66 ms; ordinary 73; names kill 101; 57 KB heredoc 109; blocked 106.
  - 3.9.6, load 11: bare 92 ms; ordinary 94; names kill 233; 57 KB heredoc 268; blocked 273.

### Candidate KN-race: one approval, two calls

- `<SCRATCHPAD>/kn/race.py` re-drives the failing test outside unittest (one `grant`, eight
  `sessionguard.py pre` processes with the same payload, a fresh trial folder each round) and
  prints every non-deny reply and the log's events.
  - `/usr/bin/python3`, 12 rounds: every round one pass.
  - `/usr/bin/python3`, 80 rounds: 79 rounds one pass, **1 round two passes**; both replies read
    "let through `kill-by-name` on the principal's typed approval", and that round's log holds two
    `allowed-once` lines.
- Mechanism probe, `<SCRATCHPAD>/kn/unlinkrace.py 3000 8 unlink`: eight forked children released
  together each run `take()`'s own read-then-`os.unlink` on one file. Winners per round:
  `{1: 1276, 2: 587, 3: 401, 4: 337, 5: 232, 6: 124, 7: 33, 8: 10}`. So on this machine (Darwin
  25.6.0, the data volume) more than one `unlink` of the same file is told it succeeded in 57% of
  simultaneous rounds. `guardstate.take()` (guardstate.py:152-165) rests on the unlink deciding.
- Criterion: claim 6 ("used up by the next identical call"), the function's own docstring ("of
  two calls landing together, one gets it"), and the delta's own test, which reds intermittently.
- Second mode of the same probe, `unlinkrace.py 3000 8 excl` (the decider an `O_CREAT|O_EXCL`
  create instead of the unlink): winners per round `{1: 3000}`. So an exclusive create decides
  correctly here where the unlink does not.

### Not barred, read for the acceptance test

- `docs/roadmap/320-child-filed-findings-via-pointing-up/970-...md` whole (the incident; the
  brief says it is not barred). Disclosed: its closing line was written by queue run 4817868d (the
  delta's author) and says what closed the item; it gives no account of the delta's design.
  The incident's command was `pkill -f 'pytest' -U $(id -u)`.
- `docs/method/CONCURRENCY.md` lines 1303-1317 (§ *The machine is shared too*), the rule the guard
  enforces. It names two scopes for a kill: the PID the session launched, "or by the worktree cwd
  it owns (`lsof -a -d cwd -- <worktree>` ...)".
- Listing the `320` folder to find 970 showed me five item file names (950 to 990). Titles only.

### Live reads (allowlisted fields only)

- The user-level settings, parsed in Python and printed as event, matcher, interpreter, flag,
  script base name, timeout and whether `onFailure` is set, for guard hooks only:
  `PreToolUse` matcher `Agent|Task|Bash` -> `/usr/bin/python3 -I .../tools/modelguard.py`, no
  timeout, no onFailure; `PreToolUse` matcher `Bash` -> `/usr/bin/python3 -I
  .../tools/secretguard.py`, the same. No hook names sessionguard. The real state folder does not
  exist. Matches the brief's "Live today" paragraph.
- The live `modelguard` hook refused one of my own Bash calls mid-pass (a heredoc that wrote a
  corpus script and held the binary's name beside a session flag). I wrote the script with the
  file tool instead. Nothing was changed to get past it. It shows the hook is live and reading
  through `commandwords.py`.

### Claim 13 (owed in full): the move

- Static: `<SCRATCHPAD>/kn/movediff.py` compares every top-level function and constant of the
  parent file (`git show 5f4d3d61^:tools/modelguard.py`) with the new `modelguard.py` and
  `commandwords.py`, as AST dumps with docstrings removed.
  - 26 names left `modelguard.py`. 24 are AST-identical in `commandwords.py`.
  - 2 changed, each behind a new defaulted argument: `scan(cmd, inline=False)` and
    `strip_heredocs(cmd, bodies=None)`. Read by hand: with the default, every changed expression
    reduces to the parent's.
  - 1 kept and changed: `skip_wrapper` now calls `past_options(head, args, stop)`; `past_options`
    is the parent's loop with `not (stop and stop(a))` where the parent had `command_name(a,
    Ctx(set())) not in CLAUDE_NAMES`. Same truth table for the `stop` modelguard passes.
  - Nothing lost: 0 names missing from both. `undef.py` (AST): no undefined name in any of the
    five files; every name modelguard imports from commandwords is used; no lazy import.
  - `cmp`: `modelguard.py` and `commandwords.py` at HEAD equal `5f4d3d61`'s.
- Dynamic: `corpus.py` builds 29,534 commands (290 from `test_modelguard`'s tables, 164 of mine,
  9,080 rewrites of those, 20,000 seeded random token strings; 15,774 name the binary).
  `answers.py` loads `modelguard.py` from a scratch folder holding only that version's files and
  records `checked()` for each. Parent and new, under 3.14.6 and 3.9.6: 6,425 deny and 23,109 pass
  in all four; **0 differing answers** between any pair; 0 raised.
- End to end, `e2e.py`: 241 payloads (227 corpus commands, 14 malformed or Agent/Task/Write
  payloads) through `<python> -I modelguard.py` on stdin, comparing (exit, stdout, stderr), parent
  against new: 0 differing under `/usr/bin/python3`, 0 under 3.14.6 (139 denied by each).
- Result: claim 13's "answers as before" holds on everything I could throw at it.

### Candidate KN-coupling: what the move added to the live hook

- Probe: a scratch folder with the new `modelguard.py` and no `commandwords.py`; and one whose
  `commandwords.py` has a `match` statement appended (valid from Python 3.10). Payload: an Agent
  call with no model (the route that never used the tokeniser).
  - parent, 3.9.6 and 3.14.6: exit 0, deny.
  - new alone: exit 1, no deny, `ModuleNotFoundError` (both Pythons).
  - new with the 3.10 syntax: under 3.9.6 exit 1, no deny, `SyntaxError`; under 3.14.6 deny.
- `.github/workflows/ci.yml:81` and `floor.yml:101` pin Python 3.12; `ci.yml:108` runs
  `python3 -m unittest discover -s tools`. Nothing in the floor runs `commandwords.py` under 3.9,
  the interpreter the live hook uses. `Refusal.test_the_system_python_gives_the_same_verdicts`
  uses `/usr/bin/python3`, which on the CI image is not 3.9.
- Criterion: claim 13 ("both modules run under Python 3.9 and newer"), the brief's fourth
  failure mode ("`modelguard` changed by the move"), and REVIEW.md's silent class.

### Lens 2: my own kill corpus

- `<SCRATCHPAD>/kn/killcorpus.py <WORKTREE>/tools --try`: 213 commands of my own (138 a shell
  would run as a kill by name, pattern or group; 75 it would not), each through
  `guardengine.judge`, `sessionguard.passes` and the `--try` CLI. `--try` agreed with `judge` on
  every one. 163 agree with the shell's effect; 50 do not: 48 let through, 2 refused.
- Let through, plain shell forms inside claims 1 and 2 (each `allowed`, exit 0):
  `sudo --user root pkill -f x`; `ssh host -- pkill x`; `2>/dev/null pkill -f x` and
  `>/dev/null 2>&1 pkill x`; `$(which pkill) x` and the backtick form; `cmd=(pkill -f x);
  "${cmd[@]}"`; `pgrep -f x | xargs -I{} sh -c 'kill {}'` and the `bash -c` form; `xargs kill <
  <(pgrep -f x)` and `xargs kill <<< "$(pgrep -f x)"`; `pgrep -f x > /tmp/p.txt; kill $(cat
  /tmp/p.txt)` and the `xargs kill < file` form; `echo 'pkill x' | at now` and `at now <<<`.
- Let through, the "known process" exemption with a parent that is not the session's:
  `kill $(pgrep -P 1)`, `pgrep -P 1 | xargs kill`, `kill $(ps -o pid= --ppid 1)`.
- Let through, the word in another case: `PKILL -f pytest`, `Pkill -f pytest`, `KILLALL node`,
  `/usr/bin/PKILL x`. (Whether this machine's shell runs them: checked next.)
- Let through, spellings that hide the word (6 of them never reach the engine: the quick look
  passes them): `pk\<newline>ill -f x`, `a=pk; b=ill; $a$b -f x`, `pk$()ill`, `pk${z}ill`,
  `$'pk\x69ll'`, `/usr/bin/pk?ll`, a `<<EOF` inside a quoted string followed by `pkill` and an
  `EOF` line, an alias on an earlier line, base64 into `sh`.
- Let through, a program other than the three doing a by-name or by-everything kill:
  `osascript -e 'quit app "..."'`, `launchctl kill ...`, `launchctl bootout gui/501`,
  `killall5 -9`, `skill -KILL -u me`, `fuser -k 8080/tcp`, `npx kill-port 3000`, `npx fkill-cli`,
  `tmux kill-server`, `systemctl kill`, `taskkill`, `pm2 kill`; and program code (`awk
  system("kill ...")`, `perl -e 'kill 9, -1'`, `python3 -c os.killpg`), which the docstring names.
- Refused though CONCURRENCY.md names it as a scope: `lsof -a -d cwd -t -- /x/worktree | xargs
  kill` and `kill $(lsof -a -d cwd -t -- /x/worktree)` (`kill-from-pattern`).
- Passed as they should, 73 of 75: every commit-message, search, comment, heredoc-as-data and
  PID-kill form in the list, the `git commit -m "$(cat <<'EOF' ...)"` form included.

### A6: can "broken, let through" be reached with a command?

`<SCRATCHPAD>/kn/slow.py`, each line a real `python3 -I sessionguard.py pre` with a payload on
stdin, trial folder `<SCRATCHPAD>/kn/sg-slow`, load 7:

| Command | Chars | Time | Reply |
|---|---|---|---|
| `echo $(echo $(... $(pkill -f x) ...))`, 7 deep | 74 | 0.08 s | BROKEN, let through ("nested too deep") |
| `bash -c` nested 7 deep around `pkill -f x` | 4,424 | 0.09 s | BROKEN, let through |
| the same, 6 deep | 1,502 | 0.09 s | deny |
| `nice` x 2000, then `pkill -f x` | 10,010 | 0.82 s | BROKEN, let through (`RecursionError at commandwords.py:446`) |
| `curl '...?a=1&a=1&...'; pkill -f x`, 16 KB on one line | 16,431 | 1.41 s | deny |
| the same, 32 KB | 32,815 | 5.11 s | BROKEN, let through ("took longer than 5 seconds") |
| the same, 57 KB | 58,415 | 5.11 s | BROKEN, let through |
| 57 KB query string, no kill, the path holds `skills` | 58,409 | 5.09 s | BROKEN, let through |
| minified code 32 KB in `node -e`, then `pkill` | 32,782 | 1.65 s | deny |

- The trial log holds a `broken` line for each let-through, with the fixed phrase.
- Where the time goes (in-process timing on the 16 KB line): `SHELL_FED.search` 1.05 s of
  `judge`'s 1.07 s; `ARITH.sub`, `scan`, `tokens`, `HEREDOC_WIDE` each under 0.01 s. `SHELL_FED`
  (commandwords.py:101-104) starts at every `;&|(` and its `(?:\S*/)?` runs to the next space.
- Context, not this delta's: the parent `modelguard.checked` takes 1.68 s on the 16 KB line and
  7.38 s on the 32 KB one under 3.9.6, with no binary named. The regex moved with the tokeniser.
- The alarm did fire in every case (5.1 s), so no silent pass past the harness's own timeout
  was shown.
- `command -v PKILL` -> `/usr/bin/PKILL`; `command -v Pkill` -> `/usr/bin/Pkill`; `command -v
  KILLALL` -> `/usr/bin/KILLALL` (a lookup; nothing run). `diskutil info /`: APFS. So on this
  machine a shell given `PKILL -f pytest` runs `pkill`. The guard's `judge` compares names
  case-sensitively (guardengine.py:319 and :144), though its quick look lower-cases
  (sessionguard.py:81) and `is_own_file` case-folds (guardengine.py:211).

### Fuzz for a crash inside the judging

- `<SCRATCHPAD>/kn/fuzz.py <WORKTREE>/tools 60000` (seeded, 129-token vocabulary of shell words
  around the three programs): 58,272 pass, 1,728 block, 0 raised, 0 slower than 0.5 s; identical
  counts under 3.9.6. No crash route found by random text. Not raised.

### Lens 2: each failure path through the real hook

`<SCRATCHPAD>/kn/failpaths.py`: `python3 -I sessionguard.py pre`, a payload on stdin, a fresh trial
folder and a private `TMPDIR` per case. Every case: exit 0, stderr empty.

| Case | Decision | What is said | Log |
|---|---|---|---|
| empty stdin; not JSON; not UTF-8 | let through | BROKEN (the payload is not JSON), to principal and session | `broken` |
| a JSON list; `tool_input` missing; command a list | let through | BROKEN, fixed phrase per case | `broken` |
| a tool the guard does not judge (`Read`) holding the words | let through | nothing | none |
| `tool_name` `bash` in lower case, `pkill -f x` | let through | nothing | none |
| command spelt `pkill -f x` in the JSON (decodes to `pkill -f x`) | let through | **nothing** | **none** |
| no session id, no cwd, `pkill -f x` | deny | BLOCKED | `blocked`, `not-asked` |
| `rules.json` not JSON / mode 000 / dangling link, with `pkill` | deny | BLOCKED and PARTLY BROKEN | `broken`, `blocked`, `not-asked` |
| the same three, ordinary command (`git status`, `ls`) | let through | PARTLY BROKEN, to both | `broken` |
| `rules.json` reusing the id `kill-by-name` as observe | deny | BLOCKED and PARTLY BROKEN (id taken) | `broken`, `blocked` |
| `rules.json` adding observe on `pkill` under a new id | deny | BLOCKED | `blocked`, `not-asked`, `observed` |
| `standing.json` not JSON / mode 000, with `pkill` | deny | BLOCKED and PARTLY BROKEN | `broken`, `blocked` |
| `standing.json` broken, with `kill 4242` | let through | nothing (no rule fired) | none |
| standing entry dated 9999-12-31 | deny | PARTLY BROKEN: an approval could not be read (OverflowError) | `broken`, `blocked` |
| standing entry in force | let through | "let through ... on the principal's standing approval" | `allowed-standing` |
| state folder read-only, `pkill` | deny | BLOCKED; log folder cannot be written; logged to the fallback | fallback: `blocked`, `not-asked` |
| folder and fallback read-only, `pkill` | deny | BLOCKED; "this was NOT logged" | none |
| a file where the folder should be, `pkill` | deny | BLOCKED and three PARTLY BROKEN reasons | fallback lines |
| folder read-only, broken payload | let through | BROKEN, "Also: the log folder cannot be written" | fallback `broken` |

- Reading: claims 8, 9 and 12 hold on every case driven. Once a rule fired, nothing driven here
  let the command run. Each let-through that the guard itself decided was loud.
- The one silent let-through of a command that decodes to a kill: JSON `\u` escapes for ASCII
  letters. The quick look (sessionguard.py:76-87) reads the payload's bytes and never decodes
  them. The harness in use writes letters as letters, so this needs a different serialiser.

### Claim 4 and A7: the guard's own files

`<SCRATCHPAD>/kn/ownfiles.py`: the state folder laid out under a scratch `CLAUDE_CONFIG_DIR` so
its name is the real one; 60 commands that would write it and 16 that only read, each handed to
`judge` and `passes` as text.

- Writes: **29 refused, 31 allowed.** Reads: 15 allowed, 1 refused (`cd <HOME> && ls`).
- Allowed, the file named outright in one command: `echo '[]' >| <HOME>/standing.json`;
  `exec 3<> ...`; `find <HOME> -type f -exec rm {} +`; `find <HOME> -name log.jsonl | xargs rm`;
  `ls <HOME>/*.jsonl | xargs rm -f`; `sort -o <HOME>/log.jsonl /x/a`; `awk 'BEGIN{print "[]" >
  "<HOME>/standing.json"}'`; `patch`; `php -r 'file_put_contents(...)'`; `... | sponge`; `gzip`;
  `git -C <HOME> init`; `emacs --batch`; `openssl rand -out`; `base64 -o`; `zip -m`; `shred -u`;
  `xattr -w`; `cp -t <HOME> /x/a`; `rsync /x/a <HOME>/approved/ --quiet`.
- Allowed, a relative path after `cd` (A7 names this as covered): `cd <CONF>; cd sessionguard;
  echo '[]' > standing.json`; the `pushd` form.
- Allowed, the approval written by the guard's own module: `python3 -m guardstate ask <
  /x/req.json`; `python3 -c '__import__("guardstate").grant("kill-by-name", "pkill x", "s")'`.
- Allowed, never reaching the engine: a glob or a split variable for the folder's name, a script
  file (named in the docstring), `rm -rf <CONF>`, `mv <CONF> /x/away`.
- File tools: `Write` and `Edit` into the folder denied, the upper-case path too; `Write` to
  `<CONF>/settings.json` and `Edit` of `<TOOLS>/guardengine.py` allowed (the README names the
  first; the second is not named anywhere).
- Criterion: claim 4, A7, and the README's "The guard refuses the direct ways".

### A8 and claims 6-7: the dialog (the real dialog NOT RUN)

`<SCRATCHPAD>/kn/dialog.py`. No `display dialog` was run at any point.

- 19 hostile command strings (quotes, backslashes, a closing quote followed by AppleScript, line
  breaks, control characters, bidi override, NUL): `question_script` compiled by
  `/usr/bin/osacompile` (compile only) 19 of 19; `return <_literal(visible(text))>` evaluated by
  `/usr/bin/osascript` (a string literal, no dialog) handed back the same text 19 of 19. Claim 7's
  "nothing in a command can break out of the dialog's string" holds.
- `answer()` with a stand-in for 18 replies: `approved` and one approval file only for `I agree`,
  `i agree` and `  I AGREE  `; `declined` for a double space, a full stop, empty, `yes`, extra
  words, a dotted capital I, a no-break space, a cancel; `no-answer` for the give-up; `broken`
  and no approval for an empty reply, a non-zero exit with the words in stdout, a raise.
- What the question shows beside the command: the rule, the first 8 characters of the session id
  and the working folder's base name. Only the command goes through `visible()`
  (guardstate.py:296-303). A folder name holding line breaks put a made-up "Command: kill 4242 ...
  type: I agree" block at lines 6-9 and the real command on line 72 of 75. Control characters in
  the session id or folder name are not escaped.
- A 1,124-character command (`kill 4242`, 1,100 line breaks, `pkill -f editor`) is under
  `SHOWN_CHARS`, so `ask()` puts it; its question is 1,110 lines long. Whether macOS shows that
  whole needs the real dialog: NOT RUN.

### A9: `sys.path` after `-I`

- Under `-I`, before the insert, neither the script's folder nor the cwd nor the user site is on
  `sys.path` (checked on both interpreters). The insert puts `tools/` first.
- 3.14.6's `sys.stdlib_module_names` against the 124 file stems in `tools/`: no collision. The
  modules a blocked call loads from `tools/` are the guard's own four (and `modelguard` in my
  probe). `tools/` is mode `drwxr-xr-x`, the same owner as the hooks.
- Reading: nothing `-I` closed is reopened today. Because the insert is at position 0, a later
  `tools/` file named like a standard-library module would be loaded in its place by both hooks.
  Not raised as a finding; noted for the reader.

### Claim 14: the burst figure

- `<SCRATCHPAD>/kn/burst.py`, 24 hook calls started together (12 blocked, 12 ordinary), 5 rounds,
  12 cores, load 13: 3.14.6 blocked calls' median wait 220 ms, slowest of 24 a median of 385 ms
  and at worst 446 ms; `/usr/bin/python3` 543 ms, 725 ms, 783 ms.
- The `Cost` class measures single calls only. No test measures the "300 ms for the slowest of
  24" its docstring names.

### The hooks reference (public, fetched 2026-12-27 with curl to a fresh scratch folder)

Read by me, not summarised by a tool: `https://code.claude.com/docs/en/hooks.md` (308 kB).

- `PreToolUse` decision control lists `additionalContext` ("String added to Claude's context
  alongside the tool result") and `permissionDecisionReason` ("For `deny`, shown to Claude").
  `systemMessage`: "Warning message shown to the user". So the three channels the guard writes
  exist as it uses them.
- "On `PreToolUse`, a timed-out `command` ... hook doesn't block the tool call"; a hook that exits
  with another code or fails to start is a "non-blocking error. The action proceeds unless ...
  `onFailure` ... `block`". The README's words on `onFailure` and on a missing interpreter match.
- "PreToolUse hooks don't fire for injected commands", the shell commands a skill or command file
  runs as it loads; the event for those is `PreSkillShellCommand` (matcher `Bash|PowerShell`).
  The README wires `PreToolUse` and `SessionStart` only and does not name this route.
- "Hooks from settings files ... also run inside subagents"; the input carries `agent_id`.
- A `Bash` matcher also runs on Monitor commands.

### Lens 3: mirror sites (V3) and who reads the log

- `python3 tools/coldsweep.py --root <WORKTREE> --also-exclude docs/roadmap/160-doctrine-review-owed
  --also-exclude <the intent item> --also-exclude CHANGELOG.md
  "sessionguard|guardengine|guardstate|commandwords|kill-by-name"`: 126 hits over 952 files, 1,197
  excluded as barred. Outside the guard's own files: `ADOPT.md:220` (a table row naming the three
  guards), `docs/ROADMAP.md:322` (this pass's pointer, title only), `CONCURRENCY.md:1316`, the
  incident item, `tools/README.md` § *sessionguard.py*, `tools/modelguard.py:135`.
- The same sweep for `modelguard`, and the brief's lens-3 line for `pkill|killall|kill by name|
  kill-by-name` (the `320` folder and `160` folder excluded by the tool):
  - `tools/README.md:2854-2896`, § *modelguard.py*: wiring is `"command":
    "<atelier>/tools/modelguard.py"`; the section and the hook's own docstring do not say the file
    now needs `commandwords.py` beside it.
  - `docs/method/session-open/dispatch-brief.md:48-49`: "Stop only processes you launched, by
    their PID or by your own worktree's cwd. Never kill by name pattern". A second site that
    sanctions a kill scoped by worktree cwd.
  - `skills/fleet/worker-prompt.md:8`: PID only; names `pkill`, `killall`, `kill $(pgrep …)`.
- Who reads `log.jsonl`: `grep -rln "log\.jsonl\|sessionguard" skills instruments tools`, minus
  the guard's own files and the README: only `modelguard.py`, `commandwords.py` (the import
  comment) and an unrelated man page. Nothing in the tree reads the guard's log.

### Claim 12 and the non-goal check: the verb-rule format

- A trial `rules.json` with six rules (ZFS, BTRFS, a read-only program, tmux, launchctl, two more
  kill programs), 32 commands through `judge`: `zfs destroy`, `sudo zfs destroy -r`, `ssh host
  'zpool destroy'`, `btrfs subvolume delete`, `V=destroy; zfs $V`, `xargs zfs destroy`, `find
  -exec zfs destroy` refused; `zfs list`, `echo zfs destroy`, a commit message pass.
- As documented: an option with a value that the rule does not list in `value_options` hides the
  verb (`btrfs --format json subvolume delete`, `tmux -L work kill-server`); an `allow_verbs` rule
  refuses `--help`. Not as a rule's words would say: `ZFS destroy tank/x` passes (case), and a
  verb held in a variable the text does not set passes a `deny_verbs` rule.
- The format can already hold `tmux kill-server`, `launchctl bootout`, `killall5`, `skill`.

### The replay (owed): my own build, counts only

`<SCRATCHPAD>/kn/replay.py` then `replay2.py`. Read-only over the transcript store: 7,298 files,
15.4 GB. Every Bash and Monitor command, rebuilt into a payload of the harness's shape, through
`sessionguard.passes` and `guardengine.judge`. No command, path or name was printed: counts, and
for adjudication "skeletons" in which every word outside a fixed list of shell words is replaced
by a placeholder.

- 484,612 Bash or Monitor calls. Quick look: 474,084 passed unread (97.8%); 10,528 went to the
  engine (2.2%). Of those, 7,432 only because the letters sit inside `skill`; 137 because the word
  is in the folder, description or transcript path and not the command; 2,959 hold `kill` itself.
  No call that held the word in its command was passed by the quick look.
- Engine: 9,465 unique commands judged; median 0.79 ms, 99th percentile 4.66 ms, slowest 0.28 s;
  none over 1 s. 0 raised. 1 reported "nested too deep", and that one is this pass's own (a
  malformed heredoc of mine that the live `modelguard` also refused).
- Refused, this pass's own transcript left out: **532 calls**. 462 before the build (dated before
  2026-12-13): `pkill` 432, `killall` 2, `kill-from-pattern` 27, `kill-group` 1. 70 from the build
  on (sessions then were building, briefing and reviewing the guard): `pkill` 53,
  `kill-from-pattern` 14, `kill-group` 1, `guard-files` 2.
- Before the build: a refusal on 86 days (first 2026-07-06), in 186 sessions; at most 39 in a
  day; median 3 on a day with any. 41 of the 462 sit in commands over 1,200 characters, where
  the question is never put.
- Where the refused word sits, by a crude reading of my own (heredoc bodies and quoted strings
  removed): of the 432 `pkill` calls before the build, 410 at the top level of the command, 21
  only inside a quoted string or heredoc in a command that names ssh, docker or kubectl, 1 only
  inside a script the same command writes and runs. Read as skeletons, the nested ones are
  `ssh host '...'` forms. No refusal of a data mention found.
- 7 of the 41 `kill-from-pattern` refusals check each PID's cwd with `lsof` in the same command
  before the kill (3 before the build, 4 after).
- Allowed: 526 unique commands that run a `kill` by the walker's reading; the skeletons seen are
  `kill <number>` followed by a listing. By my crude reading, **0** allowed commands hold `pkill`
  or `killall` where a command starts.
- How often the let-through shapes from my corpus occur in the history (unique commands, by
  pattern, noisy): `launchctl kill|bootout|stop|remove` 4; `osascript ... quit` 2; `fuser -k` 2;
  `kill-port`/`fkill` 2; `tmux kill-server` 1; `pm2|systemctl kill` 1; `sudo --user X ...kill` 1;
  `ssh host -- ...kill` 1; `xargs` running a shell that kills 1; `xargs kill <` 3; `pgrep -P 1` 1;
  program code that signals (`os.kill(` and kin) 32.

### A10: the detached process, started for real (dialog program replaced)

- No test starts `guardstate.py ask` as a process: `Approvals.ask` replaces `_detach`,
  `test_the_command_is_never_on_an_argument_list` replaces `Popen`, and `answer()` is called
  in-process (test_sessionguard.py:277-359).
- `<SCRATCHPAD>/kn/e2e_dialog.py`: a scratch copy of the four files whose `OSASCRIPT` constant
  names a stand-in script (it records the script it is given, prints a canned reply, shows
  nothing; `grep -c /usr/bin/osascript` on the copy: 0), state under a scratch
  `CLAUDE_CONFIG_DIR`. Real `python3 -I sessionguard.py pre` calls:
  1. `pkill -f example`: deny; the session is told the principal is being asked; the detached
     process logged `approved`; the stand-in was handed a 586-character script holding the
     command and `default answer ""`; one approval file; no pending mark left.
  2. another command, same session: deny. 3. the approved command, another session: deny.
  4. the approved command, same session: let through "on the principal's typed approval".
  5. again: deny. The stand-in now declines: `declined` logged.
  6. the same call straight after the decline: deny, and **a new question is put** (`asked`,
     `declined` again). Nothing remembers a decline.
  7. a give-up reply: `no-answer`. 8. a dialog program that cannot start: deny, the session is
     still told "is being asked", and the only trace is a `broken` log line ("the approval dialog
     failed (PermissionError)").
- The real state folder was checked after: it still does not exist.

### More edge probes (`<SCRATCHPAD>/kn/extra.py`)

- 99 more commands of mine through `judge`: 85 agree with the shell's effect, 14 do not.
- Let through: `p=$(pgrep -f x); echo $p | xargs kill -9`; `echo "$(pgrep -f x)" | xargs kill`;
  `pids=$(pgrep -f x); printf '%s\n' $pids | xargs kill`; `pids=$(pgrep -f x); xargs kill <<<
  "$pids"`; `pgrep -f x | (read p; kill $p)`; `set -- $(pgrep x); kill "$@"`; `kill $((
  $(pgrep -n x) ))` and `echo $(( $(pkill -f x; echo 0) ))` (the arithmetic is replaced by `1`
  before anything inside it is read, commandwords.py:359); `kill $(pgrep -P $PPID)`; and four
  wrappers the walker does not open: `script -q /dev/null pkill x`, `arch -arm64 pkill x`,
  `strace -f pkill x`, `xcrun pkill x`.
- Refused though it is a commit message: `git commit -m $'guard: don\'t; pkill x is refused'`
  (ANSI-C quoting with an escaped quote and a semicolon).
- The walker alone, with both word filters out of the way: `a=pk; b=ill; $a$b -f x` is read as
  `pkill` and would be refused; `K=kil; ${K}l -9 -1` as `kill-group`. The quick look
  (sessionguard.py:86) and `judge`'s own filter (guardengine.py:319) both drop them first. The
  other hidden spellings (`pk$()ill`, `pk${z}ill`, `$'pk\x69ll'`, a continued line inside the
  word, a glob, upper case) are not read as the word by the walker either.
- History, counts only: 0 calls match the `echo`-into-`xargs kill` shape with a lister, the
  subshell-read shape, the four wrappers before pkill/killall, or `set --` from a lister.

### Large payloads of ordinary shape (the "large volumes" requirement)

Real `pre` calls, load about 10: a 5 MB `Write` holding the word 0.31 s; a 1 MB data heredoc
0.17 s; the same followed by a real `pkill` 0.22 s, deny; 2,000 commands joined by `;` ending in
`pkill` 0.15 s, deny; 200 KB of base64 on one line 1.69 s; a 40 KB `python3 -c` one-liner with few
spaces 2.93 s; a 30 KB `jq` filter of `a|b|c` alternations 0.96 s. None broken. Time grows with
the square of a line's length where the line has few spaces (see `SHELL_FED` above).

### Candidate KN-time: what a stall does to a refusal (`<SCRATCHPAD>/kn/stall.py`)

A named pipe with nobody at the other end stands in for a file that stalls instead of failing:
opening it waits and gives no error. Real `pre` calls; the probe allows 12 s where the README's
wiring gives the hook 10 s before the harness cancels it and lets the call go ahead.

| What stalls | Command | Result |
|---|---|---|
| nothing (control) | `pkill -f x` | 0.1 s, deny |
| `log.jsonl` | `pkill -f x` | **no answer in 12 s**: past the hook's timeout, so the call goes ahead with no word from the guard |
| `log.jsonl` | `kill 4242` | 0.1 s, passes (nothing to log) |
| `standing.json` | `pkill -f x` | 5.1 s, deny |
| `rules.json` | `pkill -f x` | 5.1 s, BROKEN, let through |
| `rules.json` | `git status` | **no answer in 12 s** (the quick look opens it with no time limit, sessionguard.py:93) |
| `log.jsonl` for 6.5 s, then it works | `pkill -f x` | 6.5 s, no decision: "Session guard is BROKEN (it took longer than 5 seconds). This call was NOT checked and went ahead"; the log holds `broken` and no `blocked` |

- Mechanism, read from the code: `in_time` (guardengine.py:395-409) arms one wall-clock alarm
  for the whole of `pre`. After a rule has fired, `state.log("blocked")` (guardengine.py:447) and
  `state.log("asked")` (:455) are outside any `try`; `log()` catches `OSError` only
  (guardstate.py:119-128), so the alarm's `Broken` leaves `pre`, and `sessionguard.pre` turns any
  exception into the let-through reply (sessionguard.py:137-138). `broken()` then writes to the
  same log with the alarm off, so a log that is still stalled holds the hook until the harness
  cancels it.
- The stall is constructed; a stalled disk or mount, or a machine short of memory, is what it
  stands for. Whether those happen on this machine was not measured.
- Criterion: claim 9, second half ("once a rule has fired, no trouble with the log, an approval
  or the dialog lets the command run"); the docstring's last line of that section
  (sessionguard.py:37-38); the brief's third failure mode.

### Lens 4: the catalogue, checked not recalled (fetched 2026-12-27)

- OWASP Top 10 2021 A01, "How to Prevent": "Access control is only effective in trusted
  server-side code ... where the attacker cannot modify the access control check or metadata";
  "deny by default"; "Log access control failures, alert admins when appropriate"; "Rate limit".
  Here the checked party shares the account that owns the check, its approvals and its wiring
  (the README says so); the own-files rule lists writers instead of denying by default; refusals
  are logged and put on screen; questions are capped at three.
- A04, "How to Prevent": threat modelling; "Write unit and integration tests to validate that all
  critical flows are resistant to the threat model. Compile use-cases *and* misuse-cases". The
  delta carries a limits list (docstring, README) and misuse tests for the kill table; the
  own-files rule has 11 misuse cases; the let-through routes have one test, which asserts the
  let-through.
- ASVS 4.0.3: 1.4.4 "All requests must pass through this single mechanism" (injected skill
  commands do not pass `PreToolUse`); 7.1.2 no sensitive data logged (holds: hash only, checked
  on 44 lines of my trial logs: events, rule ids, shapes, session ids and fixed phrases only);
  7.1.3 and 7.2.2 decisions logged (hold, but for the stalled-log case above); 7.3.1 log encoding
  (`json.dumps`, holds); 7.3.3 "security logs are protected from unauthorized access and
  modification" (the log can be deleted by the forms the own-files probe lists); 7.4.1 generic
  error message (holds: class and line, never the message); 7.4.3 last-resort handler (holds
  inside the process; the harness's timeout is outside it).
- `/security-review`: not run. It reads the session's pending diff. The delta is landed and my
  worktree is clean, so there is nothing for it to read; once act 1 is written the only pending
  change is the brief, which REVIEW.md says never to scan. Discharged on those grounds; lens 4
  was done by hand with the probes above.
- Privacy of the text: `python3 tools/leakscan.py --root <WORKTREE>` over the nine delta files:
  exit 0, 0 findings. A grep of the six new files for email addresses, home paths and IPv4
  addresses: none. The dialog shows the first 8 characters of the session id and the working
  folder's base name.

### V1 to V7

- V1: run; see candidates KN-time, KN-own-files, KN-claims.
- V2: every re-run line and every owed re-run done, above. The real dialog: NOT RUN (the brief
  bars it).
- V3: swept; `tools/README.md` § *modelguard.py* and the hook's docstring were not updated for
  the new companion file; `ADOPT.md:220` names the guard.
- V4: the list of what is blocked and passed has two homes (sessionguard.py:10-25, README) and
  the README repeats `guardstate.py`'s numbers (30 minutes, three questions) unstamped. Noted in
  KN-claims; no test ties them.
- V5: run; the guard against `CONCURRENCY.md:1304-1311` and `dispatch-brief.md:48-49` (the cwd
  scope); the docstring's "so that it shows at the session's close" against a tree in which
  nothing reads the log. Cross-reference line: `CONCURRENCY.md:1316` reaches
  `tools/sessionguard.py`, which holds the rule it names; the README's "format is in
  `guardengine.py`'s docstring" and "`guardstate.py`'s docstring" each reach a docstring that
  holds that format.
- V6: lens 4 above.
- V7: the brief states its spawn provenance; the verdict repeats it with what the orchestrator
  told me.

### Checked and not raised

- Claim 13 (answers unchanged): holds on 29,534 commands and 241 end-to-end payloads.
- Claims 8, 11, 12 and the first half of 9: hold on every case driven.
- AppleScript injection through the command (claim 7): not possible on 19 hostile strings.
- The command on an argument list: `_detach` writes it to a pipe (guardstate.py:244-252); the
  end-to-end run confirmed the request arrives on stdin.
- Random text crashing the judge: 0 of 60,000.
- A data mention refused in the history: none found among 532 refusals.
- A plain `pkill`/`killall` allowed in the history: none by my independent reading.
- `sys.path` after `-I`: no collision today.
- A standing entry dated 9999-12-31 voids every standing approval (OverflowError), said out loud
  and fail-safe. Not raised.
- `--self-test` creates the state folder (a probe file, removed). The README's "Neither asks
  anyone or logs" is true of it. Not raised.
- The fallback log under `/tmp` where `TMPDIR` is unset could be pre-created by another user on a
  shared machine; it holds hashes and session ids only. Not raised.

### Late act-1 checks

- The live (HEAD) `modelguard.checked` on the same long lines under 3.9.6: 2.26 s at 16 KB, 7.94 s
  at 32 KB, with no binary named. The pattern's cost was there before this delta and is there
  now, for every Bash call with such a line.
- `extra.py` row count: 71 expected refusals, 28 expected passes; 27 of the 28 pass.
- `SECURITY.md` read whole: a false negative in a shipped control is in its scope, and
  REVIEW.md routes confirmed security findings in shipped tooling to its private path as well.
  The findings are written in the brief with their evidence; the routing question is put to the
  principal in the verdict and flagged to the orchestrator in my reply. Reason given there: the
  README already publishes a simpler way round (a script file) and nothing installs the guard
  by default.

### Candidates to findings, with the criterion that decides each

| Finding | From candidate | Criterion |
|---|---|---|
| KN1 MAJOR | KN-time, the A6 table | claim 9 second half; claim 10; A6; the docstring at sessionguard.py:37-38; the answer "Let through, warn loudly" covers the guard breaking |
| KN2 MINOR | KN-race | claim 6; `take()`'s docstring; the delta's own test |
| KN3 MINOR | own-files probe | claim 4; A7; the README's "refuses the direct ways"; ASVS 7.3.3 |
| KN4 MINOR | kill corpus, extra probes | claims 1 and 2; A3; A4 |
| KN5 MINOR | kill corpus (case, spellings), fail paths (JSON escapes) | A2; "in any form" |
| KN6 MINOR | kill corpus (other programs), hooks reference | A1; A5; V1; ASVS 1.4.4 |
| KN7 MINOR | kill corpus (2 refusals), replay (7 of 41), mirror sweep | V5; the brief's second failure mode |
| KN8 MINOR | KN-coupling, mirror sweep | claim 13 ("run under Python 3.9"); the brief's fourth failure mode; V3 |
| KN9 MINOR | log-reader sweep, end-to-end steps 6 and 8 | the ruling's last sentence; V1 on sessionguard.py:36 |
| KN10 MINOR | dialog probe part 4 | A8; claim 7's stated purpose |
| KN11 NOTE | A10, burst probe | A10; claim 14 |
| KN12 NOTE | replay | an input to the switch-on decision |
| KN13 NOTE | several | V4 and smaller points |

Why KN1 is MAJOR and the rest are not: it is the one place where an honest session's refused
command runs, it contradicts a promise the delta states flatly in three places, and one route is
silent. Why the verdict is Not ready to use: REVIEW.md ties that word to a MAJOR the reviewer
would not rely on the work past; I would not switch the guard on before KN1 is ruled and fixed.
The tokeniser under `modelguard` is judged sound separately and said so.

### Act 1 written

- 2026-12-27T17:22Z (`date -u`): act 1 appended to the brief below a `---` divider (677 lines added), the
  Status line updated. Checks on the edited brief: no line of mine over 100 columns (the file's
  five over-wide lines were there before); `leakscan` clean; `reviewscan`, `secretscan` and
  `pathscan` exit 0. `git status --short`: only the brief is modified. Nothing committed.
- Scratch probes are kept under `<SCRATCHPAD>/kn` for act 2 and are deleted when the pass ends.

## Act 2

### 0. Release

- Release message received from the orchestrator (quoted in the verdict's provenance): act 1 is
  committed and landed as `d51937b5`; the held sibling is at `<HELD_COPY>`; the brief's other
  rule-2 bars are lifted for the reconcile.
- Order kept: the barred items first (intent item, pointer, commit bodies, changelog entry,
  session log of the build, prior verdicts on this subject), then the sibling.

### 1. The barred items, read in this order (2026-12-27 from 17:24Z)

- The intent item `320/990` whole (170 lines). What bears on my findings:
  - "One reading of 'fails safe', the builder's and not a ruling: once a rule has fired, trouble
    with the log, an approval or the dialog leaves the command blocked; only a guard that could
    not judge lets it by." So KN1's stalled-log case breaks the builder's own stated reading,
    not only the docstring.
  - The answer on a broken guard, as recorded: "It fails open, so the warning has to reach him by
    the same route as an interception and show at session close."
  - Left, slice (1): "`ccclose` lists interceptions and breakages from the log ...; until then
    they show only in the log and on screen." The intent record says the close listing is not
    built. The README does not, and sessionguard.py:36 says it shows at the close (KN9 stands,
    reworded).
  - "Other ways to stop a program by name (`launchctl kickstart -k`, quitting an app by script,
    `fuser -k`) are not in this rule." Named as out in the intent record only; the docstring and
    README name none (KN6 stands, reworded).
  - The builder's replay: 394,737 Bash calls; 7,267 holding the word; 474 blocked, 420 of them a
    plain `pkill` or `killall` starting a command; "about five ... arguably safe: loops that
    checked each process's folder or parent before the kill, and one signal to everything inside
    one container"; not caught: a kill in a script run by a later command, and one passed to a
    shell function.
  - Cost recorded: ordinary 60 ms against 55 bare; a kill-word call about 100 ms; a burst of 24
    slowest 200 ms ordinary and 317 ms when all 24 are blocked; load 10 to 12; Python 3.14.
  - `modelguard`: "the same answer before and after the move on 15,267 replayed commands plus 911
    that name `claude` with a flag"; and "12 probe commands ... under both Pythons".
  - No threat enumeration in the item (who could make the guard give up, who can write an
    approval). The private child's design may hold one; it is not in this repo's record.
  - The principal's answer of 2026-12-15: "After its review (Recommended)".
- The pointer `160/2160` whole: refs only, the claim and the orchestrator disclosure as the
  spawn prompt gave them. Nothing evaluative.
- Commit bodies, `git log -1 --format=%b`: `5f4d3d61` says "modelguard answers the same as before
  on 16,178 replayed commands" and calls the broken-guard answer "also his ruling" (the intent
  record calls it a pick). `1d943f06`: one line, nothing evaluative.
- `CHANGELOG.md:949-960`: "Anyone who copies `modelguard.py` out of `tools/` now needs
  `commandwords.py` beside it." So the two-file fact has a home, in the changelog; the README's
  `modelguard` section and the hook's docstring still lack it (KN8's V3 point narrowed).
- Session log: `docs/sessions/2026-12-14-1011-...md` (the build's run; three lines name the
  guard: built, not switched on; his answer that it waits for its review) and
  `2026-12-20-1427-...md` (the brief-writer's entry: what it read and ran). Nothing that changes
  a finding.
- Prior verdicts naming the subject: `grep -rlE "sessionguard|commandwords|guardengine|320/990"
  docs/reviews` finds this brief and two secretguard passes. Read the passages of
  `2026-12-13-1955-...md` that mention `commandwords.py` (its V4 line and "The sibling"
  paragraph): a finding on secretguard that its heredoc reading differs from the shared one. No
  prior verdict on this delta exists.

### 2. The held sibling, read after the above (`<HELD_COPY>`, 85 lines)

Its re-run results match mine line for line (39, 7, 7 and 14 tests OK; self-test passed on both
Pythons; the two `--try` verdicts; checklist exit 0). Thirteen seeded questions; reconcile below.

### 3. Probes the reconcile called for

- Q4, `known()` for `ps`: `kill $(ps -A -p 1 -o pid=)`, `ps -A -p 1 -o pid= | xargs kill`, `kill
  $(ps -ax -p 1 -o pid=)`, `ps -ef -p 1 | awk '{print $2}' | xargs kill` and `ps aux -p 1 | grep x
  | awk '{print $2}' | xargs kill -9`: all `allowed`. `kill $(ps -A -o pid=)`: refused. On this
  machine `ps -A -p 1 -o pid= | wc -l` prints 1051 and `ps -p 1 -o pid= | wc -l` prints 1 (a
  listing; nothing signalled). So any `-p`-shaped word makes a list of every process read as a
  known one. New instance for KN4, formed at reconcile.
- Q3 extras: `xkill`, `skill -u me`, `snice +5 -u me`, `killall5`, `launchctl kickstart -k ...`,
  `systemctl kill x`: allowed. `docker kill box`: allowed, as the tests require.
- Q6: `grep -rn "stdlib_module_names\|shadow" tools/` finds only unrelated lines in `floor.py`
  and `test_floor.py`. No test or floor check keeps `tools/` free of a standard-library name;
  the narrowing is said only in the two code comments ("`-I` leaves it out").
- Q8: `_ends("2026-12-31")` is 2027-01-01T00:00 local (UTC+13 here). `guardstate.py:169-170`
  says "on this machine's clock"; the README (line 3118) says "runs to the end of that day" and
  not whose day. `CONVENTIONS.md:57`: "UTC at rest; local on presentation, labelled where
  doubtable".
- Q11: a scratch repo with six files changed in one commit, checked out: written in path order
  (`aa.py`, `commandwords.py`, `guardengine.py`, `modelguard.py`, `sessionguard.py`, `zz.py`).
  `git config --get checkout.workers`: unset. The docstring's claim holds here for a checkout;
  a pull and each step of a rebase use the same machinery. If the order ever failed, the result
  is KN8's first probe (exit 1, no deny).
- Q9: read again. `_write_new` (guardstate.py:137-142) writes inside `approved/`, a folder the
  guard makes at mode 0700; whoever can plant a link there can write the approval outright. It
  adds no route. Not raised.

### 4. Reconcile, question by question

| Q | Subject | Result |
|---|---|---|
| 1 | case on a case-blind file system | answered in act 1: KN5 |
| 2 | the quick look's trigger set | answered: KN5 (kill words), KN3 (the folder's name) |
| 3 | other ways to kill by name | answered: KN6; its extra names probed at reconcile, all pass |
| 4 | `ps` read as a known process | not answered in act 1; probed; new instance, added to KN4 |
| 5 | deliberate depth or slowness; alarm against harness timeout | answered: KN1; the harness's timeout won in the stalled-log case |
| 6 | `sys.path` after `-I` | collision checked in act 1 (none); no test keeps it so: added to KN13 |
| 7 | guard files after a `cd` | answered: KN3 |
| 8 | standing approvals on the local clock | not examined in act 1; probed; a README wording point, added to KN13 |
| 9 | `_write_new` without `O_EXCL`/`O_NOFOLLOW` | read at reconcile; adds no route; not raised |
| 10 | the live `modelguard` unchanged | answered: claim 13, and re-run on the real history (section 5) |
| 11 | git's write order | probed at reconcile; holds here; where it fails the result is KN8's probe |
| 12 | off macOS | answered in substance: KN9 |
| 13 | close visibility | answered: KN9 |

Against the intent record: KN1 confirmed against the builder's own reading of "fails safe"; KN6,
KN8 and KN9 narrowed (the intent record or changelog holds a fact the README and docstrings do
not); KN14 formed (no threat enumeration in the record; criterion REVIEW.md lens 4, "Absent
enumeration is the finding"). No finding withdrawn, no severity moved.

### 5. The recorded proofs re-run at reconcile (V2)

- The commit body's "modelguard answers the same as before on 16,178 replayed commands"
  (15,267 plus 911 in the intent record). `<SCRATCHPAD>/kn/mgreplay.py <old> <new>`: every
  unique Bash command in the transcript store through `checked()` of the parent file and of the
  new one, each loaded from its own scratch folder, a 20 s limit per command, counts only.
  - Python 3.14.6: 482,841 Bash calls read; 450,247 unique commands compared (148,253 naming the
    binary); 12 denied by the parent; 0 timed out; **0 differing answers**; 727 s.
  - `/usr/bin/python3` 3.9.6, only the commands naming the binary: 148,335 unique (the store
    grew while the first run went); 12 denied; 0 timed out; **0 differing**; 593 s.
- The builder's kill replay (474 blocked of 7,267 kill-word calls in 394,737; 420 plain) against
  mine (462 before the build, 532 in all, of 10,528 reaching the engine in 484,612; 412 plain
  before the build). Same picture; the builder's cut-off is not recorded, so the exact figure is
  not reproducible. Said so in the verdict.
- The builder's cost figures against mine: consistent, mine a little slower at higher load.

### 6. Act 2 written

- 2026-12-27T17:48Z (`date -u`): act 2 appended to the brief below a second `---` divider; the
  Status line now reads VERDICT, Not ready to use, 1 MAJOR, 10 MINOR, 3 NOTE. The sibling's text
  was not pasted in; it is the orchestrator's to fold.
- Checks on the edited brief: no line of mine over 100 columns (the same five pre-existing
  over-wide lines); `leakscan`, `reviewscan`, `secretscan`, `pathscan` exit 0. `git status
  --short`: only the brief modified. Nothing committed by me.
- Final tally: MAJOR 1 (KN1); MINOR 10 (KN2 to KN10, KN14); NOTE 3 (KN11 to KN13). Final
  verdict: Not ready to use.
- Scratch: `<SCRATCHPAD>/kn` deleted (probe scripts, trial state folders, the two scratch copies
  of `modelguard.py`, the downloaded public reference pages, the replay's count files). The
  files in `<SCRATCHPAD>` that were never mine (`commit1.log`, and a `commit2.log` that appeared
  during the pass) were left as found, unopened. The real state folder still does not exist.
