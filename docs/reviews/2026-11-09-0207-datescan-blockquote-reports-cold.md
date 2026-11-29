# Cold pass — datescan's blockquoted lines report their dating without blocking

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4 (a guard or a rule is doctrine by
function, rule 3).
**Tier:** Fable 5.1, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Status:** ACT 1 WRITTEN 2026-11-29 UTC, act 2 (reconcile) pending the sibling's release:
PASS-WITH-FINDINGS, 0 MAJOR, 2 MODERATE, 5 minor, 3 notes. Reviewer Fable 5.2, under the off-tier
orchestrator `c7fe381b`; approved by the principal for this drain. Brief written 2026-11-09 UTC by
session `d4a0fcf3`, a headless Opus 5.5 brief-writer.
**Queue pointer:**
`docs/roadmap/160-doctrine-review-owed/988-rule-4-cold-pass-queued-datescan-reports-what-it-let-pass.md`.
**Size of this pass:** medium: one commit, about 220 lines of scanner code, a design note and tests,
on a blocking guard.
**Why it earns a review:** This is a response tier on a blocking guard. The worst failure is a
finding that used to block now only reporting, or a count nobody reads standing in for coverage.

## Spawn provenance

- **Author of the work under review:** a principal-opened Opus 5.5 queue run, session `4c65083c`,
  2026-11-03, and the Opus worker it dispatched, which wrote the code and the text (per the queue
  pointer). The author queued this pass and does not take it.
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
  account; the design note whole, every delta commit body-free through `tools/coldsweep.py
  --commit`; commit subjects through `git log`;
  `docs/reviews/2026-11-06-2027-secretscan-public-pem-spans-cold.md` whole, **including that pass's
  verdict and folded sibling** (a different subject, read for house form), the acceptance-test
  section and the status and overall verdict lines of
  `docs/reviews/2026-10-26-0928-g3-grace-metadata-sets-cold.md` (the counts only), and the opening
  30 lines of board item `160/980`; three lines of `docs/SESSIONS.md` and the opening of
  `docs/sessions/2026-11-06-2022-fable-passes-850e.md`; the results of the re-run lines below. It
  did **not** open any other prior verdict or any delta commit's message body. Its harness also
  loaded user-level and repo instruction files and a memory index, which hold private context this
  brief does not carry. Everything evaluative it formed is in the sibling.

## The acceptance test

The principal's answer, printed with `grep -o '"leakscan first"\|"Carry on to datescan"'
docs/roadmap/115-guardrail-architecture-mike-commissioned/090-give-every-guard-a-second-dial-mike-s-2026-07.md`.
Those are labels of options he picked through the decision device; the option text around them is
the author's and is barred until phase 2. `tools/datescan.off-rules.design.md` § 1 states what the
delta takes them to authorise; that is the author's claim to test. Doctrine:
`docs/method/SECRETS.md` § *The boundary's posture* for the shape of a second dial, and
`docs/method/GUARDS.md`.

## What the work is

- **`6fb8f78`** — `datescan: report blockquoted lines' dating without blocking`.

Delta paths, read at each commit and at HEAD:

- `tools/datescan.py`, `tools/test_datescan.py`, `tools/datescan.off-rules.design.md`,
  `tools/floor.py`, `tools/test_floor.py`, `tools/README.md`, `CHANGELOG.md`

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor 6fb8f78 HEAD; echo $?
python3 tools/coldsweep.py --root . --commit <sha> --path tools/datescan.py --path \
  tools/test_datescan.py --path tools/datescan.off-rules.design.md --path tools/floor.py --path \
  tools/test_floor.py --path tools/README.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic (rule
1). The commit also touches board records; those are barred until phase 2, so always pass `--path`.

Then see what has landed on those paths since, and read anything new the same way, only as far as it
bears on this delta at HEAD: `git log --oneline 6fb8f78..HEAD -- tools/datescan.py
tools/test_datescan.py tools/datescan.off-rules.design.md tools/floor.py tools/test_floor.py
tools/README.md`.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- "Nothing that blocks stops blocking" (README, design note § 5), pinned by `BlockingSetPinned`.
- A hit is advisory "only on a blockquoted line, which was skipped before, so no hit that blocked
  can become report-only" (design note § 5).
