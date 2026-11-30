# Cold review — `ccclose` counts a subagent's background shells, and a worker's wait must be able to end (`160/1910`)

**Status: WITHDRAWN — never run on its own; Mike ruled 2026-11-30 that its delta joins `160/1710`'s pass.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1910-rule-4-cold-pass-queued-ccclose-reads-subagent-shells.md`

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4: a close check
every session trusts to say nothing it launched is still running, and a bound every worker
dispatch carries (the queue pointer's words).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Size of this pass:** small to medium: one commit, about 74 lines of code, 72 lines of tests, 22
lines of design note, 7 of manual, 24 of `CONCURRENCY.md`, 5 of the dispatch skeleton and 14 of
changelog.

## Spawn provenance

- **Author of the work under review:** principal-opened session `a2097e54` (`atelier-b2`, Opus
  5.5, opened by `/atelier:work run`) and the Sonnet worker it dispatched, which wrote the delta
  (per the queue pointer and the intent record's claim line, worktree `atelier-qr-a209-waits`).
  The author queued this pass and neither briefs nor takes it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, which the principal's review drain started 2026-11-29, writing briefs only. Neither
  wrote any part of the delta. **Off-tier for review, disclosed: the brief-writer forms no finding
  and writes no severity**, ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `a2097e54`, its Sonnet worker and everything
  else it started or instructed (the authors); `8a554ca5` and its workers, this brief's writer
  among them (whoever writes a brief does not run it).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its orchestrator:
  the item numbers, the house rules for writing a brief, where the held sibling goes, and a
  correction to how this provenance names the brief-writer. It carried no framing of the delta. No
  author session contacted the brief-writer.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; the queue pointer `160/1910` whole; the intent record `210/690` whole,
  **including its done note, its stated gap and its answers to the review bar's three questions**
  (the author's account); the delta read body-free through `coldsweep`; a grep of the tree for the
  wait rules' mirror sites; `REVIEW.md` and the brief skill; two earlier briefs, down to their
  verdict dividers, for house form. It did **not** open any prior verdict, any session file, or
  the delta commit's message body. Its harness also loaded user-level and repo instruction files,
  which hold private context this brief does not carry. Everything evaluative it formed is in the
  held sibling.

## The acceptance test

No record the brief-writer read carries a ruling of the principal's on this design. Judge the work
against what it claims (code comments, design note § check 15 leg 2, manual, changelog, tests),
against the hazard it exists to guard (a worker's background shell left running after the worker
stopped, unseen at close), and against `docs/method/CONCURRENCY.md` § *Orchestrated queue runs*,
which the doctrine half amends. A close check must not state that nothing is running more strongly
than its evidence holds (V1 applies to the tool's output as much as to prose), and a rule every
worker is handed must be followable on the machine it is handed on.

## What the work is

- **`1de3ef1f`** — `ccclose, concurrency: count a subagent's background shells; waits must be able
  to end (210/690)` (2026-11-28 01:46 +1300, on `main`). The pointer's bound is every commit on
  `main` after `6051b8a8` up to and including `7b46a16a`, the commit that lands the pointer; on the
  delta's paths that range holds this one commit.

Delta paths:

- `instruments/ccclose`, `instruments/ccclose.test.js`, `instruments/ccclose.design.md`,
  `instruments/man/ccclose.1`, `docs/method/CONCURRENCY.md` (§ *Orchestrated queue runs*: the new
  paragraph *A wait the worker writes must be able to end* and the edit to the dispatch-prompt
  sentence), `docs/method/session-open/dispatch-brief.md`, `CHANGELOG.md`.

The commit also edits the board index and the intent record; both are barred until act 2.

First confirm the tree holds the delta, then read the commit body-free:

```
git merge-base --is-ancestor 1de3ef1f HEAD; echo $?
git merge-base --is-ancestor 7b46a16a HEAD; echo $?
git log --oneline 6051b8a8..7b46a16a -- instruments/ccclose instruments/ccclose.test.js \
  instruments/ccclose.design.md instruments/man/ccclose.1 docs/method/CONCURRENCY.md \
  docs/method/session-open/dispatch-brief.md CHANGELOG.md
python3 tools/coldsweep.py --root . --commit 1de3ef1f --path instruments/ccclose \
  --path instruments/ccclose.test.js --path instruments/ccclose.design.md \
  --path instruments/man/ccclose.1 --path docs/method/CONCURRENCY.md \
  --path docs/method/session-open/dispatch-brief.md --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff, and
reading is atomic (rule 1). When briefed, the `git log` line printed `1de3ef1f` alone.

Then see what has landed on those paths since the bound, and read it the same way only as far as it
bears on this delta at HEAD: `git log --oneline 7b46a16a..HEAD -- instruments/ccclose
instruments/ccclose.test.js instruments/ccclose.design.md instruments/man/ccclose.1
docs/method/CONCURRENCY.md docs/method/session-open/dispatch-brief.md`. When briefed, at
`78bf586e`, it printed one commit, `9e42ddcb` (`ccclose: judge a helper's "early" start against
its parent harness, not the first prompt`), which is outside this delta.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- A subagent's own Bash calls live in `<session>/subagents/agent-<id>.jsonl` "in the same record
  shapes as the parent's", and the parent's log never held its background launches.
- A census of 2026-11-27 over 140 subagent background launches found every one ended or stopped
  once both logs are read together, 21 of them only in the parent's log, "and none in neither"; so a
  launch is judged by the two logs together.
- A child's queue run left 21 shells running (the oldest 5 h 10 min) while the check reported 0.
- Subagent shells fold into the existing `background` count, so "no field is added" and the field
  set holds.
- "An unreadable agent log makes the line unknown", never a pass.
- "Only the background leg is read from a subagent's log"; a detached `&`, `nohup` or `setsid` a
  subagent ran is left to leg 1's process read.
- A shell still running reads "no terminal notification", which cannot tell a never-ending loop
  from a command legitimately still working (stated as a limit).
- The parse is "cheap on purpose": a line is parsed only if it can carry a launch, a stop, a
  notification, or a result while a launch awaits one.
- Doctrine: three rules make a worker's wait able to end (no `pgrep -f` on a pattern the loop
  contains, with `[m]ake` or the PID as the fix; no wait on a marker the command does not print;
  a timeout on every wait), and the dispatch skeleton carries them. The skeleton's line adds "Leave
  no background process running when you finish."
- Changelog: "Adopter action. None; the new dispatch-brief line is picked up the next time a run
  copies the skeleton."

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** every other check `ccclose` runs, and check 15's other legs, except as this delta
changes what they see or count; `9e42ddcb` and any later commit to these paths; the rest of
`CONCURRENCY.md`. The work's own stated gap (detached launches inside a subagent) is in scope as a
claim: judge whether it is stated where a reader of a clean line would meet it.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Is reading each agent's log the right evidence for a subagent's shells, and is "either log shows
   it ended" the right rule? Is a still-running shell rightly a *fail* of the close, against a
   close that must not be blocked by a legitimate long job? Is a written rule the right remedy for
   the wait loops, against a mechanical one?
2. **Correctness & quality.** Re-drive each claim above with a probe on synthetic fixtures under
   your scratchpad: how notifications from the two logs are merged (which wins on a conflict, and
   does order or timestamp matter), how stops in either log are matched, what happens with nested
   agents, a log that is a directory, a log mid-write, an empty `subagents/` folder. Record each
   overclaim against the text that makes it, including any claim the tests do not pin.
3. **Completeness / harvest.** Every surface that states the wait rules or the dispatch bounds
   (V3): `CONCURRENCY.md`, the skeleton, and any skill or prompt that stamps a dispatch from it; the
   rule set's one home (V4), including any rule the skeleton states that the canonical paragraph
   does not; no contradiction between code, design note, manual and changelog (V5). Find tests that
   would stay green on a broken delta by mutating a scratch copy.
4. **Security & privacy**, mandatory. At design altitude: the check reads every subagent log of a
   session and prints command text from them into close records, which a public repo's session
   pastes; what can a command line carry into a record (a token on a command line, a private path),
   and is it clipped or masked? At code altitude, the likely vectors for a tool that parses
   untrusted JSONL written by other processes: a record crafted to steer the parse (a fake
   notification inside a tool result, a `tool_use_id` collision across agents), unbounded reads.
   Check them against an open catalogue (OWASP ASVS V5, or equivalent), not memory. The doctrine
   half: does any wait form it recommends kill or match something outside the worker's own scope
   (`CONCURRENCY.md` § *the machine is shared*)? `/security-review` reads the session's pending
   diff, not this landed commit: aim it only by reproducing the diff in a scratch clone from a clean
   tree, or discharge it in one line with grounds and do the code-altitude read by hand. Never run
   it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2026-11-29 UTC at `78bf586e`, from the
worktree root, under `nice`, single-process; results below. Check `uptime` first: other passes run
on this machine, and the suite is slow under load.

```
nice -n 10 node --test instruments/ccclose.test.js
mandoc -T lint -W style instruments/man/ccclose.1; echo $?
```

Observed: `tests 165`, `pass 165`, `fail 0`, exit 0, in 480 s, started 2026-11-29 20:14 UTC at a load average near 17 (an earlier attempt under load near 200 was stopped by the brief-writer's own time limit after about 20 minutes, unfinished; that is load, not a result). `mandoc` printed nothing and exited 0.

**The census.** "140 subagent background launches", "21 only in the parent's" and "none in
neither" are asserted proofs in scope. Re-derive them read-only from the local transcript store if
you can, with `instruments/ccclose --json` against sessions that have subagents, or a scratch
script that prints counts only, never content. If the store has moved or the method cannot be
recovered, say what you measured instead and how it differs. The brief-writer did not run this.

**The live proof.** If the store holds a session whose subagent left a background shell, run
`instruments/ccclose --session <that id> --json` from your worktree, read-only, and record check 15's
`counts` and the subagent lines' state only (no command text). If none exists, say so. You may
construct one safely: in your own session, a subagent that starts a harmless `sleep` in the
background and is then stopped by you, with `ccclose` read before and after; disclose it. Do not
touch any other session's shells. The brief-writer did not run this.

**The doctrine's own forms.** Each wait form the doctrine recommends should be run once in a
scratch shell on this machine and shown to end: the bracketed `pgrep -f`, `kill -0 <pid>`, and
whatever the doctrine means by "give every wait a timeout". Record the exact commands and exit
codes. The brief-writer did not run these.

## House rules for this run

- **Live systems:** read-only reads only. No write to any transcript, no stop of any shell or
  process you did not start. A check that needs a live write is marked NOT RUN, with why. No push
  beyond the orchestrator's own landing of the records, no write to GitHub.
- **Never print a secret** or any personal data. Other sessions' transcripts are read only through
  `ccclose` or a script that prints counts and types; quote none of their content.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside your
  worktree and scratchpad. Child repos are read-only and reported by count only, never by name or
  path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by bare
  name from `PATH`: use `instruments/<x>` or `python3 tools/<x>.py` from your worktree.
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

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every prior
verdict in `docs/reviews/` (prior passes on `ccclose` included), every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title, the delta commit's message body, and
beyond its first line:

- `docs/roadmap/210-instruments-open-features/690-worker-background-waits-never-end-and-ccclose-misses-them.md`
  (the intent record; it carries the author's account of the build, its stated gap and its answers
  to the review bar's three questions)

The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a title.

**This brief's held sibling is not in the tree.** Whoever orchestrates the pass holds it outside
the repo and every worktree and releases it to you only after your act 1 is committed; by count it
holds 13 questions and 5 facts. Never look for it in git history, other checkouts, scratchpads or
temporary directories. Run by hand with no orchestrator, you open it yourself, as a deliberate
second act, after act 1 is committed, and disclose when.

The delta's own comments, design note, manual, doctrine paragraph and `CHANGELOG.md` entry carry
the author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/690-worker-background-waits-never-end-and-ccclose-misses-them.md \
  --also-exclude docs/ROADMAP.md \
  "readSubagentShells|subShells|subUnreadable|run_in_background|pgrep -f|must be able to end"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first; work the lenses, your own assumptions and the re-run list.
Append your verdict below a `---` divider in THIS file: provenance repeated (how you were spawned,
your tier and the model you find yourself running as, any orchestrator with its spawn prompt, what
you read, the UTC day, the HEAD you pinned), per-lens answers, V1–V7 each answered or discharged
with grounds, each load-bearing assumption damaged or confirmed with its probe, a per-commit ledger
(read body-free yes/no, findings by id), findings with stable IDs (prefix `SS`: `SS1`, `SS2`, …),
severities (MAJOR / MODERATE / minor / note) and the *reproduced* / *risk* label, an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts and the MAJOR count first, a re-run ledger, a
live-behaviour ledger (each NOT RUN with its grounds), the method record `REVIEW.md`
§ *The lifecycle* requires, and a follow-up checklist. Then STOP: act 1 is committed, unrevised,
**before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen the delta commit's body. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
author's account, any finding formed at reconcile marked as such with an `SS` id after your last,
and the overall line restated, MAJOR count first. Never revise act-1 text. Then the sibling is
folded in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it. Under
the overall verdict, say plainly in two lines: whether a session can still read "ready to close"
over a background shell one of its subagents left running, and whether a worker following the wait
rules as written, on this machine, writes a wait that ends.
