# Cold review — the floor's drift check finds atelier by setting; a reading cost owes a rotation; three `PROPAGATION`/`EVIDENCE` corrections folded in (`160/1540`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1540-rule-4-cold-pass-queued-floor-drift-by-setting-and-record-rotation.md`

**Pass type:** a rule-4 doctrine cold pass per `docs/method/REVIEW.md`. The floor region of
`PROPAGATION.md` is copied verbatim into every child's `CLAUDE.md`, so its drift command is
doctrine by function (rule 3) wherever it is stamped.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Size of this pass:** medium: two content commits, about 190 changed lines across 9 files, half of
it doctrine prose and 57 lines of tests.

## Spawn provenance

- **Authors of the work under review:** queue run `78ca9153` (Opus 5.5, principal-opened,
  2026-11-16 UTC) and the worker it dispatched, which wrote `da6d8dfd`; queue run `08cd3b95`
  (Opus 5.5, principal-opened, 2026-11-20 UTC) and its Sonnet worker, which wrote `a614678f`.
  Session `4ce066ba` folded the second part into this pass (board `460/040`) and wrote no delta.
- **Who wrote this brief:** a `claude-opus-5-5` subagent worker of headless brief-writer
  session `8a554ca5`, started 2026-11-29 UTC by the principal's review drain. It wrote none of this delta, ran no
  review and used no Fable model. **Off-tier for review, disclosed:** it forms no finding and
  writes no severity; everything evaluative it formed is in the held sibling.
- **Barred from running this pass:** `8a554ca5` (whoever writes a brief does not run it);
  `78ca9153`, `08cd3b95` and everything either started; `4ce066ba`.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its orchestrator:
  the item numbers, the paths of the house-form briefs, and the rules of the brief-writing round.
  It carried no framing of the work. No contact with any author session.
- **Approval on the item:** the principal, 2026-11-17 UTC, his pick verbatim *"API credit if
  parity"*, so a pass that cannot reach laptop parity on that lane waits for his weekly drain;
  this brief is written for that drain. The folded part carried no approval of its own.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An orchestrator may hold the context partition and commit the records
  off-tier, only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict.
- ⚠️ **Brief-writer's exposure, disclosed:** the queue pointer of `160/1540` and the folded
  `160/1650`, whole; the five intent records whole, including their DONE notes (the authors'
  account); both content commits read body-free through `coldsweep`; the HEAD text of the paths
  below; the retirement commit `b68cf410` on `RECORD.md`, body-free; the registry entry for
  `stampscan` in `tools/floor.py`; the house-form briefs named by its orchestrator. It did not open
  any prior verdict, any commit body or the session log.

## The acceptance test

A drift check that does not run must never read as "current" (`PROPAGATION.md` § *The mechanism*,
point 4: *a fetch error is no result, not no drift*). A doctrine sentence that names a mechanism
must be true of the code it names (`REVIEW.md` V1). The principal's rulings that bind here: *no
arbitrary line or size limits* (2026-10-05, quoted in `RECORD.md`), and the retirement of the
one-file session index with his words quoted in `RECORD.md` § *The session log* (2026-11-20).
No record the brief-writer read carries a ruling of his on the drift command's key itself.

## What the work is

Two content commits and one board commit:

