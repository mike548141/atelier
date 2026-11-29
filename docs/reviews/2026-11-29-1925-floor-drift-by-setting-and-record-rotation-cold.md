# Cold review — the floor's drift check finds atelier by setting; a reading cost owes a rotation; three `PROPAGATION`/`EVIDENCE` corrections folded in (`160/1540`)

**Status: ACT 2 SAVED 2026-11-29 UTC — PASS-WITH-FINDINGS (0 MAJOR, 3 MODERATE, 9 minor, 2
notes; FS1–FS14, FS14 formed at reconcile). Act 1 verdict and act 2 reconcile below; the held
sibling is folded in below the reconcile, and the review log after it. No finding is decided; all are the principal's (rule 3).**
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

**Folded 2026-11-29 UTC:** the sibling's text is now in this file, below the reconcile, under
*Deferred sibling, folded below the verdict*.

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

---

## Verdict — act 1 (cold reviewer, 2026-11-29 UTC)

**Overall: PASS-WITH-FINDINGS — 0 MAJOR, 3 MODERATE, 8 minor, 2 notes (13 findings,
FS1–FS13).** Act 1 only: the held sibling is unread, the barred records are unopened, and no
commit body has been read.

**In one paragraph.** The command does what the delta says wherever I could run it. All 25
children on this machine have the setting, absolute, naming the `tools` directory of atelier's
main checkout; from a linked worktree it resolves, fetches and logs; every wrong value I could
construct fails with a non-zero exit and a message, never with empty output and exit 0. The
acceptance test holds. The findings are about what the doctrine now asserts around the command
and about the three folded paragraphs. The setting is called "absolute" and said to name "atelier
itself", yet two of the documented ways to write it produce a value the command cannot use. The
called-gate paragraph says the checkout children call "stays at the last landed state", and that
checkout measured 66 commits behind the published mainline. The tests pin the worktree fix and
not the properties point 4 argues for.

### Provenance (rule 4, V7)

- **Reviewer:** a fresh session started for this pass alone, as a subagent of the per-pass
  orchestrator, headless session `6a429d9d` (Opus 5.5, off-tier), which drain session `90038f6a`
  started. **Model I find myself running as: Fable 5.2 (`claude-fable-5-2`)**, the Fable review
  tier, checked at selection and again by me before reading anything.
- **The orchestrator** holds the context partition and commits the records. Its spawn prompt
  says it forms no finding and writes no severity; the prompt is quoted whole at the end of this
  verdict so that can be checked. As stated to me there: `90038f6a` wrote no brief, started no
  brief-writer and built nothing under review; the brief was written by headless brief-writer
  `8a554ca5`, started by another drain session.
