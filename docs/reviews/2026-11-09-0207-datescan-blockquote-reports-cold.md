# Cold pass — datescan's blockquoted lines report their dating without blocking

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4 (a guard or a rule is doctrine by
function, rule 3).
**Tier:** Fable 5.1, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Status:** VERDICT, acts 1 and 2 written 2026-11-29 UTC (below the divider): PASS-WITH-FINDINGS,
0 MAJOR, 2 MODERATE, 5 minor, 4 notes (one formed at reconcile). Reviewer Fable 5.2, under the
off-tier orchestrator `c7fe381b`, which folded the sibling in below; approved by the principal for this
drain. Findings undecided: the principal's (rule 3). Brief written 2026-11-09 UTC by session
`d4a0fcf3`, a headless Opus 5.5 brief-writer.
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
verdict in `docs/reviews/`, this brief's held-back sibling (by count: 7 questions, 2 facts; folded
verbatim at the end of this file after act 2, under *Deferred sibling, folded below the verdict*),
every other item under `docs/roadmap/160-doctrine-review-owed/` beyond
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

### Reconcile

Act 2, written 2026-11-29 UTC by the same reviewer (Fable 5.2, `claude-fable-5-2`), after the
orchestrator confirmed act 1 committed unrevised at `26c1449e` (checked: `git log` shows it on
top of the claim commit, one file changed). No act-1 text is revised here. Where act 2 changes
how a finding should be weighed, it says so in this section and leaves the original standing.

**Overall, restated: PASS-WITH-FINDINGS — 0 MAJOR, 2 MODERATE, 5 minor, 4 notes.** One note
(DQ11) was formed at reconcile. No act-1 finding is withdrawn. Two are re-weighted by what the
barred records show: DQ4 is the datescan instance of a finding already on the board, undecided,
and DQ7 shrinks to its second half.

#### Provenance for this act

- **Release message**, verbatim, with the one absolute path replaced by `<HELD_COPY>` (done by
  the reviewer). It reached the reviewer inside the harness's own framing lines ("The coordinator
  sent a message while you were working" and an instruction to address it), which are not the
  orchestrator's words and are left out:

````text
Act 2 is released: act 1 is committed unrevised (commit 26c1449e), and you may now read the held-back sibling at <HELD_COPY>, that one file, plus the records the brief bars until phase 2. Write `### Reconcile` beneath your verdict per the brief, never revising act-1 text; do not fold the sibling in or delete anything (the orchestrator does the fold). This release message goes into your verdict's provenance verbatim, with each absolute path replaced by a named placeholder (`<HELD_COPY>` for the held copy). Your DQ4 routing question is noted: the orchestrator puts it on the board item as a ruling owed to the principal; it is not yours to settle. Reply ending "ACT 2 SAVED".
````

- The message is process only. Its last sentence but one takes the `SECURITY.md` routing
  question in DQ4 to the principal; it asks for no change to a finding and none was made.
- **Opened in this act, in order:** the held copy, whole; the intent record `115/090`, whole;
  the queue pointer `160/988`; the body of commit `6fb8f78`; the author's run record
  `docs/sessions/2026-11-03-0630-queue-run-4c65.md` (the datescan landing and the decisions put
  to the principal); `docs/reviews/2026-10-17-1010-advisory-count-per-scanner-cold.md` (its
  finding AV1 and the passages around it) and board item `160/860`; the sibling pass
  `docs/reviews/2026-11-09-0207-leakscan-off-rules-cold.md` (headings, its overall line, LO7 and
  two lines of its lens 4). The second prior record the held copy names
  (`2026-08-09-0825-e6b-advisory-e3-fingerprint-cold.md`) was not opened beyond one search line.
- **New checks made in this act**, each in the review log: a seeded 40-line read of this
  repository's bare-`today` lines over the whole population; a read of all 47 such lines in the
  session log; a hook-plane probe of a re-wrapped callout; and a count, over re-made read-only
  extractions of the estate, of report-only hits inside a fence written within a blockquote.
  The extractions were deleted again.
- No contact with the author or the brief-writer.

#### The held copy's re-run results and facts

- Its five re-run lines all exited 0 on 2026-11-09 and all exit 0 here. The counts grew with
  later landings: `test_datescan.py` 96 then, 100 here; `test_floor` 187 then, 294 here; the full
  suite 2,643 then, 3,737 here.
- "datescan reports 0 advisory findings on this repo's `docs/`": the same here, and also 0 as
  of the landing commit.
- The import failure of two test files on the system Python 3.9.6: not re-driven; it is outside
  this delta and the brief names the Python to use. One extra line: `datescan.py --selftest`
  under that 3.9.6 passes, so the delta's own module runs there.

#### The seeded questions

1. **Could a `>` line have blocked before?** No. The differential in act 1 covered a `>` after a
   list marker, a line after a closed fence and a line under a quote, with no difference, and a
   lazy continuation line (no `>`) blocks before and after. Act 1's claim 2 stands.
2. **Does a quoted code sample's content reach the count, and how often?** It can (the note's
   § 6 says so) and in the fleet it does not: 0 of the 48 hits at landing and 0 of the 56 on
   current commits sit inside a fence written within a blockquote; 17 and 9 such content lines
   exist. Measured in this act. No finding.
3. **`--warn`: a double print, and the right line read?** No double print: each finding prints
   once. The reader takes the report-only count. What that number then means beside a softened
   state is DQ3, which this question reaches from another side.
4. **Is `BlockingSetPinned` the whole blocking set or a sample?** A sample. DQ1 is this question
   with the mutations behind it; the two converge.
5. **Does a re-wrapped blockquote line count as added on the hook plane?** Yes. Probed in this
   act: re-wrapping one committed callout line re-reported its hit on the moved line, report-only,
   exit 0, and left the untouched line beside it unlisted. The mechanics are the staged plane's
   own and are the same for a blocking hit, which is pass `160/998`'s subject. No finding here.
6. **Is "about 95% correct prose" stronger than its sample?** Yes, somewhat: DQ11 below.
7. **Does the authority reach datescan?** Yes, on the record. See DQ7 below.

#### Per-finding notes

