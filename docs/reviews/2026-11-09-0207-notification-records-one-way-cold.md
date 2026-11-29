# Cold pass — `cctranscript` reads a task notification the same way as an attachment record and as a user record

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4 (a guard or a rule is doctrine by
function, rule 3).
**Tier:** Fable 5.1, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Status:** ACT 1 WRITTEN 2026-11-29 UTC: PASS-WITH-FINDINGS (0 MAJOR, 1 MODERATE, 5 minor, 5 note).
Reviewed by a fresh Fable 5.2 session under orchestrator `6c006055`, in the drain the principal
approved. Act 2 (reconcile against the held sibling) is pending; no finding is decided. Brief
written 2026-11-09 UTC by session `d4a0fcf3`, a headless Opus 5.5 brief-writer.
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
`docs/reviews/2026-11-09-0207-notification-records-one-way-cold.deferred.md` (a held-back file; by
count: 5 questions, 0 facts), every other item under `docs/roadmap/160-doctrine-review-owed/` beyond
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
