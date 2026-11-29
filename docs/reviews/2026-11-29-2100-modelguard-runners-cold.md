# Cold review — `modelguard` reads the runners a multiplexer starts (`160/1960`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by an Opus 5.5 subagent worker of headless work-run session ae8b85f3
(atelier-21) for the 2026-11-30 drain; Fable-gated.
**Board:** `docs/roadmap/160-doctrine-review-owed/1960-rule-4-cold-pass-queued-modelguard-runners.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4 (the queue pointer's own
words). `modelguard` is a `PreToolUse` hook on every `Bash` and `Agent` call where it is wired,
so a fault either refuses real work or lets a model-less launch through: doctrine by function
under rule 3, since it enforces the house rule that a session's model is chosen on purpose.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Size of this pass:** small: about 84 net new lines in a 1,094-line tool (two new reader
functions, three option tables, three wrapper-option entries, one alias table, a docstring
edit), 41 lines of new test cases, a README line replaced by three, and a 9-line changelog
entry, in one commit.

## Spawn provenance

- **Author of the work under review:** headless work-run session `a8aa51a3` (`atelier-50`, Opus
  5.5), 2026-11-29 UTC, per the queue pointer, which the review-drain session `3df9970b` started.
  It wrote the delta and queued this pass in the same commit. It does not take the pass.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless work-run session `ae8b85f3`
  (`atelier-21`), briefs only. Neither the worker nor its orchestrator wrote any part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, spawned no agent, and stops after writing.
- **Barred from running or orchestrating this pass:** `a8aa51a3` and everything it started or
  instructed (the author); `ae8b85f3` and all its workers, this brief-writer included (whoever
  writes a brief does not run it).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its orchestrator
  `ae8b85f3`: the item numbers, the delta paths, the author's id, the landing commit to confirm,
  and the house rules for writing a brief. It carried no framing of the delta. No author session
  contacted the brief-writer.
- **The orchestrator's exposure, disclosed:** before briefing the worker, `ae8b85f3` read this
  queue pointer whole (it carries the author's questions) and the authoring session's file under
  `docs/sessions/` (the author's account, which states the corpus result). It passed none of that
  on beyond the item numbers and delta paths.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; the queue pointer `160/1960` whole (it carries the author's own questions and test
  evidence, moved into the held sibling, not repeated here); the **first line only** of the intent
  record `210/650`; the delta read body-free through `coldsweep`; lines 810–900 of
  `tools/modelguard.py` at HEAD and the tool's README section; `git show --stat` of the landing
  commit with a subject-only format (file names, no body); the live wiring line in the user-level
  `settings.json` (the interpreter and which copy it runs, nothing else); the brief skill and one
  earlier brief, which carries no verdict, for house form. It did **not** open any file under
  `docs/sessions/`, any prior verdict, the intent record past its first line, or the delta commit's
  message body. Its harness also loaded user-level and repo instruction files, which hold private
  context this brief does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

Judge the change against what it claims (the docstring, README section, changelog and the new
test rows) and against the tool's standing contract: deny a Bash command that starts a `claude`
session with no model named; pass a command whose `claude` is a name, a file, a path or a search
term; never block on a malformed payload. A new reader is correct only if it is right **both
ways**: it must deny every runner shape that starts a bare `claude`, and it must not refuse real
work the old tool passed. The changelog's "old and new agree on every one of 115,320 real
commands" is an absolute claim (V1): one real command that the two versions read differently is a
finding, and so is a measure that could not have seen the difference it reports the absence of.

## What the work is

- **`40b4c06b`** — `tools: modelguard reads the runners a multiplexer starts (210/650)`
  (2026-11-30 09:08 +1300, i.e. 2026-11-29 20:08 UTC, on `main`).

Delta paths:

- `tools/modelguard.py`, `tools/test_modelguard.py`, the `modelguard.py` section of
  `tools/README.md`, and the `modelguard` entry at the top of `CHANGELOG.md`.

The commit also edits the board index, adds this pass's queue pointer and edits the intent
record; all three are barred until act 2 (they carry the author's questions and account).

First confirm the tree holds the delta, then read the commit body-free:

```
git merge-base --is-ancestor 40b4c06b HEAD; echo $?
python3 tools/coldsweep.py --root . --commit 40b4c06b --path tools/modelguard.py \
  --path tools/test_modelguard.py --path tools/README.md --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff,
and reading is atomic (rule 1).

Then see what has landed on those paths since, and read anything new the same way, only as far as
it bears on this delta: `git log --oneline 40b4c06b..HEAD -- tools/modelguard.py
tools/test_modelguard.py tools/README.md CHANGELOG.md`. When this brief was written, at
`63bfebb1`, it listed one commit, `a436df73` (a `conflictscan` change touching only the README and
changelog), which is not this delta; nothing had landed on the tool or its tests.