- **Barred sessions (the brief's list, taken as written by the orchestrator):** `8a554ca5` and
  its workers; `78ca9153`, `08cd3b95` and everything either started; `4ce066ba`. I was not started
  or instructed by any of them.
- **Approval:** approved by the principal for this drain (the words are in the drain's private
  record).
- **Contact (rule 4):** the spawn prompt, and nothing else. No message from an author, a
  brief-writer or any other session. No release message has arrived; act 2 has not begun.
- **Review worktree:** `<WORKTREE>`, detached at `593e3a9a`, clean at start (`git status
  --short` empty). I wrote this file and nothing else in it.
- **Paths:** every absolute path in the quoted spawn prompt, and in my log, is replaced by a
  named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`, `<SCRATCHPAD>`, `<HELD_COPY>`). The one
  tilde-relative path in the prompt is left as written; the brief already prints it.
- **UTC day:** 2026-11-29 (act 1 ran from about 21:38Z).

**What I read.** The brief, whole. `docs/method/REVIEW.md`, whole. Both content commits through
`coldsweep --commit`, body-free. At HEAD: `docs/method/PROPAGATION.md` 20-75, 84-96, 128-260,
340-410, 960-1075, 1132-1144; `docs/method/EVIDENCE.md` 352-404; `docs/method/RECORD.md` 44-80;
`docs/build/templates/CLAUDE.md` 100-120 and 160-180; `docs/build/templates/CONTRIBUTING.md`
10-26; `skills/repo/hook.md`, whole; `skills/repo/create.md` 128-260; `.githooks/pre-commit`,
whole; `tools/test_estate.py` 1-110 and 307-361; `tools/estate.py` 1-80; `tools/pins.py`
384-432 and 554-700; `tools/floorhook.py` 1-50 and 105-140; `tools/stampscan.py` 1005-1040;
`tools/floor.py` 2555-2580; `tools/modelguard.py` 1-135; `tools/secretguard.py` 1-80;
`tools/blockscan.py` 150-175 and its map; `tools/README.md` 2535-2552, 2676-2692, 3240-3275;
`.github/workflows/ci.yml` 1-245; `.github/workflows/floor.yml` 135-182.

**What I did not read.** The session log (the read order's step 4, skipped). `docs/reviews/`
other than this file (seven other passes' `.deferred.md` files sit in that folder; none
opened). Every item under `docs/roadmap/160-doctrine-review-owed/`. The five intent records.
Any commit body. The held sibling, which I did not look for anywhere.

**Disclosures.**

- I read the brief whole, A1–A7 included, before naming my own assumptions. Reading is atomic;
  the ones under *My own assumptions* are those I would name from the diff.
- `git show --stat --format='%h %s' e1534c27` printed that commit's subject and the names of its
  five board files, no body and no content. The brief says not to read it; I ran it to learn
  whether it carried a `CHANGELOG.md` line (it does not).
- `docs/roadmap/115-guardrail-architecture-mike-commissioned/080-…` is not barred. I read its
  first 900 bytes to learn what "single-sourcing the scanner harness" names (FS9).
- I read the status box (first five bytes) of the five intent records and of `320/660`.
- The brief's own sweep command prints matching lines from board items that are not barred. Its
  output showed me lines of several `010-board-store-migration` items, among them `010/270`,
  which state the retirement of the session index that the brief already describes. No finding
  rests on them.
- The harness put five recent commit subjects in my context (three drain claims, one act-1
  record for another pass, one docs commit). None is an account of this delta.
- A probe I wrote put a secret-shaped path inside a Bash command and the machine's live
  `secretguard` hook denied the command before it ran. No secret was read or printed. I re-ran
  the probe with the payload in a file. It is recorded because it is live evidence for
  `EVIDENCE.md` §17's corrected premise.

### Method, in the order I worked

Each step's exact command, file and line, and result is in the review log, appended to this file
at the fold. Fixtures were synthetic repositories under `<SCRATCHPAD>`, deleted at the end.

1. `uptime` (load 11 on 12 cores), model check, `git merge-base --is-ancestor` for both commits
   (0 and 0).
2. Both commits read through `coldsweep --commit`. Named my own assumptions.
3. HEAD text of every surface that states the command or the setting.
4. The brief's four re-run lines (ledger below).
5. A read-only count across the children: one scratch script, counters only.
6. The brief's `coldsweep` command, then three narrower sweeps (the setting; the rotation rule;
   restatements of the command).
7. Twenty-four fixture runs of the command (P1–P16): set, unset, relative, wrong repository,
   nested, worktree-scoped config, env against config, spaces, zsh, a dead origin, a stale
   mirror, a hostile repository, shell metacharacters.
8. The drift tests with `ATELIER_TOOLS` in the environment (T1), then ten mutations of the floor
   bullet in a scratch clone of atelier (M1–M10).
9. On one child's linked worktree: the resolution half and the log half read-only, then the
   whole command verbatim with the fetch steered to a scratch clone through the env carrier.
10. The folded paragraphs against the code: `blockscan` run on a scratch child; fifteen payloads
    through `modelguard` and `secretguard`; `ci.yml` and `floor.yml` read step by step; the
    state of atelier's main checkout against its own `origin/main`.
11. Cross-references followed to the rule they reach; `CHANGELOG.md` searched for both commits.

**The one write the command makes.** `git fetch` into the live atelier checkout was **NOT RUN**.
On a live child I ran the config-carrier resolution and the `log` half without a fetch, and
separately the whole command with `ATELIER_TOOLS` naming a scratch clone, so the fetch landed
there. The two halves were never exercised together on a live child; they were, many times, on
fixtures.

### My own assumptions (lens 1), and what happened to each

| # | Assumption | Result |
|---|---|---|
| R1 | "Where the hooks' tools live" is a git checkout of atelier with a live `origin` | Damaged as a contract: FS1. True of 25 of 25 children today |
| R2 | Every mis-set value is loud | Confirmed in every wrong-value probe. P4: loud only after a fetch in an unrelated repository (FS11). P11: a stale mirror `origin` reads as current, inside the stated `origin` assumption |
| R3 | The test runs the text a session reads | Confirmed (A4). It pins little of it: FS4 |
| R4 | One resolution order, one home | Order agrees everywhere I read; there is no one home: FS12 |
| R5 | A fetch in a directory named by env or config hands nobody new code execution | Same trust class as the hook; not said where the command is stated: FS11 |
| R6 | `/..` falls to `/` and is loud on every host | Confirmed here (no `/.git`); the message does not say why: FS7 |
| R7 | `git config` with no `-C` reads the child's config | Confirmed from main and from a linked worktree (P1) |
| R8 | The rotation text left no live mirror | Confirmed; one dated census row: FS13 |
| R9 | The folded paragraphs are true of the code at HEAD | Two overclaims: FS3, FS8 |
| R10 | The parent-only test is decidable | Decidable; one sentence about the workflow is not true of it: FS8 |

### The brief's assumptions A1–A7

- **A1 — confirmed today, damaged as a guarantee.** 25 children discovered; 25 have
  `hooks.atelierTools`, all in local scope, all absolute, all a directory named `tools` holding
  `floor.py`, all with atelier's main checkout as the parent, which has `origin`, `origin/main`
  and each child's pin as an ancestor. The item's "22 children" is 25 now. Nothing enforces any
  of it: FS1 and FS2.
- **A2 — confirmed.** Unset (P2, RR4), relative from a worktree (P3), a directory inside another
  repository (P4), a missing directory (P7), a non-repository holding `floor.py` (P16), a dead
  origin (P6): each exits 128 with a message and empty stdout. The one exit-0, empty-stdout case
  I could build is P11, a checkout whose `origin` is a stale mirror, which the bullet's "its
  remote is assumed to be `origin`" already discloses.
- **A3 — confirmed.** A linked worktree reads the same value (P1). With
  `extensions.worktreeConfig` on, a value written the default way is still shared (P5a); only a
  value written with `--worktree` is not (P5b, exit 128 from the linked worktree). 0 of 25
  children have the extension on.
- **A4 — confirmed.** The regex returns the bytes between the backticks, a newline and two
  spaces included; `bash -c` and `zsh -c` both run them (P1, P9). The template's copy is
  byte-identical to the floor (RR3). What the three tests then pin is FS4.
- **A5 — confirmed, with two precisions.** `blockscan --check --warn` on a scratch child exits 2,
  first because the map itself is looked for under the child's `tools/`, and with the map
  supplied because `docs/method/PROPAGATION.md` is missing; `--warn` downgrades neither. 0 of 25
  children hold any of the seven mapped paths. Signature verification is in the reusable
  `floor.yml`; "every child" is FS8.
- **A6 — confirmed.** Both guards exit 0 with no output on a payload that is not JSON and on a
  `command` that is not text. Neither answers a chained `check && act` differently from the bare
  act. One precision, not raised: `modelguard` denies a command that names the binary and cannot
  be parsed, so it fails closed on that one unreadable shape.
- **A7 — confirmed.** No live surface prescribes a rotation or states the `115/330` trigger.
  FS13 is a dated record.

### The four lenses

**1. Approach and assumptions.** The tools setting is the better of the two keys on the
evidence: it is set in 25 of 25 children, where the estate-root setting resolves in none, and
the estate root names a folder, not atelier's checkout. It is still a borrowed key. The hook
asks only that the directory hold `floor.py`; the command needs that directory's parent to be a
git checkout of atelier with a reachable `origin` (FS1, FS2). `/..` falling to `/` is a
by-product of string concatenation, not a designed guard; one test pins that it stays loud (M9,
M10 go red), and the message it produces does not say what is wrong (FS7). The delta also makes
the drift check depend on per-clone git config, which git does not transport, and says so
nowhere (FS7). The parent-only split is a test a session can apply: I applied it to every step
of `ci.yml` and each landed in the first or third kind; the middle kind has had no member since
2026-11-27.

**2. Correctness and quality.** Every claim in the brief's list was re-driven. Overclaims:
"which is absolute" (FS2); "which names atelier itself" (FS1); "stays at the last landed state"
(FS3); "the workflow step beside it says so" and "runs in every child" (FS8); "git says so"
(FS7). The tests: FS4 and FS5.

**3. Completeness and harvest.** The command is stated in four places and agrees in all four at
HEAD; one is machine-compared (FS12). The bullet's own doctrine pointer still uses the
sibling-relative path, and `create.md` still justifies that path by the drift command (FS6).
Neither commit's doctrine change other than the command has a `CHANGELOG.md` line (FS10). The
called-gate residual points at an open question that is not open (FS9). `tools/floorhook.py`,
built a day after `da6d8dfd`, already resolves "the atelier checkout" from the same setting and
checks what it finds; the hand-run command does not (counsel under FS1).

**4. Security and privacy.** Run at design and code altitude; see FS3 and FS11.

- *Catalogue consulted:* OWASP Top 10 2021, A08 (software and data integrity failures): code
  taken from a source with no integrity verification, and an update path that is trusted because
  of where it sits. The called-gate paragraph is honest that the hook runs a path, "not a ref or
  a SHA". Against A08 it leaves two things unsaid: the path can be behind the reviewed mainline
  as well as ahead of it (FS3), and nothing ties what the hook runs to the signed history that
  `signscan` checks elsewhere (noted under FS3, not raised alone).
- *What can steer the command:* the session's environment, and the child's local, global or
  system git config. Git does not transport local config, so a clone cannot plant it. *What runs
  when it is steered:* P13 and P13b, a `reference-transaction` hook, `core.fsmonitor` and
  `remote.origin.uploadpack` of the named repository all ran, with exit 0 and ordinary-looking
  output. *A crafted `.git` above the path:* P4, git walks up and fetches in whatever repository
  encloses the value.
- *Shell quoting:* sound. A path with a space works (P8); a value holding `$(...)` is not
  evaluated (P15); a value starting with a dash is read as a path (P15b).
- *`/security-review`:* discharged with grounds, not run. It reads the session's pending diff in
  the session's own directory; that is this worktree, whose only pending change is this brief,
  and it cannot be aimed at a scratch clone from here. All of the delta's files but one are
  markdown, which the scanner excludes; the one code file, the 57 test lines, was read by hand.
- *Privacy:* the command sends nothing but a fetch to atelier's public remote. No finding.

### The standing checklist

- **V1 (no claim stronger than its evidence):** FS1, FS2, FS3, FS7, FS8.
- **V2 (re-run every recorded proof):** the four re-run lines reproduce (ledger below). "Measured
  absolute in all 22 children": re-measured, 25 of 25. "Exited 128 with empty stdout from a
  linked worktree": reproduced in kind by P3. "3 tests … run it from a real worktree": RR2.
- **V3 (a changed rule is swept to every mirror):** the command's four statements agree. Missed:
  `skills/repo/create.md` 141-144 (FS6), `CHANGELOG.md` (FS10), the census row (FS13).
- **V4 (one fact, one home):** FS12, and the two keys in one bullet (FS6).
- **V5 (no internal contradiction):** FS1 (`tools/README.md` against `skills/repo/hook.md`), FS2
  (point 4 against the template's rewire line), FS9. Cross-references followed, with the rule
  reached: `CONCURRENCY.md` § *The trigger* (line 29) holds the worktree default;
  `PROPAGATION.md` § *When a rule keeps breaking* (1139-1142) holds the value-ranking sentence;
  `tools/pre-commit.sample` holds the trust note as described; `020/220` and `020/460` exist as
  board items (contents not read); "the open question of single-sourcing the scanner harness"
  reaches a closed item about something else (FS9).
- **V6 (security and privacy):** lens 4 above.
- **V7 (spawn provenance):** stated in the brief, repeated above.

### Findings

Severities are mine. Every finding is the principal's to decide (rule 3): nothing is applied.
"Counsel" beneath a finding is my suggestion, including the issue-or-risk class, and binds nobody.

**FS1 — MODERATE — the setting does not promise what the command needs, and one documented
writer breaks it.**
`tools/README.md` 3261-3262 says the command "finds the parent through the hooks' tools setting
instead, which names atelier itself"; point 4 (`PROPAGATION.md` 52-54) rests on the same premise.
The hook's contract for the value is narrower: `.githooks/pre-commit` asks only that
`$tools_dir/floor.py` exist. `skills/repo/hook.md` 41-44 writes the setting as
`${CLAUDE_PLUGIN_ROOT}/tools`, the installed plugin's copy, and lines 62-63 offer a re-run of
that command as the way to rewire any fresh clone. On this machine the installed plugin's
directory holds `tools/floor.py`, is not atelier's checkout and is inside no git repository.
P16: a value of that shape passes the hook's own test, and the drift command exits 128, "not a
git repository", from anywhere. So a live-mode child in which `/atelier:repo hook` is run keeps
a working hook and loses its drift check, and the hook quietly changes from atelier's working
tree to a plugin copy. The failure is loud, so it never reads as current. 0 of 25 children are
in that state today.

- *Counsel:* risk, not issue (no child is affected; the constructed case is P16). Either say in
  point 4 and the README that the value names atelier only where `create.md` step 6 baked it,
  or make `hook.md` leave an existing value that already names a checkout alone.
  `tools/floorhook.py` 112-136 already resolves the checkout from this setting and checks that
  it holds `tools/pins.py`; the bullet could say that the hook, where wired, is the same check.

**FS2 — MODERATE — "which is absolute" is asserted, and the scaffold's own rewire line writes it
relative.**
Point 4 (`PROPAGATION.md` 52-54) says the setting "is absolute and shared by every worktree of
the child". `skills/repo/create.md` 216-219 does absolutise it at scaffold. But
`docs/build/templates/CONTRIBUTING.md` 20 stamps the once-per-clone line as `git config
hooks.atelierTools "<atelier-path>/tools"`, `create.md` 141-144 fills `<atelier-path>`
sibling-relative ("Never stamp an absolute"), and `docs/build/templates/CLAUDE.md` 169-172 sends
every new clone to those commands. 9 of the 25 children carry a relative rewire line; 2 carry
an absolute or computed one. P3: with a relative value the command works from the main checkout
and exits 128 from a linked worktree, which is the case the delta exists to fix. Nothing
validates the value (the estate-root setting, by contrast, rejects a non-absolute one). Today 25
of 25 values are absolute, because each was baked at scaffold or fixed since.

- *Counsel:* risk (P3 is a constructed case; no live clone has a relative value). The cheapest
  fix is the template line: `"$(cd "<atelier-path>/tools" && pwd)"`, the form `create.md`
  already uses. That also ends the worktree-commit block the `create.md` comment records.

**FS3 — MODERATE — the called-gate paragraph says the checkout children call "stays at the last
landed state"; measured, it is 66 commits behind.**
`PROPAGATION.md` 1004-1007: worktree work "happens in a worktree … so the checkout that children
call stays at the last landed state". The setting of all 25 children names atelier's main
checkout. At about 2026-11-29T21:47Z that checkout was on `main`, clean, 0 ahead and **66
commits behind its own `origin/main`** (about 13 hours), with 6 files under `tools/` differing,
among them `conflictscan.py`, a scanner the hook plane enforces. The worktree default is what
produces this:
work lands through worktrees and the remote, and the main checkout moves only when a session
pulls there. So the paragraph names one direction of "only as fresh as the parent's working
tree" (half-written code, with "No occurrence is recorded") and asserts the other away, while
the other is the ordinary state during a busy day: the hook plane enforces an older set of
scanners and reports success, the shape this section's opening calls the stale gate. The CI
plane, which resolves from a ref, is the backstop. The same checkout can also be parked on a
branch; the drift bullet itself says so ("never whatever branch its checkout is parked on") of
the very directory the hooks execute.

- *Counsel:* issue (a live instance, measured). The sentence wants rewording to "stays at the
  last state pulled there", and the stale direction named beside the mid-edit one. Recurrence
  prevention for the class: have `deadhook --status` or `floorfleet` report how far the tools
  tree a hook calls sits behind its `origin/main`. Note for whoever weighs it: the drift command
  measures against the fetched `origin/main` of this same checkout, so a child can bump its pin
  past the code its own hook is running.

**FS4 — minor — the tests pin the worktree fix, not the properties point 4 argues for.**
Mutating the bullet in a scratch clone: `&&` to `;` (M1), the fetch removed (M2), `origin/main`
to `HEAD` (M3), the env carrier removed (M4), `/..` removed (M6), the quotes removed (M7) — all
three tests stay green on each. P6m shows what M1 does in use: a failed fetch then prints a
stale log and exits 0. Point 4 gives a sentence each to the `&&` and to `origin/main`; no test
anywhere holds either (`grep "fetch -q" tools/test_*.py` finds nothing). What is pinned: the
git-config carrier (M5), no literal `../atelier` (M8), stderr and a non-zero exit when unset
(M9, M10).

- *Counsel:* risk. One fixture closes the two that matter: a clone whose `origin` is then
  removed (expect non-zero and empty stdout), and a clone parked on a branch behind
  `origin/main` (expect the drift line).

**FS5 — minor — the drift tests are not hermetic to `ATELIER_TOOLS`.**
`tools/test_estate.py` 30-34 strips `GIT_*` and the estate-root variable and leaves
`ATELIER_TOOLS`, the first thing the command under test reads. With it set (T1): two tests go
red on "Invalid revision range"; the no-setting test passes for a reason other than the one it
names; and all three run `git fetch` in whatever checkout the variable points at, which on a
developer's machine is the live atelier checkout. `skills/repo/create.md` 189 tells a
scaffolding session to export exactly that variable. CI sets none, so CI is unaffected.
`tools/test_deadhook.py` 38 and `tools/test_precommit.py` already neutralise it.

- *Counsel:* issue (T1 reds). Add `ATELIER_TOOLS` to the keys `_hermetic_env` drops.

**FS6 — minor — one bullet, two keys for where atelier is; the unfixed one still breaks from a
worktree, and its stated reason is now stale.**
The bullet opens "canonical doctrine is `<atelier-path>/docs/method/`" and four lines later
says "The path comes from the hooks' tools setting, never `../`". In 25 of 25 children the first
clause is a `../` path, 8 of them beside the new command. From a linked worktree the command now
resolves and the doctrine it says to go and read does not. `skills/repo/create.md` 141-144 still
gives, as the reason for a sibling-relative fill, that it "keeps the drift-check command the
block hands every future session valid"; the command no longer uses the placeholder (V3).
`PROPAGATION.md` 86-89 still calls sibling-relative "the house shape". The brief names the
children's own `../atelier` references a non-goal (`320/660`, open); this is the part of it
that sits inside the sentence the delta wrote.

- *Counsel:* risk. Say in the bullet which path the sentence is about, and drop the stale reason
  from `create.md`.

**FS7 — minor — the unset case is loud but unexplained, and the new dependency on per-clone
config is not stated.**
Point 4 (55-57): "With the setting unset the path is `/`, and git says so on stderr". What git
says is `fatal: not a git repository (or any of the parent directories): .git` (RR4, P2), to a
session that is standing in a git repository. It names neither the setting nor the remedy, and
the bullet offers none beyond "no result". The delta also changes when the check can run at all:
the old form ran from the main checkout of a fresh clone with a sibling atelier; the new one
needs `hooks.atelierTools`, which git does not transport, so on a new clone or machine the check
is unavailable until the hooks are rewired, by one of the two routes in FS1 and FS2. Point 4
states the failure and not the trade.

- *Counsel:* risk. A guard in the command would cost the hot path a clause; a half-sentence in
  the bullet ("unset: wire the hooks, see CONTRIBUTING") costs less.

**FS8 — minor — two sentences of the parent-only paragraph are wider than the workflow.**
(a) `PROPAGATION.md` 1041-1043: "it is parent-only by nature, and the workflow step beside it
says so". In `.github/workflows/ci.yml` only the two `blockscan` steps say so (186-215). The
selftest, tool-suite, instrument and man-page steps (98-130) carry comments about other things.
(b) 1036-1037: "Commit-signature verification runs in every child too, through `floor.yml`". 23
of 25 children have a workflow that calls it; 2 have no workflows. Where it is called, the step
is skipped with a warning when the child has no pin or a pin older than `allowed_signers`
(`floor.yml` 154-163), and it is warn-first.

- *Counsel:* issue for (a) (read off the file), risk for (b). "Every child whose CI calls
  `floor.yml`" is the true form; `signfleet` is the instrument that counts the rest.

**FS9 — minor — the paragraph's open residual is handed to an open question that is not open.**
`PROPAGATION.md` 1007-1011: what stays open is a light write on the main checkout or a skipped
worktree; closing it "belongs with the open question of single-sourcing the scanner harness". No
item number is given. The only board item of that name, `115/080`, is ticked done and is about
the shared marker loader, not about resolving scanners from a ref. `320/040`, the item this
paragraph answers, is ticked too. So a residual the doctrine calls open has no open item.

- *Counsel:* risk. Name an item, or file one.

**FS10 — minor — neither commit's other doctrine change has a `CHANGELOG.md` line.**
`PROPAGATION.md` point 1 (29): "`CHANGELOG.md` carries one human-readable line per doctrine
change"; 401-407 makes the changelog a plugin-only adopter's one remaining drift signal.
`a614678f` adds a test sessions are to apply (the parent-only question), a statement of how
fresh the called gate is, and corrects §17; it touches two files and no changelog. `da6d8dfd`'s
entry (975-981) covers the command and not its rotation-trigger change, which is moot at HEAD
(the later retirement has its own entry).

- *Counsel:* issue (a search returns nothing). One entry for `a614678f`.

**FS11 — minor — security: the setting now also chooses where a session-start `git fetch` runs,
and nowhere near the command is that said.**
P13 and P13b: a repository named by the config value, or by `ATELIER_TOOLS` alone with the
child's config correct, ran its own `reference-transaction` hook, `core.fsmonitor` and
`remote.origin.uploadpack`, and the command returned exit 0 with ordinary output. P4: where the
value sits inside some other repository, the command fetches in that repository before it fails.
This is the trust class the hook already has; the trust note in `tools/pre-commit.sample` says
so of the hook ("code it executes on every commit"). The delta widens what the value steers, to
every session start, reviewers and read-only sessions included, and neither the bullet, point 4
nor the README carries a word of it. `tools/floorhook.py` 43-46 does carry it for the hook that
does the same job.

- *Severity and class:* minor; a risk, and not one of the fix-before-use kinds, because whoever
  can set the value could already run code at the next commit.
- *Recurrence prevention:* one sentence in the trust note naming both uses, and, if the command
  is ever guarded, a check that the resolved directory is a repository top level, which stops
  the upward walk in P4.

**FS12 — note — the command has four statements and one machine comparison.**
`PROPAGATION.md` point 4 (`<PIN>`), the floor bullet (`<SHA>`), the template (stamped, compared
by `stampscan`) and `skills/repo/create.md` 190-191 (`<stamped-SHA>`, under a comment that says
"VERBATIM"). They agree at HEAD. Nothing would red if point 4 or `create.md` drifted from the
bullet. The env-then-config order itself is restated in at least ten files with no one home.

**FS13 — note — a census row still words the retired rotation rule as live.**
`docs/method/census/2026-11-16-1142-record-review-concurrency.md` 88 (`REC5`), 255 and 313, and
the 2026-11-23-1730 slice (112), written after the retirement, folds material into `REC5`. They
are dated records; the count they feed is `020/220`'s.

### Checked and not raised

- **The key itself.** Keyed to the estate-root setting, the command would have failed in 25 of
  25 children here. Not a finding.
- **Adoption.** 8 of 25 children carry the new command; 17 still carry the old one with a
  relative path, 13 days on. That is the pin-bump design working as written ("Every child takes
  it at its next pin bump"), and it means the worktree failure the delta fixed is still live in
  17 children until their bump. Recorded as a fact for the principal, not as a defect of the
  delta.
- **`extensions.worktreeConfig`.** P5b fails loud; 0 of 25 use it.
- **A stale mirror as `origin`.** P11 reads as current; the bullet discloses the assumption.
- **`blockscan` "would exit 2 in every child".** True; the first cause is the missing map, the
  stated cause the second.
- **§17's "so a hook fails open".** True of both hooks on a malformed payload; `modelguard`
  denies one unreadable shape. The sentence is about a warn-only hook and is not wrong.
- **§17's "two atelier tools read it" and "nothing else does".** `grep -ln PreToolUse` over
  `tools/` and `instruments/` returns exactly those two.
- **The rotation half at the commit.** Moot: nothing at HEAD carries it.
- **The bundled-mode variant.** It uses a different bullet and never runs this command.

### Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `da6d8dfd` | yes, `coldsweep --commit` | FS1, FS2, FS4, FS5, FS6, FS7, FS10 (part), FS11, FS12, FS13 |
| `a614678f` | yes, `coldsweep --commit` | FS3, FS8, FS9, FS10 |
| `e1534c27` | not read (subject and file stat only, disclosed) | none |

### Re-run ledger

| # | Line | Brief observed | I observed |
|---|---|---|---|
| RR1 | `cd tools && nice -n 10 python3 -m unittest test_estate` | 27, OK | 27 in 13.5 s, OK, exit 0 |
| RR2 | `… test_estate.FloorDriftCheckFromAWorktree -v` | 3, OK | 3, OK, exit 0 |
| RR3 | `nice -n 10 python3 tools/stampscan.py --root . docs/build/templates/CLAUDE.md` | exit 0, identical, 110 lines | the same |
| RR4 | the command with `78bf586e`, both carriers unset | exit 128, the `fatal` line, stdout empty | the same |
| Live | counts across the children | held in the sibling | 25 carry the bullet (24 the stamp marker), 25 set, 25 absolute, 25 name atelier's checkout; one child's linked worktree: exit 0, 71 lines (log half, no fetch); exit 0, 5 lines (whole command, fetch into a scratch clone) |

### What I left out, and why

- **The fetch into the live atelier checkout:** a write. Run against a scratch clone instead.
- **P14, a directory owned by another user:** needs a second uid.
- **Children beyond one level:** the estate-root setting is unset, so discovery walked direct
  siblings only. A child in a group folder would not be in the 25.
- **Children's content:** only `CLAUDE.md`, the one `CONTRIBUTING.md` line, git config and
  workflow `uses:` lines, all as counts.
- **GitHub:** no network read. "23 of 25 call `floor.yml`" is read off local files, not off runs.
- **The whole `tools/` suite:** only `test_estate`, as the brief's list asks, on a loaded
  machine.
- **The subjects of passes `160/1590` and `160/1900`,** except where they bear on this delta.
- **The contents of `020/220` and `020/460`:** existence only.

### Follow-up checklist (for the decision; nothing here is applied)

- [ ] FS1: decide what the tools setting promises, and whether `/atelier:repo hook` may repoint
      a live-mode child.
- [ ] FS2: the template's rewire line; point 4's "absolute".
- [ ] FS3: reword "stays at the last landed state"; decide whether hook-plane lag is measured.
- [ ] FS4: tests for the `&&` and for `origin/main`.
- [ ] FS5: drop `ATELIER_TOOLS` in `_hermetic_env`.
- [ ] FS6: the bullet's two keys; `create.md` 141-144.
- [ ] FS7: the unset message and the fresh-clone trade.
- [ ] FS8: "the workflow step beside it says so"; "every child".
- [ ] FS9: a home for the called-gate residual.
- [ ] FS10: a `CHANGELOG.md` entry for `a614678f`.
- [ ] FS11: the trust note names both uses.
- [ ] FS12, FS13: notes; decide or leave.
- [ ] For the principal's eye, outside the findings: 17 of 25 children still run the old command.

### The orchestrator's spawn prompt, quoted

Quoted whole. Each absolute path is replaced by a named placeholder and lines are re-wrapped to
this file's width; nothing else is changed.

> You are the cold reviewer for one rule-4 doctrine review pass in the atelier repo.
>
> WHO YOU ARE
> - Item: atelier:160/1540 (board file
>   `docs/roadmap/160-doctrine-review-owed/1540-rule-4-cold-pass-queued-floor-drift-by-setting-and-record-rotation.md`;
>   read it no further than its title, it is on the barred list).
> - Worktree: `<WORKTREE>`. Use absolute paths and `git -C "<path>"` everywhere; never `cd` in a
>   persisted way (a `cd` inside a single `bash -c '...'` subshell for a command the brief
>   prescribes is fine). Double-quote every path you put in a shell command; paths may hold
>   spaces.
> - Brief:
>   `<WORKTREE>/docs/reviews/2026-11-29-1925-floor-drift-by-setting-and-record-rotation-cold.md`.
>   Read the brief in full first and follow it, with `docs/method/REVIEW.md` for the verdict
>   shape.
>
> START-UP READING
> - Skip the repo's session-log step (CLAUDE.md read-order step 4), whatever the read order says:
>   `docs/sessions/` and `docs/SESSIONS.md` are on the barred list (REVIEW.md rule 2), and the
>   brief says so too. Honour every other barred item the brief lists.
>
> PROVENANCE (put this in your verdict's provenance)
> - Review tier: fable, checked at selection.
> - You were spawned by the per-pass orchestrator, headless session 6a429d9d (Opus 5.5, off-tier),
>   which was started by drain session 90038f6a. The orchestrator holds the context partition,
>   forms no finding and writes no severity. Drain session 90038f6a wrote no brief, started no
>   brief-writer and built no subject under review; it ranked and sealed the queue and starts the
>   passes. The brief was written by headless brief-writer 8a554ca5, started by another drain
>   session.
> - Barred sessions (per the brief): 8a554ca5 and its workers; 78ca9153, 08cd3b95 and everything
>   either started; 4ce066ba. Neither the orchestrator nor 90038f6a is any of these, and you were
>   not started or instructed by any of them. Barred-set choice: the orchestrator took the brief's
>   list as written.
> - Approval: the principal's weekly review-drain order for the budget week ending
>   2026-11-29T23:00Z, invoked 2026-11-30 NZDT. The repo is PUBLIC, so write it as "approved by
>   the principal for this drain (the words are in the drain's private record)".
> - Quote in the verdict's provenance this spawn prompt and, later, the release message and any
>   resume message, verbatim or as an attached section (REVIEW.md rule 4), so a reader can check
>   that the orchestrator formed no finding. Because the repo is public, replace each absolute
>   path with a named placeholder: `<WORKTREE>` for the worktree, `<REVIEW_LOG>` for the review
>   log, `<HELD_COPY>` for the held sibling, `<SCRATCHPAD>` for any scratch dir; and say in the
>   verdict that you did so.
>
> THE MODEL YOU RUN AS
> - State in the verdict's provenance the model you find yourself running as. If it is not the
>   Fable review tier, stop at once, review nothing, write nothing, and reply to the orchestrator
>   saying so.
>
> THE PARTITION
> - The brief's held-back sibling was removed from the tree on purpose. Never look for it in git
>   history, other checkouts, scratchpads, temp directories or `~/.claude/fable-held/`. It will be
>   released to you by message after act 1 is committed.
>
> THE REVIEW LOG
> - A review earns trust only if its method can be checked, so keep a running log at
>   `<REVIEW_LOG>` (outside the repo, so it survives a reboot; create the directory if needed).
>   Record: each check and its result, with the exact command or file and line; each candidate
>   finding with its evidence and the criterion that decides it; each point checked and not
>   raised. Enough for a third party to re-run the method and reach the same verdict. No secrets
>   or live captures in it. Keep the wording to checks and evidence. A fresh pass starts with no
>   log; the orchestrator confirmed none exists at that path.
> - Private while running: until act 2 is saved, no other session reads, edits or comments on the
>   log or steers the review, except on the principal's order or to stop harm. At the fold the
>   orchestrator appends it verbatim to the review under "Review log (reviewer, verbatim; private
>   while the pass ran, opened at the fold)" and deletes the file. If you are ever revived, read
>   your own log first. Because it will be published in a PUBLIC repo, write it under the same
>   rules as the verdict: no home paths (use the placeholders), no child repo names or paths, no
>   hosts, no personal data.
>
> WHAT YOU MAY WRITE
> - The review log, and otherwise only the brief file: act 1 appended below a `---` divider, an
>   updated Status line, the file's own column width (≤ 100), absolute ISO 8601 dates from `date
>   -u`. Edit no other repo file. Scratch fixtures go under your own scratchpad directory and are
>   deleted when you finish.
>
> LIVE SYSTEMS
> - Read-only reads as the review needs them. A verb of unsure effect counts as a write. No live
>   write of any kind: a check that needs one is NOT RUN, with the reason. The brief's
>   drift-command `git fetch` into a child's atelier checkout is a write: run it against a scratch
>   clone, or mark it NOT RUN; say which. Allowlist fields before printing, because provider reads
>   can carry credentials, and leave no captures in scratch.
>
> LOAD
> - Several passes run at once on this machine. Check `uptime` first. Run any test suite under
>   `nice -n 10`, one suite at a time, single process (no parallel runners), foreground, and
>   prefer the targeted tests a finding needs over the whole suite.
>
> WHAT YOU MUST NOT DO
> - Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live
>   system.
>
> PUBLIC REPO
> - Refer to orchestrators by session id only. Never write a private repo's name or path, a
>   child's name or path (counts only), a host, an estate fact, or a home path anywhere in the
>   brief file or log.
>
> HOW TO FINISH
> - Act 1: append the verdict per the brief's Process § Phase 1, update the Status line, then STOP
>   and reply with: the overall verdict line, the tally, the brief path, and the words "ACT 1
>   SAVED". Do not start act 2 until the orchestrator's release message arrives.
> - Act 2 (after release): per the brief's Phase 2, append `### Reconcile`, never revising act-1
>   text. Do NOT fold the sibling in yourself; the orchestrator folds it at the close. End your
>   reply "ACT 2 SAVED".
> - If you hit a usage-limit error, stop and say so with the act you were on.

### Reconcile — act 2 (2026-11-29 UTC, from about 22:01Z)

**Overall, restated: PASS-WITH-FINDINGS — 0 MAJOR, 3 MODERATE, 9 minor, 2 notes (14 findings,
FS1–FS14).** No act-1 text above is revised and no act-1 severity moves. One finding, FS14, was
formed at reconcile and is marked so. The Status line at the head of the file was updated for
act 2; nothing else above this heading was touched.

**Order kept.** Act 1 was committed as `a3a76105` before the release arrived. I checked that the
committed file and my working copy were identical (`git diff --stat a3a76105 -- <this file>`
printed nothing) before opening anything barred.

**The release message, quoted whole** (the one absolute path replaced by `<HELD_COPY>`, lines
re-wrapped, nothing else changed):

> Act 1 is committed and landed on main (commit a3a76105, unrevised); act 2 is now released.
> Act 2 may now read exactly one held file, the brief's sibling at `<HELD_COPY>`, and may open
> the barred records the brief's Phase 2 names (barred records and the delta's commit bodies).
> Follow the brief's Phase 2: append `### Reconcile` beneath your verdict, never revising act-1
> text; do NOT fold the sibling in yourself (the orchestrator folds it at the close). This
> release message goes into your verdict's provenance verbatim, with each absolute path replaced
> by its named placeholder (`<HELD_COPY>` for the sibling path above). Clear your scratch
> fixtures when done. Commit nothing. End your reply "ACT 2 SAVED".

