# Cold review — `secretguard`, `deadhook`, `stashscan`, `treeline` and `pins.py --floor` (`160/1620`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by a subagent worker (Opus 5.5) of headless brief-writer 8a554ca5
for the 2026-11-30 drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1620-rule-4-cold-pass-queued-secretguard-deadhook-stashscan-treeline-pins-floor.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4. A hook that denies Bash
commands, a hook that speaks at session open, a line every floor run prints and a verdict mode a
child runs on itself are rules that govern future agent behaviour, so they are doctrine by
function (rule 3).
**Tier:** the principal-named review tier (currently Fable), checked at selection by whoever takes
the pass. A session that cannot run on it stops (rule 4).
**Drain priority: low (principal, 2026-11-18)**, as the item records.
**Size of this pass:** medium: about 1,100 lines of new tool code, 1,000 lines of tests, one
13-line floor change, a 105-line mode on `pins.py`, and README, manual-style and changelog text, in
four commits.

## Why it earns a review

Every one of these is a check whose quiet or green output is read as "safe", which is the
silent-failure class `REVIEW.md` names first.

- **`secretguard`** is wired user-level as a `PreToolUse` hook on every Bash command on this
  machine. Its worst failure is a command that prints a secret file and is allowed, while every
  session believes the hook has made the reflex `cat` impossible; the second worst is a guard so
  noisy on ordinary work that it is switched off.
- **`deadhook --status`** answers "are my commits being scanned?" and is the proof step of
  `/atelier:repo hook`. Its worst failure is "all set: commits here are scanned" when they are not.
- **`stashscan`** is wired at session open. Its worst failure is silence over a peer's stash that a
  later bare `git stash pop` restores over current work.
- **`treeline`** exists to catch a check that read the wrong tree. Its worst failure is the right
  answer in every ordinary run and the wrong one in the drifted case, or a floor run that crashes
  where it used to pass.
- **`pins.py --floor`** replaces two children's own floor-verbatim verifiers. Its worst failure is
  `verbatim` (exit 0) for a copy that differs from what the child is meant to carry.

The tests are the author's, written with the code; the floor does not run any of these tools on
itself except the tree line; and normal use sees only the quiet case, so a false allow or a false
"all set" would not surface on its own.

## Spawn provenance

- **Author of the work under review:** session `84b7932e` (Opus 5.5, principal-opened,
  2026-11-18 UTC) and the workers it dispatched, which wrote the code (per the item). It queued
  this pass and neither takes nor briefs it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, started 2026-11-29 UTC by the principal's review drain to write briefs for owed
  passes. Neither the worker nor `8a554ca5` wrote any of this delta. **Off-tier for review,
  disclosed: the brief-writer forms no finding and writes no severity**, and stops after writing.
  It ran no review and used no Fable model.
- **Barred from running this pass:** session `8a554ca5` and its workers (whoever writes a brief does
  not run it), and session `84b7932e` with everything it started.
- **Contact, disclosed (rule 4):** the worker's only instructions came from `8a554ca5`: the item
  numbers, the order, the rules of the brief-writing run, and one provenance correction (how to name
  the worker in this section). They carried no framing of the work. No contact with the author
  session or its workers.
