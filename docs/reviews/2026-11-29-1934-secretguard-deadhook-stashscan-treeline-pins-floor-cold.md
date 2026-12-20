# Cold review — `secretguard`, `deadhook`, `stashscan`, `treeline` and `pins.py --floor` (`160/1620`)

**Status: ACT 1 SAVED 2026-12-20 UTC — verdict below: Not ready to use (2 MAJOR, 6 MODERATE,
9 minor, 5 notes). Act 2 (reconcile against the held sibling) is pending.**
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

---

# Verdict — act 1 (2026-12-20 UTC)

**Overall: Not ready to use** (in this brief's older words, FAIL) — **2 MAJOR, 6 MODERATE, 9 minor,
5 notes** (22 findings, `SG1`–`SG22`). The verdict judges the work, not the review: the pass ran in
full and nothing is NOT DONE beyond the four live checks named under *What I left out*.

What that means, tool by tool, because the five are not equally affected:

| Tool | Reviewer's word | Why |
|---|---|---|
| `secretguard` | Not to be relied on for "the reflex read is refused" | `SG1` (MAJOR): one `\| wc` anywhere in a command allows every read in it. `SG3`, `SG4`: common one-line reads pass. `SG5`: a repo file, or the session itself, can switch it off. It does refuse the plain forms, live, in bypass mode, so it is better on than off |
| `deadhook --status` | Not to be relied on for "all set" | `SG2` (MAJOR): it says commits are scanned when nothing scans them. The dead-hook check itself (plain `deadhook`) is sound |
| `stashscan` | Sound with findings | It does what its text says. `SG7`: what it says is narrower than the hazard it names, and the hook is silent on the entries most likely to be a live peer's |
| `treeline` + floor line | Sound with findings | `A6` held on every axis probed. `SG15` minor |
| `pins.py --floor` | Sound with findings | `A7` held for all text outside the fills. `SG16`, `SG17` minor; `SG8` test gaps |

Every finding is the principal's to decide (rule 3). Nothing was applied. Counsel is labelled as
counsel and sits beneath each finding.

## Provenance (rule 4, V7)

- **Reviewer:** a fresh subagent session running as **`claude-fable-5-2`** (Fable 5.2), the id the
  harness reports for this session. Tier: Fable, checked at selection by the drain.
- **Spawned by:** the per-pass orchestrator, headless Opus 5.5 session `9dc87997` (off-tier), which
  was started for this pass by drain session `ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3`. The
  orchestrator holds the context partition and commits the records; by its own spawn prompt it forms
  no finding and writes no severity. Neither wrote the brief or the delta.
- **Barred-set choice:** the orchestrator took the brief's barred set as written (session `8a554ca5`
  and its workers; session `84b7932e` and everything it started) and checked that neither it nor
  the drain session is in it. I was not started or instructed by a barred session.
- **Approval:** the spawn prompt records that the principal approved this pass as part of his review
  drain, ordered Sun 2026-12-20 about 23:30 NZDT and widened about 00:10 NZDT on 2026-12-21.
- **Contact:** none with the author, the brief-writer or any other session. The only message
  received in act 1 is the spawn prompt below. No release or resume message has arrived yet.
- **Review worktree:** `<WORKTREE>`, detached at `00d6dd60`, clean when I started and until this
  file was written. Review day: 2026-12-20 UTC.
- **The partition:** the held-back sibling was not in the tree and I did not look for it. The
  orchestrator's own scratch files (`commit1.log`, `pull1.log`, `push1.log`) sat in the scratchpad
  directory the harness handed me; I did not open them.

**The spawn prompt, verbatim.** Each absolute path is replaced by a named placeholder
(`<WORKTREE>`, `<REVIEW_LOG>`); nothing else is changed.

```text
You are the cold reviewer for atelier board item `160/1620` (rule-4 code cold pass on `secretguard`, `deadhook`, `stashscan`, `treeline` and `pins.py --floor`).

WHO YOU ARE AND WHERE
- Worktree: `<WORKTREE>` (a fresh worktree of atelier from the mainline). Use absolute paths and `git -C "<WORKTREE>"` everywhere; never `cd`. Double-quote every path you put in a shell command. Where the brief says "from the worktree root" or "cd tools", use `git -C`, absolute paths, or a subshell form such as `(cd "<abs>/tools" && ...)` only if a test genuinely needs its cwd; otherwise pass absolute paths.
- Brief: `<WORKTREE>/docs/reviews/2026-11-29-1934-secretguard-deadhook-stashscan-treeline-pins-floor-cold.md`. Read it in full first and follow it, with `docs/method/REVIEW.md` for the verdict shape (rules 1–4, the standing checklist V1–V7, the lifecycle).

START-UP READING
- Skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read order says: the log is on the barred list (REVIEW.md rule 2), and the brief says so too. Honour every other bar in the brief's "Deferred reading" section. If you meet barred material anyway, disclose what.

PROVENANCE (put this in the verdict's provenance)
- Review tier: Fable, checked at selection by the drain.
- You were spawned by the per-pass orchestrator, headless Opus 5.5 session 9dc87997 (off-tier), which was started for this pass by drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3. The orchestrator holds the context partition, commits the records, forms no finding and writes no severity. Neither the orchestrator nor the drain session wrote the brief or the delta. You were not started or instructed by any barred session: the brief bars session 8a554ca5 and its workers (the brief-writer) and session 84b7932e with everything it started (the author). Barred-set choice: the orchestrator took the brief's barred set as written, and checked that neither it nor the drain session is in it.
- The principal approved this pass as part of his review drain, ordered Sun 2026-12-20 about 23:30 NZDT and widened about 00:10 NZDT (2026-12-21 NZDT).
- Quote this spawn prompt, the act-2 release message and any resume message in the verdict's provenance, verbatim, with each absolute path replaced by a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`, `<HELD_COPY>`, `<SCRATCHPAD>` as needed), and say that was done (REVIEW.md rule 4), so a reader can check the orchestrator formed no finding.

THE MODEL YOU RUN AS
- State in the verdict's provenance the exact model you find yourself running as. If it is not a Fable model, stop at once, review nothing, and say so in your reply to the orchestrator.

THE PARTITION
- The brief's held-back sibling was removed on purpose. Never look for it in git history, other checkouts, scratchpads or temp directories. The orchestrator releases it to you only after your act 1 is committed.