It is process only: it names a file, the records I may open, the deliverable's shape and what
not to do. It asks nothing about the delta and points at no finding. No other message reached
me, from the orchestrator or from any author or brief-writer session.

**What I opened in act 2.** The held sibling, whole (73 lines: 4 facts, 12 questions). The
bodies of `da6d8dfd`, `a614678f` and `e1534c27`. The five intent records, whole. The pointers
`160/1540` and `160/1650`, whole. Of prior verdicts, the one that touches this delta,
`docs/reviews/2026-11-14-0227-estate-helper-sibling-resolution-cold.md`, at its per-commit
ledger (519-527) and the twelve lines a `grep` for this commit or the tools setting returns: it
raises nothing on this commit and hands it to this pass. The two author
session files, `docs/sessions/2026-11-16-1047-queue-run-78ca.md` and
`docs/sessions/2026-11-20-0737-queue-run-08cd.md`, at the lines that name the five items only;
they add nothing the intent records do not say. `docs/ROADMAP-DONE.md` was not opened: nothing
led there.

**Checks made at reconcile, and one that could not be made.**

- *Two levels deep (the sibling's F1).* Counting git repositories one and two levels under the
  estate folder: 31, all at the first level; 25 have the setting; 6 do not, atelier among them.
  The 5 others without it carry neither a pin nor the floor. That closes the point the
  brief-writer left unchecked and removes my act-1 caveat about group folders: every repository
  that carries the floor has the setting.
- *R7, a half-merged tools tree (the sibling's question 11).* A copy of `tools/floor.py` with
  conflict markers inserted, run as the hook runs it: exit 1, `SyntaxError`, nothing on stdout.
  `.githooks/pre-commit` 84 turns that into a blocked commit.
- *The estate-root form the sibling proposes (question 7).* `A="${ATELIER_ESTATE_ROOT:?}/atelier"`
  with the variable unset, under `bash -c`: exit 127, `parameter null or not set`, and the next
  command is not reached.
- *`CONCURRENCY.md` § *The trigger*, lines 46-48:* "A light, single-commit write — sync
  immediately before … trunk-based is enough." The called-gate paragraph's "light write made
  straight on that checkout" is what that section allows.
- ***NOT RUN: `GIT_DIR` exported in the session's environment (the sibling's question 3).*** I
  wrote six fixture probes for it. The harness refused the Bash command twice, and the only new
  element in the refused commands was the `GIT_DIR=` assignment. I did not work round the
  refusal. What git documents is that `GIT_DIR` overrides the repository `-C` would discover; I
  expect the command then acts on whatever repository the variable names, loud unless that
  repository holds the pin. That is reasoning from documentation, not a result, and I form no
  finding on it (`EVIDENCE.md` §19). The drift tests strip every `GIT_*` variable, so they do
  not cover the case either. It is a probe owed to whoever weighs FS7.

**The sibling's facts.**

- **F1** (31 repositories, 25 set, all absolute, all one value): matches my count exactly, with
  the addition above.
- **F2** (the plugin route; the plugin's directory is no git repository): the same fact as FS1,
  measured independently. One precision the sibling does not make: a plugin-only adopter's
  floor carries the bundled-mode bullet, which never runs this command, so the child that loses
  its check is a live-mode child whose hook is later installed or repointed the plugin way.
- **F3** and **F4**: as I found them (A7; `skills/repo/create.md` 186-194).

**The sibling's questions, each against act 1.**

1. *Plugin mode.* FS1. No surface tells that child how to get a result: `skills/repo/hook.md`
   does not mention the drift check, and the bullet says only "no result" (FS7). The alarm-fatigue
   reading is fair and I had not drawn it: a command that fails at every session start trains a
   session to skip it, by point 4's own reasoning. It strengthens FS1's case and does not change
   its severity, because no child is in that state.
2. *Wrong repository, exit 0.* P4: a `tools` directory inside an unrelated repository fails loud
   on the pin, after fetching there (FS11). The fork the sibling describes, one that holds the
   pin and whose `origin/main` equals it, is P11's shape: exit 0 and empty. Disclosed by the
   bullet's `origin` assumption; not raised.
3. *`/..` and `/`.* No `/.git` on this host (RR4). The `GIT_DIR` half is NOT RUN, above.
4. *An empty `ATELIER_TOOLS`, and a relative value.* The hook and the command use the same
   `${ATELIER_TOOLS:-…}` expansion (`.githooks/pre-commit` 55), so they agree on empty (P10 for
   the command). `floor.py`, `deadhook.py` and `floorhook.py` each treat empty as unset. On a
   relative value they also agree, in failing: the hook blocks from a worktree and the command
   exits 128 (P3). The "reported and ignored" check the sibling cites belongs to the estate-root
   setting; the tools setting has no such check, which is FS2.
5. *What the test extracts, and which copies are tested.* FS4 and FS12. The prose around the
   command is not tested by anything.
6. *The fetch failing with the setting present.* FS4 exactly: M1 stays green, and P6m shows the
   stale log a `;` would print.
7. *The estate-root key.* Act 1 said the estate-root key "would have failed in 25 of 25 children
   here". That stands as measured. The sibling's form changes what the failure would be: with
   `:?` it is loud, so the item's stated second reason for rejecting the key ("unset … it would
   need a `../` fallback") is not true of every way to write it. The first reason holds: the
   setting names a folder, and atelier need not sit directly under it by that name
   (`tools/test_estate.py` has a case for atelier inside a group folder). The estate-root form
   would avoid FS1 and FS2, since no hook route writes it. I still raise no finding on the choice
   of key; the three candidates (the tools setting, the estate root, `floorhook`'s checked
   resolver) belong in front of the principal with FS1.
8. *Security.* FS11, P13. `core.fsmonitor` did run from the target repository;
   `core.sshCommand` was not exercised because the fixture's transport was local. Same exposure
   as the hook's, which is what the sibling asks.
9. *The rotation half.* "Superseded, nothing to review" is my A7. `tools/archivecut.py`, the
   fleet skills and the template all describe retirement; none prescribes rotation. FS13 is the
   one dated row.
10. *§17 fail-open.* A6 and the *Checked and not raised* line. The generalisation holds for a
    malformed payload on both; `modelguard` denies one unreadable shape.
11. *The called gate.* A conflicted merge that leaves `floor.py` unparseable blocks the child's
    commit (R7): loud, the opposite of "still report success". A half-state that still parses
    would pass, and that is the case the paragraph describes. The window during a clean
    fast-forward I did not measure. The paragraph's reading of § *The trigger* is right (above).
    None of this touches FS3, which is about the other direction.
12. *The parent-only split.* The map's seven paths are in no child (0 of 25). Signature
    verification is conditional, FS8 (b).

**Per finding, against the sibling and the authors' account.**

- **FS1 — stands, MODERATE.** `320/180`'s done note: "That setting names atelier itself, is
  absolute in every child measured". True of what was measured; the note does not consider
  `skills/repo/hook.md`. The sibling reached the same fact (F2, question 1).
- **FS2 — stands, MODERATE.** The same sentence of the note: "absolute in every child measured"
  became "which is absolute" in point 4. Neither the sibling nor the record looks at the
  template's rewire line.
- **FS3 — stands, MODERATE.** `320/040`'s done note and `a614678f`'s body both say the worktree
  default "narrows it". The pointer `160/1650` asks this pass to "test whether the worktree
  default really narrows it". It narrows the mid-edit case and is the cause of the lag I
  measured. The filer's own words in `320/040`, "Your tree was clean when I checked", are the
  source of "No occurrence is recorded"; a clean tree is also what a stale one looks like.
- **FS4 — stands, minor.** The sibling's question 6 is the same point. `320/180`'s note claims
  only what the tests do pin.
- **FS5 — stands, minor.** Not in the sibling or any record.
- **FS6 — stands, minor, and half of it is a known deferral.** `320/180`'s note: "the children's
  own `../atelier` references stay with `320/660`", which is open. So the bullet's remaining
  `../` clause is tracked. The stale reason in `skills/repo/create.md` 141-144 is not mentioned
  anywhere I opened.
- **FS7 — stands, minor,** with the `GIT_DIR` probe owed.
- **FS8 — stands, minor.** `115/440`'s note and `a614678f`'s body say children run the signature
  checks "through `floor.yml`"; neither says "every", which is the doctrine text's own word.
- **FS9 — stands, minor, and the record explains it.** `320/040` was filed 2026-08-18 and says
  "the estate has an open strand on whether the scanner harness should be single-sourced". The
  done note of 2026-11-20 leaves the fix "with the open single-sourcing strand". `115/080` was
  already ticked at `a614678f` (`git show a614678f:<that item>` begins `- [x]`). The phrase was
  carried from a three-month-old item into doctrine without checking the strand was still open.
- **FS10 — stands, minor.** `a614678f`'s body calls itself a "Doctrine change" and names no
  changelog line.
- **FS11 — stands, minor.** The sibling's question 8.
- **FS12, FS13 — stand, notes.** The sibling's questions 5 and 9.

**Formed at reconcile.**

**FS14 — minor (formed at reconcile, from `115/410`'s done note) — §17's open question has no
open item.** `EVIDENCE.md` 392-402 says "What is open is whether a warn-only hook should read
for `<check> && <act>`", and that the answer is "the question of the value ranking". `115/410`'s
done note says the same: the second owed half "is a ranking question for the value test and is
not decided here". `115/410` is ticked. `PROPAGATION.md` 1139-1142 ranks a mechanism "against
every other piece of work on the board", and nothing on the board carries this one: a search of
`docs/roadmap/` for the chain reader finds `115/410` alone, and `020/460`, which §17 cites for a
hook's limits, does not mention it. It is the same class as FS9: doctrine names something as
open, and the board has closed the only item that held it. I could not have formed it in act 1,
when the item was barred beyond its status box.

- *Counsel:* risk. One item, or a line in `020/460`, gives the question somewhere to be ranked.

**The authors' account, screened.** The three commit bodies and five done notes claim nothing
the delta's own text does not. Two phrasings differ from the changelog and are consistent with
it: `da6d8dfd`'s body says the old command "printed nothing and read as current" (stdout empty;
the 128 and the message were on stderr), and `320/180` says two of the three tests fail against
the old text (M8 reds two). Nothing in them changes a finding.

**Per-commit ledger, restated.** `da6d8dfd`: body now read; FS1, FS2, FS4, FS5, FS6, FS7, FS10
(part), FS11, FS12, FS13. `a614678f`: body now read; FS3, FS8, FS9, FS10, FS14. `e1534c27`: body
now read; board only; none.

**Follow-up checklist, added to.**

- [ ] FS14: a home on the board for §17's chain-reader question.
- [ ] Owed probe: the command with `GIT_DIR` exported, in a shell the harness allows.
- [ ] With FS1: put the three candidate keys to the principal together.

While act 2 ran, one staged change that is not mine appeared in the worktree (the queue pointer
`160/1540`, the orchestrator's record). I did not touch it. The sibling is not folded in here;
the orchestrator folds it at the close.

**Resumed, 2026-11-29 from about 23:04Z.** The pass was cut off at 22:06Z, after the reconcile
text above had been written to this file and scanned, and before I had replied, written the
log's act-2 section or cleared my scratch. Nothing above this paragraph was changed on resume.
The orchestrator's resume message, quoted whole (three absolute paths replaced by
`<REVIEW_LOG>` and `<HELD_COPY>`, lines re-wrapped, nothing else changed):

> Resume: the weekly usage limit cut this pass off at 22:06Z, mid act 2, and has now reset; the
> principal ordered this pass finished. What was lost: your in-flight act-2 turn. What
> survives: act 1 committed and landed (`a3a76105`, unrevised); your partial act-2 edits to the
> brief, still uncommitted in the worktree (191 lines added, 3 removed, per `git diff --stat`);
> your review log at `<REVIEW_LOG>`, last written 2026-11-29T21:59Z; and the release I sent
> earlier, which still stands (the held copy at `<HELD_COPY>` and the barred records the
> brief's Phase 2 names). Read your review log first, then the brief's current text, and carry
> on from your own transcript. Do not redo or revise act 1. Finish `### Reconcile` per the
> brief's Phase 2 and do not fold the sibling yourself (the orchestrator folds it). All earlier
> rules still bind: commit nothing, no live writes, LOAD under `nice -n 10`, and clear your
> scratch fixtures when done. This resume message goes into your verdict's provenance verbatim,
> alongside the spawn prompt and the release message (REVIEW.md rule 4), with each absolute
> path replaced by its named placeholder (`<REVIEW_LOG>`, `<HELD_COPY>`, `<WORKTREE>`). End your
> reply "ACT 2 SAVED". If the limit hits again, stop at once and say so.

It is process only, like the release: what survived, what to read first, what not to redo. It
asks nothing about the delta. On resume I read my log, then this file from the Status line and
from the reconcile heading down, and found the reconcile whole: the 191 added and 3 removed
lines are the reconcile and the Status line, as I had left them. I did three things after it:
retried the `GIT_DIR` probe once, unchanged (refused a third time, so it stays NOT RUN and was
not worked round); wrote the log's act-2 section; and deleted my scratch fixtures. No finding,
severity or count changed on resume. The overall line stands as restated above.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-11-29)

The brief-writer's held sibling, folded in verbatim by the per-pass orchestrator, headless session
6a429d9d (off-tier: it formed no finding and wrote no severity). From the moment its writer saved
it, it was held user-local, outside the repo and every worktree. It was released to the Fable
reviewer only after act 1 had landed unrevised (`a3a76105`), and the reviewer's reconcile above
answers it. It is published here so a reader can check the reconcile against what the brief-writer
held back. Its text follows unchanged.

# Deferred sibling — `160/1540` (held; open only after act 1 is committed)

Written 2026-11-29 UTC by an Opus 5.5 subagent worker of headless brief-writer session 8a554ca5;
neither wrote any of the delta.
These are the brief-writer's own attack angles and the facts it measured. They are a floor, never a
fence: reconcile against them, do not anchor on them.

## Facts measured by the brief-writer (2026-11-29 UTC, HEAD `78bf586e`)

- **F1.** Counting git repositories one and two levels under the estate folder that holds the
  atelier main checkout: 31 repositories; 25 have `hooks.atelierTools` set, all absolute, all to
  the same value (the main atelier checkout's `tools`); 6 have it unset, atelier itself among them.
  No global `hooks.atelierTools`; `ATELIER_TOOLS` and `ATELIER_ESTATE_ROOT` unset in the
  brief-writer's shell. Whether the 5 unset non-atelier repos carry the floor was not checked.
- **F2.** `skills/repo/hook.md` (line 44 at HEAD) tells a session to set
  `git config hooks.atelierTools "$(cd "${CLAUDE_PLUGIN_ROOT}/tools" && pwd)"`. The installed
  atelier plugin on this machine lives in a versioned cache directory with a `tools/` folder, and
  that directory is not a git repository: `git -C <plugin root> log` fails with `not a git
  repository`. So in a child whose hook was installed the plugin way, the drift command fails on
  every session start.
- **F3.** `skills/create-repo/SKILL.md` no longer exists; its stamp check moved to
  `skills/repo/create.md` (lines 186–194), still exporting `ATELIER_TOOLS` before the command.
- **F4.** The `SESSIONS.md` rotation rule this delta reworded was removed by `b68cf410`; the only
  surviving mentions of rotation in `RECORD.md` § *The session log* describe the retired index in
  the past tense.

## Seeded questions

1. **Plugin mode (F2).** A child set up with `skills/repo/hook.md` points the setting at a plugin
   cache, whose parent is not an atelier checkout. The command then fails loud on every session
   start, which is "no result", forever. Does any surface tell that child how to get a result? Is a
   check that always fails a check, or alarm fatigue by design (`PROPAGATION.md` point 4's own
   *alarm fatigue kills the check* reasoning)?
2. **Wrong repo, exit 0.** If the setting names a `tools` directory inside some other git repo
   (a vendored copy, a fork, a monorepo), `git -C "$A"` walks up to that repo. Can `fetch -q && log
   <PIN>..origin/main` ever exit 0 with empty stdout there? (A pin absent from that repo should
   fail `unknown revision`; a fork that holds the pin and whose `origin/main` equals it would not.)
3. **`/..` reasoning.** The doctrine leans on `"" + "/.."` → `/..` → `/`. Is `/` guaranteed not to
   be inside a git repository on every supported host (a container whose root is a checkout; a
   `GIT_DIR`/`GIT_WORK_TREE` exported in the session's environment)? `GIT_DIR` set in the
   environment overrides `-C` discovery entirely: probe it.
4. **`ATELIER_TOOLS` set to empty.** `${ATELIER_TOOLS:-…}` treats empty as unset; the hook's own
   resolution order may not. Do the hook and the drift command agree on an empty variable, and on
   a relative value (the README says a non-absolute value is reported and ignored by the tools;
   the drift command does no such check)?
5. **The test extraction (A4).** The regex stops at "`` ` —``". Would the test still pass if the
   bullet's prose around the command changed meaning (for example, if the instruction to read
   output were dropped), and is anything testing point 4's copy, `skills/repo/create.md`'s copy,
   or the children's stamped copies, or only the floor bullet?
6. **No-drift test.** `test_no_drift_is_empty_output_and_exit_zero` runs from the worktree only.
   Does any test exercise the `fetch` failing (no network, no remote named `origin`) with the
   setting present, which is the original `&&` guard's reason to exist?
7. **`ATELIER_ESTATE_ROOT` (item's ask).** The DONE note rejects it because unset it needs a `../`
   fallback. Is that true of a command written as `${ATELIER_ESTATE_ROOT:?}/atelier`, which fails
   loud when unset, and does the estate root key avoid F2's plugin problem?
8. **Security.** The command runs git in a directory chosen by a config value at every session
   start. Repo-local git config is writable by anything that can write the child's `.git/config`;
   does git honour `core.fsmonitor`, `core.sshCommand` or similar from the *target* repo when run
   with `-C`, and is that a new exposure or the same one the hook already has?
9. **Rotation half (F4).** The pointer still lists `RECORD.md` § *The session log* as delta, but the
   text is gone at HEAD. Is the honest verdict on that half "superseded, nothing to review", and
   does anything (a child template, the `archivecut.py` docs, a skill) still prescribe rotation?
10. **§17 fail-open.** `EVIDENCE.md` §17 says both guards "let a payload they cannot read
    through". Re-drive it on both `tools/modelguard.py` and `tools/secretguard.py` with a malformed
    hook payload, and check whether the sentence's "so a hook fails open" generalises beyond the two.
11. **Called gate.** The paragraph says the worktree default "narrows" mid-edit exposure. A session
    working in a worktree of atelier still lands by merging into the main checkout; is there a
    window during `git merge` or a conflicted merge where the main checkout children call is
    half-written? Does `CONCURRENCY.md` § *The trigger* actually say light edits are made on the
    main checkout, as the paragraph implies?
12. **Parent-only split.** Is `blockscan`'s map really free of any path a child holds (read
    `tools/blockscan_map.json`), and does `floor.yml` run signature verification in every child
    unconditionally, or only where a child has opted in?

---

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The Fable reviewer's running log, kept outside the repo while the pass ran and appended here
unchanged by the orchestrator at the fold. The file was then deleted. No form-only fix was needed.

# Review log: atelier 160/1540 (reviewer, private while the pass runs)

Placeholders: `<WORKTREE>` = the review worktree; `<REVIEW_LOG>` = this file; `<SCRATCHPAD>` = the
reviewer's scratch directory; `<HELD_COPY>` = the held sibling (not read before release).

## 0. Start-up (2026-11-29T21:38Z)

- Model I find myself running as: Fable 5.2 (`claude-fable-5-2`). That is the Fable review tier.
- `uptime`: load averages 11.13 13.50 16.22 on a 12-core machine. Suites run under `nice -n 10`,
  one at a time, targeted where possible.
- No log existed at `<REVIEW_LOG>` before this write (`ls` returned no such file).
- Read in full: the brief (319 lines), `docs/method/REVIEW.md` (1067 lines). Session-log step
  skipped. Held sibling not looked for.
- `git -C <WORKTREE> rev-parse HEAD` = `593e3a9a`; `git status --short` empty.
- `git merge-base --is-ancestor da6d8dfd HEAD; echo $?` -> 0. Same for `a614678f` -> 0.
- Python 3.14.6, git 2.50.1 (Apple Git-155).

## 1. Delta read body-free (2026-11-29, about 21:39Z)

- `python3 tools/coldsweep.py --root . --commit da6d8dfd` -> subject, stat, diff of 7 files; body
  not printed; 4 board-store files left out; 0 rule-2 barred files touched.
- `python3 tools/coldsweep.py --root . --commit a614678f` -> subject, stat, diff of 2 files; body
  not printed.
- `e1534c27` not read (brief: board only).

## 2. My own load-bearing assumptions (lens 1), named after the diff and before any probe

Disclosure: I had read the brief whole, including its A1-A7, before naming these (reading is
atomic). These are the ones I would name from the diff itself.

- R1. "Where the hooks' tools live" equals "a git checkout of atelier whose `origin/main` is the
  published mainline". Fails if the tools directory is a copy, a plugin bundle, a symlink farm,
  or a linked worktree of atelier that later goes away.
- R2. Every mis-set case is loud: exit non-zero and stderr, never exit 0 with empty stdout. The
  risky shape is a value whose `/..` is not atelier but sits inside some other git repository
  (git discovers upward).
- R3. The command the test extracts and runs is the command a session reads: same bytes after
  markdown wrapping, same placeholder handling as the stamped child copy.
- R4. The setting has one resolution order (env, then git config), stated in one home, and the
  hook, the drift command and any other reader agree on it.
- R5. Running `git fetch` in a directory named by an env var or a git config value at every
  session start does not hand anyone code execution who did not already have it.
- R6. `/..` -> `/` is loud on every host (nothing at `/` is a repository), and the `$(git config
  ...)` failing inside the assignment does not change the exit path.
- R7. `git config hooks.atelierTools` with no `-C` reads the child's config: the session's cwd is
  inside the child (or a worktree of it) when the floor command runs.
- R8. The rotation text's retirement left no mirror stating it as live.
- R9. The folded paragraphs' statements about `modelguard`, `secretguard`, `blockscan`,
  `floor.yml` and the hook are true of the code at HEAD, including after later rewrites.
- R10. The parent-only test ("does what it checks exist anywhere but the parent?") is decidable
  by a session, and "the workflow step beside it says so" is true of the workflow.

## 3. HEAD text read (files and lines at `593e3a9a`)

- `docs/method/PROPAGATION.md` 43-65 (point 4), 132-245 (floor region; drift bullet 222-229),
  362-401 (bundled-mode variant), 960-1050 (§ Enforcement propagates too: called gate 992-1012,
  parent-only split 1019-1045).
- `skills/repo/hook.md` whole; `skills/repo/create.md` 150-260 (stamp check 186-197, step 6).
- `.githooks/pre-commit` whole; `diff .githooks/pre-commit tools/pre-commit.sample` -> identical.
- `tools/test_estate.py` 1-110 and the class `FloorDriftCheckFromAWorktree` (307-361).
- `tools/estate.py` 1-56 (docstring, `ENV_VAR`, `GIT_CONFIG_KEY`); `tools/pins.py` 384-700.
- `git log --format='%h %ad %s' --date=iso da6d8dfd..HEAD -- <the brief's five paths>` -> the
  same 10 commits the brief names. None read by body.

## 4. Re-run ledger (brief § Re-run obligation), 2026-11-29, about 21:42Z

| # | Command (from) | Brief observed | I observed |
|---|---|---|---|
| RR1 | `cd tools && nice -n 10 python3 -m unittest test_estate` (`<WORKTREE>`) | Ran 27, OK | Ran 27 tests in 13.5s, OK, exit 0 |
| RR2 | `cd tools && nice -n 10 python3 -m unittest test_estate.FloorDriftCheckFromAWorktree -v` | Ran 3, OK | Ran 3, OK, exit 0 |
| RR3 | `nice -n 10 python3 tools/stampscan.py --root . docs/build/templates/CLAUDE.md` | exit 0, identical, 110 lines | exit 0, `[identical] matches canonical region 'floor' (110 lines)` |
| RR4 | the drift command with `78bf586e`, both carriers unset (`git config --get hooks.atelierTools` rc 1; env unset; no `/.git`) | exit 128, stderr `fatal: not a git repository...`, stdout empty | exit 128, stdout 0 bytes, stderr `fatal: not a git repository (or any of the parent directories): .git` |

RR4 made no write: the fetch target was `/`, which is not a repository. (Two temp files for
stdout/stderr were written under `/tmp` by mistake and removed in the same command; later
captures go under `<SCRATCHPAD>`.)

## 5. Live count, read-only, counts only (2026-11-29, about 21:41Z)

Method: a scratch script (`<SCRATCHPAD>/r1540/count.py`, deleted at the end) imported
`tools/pins.py` and `tools/estate.py` from `<WORKTREE>`, called `pins.discover([parent of
atelier's main checkout], atelier, quiet=True)` (estate-root setting unset, so one level only),
and for each child ran only `git config --get`, `git rev-parse`, `git remote get-url`, `git
merge-base --is-ancestor`, `git worktree list` and one read of `CLAUDE.md`. It printed counters.

| Count | Fact |
|---|---|
| 25 | children discovered (carry a pin) |
| 24 | carry the floor stamp marker; 25 carry a Source & drift bullet |
| 8 | bullet in the new form (reads the setting) |
| 17 | bullet still in the old form (literal path), all 17 with a relative path |
| 25 | bullet's "canonical doctrine is ..." clause holds a relative path |
| 25 | `hooks.atelierTools` set; 25 in local scope; 0 with `extensions.worktreeConfig` |
| 25 | value absolute, a directory, basename `tools`, holds `floor.py` |
| 25 | `<value>/..` is a git toplevel, and it is atelier's MAIN checkout |
| 25 | that checkout has `origin` and `origin/main`; pin is an ancestor of its `origin/main` |
| 3 | children with at least one linked worktree |
| 0 | `ATELIER_TOOLS` in my env; 0 global `hooks.atelierTools`; 0 estate-root setting |

Scratch clone for later probes: `git clone -q <WORKTREE> <SCRATCHPAD>/r1540/atelier-clone`
(HEAD `593e3a9a`, its `origin` is the local repository, `origin/main` = `78bf586e`).

## 6. Sweeps (2026-11-29, between 21:42Z and 21:52Z)

- The brief's `coldsweep` command, verbatim with its six `--also-exclude` lines and the pattern
  `atelierTools|ATELIER_TOOLS|SESSIONS-ARCHIVE|rotat` -> 338 output lines (most `rotat` hits are
  secret-rotation doctrine). Re-run with the pattern `atelierTools|ATELIER_TOOLS` -> 142 hits
  over 826 files, 1090 excluded as barred. Display narrowed with `grep -v` on `docs/roadmap/`,
  `CHANGELOG.md`, `docs/method/census/` (none of them barred paths; the bar was coldsweep's).
- Same exclusions, pattern `115/330|SESSIONS-ARCHIVE|reading cost|owes a rotation|...|SESSIONS\.md`
  -> 241 hits. Every hit outside the board and CHANGELOG names `SESSIONS.md` as retired
  (`RECORD.md` 62-76, `REPO-STANDARD.md` 174-175 and 325, `skills/fleet/sweep.md` 39,
  `skills/repo/create.md` 281, `tools/archivecut.py`, `instruments/ccclose`, `ccopen`), or is a
  test fixture, or is a dated record (`docs/decisions/`, `docs/method/census/`). No hit states
  the `115/330` trigger. One dated census row still words the rotation rule as live: `docs/
  method/census/2026-11-16-1142-record-review-concurrency.md` 88 (`REC5`), 255, 313; and the
  2026-11-23-1730 census slice (line 112, written after the retirement) folds material "into
  `REC7` and `REC5`".
- `coldsweep --also-exclude docs/roadmap "log --oneline .*\.\.origin/main|fetch -q &&|drift
  check|drift command"` -> 50 hits. The command is stated in four places: `PROPAGATION.md` 46-47
  (point 4, `<PIN>`), 223-224 (floor, `<SHA>`), `docs/build/templates/CLAUDE.md` 109-110
  (stamped copy), `skills/repo/create.md` 190-191 (`<stamped-SHA>`). Only the template copy is
  machine-compared to the floor (RR3).
- `grep -n "fetch -q" tools/test_*.py instruments/*.test.js` -> no hit: no other test pins the
  command's text.
- Board items whose status box I read (first 5 bytes only): `320/040`, `115/440`, `115/410`,
  `115/330`, `320/180` all `[x]`; `320/660` `[ ]`. `115/080` (not barred): first 900 bytes read
  to learn what "single-sourcing the scanner harness" names; it is `[x]` and concerns the
  reason-required loader shared by scanners. Disclosed.
- `git show --stat --format='%h %s' e1534c27` -> subject and file stat only (5 board files). No
  body, no content. The brief said not to read it; I read the stat to learn whether it carried
  a CHANGELOG line (it does not). Disclosed.

## 7. Fixture probes of the drift command (`<SCRATCHPAD>/r1540/fx`, synthetic repos, hermetic
`GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1`)

Fixture: `up` (2 commits on `main`: "pinned", "moved since the pin"), `ate` = clone of `up` with
`tools/floor.py`, `child` + linked worktree `elsewhere/child-wt`. Command = the floor's text with
`<SHA>` -> the pin, run by `bash -c` (and once `zsh -c`) with cwd as stated.

| Probe | Setting | cwd | exit | stdout lines | stderr (first line) |
|---|---|---|---|---|---|
| P1 | absolute `ate/tools` | main | 0 | 1 | none |
| P1 | same | linked worktree | 0 | 1 | none |
| P9 | same, `zsh -c` | linked worktree | 0 | 1 | none |
| P2 | unset | linked worktree | 128 | 0 | `fatal: not a git repository (or any of the parent directories): .git` |
| P2b | unset | not a repo | 128 | 0 | same |
| P3 | relative `../ate/tools` | main | 0 | 1 | none |
| P3 | relative `../ate/tools` | linked worktree | 128 | 0 | `fatal: cannot change to '../ate/tools/..': No such file or directory` |
| P4 | a `plug/tools` dir inside an UNRELATED repo with its own origin | worktree | 128 | 0 | `fatal: Invalid revision range <pin>..origin/main`; the unrelated repo's `FETCH_HEAD` was written |
| P4c | a nested dir of the atelier clone | worktree | 0 | 1 | none (found upward) |
| P5a | `extensions.worktreeConfig` on, value written default scope | worktree | 0 | 1 | none |
| P5b | value written `--worktree` in main | main | 0 | 1 | none |
| P5b | same | linked worktree | 128 | 0 | `fatal: not a git repository ...` |
| P7 | env names a missing dir, config good | worktree | 128 | 0 | `fatal: cannot change to ...` (env wins) |
| P10 | env set to empty string, config good | worktree | 0 | 1 | none |
| P8 | value with a space in the path | worktree | 0 | 1 | none |
| P12 | value names a linked worktree of atelier | worktree | 0 | 1 | none |
| P6 | origin gone (fetch fails), `&&` as shipped | worktree | 128 | 0 | `fatal: '<FX>/gone' does not appear to be a git repository` |
| P6m | same, `&&` mutated to `;` | worktree | 0 | 1 | same stderr, exit 0, stale log printed |
| P11 | value names a clone whose `origin` is a stale local mirror; pin = mirror tip | worktree | 0 | 0 | none; true upstream is 1 commit past the pin |
| P13 | value names a repo carrying `remote.origin.uploadpack`, `core.fsmonitor`, `core.sshCommand` and a `reference-transaction` hook that each `touch` a marker | worktree | 0 | 3 | none; markers written: uploadpack, fsmonitor, reference-transaction (not ssh: local transport) |
| P13b | same repo named by `ATELIER_TOOLS` only, child config good | worktree | 0 | 4 | none; same three markers |
| P15 | value whose text holds a literal `$(touch ...)` | worktree | 128 | 0 | not evaluated: no marker |
| P15b | value `--` (my probe meant `-x/tools`; `git config` stored `--`) | worktree | 128 | 0 | `fatal: cannot change to '--/..'`: read as a path |
| P16 | a non-repo dir holding `tools/floor.py` (the hook's own `[ -f "$tools_dir/floor.py" ]` test passes for it) | worktree | 128 | 0 | `fatal: not a git repository ...` |

P14 (a directory owned by another user, `safe.directory`): NOT RUN, needs a second uid.

## 8. Tests: hermeticity and mutation (scratch clone of atelier at `593e3a9a`)

- `tools/test_estate.py` 30-34 `_hermetic_env` drops `GIT_*` and `ATELIER_ESTATE_ROOT`, sets
  `GIT_CONFIG_GLOBAL=/dev/null`. It does not drop `ATELIER_TOOLS`, the first carrier the command
  under test reads. (`tools/test_deadhook.py` 38 drops it; `tools/test_precommit.py` sets it to
  `""` in each call.)
- T1: `ATELIER_TOOLS=<FX>/ate/tools python3 -m unittest test_estate.FloorDriftCheckFromAWorktree`
  -> `FAILED (failures=2)`: `test_drift_prints...` and `test_no_drift...` red with `fatal:
  Invalid revision range`; `<FX>/ate/.git/FETCH_HEAD` was written by the run.
- T1b: the same env, `test_no_setting_fails_loudly_rather_than_reading_as_current` alone -> `OK`,
  and the env-named clone was fetched: the test passed on "bad revision in the env-named repo",
  not on "no setting".
- T1c: the same env, whole `test_estate` -> 27 run, 2 failures (the same two).
- CI: `.github/workflows/ci.yml` 107-108 runs the tool suite with no `ATELIER_TOOLS` in `env`
  (`grep -n "ATELIER_TOOLS\|atelierTools" .github/workflows/*.yml` -> no hit), so CI is not
  affected; a shell that exported it (as `skills/repo/create.md` 189 tells a scaffolding session
  to) is.
- Mutations of the floor bullet's command in the scratch clone (`mutate.py`; file restored,
  `git status --short` -> 0 lines after):

| Mutation | 3 drift tests |
|---|---|
| M0 none (control) | OK |
| M1 `&&` -> `;` | OK (unpinned) |
| M2 `fetch -q &&` removed | OK (unpinned) |
| M3 `origin/main` -> `HEAD` | OK (unpinned) |
| M4 env carrier removed | OK (unpinned) |
| M5 git-config carrier removed | FAILED 2 |
| M6 `/..` removed | OK (unpinned; git finds the repo upward from `tools/`) |
| M7 quotes around `$A` removed | OK (unpinned; no fixture path holds a space) |
| M8 literal `../atelier` restored | FAILED 2 |
| M9 `2>/dev/null` on both git steps | FAILED 1 |
| M10 `|| true` appended | FAILED 1 |

## 9. Live read-only measurements (counts only)

- `<SCRATCHPAD>/r1540/live.py`: 3 children have a linked worktree on disk, all 3 with the
  new-form bullet. From one such linked worktree: (i) the command's first statement resolves `$A`
  to atelier's main checkout (True); the log half alone, no fetch, exit 0, 71 lines; (ii) the
  whole floor command verbatim with `ATELIER_TOOLS` naming the scratch clone: exit 0, 5 lines,
  0 stderr bytes; the scratch clone's `FETCH_HEAD` was written. **The fetch into the live
  atelier checkout was NOT RUN** (a write); the config-carrier path and the fetch were therefore
  exercised separately, never together, on a live child.
- `count2.py`: 0 of 25 children hold any of `blockscan`'s 7 mapped paths; 23 of 25 have a
  workflow that calls atelier's reusable `floor.yml`; 2 have no `.github/workflows`.
- Atelier's main checkout (the directory all 25 settings name): on `main`, 0 dirty paths, 0
  ahead, **66 commits behind its own `origin/main`** (refs as last fetched; HEAD dated
  2026-11-29T08:40Z, `origin/main` 2026-11-29T21:43Z); 6 files under `tools/` differ between the
  two (`conflictscan.py`, `modelguard.py`, their tests, `test_floor.py`, `README.md`).
- `count3.py`: stamped `CONTRIBUTING.md` rewire line `git config hooks.atelierTools ...` in the
  25 children: 9 relative (`../...`), 2 absolute or computed, 1 other, 13 none. 25 of 25 have a
  `../`-relative "canonical doctrine is" clause; 8 carry it in the same bullet as the new
  command.
- Installed plugin (from the harness's installed-plugins record, classification only): one
  atelier entry; its install directory holds `tools/floor.py`, is not atelier's main checkout,
  and is inside no git repository.

## 10. Code and workflow checks for the folded paragraphs

- `tools/blockscan.py --check --warn --root <FX>/child` -> exit 2, `cannot read map
  <FX>/child/tools/blockscan_map.json`. With `--map <WORKTREE>/tools/blockscan_map.json` -> exit
  2, `mapped path does not exist: docs/method/PROPAGATION.md`. `--warn` did not downgrade either.
- `tools/blockscan_map.json` names 7 paths (6 under `docs/method/`, 1 template).
- `.github/workflows/ci.yml` 98-130: the selftest, tool-suite, instrument and man-page steps carry
  comments, none saying the step is parent-only; 186-215: the `blockscan` steps say
  "atelier-only" and why; 217-235 signature steps against atelier's own `allowed_signers`.
- `.github/workflows/floor.yml` 135-182: child signature verification, trust list from the
  child's pin; skipped with a warning when `CLAUDE.md` has no pin or the pin predates
  `allowed_signers`; warn-first.
- Guards, payloads fed from a file on stdin (a first attempt that put the payload text in the
  Bash command was itself denied by the machine's live `secretguard` hook: live evidence that a
  `PreToolUse` hook reads Bash command text before it runs):

| Tool | Payload | Result |
|---|---|---|
| modelguard | Bash start, no model | deny |
| modelguard | Bash start, model named | allow (exit 0, no output) |
| modelguard | Agent, no `model` | deny |
| modelguard | Agent, `model` set | allow |
| modelguard | not JSON | allow |
| modelguard | `command` not text | allow |
| modelguard | names the binary, unterminated quote | deny |
| modelguard | `git status && git commit -m x` | allow |
| modelguard | `git commit -m x` | allow |
| secretguard | print verb on a secret path | deny |
| secretguard | `ls` on a secret dir | allow |
| secretguard | not JSON | allow |
| secretguard | `command` not text | allow |
| secretguard | `git status && git commit -m x` | allow |
| secretguard | `git commit -m x` | allow |

- `grep -ln PreToolUse tools/*.py instruments/*` (tests excluded) -> `modelguard.py`,
  `secretguard.py` only.
- `tools/modelguard.py` 93-95: the docstring says a launch from inside a script is not seen.
- Cross-references reached: `CONCURRENCY.md` 29 `## The trigger` exists; `PROPAGATION.md`
  1088 `## When a rule keeps breaking`, 1139-1142 holds the value-ranking sentence; board items
  `020/220`, `020/460` exist by filename.
- `CHANGELOG.md`: `grep -n "320/040\|115/440\|115/410\|mid-edit\|called gate\|parent runs
  alone\|115/330\|reading cost"` -> one unrelated hit (1976). No entry for `a614678f`'s three
  paragraphs or for `da6d8dfd`'s rotation-trigger change; the drift entry is at 975-981.

## 11. Candidate findings, with the criterion that decides each

| ID | Severity | Evidence | Criterion |
|---|---|---|---|
| FS1 | MODERATE | `skills/repo/hook.md` 41-44, 62-63; `tools/README.md` 3261-3262; P16; plugin install classification (§9) | V1, V5; lens 1 (R1) |
| FS2 | MODERATE | `PROPAGATION.md` 52-54; `templates/CONTRIBUTING.md` 20; `create.md` 141-144, 216-219; P3; 9 of 25 relative rewire lines | V1, V5; A1 |
| FS3 | MODERATE | `PROPAGATION.md` 1004-1007; main checkout 66 behind `origin/main`, 6 `tools/` files differ; `floor.py --list --plane hook` shows `conflictscan` enforced | V1; lens 4 (OWASP A08) |
| FS4 | minor | M1, M2, M3, M4, M6, M7 green; P6m | lens 2 (tests reviewable); the brief's acceptance test |
| FS5 | minor | `test_estate.py` 30-34; T1, T1b, T1c | lens 2 |
| FS6 | minor | bullet 222 and 226; `create.md` 141-144; `PROPAGATION.md` 86-89; 25 of 25 relative clause | V3, V4, V5 |
| FS7 | minor | `PROPAGATION.md` 55-57; RR4, P2 | V1; lens 1 |
| FS8 | minor | `PROPAGATION.md` 1036-1037, 1041-1043; `ci.yml` 98-130, 186-215; `floor.yml` 154-163; 23 of 25 | V1 |
| FS9 | minor | `PROPAGATION.md` 1007-1011; `115/080` `[x]`, `320/040` `[x]` | V5 (the rule a cross-reference reaches) |
| FS10 | minor | `PROPAGATION.md` 29, 401-407; `CHANGELOG.md` search | V3 |
| FS11 | minor | P13, P13b, P4; `pre-commit.sample` trust note; `floorhook.py` 43-46 | lens 4, V6 |
| FS12 | note | four statements; RR3 covers one | V4 |
| FS13 | note | census `REC5` rows | V3 (A7) |

Checked and not raised: the key against the estate-root setting (0 of 25 resolve one); adoption
(8 of 25 new form, 17 old); `extensions.worktreeConfig` (P5b loud, 0 of 25); stale mirror (P11,
disclosed assumption); `blockscan` exit 2 (true, first cause the map); §17 "fails open" (true of
a malformed payload; `modelguard` denies one unreadable shape); §17 "two atelier tools";
rotation half (moot); bundled-mode variant (does not use the command).

## 12. Writing act 1 (2026-11-29, about 21:56Z to 22:00Z)

- Verdict appended to the brief below a `---` divider; Status line replaced (the diff's one
  deleted line). `git diff --stat` -> 1 file, 587 insertions, 1 deletion.
- Scanners over the edited file, each `python3 tools/<x>.py --root . <file>`: `reviewscan` 0,
  `leakscan` 0, `secretscan` 0, `linkscan` 0, `conflictscan` 0, `datescan` 1 then 0 (a
  relative-time word in FS3, reworded before the save; no other act-1 text changed after it).
- Lines over 100 columns in my text, tables aside: one, the board-file path inside the quoted
  spawn prompt, which cannot be broken.
- `/security-review`: not run; discharged with grounds in the verdict (lens 4).
- Scratch fixtures and scripts kept until act 2 in case a reconcile check needs them; they hold
  synthetic repositories and one scratch clone of the public atelier repo, no child content and
  no captures.
- Stopped. Waiting for the release message.

## 13. Act 2: release and reconcile (2026-11-29, 22:01Z to 22:06Z)

- Release message received from the orchestrator (quoted in the reconcile). Before opening
  anything barred: `git status --short` empty; `git rev-parse --short HEAD` = `a3a76105`;
  `git diff --stat a3a76105 -- <the brief>` printed nothing (act 1 committed as I left it).
- Read `<HELD_COPY>` whole: 73 lines, 4 facts (F1-F4), 12 questions.
- `git show -s --format='%h %an %ad%n%B' --date=iso` for `da6d8dfd`, `a614678f`, `e1534c27`:
  bodies read.
- `cat` of the five intent records (`320/180`, `115/330`, `115/440`, `320/040`, `115/410`) and of
  the pointers `160/1540`, `160/1650`: read whole.
- `git show a614678f:docs/roadmap/115-.../080-...md | head -c 6` -> `- [x] `: `115/080` was
  already ticked when `a614678f` landed (FS9).
- `grep -rln -i "chain reader|chain-reader|chain-reading|reads for a check chained|check &&
  act|<check> && <act>" docs/roadmap` -> `115/410` only. `grep -n "§17|EVIDENCE.*17|chain"` over
  `020/240` and `020/460` -> no hit. Status boxes: `020/460` `[ ]`, `020/240` `[x]` (FS14).
- `grep -rlE "da6d8dfd|a614678f|qr-78ca-record|qr-08cd-docfix" docs/reviews docs/sessions` ->
  two review files. `docs/reviews/2026-11-14-0227-estate-helper-sibling-resolution-cold.md`:
  read 519-527 (its per-commit ledger: `da6d8dfd`, "none here; own pass `160/1540`") and the
  twelve lines `grep -nE "da6d8dfd|a614678f"` and `grep -n "ATELIER_TOOLS|hermetic"` return.
  `docs/reviews/2026-11-29-1950-evidence-18-to-21-cold.md`: one matched line (100), a commit
  list in another pass's brief; nothing else of it read.
- `docs/sessions/2026-11-16-1047-queue-run-78ca.md` and `2026-11-20-0737-queue-run-08cd.md`:
  only the lines a `grep` for the five item numbers returned (4 and 1 lines).
- Reconcile probes:
  - Two-level count (inline script, counters only): 31 git repositories at one or two levels
    under the estate folder, all 31 at level one; 25 setting set; 6 unset = atelier + 5; of the
    5, 0 carry a pin and 0 carry the floor. Matches the sibling's F1.
  - R7: a copy of `tools/floor.py` under `<SCRATCHPAD>/r1540/q11/` with five conflict-marker
    lines inserted before `def resolve_tools_dir`; `python3 <copy> --list --plane hook` -> exit
    1, stdout 0 bytes, last stderr line `SyntaxError: invalid syntax`. `.githooks/pre-commit`
    84: `python3 "$tools_dir/floor.py" --plane hook ... || status=1`.
  - `bash -c 'unset ATELIER_ESTATE_ROOT; A="${ATELIER_ESTATE_ROOT:?}/atelier"; echo reached'`
    -> `bash: ATELIER_ESTATE_ROOT: parameter null or not set`, exit 127, `reached` not printed.
  - `sed -n 44,54p docs/method/CONCURRENCY.md`: lines 46-48, the light single-commit write.
  - `sed -n 181,189p tools/deadhook.py`: `if env:` (an empty variable is treated as unset).
  - `GIT_DIR` probes R1-R6 (the command with `GIT_DIR=<fixture>/.git` exported; six cases):
    NOT RUN. The harness denied the Bash command at 22:02Z and again at 22:03Z ("Permission to
    use Bash has been denied"); a plain command straight after was allowed, and the only new
    element in the two denied commands was the `GIT_DIR=` assignment. Not worked round.
- Reconcile appended to the brief beneath the act-1 verdict, Status line replaced. `git diff
  --stat a3a76105 -- <the brief>` -> 191 insertions, 3 deletions (the 3 are the Status line).
  Scanners over the file: `datescan`, `leakscan`, `secretscan`, `linkscan`, `reviewscan`,
  `conflictscan` all exit 0. No line of mine over 100 columns in the reconcile.
- While act 2 ran, `git status --short` showed one staged change not mine (the `160/1540` queue
  pointer). Not touched.
- Cut off at 22:06Z by the usage limit, before the reply, this section and the scratch clean-up.

## 14. Resume (2026-11-29, from 23:04Z)

- Resume message received (quoted in the brief). `uptime`: load 4.75.
- Read this log first (sections 0-12 present; no act-2 section), then the brief's Status line
  and its text from `### Reconcile` down. `git rev-parse --short HEAD` = `8fbb5610` (the
  orchestrator's commit since); `git status --short`: the brief only; `git diff --stat a3a76105
  -- <the brief>` -> 191 insertions, 3 deletions, as left. The reconcile was whole.
- Retried the `GIT_DIR` probe command once, unchanged: denied a third time. Stays NOT RUN.
- Appended one paragraph and the quoted resume message beneath the reconcile; nothing above it
  changed. `git diff --stat a3a76105 -- <the brief>` -> 220 insertions, 3 deletions. The six
  scanners again exit 0.
- Wrote section 13 from the transcript, then deleted `<SCRATCHPAD>/r1540` (fixtures, scripts,
  the scratch clone, draft text). The held sibling was read once and neither copied nor folded.
- Final state: act 1 unrevised; reconcile saved; 14 findings (0 MAJOR, 3 MODERATE, 9 minor, 2
  notes), FS14 formed at reconcile; nothing committed by me.
