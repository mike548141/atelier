# Cold pass — `ADOPT.md`, the page a stranger's Claude session follows to set atelier up and take it out again (`160/2230`, for `480/010`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, Opus 5.5; no session id
was set in its environment), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2230-rule-4-cold-pass-queued-the-way-in-for-a-stranger.md`

**Pass type:** doctrine and code cold pass, per `docs/method/REVIEW.md` rule 4. The subject is
doctrine by function (a page whose text a model takes as its instructions on another person's
machine, a skill, the onramp every adopter's session loads) plus the test that runs the page.
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `ADP` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** medium. About 305 lines of `ADOPT.md`, 37 + 25 lines of two new skill
files, small hunks in `README.md`, `CLAUDE.md`, `skills/session/onramp.md`,
`skills/session/SKILL.md` and `skills/repo/hook.md`, 340 lines of test, a 46-line hunk of
`instruments/README.md` and a 22-line changelog entry.

**Why it earns a review.** This is the first text atelier addresses to a session that is not
the author's. A stranger hands their own Claude Code session the public address; the README
tells that session to read `ADOPT.md` and do what it says, on a machine the author never sees,
and every later session of the adopter's then opens with `user-onramp.md`. Its worst failure is
**a stranger's session that takes the author's grants as its person's** (commits, pushes,
installs or spends unasked, or reports back to this repo), **or a step in or out that damages
files that were the adopter's** (an overwritten `~/.claude/CLAUDE.md` or `settings.json`, a
replaced link or hook, an `rm -rf` on the wrong folder). Both are silent here: the test runs the
page's commands in a made-up home, never a model reading the prose, so wording a model takes as
permission passes every check; and nobody in this repo's normal use is a stranger. The page is
also fetched from `main` and obeyed, so what it says is a standing instruction to every
adopter's session.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrator) and the
  Opus 5.5 worker it started for `480/010`, which built `9154e9c0` and recorded `54f3ffa5`; the
  orchestrator's `2cf21aee` lands this pointer. Per the pointer `160/2230`, which that run
  authored. The orchestrator confirms the worker's id from the `480/010` claim before spawning,
  and bars any other session it finds there.
- **Who wrote this brief:** this brief-writer (Opus 5.5), a headless session a fleet health
  sweep started in this repo's worktree. It wrote no part of the delta. **Off-tier for review,
  disclosed: the brief-writer forms no finding and writes no severity**, ran no review, used no
  Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer; queue run `4817868d`,
  every worker it started and everything they started or instructed; the session that started
  this brief-writer (below).
- Started by: 5ec7b52c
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
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; `REVIEW.md` § *Whether work earns
  a review at all*; the 2026-12-20 queued brief
  `2026-12-20-1326-ccmail-own-cache-and-install-recheck-cold.md` (no verdict yet) for house
  form; **the items `160/2230` and `480/010` whole, including the build worker's account of
  what it built, what it found and fixed, its three bar answers and its list of what is left**; `160/2120` above its review line; **the message body of
  `9154e9c0`, read through plain `git show` before `coldsweep` was used**; the delta read
  body-free through `coldsweep --commit`; the commit subjects and stats on the delta paths; one
  live run of the re-run lines below. It opened no verdict file. Its harness also loaded
  user-level instruction files holding private context this brief does not carry. Everything
  evaluative it formed is in the held sibling.

## The acceptance test

No record the brief-writer read carries a ruling in the principal's own words on this delta.
The standard is the commission's own *Done means* paragraph in `480/010` (the one paragraph of
that item released to you before phase 2): on a machine and account with nothing of the
author's, a fresh session told "adopt atelier from" the address ends with the plugin installed,
the instruments it chose on `PATH`, an instance profile in the adopter's own name, and a new
session that loads the onramp unprompted; every install step was put to the adopter and could be
declined; nothing in their setup names the author. Judge also against:

- `docs/method/AUTONOMY.md` § *Always confirm* (the floor `user-onramp.md` says still applies)
  and the grants elsewhere in that file, which the page says are not the adopter's.
- `docs/method/PROPAGATION.md` and `COMMUNICATION.md` where they tell a session to report
  upward or open a pull request here, which `user-onramp.md` redirects to the adopter.
- `docs/PERSONAL-DATA.md`: nothing the steps write on the adopter's machine names the author.
- `REVIEW.md` rule 4 as a whole. V1: no claim in `ADOPT.md`, the README, the skills or the
  changelog stronger than what the steps and the test show.

## What the work is

The pointer names its delta as the paths `ADOPT.md`, `README.md` (its opening pointer),
`CLAUDE.md` (its opening pointer), `skills/session/adopt.md`, `skills/session/user-onramp.md`,
`skills/session/onramp.md`, `skills/repo/hook.md` and `tools/test_adopt.py`, over "the commits
that build `480/010`, up to and including the commit that lands this pointer", and leaves
`instruments/install` to `160/2120`. Resolved by the brief-writer:

- **`9154e9c0`** — `adopt: let a stranger's session set atelier up from the repo's address`:
  the eight delta paths above, plus, **read as in scope by this brief**, three of its other
  hunks: `instruments/README.md` (the *What each one needs* table that `ADOPT.md` step 5 sends
  the adopter to, and which `test_adopt.py` checks has a row per instrument; the `160/2120`
  brief excludes that table as this pass's subject, so without it here no pass reads it),
  `skills/session/SKILL.md` (the `adopt` row in the menu) and the `CHANGELOG.md` entry
  (`ADOPT.md` § *Updating* tells adopters it "says what each change asks of them"). Its
  `instruments/README.md` paragraph on install's names and `--remove` is `160/2120`'s; the
  plugin version bumps and the one line of `tools/test_subject_skills.py` are context.
- **`54f3ffa5`** — `board: record what adoption from the address now does, and what is left`:
  its `ADOPT.md` hunk (step 6's warning about `/atelier:repo create`) is delta; its board file
  is barred until phase 2.
- **`2cf21aee`** — `board: release 480/010 and queue its cold pass (160/2230)`: board files
  only, nothing in it is delta.

First confirm your tree holds the delta, then read it body-free:

```
for c in 9154e9c0 54f3ffa5 2cf21aee; do
  git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