- A finding built anywhere without saying a response "fails safe into the gate" (design note § 4).
- The count line prints on every run, zero included, and the board carries it.
- `clean` and `findings` keep their meaning in `--json`, with new fields beside them.
- § 3's measurement of bare "today" (about 2,650 hits; 1 or 2 of 40 sampled read as a calendar date)
  and § 7's blast radius (31 runs, no exit code moved; new counts in 5 repositories).

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** demotion of anything that blocks (the answer excludes it); `harvestscan`'s dial;
leakscan's tier (pass `160/994`); the `--staged` reader datescan gained later (pass `160/998`).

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
python3 -m unittest discover -s tools -p test_datescan.py
python3 tools/datescan.py --selftest
cd tools && python3 -m unittest test_floor
python3 tools/datescan.py --root . docs --json
nice -n 10 python3 -m unittest discover -s tools
```

Any figure the delta records from a measurement over repositories or transcripts on the machine is a
recorded proof (V2): re-run it read-only and by count. The brief-writer did not re-run those.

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
`docs/reviews/2026-11-09-0207-datescan-blockquote-reports-cold.deferred.md` (a held-back file; by
count: 7 questions, 2 facts), every other item under `docs/roadmap/160-doctrine-review-owed/` beyond
its title, every delta commit's message body, and these intent records beyond their first line:

- `docs/roadmap/115-guardrail-architecture-mike-commissioned/090-give-every-guard-a-second-dial-mike-s-2026-07.md`

The delta's own docstrings, comments, README, design note and `CHANGELOG.md` entries carry the
author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/090-give-every-guard-a-second-dial-mike-s-2026-07.md \
  'response|WHERE_BLOCKQUOTE|advisory_count|REPORT-ONLY'
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions and the re-run
list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you were
spawned, your tier, any orchestrator, what you read, the UTC day), per-lens answers, V1–V7 each
answered or discharged with grounds, each load-bearing assumption damaged or confirmed with its
probe, a per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix
`DQ`: `DQ1`, `DQ2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. Then STOP:
act 1 is committed, unrevised, **before** the sibling is opened. Edit no other file.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the delta's commit bodies;
append `### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions
and the author's account, any finding formed at reconcile marked as such, and the overall line
restated. Never revise act-1 text. Then fold the sibling in below the reconcile and delete it.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.

---

## Verdict — act 1 (cold pass, run 2026-11-29 UTC)

**Overall: PASS-WITH-FINDINGS — 0 MAJOR, 2 MODERATE, 5 minor, 3 notes.**

The gate is intact. Nothing that blocked before `6fb8f78` stops blocking at the delta or at HEAD:
that held over 27,872 generated documents and over every repository in the estate, where the
note's own figures reproduced. What does not hold as written is the safety net around
it. The test the delta calls a pin lets nine of ten one-line narrowings of the gate through, and
the count the design relies on to get the report read has not moved down in any repository in
the 26 days since landing.

Every finding is the principal's to decide (rule 3). Nothing was applied. Counsel sits beneath
each finding, labelled.

### Provenance

- **Reviewer:** a fresh session started for this pass alone. Model as the harness states it:
  **Fable 5.2** (`claude-fable-5-2`). The review tier is Fable, checked at selection. The brief's
  header says "Fable 5.1"; `REVIEW.md` rule 4 names the tier ("currently Fable"), not a version,
  so this pass ran on the tier. Disclosed for the record.
- **Spawned by:** the per-pass orchestrator, headless session `c7fe381b` (Opus 5.5, off-tier).
  It holds the context partition, forms no finding and writes no severity. It was started by
  drain session `3df9970b`, which wrote no brief and built no subject under review; it generated
  the drain config, ranked and sealed the queue, and started the passes.
- **Barred sessions (per the brief):** `d4a0fcf3` (brief-writer), `74f2b8cd` (the coordinating
  session that started the brief-writer), and `4c65083c` (author) with everything it started. This
  reviewer was not started or instructed by any of them. **Barred-set choice:** the orchestrator
  took the brief's barred set as written.
- **Approval:** approved by the principal for this drain (the words are in the drain's private
  record).
- **Orchestrator direction:** the spawn prompt is attached at the foot of this act, verbatim,
  with each absolute path replaced by a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`); that
  replacement was done by the reviewer and nothing else in it was changed. No release or resume
  message had been received when this act was written. The prompt carries process only: paths,
  the barred set, the log, load rules, the deliverable's shape.
