# Cold pass — `cctranscript` reads a task notification the same way as an attachment record and as a user record

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4 (a guard or a rule is doctrine by
function, rule 3).
**Tier:** Fable 5.1, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Status:** REVIEWED 2026-11-29 UTC, acts 1 and 2 written: PASS-WITH-FINDINGS (0 MAJOR, 1 MODERATE,
5 minor, 6 note; one note formed at reconcile). Reviewed by a fresh Fable 5.2 session under
orchestrator `6c006055`, in the drain the principal approved. No finding is decided. The
sibling and the review log are folded below the reconcile (2026-11-29 UTC). Brief written 2026-11-09 UTC by session `d4a0fcf3`, a
headless Opus 5.5 brief-writer.
**Queue pointer:**
`docs/roadmap/160-doctrine-review-owed/991-rule-4-cold-pass-queued-notification-records-one-way.md`.
**Size of this pass:** small: about 40 lines of code, one commit.
**Why it earns a review:** `cctranscript`'s turn numbering and harness classification are what
`ccclose` and the session records quote as refs. The worst failure is a ref that shifts, or a
harness event shown as the principal's words.

## Spawn provenance

- **Author of the work under review:** a principal-opened Opus 5.5 queue run, session `4c65083c`,
  2026-11-03, and the Sonnet worker it dispatched, which wrote the code (per the queue pointer). The
  author queued this pass and does not take it.
- **Who wrote this brief:** session `d4a0fcf3` (`claude-opus-5-5`), a headless brief-writer started
  2026-11-09 UTC by coordinating session `74f2b8cd` (Opus 5.5), on the principal's request to brief
  every owed pass. Neither wrote any of this delta. **Off-tier for review, disclosed: the
  brief-writer forms no finding and writes no severity**, and stops after writing. It ran no review
  and used no Fable model. `74f2b8cd` built none of these subjects and forms no finding; its launch
  prompt is the brief-writer's only instruction.