**Machine-local surface no other review will catch.** The hook is wired user-level, outside the
tree. Read it off the machine yourself, read-only: when briefed, the user-level `settings.json`
ran it under the matcher `Agent|Task|Bash` with the system interpreter `/usr/bin/python3` (Python
3.9.6) and `-I`, from the installed plugin copy, not from a checkout, and with no timeout set. That
installed copy **did not yet carry this delta** (it differed from HEAD's `tools/modelguard.py` and
lacked the new alias table). Of the runners the delta names, only `script` and `screen` were
installed on this machine; `tmux`, `byobu`, `zellij`, `dtach`, `abduco` and
`reattach-to-user-namespace` were absent. Re-check all of this yourself; report the facts, never a
path under the home directory.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- Each of `byobu`, `zellij run`, `script`, `dtach`, `abduco` and `reattach-to-user-namespace`
  "passed with a bare `claude` before (20 of 20 probed shapes)", alone or inside tmux or screen,
  and now each is denied.
- `byobu` "hands its arguments to tmux (or to screen)", so it is read as the one it fronts
  (`byobu`, `byobu-tmux` as tmux; `byobu-screen` as screen).
- `script`'s command is `-c`'s value (util-linux) or the words after its typescript file (BSD and
  macOS); "a `script` given only a file runs a shell and nothing here". The option table
  `SCRIPT_VALUED` names which options take a value.
- `zellij`: only `run` and `action new-pane` start a command; any other subcommand (`attach
  claude`) names a session and falls to the generic reading. The two option tables name which
  options take a value.
- `dtach` and `abduco` start the command past their own options and a socket or session name;
  "their attach modes take the name and run nothing (`abduco -a claude`)".
- "Attach modes and session names still pass, and the harmless shapes a blanket tmux rule would
  have refused (`tmux new -d docker logs claude`) are unchanged."
- "Measured: old and new agree on every one of 115,320 real commands from one machine's
  transcripts."
- The docstring's revised net limits: a runner not named, given a bare `claude` (`mosh host
  claude`), passes; with a session flag or a prompt after it, it is denied.
- "Adopter action. None; a wired hook picks it up on the next pull."

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** the rest of `modelguard`'s reading (wrappers, shells, `awk`, the long-flag table,
the depth limit), which earlier passes covered, except where the new readers call into it or change
what it sees (the alias line sits in `classify`'s main path, and `script` now returns before the
generic unknown-head reading); the `Agent` half of the hook. The intent record's wider question of
whether a tmux rule could be safer is in scope only as far as this delta is its answer.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Is a per-runner reader with its own option tables the right shape, against a general rule, given
   that each table is a snapshot of one tool's options? Is "old and new agree on N real commands"
   evidence of no new false deny when the corpus may hold few or none of these runners at all?
2. **Correctness & quality.** Re-drive each claim above with a probe: payloads piped to the hook
   from your worktree (`python3 tools/modelguard.py`, never the installed copy), each with an
   expected allow or deny decided before you run it. Probe the runners' real option grammars from
   their own manuals (BSD and util-linux `script`, `dtach`, `abduco`, `zellij run` and its top-level
   options, `byobu`'s own subcommands), not from the tables. Record each overclaim against the text
   that makes it, including any claim no test row pins.
3. **Completeness / harvest.** Every surface that lists what the hook reads or misses (V3): the
   docstring's reading list and its "does not see" list, the README section, the changelog and the
   test tables, against the code. One home for each option table (V4). Find tests that would stay
   green on a broken reader by mutating a scratch copy of the tool (drop a table entry, drop the
   alias line, flip `script`'s file skip) and checking which rows go red.
4. **Security & privacy**, mandatory. At design altitude: the hook is a cost control that reads
   every Bash command a session runs; what does it print in a denial (does it echo command text
   that could carry a secret into a transcript), and does any new path read a file or the
   environment. At code altitude, the likely vectors for a parser of untrusted command text:
   unbounded recursion (the new readers call `offending` and `classify` with `depth + 1`; check the
   depth limit still binds), a slow or quadratic read on a long command, an exception that escapes
   and blocks or passes; check them against an open catalogue (OWASP ASVS V5 and V12, or
   equivalent), not memory. `/security-review` reads the session's pending diff, not this landed
   commit: aim it only by reproducing the diff in a scratch clone from a clean tree, or discharge it
   in one line with grounds and do the code-altitude read by hand. Never run it with this brief
   dirty. **The corpus measure reads private transcripts**: see the re-run obligation.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2026-11-29 UTC at `63bfebb1`, from
`tools/` in its worktree, under `nice`, single-process; results below. Check `uptime` first: other
passes run on this machine (load average about 23–28 when these ran).

```
cd tools && nice -n 10 python3 -m unittest test_modelguard
```

Observed: `Ran 14 tests`, `OK` (Python 3.14.6), about 50 s.

```
cd tools && nice -n 10 /usr/bin/python3 -m unittest test_modelguard
```

Observed: `Ran 14 tests`, `OK` (Python 3.9.6, the interpreter the live wiring named when briefed;
the tests launch the hook with `sys.executable`, so this line exercises the hook on that
interpreter), about 61 s. If your wiring names another interpreter, run the suite under that one
instead and say so. Note the suite is table-driven: 14 test methods carry many more rows; count the
rows the delta added yourself.

**The full suite** is the orchestrator's to run before this brief lands (`CONCURRENCY.md`
§ *Orchestrated queue runs*); a reviewer may re-run it single-process if load allows:
`cd tools && nice -n 10 python3 -m unittest discover -p 'test_*.py'`.
Observed for the orchestrator (`ae8b85f3`, this line's runner under `CONCURRENCY.md`), once,
niced, single-process, from `tools/` at HEAD `9932edb1` (this brief uncommitted), 2026-11-29
21:22–21:52 UTC (load average about 16–21 at start): `Ran 3737 tests in 1818.888s`, `OK`,
exit 0.

**The corpus measure.** The changelog claims old and new agree on 115,320 real commands from one
machine's transcripts. It reads private transcripts, so re-derive it **only** with a scratch script
in your scratchpad that loads the tool at `40b4c06b^` and at `40b4c06b` side by side, feeds each
the Bash commands from the local transcript store, and prints **counts only**: commands read, each
version's deny count, and the number of commands where the two disagree. Never print a command, a
path or any transcript content; if you need to characterise a disagreement, print the runner name
it was read under and nothing else. Also count how many commands in the corpus name any of the new
runners at all, by runner, counts only: that number bears on what the agreement can show. The
brief-writer did not run this.

## House rules for this run

- **Live systems:** read-only reads only. Never write to the live user config dir, its
  `settings.json` or the installed plugin copy the hook runs from; every probe runs the worktree's
  copy. A check that needs a live write is marked NOT RUN, with why. Do not install any of the
  absent runners to test them; probe their grammar from their manuals and mark live runs NOT RUN.
  No push beyond the orchestrator's own landing of the records, no write to GitHub.
- **Never print a secret** or any personal data. Transcripts are read only through a script that
  prints counts; quote none of their content.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside your
  worktree and scratchpad. Child repos are read-only and reported by count only, never by name or
  path.
- One heavy process at a time, foreground. Never run an installed tool by bare name from `PATH`:
  use `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write to a pointer or a commit subject before
  act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether it
  is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a finding is fixed before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever your
spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway, disclose what.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: the session log `docs/sessions/` (the authoring session's file is
`docs/sessions/2026-11-29-1930-headless-work-run-four-tool-items.md`; it states the corpus
result), the retired done ledger and session index rule 2 also names (absent from the tree when
briefed; `coldsweep` leaves them out regardless), every prior verdict in `docs/reviews/`, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (the queue pointer carries the author's
questions and test evidence), the delta commit's message body, and beyond its first line:

- `docs/roadmap/210-instruments-open-features/650-a-measurably-safer-tmux-rule-for-modelguard.md`
  (the intent record; the delta edits it, and its done note is the author's account)

The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a title.

**This brief's held sibling is not in the tree.** Whoever orchestrates the pass holds it outside
the repo and every worktree and releases it to you only after your act 1 is committed; by count it
holds 4 questions and 1 fact from the author, and 7 notes the brief-writer formed. Never look for
it in git history, other checkouts, scratchpads or temporary directories. Run by hand with no
orchestrator, you open it yourself, as a deliberate second act, after act 1 is committed, and
disclose when.

The delta's own docstring, comments, test rows, README section and changelog entry carry the
author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/650-a-measurably-safer-tmux-rule-for-modelguard.md \
  --also-exclude docs/ROADMAP.md \
  "modelguard|byobu|zellij|dtach|abduco|reattach-to-user-namespace"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first; work the lenses, your own assumptions and the re-run list.
Append your verdict below a `---` divider in THIS file: provenance repeated (how you were spawned,
your tier and the model you find yourself running as, any orchestrator with its spawn prompt, what
you read, the UTC day, the HEAD you pinned), per-lens answers, V1–V7 each answered or discharged
with grounds, each load-bearing assumption damaged or confirmed with its probe, a per-commit ledger
(read body-free yes/no, findings by id), findings with stable IDs (prefix `MR`: `MR1`, `MR2`, …),
severities (MAJOR / MODERATE / minor / note) and the *reproduced* / *risk* label, an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts and the MAJOR count first, a re-run ledger, a
live-behaviour ledger (each NOT RUN with its grounds), the method record `REVIEW.md`
§ *The lifecycle* requires, and a follow-up checklist. Then STOP: act 1 is committed, unrevised,
**before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen the delta commit's body. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
author's account, any finding formed at reconcile marked as such with an `MR` id after your last,
and the overall line restated, MAJOR count first. Never revise act-1 text. Then the sibling is
folded in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it. Under
the overall verdict, say plainly in two lines: whether the hook as it is wired today can refuse a
command the principal's sessions really run, and whether a model-less `claude` started through any
of the six named runners still gets through.