- **`da6d8dfd`** — `propagation: the floor's drift check finds atelier by setting, not ../;
  rotation by reading cost (320/180)`. `docs/method/PROPAGATION.md` (point 4 of § *The mechanism*
  and the floor's *Source & drift* bullet), `docs/build/templates/CLAUDE.md`,
  `skills/create-repo/SKILL.md`, `tools/README.md`, `tools/test_estate.py`, `CHANGELOG.md`,
  `docs/method/RECORD.md` § *The session log*.
- **`a614678f`** — `method: correct EVIDENCE 17's no-guard premise; say what only the parent
  runs; word the mid-edit tree case`. `docs/method/EVIDENCE.md` §17 and three new paragraphs in
  `docs/method/PROPAGATION.md` § *Enforcement propagates too*.
- **`e1534c27`** — board only (closes `115/440`, `320/040`, `115/410`, queues `160/1650`). Nothing
  in it is the delta; do not read it.

Confirm the tree holds both content commits before any reading (each must print `0`):

```
git merge-base --is-ancestor da6d8dfd HEAD; echo $?
git merge-base --is-ancestor a614678f HEAD; echo $?
```

Read each commit body-free:

```
python3 tools/coldsweep.py --root . --commit da6d8dfd
python3 tools/coldsweep.py --root . --commit a614678f
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). With no `--path`, `coldsweep` leaves the board files `da6d8dfd` also touched (the
intent records and this pointer) out, which is what you want.

**What has moved on these paths since, read off the tree at `78bf586e`.** Read each body-free,
only as far as it bears on this delta at HEAD:

- `skills/create-repo/SKILL.md` no longer exists: the `/atelier:` rename (`0c67dc0f`, `450/020`)
  moved its stamp check to `skills/repo/create.md` (lines 186–194 at `78bf586e`). Judge the moved
  copy.
- `docs/method/RECORD.md` § *The session log*: `b68cf410` retired `SESSIONS.md` and, with it, the
  rotation rule and the `115/330` trigger this delta wrote (`010/270`, the principal's words quoted
  in the section). The rotation half of this pass therefore has no live text at HEAD; see *Scope*.
- `docs/method/PROPAGATION.md` § *Enforcement propagates too*, the `stampscan` bullet of *What the
  parent runs alone*: rewritten by `23af6cd4` (`020/110`), which wired `stampscan` warn-only into
  every child. That rewrite is the subject of pass `160/1900`; here it bears only on whether the
  section's three-way split still holds.
- `git log --format='%h %ad %s' --date=iso da6d8dfd..HEAD -- docs/method/PROPAGATION.md
  docs/method/EVIDENCE.md docs/build/templates/CLAUDE.md skills/repo/create.md tools/test_estate.py`
  lists the rest; at `78bf586e` it named 10: `f0661fd6`, `23af6cd4`, `10b32435`, `0c67dc0f`,
  `dae1786d`, `b68cf410`, `a614678f`, `50c04052`, `4b9c0be3`, `c6b1432e` (the floor bundle
  `c6b1432e` and `50c04052` are pass `160/1590`'s subject; read them only as they bear on the drift
  bullet). `tools/README.md` has 51 later commits, nearly all on other tools' sections: read only
  its `estate.py` section at HEAD.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (atelier's
`CLAUDE.md` step 4); the log is on rule 2's barred list.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the authors' claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- The drift command, `A="${ATELIER_TOOLS:-$(git config hooks.atelierTools)}/.."; git -C "$A"
  fetch -q && git -C "$A" log --oneline <PIN>..origin/main`, "resolves from a worktree too",
  because the setting "is absolute and shared by every worktree of the child".
- "With the setting unset the path is `/`, and git says so on stderr and exits non-zero rather
  than printing nothing."
- The setting "names atelier itself" (`tools/README.md`), so `<setting>/..` is atelier's checkout.
- The test class `FloorDriftCheckFromAWorktree` runs the command "as the floor prints it",
  extracted from `PROPAGATION.md`'s floor region.
- `create-repo`'s stamp check runs "the same form", with `ATELIER_TOOLS` exported until step 6
  bakes the git config.
- (Rotation, at the commit) "A reading cost owes a rotation, never a length"; the trigger is "the
  house reading, not a ruling".
- `EVIDENCE.md` §17: a `PreToolUse` hook is handed the Bash command text before it runs;
  `modelguard` denies a `claude` start naming no model and reads the Agent tool's `model`;
  `secretguard` denies a command whose printing stage names a secret file; "both hooks above let a
  payload they cannot read through, so a hook fails open"; neither reads for a chained check.
- `PROPAGATION.md`, the called gate: a child's hook finds scanners "through `hooks.atelierTools`,
  a path to the parent's checkout on disk, not a ref or a SHA"; the trust note in
  `tools/pre-commit.sample` "answers a different threat"; the worktree default narrows the
  exposure; "No occurrence is recorded".
- `PROPAGATION.md`, what the parent runs alone: `blockscan` is parent-only by nature because
  "every path its map names exists only in atelier, so a registry line would exit 2 in every
  child"; commit-signature verification "runs in every child too, through `floor.yml`".

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

- **The drift command** at HEAD in every place it is stamped or restated (V3): the floor bullet,
  point 4, the template, `skills/repo/create.md`, and the children's stamped copies as far as you
  can read them read-only (report by count only, never by name or path).
- **The rotation half** has no text at HEAD. Check that no surviving surface still states the
  `115/330` trigger or a rotation of `SESSIONS.md` as live doctrine (V3, V5). Whether the trigger
  was right is moot unless something still carries it; if something does, that is in scope.
- **The three folded paragraphs** at HEAD, against the code and workflows they describe.

**Non-goals:** the tools half of `320/180` (`c1af4465`, `tools/estate.py`), the children's own
`../atelier` references (`320/660`), the floor bundle `c6b1432e`/`50c04052` (pass `160/1590`), and
`23af6cd4`'s `stampscan` wiring (pass `160/1900`), except as each bears on this delta at HEAD.
Building a chain-reading hook (§17's open question) is not in scope; whether §17 states it
honestly is.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Is the hooks' tools setting the right key for "where is atelier", given every way that setting
   is written across the estate (by hand, by `skills/repo/hook.md`, by `create.md`, by a plugin
   install)? Was `ATELIER_ESTATE_ROOT` the better key, as the item asks? Is `/..` falling to `/`
   a designed failure or a coincidence the doctrine now leans on? Is the three-way split of
   parent-only checks a test a session can apply, or a description of today's CI?
2. **Correctness & quality.** Re-drive every claim above against the code and a scratch fixture.
   Record each overclaim against the text that makes it, including claims the tests do not pin.
   Mutate a scratch copy of the floor bullet and of `test_estate.py` to find tests that stay green
   on a broken command.
3. **Completeness / harvest.** Every surface that states the drift command, the setting's
   resolution order, or the session index's rotation (V3); one home for the setting's resolution
   order (V4); no contradiction between point 4, the floor bullet, `tools/README.md`, the hook
   skill and the folded paragraphs (V5).
4. **Security & privacy**, mandatory. At design altitude: the command runs `git fetch` and `git
   log` in whatever directory a git config value or an environment variable names, at every
   session start in every child; what can steer that value, and what runs when it is steered (git
   config hooks, `core.fsmonitor`, a crafted `.git` above the path)? The called-gate paragraph is a
   supply-chain statement: check it against an open catalogue (OWASP Top 10 A08, software and
   data integrity failures, or ASVS V10/V14). At code altitude, shell quoting in the stamped
   command. `/security-review` reads a session's pending diff, not this delta: reproduce the two
   commits' diffs in a scratch clone to aim it, or discharge it by grounds and read by hand. A
   clean pass over markdown is definitionally empty; weigh it as nothing. Never run it with this
   brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** In every child that carries the floor, `hooks.atelierTools` is set, absolute, and names
  `<atelier checkout>/tools`, so `<value>/..` is a git checkout of atelier with an `origin` whose
  `main` holds the pin.
- **A2.** When the value is unset or names a directory that is not atelier, the command exits
  non-zero with a message on stderr, and never exits 0 with empty stdout.
- **A3.** `git -C "$A"` from a linked worktree of the child reads the same `hooks.atelierTools` as
  the main checkout (worktree-scoped config, `extensions.worktreeConfig`, is not in play).
- **A4.** The regex in `FloorDriftCheckFromAWorktree.floor_command` extracts exactly the command a
  session reads in the bullet, so the tests exercise the text that ships.
- **A5.** `blockscan`'s map names only paths that exist in atelier alone; commit-signature
  verification runs in every child through `floor.yml`.
- **A6.** `modelguard` and `secretguard` each fail open on a payload they cannot read, and neither
  reads for a check chained to an act.
- **A7.** No surface at HEAD still prescribes a `SESSIONS.md` rotation.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line below once, 2026-11-29 UTC, at `78bf586e`, from
the worktree root unless stated, under `nice`, one process at a time (Python 3.14.6, git 2.50.1
(Apple Git-155)). Read exit codes explicitly. Check `uptime` first.

```
cd tools && nice -n 10 python3 -m unittest test_estate
```
Observed: `Ran 27 tests`, `OK`.

```
cd tools && nice -n 10 python3 -m unittest test_estate.FloorDriftCheckFromAWorktree -v
```
Observed: `Ran 3 tests`, `OK` (the three named in the claims).

```
nice -n 10 python3 tools/stampscan.py --root . docs/build/templates/CLAUDE.md
```
Observed: exit 0, `1 stamped block(s) verified`, `[identical] matches canonical region 'floor'
(110 lines)`.

```
bash -c 'A="${ATELIER_TOOLS:-$(git config hooks.atelierTools)}/.."; git -C "$A" fetch -q && git -C "$A" log --oneline 78bf586e..origin/main'; echo "exit=$?"
```
Run from atelier's own worktree, where `ATELIER_TOOLS` and `hooks.atelierTools` were both unset:
observed `fatal: not a git repository (or any of the parent directories): .git` on stderr,
`exit=128`, stdout empty. This is the unset case only.

**The live claim, re-derive read-only.** The item says the setting was "measured absolute in all 22
children on 2026-11-16". Re-measure it by counts only (how many repos carry the floor, how many
have the setting, how many are absolute, how many name a `tools` directory whose parent is an
atelier checkout), never by name or path, and run the drift command once, read-only, from a linked
worktree of one child that has the setting, recording exit code and line count only. The
brief-writer took its own count; it is held in the sibling.

## House rules for this run

- **Live systems:** read-only reads only. `git fetch` into a child's atelier checkout is the one
  write the drift command makes; run it against a scratch clone if you can, and say which you did.
  No push, no write to GitHub, no network service changed.
- **Never print a secret** or any personal data. Children are read-only and reported by count only,
  never by name, path or content. Probes use scratch copies and synthetic fixtures under your
  scratchpad, deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file. Other
  sessions may be live on this machine: touch nothing outside your worktree and scratchpad.
- One heavy process at a time, foreground, with a long timeout, under `nice -n 10`. Never run an
  installed tool by bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write to a commit subject before phase 2
  names the sibling by file and count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, private repo name, host or path.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every prior
verdict in `docs/reviews/`, every item under `docs/roadmap/160-doctrine-review-owed/` beyond its
title (this pass's pointer `1540` and the folded `1650` included), every commit's message body,
and these intent records beyond their first line, because their DONE notes carry the authors'
conclusions:

- `docs/roadmap/320-child-filed-findings-via-pointing-up/180-sibling-path-convention-breaks-in-a-worktree.md`
- `docs/roadmap/115-guardrail-architecture-mike-commissioned/330-record-md-rotation-trigger-has-no-signal.md`
- `docs/roadmap/115-guardrail-architecture-mike-commissioned/440-parent-only-checks-versus-the-parent-child-parity-rule.md`
- `docs/roadmap/320-child-filed-findings-via-pointing-up/040-by-call-resolves-to-a-working-tree-so-fresh-means-whatever-is-on-disk.md`
- `docs/roadmap/115-guardrail-architecture-mike-commissioned/410-evidence-17-says-nothing-inspects-shell-commands-modelguard-does.md`

This brief's sibling is held outside the tree, by the orchestrator, at
`~/.claude/fable-held/atelier--2026-11-29-1925-floor-drift-by-setting-and-record-rotation-cold.deferred.md`
(by count: 12 questions, 4 facts). It is released to you once your act 1 is committed; fold it in
below the verdict at the close. The delta's own prose, comments, tests and `CHANGELOG.md` entry carry
the authors' account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/180-sibling-path-convention-breaks-in-a-worktree.md \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/330-record-md-rotation-trigger-has-no-signal.md \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/440-parent-only-checks-versus-the-parent-child-parity-rule.md \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/040-by-call-resolves-to-a-working-tree-so-fresh-means-whatever-is-on-disk.md \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/410-evidence-17-says-nothing-inspects-shell-commands-modelguard-does.md \
  "atelierTools|ATELIER_TOOLS|SESSIONS-ARCHIVE|rotat"
```

The held sibling sits outside the tree, so no `--also-exclude` reaches it; do not open that path
before release. `--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A7 and
the re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier, any orchestrator with its spawn prompt and release message quoted with
absolute paths replaced by named placeholders, what you read, the UTC day), per-lens answers, V1–V7
each answered or discharged with grounds, each assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `FS`:
`FS1`, `FS2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. Record your
method beside them (`REVIEW.md` § *The lifecycle*): what you examined, in what order, for which
check, each with its exact command or file and line and its result, and what you left out and why.
Then STOP: act 1 is committed, unrevised, **before** the sibling is released. Edit no other file.

**Phase 2 (act 2).** Receive the sibling and open the barred records; screen the delta's commit
bodies; append `### Reconcile` beneath your verdict, with per-finding notes against the sibling's
questions and the authors' account, any finding formed at reconcile marked as such, and the overall
line restated. Never revise act-1 text. Then fold the sibling in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.