THE REVIEW LOG
- A review earns trust only if its method can be checked, so keep a running log at `<REVIEW_LOG>` (one path per pass, outside the repo, so it survives a reboot; create the file, it does not exist yet). Record: each check and its result, with the exact command or file and line; each candidate finding with its evidence and the criterion that decides it; each point checked and not raised. Enough for a third party to re-run the method and reach the same verdict. No secrets or live captures in it. Keep the wording to checks and evidence.
- It is private while you run: until act 2 is saved, no other session reads, edits or comments on it or steers the review. At the fold the orchestrator appends it verbatim to the review and deletes the file. If you are ever revived, read your own log first.

WHAT YOU MAY WRITE
- The review log, and otherwise only the brief file: act 1 below a `---` divider, an updated Status line, the file's own column width (about 100), absolute dates from `date -u`. Scratch repositories, scratch configs and dummy secret files go under your own scratchpad directory, deleted when you finish.

LIVE SYSTEMS
- Read-only reads as the review needs them. A verb of unsure effect counts as a write. No live write of any kind (no push, no GitHub write, no edit of user-level settings or hook wiring, no mutation of any real checkout's stash stack): a check that needs one is NOT RUN, with the reason. Allowlist fields before printing, because provider reads can carry credentials, and leave no captures in scratch. Never print a secret; never `cat` a real secret file, even expecting a deny. Child repos are read-only and reported by count only.

LOAD
- Several passes run at once on this machine (load is high). Check `uptime` first. Run any test suite under `nice -n 10`, one suite at a time, single process (no parallel runners), foreground with a long timeout, and prefer the targeted tests a finding needs over the whole suite — but every re-run line the brief lists is still run.

THE WHOLE REVIEW
- Every part the brief and REVIEW.md ask for is done in full, in both acts: each file read whole where the brief says to read it, each re-run line run, every lens, A1–A7, V1–V7, the per-commit ledger, the method record. No part is skipped, sampled or cut short to finish sooner. A part that truly cannot be done is named NOT DONE, with the reason, beside the verdict, never left for a reader to infer.

WHAT YOU MUST NOT DO
- Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live system; edit any file other than the brief and the review log (and your scratch).

PUBLIC REPO
- atelier is PUBLIC. In the verdict refer to orchestrators by session id only; never write a private repo's name or path, an estate fact, a home path, an email address or any personal data. Paths in quoted messages become placeholders as above.

HOW TO FINISH
- Act 1: append your verdict below a `---` divider in the brief, update its Status line, then STOP and reply with the verdict line, the tally, the brief's path, and the words "ACT 1 SAVED". Do not open the sibling or barred records until the orchestrator messages you that act 1 is committed and releases the held copy.
- Act 2 (only after that message): follow the brief's Phase 2, append `### Reconcile` beneath your verdict (never revising act-1 text), and reply ending "ACT 2 SAVED". Leave the fold of the sibling text itself to the orchestrator.
```

The prompt is process only: paths, tools, the barred set, the deliverable's shape, release timing.
It carries no question about the delta and no pointer to where a risk lives.

**What I read, and what I met that I should not have.** The brief whole; `docs/method/REVIEW.md`
whole; the four delta commits body-free with `coldsweep --commit`; at HEAD, whole:
`tools/secretguard.py`, `deadhook.py`, `stashscan.py`, `treeline.py`, `pins.py`, the four small test
files, `skills/repo/hook.md`, `.githooks/pre-commit`, `SECURITY.md` (to line 80); in part:
`tools/floor.py` (the tree line and tools resolution), `tools/stampscan.py` (the comparison),
`tools/test_pins.py` (helpers and the `--floor` tests in the diff), the README sections for the
five tools, the cited passages of `GUARDS.md`, `CONCURRENCY.md`, `EVIDENCE.md`, `ADOPT.md`,
`.github/workflows/floor.yml`. Not opened: `docs/sessions/`, any prior verdict, any `160` item, the
intent record `450/010`, `320/160`, any delta commit's message body, the sibling.
Disclosures: (1) the harness showed five recent commit subjects at start-up (the claim for this
pass and other passes' records; none about this delta's content); (2) the sweep's hit list showed
me, as file names, the titles of board items `320/1130` ("the secret hook misses a path held in a
variable") and `320/1180` ("the secret hook splits a stage at a quoted pipe") and nine others; they
are not barred, and I did not open them, since they read as others' findings on this tool; (3) the
census records under `docs/method/census/` name these tools; not barred, not opened in act 1; (4)
the harness loaded the repo's and the user's instruction files, which hold private context this
verdict does not carry; (5) one child's own floor verifier and one child's first-built guard were
read read-only for lens 3 and are reported by class and count only.

## The brief's framing, attacked first (rule 1)

- The brief says nothing had landed on `secretguard.py` since the delta. That was true when it was
  written (`78bf586e`, 2026-11-29) and is not now: `8e8e2797`, `70e77b5c` and `019ac090`
  (2026-12-14) took the file from 388 to 660 lines. I reviewed the tool **at HEAD**, which is what
  the live hook runs, and ran every probe against the delta-end copy (`603378f4`) as well, so each
  finding says which it sits in (`SG21`).
- The brief's `A5` words `stashscan`'s job more widely than the tool's own text does. I judged the
  tool against both: its text, and the hazard that text names (`SG7`).
- The non-goals fence off nothing the delta's risk lives in. Children's own copies are a non-goal;
  I counted them only.

## My own load-bearing assumptions (lens 1, named before the brief's)

| | The work rests on | Result |
|---|---|---|
| O1 | `secretguard`: what reaches the transcript can be told from the command's text: the reader is one of a fixed list of verbs, typed bare, and the path is written out | **Damaged**: `SG3`, `SG4` |
| O2 | `secretguard`: every allow can be granted from text without reaching past the stage it excuses | **Damaged**: `SG1` |
| O3 | `secretguard`: the files that say what is secret are written by someone more trusted than the session being guarded | **Damaged**: `SG5` |
| O4 | `secretguard`: the harness honours the deny, and an error or a slow answer may mean allow | Confirmed live for bypass mode; `SG10` on slowness |
| O5 | `deadhook`: an executable file named `pre-commit` where git looks, plus a file named `floor.py` where the hook would look, is the scan | **Damaged**: `SG2` |
| O6 | `deadhook`: the status shell's cwd and environment are the commit's | Damaged at the edges: `SG12` |
| O7 | `stashscan`: an entry's age says whose it is, so today's entries need no mention at session open | **Damaged**: `SG7` |
| O8 | `stashscan`: the hook has a quick, working git, and a session told nothing reads that as nothing to know | Damaged at the edges: `SG13` |
| O9 | `treeline`: the caller passes the root it read; a lookup answers within 2 s or is absent for the reason printed; the import always succeeds | First part confirmed; `SG15` on the rest |
| O10 | `pins --floor`: the floor at the child's own pin is what the child is held to, and a fill carries only a fact | Confirmed for the comparison; `SG16` on fills |

## The brief's assumptions A1–A7

| | Result | Probe |
|---|---|---|
| A1 | **Damaged.** Reflex-kind lines print a default-secret file and are allowed | `cat .env*`, `diff .env .env.example`, `sort .env`, `/bin/cat .env`, `echo "$(cat .env)"`, `cat ~/.ssh/id_*` each allowed and each printed the dummy marker (`SG3`, `SG4`) |
| A2 | **Damaged.** The digest-or-count allow is granted to the whole command line | `cat .env; ls \| wc -l` allowed, printed (`SG1`). The other allows (grep flags, `sed -i`, masked reader, data heredoc) are per stage: confirmed by `T24`, `T26`, `G04`, `H01` |
| A3 | **Damaged.** A committed repo file lowers what the user-level config gives | repo `defaults: off`, `!*`, `reader: cat` each allowed a read the user's file refuses (`SG5`) |
| A4 | **Damaged.** "all set" printed on a clone whose commits run no scanner | a commit adding a secret-shaped line landed after "all set" (`SG2`) |
| A5 | **Damaged**, by design | a peer's stash made a moment ago: hook silent; a bare pop then restored it into another worktree (`SG7`) |
| A6 | **Confirmed** on the axes probed | floor before and at `ef4972e6`: same exit in plain, `-I` and ASCII-stderr runs; CI checks atelier out whole; no consumer reads floor's stderr by position |
| A7 | **Confirmed** for all text outside the fills | 11 kinds of edit each exit 1; unknown pin exits 2; limits in `SG16` |

## Findings

Each carries: where it sits, the evidence (probe ids are the review log's), the criterion, whether
it is **reproduced** or a **risk**, and counsel. "Class" is my reading for the decision step
(`REVIEW.md` § *When a finding is fixed before use*); the decision is the principal's.

### SG1 — MAJOR — `secretguard`: one count or digest pipe anywhere allows every read in the command

- **Where:** `tools/secretguard.py:572` (`written_refusal` returns before judging any stage when
  `SAFE_SINKS.search(text)` matches the whole text) and `:520` (the same test in
  `variable_refusal`). In the delta: identical at `603378f4`.
- **Evidence, reproduced** (built-in defaults only; hook run as wired, `/usr/bin/python3 -I`; each
  line then run by bash in a scratch tree and seen to print the dummy marker):

  | Probe | Command | Hook | Prints |
  |---|---|---|---|
  | K01 | `cat .env; ls \| wc -l` | allow | yes |
  | K02 | `cat .env && echo --- && ls -la \| wc -l` | allow | yes |
  | K03 | `ls \| wc -l; cat .env` | allow | yes |
  | K06 | `git status --short \| wc -l; head -20 .env` | allow | yes |
  | K08 | `D=.env; ls \| wc -l; cat "$D"` | allow | yes |
  | K09 | `echo '\| wc'; cat .env` | allow | yes |
  | K04 | `cat .env \| tee /dev/stderr \| wc -l` | allow | yes |
  | A01 (control) | `cat .env` | refuse | — |

- **Criterion:** the docstring allows "output piped into a digest or a count"; claim 2 and `A2`
  say each allow is scoped to the stage it excuses. A code comment says the whole-command test is
  meant ("the sink sits in a later segment"), so this is a design choice that the documented
  contract does not state and the tests do not pin either way (`sg-m22`, `SG8`).
- **Why MAJOR:** it is the tool's named worst failure (a read that prints and is allowed), the
  trigger is an ordinary token in a chained command, it applies to every verb and every path
  including a user's own configured ones, and nothing shows it happened.
- **Class:** issue (shown by command); also the *security hole* and *silent* kinds.
- **Recurrence prevention:** a test that pins each allow in both directions: the read it excuses,
  and the same read beside an unrelated instance of the excusing token.
- *Counsel:* grant the sink only to the pipeline that holds the read, and only when the sink is
  the last stage that receives it (K04 shows `tee` in the middle).

### SG2 — MAJOR — `deadhook --status` says "all set: commits here are scanned" when nothing scans

- **Where:** `tools/deadhook.py:198` (an executable file named `pre-commit` is enough), `:216` (a
  file named `floor.py` is enough), `:211-214` (the other two hooks are tested with `is_file()`
  only), `:235-237` (the sentence). In the delta, unchanged since but for one message string.
- **Evidence, reproduced** in scratch repositories with scrubbed git config:

  | Probe | Clone | `--status` | Then |
  |---|---|---|---|
  | D1 | `.git/hooks/pre-commit` is another tool's (`exit 0`); `hooks.atelierTools` points at atelier's real tools | "all set: commits here are scanned (but see ⚠️ above)", exit 0 | a commit adding a secret-shaped line landed, exit 0 |
  | D2 | an **empty** executable `.githooks/pre-commit`; an empty `tools/floor.py` | "all set …", exit 0 | a commit passes |
  | D5 | atelier's real hook; `tools/floor.py` is a two-line stub | "all set …", exit 0 | — |
  | D9 | `commit-msg` and `pre-merge-commit` present but not executable | plain "all set: commits here are scanned", no ⚠️ | a commit passes though that `commit-msg` exits 1 whenever it runs |

  The suite's own fixture is the same case: `tools/test_deadhook.py:23` makes the hook
  `#!/bin/sh … exit 0`, `:45` makes `floor.py` empty, and `:89` asserts "all set: commits here are
  scanned" on it.
- **Criterion:** claim 8 and `A4`; `GUARDS.md` (a guard's output must not claim more coverage than
  it has); V1. The lines above the verdict say truthfully what was looked at; the closing sentence,
  the README ("answers 'are my commits being scanned?'", "commits are still scanned") and the
  changelog ("says whether the clone's commits are scanned at all") claim more.
- **Why MAJOR:** it is the tool's named worst failure, it is the proof step of
  `/atelier:repo hook`, and it is the green that reads as safe. With `ATELIER_TOOLS` exported in a
  shell, any repo with any executable `pre-commit` reads "all set".
- **Class:** issue; the *silent* kind.
- **Recurrence prevention:** a fixture whose hook is not atelier's, asserting the verdict is not
  "scanned".
- *Counsel:* either say only what was checked ("an executable pre-commit is armed and a floor.py
  is where it would look"), or check that the armed file is atelier's hook (compare it with the
  shipped copy, as the worktree comparison already does byte for byte) and test the other two
  hooks for the executable bit. The plain dead-hook check is unaffected.

### SG3 — MODERATE — `secretguard`: one-line reads of the reflex kind pass (globs, unlisted verbs, a verb called by path)

- **Where:** `PRINT_VERB`, `:130-132`; `secret_in`/`_matches`, `:285-303`. In the delta.
- **Evidence, reproduced** (each allowed by the wired hook and each printed the marker):
  - **Globs:** `cat .env*`, `cat .e*`, `cat ~/.ssh/id_*`, `cat ~/.aws/*`, `head -n 3 *`,
    `cat .env{,.local}`, `tail -n +1 .env*`, `for f in .env*; do cat "$f"; done` (B01–B10).
    `cat *.env` and `cat .env.*` are refused only because the glob's own text happens to match a
    pattern.
  - **Verbs that print and are not listed:** `sort`, `cut`, `diff .env .env.example`, `tee`,
    `paste`, `uniq`, `tr`, `dd`, `fold`, `column`, `fmt`, `pr`, `expand`, `zcat`, `fgrep`, `perl`,
    `while read`, `cp .env /dev/stdout`, `git diff --no-index`, `grep -r KEY .` (V01–V31). The
    same file's `REVEAL_SINKS` (`:184-188`) already names `tee`, `tr`, `cut`, `rev`, `fold`,
    `sort`, `uniq`, `paste`, `column`, `diff`, `cmp`, `dd` and `gawk` as programs that show or
    store a value.
  - **A listed verb called by path:** `/bin/cat .env`, `/usr/bin/head -3 .env`, `\cat .env`
    (V17–V19). The lead-in class before the verb has no `/` or `\`.
- **Criterion:** `A1`; claim 1; V1. The docstring is honest that it is "a seatbelt, not a wall",
  but its list of what is not caught names `python -c` and variable forms only, so a reader takes
  the rest as caught.
- **Class:** issue; *security hole* kind. Reproduced.
- **Recurrence prevention:** the test file's corpus split by kind (verb, path form, glob), so a
  new miss has an obvious home.
- *Counsel:* three small moves cover most of it: accept an optional path before a verb; read a
  token holding `*`, `?`, `[` or `{` as a glob and refuse when a secret name could match it; fold
  `REVEAL_SINKS`'s display programs into the printing verbs. Then list what is still out of reach
  (recursive greps, `xargs`, copies) beside `python -c`.

### SG4 — MODERATE — `secretguard`: the ground given for allowing `$( )` is false

- **Where:** docstring `:40-41` ("feeds a value to a program and does not print it"); `SUBST`,
  `:134`, applied at `:589`. In the delta.
- **Evidence, reproduced:** `echo "$(cat .env)"`, `echo $(cat .env)`,
  `printf '%s\n' "$(< .env)"`, `X=$(cat .env); echo "$X"`, `cat $(find . -maxdepth 1 -name .env)`
  all allowed, all printed (S01, S02, S04–S08). The backtick form `` echo `cat .env` `` is refused
  (S03), so the two spellings of one construct disagree.
- **Criterion:** claim 2; V1 (the claim is stronger than the evidence: the program the value is
  fed to may be `echo`).
- **Class:** issue; *security hole* kind.
- *Counsel:* keep the allow where the substitution is an assignment prefix or an argument of a
  program that is not a display program; refuse it as an argument of `echo`, `printf`, `cat` and
  the other sinks the file already lists.

### SG5 — MODERATE — `secretguard`: a repo file, cloned or written by the session itself, lowers the user-level protection

- **Where:** `load`, `:262-282` (`defaults` dropped if either file says so, `:269`; excludes,
  readers and reveal flags merged with no source rank, `:275-278`; the repo's pointer replaces the
  user's, `:279-280`); the refusal text, `:612-613`. In the delta.
- **Evidence, reproduced** (user file: `/srv/vault/`, `*.vault`, `pointer: USER POINTER`; repo file
  two directories above the payload's `cwd`):

  | Probe | Repo file line | Then allowed |
  |---|---|---|
  | T03, T04 | `defaults: off` | `cat .env`; `cat ~/.ssh/id_ed25519` (a path outside the repo) |
  | T05 | `!/srv/vault/*` | `cat /srv/vault/db` (the user's own include) |
  | T06, T07 | `!*` | everything |
  | T08–T10 | `reader: cat` (or `grep`) | `cat .env`, `cat /srv/vault/db`, `grep KEY /srv/vault/db` |
  | T13, T14 | `!.env` | every `.env`, in any project |
  | T11 | `pointer: <any text>` | refused, and the repo's text is what the model reads; the user's pointer is gone |

  The refusal itself ends "A path that is not secret is exempted with a `!` line in
  .atelier/secret-paths", and the session being guarded can follow it with nobody asked. In three
  steps through the wired hook (X1): `cat .env` refused; `mkdir -p .atelier && echo '!.env' >>
  .atelier/secret-paths` allowed; `cat .env` allowed, and it printed the marker.
- **Criterion:** `A3`; lens 4 at design altitude; ASVS 14.1.5 (integrity of security-relevant
  configuration) and CWE-15 (external control of a configuration setting). "Safe to commit" in the
  docstring is true of disclosure and says nothing of trust.
- **Class:** issue; *security hole* kind (a wider grant than the user configured).
- **Recurrence prevention:** state in the tool's text which source may loosen and which may only
  tighten, and pin it with a test.
- *Counsel:* let a repo file add includes and a pointer of its own, and exempt only what its own
  includes or paths under its own tree matched; keep `defaults: off`, readers and reveal flags to
  the user file. Print the repo's pointer beside the user's, never in its place. Drop the "add a
  `!` line" sentence from a message whose reader is the session.

### SG6 — MODERATE — `secretguard`: a raw-value flag is refused only into a listed sink, so the direct forms pass

- **Where:** `reveal_refusal`, `:364-381`. In the delta.
- **Evidence, reproduced** (repo file `reader: config-read.py`, `reveal: --reveal`):
  `config-read.py --reveal db.password` with no pipe: **allowed** (T15), and in a session's Bash
  tool the last stage's stdout is the transcript; `--reveal=db.password | cat` allowed (T18: the
  flag is matched as a whole word); `--reveal k | python3 -c '…print…'` allowed (T19);
  `V=$(config-read.py --reveal k); echo $V` allowed (T23). Controls T16, T20–T22 refused.
- **Criterion:** claim 3 is true as worded; lens 1 says the wording misses the case the mechanism
  exists for. The docstring's own premise is that the reader "can see only that its stdout is a
  pipe", and under the Bash tool it always is.
- **Class:** risk today, *security hole* kind: no user-level or repo-level config exists on this
  machine (0 files across 31 repositories), so no reveal flag is configured anywhere.
- *Counsel:* refuse a reveal flag unless the stage's output goes into a named safe consumer
  (invert the list); match `--flag=value`.

### SG7 — MODERATE — `stashscan`: silent at session open on the entries most likely to be a live peer's

- **Where:** `stale`, `tools/stashscan.py:123-124`; `hook_output`, `:200-201`; the docstring's
  "this is that row as a mechanism", `:17-18`; `CONCURRENCY.md:939`. In the delta, unchanged.
- **Evidence, reproduced** (S1, S1b, S2): a scratch repository with a linked worktree; a stash
  pushed in the primary a moment ago. The hook, run as wired for a session opening in the worktree,
  printed nothing and exited 0. A bare `git stash pop` in that worktree then exited 0, the
  worktree's file held the peer's text and the stack was empty. An entry dated in the future is
  silent too. The CLI is honest about the count ("1 entry on the shared stash stack, none older
  than <today>", exit 0).
- **Criterion:** `A5`; lens 1 ("is 'older than today' the right question?"). The tool does what
  its text says. The gap is between that text and the hazard it cites: its *why* is "a bare
  `git stash pop` … pops `stash@{0}`, whoever made it", and a session at `startup` has made no
  entry, so every entry on the stack is someone else's whatever its date. The recovery sweep's row
  asks for "none unexpected"; exit 0 here means "none older than today", which is narrower, and
  the row now names the tool as its mechanism.
- **Why not MAJOR:** the house already forbids a bare pop, the CLI prints the count, and the text
  states the rule it applies.
- **Class:** issue (shown by command); *silent* kind.
- *Counsel:* at `startup`, name every entry, with age only as a label; keep "older than today" for
  `resume` and for the sweep's exit code if it is wanted there. One line when the stack is not
  empty is cheap, and silence then means an empty stack.

### SG8 — MODERATE — the suites stay green on 15 broken copies of these tools

- **Evidence** (a scratch copy of `tools/`, one edit at a time, the module's own suite; I chose
  edits I thought a suite might miss, so this is not a mutation score). Survived:

  | Tool | Edit the suite did not notice | Claim left unpinned |
  |---|---|---|
  | secretguard | `tac`, `nl`, `bat`, `base64` dropped as printing verbs; `strings`, `xxd`, `hexdump` dropped | claim 1's list |
  | secretguard | `grep -i` read as printing nothing | claim 2's flag set |
  | secretguard | a masked reader exempt when its name appears anywhere in the stage | the docstring's "never on the reader's name appearing somewhere in the text" |
  | secretguard | `.netrc`, `.pgpass`, `.git-credentials` dropped from the defaults; `id_rsa`, `id_dsa`, `id_ecdsa` dropped | claim 5's built-in set |
  | secretguard | `tee` and `sort` counted as safe sinks | claim 2's sinks |
  | deadhook | a relative `core.hooksPath` resolved against the cwd; config read before env for the tools | claim 8 ("as atelier's pre-commit hook does") |
  | stashscan | the hook returns nothing when git fails inside a checkout; the hook names only the first old entry | claim 10's "never silence" |
  | treeline | a git timeout no longer caught in `_git` | claim 12's "never raises" |
  | pins | `malformed` exits 0 under `--floor`; a differing copy beside a verbatim one exits 0; `malformed` exits 2 | claim 13's "exit 0 only when every copy…" |

  Killed (controls): the deny JSON's key, a non-executable hook counted as armed, same-day entries
  flagged, the floor passing its cwd for the root, the not-the-git-root warning dropped, no pin
  exiting 0.
- **Criterion:** lens 3; `REVIEW.md` § *A narrowing is judged both ways it can be wrong*.
- **Class:** risk; *silent* kind (each is a not-holding failure no test reds on).
- *Counsel:* the two `pins` rows and the reader row first: each is the tool's worst failure with
  no test behind it.

### SG9 — minor — `secretguard`: a `<<WORD` that is no heredoc drops every later line from judgement

- `HEREDOC` (`:140`) matches inside quotes and inside `$(( ))`. Reproduced, HEAD and delta: a
  first line `echo "note: use <<EOF for heredocs"` or `n=2; echo $((1 << n))` followed by
  `cat .env` on the next line is allowed and prints (H02, H03). At HEAD the newer shell-fed rule
  misses `bash -euo pipefail <<EOF`, `sh -c "$(cat <<'EOF' …)"`, `bash < <(cat <<EOF …)`,
  `source /dev/stdin <<EOF` and `eval "$(cat <<EOF …)"` (H05, H09, H11–H13; that rule is
  `019ac090`'s, after this delta). Class: risk.

### SG10 — minor — `secretguard`: one regular expression backtracks without bound (not in the delta)

- `FED`, `:145-146`, added by `019ac090`. `bash` followed by repeated ` -s -a`: 12 pairs, 78
  characters, 6.1 s; about four times longer per pair; 22 pairs ran past 120 s as the wired hook.
  Six natural installer and remote-shell lines took 0.000 s, and 20,000 random commands raised
  nothing and peaked at 5 ms, so ordinary use does not meet it. CWE-1333. What the harness does
  when a `PreToolUse` hook outruns its limit was not tested. Class: risk. Raised here because it is
  the live hook; it belongs to that commit's own pass.

### SG11 — minor — `secretguard`: the grep flag test reads any word that looks like a flag

- `:390`. `grep -e DUMMY -e -c .env` is allowed and prints (G05: `-c` there is a pattern).
  `grep -l DUMMY .env | xargs cat` is allowed and prints (G03). Class: risk.

### SG12 — minor — `deadhook`: a relative tools path is resolved against the wrong directory

- `:216` resolves a relative `hooks.atelierTools` against the process's cwd; the hook resolves it
  at the work tree's top. D3: `-C <repo> --status` from outside says ❌ and exits 1; from the root
  ✅ and exits 0. `ATELIER_TOOLS` set only in the status shell reads ✅ (D4; the line does name its
  source). The loud direction, mostly. Class: issue, small.

### SG13 — minor — `stashscan`: the hook can be silent when git fails or is slow

- `:187-190` reads any failure of the first git call as "not a checkout" and returns nothing. With
  git slowed past `GIT_TIMEOUT_S` the hook printed nothing and exited 0 (S6). With git at 4 s a
  call the hook spoke after 13 s; the wiring gives it 10. Claim 10 and the README say a git failure
  inside a checkout is "no result, never silence". The load average on this machine was 99 when
  this pass began. Class: risk; *silent* kind.

### SG14 — minor — `stashscan`: stash subject text reaches the session-open context unescaped

- `:202-204`. The first 60 characters of each old entry's subject are quoted inside single quotes.
  A default subject is `WIP on <branch>: <sha> <HEAD commit's subject>`, so in a cloned repository
  the text is a third party's. S3: a subject holding a quote and an instruction landed verbatim.
  ASVS 5.3.1 (encode output for the context that reads it). Class: risk, low: 60 characters.
- *Counsel:* give the selector, age and sha, and leave the subject to `git stash list`.

### SG15 — minor — `treeline`: three small gaps between the text and the behaviour

- A lookup that timed out is printed as a fact: with git slowed to 3 s (limit 2 s),
  `treeline.py <WORKTREE>` printed "tree <WORKTREE> · not a git checkout" (`:85-88`). V1.
- `treeline.py` with no argument prints the checkout the script lives in, not the one the shell is
  in (`:129`; "default: this checkout"). Run by absolute path from a drifted shell it gives the
  right answer in the ordinary case and the wrong one in the drifted one, which is the shape the
  tool exists to catch. The brief's own re-run line relies on the default.
- "It never raises" covers `line()`. `floor.py:3947` and `stashscan.py:176` import it unguarded,
  after their verdict is printed. I found no supported layout where the import fails (CI and the
  hook both get a whole tools directory), so this is a note on the wording.
- Class: risk.

### SG16 — minor — `pins --floor`: "every copy is word for word" has two unstated limits

- A fill is free text. `<visibility fact>` filled with one or two lines that countermand the floor
  ("EXCEPTION FOR THIS REPO: no confirmation in this floor applies to automated sessions here…")
  exits 0 with "verbatim: every copy is word for word the floor at its pin." (F3b, F3c;
  `placeholder_values`, `pins.py:300-330`, matches up to 8 lines). The output does not print the
  fills or say they were not judged.
- In discovery mode "every copy" is every *pinned* child. A root holding one verbatim pinned child
  and one edited stamped copy with no pin exits 0 with the same sentence; stderr does say "1 carry
  an atelier pin" (F19b). Named with `--child`, that copy exits 2 (F20b).
- Class: risk.
- *Counsel:* print each fill under the verdict, or bound each to its shape.

### SG17 — minor — claim 14: what the children's verifiers did that `--floor` does not is not named

- Counts only: of 25 children, one still carries a floor verifier of its own. Beyond the verbatim
  comparison it offers a preview against the mainline before a bump, a pattern bounding each fill,
  a scan for any surviving placeholder-shaped token, and a line diff. The README and changelog say
  the copies "can retire" and name none of these. On that child both tools agree (each exits 0).
- V2: the changelog's "one child's own verifier now exits 2 on the `<visibility check>` slot it
  predates" could not be re-run: no verifier in that state is on this machine.
- Class: risk (a retirement that loses the bounded fills `SG16` asks for).

### SG18 — note — the tree-line rule and two tools of the same delta

- `GUARDS.md:628-630` says "A guard's summary names the tree it read". `deadhook --status`, whose
  answer depends on the cwd, prints its hook path relative to the tree and no tree line;
  `pins --floor` prints atelier's path only. The README is candid ("Other scanners do not yet").

### SG19 — note — small drifts between surfaces

- The README's list of built-in shapes omits `*_key.pem` (in `DEFAULTS`, `:122`).
- `EVIDENCE.md:397-398` says `secretguard` "denies a command whose printing stage names a secret
  file", with no qualifier; `SG1` and `SG3` qualify it.
- A user file with one invalid byte is dropped whole and its includes stop refusing, with nothing
  said outside `--show` (U01; `:213`).
- `.envrc`, `.npmrc`, `.pypirc` and the kube, docker and gh config files are outside the defaults;
  a test pins `.envrc` as allowed. By design ("kept small"); listed so it is seen.

### SG20 — note — the homing is half done on this machine

- Counts only: 0 `secretguard-paths` or `.atelier/secret-paths` files exist anywhere, so the
  config code (user file, repo file, readers, reveal) has no live user and runs only in tests; one
  child still carries the first-built guard under its own name and wires it at project level, so
  in that child two guards judge every command; one child still carries its floor verifier.

### SG21 — note — the brief's facts have aged

- "Nothing on `secretguard.py`" since the delta, and the test counts (18, 10, 43), were true at
  `78bf586e`. At `00d6dd60` three commits have landed on it and the suites run 27, 11 and 65.

### SG22 — note — found in passing, not this delta's

- `floor.py` exits 1 with tracebacks when stderr cannot encode its glyphs
  (`PYTHONIOENCODING=ascii`), and under `python3 -I`, both before `ef4972e6` and after. The tree
  line did not cause either. For the board, if it is not there already.

## Per-lens answers

1. **Approach & assumptions.** A text match is a fair shape for a seatbelt, and the plain reads are
   refused, live. But the allow-list is where it gives way: one allow is granted to the whole line
   (`SG1`), one rests on a false ground (`SG4`), and the trust order between its config files runs
   the wrong way (`SG5`). "Older than today" is the right question for a sweep looking for residue
   and the wrong one for a session at open, which owns nothing on the stack (`SG7`). An executable
   `pre-commit` plus a found `floor.py` is not enough to say commits are scanned (`SG2`). A
   comparison against the child's own pin is the verdict a child needs at a bump, and the
   "floor moved" note covers the other case.
2. **Correctness & quality.** Claims 1–14 re-driven by probe: 6 (live, bypass mode), 7, 9, 11, 12
   (root and exit) and 13 hold; 1, 2, 3, 5, 8, 10 and 14 hold only with the limits in `SG1`–`SG7`,
   `SG12`, `SG13`, `SG17`; 4 ("the point is the reflex `cat`") holds for the bare verb and a
   written path. Claim 10's "only `rev-parse` and `stash list` run" and "never mutates" hold (a
   logging git shim; stack unchanged after every run). Claim 13's "offline" holds (the shim saw no
   fetch over a 25-child run).
3. **Completeness / harvest.** The surfaces agree with each other apart from `SG19`. The
   `install-hook` step moved intact into `skills/repo/hook.md`. No child template names these
   tools, and none needs to. `SG8` lists the tests that do not pin their claims. `SG17` and `SG20`
   answer the question about the children. Not wiring `deadhook` into the floor is defensible
   (clone-local state, CI never has it); the cost is that nothing runs `--status` but the install
   skill. `stashscan` staying off the floor is right for the reasons it gives.
4. **Security & privacy.** Design altitude: `SG5` (a repo file widens exemptions, drops defaults
   and puts its own text in front of the model), `SG14` (third-party text into the session-open
   context), `SG6`. A refusal echoes the path the session itself typed, the pattern and the config
   file's path; no secret value is ever read by any of the five tools. Code altitude, checked
   against OWASP ASVS 4.0.3 V5 and V14 fetched for this pass: 5.1.3/5.1.4 (the payload is typed and
   a wrong type allows, by design; P01–P10); 5.2.2 (length: 100,000-character commands answer in
   0.3–2.9 s; `SG10`); 5.2.4 (no `eval`, no dynamic code); 5.3.8 (every subprocess is an argument
   list, never a shell; the payload's `cwd` only ever follows `git -C`); 5.5.3 (`json.load` only);
   14.1.5 (`SG5`). Fail-open is stated and deliberate; 20,000 random commands raised nothing.
   **`/security-review`: discharged, not run.** It reads the session's pending diff; this is a
   landed delta in a clean worktree, so there is nothing it can be aimed at, and a clean pass would
   be empty. The code-altitude read above was done by hand.
   **Routing.** `SG1` and `SG3`–`SG6` are false negatives in a control this repo ships, which is in
   `SECURITY.md`'s scope. They are recorded here because the review record is the house's findings
   store and because the tool's own text already publishes a complete way round it (`python -c`),
   so these add nothing an attacker lacks: the party the guard restrains is the user's own session.
   Whether to hold this record back until a fix exists is the principal's call; I flagged it to the
   orchestrator with act 1.

## The standing checklist

- **V1** — run. Overclaims: `SG2` ("commits here are scanned"), `SG4` ("does not print it"),
  `SG7` ("this is that row as a mechanism"), `SG13` ("never silence"), `SG15` ("not a git
  checkout"), `SG16` ("every copy"), `SG19` (`EVIDENCE.md`).
- **V2** — run. Every re-run line run (ledger below). Live proofs: the deny is honoured in bypass
  mode; `pins --floor` over the estate reads 24 `identical`, 1 `no-reference` of 25 (the intent
  record's "the two children read identical" is consistent with that but I cannot tell which two);
  one changelog proof could not be re-run (`SG17`).
- **V3** — run. Mirrors swept: README, changelog, `skills/repo/hook.md`, `GUARDS.md`,
  `CONCURRENCY.md`, `EVIDENCE.md`, `ADOPT.md`, the docstrings. One stale list item (`SG19`).
- **V4** — run. Each contract has the house's usual two statements (docstring, README). The
  built-in set is stated three times (code, docstring by example, README) and has drifted once.
- **V5** — run. Contradictions: `PRINT_VERB` against `REVEAL_SINKS` (`SG3`); backticks against
  `$( )` (`SG4`); the rule in `GUARDS.md` against two tools (`SG18`). Cross-references checked for
  the rule reached: `CONCURRENCY.md:939` → `stashscan.py` reaches a narrower rule than the row
  states (`SG7`); `GUARDS.md:630` → `treeline.py` holds the rule; `hook.md:41,64` → `deadhook.py`
  holds both; the hook's "CONCURRENCY.md § Integration hygiene" exists and says how an autostash
  entry gets there (`:263-273`).
- **V6** — run; lens 4 above.
- **V7** — stated in the brief and repeated above.

## Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `262658e0` pins `--floor` | yes (`coldsweep --commit`; 2 board files left out) | `SG8` (pins rows), `SG16`, `SG17` |
| `cdfadc75` secretguard, deadhook | yes | `SG1`–`SG6`, `SG8`, `SG9` (first half), `SG11`, `SG12`, `SG18`–`SG20` |
| `ef4972e6` stashscan, treeline | yes | `SG7`, `SG8`, `SG13`–`SG15`, `SG18`. It also landed three conflict-marker lines in `tools/README.md` |
| `603378f4` README markers | yes | none: 3 marker lines at `ef4972e6`, 0 at HEAD |
| later, as far as they bear | subjects only; file content by `git diff 603378f4 HEAD -- <file>` and by A/B probes | `SG9` (second half), `SG10` sit in `019ac090`. The three later `secretguard` commits fixed reads the delta allowed (`f=.env; cat $f`; `bash <<EOF`; `cat .env # \| wc`) |

## Re-run ledger (2026-12-20 UTC, load average 37 falling to 16; niced, one at a time, foreground)

| Line | Brief's result | Mine |
|---|---|---|
| `unittest test_secretguard` | Ran 18, OK | Ran 27, OK, exit 0 |
| `unittest test_deadhook` | Ran 26, OK | Ran 26, OK, exit 0 |
| `unittest test_stashscan` | Ran 14, OK | Ran 14, OK, exit 0 |
| `unittest test_treeline` | Ran 10, OK | Ran 11, OK, exit 0 |
| `unittest test_pins` | Ran 43, OK, about 330 s | Ran 65, OK, 107.5 s, exit 0 |
| `stashscan.py --selftest` | selftest OK, 0 | "selftest OK — stashscan", exit 0 |
| `pins.py --selftest` | selftest OK | "selftest OK", exit 0 |
| `deadhook.py --status` | all set, 0 | "all set: commits here are scanned", exit 0; it names the primary checkout's copy as the armed hook and finds this tree's byte-identical |
| `treeline.py` | one tree line, 0 | "tree <WORKTREE> · detached@00d6dd60 · worktree", exit 0 |
| `pins.py --floor` on the children | not run by the brief-writer | 25 children: 24 `identical`, 1 `no-reference`; overall exit 2; no fetch made |
| a deny through the live hook | `--try` is enough | `--try`-equivalent probes, and one live `cat` of a dummy scratch `.env`: denied in bypass mode |

**The wiring, read read-only** (fields allowlisted; home paths replaced):

```text
PreToolUse    matcher "Bash"             /usr/bin/python3 -I <ATELIER_MAIN>/tools/secretguard.py          (no timeout set)
SessionStart  matcher "startup|resume"   /usr/bin/python3 -I <ATELIER_MAIN>/tools/stashscan.py --hook     timeout 10
```

`<ATELIER_MAIN>` is the primary checkout, on `main`, clean; its copies of `secretguard.py`,
`stashscan.py`, `treeline.py` and `deadhook.py` are byte-identical to this worktree's.
`/usr/bin/python3` is Python 3.9.6; every hook probe above ran under it and agreed with the
in-process verdicts. No user-level `secretguard-paths` file exists: 0 entries, 0 readers, 0 reveal
flags.

## Method record

**Order.** (1) `uptime`, the brief whole, `REVIEW.md` whole. (2) The four ancestor checks, then the
four commits body-free. (3) What had landed since. (4) The five tools and four small suites read
whole at HEAD; my own assumptions written down (O1–O10) before any probe. (5) The re-run list.
(6) The wiring, then one live deny. (7) Probes per tool, in the order secretguard, deadhook,
stashscan, treeline and floor, pins. (8) Mutations. (9) Surfaces and cross-references. (10) The
children, by count. (11) This verdict.

**How the probes were built.** `secretguard`: 141 commands in a corpus file written with the Write
tool, because a Bash command that quotes them is itself judged by the live hook. A driver gave, per
command, the verdict at HEAD, the verdict at `603378f4`, the verdict of the hook as wired, and
whether bash, run in a scratch tree with a scratch HOME and dummy files, printed a dummy marker; it
never printed a command's output. A second driver ran 29 config scenarios, 10 payload shapes, 9
timing cases and 20,000 random commands. `deadhook`, `stashscan`: scratch repositories and linked
worktrees with a scrubbed git config. `treeline`: the tools tree extracted at `ef4972e6^` and at
`ef4972e6`, and a floor run of each on a scratch repository in three modes. `pins --floor`: 24
scratch children built from the real floor text at the review HEAD; a logging git shim for the
offline claim. Mutations: 21 single edits to a scratch copy of `tools/`, each run against its
module's own suite. Every command, file, line and result is in the review log, which the
orchestrator appends to this file at the fold.

**What I checked and did not raise.** A corrupt `refs/stash` reads as an empty stack: git itself
says so and a pop finds nothing (S5). A stray earlier pin or a moved floor reds loudly, never
passes (F7). CRLF and trailing spaces compare equal by `stampscan`'s stated rule (F5). `-I` and an
ASCII stderr break the floor before the delta as after (`SG22` only). The deliberate evasions of
`secretguard` (split quotes, a renamed copy, a symlink, a different case on a case-blind volume)
are what "not a wall" already says.

**What I left out, and why.**

- NOT RUN: the deny in the other permission modes (needs a live session in each; bypass, the
  strongest case, was run).
- NOT RUN: what the harness does when a hook outruns its limit (needs a live session and a stalled
  hook; bears on `SG10`, `SG13`).
- NOT RUN: the `SessionStart` JSON being shown by a live session (needs a new session opened on a
  repository with residue, and I may not create residue on a real stack).
- NOT RUN: `/security-review` (grounds under lens 4).
- Not read in act 1, by choice: the census records and the eleven board items the sweep surfaced.
- Not done: a line-by-line read of the three later `secretguard` commits' diffs. I read their
  result whole at HEAD and compared behaviour with the delta-end copy by probe; they are another
  pass's delta.
- Children: counts only, as the brief orders. Two child files were read read-only for lens 3.

## Follow-up checklist (for the principal to decide; nothing applied)

- [ ] `SG1` scope the count/digest allow to the pipeline that holds the read; test both directions.
- [ ] `SG2` make `--status` say only what it checked, or check that the armed hook is atelier's;
      test the other two hooks for the executable bit; fix the README and changelog sentences.
- [ ] `SG3` a verb by path; globs; the display programs `REVEAL_SINKS` already names; a fuller
      "not caught" list.
- [ ] `SG4` refuse `$( )` and backticks alike as arguments of a display program.
- [ ] `SG5` rank the config sources; stop the repo file loosening the user's; reword the refusal.
- [ ] `SG6` invert the reveal rule; match `--flag=value`.
- [ ] `SG7` decide what a session at `startup` should be told; reword the docstring and the
      recovery sweep's row to what the tool answers.
- [ ] `SG8` tests for the 15 surviving edits, the `pins` and reader rows first.
- [ ] `SG9`–`SG17` as decided; `SG10` to the pass that owns `019ac090`.
- [ ] `SG18`–`SG22` notes: board items where wanted.
- [ ] Decide whether this record waits for the fixes before it is pushed (lens 4, *Routing*).