- **Barred from running this pass:** session `d4a0fcf3` and session `74f2b8cd` (whoever writes a
  brief does not run it, the principal's rule), and the author session named above with everything
  it started.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from `74f2b8cd`: the
  item numbers, the rules of the run, and the statement that it built none of these subjects. It
  carried no framing of the work. The brief-writer had no contact with the author session or its
  workers.
- **Who reviews:** a fresh Fable 5.1 session started for this pass alone, by a session that passes
  rule 4's criterion. An orchestrator may hold the context partition and commit the records
  off-tier, only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict.
- ⚠️ **Brief-writer's exposure, disclosed** (rule-2 and author-account material met before writing):
  its launch prompt; `skills/review-brief/SKILL.md` and `docs/method/REVIEW.md` whole; the board
  item whole; the intent records' opening part and every line naming the principal or a landing
  account; every delta commit body-free through `tools/coldsweep.py --commit`; commit subjects
  through `git log`; `docs/reviews/2026-11-06-2027-secretscan-public-pem-spans-cold.md` whole,
  **including that pass's verdict and folded sibling** (a different subject, read for house form),
  the acceptance-test section and the status and overall verdict lines of
  `docs/reviews/2026-10-26-0928-g3-grace-metadata-sets-cold.md` (the counts only), and the opening
  30 lines of board item `160/980`; three lines of `docs/SESSIONS.md` and the opening of
  `docs/sessions/2026-11-06-2022-fable-passes-850e.md`; the results of the re-run lines below. It
  did **not** open any other prior verdict or any delta commit's message body. Its harness also
  loaded user-level and repo instruction files and a memory index, which hold private context this
  brief does not carry. Everything evaluative it formed is in the sibling.

## The acceptance test

No record the brief-writer read carries a ruling of the principal's on this design. Judge it against
the module's own account of turn numbering in `instruments/cctranscript`'s header comment and in
`instruments/man/cctranscript.1`.

## What the work is

- **`3de818b`** — `cctranscript: read an attachment task notification as harness (210/260)`.

Delta paths, read at each commit and at HEAD:

- `instruments/cctranscript`, `instruments/cctranscript.test.js`, `instruments/ccclose.test.js`,
  `instruments/man/cctranscript.1`, `instruments/README.md`, `CHANGELOG.md`

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor 3de818b HEAD; echo $?
python3 tools/coldsweep.py --root . --commit <sha> --path instruments/cctranscript --path \
  instruments/cctranscript.test.js --path instruments/ccclose.test.js --path \
  instruments/man/cctranscript.1 --path instruments/README.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic (rule
1). The commit also touches board records; those are barred until phase 2, so always pass `--path`.

Then see what has landed on those paths since, and read anything new the same way, only as far as it
bears on this delta at HEAD: `git log --oneline 3de818b..HEAD -- instruments/cctranscript
instruments/cctranscript.test.js instruments/ccclose.test.js instruments/man/cctranscript.1
instruments/README.md`.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- An attachment task notification "reads as harness too, but takes no exchange number" so no quoted
  ref shifts.
- "Census of ~980 such records in the live store (2026-11-03)": every one has that command mode, an
  absent or task-notification origin, a string prompt opening with the tag.
- A peer's `<cross-session-message>` and any unrecognised command mode or origin are not included.
- `--json` carries a null ref for such a turn (man page); the replies after it keep numbering.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** the classifier for user-type records as reviewed under
`2026-10-17-1010-harness-classification-cold.md`; later changes `63303d2` and `457f374`, except as
they bear on HEAD.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   this the right problem, solved at the right altitude and in the right shape, against the
   acceptance test?
2. **Correctness & quality.** Re-drive the claims above. Record each overclaim against the text that
   makes it.
3. **Completeness / harvest.** Every surface that states this behaviour (V3); one home (V4); no
   contradiction (V5). Find tests that would stay green on a broken delta by mutating a scratch
   copy.
4. **Security & privacy**, mandatory: at design altitude what this exposes, over-collects or leaks
   by weakness of design; at code altitude the likely vectors for its class, checked against an open
   catalogue (OWASP ASVS or the domain's equivalent). Aim `/security-review` at code only from a
   clean tree, as *House rules* says; weigh a clean pass over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-09 UTC, from the worktree root,
in the foreground or under `nice`; its results are held in the sibling. Read exit codes explicitly.
Check `uptime` first and run the heavy lines under `nice -n 10`. Use the `python3` first on the
machine's `PATH`.

```
node --test instruments/cctranscript.test.js
node --test instruments/ccclose.test.js
nice -n 10 python3 -m unittest discover -s tools
```

## House rules for this run

- **Live systems:** read-only reads of live systems as needed; no live writes. A check that needs a
  write is marked NOT RUN, with why. No push, no write to GitHub, no network service changed.
- **Never print a secret** or any personal data. Probes use scratch copies and synthetic fixtures
  under your scratchpad, deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file. Other
  sessions may be live on this machine: touch nothing outside your worktree and scratchpad. Child
  repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by bare
  name from `PATH`: use `python3 tools/<x>.py` or `instruments/<x>` from your worktree.
- `/security-review` reads the session's pending diff, not this delta. Aim it at the code by
  reproducing the diff in a scratch clone, or discharge it by grounds and do the code-altitude read
  by hand, never with this brief or its sibling dirty.
- This pass is pending while you run it: anything you write to the session log, the pointer or a
  commit subject before phase 2 names the sibling by file and count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, private repo name or path.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the sibling .deferred.md under the rule-1 split, opened only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every prior
verdict in `docs/reviews/`, this brief's sibling
`docs/reviews/2026-11-09-0207-notification-records-one-way-cold.deferred.md` (a held-back file,
now folded below the verdict; by count: 5 questions, 0 facts), every other item under `docs/roadmap/160-doctrine-review-owed/` beyond
its title, every delta commit's message body, and these intent records beyond their first line:

- `docs/roadmap/210-instruments-open-features/260-notification-records-read-two-ways.md`

The delta's own docstrings, comments, README, design note and `CHANGELOG.md` entries carry the
author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/260-notification-records-read-two-ways.md \
  'isNotificationQueuedCommand|task-notification|inline'
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions and the re-run
list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you were
spawned, your tier, any orchestrator, what you read, the UTC day), per-lens answers, V1–V7 each
answered or discharged with grounds, each load-bearing assumption damaged or confirmed with its
probe, a per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix
`TN`: `TN1`, `TN2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. Then STOP:
act 1 is committed, unrevised, **before** the sibling is opened. Edit no other file.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the delta's commit bodies;
append `### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions
and the author's account, any finding formed at reconcile marked as such, and the overall line
restated. Never revise act-1 text. Then fold the sibling in below the reconcile and delete it.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.

---

## Verdict, act 1 (2026-11-29 UTC)

**Overall: PASS-WITH-FINDINGS — 0 MAJOR, 1 MODERATE, 5 minor, 5 note.** The two things the brief
names as the worst failure did not happen: no existing ref shifts (checked on every one of 1,831
live session logs), and no attachment notification is shown as the principal's words. The one
MODERATE is at the edge the delta opened: a search row for one of these notifications prints the
number of a different turn.

### Provenance

- **Reviewer:** a fresh session started for this pass alone. Model as the harness reports it to
  me: **Fable 5.2** (`claude-fable-5-2`). The brief names Fable 5.1; the spawn prompt and
  `REVIEW.md` rule 4 name the tier as Fable, checked at selection. Disclosed so the difference in
  version is on the record.
- **Spawned by** the per-pass orchestrator, headless session `6c006055` (Opus 5.5, off-tier),
  which holds the context partition, forms no finding and writes no severity. That orchestrator
  was started by drain session `3df9970b`, which wrote no brief and built no subject under review.
  I was not started or instructed by any barred session: the brief bars `d4a0fcf3`, `74f2b8cd` and
  author session `4c65083c` with everything it started, and the barred set used is exactly the
  brief's. The pass runs under the principal's weekly drain approval for Fable work (his words are
  in the drain's private record, not here).
- **The spawn prompt is quoted verbatim** in the attached block at the end of this act, with each
  absolute path replaced by a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`), as rule 4 asks. It
  holds process only: paths, tools, bars, the deliverable's shape. It holds no question about the
  delta and no pointer to where risk lives. No release or resume message exists yet.
- **Contact:** none with the author session, the brief-writer or its coordinator. The only
  instruction I hold is the spawn prompt.
- **Worktree:** `<WORKTREE>`, at `d99493cb`. Read-only to me except this file. Scratch work sat in
  my scratchpad and is deleted at the end of the pass.
- **UTC day:** 2026-11-29 (`date -u`).

**What I read, in order.** The spawn prompt; the instruction files the harness loads (a user-level
one that holds private context this record does not carry, and the repo's `CLAUDE.md`); this brief
whole; `docs/method/REVIEW.md` whole; then the delta and the surfaces listed under *Method*. I
skipped the session-log step. I did not open `docs/ROADMAP.md`, anything in `docs/sessions/`,
any prior verdict, any item under `docs/roadmap/160-doctrine-review-owed/`, the `210/260` intent
record (not even its first line), or any commit message body. The two single-file records the
brief bars by name (the done list and the session index) are no longer in the tree; the done
list's successor, `docs/roadmap/990-done-before-the-split/`, is barred by `coldsweep`'s default
and I did not open it (TN11). The sibling was never looked for.

**Exposure, disclosed.**

- Commit subjects. `git log --oneline` printed the subject of the delta commit and of about 140
  later commits (my first `git log` on the delta paths included `CHANGELOG.md`, which nearly every
  commit touches). Subjects are not barred. Two read as accounts of earlier review rounds on this
  tool (`e8c7d631`, `457f374d`); neither speaks of this delta.
- Sweep output. Two `coldsweep` runs, with the brief's two `--also-exclude`s and never
  `--include-barred`, printed single matching lines from board items outside the barred set:
  `020/420`, `210/070`, `210/080`, `210/250` (four lines), `210/460`, `210/690`, `290/070`. The
  `210/250` lines are that earlier item's account of the user-record classifier, a named non-goal.
  None speaks of `210/260`.
- Code comments in the delta files at HEAD cite earlier findings by id (`HC1`, `HC2`, `HC11`,
  `CS2`, `CS3`, `FP1` and others). They are the files under review and not barred; I opened none
  of the verdicts they point at.
- The harness scratchpad is shared with the orchestrator's session. An `ls` showed three files
  there that are not mine, by name only; I opened none.
- **Two process slips, mine.** Twice I wrote `cd` in a compound command (`cd "<WORKTREE>" &&
  python3 tools/coldsweep.py ...` and `cd / ; ... node --test <absolute path>`), against the spawn
  prompt's "never `cd`". Neither changed any state; the second run was repeated from the worktree
  root without `cd`, and that repeat is the one the re-run ledger counts.

### Method

In this order. Every command and result is in the review log, which the orchestrator appends
below at the fold; the log's entry ids (`C1`…, `R1`…, `P1`…, `M1`…) are cited here.

1. **Floor first.** `git merge-base --is-ancestor 3de818b HEAD` → 0 (`C2`). The commit read
   body-free with the brief's `coldsweep --commit` line (`C3`), and its `CHANGELOG.md` hunk the
   same way with `--path CHANGELOG.md` (`C7`), because the brief's command leaves that path out
   (TN11). File names from `git diff-tree --name-status` (`C4`).
2. **Named my own load-bearing assumptions** (next section) before reading the brief's claims
   against the code.
3. **Read the delta at HEAD**, whole spans, not hunks: `instruments/cctranscript` 1–79, 430–669,
   760–916, 929–1129, 1340–1722; the man page 40–160, 255–394, 725–815; the README passage; the
   tests 676–875 and 925–1175; `ccclose` 215–250 and 780–890, its design note and man page where
   they state numbering (`C6`). Later commits on the paths (`C5`) were read only as HEAD text.
4. **Live store, read-only, counts and shapes only** (`C10`, `C11`, `C14`): three passes over the
   1,831 top-level session logs. Each script printed counters and shape keys and nothing else: no
   text, no id, no path. This re-drives the census claim, the ref-stability claim on real data
   (the delta commit against its parent, file by file), and my assumptions about which record
   carries an event.
5. **Probes on synthetic logs** (`P1`–`P6`): the render, `--search` as a table and as `--json`,
   the header line at three builds, control bytes, edge shapes, a drifted record shape.
6. **Mutation of a scratch copy** (`M1`–`M17`): sixteen single-line mutations of
   `instruments/cctranscript` and one of `ccclose`, each run against the copied test file, to find
   tests that stay green on a broken delta.
7. **Sweeps** for other surfaces and consumers (`C8`, `C12`, `C13`).
8. **Re-run list**, each line myself, one at a time under `nice -n 10` (`R1`–`R3`).

**Left out, and why.** Subagent logs in the live store (the tool's own discovery does not read
them). The archive mirror (same reader, same bytes; listing it could fault evicted files back
down). `/security-review` (discharged under lens 4). The user-record classifier and the two
commits the brief names as non-goals, except where their text at HEAD states this behaviour.

### Load-bearing assumptions, named first

Each is mine, not the brief's, and each was attacked.

| # | The work rests on | Result | Probe |
|---|---|---|---|
| A1 | Reading the new channel moves no ref already quoted (`N`, `N.M`, `N+K`). | **Confirmed.** | 1,831 of 1,831 live logs give the same role, ref and text length, turn by turn, at the delta commit (inline turns set aside) as at its parent (`C10`). |
| A2 | The predicate takes every attachment notification and nothing else. | **Confirmed today.** | Of 8,218 live `queued_command` records, 4,138 are accepted; 0 with that command mode are refused; 0 records open with the tag under another mode; 0 leave text once harness wrappers are stripped (`C10`). |
| A3 | One event reaches the model by one record, so reading both channels shows nothing twice. | **Confirmed.** | 245 task-id-and-status pairs occur in both channels of one session, but 0 share a block (byte-for-byte or after whitespace collapse) and 225 sit over a minute apart: separate ends of a resumed task, not one event twice (`C11`). |
| A4 | The two channels are all there is: nothing is delivered by a third record this tool does not read. | **Confirmed.** | Every event in either channel also has a `queue-operation` enqueue; of 5,990 enqueued and never delivered, 5,799 have a `remove` op (`C11`). The enqueue is bookkeeping, not delivery. |
| A5 | Everything downstream that prints a ref still prints the right one for a turn that now has none. | **Damaged.** | The render and `--json` do. `--search` prints the enclosing exchange's number on a harness row (TN1; `P1`). |
| A6 | `ccclose` and `cctranscript` still agree on every number. | **Confirmed.** | `ccclose` numbers user records and human mid-turn messages only (`instruments/ccclose` 846–862); the commit did not touch it (`P5`); the delta's test passes (`R2`), though one of its assertions pins less than it reads (TN5). |
| A7 | Refusing an unrecognised shape is the safe default here, as it is for a mid-turn message. | **Damaged.** | The harm the refusal guards against (text credited to the principal) cannot arise on this branch, and the cost is the defect the item set out to fix (TN6). |
| A8 | The figures a reader compares across runs still compare. | **Damaged.** | `N turns` and `N harness` now differ from any figure printed before 2026-11-03 for 647 of 1,831 live sessions (TN4; `P2`). |

### The four lenses

**1. Approach and assumptions.** The problem is the right one: the same harness event was shown
when the harness wrote it as a user record and invisible when it wrote it as an attachment, and
4,138 live records were the invisible kind. The altitude is right too. The fix sits in the one
reader both the render and the search share, classifies on fields the harness sets
(`commandMode`, `origin.kind`) and never on the text, and leaves `ccclose` alone because `ccclose`
never numbered these. Giving the turn no number is the same choice the module already made for a
mid-turn message, for the same stated reason, and it holds on real data (A1). The shape has one
weak joint: a mid-turn message was given a ref of its own (`N+K`) so that it could be cited
without moving anything, and this turn was given none, so every surface that prints a ref had to
be taught about a turn without one. The search surface was not (TN1). The second weak joint is
the borrowed "refuse what you do not recognise" rule (TN6). Against the acceptance test, the
module's own account of numbering in the header comment and the man page, the design does what
that account says; the account itself is incomplete in the places TN1, TN2 and TN4 name.

**2. Correctness and quality.** The four claims, re-driven:

| Claim | Result |
|---|---|
| An attachment notification "reads as harness too, but takes no exchange number", so no quoted ref shifts. | **Holds.** Role `harness`, `ref` undefined, replies keep counting (`P1`, `P2`); 0 of 1,831 live logs differ from the parent build once inline turns are set aside (`C10`). |
| "Census of ~980 such records in the live store (2026-11-03)": every one has that command mode, an absent or task-notification origin, a string prompt opening with the tag. | **The three shape statements hold, on more than four times the sample** (4,138 of 4,138). **The count does not reproduce** (TN3). |
| A peer's `<cross-session-message>` and any unrecognised command mode or origin are not included. | **Holds as coded** (`P6`), and the tests pin the two wide cases (`M3`, any origin, and `M12`, any mode, are killed). Whether refusing them is right is TN6 and TN7. |
| `--json` carries a null ref for such a turn; the replies after it keep numbering. | **Holds** (`P1`, `P2`, `P4`). The test that names it does not pin it (`M8` survives; TN5). |

Overclaims are recorded against the text that makes them in TN1, TN2, TN3 and TN8. Nothing is
stubbed and called done.

**3. Completeness and harvest.** Surfaces that state this behaviour, and what each says at HEAD:

| Surface | State |
|---|---|
| `instruments/cctranscript` header comment 52–62 | Updated by the delta; accurate. |
| `isNotificationQueuedCommand` comment 639–650 | Accurate on shape; the count is TN3. |
| `isHumanQueuedCommand` comment 609–612 | **Stale:** "carries no origin field at all" (TN2). |
| `ROLE.harness` comment 956–958 | **Stale:** "into a user-type record" (TN2). |
| `numberTurns` comment 885–888; `readTurns` 833–836 | Accurate. |
| Man page DESCRIPTION 92–100, 117–132; `--json` 384–388 | Updated; accurate. |
| Man page search section 262–284, 317–323 | **Not updated:** TN1. |
| Man page NOTES 749–752 | **Stale:** TN2. |
| Man page 145–149 (which counts are not comparable) | **Silent on this change:** TN4. |
| `instruments/README.md` 358–362 | Updated; accurate. |
| `CHANGELOG.md` 2619–2634 | Accurate in the bullets; the heading is TN8. |
| `instruments/cctranscript.search.design.md` 84–92, 225–231 | **Not updated** (the commit did not touch it; the harness paragraph was added six days later without the attachment form): TN1. |
| `instruments/cctranscript.test.js` comment 702–707 | **Stale:** TN2. |
| `ccclose`, `ccclose.design.md` 98–111, `man/ccclose.1` 228–242 | Accurate: none claims to number these. |

One home (V4): the predicate is defined once and exported; `ccclose` does not copy it. The
record's shape is stated in three comments and the man page, and they disagree (TN2). No program
in the repo reads `cctranscript --json` turns (`C12`), so the null ref breaks no consumer here.

Tests that stay green on a broken delta are in TN5, from the mutation run.

**4. Security and privacy.**

*Design altitude.* The delta collects and stores nothing new: the tool still reads the local
store read-only and writes no file. What changes is what is shown. Text that was hidden is now
rendered, searched by default and carried whole in `--json`: 1,935 of the 4,138 live records hold
an agent's `<result>` (up to 78 KB) and 3,903 hold an `<output-file>` path (`C10`). The man page
already says harness text is searched under `prompts+replies` (317–323) and that all output is
private transcript content (PRIVACY, 725–733), and the same class of text was already shown from
user records, so nothing is exposed that the page does not cover. One consequence of the display
is recorded as TN9: the one line the render shows for a real notification is made of harness ids,
and almost never reaches the status or the summary.

*Code altitude.* The class is a parser of semi-trusted local text that prints to a terminal and
emits JSON. Checked against OWASP ASVS 4.0 chapters V5 (validation, sanitisation and output
encoding), V7 (logging), V8 (data protection) and V12 (files), and CWE-150 (escape and control
sequences) and CWE-1333 (regular-expression cost):

- *Spoofing the classification* (V5.1): not possible from content. The branch keys on
  `commandMode` and `origin.kind`, which the harness writes; a subagent's result text or a web
  page quoted inside it cannot move a record into or out of the branch. Text under any other mode
  that opens with the tag: 0 live (`C10`).
- *Passing as the principal* (the brief's worst failure): the branch can only produce role
  `harness`. `M14` (push it as `you-mid`) is killed by seven tests.
- *Faking transcript structure in the human view* (V5.3): the body is flattened to one clipped
  line, so embedded newlines cannot draw a false turn header. Control bytes are another matter:
  TN10. They pass through raw, for this role as for every other. Not introduced here; 0 of 4,138
  live records hold one.
- *Regular-expression cost*: the delta applies no new pattern to the text. `harnessLine` uses
  `\s+`, linear. The largest live record is 78 KB.
- *Paths*: the `<output-file>` path is printed, never opened.
- *JSON*: `JSON.parse` per line inside `try`, as before; `--json` output goes through
  `JSON.stringify`.

*`/security-review`:* **NOT RUN, discharged by grounds.** It reads the session's pending diff.
This tree's only pending change is the removal of the held sibling, so the scanner would have
been aimed at the one file this act must not see, and never at the delta. Several passes also
share this machine. The code-altitude read above was done by hand instead.

### Standing checklist

- **V1, no claim stronger than its evidence.** Run. TN3 (a census count), TN8 (a heading), TN1
  and TN2 (statements the delta left standing that its own change made untrue).
- **V2, re-run every recorded proof.** Run. The census (`C10`, `C11`, `C14`), the three re-run
  lines (`R1`–`R3`), and the changelog's "`ccclose` needed no code change" (`P5`: the commit
  touches no line of it).
- **V3, a changed rule swept to every mirror.** Run; the table under lens 3. Three surfaces
  missed (TN1, TN2, TN4). No child template or skill states this behaviour (`C8`).
- **V4, one fact, one home.** Run. One predicate, one export. The shape fact has four homes that
  disagree (TN2).
- **V5, no internal contradiction.** Run. TN2 is one. Cross-references checked for the rule they
  reach: the header comment's "See isNotificationQueuedCommand" reaches the predicate and its
  census; the predicate comment's "see isHumanQueuedCommand for why guessing is the mistake"
  reaches that argument, which is about crediting text to the principal and does not carry over
  (TN6); the man page's "see NOTES for how the three are told apart" (96–97) reaches a paragraph
  that describes this record wrongly (TN2).
- **V6, security and privacy.** Run; lens 4.
- **V7, spawn provenance.** Stated in the brief and repeated above, with the spawn prompt
  attached.

### Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `3de818b` | Yes: `coldsweep --commit`, twice (`C3`, `C7`); message body never printed. | TN1–TN10 |
| Later commits on the paths (`63303d24`, `457f374d`, `f5104125`, `c11c5371`, `e8c7d631`) | Not read as commits; their text read at HEAD only. | TN1 (the design note's paragraph is `457f374d`'s) |

### Findings

Every finding is the principal's to decide (rule 3); nothing here is applied. Each carries its
evidence, the criterion that decides it, and counsel kept beneath it and labelled. *Class* is my
reading of `REVIEW.md` § *When a finding is fixed before use*, offered for the decision, not made.

#### TN1 — MODERATE — A search row for an attachment notification prints another turn's number

`--search` reports a hit in one of these turns as `ref: t.ref || t.encl` (`instruments/cctranscript`
1416), so the row carries the number of the exchange it sits inside, under role `harness`. The
table prints that number in the ref column with nothing to mark it as uncited (1494–1498).

- **Shown** (`P1`), on a synthetic log holding prompt 1, an inline notification, a user-record
  notification that opens exchange 2, and a second inline one. The search table prints:

  ```
     1     you      first ask about the zebra
     1     harness  …<summary>Synthetic zebra job inl1 finished</summary> </tas…
     2     harness  …<summary>Synthetic zebra job usr2 finished</summary> </tas…
     2     harness  …<summary>Synthetic zebra job inl2 finished</summary> </tas…
  ```

  Rows three and four are two different turns with the same ref and role; only the first of them
  is citable. Row two gives harness text the number of the principal's prompt.
- **What the tool says of itself.** Man page 262–284: "Every row carries the citable reference
  for its turn … a ref printed by a search means the identical turn when you reopen the session",
  and the one exception it names is a tool call or result. The search design note 84–92: a harness
  turn "still takes an exchange number" and "a hit tells it apart by role alone" (written
  2026-11-09, six days after this delta, `C15`). Neither is true of this turn.
- `--json` does carry `cited: false` (the delta's test pins it; `M9` is killed). The word `cited`
  appears nowhere in the man page or the README, so the one field that tells the two rows apart
  is undocumented, and the table has no equivalent.
- **Scale:** 4,138 such turns in 647 of 1,831 live sessions (`C10`).
- **Criterion:** the acceptance test, the module's own account of numbering. The brief names "a
  ref that shifts" as the worst failure; no ref shifts, but a second turn is now printed under an
  existing one.
- **Class:** issue (shown by command). It misleads without a sign: the row looks like every other.

*Counsel.* Cheapest: mark an uncited row in the table (brackets round the number, or a blank ref
with the exchange shown apart), say so in the man page beside the tool-call sentence, document
`cited`, and correct the design note's paragraph. Fuller: give the turn a ref form of its own that
moves nothing, as `N+K` did for a mid-turn message; then every surface that prints a ref has one
to print, and the 2,603 live turns of this kind that a reply follows directly can be cited as
what that reply answers.

#### TN2 — minor — Four older statements describe this record wrongly, and the delta left them

The delta's own comment says the origin is "either absent or `{kind:"task-notification"}`". Three
statements it did not touch say the record "carries no origin field at all":
`instruments/cctranscript` 609–612, the man page NOTES 749–752, and the test comment at
`instruments/cctranscript.test.js` 706–707. A fourth, the `ROLE.harness` comment at 956–958, says
harness text is what "the harness wrote into a user-type record".

- **Shown** (`C10`, `C14`): 1,826 of 4,138 live records carry the origin. The first did on
  2026-10-01, and every record after 2026-10-18 does.
- The man page's DESCRIPTION (96–97) sends the reader to NOTES "for how the three are told
  apart"; the rule that cross-reference reaches is the stale one (V5).
- **Criterion:** V5, no internal contradiction; V3, a changed rule swept to its mirrors.
- **Class:** issue (shown), documentation only.

*Counsel.* One sentence in each of the four places. Better, state the shape once (the predicate's
comment) and point the other three at it (V4).

#### TN3 — minor — The census count does not reproduce

`instruments/cctranscript` 642: "Census of ~980 such records in the live store (2026-11-03)".

- **Shown** (`C11`, `C14`): the store today holds 3,265 accepted records timestamped before
  2026-11-04, in 448 files, and every one of those files was created before that date. So the
  live store held at least three times the stated count on the day named. 819 fall in the thirty
  days to 2026-11-03, which is near the figure, so the census may have read a narrower window or
  one repo; the comment says neither.
- The three statements the census is cited for hold on all 4,138: the command mode, the origin
  (absent or its own kind), a string prompt opening with the tag (`C10`).
- **Criterion:** V1 and V2. The conclusion is sound and better supported than the comment claims;
  the number that stands as its evidence is not what a re-run finds.
- **Class:** issue (shown), documentation only.

*Counsel.* Restate the comment from a count that says what it covered: the store, the day, the
number, and the shape's two dated forms (TN2).

#### TN4 — minor — Two header figures changed for a third of sessions, and nothing says so

The header's `N turns` and `N harness` count these turns (`instruments/cctranscript` 1629, 1640).
For any session holding one, both figures now differ from what the tool printed before
2026-11-03.

- **Shown** (`P2`): one fixture, three builds: `6 turns … 1 harness` at the delta's parent,
  `8 turns … 3 harness` at the delta and at HEAD.
- **Scale** (`C10`): 647 of 1,831 live sessions; 4,138 turns in all.
- The man page already carries this kind of warning for the earlier change (145–149: "Counts of
  **you** taken before 2026-10-16 … are not comparable with a fresh run of the same session"). The
  README says the line "is designed to be read by comparing two sessions side by side" (363–364).
  The changelog says the turn is "counted in the header's harness chip", which states the new
  count and not that old figures no longer compare.
- A second effect: `N harness` used to equal the number of exchanges the harness opened. It no
  longer does, and no figure now gives that number.
- **Criterion:** V3; the module's own precedent at 145–149.
- **Class:** issue (shown), documentation only.

*Counsel.* One sentence beside the 2026-10-16 one, with this date.

#### TN5 — minor — Three statements the delta makes are not pinned by the tests that name them

From the mutation run (`M1`–`M17`). Ten of sixteen mutants of `instruments/cctranscript` are
killed, including every one that would shift a ref, credit the text to the principal, unread the
channel or widen the predicate to any origin or any mode. Three survivors matter:

- **`M8`: `--json` gives an inline turn its exchange's number instead of `null`.** The test is
  titled "… null ref in --json" and expects `['harness', null]`
  (`instruments/cctranscript.test.js` 1139). It passes on the mutant, which prints
  `["harness","1"]`. Cause, shown by command on this machine's Node (v24.18.0): legacy
  `assert.deepEqual(['1'], [null])` passes; a `null` element of an expected array matches a
  string, a number, a boolean or an object, while `deepStrictEqual` throws (`M8` in the log). Both
  test files import `node:assert`, not the strict form. The delta's second such assertion,
  `instruments/ccclose.test.js` 347 (`[null, null]`), therefore pins only that there are two
  harness turns. CI pins Node 20 (`.github/workflows/ci.yml` 85); on Node 20 this was **NOT RUN**
  (none on this machine), so the assertion may bite there. Shown: it does not on the Node the
  local floor and this brief's re-run lines use.
- **`M2`: the render prints an exchange rule above an inline turn.** The mutant prints a rule
  reading `◦ undefined ──`. The test checks that the line above does not match `/◦ \d+ ──$/` and
  that the output holds no `◦ 2 ──` (1147–1148). A rule for a turn with no number never holds a
  digit, so "it has no rule" (man page 129) is unpinned.
- **`M13`: an inline turn's body is printed whole instead of clipped to a line.** No assertion
  looks at the body of an inline turn in the human view. The largest live record is 78 KB.

Lesser, recorded for completeness: `M4` (a `null` origin), `M7` (a blank prompt) and `M15` (a peer
origin under the notification mode) survive; none of the three shapes occurs in the live store.
And the test titled "--list: a peer message and an attachment notification do not become the
first prompt" (1130–1134) holds no peer message, and passes at the delta's parent too (`P4`): it
guards against a future regression and pins nothing this delta added.

- **Criterion:** lens 3, tests that stay green on a broken delta; V1 for the test's title.
- **Class:** issue (three mutants shown surviving). The first is the silent kind, a check that
  reads green while not checking, on this Node at least.
- **Reach beyond the delta, for the principal's awareness, not raised as findings here:** the same
  `null`-in-an-array shape is in older assertions (`cctranscript.test.js` 186, 374;
  `ccclose.test.js` 2142–2149), and `cctranscript.test.js` has 55 `assert.deepEqual` calls and no
  strict one.

*Counsel.* Import `node:assert/strict` in both files (or use `deepStrictEqual` where an expected
value holds `null`); expect an exact line above the Harness label for `M2`; assert the body's
length or its `…` for `M13`; retitle the `--list` test or add the peer record its title names.
Whether Node 20 shares the comparison behaviour is one command in CI.

#### TN6 — minor — A record one step from today's shape is dropped without a count

The predicate refuses a notification whose origin kind it does not know, and the comment gives the
reason by pointing at `isHumanQueuedCommand`: "guessing is the mistake this family of items exists
to undo" (649–650).

- That argument is about crediting text to the principal. On this branch the only role that can be
  assigned is `harness`, so a wrong guess costs a grey line. The refusal's own cost is the defect
  the item set out to fix: the event goes back to being invisible.
- **The shape has already moved once, inside the census window** (`C10`, `C14`): no origin until
  2026-10-01, both forms until 2026-10-18, the origin on every record since; and 14 distinct key
  sets on the record over five months. A predicate written in September with "origin absent" would
  have gone blind in October with no test failing.
- **Shown on a constructed case** (`P6`): a notification with origin kind `task-notification-v2`,
  and one with mode `task-notice`, produce no turn, a header reading `0 harness`, nothing on
  stderr and no field in `--json`. A reader cannot tell "no notifications" from "notifications
  this build does not recognise".
- The tool's rule elsewhere is the opposite: an unsearched layer "is reported as a count on every
  run, never as silence" (man page 334–337).
- **Live today:** 0 records of the notification mode are refused (`C10`). So this has not
  happened; it is what happens at the next change.
- **Criterion:** lens 1 (assumption A7); the tool's own no-silence rule.
- **Class:** risk, of the silent kind; the constructed case is the demonstration that rule asks
  for.

*Counsel.* Two separable steps. Count the `queued_command` records neither predicate claims and
print the count when it is not zero (a header chip, a `--json` field), so drift shows on the first
run after it. And consider keying this predicate on the command mode alone: the origin check
protects nothing on a branch that can only say `harness`.

#### TN7 — note — A peer agent's message still shows under no role

The delta leaves a peer's `<cross-session-message>` out on purpose: "a message from another agent,
not a harness event" (646–648), and the changelog lists it as excluded.

- **Scale** (`C14`): 1,140 such attachment records in 304 of 1,831 live sessions. They are input
  the model acts on, and the transcript shows them nowhere.
- The stated reason sits oddly with the user-record side, where `HARNESS_TAGS` (545–546) lists
  `cross-session-message` as harness text. No user record carries one in the store today (0,
  `C14`), so the two readings do not collide on live data.
- Not raised higher: the exclusion is stated in the code, the man page and the changelog, and the
  item was about task notifications. It is here because the principal may want the question put:
  should a transcript show what another agent told this one?

#### TN8 — note — "The same way" is stronger than what follows it

`CHANGELOG.md` 2619: "`cctranscript` reads a task notification the same way whichever record
carries it". The test section comment (`cctranscript.test.js` 1074–1075): "One event, one
reading". The role is the same. The number, the rule, the ref and the search row's citability
differ, and the changelog's own first sub-bullet says so. A heading-level overclaim, corrected two
lines below it. This brief's title repeats it.

#### TN9 — note — The one line shown for a real notification is ids, not the event

The render clips harness text to one line (`harnessLine`, 1066–1069; the device predates this
delta). A real notification opens with its task id, then usually a tool-use id and an output-file
path, and only then its status and summary.

- **Measured** (`C14`), at the widest clip (94 characters), over 4,149 live attachment
  notifications: the line reaches `<status>` in 0, the start of the summary in 234 (6%), a whole
  summary in 0. For user-record notifications the figures are 1 and 296 of 5,295.
- So the turn this delta makes visible reads, in the human view, as ids. Which task ended, and
  how, is in `--json` only. The delta's fixture puts the status and summary straight after the
  task id, inside the clip; no live record has its status there, so the tests do not show this.
- Not raised higher: the page says "one clipped line (the full text is in `--json`)", and that is
  what happens.

*Counsel.* For a `<task-notification>`, print the status and the summary instead of the opening
of the raw text.

#### TN10 — note — Control bytes in a turn's text reach the terminal as they are

Lens 4. An ESC or BEL byte inside a notification is printed raw under `--no-color` (`P3`); the
same is true of a `claude` turn, so this is the render as a whole and not this delta. The clip to
one line bounds how much of a notification can reach the screen. 0 of 4,138 live records hold such
a byte (`C10`). Recorded so the class is counted (CWE-150); the fix, if wanted, belongs in
`renderBody` for every role. No severity above note, and no recurrence step asked of this delta.

#### TN11 — note — Three points on the brief

- The brief lists `CHANGELOG.md` among the delta paths, but its `coldsweep --commit` line names
  five `--path`s and leaves that one out, so a reviewer following the command as written does not
  read the changelog hunk (I read it with a second call, `C7`).
- It names the tier as Fable 5.1; the reviewer the drain started is Fable 5.2, which the rule's
  wording ("currently Fable") allows.
- Its *Deferred reading* section bars two files by name that are not in the tree at HEAD (the
  single-file done list and session index; `C17`). Both were retired after the brief was written.
  No harm came of it here: `coldsweep` bars the done list's successor by default, and
  `docs/sessions/` is barred by name. A brief that sits three weeks can go stale in what it bars.

### Checked and not raised

Each with its grounds; the log's `N1`–`N10` hold the commands.

- **The same event shown twice**, once from each channel: 0 shared blocks among 245 shared
  task-id-and-status pairs (`C11`).
- **A third delivery channel.** `queue-operation` enqueues are bookkeeping; every delivered event
  is in one of the two channels read (`C11`).
- **Default search now reaching notification text**, agents' results included: the man page says
  harness text is searched under `prompts+replies` (317–323) and the PRIVACY section covers all
  output.
- **`ccclose` numbering.** Untouched by the commit (`P5`); a mutant that lets a notification use
  up a mid-turn `K` passes the delta's own test but is killed by an older one (`M17`).
- **The test fixture's origin shape** (`kind` and `producer: "session-task"`) matches 1,836 of
  1,837 live origins (`C14`).
- **A notification before any prompt:** renders, numbers under exchange 0 for search, 0 live
  (`P4`, `C10`).
- **A consumer broken by a null ref:** none in the repo reads `--json` turns (`C12`).
- **Replies that answer an inline notification number under the enclosing exchange** (2,603 of
  4,138 are followed directly by a reply): the module's account says so in terms, and it is the
  choice already made for a mid-turn message. Counsel on it sits under TN1.
- **The brief's non-goals** do not fence the risk; both were read at HEAD where their text states
  this behaviour.

### Re-run ledger

| Line | Result |
|---|---|
| `git merge-base --is-ancestor 3de818b HEAD; echo $?` | `0` |
| `node --test instruments/cctranscript.test.js` | exit 0; 126 tests, 126 pass; 34 s; Node v24.18.0 |
| `node --test instruments/ccclose.test.js` | exit 0; 166 tests, 166 pass; 638 s |
| `nice -n 10 python3 -m unittest discover -s tools` | exit 0; `Ran 3737 tests in 2270.710s`, `OK`; Python 3.14.6 |
| "Census of ~980 such records" (the delta's comment) | shape statements reproduce on 4,138; the count does not (TN3) |
| "`ccclose` needed no code change" (changelog) | reproduces: the commit touches no line of it (`P5`) |
| `/security-review` | NOT RUN; discharged under lens 4 |
| Node 20 behaviour of the `M8` assertion | NOT RUN; no Node 20 on this machine (`C16`) |

All three suites were run from the worktree root under `nice -n 10`, one at a time, with `uptime`
read first (load averages between 15 and 46 through the pass). The tree after them shows the one
sibling deletion and nothing else.

### Overall

**PASS-WITH-FINDINGS — 0 MAJOR, 1 MODERATE (TN1), 5 minor (TN2–TN6), 5 note (TN7–TN11).**

The delta does what its claims say on the two points that matter most, and both were checked
against the whole live store, not a sample. What it leaves is at the edges: one surface that
prints a ref was not taught about a turn without one, four older sentences and one count are now
wrong or unsupported, three of its tests do not pin what their titles say, and its refusal rule
makes the next change in the harness's record shape a silent one.

### Follow-up checklist

Nothing below is applied; each waits on the principal's decision (rule 3).

- [ ] TN1: mark an uncited search row; man page and design note; document `cited`. Or give the
      turn its own ref form.
- [ ] TN2: correct the four statements of the record's shape; one home.
- [ ] TN3: restate the census comment from a count that names what it covered.
- [ ] TN4: one sentence on counts before 2026-11-03, beside the 2026-10-16 one.
- [ ] TN5: strict assertions in both test files; pin the absent rule and the clipped body; fix the
      `--list` test's title or fixture; run the `M8` case on Node 20.
- [ ] TN6: count and report unclaimed `queued_command` records; decide whether the origin check
      stays.
- [ ] TN7: put the question of showing a peer's message to the principal.
- [ ] TN8: reword the changelog heading and the test comment, if wanted.
- [ ] TN9: decide whether a notification's line should show its status and summary.
- [ ] TN10: decide whether the render should neutralise control bytes, for every role.
- [ ] TN11: add `--path CHANGELOG.md` to the brief template's command where a delta lists it;
      re-check a waiting brief's barred list against the tree when the pass is taken.
- [ ] Act 2: reconcile against the sibling, the barred records and the commit body.

#### Attached: the spawn prompt, verbatim

Quoted whole, as rule 4 asks. Each absolute path is replaced by a named placeholder (`<WORKTREE>`,
`<REVIEW_LOG>`), and the lines are re-wrapped to this file's width; nothing else is changed.

> You are the cold reviewer for one review pass: board item `atelier:160/991` in the PUBLIC repo
> `atelier`.
>
> **Who you are and where.** Your worktree is `<WORKTREE>` (call it `<WORKTREE>` in anything you
> write). Use absolute paths and `git -C "<path>"` everywhere; never `cd`. Paths may hold spaces:
> double-quote every path in a shell command. Your brief is
> `"<WORKTREE>/docs/reviews/2026-11-09-0207-notification-records-one-way-cold.md"`. Read the brief
> in full first and follow it, with `docs/method/REVIEW.md` for the verdict shape.
>
> **Start-up reading.** Skip the repo's session-log step, whatever CLAUDE.md's read order says: the
> session log (`docs/sessions/`, `docs/SESSIONS.md`) is on the barred list (REVIEW.md rule 2), as
> the brief also says. Honour every other bar in the brief's *Deferred reading* section.
>
> **Provenance (put this in your verdict's provenance).** Review tier: Fable, checked at selection.
> You were spawned by the per-pass orchestrator, headless session 6c006055 (Opus 5.5, off-tier),
> which holds the context partition, forms no finding and writes no severity. That orchestrator was
> started by drain session 3df9970b, which wrote no brief and built no subject under review. You
> were not started or instructed by any barred session (the brief bars d4a0fcf3, 74f2b8cd, and
> author session 4c65083c with everything it started); the barred set used is exactly the brief's.
> You run under the principal's weekly drain approval for Fable work: approved by the principal for
> this drain (the words are in the drain's private record). Quote this spawn prompt, and later the
> release message and any resume message, verbatim in the provenance (or as an attached block),
> with each absolute path replaced by a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`,
> `<HELD_COPY>`), and say in the verdict that you did so (REVIEW.md rule 4), so a reader can check
> the orchestrator formed no finding.
>
> **The model you run as.** State in the verdict's provenance the model you find yourself running
> as. If it is not Fable, stop at once, review nothing, and reply saying so.
>
> **The partition.** The brief's `.deferred.md` sibling was removed from the tree on purpose. Never
> look for it in git history (`git show`, `git log -p`, blobs), other checkouts, scratchpads or
> temp directories. You will be sent a path to it only after act 1 is committed.
>
> **The review log.** Keep a running log at `"<REVIEW_LOG>"` (outside the repo; `<REVIEW_LOG>`):
> each check and its result, with the exact command or file and line; each candidate finding with
> its evidence and the criterion that decides it; each point checked and not raised. Enough for a
> third party to re-run the method and reach the same verdict. No secrets or live captures in it.
> Keep the wording to checks and evidence. It is a fresh file; create it. If you are ever revived,
> read your own log first.
>
> **Private while running.** Until act 2 is saved, no other session reads, edits or comments on the
> log or steers the review. At the fold the orchestrator appends it verbatim to the review and
> deletes the file.
>
> **What you may write.** The review log, and otherwise only the brief file: act 1 below a `---`
> divider, an updated Status line, the file's own column width (≤100), absolute dates from
> `date -u`. Scratch probes (mutated scratch copies, synthetic fixtures) go in your own scratchpad
> and are deleted when you finish.
>
> **Live systems.** Read-only reads as the review needs them. A verb of unsure effect counts as a
> write. No live write of any kind: a check that needs one is NOT RUN, with the reason. Allowlist
> fields before printing anything from a live read (provider reads can carry credentials), and
> leave no captures in scratch.
>
> **Load.** Several passes run at once on this machine (load is high). Run any test suite under
> `nice -n 10`, one suite at a time, single process, no parallel runners; prefer the targeted tests
> a finding needs over the whole suite. Use long timeouts.
>
> **What you must not do.** Commit or push (the orchestrator commits); open GUI apps; print a
> secret; write to a live system.
>
> **Public repo.** Refer to orchestrators by session id only; never write a private repo's name or
> path, an estate fact, a session name, or a home path; child repos by count only.
>
> **How to finish.** Act 1: append the verdict per the brief's Phase 1, update the Status line,
> save, then reply with the overall verdict line, the tally, the brief path and the words "ACT 1
> SAVED", and stop. Then wait: the orchestrator commits act 1 and sends you a release message with
> the held sibling's path. Act 2 (only after that message): per the brief's Phase 2, append
> `### Reconcile` beneath your verdict, never revising act-1 text. Do NOT fold the sibling in or
> delete it yourself: the orchestrator does the fold. End act 2 with the restated overall line and
> "ACT 2 SAVED".

### Reconcile — act 2 (2026-11-29 UTC)

Written after act 1 was committed. Nothing above this heading is revised; where act 2 would now
weigh something differently, it says so here and the act-1 text stands.

**Overall, restated: PASS-WITH-FINDINGS — 0 MAJOR, 1 MODERATE (TN1), 5 minor (TN2–TN6), 6 note
(TN7–TN12).** TN1–TN11 stand as written. TN12 is the one finding formed at reconcile.

#### Provenance for this act

- **Released by** the same orchestrator, session `6c006055`. I checked the release before opening
  anything barred (`C20`): `b6bbf5ef` is a commit on `main`, it changes this file and no other,
  and the file it holds is byte-identical to the act 1 I saved. Same reviewer session, same model
  (Fable 5.2).
- **The release message, verbatim**, with the one absolute path replaced by `<HELD_COPY>` and the
  lines re-wrapped to this file's width:

  > Release for act 2 of atelier:160/991: act 1 is committed unrevised and landed on main as
  > b6bbf5ef. Act 2 may now read one more file, the held sibling, at "<HELD_COPY>" (<HELD_COPY>),
  > together with the records the brief bars until phase 2. Put this release message verbatim in
  > your provenance, with each absolute path replaced by its named placeholder. Per the brief's
  > Phase 2, append `### Reconcile` beneath your verdict in the brief, never revising act-1 text.
  > Do not fold the sibling in or delete it: the orchestrator does the fold. Commit nothing.
  > Delete your scratch probes when done. End with the restated overall line and "ACT 2 SAVED".

  It reached me through the harness as a coordinator message. It holds process only: no question
  about the delta, no pointer to a risk, no request to revise a finding. No resume message was
  sent; the pass ran in one session.
- **Read in this act** (`C20`–`C22` in the log): the sibling, whole; the commit body of `3de818b`;
  the `160/991` pointer and the `210/260` intent record, whole; the 2026-10-17 verdict on harness
  classification, by passage (its findings HC4, HC5, HC8–HC12 and its reconcile answers 5 and 7);
  single lines of two other verdicts and two session logs that name this item; two lines of the
  `160/880` item; the headings of the 2026-08-15 search verdict. I did not read any of them whole
  beyond the first four.
- **This act edits** the Status line at the head of the file, which is the file's state and not
  verdict text, and appends this section. The fold and the sibling's deletion are the
  orchestrator's.

#### The sibling's five questions

All five were reached in act 1 without the sibling. None opens a finding act 1 lacks; two led me
to check further (questions 2 and 3).

| # | The question, in short | Where act 1 answered it | What act 2 adds |
|---|---|---|---|
| 1 | Branch order: the notification test runs before `isHumanQueuedCommand`; can a typed message carry the notification mode? | A2, `C10`: the two predicates split on `commandMode`, so order cannot matter. All 4,138 records of that mode open with the tag and leave no other text; `M12` (ignore the mode) is killed by the legacy mid-turn test. | Nothing. Subagent logs agree: 5,099 of 5,099 (`C22`). |
| 2 | Is the census re-runnable, and did it cover subagent logs, older formats and resumed sessions? | TN3: the shape statements re-run, the count does not. Both origin forms (before and after 2026-10) were covered. Act 1 left subagent logs out and said so. | **Run now** (`C22`): 4,389 subagent logs, 5,099 notifications, every shape statement holds. Two record shapes turned up that no predicate claims: TN12. The author's records give the census no scope (below). The archive mirror stays unread: older than 2026-07 is unchecked. |
| 3 | What does `extractText` return for a non-string prompt, and can a real notification vanish? | `P4`: an array of text blocks is read; a blank prompt gives no turn; `M7` survives. 0 blank and 0 non-string live. | **Probed now** (`P7`): a bare object, or an array whose blocks are not `type: "text"`, yields no turn and no count. A third route to the silence TN6 names. Still 0 live, top-level and subagent. |
| 4 | Does `ccclose` read this channel, or does it now disagree with `cctranscript` about what exists? | A6, `P5`, `M17`: `ccclose` reads the channel for an agent's end status only and numbers nothing for it; every number the two print still agrees. | Nothing. The two do differ on what is a turn (one has a harness turn, the other lists prompts only), which is by design and stated. |
| 5 | Does any header count or total change for a session holding these records? | TN4: `N turns` and `N harness` do; `N you` and `N mid-turn` do not (`P2`). | The earlier pass graded the same class a note; see TN4 below. |

**The sibling's re-run results** agree with mine: all three lines exit 0 for both of us. Its tools
suite ran 2,643 tests and mine 3,737, which is the tree's growth in three weeks; my durations are
about double under heavier load.

#### The author's account, screened

The commit body, the intent record and one paragraph of the author's session log say the same
thing as the code comments and the changelog, with no claim the delta does not also make in its
own files.

- "One event read two ways. It now reads one way" (commit body); "reads the notification the same
  way whichever record carries it" (intent record). The source of the heading TN8 names. The next
  paragraph of each states the difference in numbering.
- "census of ~980 real records" (commit body); "Census of about 980 real records" (intent record).
  Neither says which store, which days or whether subagent logs were in it, so the author's
  records do not settle TN3. Neither mentions the origin field at all; only the code comment does.
- The intent record framed the work as a decision: "decide whether those records should show as
  harness too". The author session decided it and built it the same day. No record I read shows
  the question put to the principal, which matches the brief's own statement. The three parts of
  that decision this verdict leaves for him are the missing ref (TN1's counsel), the refusal rule
  (TN6) and the peer's message (TN7).
- The pointer and the intent record predate the review bar of 2026-11-24, so the absence of its
  three labelled answers in the intent record is not a defect of this delta.
- Nothing in the commit body is personal data or a private name.

#### Against the earlier verdict on this tool

The sibling names two prior records. One, the 2026-10-17 pass on harness classification, bears on
four of my findings (`C21`). The other mentions this item in one line and adds nothing.

- **It foresaw this delta's design question.** Its reconcile, answering its own sibling: "a turn
  given to the attachment shape must not bump `N` — the mid-turn `N+K` precedent is the only shape
  that keeps every quoted ref." The delta honoured the first half and not the second: it kept
  every ref by giving this turn none. TN1 is what the missing ref costs, and its fuller counsel is
  that earlier sentence, reached here independently.
- **HC9 there is TN10 here**, the same pre-existing note in nearly the same words. It was recorded
  as a note when that pass's findings were applied, and nothing was built.
- **HC12 there is the precedent for TN4.** It was a note, applied by adding the man page sentence
  at 145–149.
- **HC4 there produced the paragraph TN1 quotes.** It asked for a `harness` bullet in the search
  design note. The bullet was written on 2026-11-09 and describes a harness turn as always
  numbered, six days after this delta had made that untrue. So one sentence in TN1 is the residue
  of an earlier fix applied without re-reading the code at HEAD.

#### Per finding

- **TN1 (MODERATE) stands.** No sibling question points at the search surface, and neither the
  search verdict of 2026-08-15 nor the 2026-10-17 one has a finding on harness rows or on `cited`.
  The author's account says only that the turn is "found by `--search` as harness". Unreached by
  the brief-writer and the author alike.
- **TN2 (minor) stands.** The author's records never mention the origin field, so nothing there
  explains why the three older sentences were left.
- **TN3 (minor) stands, unresolved as to cause.** See question 2 and the author's account. With
  subagent logs counted the gap is wider: 5,099 more records of the same shape.
- **TN4 (minor) stands as written, with a caution on its weight.** The earlier pass graded the
  same class a note. A grep of the repo's own records finds one header line quoted from the tool,
  in a session log of 2026-07-25 (`C21`), so the figures are rarely quoted here. Had I held both
  facts in act 1 I would have set this at note. The remedy is the same one sentence either way.
- **TN5 (minor) stands.** No earlier record names the loose-comparison behaviour (`C21`); the
  class is new to the board. The sibling's question 3 touches the blank-prompt survivor (`M7`)
  only.
- **TN6 (minor) stands, with more behind it.** `P7` adds a third silent route. `C22` shows the
  condition its counsel guards against already exists in the store, though not for notifications:
  TN12.
- **TN7 (note) stands.** The intent record gives the same reason as the code ("another agent's
  words, not a harness event"). `C22` adds 362 messages to subagents to the 1,140 peer messages
  counted in act 1.
- **TN8 (note) stands.** The heading comes from the author's own summary sentence.
- **TN9 (note) stands.** Not raised by any earlier pass. The device is the earlier delta's.
- **TN10 (note) stands, and is a repeat.** It is HC9 of 2026-10-17, already seen and left as a
  note. Whoever weighs it should weigh it once, with that earlier word in front of them.
- **TN11 (note) stands.** The sibling confirms the brief-writer ran the three lines; it does not
  bear on the three points.

#### TN12 — note, formed at reconcile — Two record shapes in subagent logs are claimed by nothing

Formed in answering the sibling's question 2, from a count act 1 did not make (`C22`).

- 362 `queued_command` records in subagent logs have **no `commandMode` at all**: 344 with origin
  kind `coordinator`, 18 with origin kind `peer`. `isHumanQueuedCommand` requires the `prompt`
  mode and `isNotificationQueuedCommand` the notification mode, so neither takes them. Neither
  shape appears in the six the top-level logs hold, in the census comments, or in the man page's
  NOTES; `coordinator` is an origin kind the tool's text never names.
- Rendered by path, such a log shows these records under no role and counts them nowhere. They
  are not notifications and not the principal's typing, so nothing is misread; the delta's
  predicate is right to leave them. This is outside what the delta changed.
- Why it is recorded here: it is the live instance of what TN6 argues from a constructed case.
  Records this build does not recognise already exist, and the tool is silent about them. It also
  bounds every census this tool's comments cite, mine in act 1 included: all were taken over
  top-level logs and none says so.
- **Criterion:** lens 3 (harvest), and V1 for the unstated scope of the cited censuses.
- **Class:** risk; nothing is shown wrong, something is not shown.

*Counsel.* TN6's first step (count what no predicate claims, print it when not zero) covers this
without a line of shape-specific code. When a census is cited in a comment, say which logs it
read.

#### Follow-up, added by this act

- [x] Act 2: reconciled against the sibling, the barred records and the commit body.
- [ ] TN12: covered by TN6's count if that is built; otherwise decide whether a subagent's
      coordinator and peer messages should show.
- [ ] For whoever puts these to the principal: TN10 has an earlier word (HC9, 2026-10-17, left as a
      note), and TN4's class has one too (HC12, applied); name both in the ask.

## Deferred sibling, folded below the verdict (orchestrator, 2026-11-29)

The text below is the brief's held-back sibling,
`2026-11-09-0207-notification-records-one-way-cold.deferred.md`, copied verbatim. It was removed
from the review worktree before the reviewer started, held outside the tree until act 1 was
committed (`b6bbf5ef`), then released to the reviewer for act 2. The orchestrator, session
`6c006055`, forms no finding and has not edited it; the sibling file itself is deleted in the fold
commit, so the brief's mentions of it by name now point here.

# Sibling to the notification-records-one-way cold pass — held under rule 1's split

Sibling of `docs/reviews/2026-11-09-0207-notification-records-one-way-cold.md`, held under
`docs/method/REVIEW.md` rule 1's split. **Open only after the phase-1 findings in the brief are
committed.** Written 2026-11-09 UTC by the brief-writer, session `d4a0fcf3` (Opus 5.5), named in the
brief's provenance; it forms no finding and assigns no severity. Fold this file in below the
reconcile and delete it at phase 2.

## Re-run results held back from the brief

Run once by the brief-writer, 2026-11-09 UTC, from the worktree root at `b1f9499`, machine load
averages 10 to 22 throughout:

- `node --test instruments/cctranscript.test.js`: exit 0 (ℹ duration_ms 18487.354076).
- `node --test instruments/ccclose.test.js`: exit 0 (ℹ duration_ms 214628.846232).
- Full suite, `nice -n 10 python3 -m unittest discover -s tools`, Python 3.14.6: 2,643 tests, OK,
  exit 0, 1,167 s. An earlier run on the system Python 3.9.6: 2,307 tests, 4 import errors
  (`test_floor`, `test_floorfleet`, `test_personal_data`, `test_precommit`: a module-level `str |
  None` annotation) and 1 timeout under load (`test_spellscan.BoundedMemory`, which passed alone on
  3.14).

## Prior records on nearby surfaces (named by filename, not opened unless the brief says so, not exhaustive)

- `docs/reviews/2026-10-17-1010-harness-classification-cold.md`
- `docs/reviews/2026-10-17-1010-ccclose-close-checker-cold.md`

## Seeded questions (the brief-writer's suspicions, a floor not a fence)

1. Order of the branches: the notification test runs before `isHumanQueuedCommand`, which returns
   true on an absent origin. Is there a shape a human typed that also has `commandMode` set? The
   census is the only evidence.
2. Is the census re-runnable, and did it look at the subagent logs, the older formats and resumed
   sessions?
3. `extractText(o.attachment.prompt)` on a non-string prompt returns what? A turn with empty text is
   dropped: can a real notification disappear silently?
4. `ccclose` numbers the same log "the same way": does `ccclose` read this attachment channel, or
   does it now disagree with `cctranscript` about what exists? `instruments/ccclose.test.js` gained
   a test here.
5. Header chips and counts: does "N prompts" or any total change for a session that has these
   records?

## Facts held back from the brief

None.

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

No form fix was needed at the fold; the text is unchanged.

# Review log: atelier 160/991, cold pass on `3de818b` (cctranscript attachment notification)

Reviewer: Fable 5.2 (`claude-fable-5-2`), spawned by orchestrator session 6c006055.
Worktree: `<WORKTREE>`. Started 2026-11-29 UTC (`date -u` at start: Sun Nov 29 20:14:13 UTC 2026).
HEAD at start: `d99493cb`. Tree: one deletion (the held `.deferred.md` sibling), nothing else.

Conventions: C = check, with command or file:line and result. F = candidate finding. N = point
checked and not raised.

## Reading record (what entered context, in order)

1. The spawn prompt.
2. Harness-loaded instruction files (user-level and repo `CLAUDE.md`); the user-level one holds
   private context this log does not carry. Not session-log material.
3. The brief, whole (`docs/reviews/2026-11-09-0207-notification-records-one-way-cold.md`).
4. `docs/method/REVIEW.md`, whole (lines 1-1067).
5. `git status --short` and `git log --oneline -3` (three commit subjects: the claim, two
   unrelated review-brief subjects).
6. Session-log step skipped, as the brief and REVIEW.md rule 2 direct. `docs/ROADMAP.md` (the board
   index) not opened.

Process slip, disclosed: my first delta command was written `cd "<WORKTREE>" && python3
tools/coldsweep.py --root . --commit 3de818b ...`, against the spawn prompt's "never `cd`". It had
no effect beyond that one command (the harness resets cwd). All later commands use absolute paths.

## Checks

C1. `uptime` -> load averages 19.25 37.78 87.65 (high, falling). Heavy lines run under `nice -n 10`.

C2. `git -C <WORKTREE> merge-base --is-ancestor 3de818b HEAD; echo $?` -> `0`. Tree holds the delta.

C3. `python3 tools/coldsweep.py --root . --commit 3de818b --path instruments/cctranscript --path
instruments/cctranscript.test.js --path instruments/ccclose.test.js --path
instruments/man/cctranscript.1 --path instruments/README.md` -> subject, stat, diff of 5 files;
"message body not printed"; 3 board-store files left out (index, the 160/991 pointer, the 210/260
item); 0 rule-2 barred files touched. Stat: README +4/-2 (net), ccclose.test.js +22,
cctranscript +41/-.. (37 added, 4 changed), cctranscript.test.js 107, man 23. 178 insertions, 19
deletions.

C4. `git -C <WORKTREE> diff-tree --no-commit-id --name-status -r 3de818b` (names only, no body) ->
9 paths: `CHANGELOG.md`, `docs/ROADMAP.md`, the 160/991 pointer (A), the 210/260 item (M), and the
five instrument paths. The brief's delta list names `CHANGELOG.md` but its `coldsweep` line omits
it; read separately (C-later).

C5. `git log --format='%h %ad %s' 3de818b..HEAD -- instruments/cctranscript
instruments/cctranscript.test.js instruments/man/cctranscript.1` -> 5 later commits: `63303d24`,
`457f374d` (both named non-goals except as they bear on HEAD), `f5104125`, `c11c5371`, `e8c7d631`
(the --search cold-pass fixes, 2026-11-26). Commit date of `3de818b`: 2026-11-03 (author date
2026-11-03T22:34:05+13:00).

C6. Delta read at HEAD, whole relevant spans of `instruments/cctranscript`: header comment 1-79;
430-669 (first-prompt reader, `classifyUserRecord`, `isHumanQueuedCommand` 630-637,
`isNotificationQueuedCommand` 651-656); 760-916 (`readTurns` 798-875, `numberTurns` 907-916);
929-1129 (roles, render pieces, `harnessLine` 1066-1069, `turnHeader` 1074-1084); 1340-1722
(search 1394-1419, `--json` 1611, header chips 1628-1640, render loop 1671-1692).
`instruments/man/cctranscript.1` 40-160, 255-394, 725-815. `instruments/README.md` 350-370.
`instruments/cctranscript.test.js` 676-875, 925-1175. `instruments/ccclose` 215-250, 780-890.
`instruments/ccclose.design.md` 98-114; `instruments/ccclose.test.js` 262-320;
`instruments/man/ccclose.1` 228-242.

C7. `python3 tools/coldsweep.py --root <WORKTREE> --commit 3de818b --path CHANGELOG.md` -> one
17-line `### Changed (2026-11-03 ...)` entry; body not printed. Entry is at `CHANGELOG.md:2619` at
HEAD.

C8. Brief's sweep, verbatim pattern and both `--also-exclude`s, no `--include-barred`:
`python3 tools/coldsweep.py --root <WORKTREE> --also-exclude docs/roadmap/160-doctrine-review-owed
--also-exclude docs/roadmap/210-instruments-open-features/260-notification-records-read-two-ways.md
'isNotificationQueuedCommand|task-notification|inline'`, output filtered to lines naming the
predicate, the tag or harness+inline. Surfaces outside the two cctranscript files: `CHANGELOG.md`
2622/2629; `instruments/ccclose` 224-241, 816, 2226; `instruments/ccclose.design.md` 107, 154, 222,
309, 326; `instruments/ccclose.test.js` 170-171, 201, 273-275, 310, 674, 2769;
`instruments/man/ccclose.1` 237, 405; `instruments/man/cctranscript.1` 104, 127, 749; five board
items outside the barred set (titles/one line each seen in the sweep output: 020/420, 210/070,
210/460 twice, 210/690), none an account of this delta. Disclosure: the sweep printed one matching
line from each of those five board items; none speaks of 210/260.

C9. Scratch copies for comparison, under my scratchpad (`tn991/`): `git show
3de818b:instruments/cctranscript` -> `cct_at.js`; `git show '3de818b^':instruments/cctranscript` ->
`cct_pre.js`; HEAD copy -> `cct_head.js`. (`git show <sha>:<path>` prints a file, no message body.)

C10. LIVE READ, read-only, counts and shapes only (`tn991/census.js`, run `nice -n 10 node`, 2m31s,
over the 1,831 top-level session logs of the live store; subagent logs not read, as the tool's own
discovery does not read them). Printed nothing but counters and shape keys. Results:
- `queued_command` attachment records: 8,218. Shapes (mode / origin kind / prompt type / opens with
  the tag / isMeta): 2,674 prompt/human/array/no/no; 2,312 task-notification/absent/string/yes/no;
  1,826 task-notification/task-notification/string/yes/no; 1,135 prompt/peer/string/no/yes; 228
  prompt/absent/array/no/no; 43 prompt/human/string/no/no. Six shapes, no other.
- Accepted by `isNotificationQueuedCommand` (HEAD): 4,138. Empty text 0; text left after
  `stripElements(HARNESS_TAGS)` 0; not opening with the tag 0; more than one block 0; no block 0;
  prompt an array 0.
- `commandMode: "task-notification"` but NOT accepted: 0. Prompt opening with the tag under any
  other mode: 0 (so 0 read as `you-mid`).
- By month and origin: 2026-07 absent 392; 2026-08 absent 885; 2026-09 absent 1,025; 2026-10
  absent 10, task-notification 841; 2026-11 task-notification 985.
- Status values in accepted records: completed 3,700; failed 156; killed 49; 233 carry no status.
- Control characters (C0 except tab/newline/CR, and C1) in accepted text: 0.
- Text length: max 78,166 chars; 1,719 over 1,000; 254 over 10,000. 1,935 carry a `<result>`
  element; 3,903 an `<output-file>` element.
- Ref stability, the delta commit against its parent over the same bytes
  (`cct_at.readTurns+numberTurns` with `inline` turns dropped, against `cct_pre`, comparing
  role|ref|text length turn by turn): 1,831 sessions compared, 1,831 identical, 0 differing, 0
  failures. HEAD reads the same number of inline turns as the delta commit in every session.
- Sessions holding at least one inline turn: 647 of 1,831; 4,138 inline turns. Inline before any
  exchange (encl 0): 0. Sessions whose first turn is inline: 0; whose last is: 1.
- The turn after an inline one: `claude` 2,603; `you`/`you-mid` 107; another harness or tool 1,427;
  none 1.
- Events by (task-id|status) per session across three record kinds (attachment, user record,
  `queue-operation` enqueue): in attachment 3,732; in user record 4,209; in enqueue 13,981;
  attachment and user both 282 (first pass, keyless blocks collapsing; refined in C11); attachment
  only 0; user only 0; enqueue only 6,322. Same whole text in an attachment and a user record of one
  session: 0.

C11. LIVE READ, read-only, counts and shapes only (`tn991/census2.js`, `nice -n 10 node`, 45 s).
- Accepted attachment records 4,140 (the store is live: two more than C10). Timestamped before
  2026-11-04: 3,265. Before 2026-11-01: 3,153. From 2026-10-04 to 2026-11-03: 819.
- User-record notifications (classified harness, opening with the tag): 5,257; none with more than
  one block.
- Keys (task-id|status, both present) found in BOTH an attachment record and a user record of one
  session: 245, in 112 sessions. Blocks byte-identical: 0. Identical after whitespace collapse: 0.
  Differing: 245. Gap between the two records: under 1 s 0; under 60 s 20; over 60 s 225.
  Attachment first 103, user record first 142. The same key recurs within the attachment channel
  alone in 172 cases. Reading: these are separate ends of the same task id (a resumed agent ends
  again), not one event written twice.
- `queue-operation` ops seen: enqueue 28,447; remove 14,561; dequeue 13,738. Keys enqueued and never
  delivered as an attachment or user record: 5,990; 5,799 of them have a `remove` op naming the id;
  5 only in an `api-request-blob` record; 2 only in a tool result; 187 nowhere else.

## Re-run list

R1. From the worktree root (no `cd`; the harness starts each command there), `TMPDIR=<scratch>
nice -n 10 node --test instruments/cctranscript.test.js` -> exit 0; tests 126, pass 126, fail 0;
34 s. (A first run of the same file by absolute path from `/` gave the same 126/126; that run used
`cd /`, a second slip against "never `cd`", disclosed; this line is the one that counts.) Node
v24.18.0. The ten delta-touched tests all pass by name.

R2. `TMPDIR=<scratch> nice -n 10 node --test instruments/ccclose.test.js` -> exit 0; tests 166,
pass 166, fail 0; 638 s (load average 46 at start; the command outran a 600 s foreground limit and
finished in the background, one process, nothing else heavy beside it). The delta's test `an
attachment notification (210/260) leaves ccclose numbering and cctranscript refs unchanged` passes.

R3. `nice -n 10 python3 -m unittest discover -s tools` -> started 2026-11-29 20:36 UTC in the
background; result recorded below when it ends. python3 is 3.14 from the machine's PATH.

## Probes (synthetic fixtures under my scratchpad; no live data)

P1. Fixture: prompt 1 (holds "zebra"), reply, inline notification A, reply, user-record
notification B, reply, inline notification C, reply; every notification's summary holds "zebra".
- `instruments/cctranscript --no-color --utc --width 80 <fixture>` -> header `8 turns · 1 you · 4
  Claude · 0 mid-turn · 3 harness`; A and C print ` ◦ Harness  <time>` with no rule and no ref; B
  prints the `◦ 2` rule and ` ◦ Harness 2`. Replies number 1.1, 1.2, 2.1, 2.2.
- `HOME=<scratch store> TZ=UTC instruments/cctranscript --repo synthetic-repo --no-color --width 80
  --search zebra` -> four rows: `1  you`, `1  harness` (A), `2  harness` (B), `2  harness` (C).
  Rows B and C are identical in ref and role; row A carries the principal's prompt number.
- Same with `--json`: `[["1",true,"you"],["1",false,"harness"],["2",true,"harness"],
  ["2",false,"harness"]]` (ref, cited, role).
- `grep -n cited instruments/man/cctranscript.1 instruments/README.md` -> no line. The field is
  documented in neither.

P2. Header line on the same fixture, three builds: parent of the delta `6 turns · 1 you · 4 Claude ·
1 harness`; the delta commit `8 turns · 1 you · 4 Claude · 3 harness`; HEAD `8 turns · ... · 3
harness`. `--json` refs: parent `you 1, claude 1.1, claude 1.2, harness 2, claude 2.1, claude 2.2`;
delta the same six with `harness null` inserted twice. No ref moved; two counts did.

P3. Control characters: an inline notification whose task-id holds ESC `[31m` and an OSC title
sequence renders with the raw ESC and BEL bytes in the output under `--no-color` (`od -c` shows
`033 [ 3 1 m` and `033 ] 0 ; t i t l e \a`). A `claude` turn holding ESC does the same, so the
render sanitises no role's text; not specific to this delta. Live store: 0 of 4,138 (C10).

P4. Edge shapes at HEAD: a notification before any prompt -> `harness null`, then `you 1`; a prompt
given as an array of text blocks is read (136 chars); `origin: null` is accepted; a blank prompt
yields no turn. `--list` on a log opening with an attachment notification gives the real first
prompt at HEAD and ALSO at the delta's parent (so the delta's `--list` test is green without the
delta).

P5. `git diff --stat '3de818b^' 3de818b -- instruments/ccclose
instruments/cctranscript.search.design.md instruments/ccclose.design.md` -> empty: the commit
changed none of the three.

C12. Second sweep, same exclusions: `'readTurns|numberTurns|cctranscript.*--json|
--json.*cctranscript|role === .harness|\.role == .harness'` -> consumers outside the two
cctranscript files: `instruments/ccclose:849` (comment), `instruments/ccclose.test.js:347` (the
delta's test), `instruments/cctranscript.search.design.md` 62, 227, 247, 398-399,
`instruments/man/cctranscript.1:316`, and board items 210/080, 210/250 (four lines), 290/070 (two
lines). Disclosure: the 210/250 lines are that earlier item's account of the user-record
classifier (a named non-goal), not of this delta. No program in the repo consumes
`cctranscript --json` turns; `ccclose` requires the module and uses `classifyUserRecord`,
`isHumanQueuedCommand`, `extractText`, `friendlyModel`, never `readTurns`/`numberTurns`.

C13. `instruments/cctranscript.search.design.md` 84-92 (amendment dated 2026-10-16, last touched by
`457f374d` and `e8c7d631`): says a harness turn "still takes an exchange number" and "a hit tells it
apart by role alone". 220-231: "Every row carries the citable N.M reference for the turn ... A hit
in a tool call or result has no ref of its own". Neither mentions the attachment form.

R3 (result). `TMPDIR=<scratch> nice -n 10 python3 -m unittest discover -s tools`, from the worktree
root -> exit 0; `Ran 3737 tests in 2270.710s`, `OK`. Python 3.14.6, the first `python3` on PATH.
One process; the only other work of mine while it ran was reading and writing text.
`git status --short` after all three suites: the one sibling deletion, nothing else.

C14. LIVE READ, read-only, counts and shapes only (`tn991/census3.js`, `nice -n 10 node`, 44 s, run
after R3 ended).
- Accepted attachment notifications timestamped before 2026-11-04T00:00Z: 3,265, in 448 files.
  Every one of those files has a birth time before 2026-11-04 (3,265 of 3,265 records; 448 of 448
  files). So the store held at least that many on the census date; none arrived by a later
  restore.
- Last day a record has no origin: 2026-10-18. First day one has an origin: 2026-10-01. Origin key
  sets: `kind,producer` 1,836; `kind` alone 1. `producer` value: `session-task` 1,836.
- Attachment key sets among accepted records: 14 distinct (the base four keys, plus combinations
  of `source_uuid`, `usage`, `origin`, `delivery_id`, `runId`, `rowSource`, `toolsUsedDelta`).
- Peer messages as attachments (`commandMode: prompt`, `origin.kind: peer`): 1,140 in 304 sessions.
  User records opening with `<cross-session-message`: 0.
- What the render's one line holds, at the widest clip (94 chars after whitespace collapse), over
  4,149 accepted attachment notifications: `<status>` 0; the start of `<summary>` 234; a whole
  summary 0; the start of `<output-file>` 264. Over 5,295 user-record notifications: `<status>` 1;
  start of `<summary>` 296; start of `<output-file>` 547.

C15. `git log -S'did not know about the `harness` role' --format='%h %ad %s' --
instruments/cctranscript.search.design.md` -> `457f374d`, 2026-11-09. `git show
3de818b:instruments/man/cctranscript.1 | grep -n ...` -> at the delta commit the man page already
held "Every row carries the citable reference for its turn" (258), "A hit in a tool call or a tool
result has no reference of its own" (270-271) and "carrying no origin field at all" (660); the
code comment "carries no origin field at all" stood at 511-512.

## Mutation run (scratch copies only; the worktree untouched)

Method: `tn991/mutate.js` copies `instruments/cctranscript.test.js`, `fixtures/`, `README.md` and
`man/cctranscript.1` to a scratch folder, writes a copy of `instruments/cctranscript` with ONE
anchored string replaced (anchor checked to occur exactly once), runs `node --test
--test-reporter=tap` on the copied test file under `nice -n 10`, and records the failing test
names. Whole file each time (126 tests), one mutant at a time. Node v24.18.0.

- M1 `numberTurns` numbers an inline turn -> KILLED, 4 tests.
- M2 render prints the exchange rule for an inline turn -> **SURVIVED**. Seen by hand: the mutant
  prints a rule reading `◦ undefined ──` above the Harness line. The delta's test checks
  `doesNotMatch(lines[at - 1], /◦ \d+ ──$/)` and `doesNotMatch(out, /◦ 2 ──/)`; a rule for a turn
  with no number never holds a digit, so neither can see it.
- M3 predicate accepts any origin -> KILLED, 1 test.
- M4 predicate refuses `origin: null` -> SURVIVED (no test passes a null origin; 0 live).
- M5 the channel left unread (the parent's behaviour) -> KILLED, 7 tests.
- M6 the turn pushed without `inline` -> KILLED, 5 tests.
- M7 a blank prompt kept as an empty turn -> SURVIVED (no test; 0 live).
- M8 `--json` prints `ref: t.ref || t.encl || null` (an inline turn gets its exchange's number)
  -> **SURVIVED**. Seen by hand: the mutant prints `["harness","1"]`; the delta's test expects
  `['harness', null]` and passes. Cause, shown by command: on this Node, legacy
  `assert.deepEqual(['1'], [null])` passes. More cases, same command: actual `0`, `''`, `true`,
  `{a:1}` against expected `[null]` all pass; `deepEqual('1', null)` throws; `deepEqual({r:'1'},
  {r:null})` throws; expected `[undefined]` throws; `deepStrictEqual(['1'], [null])` throws. So a
  `null` ELEMENT of an expected ARRAY matches anything under `require('node:assert').deepEqual`.
  Both test files import `node:assert` (not `/strict`): `cctranscript.test.js:18` (55
  `assert.deepEqual`, 0 `deepStrictEqual`), `ccclose.test.js:11`.
  Assertions of the delta that lean on it: `cctranscript.test.js:1139` (`['harness', null]`) and
  `ccclose.test.js:347` (`[null, null]`). Older ones with the same shape: `cctranscript.test.js`
  186 and 374; `ccclose.test.js` 2142, 2143, 2145, 2149.
- M9 search marks every row cited -> KILLED, 2 tests.
- M10 search skips inline turns -> KILLED, 2 tests.
- M11 the harness chip leaves inline turns out -> KILLED, 1 test.
- M12 predicate ignores the command mode -> KILLED, 2 tests.
- M13 an inline turn's body is not clipped to a line -> **SURVIVED** (the test checks the label
  line and the absent rule, not the body's length; the largest live record is 78 KB).
- M14 the turn pushed as `you-mid` -> KILLED, 7 tests.
- M15 predicate also accepts `origin.kind: "peer"` under the notification mode -> SURVIVED (the
  test's peer case uses `commandMode: "prompt"`, the real peer shape; 0 live of the mutant's).
- M16 search reports an inline hit against exchange 0 -> KILLED, 1 test.
- M17 (`ccclose`, in a scratch copy of the whole `instruments/` folder with `tools` linked): the
  mid-turn branch also takes a notification, so a notification uses up a mid-turn `K`. Run against
  the 19 tests whose names match `readTranscript|refs|harness|notification|mid-turn`, baseline
  first (19 pass). Mutant: 18 pass, 1 fails (`readTranscript streams the window, the principal's
  prompts, asks and bypasses`). The delta's own test passes on the mutant (its fixture has no
  mid-turn message after a notification), but the suite kills it. Whole `ccclose` suite not run
  on the mutant: 10 minutes a run at this load, and a copy outside a git repo changes other tests'
  ground. Not raised.

C16. `.github/workflows/ci.yml:85` pins `node-version: '20'`; line 115 runs `node --test
instruments/*.test.js`. This machine has one Node, v24.18.0 (`which -a node`). The M8 cause was
shown on v24.18.0 only. On Node 20: NOT RUN (none installed; fetching and running a binary is
outside this pass's bounds).

P6. Drift, constructed: a log holding two notifications one step from today's shape (origin kind
`task-notification-v2` under the right mode; mode `task-notice` with the right origin). Render:
`3 turns · 1 you · 2 Claude · 0 mid-turn · 0 harness`; `--json` turns: `you 1, claude 1.1, claude
1.2`; top-level keys `session, repo, cwd, source, timezone, context, agents, turns`; stderr empty.
Both records are dropped with no turn, no count and no message.

## Candidate findings, with the criterion that decides each

- TN1 MODERATE. Evidence P1, C13, C15. Criterion: the man page's own account of search refs
  (262-284) and the brief's worst failure (a ref that points at the wrong turn).
- TN2 minor. Evidence C10 (1,826 records carry the origin), C14 (dates), files and lines read in
  C6. Criterion: V5, and the delta's own census comment.
- TN3 minor. Evidence C11, C14. Criterion: V1/V2, the comment at `cctranscript:642`.
- TN4 minor. Evidence P2, C10 (647 sessions). Criterion: V3; man 145-149 does this for `you`.
- TN5 minor. Evidence M2, M8, M13, C16. Criterion: lens 3, tests green on a broken delta.
- TN6 minor. Evidence C10, C14 (shape moved 2026-10-01 to 2026-10-18), P6. Criterion: lens 1; the
  tool's own no-silence rule (man 334-337).
- TN7 note. Evidence C14 (1,140 peer attachments, 304 sessions, 0 user records), lines 545-546 and
  646-648.
- TN8 note. Evidence CHANGELOG 2619 against 2625-2628; test comment 1074-1075.
- TN9 note. Evidence C14 clip counts, P1 render.
- TN10 note. Evidence P3, C10.
- TN11 note. Evidence C3, C4, C7; the brief's command block.

## Checked and not raised

- N1 The same event shown twice (once per channel): C11, 0 shared blocks.
- N2 A third delivery channel (`queue-operation`): C11; enqueue is bookkeeping.
- N3 Default search now reaching notification text: man 317-323 says so; PRIVACY covers it.
- N4 `ccclose` numbering: M17 killed by the suite; P5.
- N5 The test fixture's origin shape (`kind`, `producer: session-task`): matches 1,836 of 1,837
  live origins (C14).
- N6 An inline turn before any prompt: P4, renders and numbers sanely; 0 live.
- N7 `--json` null ref breaking a consumer: C12, none in the repo.
- N8 Replies that answer an inline notification numbering under the enclosing exchange (2,603 of
  4,138 are followed directly by a reply): the module's account says so in terms; the same choice
  as mid-turn.
- N9 The brief's non-goals: neither fences the risk; both were read at HEAD where they state this
  behaviour.
- N10 Regular-expression cost and path handling on the new text: no new pattern, no path opened.

C17. `ls -d docs/roadmap/990-done-before-the-split docs/SESSIONS.md docs/ROADMAP-DONE.md
docs/sessions` (under <WORKTREE>) -> the first and last exist; `docs/SESSIONS.md` and
`docs/ROADMAP-DONE.md` do not. The brief's *Deferred reading* section bars both by name. Commit
subjects seen in C5's wider list say why (`sessions: retire the one-file index`, `board: cut
docs/ROADMAP-DONE.md into the archive section 990`). `coldsweep`'s banner lists
`docs/roadmap/990-done-before-the-split` among its default exclusions. Not opened.

C18. Floor scanners over the saved brief file, read-only, each `python3 tools/<x>.py --root
<WORKTREE> docs/reviews/2026-11-09-0207-notification-records-one-way-cold.md`: reviewscan exit 0
("1 review brief(s) keep deferred material out of the brief"); datescan exit 0, clean; secretscan
exit 0, clean; leakscan exit 0, clean (structural + local). pathscan, with the record named
explicitly (records are excluded by default): exit 1 before my rewording, 8 missing-path lines, 5 in
the brief's own text (lines 41, 48, 161 twice, 163: the retired skill path, the two retired files,
the held sibling) and 3 in mine (two in the provenance, reworded since; one inside the verbatim
spawn prompt, which stays as sent).

## Act 1 saved

Verdict appended to the brief below a `---` divider; Status line updated. Overall:
PASS-WITH-FINDINGS, 0 MAJOR, 1 MODERATE (TN1), 5 minor (TN2-TN6), 5 note (TN7-TN11). No file other
than the brief and this log was written in the worktree or outside the scratchpad. Scratch: large
material (mutant copies, test temp folders) deleted; the small scripts and synthetic fixtures are
kept until act 2 ends, then deleted. No live capture is held anywhere: the three census scripts
printed counts and shape keys to the terminal only.

C19. Proof-read of the saved act 1 before reporting it, 2026-11-29 21:3x UTC. Corrections made to my
own text before any commit: probe range `P1`-`P6`; which comment holds the "see
isHumanQueuedCommand" pointer (the predicate's, not the header's); a sentence tying the clipped
line to the PRIVACY section removed as stronger than the page's wording supports (it names an
excerpt, a session id and a path; the line shows task and tool-use ids); TN9's account of a
record's opening made exact. Scanners re-run on the final file: reviewscan, datescan, secretscan,
leakscan all exit 0. `git status --short`: the sibling deletion and this brief modified; nothing
else.

## Act 2 (reconcile), 2026-11-29 UTC

C20. Before opening anything barred: `git cat-file -t b6bbf5ef` -> commit; subject `reviews: act 1 of
the 160/991 cold pass (cctranscript notifications)`; `git diff-tree --name-status -r b6bbf5ef` ->
one path, the brief, `M`; `git show b6bbf5ef:<brief> | diff -q - <working brief>` -> identical. Act 1
is committed as I saved it. HEAD of my worktree is `b6bbf5ef`; `git status --short` shows only the
sibling deletion.

Reading record, act 2, in order:
1. The release message.
2. The held sibling at `<HELD_COPY>`, whole (45 lines: re-run results, two prior records named by
   filename, 5 seeded questions, 0 facts).
3. `git log -1 --format=%B 3de818b`: the delta's commit body, whole.
4. `docs/roadmap/160-doctrine-review-owed/991-...md`, whole. `docs/roadmap/210-instruments-open-
   features/260-notification-records-read-two-ways.md`, whole.
5. `grep -rl "210/260|3de818b|isNotificationQueuedCommand|notification-records"` over
   `docs/reviews`, `docs/sessions`, `docs/roadmap` -> 8 files. Opened by line: the
   harness-classification verdict 2026-10-17-1010 (lines 511-527, 547-566, 654-666, 680-700,
   755-770, its findings' headings, and grep lines for HC4/HC5/HC9/HC12); the close-checker verdict
   of the same date (one grep line, 270); the worktree-variables verdict 2026-11-09-0207 (one grep
   line, 582); session logs 2026-10-16-1501 (three grep lines) and 2026-11-03-0630 (lines 100-110,
   190).
6. `docs/roadmap/160-doctrine-review-owed/880-...md`, grep lines only (53, 63).
7. `docs/reviews/2026-08-15-1032-cctranscript-search-cold.md`: the CS findings' headings and a grep
   for `cited|harness|inline|encl` (no line beyond the headings matched).
8. Greps across `docs/` for `deepStrictEqual|assert/strict`, for control-sequence terms, and for
   quoted header lines (`N turns · N you`).

C21. Prior word on my findings' classes.
- Control bytes (TN10): the 2026-10-17 verdict's HC9, "note, pre-existing", same content. Its
  application record (`160/880` line 63) says "HC7-HC10 are notes": recorded, nothing built. No
  board item names the class (`grep -rln "control sequence|control byte|CWE-150" docs/roadmap` ->
  none).
- Counts not comparable (TN4): the same verdict's HC12, a note formed at its reconcile; applied
  "as counselled" (`160/880` line 63), which is the man page sentence at 145-149.
- The search design note (TN1): HC4 asked for a banner bullet for `harness`; its application on
  2026-11-09 wrote the paragraph at 84-92.
- An own ref for the attachment shape (TN1's counsel): that verdict's reconcile answer 5 (lines
  658-663) says of `210/260`, "a turn given to the attachment shape must not bump `N` - the
  mid-turn `N+K` precedent is the only shape that keeps every quoted ref."
- Loose `deepEqual` (TN5): `grep -rln "deepStrictEqual|assert/strict|loose.*deepEqual" docs/reviews
  docs/roadmap` -> only this review. No earlier record of the class.
- Search rows and `cited` (TN1), the clipped line (TN9): no earlier finding (the search verdict's
  CS1-CS14 headings; a grep of the 2026-10-17 verdict for `clip|one line|harnessLine` finds HC9
  only).
- Header figures quoted in the repo's records: `grep -rhoE "[0-9]+ turns · [0-9]+ you · [0-9]+
  Claude..." docs` -> two distinct lines in two files: one in a 2026-07-25 session log, one inside
  the 2026-10-17 verdict (a probe's output).

C22. LIVE READ at reconcile, read-only, counts and shapes only (`tn991/census4.js`, `nice -n 10
node`, 83 s; load average 9): SUBAGENT logs, which act 1 left out and the sibling's question 2
asks about. 4,389 files; 5,461 `queued_command` records. Shapes: 4,272
task-notification/task-notification/string/opens with the tag; 827
task-notification/absent/string/opens with the tag; 344 with NO commandMode, origin kind
`coordinator`, string prompt, isMeta true, not opening with the tag; 18 with no commandMode, origin
kind `peer`, string, isMeta true. Accepted as notifications: 5,099 (in 1,155 files); refused under
the notification mode 0; opening with the tag under another mode 0; empty 0; residual text 0;
non-string prompt 0. The 362 records with no commandMode are claimed by neither predicate.

P7 (formed at reconcile; sibling question 3). Synthetic: a notification of the right mode whose
prompt is a bare object `{type:"text", text:...}`, and one whose prompt is an array with a block of
type `input_text`. Render header: `3 turns · 1 you · 2 Claude · 0 mid-turn · 0 harness`. Both are
dropped: `extractText` returns '' for a non-array object and filters an array to `type === 'text'`
blocks. Live: 0 non-string prompts in 4,138 + 5,099 accepted records.

Sibling's re-run results against mine: all three lines exit 0 in both. Brief-writer at `b1f9499`:
18 s, 215 s, 2,643 tests in 1,167 s on Python 3.14.6. Mine at `d99493cb`: 34 s, 638 s, 3,737 tests
in 2,271 s. The differences are tree growth and load.

C23. Reconcile written. `### Reconcile — act 2 (2026-11-29 UTC)` appended beneath act 1; the
Status line at the head of the file updated to the reviewed state. `git diff` of the brief against
`b6bbf5ef`: 161 insertions, 4 deletions, the four deleted lines being the old Status line and
nothing in the verdict. Scanners on the final file: reviewscan, datescan, secretscan, leakscan all
exit 0. No prose line over 100 columns below the divider. No absolute path, held-copy path or log
path in the file.

Candidate formed at reconcile: TN12, note. Evidence C22. Criterion: lens 3, and V1 for the scope of
the cited censuses. Not charged to the delta's predicate.

Reweighing recorded, act-1 text unrevised: TN4 would sit at note with the earlier pass's grade
(HC12) and the one quoted header line (C21) in hand.

## Act 2 saved

Overall restated: PASS-WITH-FINDINGS, 0 MAJOR, 1 MODERATE (TN1), 5 minor (TN2-TN6), 6 note
(TN7-TN12; TN12 formed at reconcile). The sibling was read at `<HELD_COPY>` only, after C20; it was
not copied, folded or deleted by me. Scratch folder `tn991/` deleted whole at the end of this act;
it held scripts, three copies of the instrument and synthetic fixtures, and no live capture.
Nothing committed, nothing pushed, no live write.