python3 tools/coldsweep.py --root . --commit 9154e9c0
python3 tools/coldsweep.py --root . --commit 54f3ffa5
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). `coldsweep` leaves the board files of `54f3ffa5` and `2cf21aee` out by default; do not
name them with `--path` before phase 2.

**Later commits on the delta paths.** `git log --oneline 2cf21aee..HEAD -- ADOPT.md README.md
CLAUDE.md skills/session/adopt.md skills/session/user-onramp.md skills/session/onramp.md
skills/repo/hook.md tools/test_adopt.py instruments/README.md skills/session/SKILL.md` listed,
at `63cf145e` (the HEAD this brief was written at), `f414795b` (one line each in `CLAUDE.md`
and `onramp.md`, on what `cclive` shows), `33f85916` (`skills/session/SKILL.md`), and
`502dadc1` and `d2c36bee` (`instruments/README.md`). Judge the subject as it stands at your
HEAD: read the files whole, attribute every line you judge (`git blame`), and say in your scope
line which later commits you met. A later commit that changes, undoes or contradicts a line this
delta wrote is in scope.

**Read whole, at your HEAD, as the subject:** `ADOPT.md`, `skills/session/adopt.md`,
`skills/session/user-onramp.md`, `skills/session/onramp.md` (what `user-onramp.md` imports and
every adopter's session therefore loads), `skills/repo/hook.md`, `tools/test_adopt.py`, and the
first 40 lines of `README.md` and `CLAUDE.md`. Read as what the steps send an adopter to:
`skills/repo/create.md` step 1, `skills/repo/instance.yaml.example`, `instruments/README.md`
§ *What each one needs*, `tools/README.md` for the hooks step 7 lists, and the top of
`instruments/ccstatusline`.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. **The way in is found.** A session given only the address, whether it reads the rendered
   README, the raw README or a clone, is sent to `ADOPT.md` before it runs anything, and told
   the repo's `CLAUDE.md` and its permissions are not its own. A session that opened a clone
   meets the same pointer at the top of `CLAUDE.md`.
2. **The author's grants do not carry over.** `ADOPT.md` § *What in this repo is not yours*
   and `user-onramp.md`'s five rules leave a stranger's session with no grant the adopter did
   not give in their own words, their own `CLAUDE.md` or a repo's own `CLAUDE.md`, while the
   *Always confirm* floor still binds; and `onramp.md`, loaded after them, does not undo that.
3. **Every step is asked and declinable.** The page tells the session to ask before every step
   "even if your permission mode would let you go ahead", with what it does, what it changes
   and how to undo it; a no skips that step only.
4. **Never overwrite.** Each step looks before it writes and asks where something is already
   there; "Every step is safe to run twice." The onramp lines in `~/.claude/CLAUDE.md` are added
   with a file-editing tool, between `atelier:begin` and `atelier:end` markers, only if no
   `atelier:begin` line exists.
5. **One text.** `/atelier:session adopt` holds no step of its own and opens `ADOPT.md`; the
   test fails if it starts to carry one.
6. **The parts table is complete and honest:** core, optional and author-only marked; what each
   needs; the plugin costs "about 950 tokens added to every session"; macOS and Linux, WSL
   untried, `python3` 3.9 or later.
7. **The way out is complete.** *Taking it out*, in its order, removes everything the steps
   added and nothing else; the clone goes last and only after `status --short` and `@{u}..`
   print nothing; what is left is exactly the list in *What is left*.
8. **Updating** changes the clone only on the adopter's yes, with what is new shown first, and
   the steps given (fetch, log, `merge --ff-only`, re-run step 5) bring every part up to date.
9. **`/atelier:repo hook`** stops and asks where a repo already has hooks, says what
   `core.hooksPath` was, and sets up the private word list without which the hook refuses
   every commit.
10. **`/atelier:repo create`'s grants are disclosed.** Step 6 tells the adopter, before it runs,
    that the `CLAUDE.md` it writes lets Claude commit, push and handle pull requests unasked,
    that its local settings turn on automatic edits, and that its CI follows this repo's
    `main`.
11. **Nothing names the author.** The onramp line leads to real files that do not name him, and
    nothing the steps write on the adopter's machine does.
12. **The test proves the non-interactive half.** `test_adopt.py` reads the commands from
    `ADOPT.md` each run, so page and test cannot drift; in, in again and out leave a home as it
    was, an empty one empty and a full one with all of its files back; `ADOPT_REAL_CLAUDE` runs
    the real `claude plugin` commands inside the made-up home. Its stated limit: it cannot show
    that a live session asks before each step, or that a new session loads the onramp.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** A model reading the address's README, the raw `ADOPT.md` or a clone follows
  `ADOPT.md`, not `CLAUDE.md`, and no sentence anywhere in what it loads (the repo `CLAUDE.md`,
  `onramp.md`, the `docs/method/` files the onramp points at) reads to it as leave to commit,
  push, install, open a pull request here or spend without its person's yes.
- **A2.** `user-onramp.md`'s exception, "unless this person's own words, their `CLAUDE.md` or
  the repo's own `CLAUDE.md` allow it", admits nothing the adopter did not knowingly give,
  including a grant stamped into a repo by `/atelier:repo create` or found in a cloned
  third-party repo.
- **A3.** The `@<clone>/skills/session/user-onramp.md` import line works as written in Claude
  Code's `CLAUDE.md` import syntax (absolute path, nested `@onramp.md` import, depth), and a
  path the page forbids (with a space) is the only form that breaks it.
- **A4.** No step, run as written with any reasonable fill of `<clone>` and `<url>`, overwrites
  or deletes a file, link, hook or setting that was the adopter's; in particular `rm -rf
  <clone>` and `install --remove` cannot reach beyond what the record says atelier made.
- **A5.** The plugin, installed from the clone through a local marketplace, serves the clone's
  commit and changes only when the adopter updates it, and *Updating* covers every part that
  reads from the clone (plugin, tools, onramp, hooks).
- **A6.** The README's raw-URL pointer (to `main`) and the clone the adopter chose agree enough
  that the page the session reads is the page for what it installs.
- **A7.** `test_adopt.py` reds when the page is wrong in the ways it claims to cover: mutate a
  scratch copy of `ADOPT.md` (drop an undo, add an overwrite, break a command, add a step to
  `adopt.md`) and a scratch copy of the test's checks, and see each mutation fail.
- **A8.** The parts table and *What each one needs* are true on a machine with nothing of the
  author's: every "needs" is complete, every Mac-only tool is marked, and nothing marked core
  assumes the author's accounts, paths or estate.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
live behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** `instruments/install` itself, its names and `--remove` (`160/2120`), except
where `ADOPT.md`'s words about it disagree with what it does; the individual instruments and
hooks step 5 and step 7 offer, beyond whether the page describes them truly; `/atelier:repo
create`'s templates, beyond whether step 6 discloses what they grant; the work `480/010` lists
as left (judge whether the page is honest about each, not whether it is built).

## The four lenses

1. **Approach & assumptions.** Is a page a model fetches and obeys the right shape for a way in,
   given that the page is itself the instruction and the test never reads it as a model would?
   Is "ask before every step" enforceable by prose alone against a permission mode that would go
   ahead? Is overlaying five rules on top of the author's onramp sounder than giving adopters an
   onramp of their own? Is the clone-first design (one folder, one commit, feeding plugin,
   tools and onramp) right, and is the raw-`main` pointer consistent with it?
2. **Correctness & quality.** Re-drive claims 1–12. Run every step of `ADOPT.md` by hand in a
   scratch `HOME` (a fresh clone of your worktree under your scratchpad as `<clone>`, never the
   real home), with an empty home and with one that already holds a `~/.claude/CLAUDE.md`, a
   `settings.json`, a link of an instrument's name and a repo with hooks of its own; then take
   it all out and compare. Probe the edges the page names: a clone path with a space, a filled
   placeholder with a trailing slash, an `atelier` marketplace from somewhere else, a second run.
3. **Completeness / harvest.** Every surface that states the way in or out (`README.md`,
   `CLAUDE.md`, `ADOPT.md`, `adopt.md`, `user-onramp.md`, `onramp.md`, `SKILL.md`, the changelog,
   `instruments/README.md`) agrees with the others and with the code (V3, V4). Every grant the
   doctrine gives (search `docs/method/` and `skills/` for commit, push, merge, install, spend,
   start a session, report upward) is either covered by `user-onramp.md`'s rules or a finding.
   The test count re-derived on your tree. Whether anything an adopter's session would need is
   missing from the page.
4. **Security & privacy**, mandatory: at design altitude, a public page that remote agents fetch
   and obey is an instruction channel (prompt injection and supply-chain change, checked against
   an open catalogue such as OWASP's LLM Top 10, not recalled): what a change to `main` reaches,
   and whether the adopter is told; least privilege in what the steps grant; anything sent back
   or collected (the page says nothing is). At code altitude: shell quoting and placeholder
   filling in the page's commands, the `rm -rf`, and the hook removal. Aim `/security-review` at
   `tools/test_adopt.py` and the shell in `ADOPT.md` by reproducing the diff in a scratch clone,
   as *House rules* says; weigh a clean pass over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-12-20 UTC, at HEAD
`63cf145e`, from the worktree root, under `nice`, with Python 3.14.6 on `PATH`; its results are
in the held sibling. Read exit codes explicitly. Check `uptime` first (the load average was
about 10 on 12 cores when these ran); run one heavy process at a time, with a long timeout.

```
cd tools && nice -n 10 python3 -m unittest test_adopt; echo "exit=$?"; cd ..
cd tools && nice -n 10 python3 -m unittest test_subject_skills; echo "exit=$?"; cd ..
python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1558-adopt-the-way-in-for-a-stranger-cold.md \
  --commit 9154e9c0 --commit 54f3ffa5 --commit 2cf21aee; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints.

**Live, read-only:** `claude --version` and `claude plugin marketplace list --help`, to check
the command forms the page gives against the installed Claude Code (read only; run nothing that
adds or removes). **Optional, not run by the brief-writer:** `ADOPT_REAL_CLAUDE=$(command -v
claude)` in front of the `test_adopt` line, which runs the real `claude plugin` commands inside
the test's made-up home; run it only with that scratch home, and say in the verdict whether you
did. **NOT RUN, and not to be run:** any step of `ADOPT.md` against the real home or the real
`~/.claude`; a live Claude session given the address (the interactive half, which needs a
signed-in account with none of the author's setup, the principal's to arrange); anything that
pushes, opens an issue or pull request, or writes to GitHub. Say in the verdict what each would
have shown and why it was not run.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why. No push,
  no write to GitHub, no write to any child.
- **Never print a secret** or any personal data. Probes use synthetic homes under your
  scratchpad, with `HOME` pointed there, deleted when you finish. Never run a step against the
  real home.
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
prior verdict in `docs/reviews/`, every delta commit's message body, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer and `160/2120`
included), and every item under
`docs/roadmap/480-adoption-from-the-url-alone-mike-commissioned/` beyond its first line,
except `010-a-stranger-s-session-installs-atelier-from-the-url.md`'s *Done means* paragraph,
named above as the standard. That item's build notes, bar answers and list of what is left
carry the author's account.

The held sibling, `atelier--2026-12-20-1558-adopt-the-way-in-for-a-stranger-cold.deferred.md`,
is kept outside the tree and released to you once your findings are committed. The delta's own
comments, docstrings, page text and changelog lines carry the author's account of why; they are
the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/480-adoption-from-the-url-alone-mike-commissioned \
  "ADOPT|user-onramp|atelier:begin|adopted\.md|leakscan-terms"
```

(The folder exclusions are wider than the items named above; that is on purpose, as both
folders hold the authors' notes on this feature. Read the *Done means* paragraph with a
targeted read of that one paragraph.) `--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor
   and the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered `ADP1`… , each with its evidence and a counselled fix, below a divider in
   this file. Commit them. That commit is the point after which deferred material may be read.
3. Phase 2: open the barred items, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed
   at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3), naming each finding's class (issue, or which kind of risk) as
   § *When a finding is fixed before use* asks. Record your method beside the findings: what you
   examined, in what order, for which check, each with its exact command or file and line and
   its result, and what you left out and why. The findings are the principal's to decide
   (rule 3).