- **Who reviews:** a fresh session on the review tier, started for this pass by a session that
  passes rule 4's criterion. An orchestrator may hold the context partition and commit the records
  off-tier, only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch brief; `REVIEW.md` rules 1–4 and the standing checklist; the brief skill; two prior briefs
  for house form (brief halves only); the item `160/1620` whole; the intent record `450/010` whole,
  **including its progress notes** (the author's account of each row); the delta read with
  `git show --format=` (stat and diff, no message body) and the tools at HEAD; commit subjects
  through `git log`; a handful of `secretguard --try` probes with defaults only; the results of
  the re-run lines below; the names of the hooks wired in the user-level settings. It did **not** open any prior verdict, the session
  log, or any delta commit's message body. Its harness also loaded user-level and repo instruction
  files, which hold private context this brief does not carry. Everything evaluative it formed is in
  the held sibling.

## The acceptance test

No record the brief-writer read carries a ruling of the principal's on these designs beyond his
picks to build them and to switch `secretguard` on (*"Switch it on (Recommended)"*, recorded on
`450/010`). Judge each tool against its own module docstring and `tools/README.md` section, against
`docs/method/GUARDS.md` (a guard's output must not claim more coverage than it has; the coverage and
tree lines), `docs/method/CONCURRENCY.md` § *Integration hygiene* and the recovery sweep's table
(for `stashscan`), and `REVIEW.md` V1 applied to each tool's output as much as to prose.

## What the work is

All on `main`, 2026-11-18:

- **`262658e0`** — `pins: add --floor, a child's own floor-copy verdict, offline`
- **`cdfadc75`** — `tools: home secretguard and deadhook, generalised from a child repo`
- **`ef4972e6`** — `tools: warn on old shared-stash residue, and name the tree a check read`
- **`603378f4`** — `tools/README: remove conflict markers a landing left between two sections`

Delta paths: `tools/secretguard.py`, `tools/test_secretguard.py`, `tools/deadhook.py`,
`tools/test_deadhook.py`, `commands/install-hook.md` (since moved to `skills/repo/hook.md` by
`0c67dc0f`), `tools/stashscan.py`, `tools/test_stashscan.py`, `tools/treeline.py`,
`tools/test_treeline.py`, `tools/floor.py`, `tools/pins.py`, `tools/test_pins.py`,
`docs/method/CONCURRENCY.md`, `docs/method/GUARDS.md`, `tools/README.md`, `CHANGELOG.md`.

First confirm the tree holds the delta, then read each commit body-free:

```
for c in 262658e0 cdfadc75 ef4972e6 603378f4; do git merge-base --is-ancestor $c HEAD; echo "$c $?"; done
python3 tools/coldsweep.py --root . --commit 262658e0
python3 tools/coldsweep.py --root . --commit cdfadc75
python3 tools/coldsweep.py --root . --commit ef4972e6
python3 tools/coldsweep.py --root . --commit 603378f4
```

Each must print `0` before any reading starts. Plain `git show` is barred: it prints the message
body (the author's account) before the diff, and reading is atomic (rule 1). With no `--path`,
`coldsweep` leaves the board store out; `262658e0` also edits the board index and the child-filed
item `320/160`, which are barred until phase 2 (below).

Then see what has landed on the delta's paths since, and read anything new the same way, only as
far as it bears on this delta at HEAD. When this brief was written, at `78bf586e`: nothing on
`secretguard.py`, `stashscan.py` or `treeline.py`; `10b32435` on `deadhook.py`; `734930ef` on
`pins.py`; `0c67dc0f` moved the command file; several on `floor.py`.

```
git log --format='%h %ad %s' --date=short 603378f4..HEAD -- tools/secretguard.py tools/deadhook.py \
  tools/stashscan.py tools/treeline.py tools/pins.py tools/floor.py skills/repo/hook.md
```

**Machine-local surface no other review will catch:** `secretguard` is wired as a user-level
`PreToolUse` hook (matcher `Bash`) and `stashscan --hook` as a user-level `SessionStart` hook
(matcher `startup|resume`) in the user-level Claude Code settings. Read that wiring read-only, say
which checkout's copy each command runs and with what interpreter, and quote it in the verdict with
every home path replaced by a placeholder. A user-level `secretguard-paths` file may exist; if you
read it, report its shape by count only (entries, readers, reveal flags), never its paths.

## The claims the delta makes

Extracted from the delta's docstrings, README and changelog, not evaluated here. They are the
author's claims to test, not settled scope. Name your own load-bearing assumptions first (lens 1).

**`secretguard`**
1. A printing verb (the listed set) whose stage names a secret path is refused, "anywhere in that
   stage's text", so a nested `ssh h 'sudo cat x'` or `bash -c "cat x"` is judged too.
2. Deliberately allowed: a read inside `$( )`, "which feeds a value to a program and does not print
   it"; output piped into a digest or count; `grep`/`rg` with `-c`/`-l`/`-q` and `sed -i`; `ls`,
   `stat`; heredoc bodies, "which are data … not commands"; a stage that runs a configured masked
   reader, judged on the stage's own program.
3. A configured reveal flag into a listed sink, or with stdout redirected, is refused.
4. "A seatbelt, not a wall": a determined `python -c` is not caught; the point is the reflex `cat`.
5. Secret paths come from config, never typed into the file; three sources merged (built-in
   defaults, a user file, a repo file found by walking up from the payload's `cwd`); the repo file
   is "safe to commit"; `defaults: off` in either file drops the built-in set; the repo's pointer
   wins.
6. A deny is the documented `PreToolUse` JSON, "which Claude Code honours in every permission mode,
   bypass included"; it never blocks on a malformed payload or unreadable config.

**`deadhook`**
7. The check exits 1 while a non-sample floor hook sits in the default hooks directory and
   `core.hooksPath` points elsewhere; `*.sample` files are ignored; non-floor dead hooks fail
   nothing.
8. `--status` says which directory git runs, whether its `pre-commit` is present and executable,
   whether the hook will find atelier's scanners (resolved "as atelier's pre-commit hook does"), and
   prints "all set: commits here are scanned" only when that holds; read-only.
9. Worktrees: a shared absolute `core.hooksPath` is reported, and this tree's copy compared byte for
   byte, as a warning, never a failure.

**`stashscan`**
10. An entry whose stash commit's committer date is before the machine's local calendar day is
    residue; only `rev-parse` and `stash list` run; it never mutates; a git failure inside a
    checkout is "no result", never silence; the hook never blocks.
11. Not a floor check, by design (CI's stack is empty; a peer's live stash would nag commits).

**`treeline`**
12. The root printed is the one the check read, "never `os.getcwd()` behind the caller's back"; it
    "never raises and never gates"; the floor prints it, informational, never an exit.

**`pins.py --floor`**
13. Exit 0 only when every copy is word for word the floor at its own pin; 1 for drift, unstamped,
    malformed or a skip marker; 2 for every "no answer" case, "never a pass"; offline, no fetch; the
    `COPY_BLOCKS_FROM` date does not apply.
14. It answers the question the two children's own verifiers answered, so they can be retired for it
    (the item's child follow-ups).

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** the other `450/010` rows and their passes (`160/1610`, `160/1450`), except as they
bear on this delta at HEAD; the later `floor.py` and `pins.py` changes beyond how they meet this
delta; each child's own copy of these tools (child repos are read-only and reported by count only).
The decision not to wire `deadhook` into the floor, and `stashscan`'s decision not to be a floor
check, are **in scope**.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   a text pattern match the right shape for `secretguard`, and does its allow-list (claim 2) keep
   the seatbelt it claims to be? Is "older than today" the right question for a shared stash stack?
   Is "an executable `pre-commit` plus a found `floor.py`" enough to say commits are scanned? Is a
   comparison against the child's own pin the verdict a child needs from its verifier?
2. **Correctness & quality.** Re-drive claims 1–14 by probe, not by reading. For `secretguard`, use
   `--try` with `SECRETGUARD_PATHS` pointed at a scratch file and a scratch `cwd`, so no user or
   repo config steers the result; build your own command corpus. For `deadhook` and `stashscan`,
   build scratch repositories and worktrees under your scratchpad. Record each overclaim against the
   text that makes it, including any claim no test pins.
3. **Completeness / harvest.** Every surface that states these tools' contracts (docstrings,
   `tools/README.md`, `skills/repo/hook.md`, `CHANGELOG.md`, `GUARDS.md`, `CONCURRENCY.md`) agrees
   (V3, V5); one home for each contract (V4). Mutate scratch copies of the tools to find tests that
   stay green on a broken tool. Whether what the children's verifiers and hooks did that these do
   not is named anywhere.
4. **Security & privacy**, mandatory. At design altitude: what a guard on every Bash command and a
   hook at every session open expose, over-collect or leak by weakness of design (a refusal message
   that echoes a secret path; a session-open message that quotes stash subjects into the model's
   context; a committed repo config, found by walking up from `cwd`, that can widen exemptions or
   drop the user's defaults). At code altitude: command-text parsing as an injection surface,
   fail-open paths, and the trust placed in the payload's `cwd`, checked against an open catalogue
   (OWASP ASVS V5 input handling and V14 configuration, or CWE). Aim `/security-review` at the code
   only from a clean tree, as *House rules* says; weigh a clean pass over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Falsifiable; damage each with a probe or confirm it by re-driving it.

- A1. No command of the reflex kind (one shell line a session would type to see a secret file)
  prints a default-secret file and is allowed by `secretguard`.
- A2. Every allow in claim 2 is scoped to the stage it excuses, never to the whole command line.
- A3. Nothing a cloned repository commits can lower the protection the user-level config gives.
- A4. `deadhook --status` never prints "all set" on a clone whose commits would not run atelier's
  scanners.
- A5. `stashscan` reports every entry on the shared stack that a session at open should not pop.
- A6. Adding the tree line cannot turn a floor run that used to pass into a crash or a non-zero
  exit, in atelier or in a child that runs a copied or pinned floor.
- A7. `pins.py --floor` exits 0 only on a copy that is the floor text the child is held to.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at `78bf586e`, from the
worktree root (the unit tests from `tools/`), single-process under `nice`; its observed results:

```
cd tools && nice -n 10 python3 -m unittest test_secretguard    # Ran 18 tests, OK
cd tools && nice -n 10 python3 -m unittest test_deadhook       # Ran 26 tests, OK
cd tools && nice -n 10 python3 -m unittest test_stashscan      # Ran 14 tests, OK
cd tools && nice -n 10 python3 -m unittest test_treeline       # Ran 10 tests, OK
cd tools && nice -n 10 python3 -m unittest test_pins           # Ran 43 tests, OK (about 330 s)
nice -n 10 python3 tools/stashscan.py --selftest               # "selftest OK — stashscan", exit 0
nice -n 10 python3 tools/pins.py --selftest                    # "selftest OK"
nice -n 10 python3 tools/deadhook.py --status; echo $?         # "all set: commits here are scanned", 0
nice -n 10 python3 tools/treeline.py; echo $?                  # one "tree <WORKTREE> · detached@78bf586e · worktree" line, 0
```

Check `uptime` first (load average was about 11 when these ran: other passes share this machine),
run one heavy line at a time, and read exit codes explicitly. `test_pins` prints fixture output on
stderr; read its `Ran`/`OK` lines.

**The live proofs the record asserts.** The intent record says the two children's copies read
`identical` under `pins.py --floor`. The brief-writer did not re-run it. Re-run
`pins.py --floor --child <child>` read-only against each child that carries the floor copy, if your
machine holds them, and report by count only (how many, which verdicts), never by name or path.
Whether the hook denies at all: a `secretguard --try` of a command against a scratch secret
file is enough; do not print a real secret file to prove the hook fires.

## House rules for this run

- **Live systems:** read-only reads of live systems as needed; no live writes. A check that needs a
  write is marked NOT RUN, with why. No push, no write to GitHub, no network service changed.
- **Never print a secret** or any personal data. Never `cat` a real secret file to test the guard,
  even expecting a deny: the hook may allow it, which is what you are testing. Use scratch files
  with dummy contents under your scratchpad, deleted when you finish.
- **Never mutate the shared stash stack** of any real checkout: `stashscan` probes use scratch
  repositories only. Never edit the user-level settings or any hook wiring.
- Name your own review worktree in the verdict (as a placeholder). It is read-only to you except for
  THIS file. Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Child repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by bare
  name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- `/security-review` reads the session's pending diff, not this delta. Aim it at the code by
  reproducing the diff in a scratch clone, or discharge it by grounds and do the code-altitude read
  by hand, never with this brief or its sibling dirty.
- This pass is pending while you run it: anything you write to a commit subject before phase 2
  names the sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether it
  is *reproduced* or a *risk*.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever your
spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway, disclose what.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, every prior verdict in `docs/reviews/`, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's item included), the delta
commits' message bodies, and beyond their first line:

- `docs/roadmap/450-one-home-and-one-command-prefix-mike-commissioned/010-one-command-prefix-and-the-homing-sweep.md`
  (the intent record; its progress notes carry the author's account of each row and the child
  follow-ups)
- `docs/roadmap/320-child-filed-findings-via-pointing-up/160-stampscan-cannot-stamp-across-a-repo-boundary.md`
  (edited by `262658e0`; it carries the account of why `--floor` was built and closes the finding)

The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a title.

**This brief's held-back sibling is not in the tree.** Whoever orchestrates the pass holds it
outside the repo and every worktree, and releases it to you only after your act 1 is committed; by
count it holds 14 questions and 6 facts. Never look for it in git history, other checkouts,
scratchpads or temporary directories. Run by hand with no orchestrator, you open it yourself, as a
deliberate second act, after act 1 is committed, and disclose when.

The delta's own docstrings, comments, README sections, skill text and `CHANGELOG.md` entries carry
the author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/450-one-home-and-one-command-prefix-mike-commissioned/010-one-command-prefix-and-the-homing-sweep.md \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/160-stampscan-cannot-stamp-across-a-repo-boundary.md \
  "secretguard|deadhook|stashscan|treeline|--floor"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A7 and the
re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you
were spawned, your tier, any orchestrator with its spawn prompt and release message quoted with
paths replaced by placeholders, what you read, the UTC day), per-lens answers, V1–V7 each answered or
discharged with grounds, each load-bearing assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `SG`:
`SG1`, `SG2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. **Record your
method beside them** (`REVIEW.md` § *The lifecycle*): what you examined, in what order, for which
check, what you left out and why; every check with its exact command or file and line and its
result; for every finding and non-finding, the evidence and the criterion that decides it. Then
STOP: act 1 is committed, unrevised, **before** the sibling is opened. Edit no other file.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the delta commits' bodies;
append `### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions
and the author's account, any finding formed at reconcile marked as such, and the overall line
restated. Never revise act-1 text. Then fold the sibling in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.