- **DQ1 (MODERATE) stands.** The commit body states the pin exactly ("pins the seventeen
  relative-time terms, the four ... cues, the four non-ISO shapes and the invalid ISO date, each
  blocking its fixture"). The wider wording, "pins every check that blocked", is in the README,
  the changelog, the intent record and the run record. So the author's own most careful sentence
  already has the narrower form; the public summaries are where it grew. The sibling pass on
  leakscan's tier formed a pin finding too (its LO7, minor), on a different gap.
- **DQ2 (MODERATE) stands, with one convergence.** The sibling pass on leakscan's tier wrote,
  independently, that there is "no acknowledgement" and that "the count never reaches the fleet
  view". The intent record opens on the worry this tier exists to answer, a scanner whose
  "output stops being read". Nothing in the author's account says who reads the count.
- **DQ3 (minor) stands.** Nothing in the records bears on it.
- **DQ4 (minor, security) stands, and is not new in class.** The 2026-10-17 pass on the count
  reader recorded the same hole as its AV1, rated MAJOR there, on 2026-10-18: both count-carriers
  of the day print their advisory lines after the count line, the reader's stated reason is
  false, and a line break in a committed name forges a zero; it was probed on `secretscan` and
  `licenscan`, on both planes. Board item `160/860` ends with those findings undecided and
  nothing applied, and no other board item names AV1. The reader is unchanged at HEAD. This
  delta landed sixteen days after AV1 with the same print order and a raw path, and its § 6
  does not list it among the residuals: a known open finding was carried into a new writer
  without being named (lens 3, harvest). Three consequences for whoever decides. Act 1's
  "whether their paths are raw was not probed" is already answered for two of the three
  siblings, by AV1. The decision on AV1 closes DQ4 with it, so the ask to the principal should
  name both (rule 3, a finding that already has a record on the board). And the two reviewers'
  severities differ: AV1 weighed a silent zero on the credential boundary's count, DQ4 weighs
  one on a count of dates in quoted text. The reviewer leaves DQ4 as written and does not argue
  AV1 down. The routing question is with the orchestrator and the principal, as the release
  message says.
- **DQ5, DQ6 (minor) stand.** Nothing in the records bears on them.
- **DQ7 (minor): first half answered, second half stands in a narrower form.**
  *The authority.* The intent record shows the 2026-10-16 question offered "leakscan first,
  datescan first, or not now" on an audit that ranked datescan second and named its two silent
  losses; the record of that answer ends "datescan and harvestscan follow". The answer was then
  held because it had not been briefed on an earlier ruling that concerns leakscan alone. The
  2026-11-03 question, as recorded, "asked whether the 2026-10-16 'leakscan first' answer
  carries on to datescan and harvestscan or each needs its own go"; the options were each its
  own go (recommended), carry on to datescan, or stop at leakscan, and the pick was "Carry on to
  datescan". So the datescan note's sentence repeats the question that was put, and the sibling
  note's disowning of the first answer is about leakscan's ruling only. The two notes do not
  contradict on the record. What remains is a wording point (the datescan note could say so in a
  clause). The question's full text is not in the repository; both records summarise it.
  One thing the record does not show: that the principal was told which of the two silent
  losses would be built. The option he did not take was the one that would have put that to him
  first. That was his choice to make and the build stayed inside "nothing that blocks stops
  blocking", so the reviewer raises no finding on it; it is context for the second half.
  *The unbuilt option.* It is on the roadmap item, in one clause ("which also names a
  hook-plane-only report of it as an untried option"), and the author's run record lists it
  under what is left: "both need the principal's go". But the item's open line reads "Still
  open here: harvestscan", and no item on the board carries the bare-`today` report as an ask.
  It is recorded and not asked. Act 1's "recorded only in this `tools/` note" was too strong and
  is corrected by this paragraph: it is also recorded on the item. The residue is that a choice
  the author called the principal's has no open ask.
- **DQ8, DQ9, DQ10 (notes) stand.** Nothing in the records bears on them.

#### Formed at reconcile

**DQ11 — note (formed at reconcile; V1, V2) — the § 3 share is understated, and the misses sit
where the rule matters most.** Act 1 could read only the 26 bare-`today` lines in unbarred paths
(none a calendar-day use) and left the rest for this act. Over all 193 as of landing: a seeded
draw of 40 read by eye holds 6 calendar-day uses, against the note's "one or two"; and of the 47
in the session log, 11 are clear calendar-day uses ("... twice ...", "adopted the board store
...", "for the second time ...", the note's own example). So in this repository the share is
nearer one in ten than one in thirty, and it is concentrated in the session log, at about one in
four, which is the dated-record store the rule was written for. Two limits: the reading is one
reviewer's, by eye, with a few arguable lines; and the note's estate-wide sentence ("nearly all
the 'currently' sense" of about 2,650) rests on this one repository, which holds 193 of them. No
child repository's lines were read by eye, so the estate share is not re-driven.
*What it changes:* not the decision to keep a tree-wide report out; a list that is nine parts in
ten correct prose is still a flood. It adds weight to the option the note leaves untried (DQ7):
a report at the hook, on added lines, would land mostly in session files, at the moment the
writer can still fix the line.

#### The commit body

Screened. It claims nothing the delta's own text does not; its pin sentence is the accurate one
(DQ1). No finding.

#### Follow-up checklist, as it stands after reconcile

- [ ] DQ1: pin the predicate's boundary and the check variants, or narrow "pinned" on the
      README, the changelog, the design note and the test docstring.
- [ ] DQ2: decide what the tree-wide count is for, and where it is read.
- [ ] DQ3: the softened board line, and a test for that state.
- [ ] DQ4 with AV1 (`160/860`): one decision for the class; the routing question is with the
      principal.
- [ ] DQ5, DQ6: one clause in two summaries; two tests.
- [ ] DQ7: put the hook-plane report of bare `today` to the principal as an open ask, with DQ11's
      figures.
- [ ] DQ8 to DQ11: notes.

## Deferred sibling, folded below the verdict (orchestrator, 2026-11-29)

Held out of the tree by the orchestrator, session `c7fe381b`, at a held user-local path, until
act 1 was committed (`f5b9b0ed` on the mainline; the release message quoted in the reconcile
names it by its pre-rebase hash `26c1449e`); released to the reviewer for act 2 by that message;
folded here verbatim by the
orchestrator, which formed no finding and wrote no severity. The tracked copy at
`docs/reviews/2026-11-09-0207-datescan-blockquote-reports-cold.deferred.md` is removed in the
fold commit.

# Sibling to the datescan-blockquote-reports cold pass — held under rule 1's split

Sibling of `docs/reviews/2026-11-09-0207-datescan-blockquote-reports-cold.md`, held under
`docs/method/REVIEW.md` rule 1's split. **Open only after the phase-1 findings in the brief are
committed.** Written 2026-11-09 UTC by the brief-writer, session `d4a0fcf3` (Opus 5.5), named in the
brief's provenance; it forms no finding and assigns no severity. Fold this file in below the
reconcile and delete it at phase 2.

## Re-run results held back from the brief

Run once by the brief-writer, 2026-11-09 UTC, from the worktree root at `b1f9499`, machine load
averages 10 to 22 throughout:

- `python3 -m unittest discover -s tools -p test_datescan.py`: exit 0 (Ran 96 tests).
- `python3 tools/datescan.py --selftest`: exit 0 (selftest OK — datescan).
- `cd tools && python3 -m unittest test_floor`: 187 tests, OK, exit 0 (Python 3.14.6).
- `python3 tools/datescan.py --root . docs --json`: exit 0 (}).
- Full suite, `nice -n 10 python3 -m unittest discover -s tools`, Python 3.14.6: 2,643 tests, OK,
  exit 0, 1,167 s. An earlier run on the system Python 3.9.6: 2,307 tests, 4 import errors
  (`test_floor`, `test_floorfleet`, `test_personal_data`, `test_precommit`: a module-level `str |
  None` annotation) and 1 timeout under load (`test_spellscan.BoundedMemory`, which passed alone on
  3.14).

## Prior records on nearby surfaces (named by filename, not opened unless the brief says so, not exhaustive)

- `docs/reviews/2026-08-09-0825-e6b-advisory-e3-fingerprint-cold.md`
- `docs/reviews/2026-10-17-1010-advisory-count-per-scanner-cold.md`

## Seeded questions (the brief-writer's suspicions, a floor not a fence)

1. A line both blockquoted and something else that blocks: can a `>` line have been blocking before,
   for instance a lazy continuation, a `>` inside a list, or a `>` after a fence closes? Design note
   § 5 says no.
2. Design note § 6 says a fence inside a blockquote now reports. Does a quoted code sample's content
   land on the board as the repo's own dating, and how often in the fleet?
3. `--warn` softens the whole check and "already prints every finding": does a `--warn` run
   double-print, and does `advisory_count` read the right line in that form?
4. `BlockingSetPinned`: seventeen terms, four cues, four shapes. Is that the whole blocking set, or
   a sample that a change outside it would pass?
5. The hook plane reports only added lines. Does a blockquote edit that reflows a line count as
   added?
6. The sampling in § 3 is 40 hits from one repository of 30. Is "about 95% correct prose" stronger
   than that?
7. Does the authority reach datescan's case? The answers were about leakscan first; the "carry on"
   label is a short pick. Read the full question text at phase 2.

## Facts held back from the brief

- `tools/test_floor.py` and `tools/test_precommit.py` fail to import on the system Python 3.9.6
  here: a module-level `str | None` annotation with no `from __future__ import annotations`. They
  pass on 3.14.
- At this HEAD datescan reports 0 advisory findings on this repo's `docs/`, so the tier has no live
  hit here to re-drive.

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

Kept by the reviewer outside the repo while the pass ran; nobody else read, edited or commented
on it before act 2 was saved. Appended here verbatim by the orchestrator, with no change of form.

# Review log — atelier 160/988, datescan blockquoted lines report without blocking (cold pass)

Reviewer: Fable 5.2 (`claude-fable-5-2`), as stated by the harness. Log opened 2026-11-29 UTC.
Placeholders: `<WORKTREE>` is the review worktree; `<SCRATCH>` is the reviewer's session scratchpad.
All commands run with `git -C <WORKTREE>` or absolute paths; no `cd` that persists.

## 0. Start-up

- `date -u` -> 2026-11-29T20:05:58Z at start.
- `git -C <WORKTREE> status --short` -> one line: ` D docs/reviews/2026-11-09-0207-datescan-blockquote-reports-cold.deferred.md`
  (the sibling, removed on purpose by the orchestrator; not sought anywhere).
- `git -C <WORKTREE> log --oneline -3` -> HEAD `88bf6b8a` (board claim for this pass).
  Subjects of three commits seen (claim + two "reviews: brief the cold pass on ..." subjects for
  other passes); none reads as an account of this delta.
- Read: the brief, whole (211 lines). `docs/method/REVIEW.md` whole.
- Session-log step skipped (REVIEW.md rule 2). Repo `CLAUDE.md` arrived through the harness.
- Harness also loaded a user-level instruction file holding private context; nothing from it bears
  on the delta and none is carried here.
- `uptime` -> load averages 56 / 97 / 137 (high). Every suite goes under `nice -n 10`, one at a
  time.
- `which python3` -> the python.org framework build, `Python 3.14.6` (first on PATH).

## 1. The floor: does the tree hold the delta, and the body-free read

- `git -C <WORKTREE> merge-base --is-ancestor 6fb8f78 HEAD; echo $?` -> `0`.
  `6fb8f78` = `6fb8f787bd7c...`; HEAD = `88bf6b8a...`.
- `python3 <WORKTREE>/tools/coldsweep.py --root <WORKTREE> --commit 6fb8f78 --path tools/datescan.py
  --path tools/test_datescan.py --path tools/datescan.off-rules.design.md --path tools/floor.py
  --path tools/test_floor.py --path tools/README.md > <SCRATCH>/delta.diff` -> rc 0, 865 lines;
  trailer: "subject, stat and diff of 6 file(s) printed; message body not printed"; 3 board-store
  files left out by default; 0 rule-2 barred files touched. Read whole (all 865 lines).
  Stat: README +30, design note +123 (new), datescan.py 221 changed, floor.py +12,
  test_datescan.py +193, test_floor.py +48.
- `git log --format='%h %ad %s' 6fb8f78..HEAD -- <six paths>`: 80-odd commits touch the six paths
  (floor.py and README are shared by every tool). Subjects only seen. Narrowed to the three
  datescan-only paths: 8 commits (64040380, 5d68d780, 2b8bcd92, 641f017f, aca05c14, 6d26b058,
  f62b5c45, 6467729f). Their diffs to be read body-free, only as they bear on this delta.

## 2. Lens 1 first act: load-bearing assumptions, named by the reviewer before any probing

Written after reading the diff once and before reading HEAD or running anything.

- LA1. "A `>` line was skipped whole before" is true for every line the new code calls a
  blockquote, so an advisory hit can only be a hit that did not exist before. Depends on
  `_is_blockquote` being unchanged by the delta and on the reorder (indented-code test now first)
  changing no line's fate.
- LA2. `_is_blockquote` is itself narrow enough. It was a skip switch and is now a demote switch;
  either way a line it wrongly claims does not block. The delta inherits whatever it over-claims.
- LA3. The exit code is computed from blocking findings on every path out of `_main` (tree,
  staged, `--warn`, `--json`, error paths), at the delta and at HEAD.
- LA4. "Fails safe into the gate": a `Finding` with no response blocks. What of a response that is
  neither known word?
- LA5. The count line prints on every run, zero included, and the floor's reader finds it on every
  run shape the floor makes (ci plane, hook plane, advisory form, a run that scanned nothing).
  And a missing line is told apart from zero.
- LA6. The board's `🟡 datescan enforced` is a count somebody reads, i.e. the report is coverage
  and not cover (the design note's own test, § 3).
- LA7. `--json` consumers that gate on `clean` / `findings` see what they saw before.
- LA8. An exemption (allow-marker, ignore glob, later review-by dating) treats an advisory hit as
  it treats a blocking one, and no exemption path turns a blocking hit into an advisory one.
- LA9. Leaving bare "today" unreported is supported by the measurement the note records (§ 3),
  and the blast radius (§ 7) is as recorded.
- LA10. The principal's two option labels authorise this build (the note's § 1 reading). In act 1
  only the labels are readable; the option text is barred.
- LA11. Later landings on these paths (8 commits on the datescan files, more on floor.py) have not
  undone any of the above at HEAD.
- `python3 <WORKTREE>/tools/coldsweep.py --root <WORKTREE> --commit 6fb8f78 --path CHANGELOG.md`
  -> the commit also adds an 18-line CHANGELOG entry (the brief lists the path; its command line
  omits it). Read. `git diff-tree --no-commit-id --name-only -r 6fb8f78` (prints no message) ->
  10 paths: the 7 delta paths plus 3 board-store files (not read).
- Read whole at HEAD: `tools/datescan.py` (1101 lines). Read in part at HEAD: `tools/floor.py`
  lines 510-560 (Scanner), 978-1000 (datescan entry), 1515-1562 (count contract), 3120-3200
  (runner), 3300-3380 (render); `tools/report.py` 60-102, 459-545, 590-622.

## 3. Re-run ledger (the brief's five lines), from `<WORKTREE>` unless said

- R1 `nice -n 10 python3 -m unittest discover -s tools -p test_datescan.py`
  -> rc 0; `Ran 100 tests in 24.461s`, `OK`.
- R2 `nice -n 10 python3 tools/datescan.py --selftest` -> rc 0; `selftest OK — datescan`.
- R3 `cd tools && nice -n 10 python3 -m unittest test_floor`
  -> rc 0; `Ran 294 tests in 468.446s`, `OK`.
- R4 `nice -n 10 python3 tools/datescan.py --root . docs --json`
  -> rc 0; `clean` true, `blocked` false, counts blocking 0 / advisory 0; suppressed 24 by
  allow-marker (relative-time-word 15, non-iso-date 5, invalid-iso-date 4); coverage 1663 files,
  240814 lines.
- R5 `nice -n 10 python3 -m unittest discover -s tools` -> see section 16.

R4 human form, same tree: last line `  datescan advisory: 0 finding(s) — reported, not blocking.`

## 4. Scratch set-up

- `git -C <WORKTREE> archive 6fb8f78^ tools | tar -x -C <SCRATCH>/old` (the tool before the delta,
  69 files), same for `6fb8f78` -> `<SCRATCH>/new` (70 files) and `HEAD` -> `<SCRATCH>/headcopy`
  (118 files, the copy mutations are made on). Nothing in `<WORKTREE>` is edited.
- `git -C <WORKTREE> log -1 --format='%cI' 6fb8f78` (dates only, no body) ->
  `2026-11-03T23:40:22+13:00`, i.e. 2026-11-03T10:40:22Z.

## 5. Probe P1 — the floor board, datescan enforced and softened (LA5, LA6)

Fixture `<SCRATCH>/floorprobe` (a `git init` scratch repo), one file `note.md` under its `docs`:
line 1 `> 🎯 Decide this by next week.`; lines 2-4 prose with `last week`, `yesterday`, `tomorrow`.

- Enforced (no config): `python3 <WORKTREE>/tools/floor.py --plane ci --root <fixture>` -> rc 1;
  board line `❌ datescan    enforced  (🟡 1 advisory finding(s) — reported, not blocking)`.
- Softened: `.atelier-floor.json` =
  `{"advisory": {"datescan": {"why": "re-baselining dates", "review-by": "2027-01-31", "kind":
  "default"}}}`; same command -> board line
  `🟡 datescan    advisory  (re-baselining dates; 🟡 1 advisory finding(s) — reported, not
  blocking)  [default, review by 2027-01-31]`.
  The scanner, run as the floor runs it (`datescan.py --warn --root <fixture> docs`, rc 0), prints
  `✗ datescan: 3 finding(s).`, the three prose hits, then
  `  datescan advisory: 1 finding(s) — reported, not blocking.`, the report-only block, then
  `  (--warn: advisory only — not blocking this build.)`.
  So on this run FOUR findings were reported and did not block; the count line and the board say 1.
  The mark is 🟡, where a softened check with no count shows ⚠️ (`floor.py` render, `icon` map and
  the `r.advisory > 0` branch).
- Callout only, softened -> `🟡 datescan    advisory  (re-baselining dates; 🟡 1 advisory
  finding(s) — reported, not blocking)  [default, review by 2027-01-31]`.
- Callout only, enforced -> `🟡 datescan    enforced  (🟡 1 advisory finding(s) — reported, not
  blocking)`.
- `grep -n datescan <WORKTREE>/tools/test_floor.py`: the count tests are lines 1789-1818
  (pattern, board enforced, board blocked). None runs datescan in the `advisory` state with a
  count. CANDIDATE (softened board line miscounts and re-marks).

## 6. Probe P2 — differential: the tool before, at and after the delta (LA1, LA3, LA8, LA11)

Script `<SCRATCH>/diffprobe.py` (deleted at finish; method: load `datescan.py` from `<SCRATCH>/old`,
`/new`, `/headcopy`, each with its own helper modules; build documents from 41 line prefixes x 24
fixture lines = 984 lines; scan each line alone, each line in 7 surrounding contexts (inside a
fence, after a closed fence, inside a `> ` fence, under an unclosed `~~~`, between prose lines,
under a list item, under a quote), and 20,000 random 2-9 line documents, seed 988).
Prefixes include `> `, `>`, `>> `, ` > `, `   > `, `    > `, tab, `- > `, `1. > `, NBSP, U+3000,
BOM, form feed, `\> `, `&gt; `, `| > `, `=> `, `>= `. Fixtures include every kind, the four
"today" cues, a bare "today", quoted mentions, a code span, scoped / unscoped / reasonless markers.
Asserted per document: old blocking findings == new blocking findings == HEAD blocking findings
(line, kind, match); new report-only == HEAD report-only; every report-only finding sits on a line
the OLD `_is_blockquote` claimed, carries `where=blockquote`, `response=advisory`, and the old tool
reported nothing on that line.
- `nice -n 10 python3 <SCRATCH>/diffprobe.py <SCRATCH>` ->
  `docs=27872 old_blocking_findings=29376 new_advisory_findings=34189 discrepancies=0`.
- Result: LA1 confirmed (no line changes fate except a `>` line, which goes skipped -> reported);
  LA11 confirmed for the scan path (HEAD equals the delta on every document).
- Not raised: the reorder of the indented-code and blockquote tests; no document tells them apart
  on the blocking side.

## 7. Sweeps (lens 3, V3/V4/V5)

- The brief's sweep, verbatim pattern, `--also-exclude` both barred roadmap paths -> rc 0,
  306 hits over 829 files, 1069 files excluded as barred. Hits by file read as a tally only;
  datescan surfaces among them: `tools/datescan.py` 18, `tools/floor.py`, `tools/test_floor.py`,
  `tools/README.md`, `CHANGELOG.md`, `tools/datescan.off-rules.design.md`, `tools/test_datescan.py`.
- `coldsweep ... -i 'blockquot'` and `coldsweep ... 'datescan'` (same excludes). Surfaces that
  STATE the blockquote behaviour: `tools/datescan.py` docstring (lines 56-76, 107-118),
  `tools/README.md` 1630-1674, `tools/datescan.off-rules.design.md`, `CHANGELOG.md` 2568-2584,
  `tools/floor.py` 102-107 and 986-988,
  `docs/method/census/2026-11-23-1836-validators-personal-data-roadmap-summary.md:201` (TRM30, a
  later census row), `tools/README.md:1757` (spellscan, "Exemptions mirror datescan ...").
  No `docs/method/*.md` doctrine file states datescan's blockquote rule (COMMUNICATION.md:44 names
  blockquotes as a callout device only). No skill or template states it
  (no hit under `skills/`, `docs/build/`).
- `coldsweep ... -i 'bare .?today|hook plane only|...|off-rules'`: the untried "report bare today
  on the hook plane only" option is stated in the design note § 3 (line 62) and on no other
  unbarred surface. The intent record `115/090` is barred until act 2, so whether it is there is
  open. CANDIDATE, conditional.
- `grep -n advisory_count_line tools/*.py`: `report.advisory_count_line(name, n)` exists at HEAD
  as "the single home of the wording"; `datescan.py:851`, `conflictscan.py:350` and `board.py:996`
  still spell the line themselves. `test_report.py:155-170` pins only secretscan, leakscan and
  licenscan to the shared wording. `floor.py:1547-1548` says "the count-carriers build with
  `report.advisory_count_line`". Arisen after the delta (the fold is a later landing); the floor
  contract test `test_floors_pattern_matches_datescans_real_output` still catches a drift of
  datescan's copy end to end. Recorded as a note, not a defect of this delta.
- The acceptance-test labels: `grep -o '"leakscan first"\|"Carry on to datescan"' <intent record>`
  -> each label present once. First line of the record read (its title). Nothing else of it read.

## 8. Probes P3-P6 — small direct calls against `<WORKTREE>/tools` at HEAD

Run as one inline `python3 -` script importing `datescan`, `secretscan`, `leakscan` from
`<WORKTREE>/tools` (read-only; its one temp dir made under `<SCRATCH>` and removed).

- P3 (LA4). `Finding("p",1,"relative-time-word","x","d",response=X).blocks`:
  `"advisroy"` -> False; `"BLOCK"` -> False; `None` -> False. So a response that is neither known
  word does NOT block. `Finding(...)` with no response -> blocks (the pinned test,
  `test_a_finding_that_does_not_say_blocks`). `secretscan` and `leakscan` use the same
  `return self.response == RESPONSE_BLOCK`. The delta's claim is about a finding "built ...
  without saying", which holds. One constructor site sets a response (`datescan.py:752`), from two
  constants. NOT RAISED as a defect; recorded as a note on the shared shape.
- P5 (LA7). `--json` on `> it shipped yesterday\nfiled tomorrow`: rc 1, `clean` false, `blocked`
  true, counts 1/1. With `--warn`: rc 0, `clean` false, `blocked` false, `warn` true. A blocking
  finding's keys: path, line, kind, match, detail, response, where, id (two new keys, before `id`).
- P6 (LA2), one line or two per case, result = what `scan_text` returns:
  `- > due next week` -> blocks. `  > due next week` -> reports. `    > due next week` -> nothing.
  `- item` / `  > due next week` -> reports. `- item` / `    > due next week` -> nothing.
  `> quote opens` / `continues lazily, due next week` -> line 2 blocks (as before the delta).
  `> [!NOTE]` / `> due next week` -> reports. `>due next week` -> reports.
  BOM + `> due next week` -> blocks. `<blockquote>due next week</blockquote>` -> blocks.
  `> ` + fence / `> due next week` / `> ` + fence -> reports (design note § 6 says so).
  `> due today, dated 2026-11-03` -> reports. `> Filed today.` -> nothing.
  So two kinds of dating in a `>` callout still pass with no line anywhere: a callout indented four
  or more columns (the usual shape under a nested list item) and a bare "today". Both are stated
  in the design note § 2 and § 3. CANDIDATE (the docstring's "can no longer pass unseen" is
  wider than that); the estate count below sizes it.

## 9. Probe P7 — can a finding line stand in for the count line? (lens 4, LA5)

`floor.py:1556-1561` reads the LAST line matching `advisory_count_rx(name)` and gives as its
reason "the count is printed after every finding line". `datescan.render_human` builds
`tail = [advisory_count_line(...), *render_advisory(...)]` (`datescan.py:888`): the report-only
finding lines print AFTER the count line, and each prints `f.path` raw (`datescan.py:873-875`).

- Fixture `<SCRATCH>/nlprobe/docs/`: `plain.md` = `> due next year`; and a second `.md` file whose
  NAME is `x`, a newline, two spaces and the count line's exact wording with `0`, a newline, `y.md`,
  holding two `>` lines with `next week` and `next month`.
- `python3 <WORKTREE>/tools/datescan.py --root <fixture> docs` -> rc 0; real count line
  `  datescan advisory: 3 finding(s) — reported, not blocking.`; then the report-only block, in
  which each of the two findings in the oddly named file prints the forged `... 0 finding(s) ...`
  line as a whole line of its own.
- `floor._read_advisory_count(<that stdout>, "datescan")` -> `0`; all matches `['3', '0', '0']`.
  So the board would read 0 and print `✅ datescan enforced` with no count for a tree holding three
  report-only findings. Exit codes are untouched (the tier never moved them).
- By reading only (not probed): `leakscan.py:3713-3714`, `licenscan.py:820-822` and
  `conflictscan.py:707-709` print their advisory lists after the count line too, so the floor's
  stated reason is not true of any of them; whether their lines carry a raw path is not checked
  here (outside this delta).
- CANDIDATE, security class (integrity of a reported count; input a pull request can land).

## 10. Probe P8 — mutations of a scratch copy (lens 3: tests that stay green on a broken delta)

Script `<SCRATCH>/mutate.py`: for each mutation, copy `<SCRATCH>/headcopy/tools` fresh to
`<SCRATCH>/mut/tools`, apply ONE exact-string replacement in `datescan.py` (asserted to match
once), run `nice -n 10 python3 -m unittest discover -s <mut>/tools -p test_datescan.py` (100
tests) and `datescan.py --selftest`. "Survived" = suite rc 0 and selftest rc 0.

| Id | The one-line change | Suite | Selftest |
|---|---|---|---|
| M1a | `_is_blockquote`: also true for a `>` after a list marker (`- > …`) | survived | survived |
| M1b | `_is_blockquote`: also true for a heading line (`#…`) | survived | survived |
| M1c | `_is_blockquote`: also true for a table row (`\|…`) | survived | survived |
| M1d | `_is_blockquote`: true when `>` is in the first 8 characters | survived | survived |
| M11 | `_is_blockquote`: also true for any line holding ` > ` | survived | survived |
| M12 | `TODAY_CUE_RX`: the `dating` cue removed | survived | survived |
| M13 | `_TODAY_CUE_WINDOW` 40 -> 12 | survived | survived |
| M16 | `_plausible_date_fields`: month-first slash/dash dates not plausible | survived | survived |
| M17 | slash-date: a two-digit year no longer matches | survived | survived |
| M18 | `RELATIVE_TIME_RX` made case-sensitive | caught (1: `test_case_insensitive`) | survived |
| M3 | exit code from all findings, not blocking ones | caught (3 tests) | survived |
| M6 | a `>` line indented 4+ columns reports instead of being code | caught (1) | survived |
| M8 | a cued "today" dropped on a `>` line | caught (4 subtests) | survived |
| M9 | invalid-ISO check dropped on a `>` line | caught (1) | survived |
| M10 | report-only findings dropped under `--warn` | caught (1) | survived |
| M4 | `--json` `blocked` no longer false under `--warn` | survived | survived |
| M5 | the `--warn` notice printed when only report-only findings exist | survived | survived |
| M7 | `blocks` = `response != "advisory"` (an unknown response would block) | survived | survived |

Each survivor's case confirmed to BLOCK at `6fb8f78^` and at HEAD by direct `scan_text` call on
`<SCRATCH>/old/tools` and `<SCRATCH>/headcopy/tools`:
`When dating today's entry, use UTC.` (M12);
`The stamp on the note that we wrote is today.` (M13, cue 30 characters from the word);
`Filed on 07/23/2026 by hand.` (M16); `Filed on 23/07/26 by hand.` (M17);
`- > due next week` (M1a); `# Heading, due next week` (M1b);
`| cell | due next week |` (M1c); `a > b, due next week` (M1d, M11).
All eight block in both trees.

Reading: nine of ten one-line NARROWINGS of what blocks leave the suite and the selftest green.
Five of them widen the one predicate the delta made the demotion switch. The pinned fixtures
(`BLOCKING_AT_115_090`) hold `>` nowhere and are written only as plain lines and as `> ` lines.
CANDIDATE (the claim "pins every check that blocked", "the blocking set cannot shrink").
M4, M5: two `--warn` branches of the delta have no test. CANDIDATE, small.
M7: equivalent on the two values the code uses; the unknown-response case has no test either way.

## 11. V2 — the recorded measurements re-run (design note § 2, § 3, § 7), read-only, by count

Script `<SCRATCH>/estate.py` (deleted at finish). Method: every directory beside the main checkout
that holds a `.git` (31 found on 2026-11-29); for each, `git rev-list -1
--before=2026-11-03T10:40:22Z HEAD` (the landing commit's own committer time), then `git archive
<sha> docs .datescanignore .atelier-floor.json` (whichever exist) piped to a tar extract under
`<SCRATCH>/estate-asof/<n>`. No working tree, index or ref of any repo is touched; nothing is
printed but counts. Then, per extracted tree: `python3 <SCRATCH>/old/tools/datescan.py --root <tree>
docs --json` and the same with `<SCRATCH>/new/tools`; again with `--warn` where the tree's floor
config declares datescan advisory. Bare "today" counted with the delta's own functions
(`_content_lines_from_file`, `_is_indented_code`, `_is_blockquote`, `_strip_inline_code`,
`TODAY_RX`, `_is_quoted_mention`, `_is_date_adjacent_today`, ignore globs honoured).
Limit, stated: the note measured working trees on the day; this reads each repo's last commit
before the landing on its currently checked-out history. A repo whose history was rewritten
since, or whose tree was dirty then, would differ.

Command: `nice -n 10 python3 <SCRATCH>/estate.py <SCRATCH> <estate dir> 2026-11-03T10:40:22Z asof
<main checkout>`. Output:

- git repos found 31; with a commit at that point 30; with `docs/` then 23; declaring datescan
  advisory 1. Runs: 31.
- exit code same old/new: 31 of 31 (tally: (0,0) x 23, (1,1) x 1, (2,2) x 7, the seven being
  trees with no `docs/`, which both tools refuse alike). Blocking set identical, finding for
  finding: 31 of 31. `clean` flag same: 31 of 31. Repos with blocking findings: 1 (67 findings).
- report-only counts, non-zero: 1, 2, 3, 14, 28 (sum 48). This repo: 0.
- bare "today" outside blockquotes: total 2,675; largest repo 1,038; this repo 193; 20 repos
  have any.
- (not in the note) bare "today" inside blockquotes, still unreported: 67.
- (not in the note) `>` lines indented 4+ columns: 1,599, of which 5 carry a hit that no run
  reports (this repo: 260 lines, 1 hit).

Against the note: § 7 "30 repositories", "31 runs", "No exit code moved, and no blocking count
moved", "one repository with blocking findings ... identical", "1, 2, 3, 14 and 28" — all
REPRODUCED exactly. § 2 "48 hits across the estate" — reproduced (48). § 3 "about 2,650" —
2,675 here (within 1%); "more than 1,000 in the largest" — 1,038; "193 in this one" — 193 exactly.

## 12. Is the count read? (LA6) — the same measurement on each repo's current commit

`nice -n 10 python3 <SCRATCH>/estate.py <SCRATCH> <estate dir> x now <main checkout>` (the `now`
mode reads `git rev-parse HEAD` of each repo in place of the dated commit; same extraction, same
tools). Output: 31 repos, 26 with `docs/`; 32 runs; exit code same 32 of 32; blocking set identical
32 of 32; report-only counts non-zero: 1, 2, 3, 20, 30 (sum 56); this repo 0.

Paired by repo (index only, no names), then -> now: 1 -> 1, 2 -> 2, 3 -> 3, 14 -> 20, 28 -> 30.
No repo that had none has one now.

For those five, `git rev-list --count <dated sha>..HEAD` and the same with `-- docs`, and
`git grep -l floor.py HEAD -- .github .githooks hooks scripts | wc -l`:
(1,1): 583 commits, 520 touching docs/, 4 files naming floor.py; (2,2): 104 / 90 / 4;
(3,3): 427 / 395 / 4; (14,20): 967 / 805 / 4; (28,30): 1125 / 1001 / 4. None is softened.
So: 26 days and 3,206 commits after the landing, in five repos wired to the floor, no count fell
and two rose. Not checked: whether each repo's floor run already used a datescan with the tier
(read off the wiring only, not off a CI log); whether hits were both fixed and added.

Shape of the hits, mechanical, counts only (no line of any child repo printed or read by eye):
inline script over `<SCRATCH>/estate-asof` and `/estate-now`, each hit classified by the first
line of the contiguous `>` block it sits in (first character after `>`: a symbol-class character
above U+2000 = "icon"; `**` or `[!` = "bold/alert"; a quote mark or `*`/`_` = "quote mark";
else "plain").
- as of the landing, 48 hits: by kind 38 non-iso-date (31 `day-month-year`, 5 slash, 2
  `month-day-year`), 10 relative-time-word. By block opening: plain 32, quote mark 12, bold/alert
  3, icon 1. Block length: min 2, median 42, max 112 lines. Unindented `>` lines read: 13,446.
  Hits already under an allow-marker: 0.
- now, 56 hits: 46 non-iso-date, 10 relative-time-word. plain 32, bold/alert 15, quote mark 6,
  icon 3. Block length median 80, max 140. Hits under an allow-marker: 0.
Reading, hedged: the classifier is a heuristic the tool's own docstring rejects as a gate, and a
plain-opening block can be a house callout. What it does show is that most hits are written-out
dates inside long quote blocks, and that an icon-led block (the house callout the note names)
holds 1 of 48. CANDIDATE (lens 1: is the report coverage, by the note's own test in § 3).

## 13. Probe P4 — the hook plane (LA5)

Fixture `<SCRATCH>/hookprobe`, a scratch git repo with one committed file, `q.md` under its
`docs`, holding the line `> old callout, due next week`.
`python3 <WORKTREE>/tools/floor.py --plane hook --root <fixture>` run from inside the fixture:
- (a) nothing staged -> rc 0; datescan prints `datescan advisory: 0 finding(s) — reported, not
  blocking.` and the coverage line's "scanned nothing"; board `✅ datescan    enforced`.
- (b) only a non-Markdown file staged -> rc 0; `datescan: none of the 1 staged file(s) is in the
  --staged scope (docs): nothing was scanned`; count line 0; board `✅ datescan    enforced`.
- (c) a second line `> new callout, due next month` staged -> rc 0; count line 1; the block lists
  `q.md:2` only; board `🟡 datescan    enforced  (🟡 1 advisory finding(s) — reported, not
  blocking)`.
Result: the count line prints on every hook run shape tried, zero included; never the 🔴
"printed none" line. LA5 confirmed for presence; damaged for spoofing (P7).

## 14. Smaller checks

- The softened repo (the one tree whose floor config declares datescan advisory), from the two
  estate result files: as of landing, plain run exit 1 with 67 blocking findings, `--warn` run
  exit 0, report-only 0; on its current commit 84 blocking, report-only 0. So P1's softened board
  line is not live in the estate at either point.
- `grep -n "advisory finding\|_read_advisory_count\|reported, not blocking" tools/floorfleet.py`
  -> 0 lines. The estate-wide board reads floor declarations, not run counts.
- `SECURITY.md:59-60` (scanner fixes reach a child's CI in the floor template's default
  configuration, which fetches the scanners at a floating ref) and `floor.py:952-955` (children
  do not vendor the tools; the hook resolves them from one atelier checkout): the grounds for
  reading the five repos' hooks and CI as having run the tier since landing. Read, not observed.
- The § 3 sample. `<SCRATCH>/main-bare-today.json` (written by the estate script for this repo
  only) holds the 193 bare "today" lines as of landing: 26 in unbarred paths, 167 in barred paths
  (session log, prior reviews, done-archive). The 26 were printed with 75 characters of context
  and read: 26 of 26 are the "currently" sense (e.g. "No repo needs an exclusion ruling ...",
  "Nothing ... answers ..."); two in SIGNING.md ("would the flip pass ...?", "a pass means ...
  at this HEAD") are the nearest to a point-in-time use and still not a dated-record claim. 0 of
  26 against the note's "one or two of 40". The 167 are NOT read in act 1.
- This repo's one indented `>` hit as of landing:
  `docs/roadmap/110-estate-duplication-exception-audit-mike/030-eight-children-carry-a-floor-block-that-predat.md:50`,
  a quote nested six columns under a list item; cue word plus the word for the current day. Read
  as a "currently" use: a false positive had it been reported. Shows the class exists (260 such
  lines here), not that it hides a slip here.
- V5 cross-references in the delta, each opened: `floor.advisory_count_rx` (`floor.py:1550`, the
  reader), `secretscan.advisory_count_line` (`secretscan.py:1880`, gives the always-print
  reason), README -> `test_datescan.BlockingSetPinned` (`test_datescan.py:628`), README and
  docstring -> `datescan.off-rules.design.md` (exists, unchanged since the delta:
  `git diff --stat 6fb8f78..HEAD` lists only `datescan.py` and `test_datescan.py`), note ->
  "module docstring, DSR1" (`datescan.py:56-76`). Note § 1 "All three answers are recorded on the
  item": barred, act 2.
- Read late (after candidates in sections 5 to 12 were logged): `CHANGELOG.md:2586-2608` (the
  leakscan tier's entry) and `tools/leakscan.off-rules.design.md:1-30`. Its § 1 says of the
  "leakscan first" answer that it was given before the principal had been shown an earlier
  ruling and "is not the authority for anything here". The datescan note § 1 builds its chain on
  that answer. CANDIDATE (V5; finished at reconcile).
- `tools/README.md:1757` (spellscan): "Exemptions mirror datescan (fenced/inline code,
  blockquotes, quote-flanked MENTION)"; `spellscan.py:664` still skips a `>` line whole. Stale
  mirror since the delta. Note.
- Lens 4 catalogue: OWASP ASVS 4.0.3, fetched from the project's public repository (V7 and V5
  pages; no project detail sent). V7.3.1 "Verify that all logging components appropriately encode
  data to prevent log injection" -> P7. V5.3.1 output encoding -> match printed via `repr`
  (`datescan.py:875`, `{f.match!r}`), path raw. V5.2.2 unstructured data bounded -> 8 KiB line cap
  (`_MAX_LINE_BYTES`), unchanged by the delta; the delta adds no pattern.
- `/security-review`: NOT RUN. Grounds: it reads the session's pending diff; the delta is landed;
  `git status --short` shows the sibling's removal pending, and the brief bars running it with
  the brief or sibling dirty.

## 15. Candidate findings -> ids, with the criterion that decides each

- DQ1 MODERATE. P8. Criterion: V1; lens 3; REVIEW.md "A narrowing is judged both ways" (the
  not-holding way is loud only when a test reds on it). Class: risk, silent kind.
- DQ2 MODERATE. Section 12. Criterion: lens 1; the note's own § 3 test and § 6 sentence;
  SECRETS.md on where advisory findings surface and whether they must be acknowledged.
- DQ3 minor. P1. Criterion: V1/V5 (floor.py's own comment on two notes spelled alike).
- DQ4 minor, security. P7. Criterion: ASVS V7.3.1; floor.py's stated reason is false for
  datescan's print order. Class: issue (shown by command).
- DQ5 minor. P6 + estate counts (1,599 indented `>` lines, 5 hits; 67 bare in-quote). V1/V5.
- DQ6 minor. P8 M4, M5. Lens 3.
- DQ7 minor. Section 14 (late read) + section 7 (posture choice's home). V5; open to act 2.
- DQ8 note. README mirror. V3.
- DQ9 note. Count-line wording, two homes at HEAD. V4; after the delta.
- DQ10 note. P3. Shared shape.
Not raised: the reorder (P2); exemptions (P2, tests); hook plane (P4); the 🔴 line (never
reached); later landings (diff read); unbounded findings list (not new in kind).
- P8, closing step: each surviving narrowing applied in memory to `<SCRATCH>/headcopy/tools/
  datescan.py` and its example line scanned: M1a, M1b, M1c, M1d, M11 -> blocking 0, report-only 1;
  M12, M13, M16, M17 -> blocking 0, report-only 0. So each line stops blocking under its mutation.

## 16. R5, the pre-check of the written text, and act 1 saved

- R5 `nice -n 10 python3 -m unittest discover -s tools`, from `<WORKTREE>`, run alone by this
  pass -> rc 0; `Ran 3737 tests in 2265.664s`, `OK`.
- Pre-check of what this pass writes. A scratch copy of the tree (`git archive HEAD` into
  `<SCRATCH>/precheck`) with the brief plus the drafted act 1, and this log as a second file
  beside it; each run as `python3 <copy>/tools/<scanner>.py --root <copy> <file>`:
  datescan, spellscan, leakscan, secretscan, conflictscan, linkscan, reviewscan, attribscan ->
  clean on both files. First pass of datescan over the log found 5 hits, all code spans this log
  had wrapped across two lines; the spans were reflowed onto one line each and it then read clean.
  pathscan (warn-only) -> 4 hits, all on the brief's own lines 40, 48 and 171 (paths the
  brief-writer named that do not exist at HEAD); none on text this pass wrote.
- Act 1 appended to the brief below a `---` divider; `Status:` line updated. Then, on the real
  file: the same blocking scanners read clean (below, in the reply to the orchestrator).
  `git -C <WORKTREE> status --short` -> ` D` the sibling (the orchestrator's), ` M` the brief.
  Nothing else in the worktree changed.
- Scratch: the two extracted estate trees, the tree copy, the three probe fixtures and the
  mutation copy were deleted at this point. Kept for act 2: the three tool copies, the scripts,
  the two count-only result files and this repo's list of bare current-day lines.
- `date -u` at save: 2026-11-29.

## 17. Act 2 — reconcile (2026-11-29 UTC), after the release

- Release received from the orchestrator. `git -C <WORKTREE> log --oneline -3` -> `26c1449e
  reviews 160/988: act 1 of the datescan blockquote cold pass` on top of `88bf6b8a`;
  `git show --stat --format='%h %s' 26c1449e` -> one file, the brief, 453 insertions, 3 deletions.
  Act 1 is committed; nothing of it is edited below.
- Opened now, in this order: `<HELD_COPY>` whole (53 lines: 5 re-run results, 2 prior records
  named, 7 seeded questions, 2 facts); the intent record `115/090` whole (166 lines); the queue
  pointer `160/988` whole; `git log -1 --format=%B 6fb8f78` (the landing commit's body);
  `docs/sessions/2026-11-03-0630-queue-run-4c65.md` lines 108-125 and 144-182 (the author's run
  record: the datescan landing and the decisions put to the principal);
  `docs/reviews/2026-10-17-1010-advisory-count-per-scanner-cold.md` lines 1-12, 300-335, 350-362,
  436-462 and its headings; `docs/roadmap/160-doctrine-review-owed/860-...` lines 40-56;
  `docs/reviews/2026-11-09-0207-leakscan-off-rules-cold.md` headings, lines 423-430, 505-511 and
  339-340; one grep line of `docs/reviews/2026-07-23-0618-datescan-s3-cold.md` (DSR1).

### The sibling's re-run results against this pass's

- test_datescan: sibling 96 tests at `b1f9499` (2026-11-09); here 100 at `88bf6b8a`. test_floor:
  187 then, 294 here. Full suite: 2,643 then (1,167 s), 3,737 here (2,266 s). All exit 0 both
  times; the growth is later landings.
- Sibling fact: this repo reports 0 advisory findings on `docs/`. Same here (R4), and 0 as of the
  landing commit too (section 11).
- Sibling fact: `test_floor.py` and `test_precommit.py` fail to import on the system Python 3.9.6.
  Not re-driven (the brief says use the first `python3` on PATH, 3.14.6; outside this delta).
  One extra line run: `/usr/bin/python3 --version` -> 3.9.6;
  `/usr/bin/python3 <WORKTREE>/tools/datescan.py --selftest` -> `selftest OK — datescan`. So the
  delta's own module runs on 3.9.

### Seeded questions, each against the evidence

1. Could a `>` line have blocked before (lazy continuation, `>` in a list, `>` after a fence
   closes)? P2's prefixes and contexts cover all three (`- > `, a line after a closed fence, a
   line under a quote); 0 discrepancies. P6: a lazy continuation line (no `>`) blocks, before
   and after. Answer: no. Confirms act 1 claim 2.
2. A fence inside a blockquote: how often does a quoted code sample's content reach the count?
   NEW MEASUREMENT (act 2): the two estate extractions re-made by the same script, then an inline
   script walking each tree's unindented `>` lines, toggling on a `>` line whose body opens a
   fence, counting report-only hits between the toggles. As of landing: 48 hits, 0 inside a
   blockquoted fence (17 such content lines exist). Now: 56 hits, 0 inside (9 lines). The
   extraction re-printed the same counts as act 1 (1, 2, 3, 14, 28; and 1, 2, 3, 20, 30). Trees
   deleted again afterwards. Answer: the case exists in the fleet and contributes nothing today.
3. `--warn`: double-print, and does the count read the right line? P1: each finding printed once
   (three in the blocking list, one in the report-only block); the reader takes the report-only
   count, 1. No double print. What that 1 means beside a softened state is DQ3.
4. Is `BlockingSetPinned` the whole blocking set or a sample? A sample: P8, DQ1. Converges.
5. Does a reflowed blockquote line count as added on the hook plane? NEW PROBE (act 2): scratch
   git repo, one committed callout line holding a relative-time phrase and a second quoted line
   holding a written-out date; the first line re-wrapped onto two lines and staged;
   `python3 <WORKTREE>/tools/datescan.py --staged --root <fixture> docs` -> rc 0,
   `datescan advisory: 1 finding(s)`, the hit listed at line 2 (the re-wrapped half that now holds
   the phrase); the untouched date line is not listed. Answer: yes, a reflow re-reports the hit
   on the moved line, report-only. Same mechanics as a blocking hit on the staged plane, which
   is a non-goal here (pass `160/998`). Fixture deleted.
6. Is "about 95% correct prose" stronger than a 40-line sample from one repository of 30?
   NEW READ (act 2), this repo only, on the 193 lines as of landing (now unbarred):
   - by store: reviews 119, sessions 42 plus the old one-file index 5, method 13, roadmap 11,
     decisions 2, done-archive 1.
   - a seeded draw of 40 from all 193 (`random.Random(988).sample`), read by eye: 6 are a
     calendar-day use (items 3, 4, 5, 33, 39, 40 of the draw: "... in-session ...", "fourth queue
     item ...", "... twice ...", "records from ... were relabelled", "adopted the board store
     ...", "against ...'s two ..."); 34 are the "currently" sense or a point-in-time state.
     The note says one or two of 40.
   - all 47 session-log lines read by eye: 11 clear calendar-day uses (lines 4, 10, 12, 13, 14,
     16, 23, 25, 36, 37, 44 of that listing), about 3 more arguable, the rest "currently".
   - with act 1's 0 of 26 in unbarred paths: the calendar-day share in this repo is nearer one
     in ten than one in thirty, and sits almost wholly in the session log, where it is about one
     in four.
   - the estate-wide statement (2,650 hits, "nearly all" the "currently" sense) rests on this one
     repository, which holds 193 of the 2,675. No child's lines were read by eye (private
     content), so the estate share is NOT re-driven; said so.
   CANDIDATE formed at reconcile (note): DQ11.
7. Does the authority reach datescan? The intent record: the 2026-10-16 question offered
   "leakscan first, datescan first, or not now" on an audit that ranked datescan second and named
   its two silent losses (a bare current-day word passes; every `>` line is exempt); the record
   then says datescan and harvestscan follow. The first answer was held because it was unbriefed
   on a ruling about leakscan alone. The 2026-11-03 question "asked whether the 2026-10-16
   'leakscan first' answer carries on to datescan and harvestscan or each needs its own go; the
   options were each its own go (recommended), carry on to datescan, or stop at leakscan"; the
   pick was "Carry on to datescan". The session record says the same and adds that it was not
   the recommended option. The question's full text is not in the repo; both records give it in
   summary. Answer: yes, on the record the answer names datescan. What it does not show is that
   the principal was told which of the two silent losses would be built; the recommended option
   he did not take is the one that would have put that to him.

### Findings against the author's account and the prior records

- DQ1: the commit body states the pin accurately ("pins the seventeen relative-time terms, the
  four ... cues, the four non-ISO shapes and the invalid ISO date, each blocking its fixture").
  The README, CHANGELOG, intent record and session record say "pins every check that blocked /
  blocks". The sibling pass on leakscan's tier formed LO7 (minor) on its pin, a different gap
  (a rule added later and withdrawn). Stands as written.
- DQ2: the leakscan sibling verdict, lines 339-340: "no acknowledgement; the count never reaches
  the fleet view". Converges, reached independently. The intent record's opening states the worry
  the tier answers as "that is how a scanner's output stops being read". Stands.
- DQ3: nothing in the sibling or the records bears on it beyond seeded question 3. Stands.
- DQ4: NOT NEW IN CLASS. `2026-10-17-1010-advisory-count-per-scanner-cold.md`, finding AV1
  (written 2026-10-18, rated MAJOR there): both then count-carriers print their advisory lines
  after the count line, the reader's stated reason is false, and a newline in a committed name
  forges a zero; probed on secretscan and licenscan, tree and hook planes. Board item `160/860`
  ends "Findings are the principal's to decide (rule 3); nothing was applied"; `grep -rn AV1
  docs/roadmap` finds no other item. At HEAD the reader is unchanged (`floor.py:1556-1561`). The
  datescan delta landed 16 days after AV1 with the same print order and a raw path, and its § 6
  residuals do not name it. So act 1's "whether their paths are raw was not probed" is answered
  for two of the three by AV1. Severity as written in act 1 (minor, for datescan's count) is the
  reviewer's own and is left; the class carries a MAJOR on record, undecided.
- DQ5, DQ6, DQ8, DQ9, DQ10: nothing in the sibling or the records bears on them. Stand.
- DQ7, first half: answered by the intent record (seeded 7 above). The two notes do not
  contradict on the record; the datescan note's sentence mirrors the question that was asked.
  What remains is a wording point. Second half: the untried hook-plane option IS on the roadmap
  item, in one clause ("which also names a hook-plane-only report of it as an untried option"),
  and the session record lists it under "Left for the next session ... both need the principal's
  go". The item's own open line reads "Still open here: harvestscan"; no ask for the bare-word
  option is open on the board (`grep -rn -i "hook.plane.only" docs/roadmap | grep -i today` and
  `grep -n -i "bare.\{0,3\}today" docs/roadmap/*/*.md | grep -i hook` -> no line outside the item's
  one clause). So: recorded, not asked.
- Commit body screened: no claim beyond the delta's own text; no finding.
- Sibling's prior record 1 (`2026-08-09-0825-e6b-advisory-e3-fingerprint-cold.md`): not opened
  beyond one grep line; AV1's text names its AB5 as the earlier form of the same hole.
- Overall after reconcile: PASS-WITH-FINDINGS, 0 MAJOR, 2 MODERATE, 5 minor, 4 notes (DQ11 added).
- Reconcile appended to the brief beneath act 1 (a script asserted the file equalled
  `git show HEAD:<brief>` before the append and still starts with it after: no act-1 line
  changed; `git diff` shows 0 removed lines in the body). `Status:` header line updated.
- Not done by the reviewer, by the orchestrator's instruction: the fold of the held copy and any
  deletion.
- Scratch at the end of act 2: the re-made estate trees and the reflow fixture are deleted; the
  rest of the pass's scratch folder is removed after the scanner check below.
- After the save: datescan, spellscan, leakscan, secretscan, conflictscan, linkscan, reviewscan,
  wrapscan and attribscan read clean on the brief in `<WORKTREE>`; datescan, spellscan, leakscan,
  secretscan, conflictscan and attribscan read clean on a scratch copy of this log.
  `git diff` against the act-1 commit removes only the four `Status:` header lines (replaced by
  five) and adds the reconcile; `git status --short` shows the brief modified and the sibling's
  removal, nothing else.
- The pass's scratch folder is deleted. End of log.