- **Contact with the author or brief-writer:** none.
- **Worktree:** `<WORKTREE>`, a fresh checkout of the mainline at `88bf6b8a`. Read-only to the
  reviewer except this file. The sibling `.deferred.md` shows as a pending deletion in it (the
  orchestrator's partition); it was not sought anywhere.
- **What was read, in order:** the brief, whole; `docs/method/REVIEW.md`, whole; the delta
  body-free through `tools/coldsweep.py --commit 6fb8f78` with the six `--path` arguments the
  brief gives, and again with `--path CHANGELOG.md` (the brief lists that path and its command
  omits it); `tools/datescan.py` at HEAD, whole; parts of `tools/floor.py`, `tools/report.py`,
  `tools/test_datescan.py`, `tools/test_floor.py`, `tools/README.md`; `docs/method/SECRETS.md`
  § *The boundary's posture*; `docs/method/GUARDS.md` §§ on assessment, granularity and *Fail
  noisy, then subtract*; `SECURITY.md`; the first line of the intent record `115/090` and the two
  option labels printed by the brief's `grep -o`.
- **Skipped on purpose:** the session-log step of the repo's read order (rule 2). No file under
  `docs/sessions/`, no prior verdict, no commit message body, no board item under `160/` and
  nothing of `115/090` past its first line was opened. Every sweep used `coldsweep` with both
  `--also-exclude` paths; `--include-barred` was never used.
- **Exposure, disclosed:**
  - The harness loaded the repo's `CLAUDE.md` and a user-level instruction file that holds private
    context. Nothing from it bears on the delta and none is carried here.
  - Commit subjects (never bodies) from `git log` on the delta paths, about 85 of them.
  - The brief's own "Why it earns a review" line names two worst failures, and DQ1 and DQ2 land
    near them. That line is the brief-writer's framing and was read before anything else, so the
    reviewer cannot rule out that it steered where the probes went. The evidence under each
    finding is the reviewer's own (the mutations; the estate counts) and stands without it.
  - Read late, after every candidate below was in the review log: the sibling tier's account in
    `tools/leakscan.off-rules.design.md` § 1 to § 2 and its `CHANGELOG.md` entry (the same
    author's words about the leakscan tier, not this delta), and one later census row
    (`docs/method/census/2026-11-23-1836-validators-personal-data-roadmap-summary.md`, TRM30) that
    restates this behaviour. DQ7 comes from the first of these.
  - The estate measurement read 31 sibling repositories' committed `docs/` trees into scratch
    through `git archive`. Nothing of theirs is quoted; they appear here by count only.
  - Two public pages of OWASP ASVS 4.0.3 were fetched for lens 4. No project detail was sent.
- **Review log:** kept at `<REVIEW_LOG>` throughout; the orchestrator appends it at the fold. It
  holds every command and result behind the statements below.

### Method

In this order. (1) Floor: confirmed the tree holds the delta, read it body-free. (2) Wrote the
load-bearing assumptions before opening HEAD or running anything. (3) Ran the brief's five
re-run lines. (4) Probed: the floor board in both of datescan's states (P1); a differential of
the tool before the delta, at the delta and at HEAD (P2); direct calls on the response default,
the `--json` fields and the line classes (P3, P5, P6); the count line against a hostile file
name (P7); 18 one-line mutations of a scratch copy against the test file (P8); the hook plane
(P4). (5) Re-ran the note's recorded measurements over the estate, read-only, by count, as of the
landing commit and again on current commits. (6) Swept every surface that states the behaviour.
(7) Lens 4 by hand against ASVS, the scanner discharged with grounds. Scratch copies and
fixtures lived under the session scratchpad and are deleted at the end of the pass.

**Left out, and why.** The 167 of this repo's 193 bare-`today` lines that sit in barred paths
were counted but not read (act 2). Whether the principal was shown what "Carry on to datescan"
would build is on the barred intent record (act 2). No child repository's CI log was read: the
finding on whether the count is read rests on committed trees and wiring, and says so.
`leakscan`, `licenscan` and `conflictscan` were read for their output order only, not probed
(outside this delta; pass `160/994` holds leakscan's tier).

### Load-bearing assumptions, named before probing

| # | Assumption | Result | Probe |
|---|---|---|---|
| LA1 | A `>` line was skipped whole before, so a report-only hit is always new | confirmed | P2 |
| LA2 | `_is_blockquote` is narrow enough to be the demotion switch | holds; unguarded | P8, DQ1 |
| LA3 | The exit code comes from blocking findings on every path | confirmed | P2, P5, estate |
| LA4 | A finding that says no response blocks | confirmed; unknown value reports | P3, DQ10 |
| LA5 | The count line always prints and the floor reads it truly | prints; forgeable | P7, DQ4 |
| LA6 | The board count is a count somebody reads | damaged | estate, DQ2 |
| LA7 | `--json` `clean` and `findings` mean what they meant | confirmed | P5, estate |
| LA8 | An exemption treats both responses alike and demotes nothing | confirmed | P2 |
| LA9 | The § 3 and § 7 measurements are as recorded | confirmed | estate |
| LA10 | The two option labels authorise this build | open until act 2 | DQ7 |
| LA11 | Later landings have not undone the delta at HEAD | confirmed for the scan path | P2 |

### Lens answers

**Lens 1 — approach and assumptions.** The problem is real and the shape is conservative: the
delta adds a response to a line class that had none, and it cannot demote, because the only
lines it touches were skipped. That part is right, and it sits inside what the doctrine asks of
a second dial (`SECRETS.md` § *The boundary's posture*: the blocking set never shrinks; an
advisory finding nobody reads is cover). Two things at this altitude are not right. First, the
dial's worth rests on the report being read, and the design names a surface (the per-run board)
without naming who reads it or how a hit is acknowledged; the evidence is that no count has
gone down (DQ2). Second, the note rejects a report of bare `today` because about 95% of it is
correct prose, and the half it did build looks much the same in kind: 38 of the 48 hits at
landing are written-out dates, the quote blocks the hits sit in run to a median of 42 lines, and
the tool's own footer tells the reader to leave a quoted source's words alone (DQ2).
The altitude of the pin is also wrong: it pins fixtures, where the thing that can now silently
shrink the gate is one predicate (DQ1). Against the acceptance test: the labels are present; what
they were understood to cover is the author's account until act 2 (DQ7).

**Lens 2 — correctness and quality.** The code does what the note says. The six claims the brief
lists are answered one by one in the next section. Overclaims are DQ1 ("pinned", "cannot
shrink"), DQ5 ("can no longer pass unseen", "every check runs on it") and the softened board
line (DQ3).

**Lens 3 — completeness and harvest.** Surfaces that state the behaviour: the module docstring,
`tools/README.md` (datescan section), the design note, `CHANGELOG.md`, `tools/floor.py`
(docstring and registry comment), and one later census row. They agree with each other apart
from DQ5. No skill, template or `docs/method/` file states datescan's blockquote rule, so there
is no mirror to sweep there. One stale mirror in the README (DQ8). Mutation results are in DQ1
and DQ6. The delta reused the sibling tier's shape rather than inventing one; the later fold of
the count line's wording into `report.py` left datescan's private copy behind (DQ9).

**Lens 4 — security and privacy.** Design altitude: the report prints a path, a line number and
the matched word or date, nothing else of the line, so a CI log gains nothing of a new kind
beyond what it already printed for blocking findings; no new collection, no secret, no network.
Code altitude, checked against OWASP ASVS 4.0.3 (fetched, not recalled): V7.3.1, "Verify that all
logging components appropriately encode data to prevent log injection" — **not met** for the
path printed in the new block, with a working spoof of the board count (DQ4); V5.3.1 (output
encoding for context) — the matched text is printed through `repr`, the path is not; V5.2.2
(unstructured data bounded) — met, lines are cut at 8 KiB before any check runs and the delta
adds no new pattern, so no new regular-expression exposure; path handling unchanged by the
delta. There is no authentication, authorisation or secret-handling surface.
`/security-review`: **discharged with grounds, not run** — it reads the session's pending diff,
the delta is landed, and the worktree is not clean (the sibling's removal is pending in it),
which the brief's house rules bar; its exclusion of Markdown would also empty half the delta.

### The delta's claims, re-driven

1. **"Nothing that blocks stops blocking."** Behaviour: **holds.** P2 compared blocking findings
   from the tool at `6fb8f78^`, at `6fb8f78` and at HEAD over 27,872 documents built from 41 line
   prefixes and 24 fixture lines: 0 differences. The estate re-run: exit code and blocking set
   identical in 31 of 31 runs as of landing and 32 of 32 on current commits. **"Pinned by
   `BlockingSetPinned`": overclaimed** (DQ1).
2. **"Advisory only on a blockquoted line, which was skipped before."** **Holds.** In P2 every
   one of 34,189 report-only findings sat on a line the old `_is_blockquote` claimed and on which
   the old tool reported nothing.
3. **"A finding built without saying a response fails safe into the gate."** **Holds as
   worded** (the default is `block`, and a test pins it). A response that is neither known word
   reports instead of blocking (DQ10).
4. **"The count line prints on every run, zero included, and the board carries it."** Printing:
   **holds** on the tree plane, on three hook-plane shapes including nothing staged, and under
   `--warn`. The board: carries it in the enforced state; in the softened state the same number
   reads as something else (DQ3); and the floor's read of it can be forged by a file name (DQ4).
5. **"`clean` and `findings` keep their meaning in `--json`."** **Holds.** `clean` matched the
   old tool in every estate run. A blocking finding gains two keys, `response` and `where`,
   placed before `id`.
6. **The measurements.** **Reproduced.** § 7: 30 repositories with a commit at that point, 31
   runs, no exit code or blocking set moved, one repository with blocking findings, report-only
   counts 1, 2, 3, 14 and 28. § 2: 48 hits. § 3: 2,675 bare-`today` hits here against "about
   2,650"; 1,038 in the largest against "more than 1,000"; 193 in this repository, exact. The
   40-line sample cannot be re-drawn (the draw was not recorded); of the 26 such lines in this
   repository's unbarred paths, read by the reviewer, none is a calendar-date use, which agrees
   with the note's "one or two of 40". The other 167 are in barred paths and wait for act 2.

### Standing checklist

- **V1 — no claim stronger than its evidence.** Three: DQ1, DQ5, and the board wording in DQ3.
- **V2 — recorded proofs re-run.** Done, read-only and by count; all reproduced (claim 6). The
  brief-writer had not re-run these.
- **V3 — a changed rule swept to every mirror.** Swept with `coldsweep` for the brief's pattern,
  for `blockquot` and for `datescan`. One stale mirror (DQ8). No child template or skill states
  the rule.
- **V4 — one fact, one home.** The behaviour has one design home (the note) and stamped
  summaries. The count line's wording has two homes at HEAD (DQ9, arisen after the delta).
- **V5 — no internal contradiction; cross-references reach their rule.** Checked: the note's
  `floor.advisory_count_rx` (exists, is the reader), `secretscan.advisory_count_line` (exists,
  gives the stated reason), "module docstring, DSR1" (reaches the callout passage), README to
  `test_datescan.BlockingSetPinned` and to the note (both reach). The note's § 1 "All three
  answers are recorded on the item" points into a barred record: not checked until act 2. One
  contradiction with a sibling note (DQ7) and one between `floor.py`'s stated reason and
  datescan's output order (DQ4).
- **V6 — security and privacy.** Lens 4 above; DQ4.
- **V7 — spawn provenance.** Stated in the brief and repeated above.

### Findings

**DQ1 — MODERATE — "pinned" is not: the blocking set can shrink with every test green.**
The delta's safety claim is that the gate cannot narrow unnoticed: "Nothing that blocks stops
blocking: `test_datescan.BlockingSetPinned` pins every check that blocked" (`tools/README.md`,
the datescan section; the note § 5; `CHANGELOG.md`; the class docstring, "The blocking set
cannot shrink"). P8 made one-line changes to a scratch copy of HEAD and ran the whole datescan
test file (100 tests) and the selftest against each. Nine of ten narrowings of what blocks left
both green:

- five widen `_is_blockquote`, the one predicate the delta turned from a skip switch into the
  demotion switch: a `>` after a list marker, a heading line, a table row, a `>` anywhere in the
  first eight characters, any line holding ` > `. Each makes ordinary prose report instead of
  block;
- four narrow a check the pin says it holds: the `dating` cue dropped, the cue window cut from
  40 to 12 characters, month-first slash dates no longer plausible, two-digit-year slash dates no
  longer matched.

For each survivor a line was confirmed to block at `6fb8f78^` and at HEAD and to stop blocking
under the mutation (for example `- > due next week`, `# Heading, due next week`,
`Filed on 07/23/2026 by hand.`, `Filed on 23/07/26 by hand.`). The one narrowing that was caught
(case-insensitive matching) was caught by a test older than the delta. The pinned fixtures hold
no `>` and are written only as plain lines and as `> ` lines, so they cannot see the predicate
move. The term-list test asserts equality, so it also reds on a widening; that makes editing the
pin routine, which is the opposite of what a pin is for.
*Criterion:* V1; lens 3; `REVIEW.md` § *A narrowing is judged both ways*: the not-holding way is
"loud only when a test reds on that case".
*Class:* risk, of the silent kind (a check that would read green while checking less). No
instance of it happening was found: P2 shows the predicate and the checks behave at HEAD as they
did before the delta.
*Counsel (reviewer's):* pin the boundary, not only the middle. A handful of fixtures that must
block (`>` after a list marker, in a heading, in a table row, mid-line; the cue variants; both
field orders and a two-digit year) would have caught all nine. Until then the README, note and
changelog sentence wants the narrower wording: the pin holds one fixture per check.

**DQ2 — MODERATE — by the note's own test, the count is cover: nothing shows it being read.**
The note leaves bare `today` unreported because "a count nobody reads is cover, not coverage"
(§ 3), and says of the half it built: "Read, not acted on ... The count on the board is how it
gets read" (§ 6). Measured on committed trees, 26 days and 3,206 commits after landing:

- the five repositories that had a count, then and now: 1 and 1, 2 and 2, 3 and 3, 14 and 20,
  28 and 30. None fell; two rose. All five are wired to the floor (four tracked files each
  name `floor.py`) and none is softened; each has had between 104 and 1,125 commits since, most
  touching `docs/`;
- no report-only hit in any repository sits under an allow-marker, then or now, so none has been
  acknowledged the one way the tool offers;
- the net eight extra hits arrived in commits whose hook, if it ran the current tool, printed
  them at the time;
- the only surfaces are the scanner's own output and the per-run board line. `floorfleet`, the
  estate-wide board, reads declarations, not counts (no match for the count wording in
  `tools/floorfleet.py`), so nothing rolls the five numbers up to where the principal looks;
- what the hits are, by a mechanical read of each hit's quote block (counts only; no line of a
  child repository was read by eye): of 48 at landing, 38 are written-out non-ISO dates (31 of
  the `day-month-year` shape), the blocks they sit in have a median length of 42 lines, and one
  hit is in a block that opens with an icon, the callout shape the note names. The footer under
  the report says of a quoted source's words "leave them", so those counts are meant to stand.
  This repository, whose callout style is the stated reason for the tier, had no hit then and
  has none now.

A standing count made up largely of text the tool says to leave cannot show a new slip
arriving: 28 becoming 30 reads the same as 28. `SECRETS.md` records that the first advisory
tier was held until its design named "where advisory findings surface durably and whether they
must be acknowledged"; this design answers the first half only.
*Limits, stated:* the first-line classifier is a heuristic and a plain-opening block can be a
house callout; no CI log was read; hits may have been both fixed and added. What is shown is
that no count fell, not why.
*Criterion:* lens 1; V1 against § 6; the note's own § 3 test.
*Class:* a live instance exists (five standing counts), so the reviewer reads it as an issue in
the tier's purpose, not in the gate. The gate is unaffected either way.
*Counsel (reviewer's):* the cheapest honest states are (a) say in the note that the tree-wide
count is not expected to return to zero and is therefore not a signal, and keep only the
hook-plane print, where the writer can act; or (b) make acknowledgement the way to zero (a
marker on a quoted source's line) and put the count somewhere that is surveyed, such as the
fleet board. The choice is a posture one and is the principal's.

**DQ3 — minor — in a repo that softens datescan, the board's number means something else.**
datescan is the first check with both a count and an advisory form (`floor.py` says so). P1, on
a fixture with one `>` hit and three prose hits, softened in `.atelier-floor.json`: the scanner
prints `✗ datescan: 3 finding(s).`, then `datescan advisory: 1 finding(s) — reported, not
blocking.`, then `(--warn: advisory only — not blocking this build.)`; the board prints
`🟡 datescan    advisory  (re-baselining dates; 🟡 1 advisory finding(s) — reported, not
blocking)`. Four findings were reported and did not block; the line says one, under the word
"advisory" twice with two meanings. The mark also moves from the softened state's ⚠️ to 🟡. No
test runs datescan softened with a count. One repository in the estate softens datescan; it has
no `>` hit, so the line is not live anywhere now.
*Criterion:* V1, V5 (the board's own comment says two notes spelled alike would not let a reader
tell the states apart). *Class:* risk; shown on a fixture.
*Counsel (reviewer's):* in the `advisory` state either leave the count off the line or word it
for what it counts ("N on quoted lines").

**DQ4 — minor, security — a file name can forge the count the board reads.**
`floor._read_advisory_count` takes the last line matching the count pattern, and gives as its
reason that "the count is printed after every finding line" (`tools/floor.py`). datescan prints
the count line and then the report-only list, and prints each finding's path raw. P7: a tracked
Markdown file whose name holds a line break followed by the count line's wording makes each of
its findings print a forged count line; on a tree with three report-only findings the floor read
0, which renders as a plain `✅ datescan    enforced`. Exit codes are untouched.
*Catalogue:* ASVS 4.0.3 V7.3.1 (log injection), not met for the path in the new block.
*Severity:* low. The input is a file name a pull request can land; the effect is confined to a
non-blocking count. *Class:* issue (shown by a command), and of the security kind.
*Recurrence-prevention step:* make the stated reason true for every count-carrier, by printing
the count line after the list or by encoding control characters in any path a scanner prints,
and add one fixture with a line break in a file name to the floor's count-contract test. By
reading only, `leakscan`, `licenscan` and `conflictscan` print their lists after the count line
too; whether their paths are raw was not probed.
*Routing:* `REVIEW.md` sends a security finding in shipped tooling to the private path in
`SECURITY.md` as well. This verdict is written to a public repository. The reviewer judged the
class already public (`floor.py` describes its predecessor, a file named like a count line, in
its own comment) and the impact low, and so wrote it plainly. Whether it should also be raised
on the private path is the principal's call.

**DQ5 — minor — "can no longer pass unseen" is wider than what was built.**
The module docstring says of the callout gap that it "can no longer pass unseen", and the README
that "every check runs on" a blockquoted line. Two kinds of dating in a `>` line still print
nothing anywhere: a `>` line indented four or more columns, which is how a quote nested under a
list item is written and which the delta deliberately treats as code first (P6:
`- item` / `    > due next week` returns nothing); and a bare `today`. Sized over the estate as
of landing: 1,599 such indented `>` lines, 5 of them carrying a hit no run reports (260 lines
and 1 hit in this repository), and 67 bare `today` inside blockquotes. The note states both
choices (§ 2, § 3); the docstring and README summaries do not carry the limit.
*Criterion:* V1, V5. *Class:* risk. *Counsel (reviewer's):* one clause in each summary.

**DQ6 — minor — two branches the delta added have no test.**
P8: `--json`'s `blocked` can lose its `and not args.warn` (M4) and the `--warn` notice can fire
on a run with only report-only findings (M5) with the suite green. With DQ3, the whole softened
path of the new tier is untested.
*Criterion:* lens 3. *Class:* risk.

**DQ7 — minor — the authority paragraph leans on an answer the sibling note sets aside.**
The note's § 1 reads the 2026-11-03 answer as "the 2026-10-16 'leakscan first' answer carries on
to datescan, built the same way". The sibling note written the same day,
`tools/leakscan.off-rules.design.md` § 1, says of that same answer that it "was given before he
had been shown EI6, so it is not the authority for anything here". The two can both be true (the
earlier answer may fix an order of work across guards, and EI6 concerns leakscan alone), but the
datescan note does not say which part of an answer its sibling disowns it is relying on, and
rule 3's condition that a ruling is taken informed turns on exactly that. Separately, § 3 calls
reporting bare `today` on the hook plane alone "a posture choice, not a build detail", and on
unbarred surfaces that choice is recorded only in this `tools/` note. `SECRETS.md` asks, of the
boundary scans, that a choice of that kind be recorded "where they will meet it — the roadmap or
an ADR"; the same reasoning applies here.
*Status:* both halves depend on the barred intent record and are finished at reconcile.
*Criterion:* V5; rule 3's informed-ruling condition. *Class:* risk.

**DQ8 — note — a README mirror went stale.** `tools/README.md`, spellscan section: "Exemptions
mirror datescan (fenced/inline code, blockquotes, quote-flanked MENTION)". Since this delta
datescan reads blockquotes and spellscan still skips them. (V3.)

**DQ9 — note — at HEAD the count line has two homes.** After this delta, `report.py` became "the
single home of the wording" and `floor.py` says the count-carriers build the line with
`report.advisory_count_line`. `datescan.py` still spells it itself, as do `conflictscan.py` and
`board.py`, and `test_report.py` pins only three scanners to the shared wording. Not a defect of
this delta; the floor's end-to-end contract test still catches a drift of datescan's copy. (V4.)

**DQ10 — note — an unrecognised response reports instead of blocking.**
`Finding.blocks` is `response == "block"`, so `"advisroy"` or `None` yields a finding that does
not block (P3). The claim as worded (a finding that does not say) holds, and one site sets the
field from two constants. The shape is shared with `secretscan` and `leakscan`. Inverting the
test (`response != "advisory"`) costs nothing; M7 shows no test would notice either way.

### Checked and not raised

- The reorder of the indented-code and blockquote tests: no document in P2 tells them apart on
  the blocking side.
- An allow-marker or ignore glob on a report-only hit: exempts and is counted, as claimed; a
  marker for another kind leaves it reported.
- The hook plane reports only the added line (the fixture's `q.md:2`, not `:1`, in P4).
- The 🔴 "printed none" board line: never reached in any run shape tried.
- Later landings on the datescan files (eight commits, read as one diff with no messages):
  coverage and deferment lines, the unknown-scope count, the unreadable-file exit. None changes a
  finding's response or the exit computation.
- Bounded memory: report-only findings are held in a list with no cap, as blocking findings
  already were. Not new in kind; not raised.

### Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `6fb8f78`, the delta | yes: `coldsweep --commit`, seven paths | DQ1 to DQ8, DQ10 |
| `6fb8f78..HEAD` on the delta paths | subjects; one message-free diff | DQ9 |

The message-free diff is `git diff 6fb8f78..HEAD` over the three datescan-only files.

### Re-run ledger

All from `<WORKTREE>`, the `python3` first on `PATH` (3.14.6), under `nice -n 10`, one at a time.
Load average at the start was 56.

| # | Line | Result |
|---|---|---|
| R1 | `python3 -m unittest discover -s tools -p test_datescan.py` | exit 0; 100 tests, OK |
| R2 | `python3 tools/datescan.py --selftest` | exit 0; `selftest OK — datescan` |
| R3 | `cd tools && python3 -m unittest test_floor` | exit 0; 294 tests, OK |
| R4 | `python3 tools/datescan.py --root . docs --json` | exit 0; `clean` true; counts 0 and 0 |
| R5 | `python3 -m unittest discover -s tools` | exit 0; 3,737 tests in 2,266 s, OK |

R4 also reported 24 hits suppressed by allow-marker and coverage of 1,663 files and 240,814
lines. Recorded proofs re-run beyond the list: the note's § 2, § 3 and § 7 figures (claim 6).

### Follow-up checklist

- [ ] DQ1: decide between pinning the predicate's boundary and the check variants, or narrowing
      the "pinned" wording on four surfaces.
- [ ] DQ2: decide what the tree-wide count is for, and where it is read.
- [ ] DQ3: the softened board line, and a test for that state.
- [ ] DQ4: print order or path encoding for every count-carrier; a hostile-name fixture; decide
      on the `SECURITY.md` routing.
- [ ] DQ5: one clause in the docstring and the README.
- [ ] DQ6: tests for `blocked` under `--warn` and for the notice.
- [ ] DQ7: finish at reconcile against the intent record.
- [ ] DQ8, DQ9, DQ10: notes; fold into whichever change next touches each file.
- [ ] Act 2: read the 167 bare-`today` lines in barred paths against the note's sample; read
      what the principal was shown before each answer; screen the commit body.

### Attached — the orchestrator's spawn prompt

Verbatim, except that each absolute path is replaced by a named placeholder (`<WORKTREE>` for
the worktree, `<REVIEW_LOG>` for the review log). The replacement was done by the reviewer.

````text
You are the cold reviewer for one review pass: board item `atelier:160/988`, a code cold pass on datescan's blockquoted lines reporting their dating without blocking.

**Who you are and where.** Your worktree is `<WORKTREE>` (a fresh checkout of the `atelier` mainline). Use absolute paths and `git -C "<WORKTREE>"` everywhere; never `cd`. Double-quote every path in a shell command (paths may hold spaces). Your brief is `<WORKTREE>/docs/reviews/2026-11-09-0207-datescan-blockquote-reports-cold.md`. Read the brief in full first and follow it, with `docs/method/REVIEW.md` for the verdict shape (and the repo's CLAUDE.md for house rules).

**Start-up reading.** Skip the repo's session-log step, whatever the repo's read order says: `docs/sessions/` and `docs/SESSIONS.md` are on the barred list (REVIEW.md rule 2), and the brief says so too. Do not open anything the brief's "Deferred reading" section bars until act 2 is released.

**Provenance (put this in the verdict's provenance).** Review tier: Fable, checked at selection. You were spawned by the per-pass orchestrator, headless session `c7fe381b` (Opus 5.5, off-tier), which holds the context partition, forms no finding and writes no severity. That orchestrator was started by drain session `3df9970b`, which wrote no brief and built no subject under review; it generated the drain config, ranked and sealed the queue, and started the passes. Barred sessions (per the brief): `d4a0fcf3` (brief-writer), `74f2b8cd` (coordinating session that started the brief-writer), and `4c65083c` (author) with everything it started; you were not started or instructed by any of them. Barred-set choice: the orchestrator took the brief's barred set as written. Approval: the pass runs under the principal's approval for this weekly review drain; this repo is PUBLIC, so write "approved by the principal for this drain (the words are in the drain's private record)" rather than quoting it. Quote this spawn prompt, the release message and any resume message in the verdict's provenance verbatim (or as an attached section), with each absolute path replaced by a named placeholder (`<WORKTREE>` for the worktree, `<REVIEW_LOG>` for the review log, `<HELD_COPY>` for the held copy), and say that the replacement was done.

**The model you run as.** State in the verdict's provenance the model you find yourself running as. If it is not a Fable model, stop at once, review nothing, and tell the orchestrator so in your reply.

**The partition.** The brief's `.deferred.md` sibling was removed from the tree on purpose. Never look for it in git history, other checkouts, scratchpads or temp directories. The orchestrator will release its held copy to you after act 1 is committed.

**The review log.** Keep a running log at `<REVIEW_LOG>` (outside the repo, survives a reboot; no file is there yet — create it). Record each check and its result, with the exact command or file and line; each candidate finding with its evidence and the criterion that decides it; each point checked and not raised. Enough for a third party to re-run the method and reach the same verdict. No secrets or live captures in it. Keep the wording to checks and evidence. Until act 2 is saved, nobody else reads, edits or comments on it; at the fold the orchestrator appends it verbatim to the review and deletes the file. If you are ever revived, read your own log first.

**What you may write.** The review log, and otherwise only the brief file: act 1 below a `---` divider, an updated Status line, the file's own column width (≤ 100), absolute ISO dates from `date -u`, NZ English. Scratch probes and synthetic fixtures go under your own session scratchpad and are deleted when you finish.

**Live systems.** Read-only reads only, as the review needs. A verb of unsure effect counts as a write. No live write of any kind: a check that needs one is NOT RUN, with the reason. Allowlist fields before printing (provider reads can carry credentials); leave no captures in scratch.

**Load.** Several passes run at once on this machine (load is high). Run any test suite under `nice -n 10`, one suite at a time, single process (no parallel runners), and prefer the targeted tests a finding needs over the whole suite. Use generous timeouts.

**What you must not do.** Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live system.

**Public repo.** Refer to orchestrators by session id only; never a private repo's name or path, an estate fact, or a home path (hence the placeholders above). Child repos by count only.

**How to finish.**
- Act 1: append your verdict below a `---` divider in the brief per its Process section, update the Status line, then reply to the orchestrator with: the overall verdict, the tally, the brief's path, and the words "ACT 1 SAVED". Then stop and wait; do not open the sibling.
- The orchestrator will message you with the held copy's path once act 1 is committed. Act 2: append `### Reconcile` per the brief (never revising act-1 text), then reply ending "ACT 2 SAVED". Do not fold the sibling's text in or delete anything yourself — the orchestrator does the fold (it overrides the brief's "fold the sibling in and delete it" step).
- If you hit a usage-limit error, stop and say so.
````
