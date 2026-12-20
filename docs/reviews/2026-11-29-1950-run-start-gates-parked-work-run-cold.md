# Cold review — a run's start gates, the parked mark, the asks backlog (withdrawn) and the rename to `work-run` (`160/1780`)

**Status: REVIEW RUN 2026-12-20 UTC, acts 1 and 2 written — Sound with findings
(PASS-WITH-FINDINGS): 0 MAJOR · 5 MODERATE · 10 minor · 4 notes (`SG1`–`SG19`). Every finding is
the principal's to decide (rule 3); nothing has been applied.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Reviewed in the 2026-12-20 drain by a Fable session (`claude-fable-5-2`), HEAD `84ded72b`.
**Board:** `docs/roadmap/160-doctrine-review-owed/1780-rule-4-cold-pass-queued-run-start-gates-parked-asks-work-run.md`

**Pass type:** doctrine and code cold pass, per `docs/method/REVIEW.md` rule 4. The principal's
session-open prompt (the brief every work run follows), two doctrine files, the board legend, and
two instruments every session runs at open and close (`ccopen`, `ccclose`) changed; the prompt and
the rules govern future agent behaviour, and the instruments' verdicts are read as "ready to start"
and "ready to close" (rule 3's definition).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**When:** the item records his pick of 2026-11-24, an answer to options a session wrote, not a
ruling, verbatim *"Next weekly drain (Recommended)"*. This is that drain.
**Size of this pass:** medium to large. Five content commits: about 820 lines of instrument, test,
design-note and manual change in `3e12a29c`, a further ~100 in `8fedad63`, ~40 in `577d3337` and a
withdrawal of ~210 lines in `85da9586`; about 60 lines of prompt and doctrine; a rename across 21
files in `dae1786d`. Budget the time.

## Spawn provenance

- **Authors of the work under review** (from the items' text, the commits' subjects and the session
  file each commit's stat names; no delta commit's message body or session log was read):
  principal-opened session `b95c0d98` (Opus 5.5, 2026-11-24 UTC) wrote the prompt, doctrine and
  legend edits and the rename (`dae1786d`), the re-check interval (`8fedad63`) and the one-question
  change (`577d3337`); its Sonnet worker wrote the instrument change (`3e12a29c`). Session
  `523be3be` (`atelier-e8`) wrote the withdrawal (`85da9586`, `180/250`) and widened this pass.
  Each queued or widened this pass and may neither brief nor take it.
- **Who wrote this brief:** an Opus 5.5 (`claude-opus-5-5`) subagent worker of headless
  brief-writer session `8a554ca5`, started 2026-11-29 under the principal's review drain. Neither
  the worker nor `8a554ca5` wrote any of the delta. **Off-tier for review, disclosed: the worker
  forms no finding and writes no severity**, ran no review, used no Fable model, and stops after
  writing.
- **Barred from running or orchestrating this pass:** `b95c0d98` and its worker, `523be3be`, and
  everything any of them started or instructed; `8a554ca5` and its workers, this brief's writer
  among them (whoever writes a brief does not run it).
- **Contact, disclosed (rule 4):** the worker's only instructions came from `8a554ca5`: the item
  numbers, the brief-writing method, the header shape, the landing steps and one later message
  correcting the provenance wording. They carried no framing of the delta. The worker had no
  contact with any author session.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records only
  if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and the
  verdict, with its spawn prompt, barred-set choice and release message in the verdict's provenance.
- ⚠️ **Brief-writer's exposure, disclosed:** its launch prompt; item `160/1780` whole (**it carries
  the author's "what to test hardest" questions**); the intent records `180/220`, `180/230` and the
  first 60 lines of `180/250` (**they carry the principal's words in full, the authors' account of
  each build step, its corrections and its first-run results**); `REVIEW.md` whole;
  `skills/review/brief.md` whole; the brief parts of two earlier briefs for house form; the stats of
  the five content commits; at HEAD, `session-open-prompt.md` lines 1-20, 55-62 and 95-102,
  `CONCURRENCY.md` lines 1380-1412, `COMMUNICATION.md` lines 389-440, `roadmap/README.md` lines
  40-50 and `instruments/ccopen` lines 50-66; a `git grep` for the old command names; commit
  subjects through `git log`. It did not read the instruments' diffs in full, any delta commit's
  body, any prior verdict or any session log. Its harness also loaded user-level and repo
  instruction files, which hold private context this brief does not carry. Everything evaluative it
  formed is in the held sibling.

## The acceptance test

The prompt is the principal's text and changes only on his say-so; every other surface is judged
against his words. Those the delta quotes at HEAD (reading them is not barred) are in
`CONCURRENCY.md` § *Orchestrated queue runs* (the quiet-machine bullet: his intention for the gate
and his re-check-interval words) and `COMMUNICATION.md` § *When to ask* (parking is his decision).
His other words on the items (the commission, his picks, his corrections, the one-question change,
the withdrawal) are in the intent records, barred until phase 2; at reconcile, test each prompt edit
against them: it says what his picks and his own words approved, and no more. Before then, judge
the prompt against the doctrine it must agree with and against itself.

Judge also against: `COMMUNICATION.md` (asking rules; an answer to options is not a ruling),
`CONCURRENCY.md` (claims, worktrees, the orchestrated run), `RECORD.md` (close discipline),
`ECONOMICS.md` (machine load as a resource), and the instruments' own manuals and design notes.

## What the work is

Five content commits on `main`, UTC, 2026-11-24 (the item's delta is every commit citing
`180/220` or `180/230` since `69dbeb3b`, widened by `180/250`'s withdrawal):

- **`dae1786d`** (01:36) — `session-open: ask at start or end, skip parked work, wait for a quiet
  machine; rename to work-run`. The prompt, `COMMUNICATION.md`, `CONCURRENCY.md`,
  `docs/roadmap/README.md` (the `💤 PARKED` legend), the rename across the plugin manifests,
  `README.md`, `PROPAGATION.md`, `docs/method/README.md`, the session-open README, the menu, the
  onramp skill, `quotescan`'s docstring, `tools/test_templates.py`, the skill move and the test
  rename to `tools/test_work_run_single_source.py`.
- **`3e12a29c`** (01:51) — `instruments: ccopen reads machine load and parked asks; ccclose lists the
  oldest asks`. `instruments/ccopen`, `ccclose`, their tests, design notes and manuals.
- **`8fedad63`** (03:49) — `ccopen: the re-check interval is a variable, and a dip is still busy`.
  `ccopen`, its test, design note and manual; `CONCURRENCY.md`; the prompt.
- **`577d3337`** (05:05) — `ccclose, prompt: the close puts one old question, from this repo`.
  `ccclose`, its test, design note and manual; `COMMUNICATION.md`; the prompt.
- **`85da9586`** (10:32) — `close: no old questions at a session's close (180/250)`. Withdraws the
  oldest-asks round: the prompt's close step, `COMMUNICATION.md`, `ccclose` check 16, `ccopen` and
  its manual.

The other commits citing those items in the range are board or session-log commits (`32b9285a`,
`727b6557`, `72b074ad`, `222aaf8c`, `af6c0d66`, `c7a0357a`, `0ea63efb`, `1346dc64`, `70c5c4ad`,
`7e874668`), barred until phase 2.

**Review the oldest-asks round as it now stands: withdrawn** (the item's widening). Its code, in
`3e12a29c` and `577d3337`, is in scope as what was withdrawn: did `85da9586` take it all out, and
leave nothing that still reads or writes it?

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor 85da9586 HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit 3e12a29c --path instruments
python3 tools/coldsweep.py --root . --commit dae1786d --path docs/method --path .claude-plugin \
  --path README.md --path instruments --path skills --path tools --path docs/roadmap/README.md
```

Repeat for `8fedad63`, `577d3337` and `85da9586` with `--path docs/method --path instruments`.
`docs/roadmap/README.md` is the delta (the legend), so it is named with `--path`; disclose that you
read it. Plain `git show` is barred: in its default format it prints the message body (the author's
account) before the diff, and reading is atomic (rule 1). The commits also touch the intent records
and a session log, barred until phase 2, so always pass `--path`.

**Commits since, on these paths.** `git log --oneline 85da9586..HEAD -- instruments/ccopen
instruments/ccclose docs/method/session-open/session-open-prompt.md docs/method/COMMUNICATION.md
docs/roadmap/README.md` listed five at `78bf586e`, among them `bfa38582` (the prompt names
`/atelier:work run`, `450/020`) and `10b32435` (the subject-action overhaul that retired the
`work-run` skill name for `skills/work/`; its own pass is `160/1790`), and later `ccopen`/`ccclose`
changes (`f0661fd6`, `1de3ef1f`, `9e42ddcb`) that are other passes'. Judge the delta as it stands at
your HEAD; attribute each line you question to the commit that wrote it (`git blame`, `git log
-L`), and say in your scope line which later commits you met. Pin your HEAD in the verdict.

## Why it earns a review

- **A run that never starts, or starts into a flooded machine.** The load gate reads busy when it
  is not (so an unattended run waits four hours for nothing), or quiet when it is not (so a run
  floods the machine the principal asked it to spare). Its threshold is stated as a principle, not
  a measurement; whether that is honest, and whether the gate blocks only the start, is the point.
- **Work he answered treated as still waiting, or work waiting on him re-asked.** "Changed since
  parked" misses an answer he gave (a park woken late is a re-ask; one never woken is lost work), or
  wakes a park on a change that is not his answer.
- **A session that infers a park.** He corrected this twice, once as "dangerous". Any surface
  (doctrine, legend, instrument) that lets a session write or infer `💤 PARKED` on its own reading
  is the worst failure here.
- **A close that cannot finish**, because a withdrawn check still reds, or an ask round he withdrew
  still fires somewhere.
- **A dead command name on a live surface**, so a session follows a pointer to nothing; or a record
  rewritten by the rename.

## Scope and non-goals

The widest the work admits: his words, the decisions, the prompt, the doctrine, the legend, both
instruments (code, tests, design notes, manuals), the rename's sweep, and real-world behaviour
(`ccopen` and `ccclose` exercised live, read-only). Anything not named a non-goal is in scope; a
non-goal that fences off the risk is a finding.

**Non-goals:** `180/250` (a), a different plan for stale asks, which is unbuilt and his to choose;
`450/020`'s overhaul and its pass `160/1790`, except where it changed, undid or contradicted a line
this delta wrote; the later `ccopen`/`ccclose` commits named above, likewise.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, first. Is the load
   average the right signal for "other sessions are working hard" (memory, I/O, a single hot
   process)? Is the core count the right threshold, and is calling it "a principle, not a
   measurement" a ground or an evasion? Is a board mark the right way to record "he said not now",
   when he forbade sessions from inferring it?
2. **Correctness & quality.** `ccopen`'s load read, quiet/busy rule and environment overrides against
   its manual, design note, `CONCURRENCY.md` and the prompt; its parked read ("which parks changed")
   against the legend's definition of a change; `ccclose`'s withdrawal complete. Tests that would stay
   green on a broken read: mutate a scratch copy.
3. **Completeness / harvest.** Every surface that states the gate, the park or the ask timing (V3):
   the prompt, `CONCURRENCY.md`, `COMMUNICATION.md`, the legend, `skills/work/`, the dispatch
   skeleton, the child templates, the manuals. One home each (V4). The rename: every live surface
   swept, no record touched.
4. **Security & privacy**, mandatory. Code altitude: both instruments read other sessions' state and
   environment variables (`CCOPEN_MAX_LOAD`, `CCOPEN_RECHECK_MIN`); check parsing of a hostile or
   malformed value (non-numeric, negative, huge), and anything read from the board or the
   transcript store that reaches a shell or a printed record, against an open catalogue (OWASP ASVS
   V5 input validation). Design altitude: `ccopen` prints counts and titles of asks waiting on the
   principal into a session's opening; in a public repo, what could that print? `/security-review`
   reads the session's pending diff, not this landed delta: aim it at the instruments only by
   reproducing the diff in a scratch clone with a clean tree, never with this brief or its sibling
   dirty; otherwise discharge it in one line with grounds and do the code read by hand. A clean pass
   over Markdown is definitionally empty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Each is a claim to damage with a probe or confirm by re-driving, never by reasoning alone.

- **A1.** The gate blocks only the start of a run, nowhere else. Probe: find every reader of
  `ccopen`'s load verdict and every doctrine sentence that names it.
- **A2.** "Quiet only when both the 5- and 15-minute averages are under the threshold" is what the
  code does, and the manual, design note, `CONCURRENCY.md` and the prompt all say the same. Probe:
  drive `readLoad` (or the CLI) with constructed averages either side of the threshold.
- **A3.** A park is written only on his words, and `ccopen`'s "changed since parked" read wakes it
  on exactly the changes the legend lists. Probe: scratch boards with a park line and each kind of
  change (his answer added, a cited item edited, the file touched by an unrelated edit).
- **A4.** After `85da9586`, nothing on a live surface still asks, lists or checks old questions at
  close. Probe: `git grep` the withdrawn wording and check numbers; run `ccclose` live.
- **A5.** The rename left no live surface naming `/atelier:queue-run` as a command and touched no
  record. Probe: `git grep -n -E "queue-run|work-run"` at your HEAD, excluding records, and sort each
  hit into concept name, record, or live command.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once at HEAD `78bf586e`, 2026-11-29 UTC, from
the worktree root, niced and single-process. Read exit codes explicitly; check `uptime` first: the
machine was very loaded when these ran (load averages 114, 108, 76 on 12 cores), so give the node
suites a long timeout.

```
for c in dae1786d 3e12a29c 8fedad63 577d3337 85da9586; do
  git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
nice -n 10 node --test instruments/ccopen.test.js
nice -n 10 node --test instruments/ccclose.test.js
mandoc -T lint -W style instruments/man/ccopen.1 instruments/man/ccclose.1; echo "exit=$?"
cd tools && nice -n 10 python3 -m unittest test_work_run_single_source; cd ..
cd tools && nice -n 10 python3 -m unittest test_templates; cd ..
```

Observed at `78bf586e`: every ancestor check exit 0; `ccopen.test.js` 50 tests, 50 pass, 0 fail
(244 s); `ccclose.test.js` 165 tests, 165 pass, 0 fail (466 s); `mandoc` lint of both manuals exit
0, no output; `test_work_run_single_source` 13 tests, OK; `test_templates` 58 tests, OK. The first
attempt at the node suites, under load averages over 300, was cut at a 10-minute background limit
before `ccclose` finished; these figures are from a second run, one suite at a time, after other
workers' copies in the same worktree had ended. Before any heavy suite, check `pgrep -fl 'node
--test'` for a copy already running from your worktree and wait for it.

**Live behaviour, read-only.** From your worktree: `instruments/ccopen` (record the machine-load
read and its verdict, the counts on the waiting-on-him read, nothing that names an item barred to
you) and `CCOPEN_MAX_LOAD=1 instruments/ccopen` and `CCOPEN_MAX_LOAD=999 instruments/ccopen` to see
both sides of the gate. `instruments/ccclose --help` for its check list: confirm check 16 is gone.
Re-derive the 🎯 count at your HEAD. The brief-writer ran the three `ccopen` lines and `--help`
once at `78bf586e`, 2026-11-29 ~20:15 UTC, on a working tree dirty with this drain's item edits:
each `ccopen` exited 1 (a recover-first read on residue unrelated to this delta); machine load read
busy at the core-count threshold (12.00, load 14.4/33.9/83.7) and at `CCOPEN_MAX_LOAD=1`, quiet at
`CCOPEN_MAX_LOAD=999`; the waiting-on-the-principal read gave 104 open asks, 0 parked, 0 changed
since parked. `ccclose --help` printed no check-16 or oldest-asks wording.

## House rules for the pass

- **Live systems:** read-only. No push, no write to GitHub, no network service changed. A check that
  needs a write is marked NOT RUN, with why. Never write a `💤 PARKED` line, even in a probe, outside
  a scratch copy.
- Never print a secret or any personal data. This repo is PUBLIC: quote no private repo name, host,
  path or client; other sessions' transcripts are read only through the instruments, counts only.
- Name your own review worktree in the verdict; it is read-only to you except for THIS file. Other
  sessions may be live: touch nothing outside your worktree and scratchpad. Probes use scratch copies
  and scratch boards under your scratchpad, deleted when you finish.
- One heavy process at a time, foreground, niced, with a long timeout. Run instruments as
  `instruments/<x>` from your worktree, never by bare name from `PATH`.
- **Rule 3 and rule 4:** the delta is self-authored doctrine, instruments included. Every finding is
  the principal's to decide: record all, apply nothing. Counsel per finding is welcome, labelled as
  counsel and kept beneath the finding. The prompt is his text: counsel on it says what he might
  change, never a rewrite.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at 100 columns or fewer; NZ English.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (atelier's
`CLAUDE.md` step 4); the log is on rule 2's barred list. If you met any of it, disclose what.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, opened only after the reviewer's phase-1 findings are committed -->

Barred until phase 2 (rule 2): `docs/sessions/` (the authoring sessions' files among them), every
prior verdict in `docs/reviews/`, every item under `docs/roadmap/160-doctrine-review-owed/` beyond
its title, each delta commit's message body, the board and session-log commits named above, and:

- **The intent records**, which carry the principal's words in full and the authors' account:
  - `docs/roadmap/180-orchestrated-queue-runs-from-hand-carrie/220-a-run-waits-for-a-quiet-machine-and-skips-what-waits-on-him.md`
  - `docs/roadmap/180-orchestrated-queue-runs-from-hand-carrie/230-rename-queue-run-to-work-run.md`
  - `docs/roadmap/180-orchestrated-queue-runs-from-hand-carrie/250-the-close-s-oldest-question-step-is-rejected.md`
- **The held sibling** (attack angles and seeded questions, by count: 9 questions, 3 facts), which
  the orchestrator held outside the tree and released after act 1 was committed; it is now folded
  in below the verdict, under *Deferred sibling, folded below the verdict*.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/180-orchestrated-queue-runs-from-hand-carrie/220-a-run-waits-for-a-quiet-machine-and-skips-what-waits-on-him.md \
  --also-exclude docs/roadmap/180-orchestrated-queue-runs-from-hand-carrie/230-rename-queue-run-to-work-run.md \
  --also-exclude docs/roadmap/180-orchestrated-queue-runs-from-hand-carrie/250-the-close-s-oldest-question-step-is-rejected.md \
  "PARKED|CCOPEN_MAX_LOAD|CCOPEN_RECHECK_MIN|quiet machine|oldest ask|queue-run|work-run"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A5 and the
re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you
were spawned, your tier, any orchestrator, what you read, the UTC day); your method record, per
`REVIEW.md` § *The lifecycle* (what you examined, in what order, for which lens; every check with its
exact command or file and line and what it returned; every finding and non-finding with its evidence
and the criterion that decides it); per-lens answers; V1–V7 each answered or discharged with
grounds; a per-commit ledger (read body-free yes/no, findings by id); findings with stable IDs
(prefix `SG`: `SG1`, `SG2`, …), each with a severity (MAJOR / MODERATE / minor / note) and a class
(issue or risk; `REVIEW.md` § *When a finding is fixed before use*); an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts; a re-run ledger; a follow-up checklist. Then STOP: act 1
is committed, unrevised, **before** the sibling is opened.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the delta commits' bodies;
append `### Reconcile` beneath your verdict, with notes against the sibling's questions, the item's
"what to test hardest" list and the authors' account, each prompt edit tested against his words,
any finding formed at reconcile marked as such, and the overall line restated. Never revise act-1
text. Then fold the sibling in below the reconcile and delete the held copy.

---

# Verdict — act 1 (cold, sibling unopened)

**Sound with findings** (the brief's word: **PASS-WITH-FINDINGS**) — 0 MAJOR · 5 MODERATE ·
8 minor · 3 notes (16 findings, `SG1`–`SG16`). Verdict written 2026-12-20 UTC.

In one paragraph: the start gate does what its four surfaces say, the oldest-asks round is fully
out of the code and the close, and the rename left no dead command and rewrote no record. The
weak part is the parked mark. Its change read can miss the principal's answer without a sign
(`SG1`), a park written in the board's ordinary line shapes is not read at all (`SG2`), an unpark
has no written form (`SG3`), and the manual still teaches the definition he corrected (`SG5`). No
park has ever been written on this board (`SG14`), so none of that has bitten; `SG1`, `SG2` and
`SG5` are the ones to settle before the first park is.

## Provenance (V7)

- **Reviewer:** Fable, the principal-named review tier, model id `claude-fable-5-2`, checked at
  selection. A fresh session started for this pass alone.
- **Spawned by** a headless orchestrator session (Opus 5.5), itself started by drain session
  `ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3` (Opus 5.5). Both are rule-4 off-tier orchestrators: they
  hold the context partition and commit the records, form no finding and write no severity.
  Neither wrote the brief or the delta. I was not started or instructed by `b95c0d98` or its
  worker, by `523be3be`, by anything they started, or by brief-writer `8a554ca5` or its workers.
- **Order:** the principal's weekly drain order of 2026-12-20, about 10:30 UTC, verbatim: *"Start
  with one review at a time for now but we will ramp that up shortly I think"*.
- **Orchestrator's spawn facts, as given to me:** the board claim is commit `84ded72b` on `main`;
  the barred set is the brief's list, unchanged; the act-2 release message is quoted at the fold.
- **The spawn prompt, in summary:** where to work (this worktree, this brief, `REVIEW.md` for the
  verdict shape, the session-log step skipped); one deviation from the brief (the orchestrator, not
  the reviewer, folds the sibling in and deletes the held copy); the provenance above; the
  partition (the sibling held outside the repo, released by message after act 1 is committed);
  what I may write (this file, and a private review log opened at the fold); what I must not do
  (no git write, live systems read-only, one niced suite at a time, no private name in a public
  file); how to finish. It carried no account of the delta, no hypothesis and no finding.
- **Review worktree:** `atelier-160-1780-1141`, a detached checkout. **HEAD pinned: `84ded72b`.**
  Read-only to me except this file; `git status --porcelain` was empty before this verdict.
- **UTC day:** 2026-12-20 (`date -u`), 11:44Z to about 12:30Z.

### What I read, and what I did not

- This brief whole. `REVIEW.md` lines 446-668 and 801-890. The session-log step of the read order
  was skipped.
- Each of the five content commits body-free through `tools/coldsweep.py --commit` (subject, stat,
  diff; never the body). `docs/roadmap/README.md` (the legend, an author-written board file) was
  read as the brief directs.
- **Departure, disclosed.** `git log` on the delta's paths showed two more doctrine commits in the
  range, `222aaf8c` and `3386186c` (`SG16`). The brief bars `222aaf8c` as a board commit. `git
  blame` puts the park text at HEAD on `3386186c`, so I read both commits' `docs/method` and
  legend hunks, body-free, through `coldsweep`, which left their intent-record and session-file
  hunks out. The removed lines of `3386186c` quote an earlier correction of the principal's (that
  no session should mark work parked at all); I met his words there, not in a barred record.
- **Barred material met, by name only.** One hand-written `grep -l` (the A1 probe) listed the
  names of some session files, review briefs and board items, the three intent records among
  them; no line of them was printed. The brief's `coldsweep` tree sweep printed hit lines from
  other board items (records); I used them only to sort A5. `pathscan`'s tree-wide run printed one
  finding line from item `160/1780` (a path on its line 18). Nothing else of the barred set was
  opened: no session file, no prior verdict, no commit body, no intent record, not the sibling.
- **Later commits met on the delta's paths** (subjects only, through `git log`): `bfa38582`,
  `10b32435`, `f0661fd6`, `149966bd`, `fb3b7dc5`, `fe581458`, `8124b8db`, `d2c1b83f`, `58b79a54`,
  `71414d39`, `93afa05e`, `7f04db9b` and their merges on `ccopen`, the prompt, `COMMUNICATION.md`
  and the legend; on `ccclose` also `1de3ef1f`, `9e42ddcb`, `3b41d60a`, `36d5a588`, `cff1ec94`,
  `afd5cb11`, `1168c39a`, `6a6e13e0`, `5b6ad179`, `6a8f724d`, `712928fb`, `da7c3036`. Of these
  only `d2c1b83f` changed a line of this delta's subject (`SG7`).

## Method

Order of work, each step for the lens or assumption named. Every command ran from the worktree
root; the review log (opened at the fold) holds each one with its output.

1. **Floor and tree.** Ancestor checks; body-free reads of the five commits; `git log` and `git
   blame` on the delta's paths to attribute every line I question.
2. **Lens 3, V3, V4, A4, A5.** The brief's `coldsweep` tree sweep (204 hits over 948 files);
   targeted sweeps for the withdrawn wording, the legend's mirror copies, the verb "park", the word
   "unpark", the old re-check wording and the old ask-timing wording.
3. **Lens 2, A2, lens 4.** A scratch script calling `readLoad` from the worktree's `ccopen` with
   constructed averages, hostile environment values and machine readings.
4. **Lens 2, A3.** A scratch script building scratch git repos with per-item boards and calling
   `board`, `boardWaiting`, `parkChanges` and `parkOf` from the worktree's `ccclose`: ten change
   cases and thirteen line shapes. No `💤 PARKED` line was written outside those scratch repos.
5. **A1.** A grep for every reader of the load verdict and every writer of the mark.
6. **Re-run list** (ledger below), then **live reads**: `ccopen --no-fetch --json` three ways, and
   `ccclose --help` and `ccclose --json`, with fields allowlisted before printing.
7. **Mutation.** Ten one-line mutations on a scratch copy of `instruments/` and `tools/`, each run
   against the `load:` or `waiting:` tests by `node --test --test-name-pattern`.
8. **Floor scanners** at HEAD: `stampscan`, `blockscan`, `pointerscan` exit 0; `pathscan` exit 1
   with 106 tree-wide findings, none on a file of this delta; `checklist.py` for the assembled
   list.

**Left out, and why.** `/security-review` (V6): discharged, it reads a session's pending diff and
this worktree must stay clean; the code read was done by hand (lens 4). `quotescan`: NOT RUN, it
scans commit messages, whose bodies are barred. `ccopen` with its fetch: NOT RUN live (`--no-fetch`
used), because a fetch writes the shared remote-tracking refs and I was told to make no git
write; the fetch path is covered by the suite. An idle-machine baseline for the load threshold:
NOT RUN, the machine was never idle during the pass (`SG15`). Quote fidelity of the principal's
words in the doctrine: not checkable in act 1 (the records are barred); carried to reconcile.
`ccclose.test.js` ran detached, not in the foreground, because the harness cuts a foreground
command at ten minutes; it was still the only heavy process. One tool call was refused (a
foreground `sleep` to wait on that suite); I waited on the suite's exit line instead.

## Re-run ledger (V2)

Results at `84ded72b`, 2026-12-20 UTC; the brief's figure at `78bf586e` follows each in brackets.

- Five ancestor checks: all exit 0 [all exit 0].
- `nice -n 10 node --test instruments/ccopen.test.js`: exit 0 · 69 tests, 69 pass, 0 fail ·
  476 s [50 pass].
- `nice -n 10 node --test instruments/ccclose.test.js`: exit 0 · 198 tests, 198 pass, 0 fail ·
  658 s [165 pass].
- `mandoc -T lint -W style` on both manuals: exit 0, no output [the same].
- `python3 -m unittest test_work_run_single_source`: exit 0 · 13 tests OK [13 OK].
- `python3 -m unittest test_templates`: exit 0 · 71 tests OK [58 OK].
- `instruments/ccopen --no-fetch --json`: exit 1, a recover-first on residue unrelated to the
  delta. Machine load **busy**: 5m 20.80, 15m 23.26 on 12 cores, threshold 12.00 from the core
  count, memory 64% free. Asks: 288 open items, 116 🎯, 0 parked, 0 changed
  [busy; 104 🎯, 0 parked].
- `CCOPEN_MAX_LOAD=1 instruments/ccopen --no-fetch --json`: busy, threshold 1.00 from
  `$CCOPEN_MAX_LOAD` [busy].
- `CCOPEN_MAX_LOAD=999 instruments/ccopen --no-fetch --json`: **quiet**, threshold 999.00
  [quiet].
- `instruments/ccclose --help`: exit 0; no check-16, oldest-asks or chipping wording [none].
- `instruments/ccclose --json`, live on this session: 16 checks listed, none an asks check; it
  ends with a verdict (exit 1 on this session's own state: no session file, a subagent still
  running) [not run by the brief-writer].
- 🎯 count re-derived by `git grep` on the open state lines at HEAD: 116, equal to `ccopen`'s
  [104].

The higher test counts are later commits' tests. `uptime` before the suites: 11.08 17.20 22.94.

## The assumptions

My own, named first, then the brief's.

- **Own 1: the commit list is the delta.** Refuted: two doctrine commits are missing from it
  (`SG16`).
- **Own 2: "the commit that parked it" can be found from the file's history.** Refuted for three
  ordinary edits (`SG1`).
- **Own 3: a session that is told to park an item will write a line the parser reads.** Refuted
  for the board's ordinary line shapes (`SG2`).
- **Own 4: the load average tells "other sessions are working hard" from everything else.**
  Unsettled; the instrument's manual says it cannot (`SG15`).
- **A1 holds.** The load verdict's only readers are `ccopen` itself, its test, design note and
  manual, the prompt (lines 9-13) and `CONCURRENCY.md` (1427-1442); `skills/work/plan.md:45` names
  the wait in words. No instrument, skill or hook acts on it, and busy is a ⚠️ at exit 0, so it
  blocks nothing but the start a session chooses to hold.
- **A2 holds.** 5m 11.99 / 15m 11.99 → quiet; 12.00 / 11.99 → busy; 11.99 / 12.00 → busy; a
  1-minute burst of 500 alone → quiet. The manual, the design note, `CONCURRENCY.md` 1428-1429 and
  the prompt say the same. Mutations `M1` (both needed) and `M2` (`>` for `>=`) are killed.
- **A3 holds in part.** No tool writes the mark and both doctrine homes forbid a session's own
  park. The change read does **not** wake on exactly what the legend lists: it over-wakes
  (`SG11`) and, worse, under-wakes (`SG1`).
- **A4 holds, with one residue.** The four names the round added to `ccclose` (`itemAges`,
  `ageWords`, `OLDEST_N`, `checkOldestAsks`) are gone; the prompt's close step says "This
  session's questions only"; `ccclose --help` and its live check list carry no asks check; the
  design table keeps row 16 struck through and number 17 follows it. Residue: `SG6`.
- **A5 holds.** No live surface names `/atelier:queue-run` or `/atelier:work-run`; the command is
  `/atelier:work run` and `tools/test_subject_skills.py` lists both old names as retired. Other
  hits are the concept ("queue-run rhythm", "queue-run pattern", the section title *Orchestrated
  queue runs*) or records (session-file names, the changelog, censuses, board items).
  `dae1786d` touched 22 files; none is a session file, changelog entry or decision record.

## Per-lens answers

1. **Approach.** The load average against the core count is a fair first signal and the doctrine
   labels it honestly as a principle, not a measurement. It is also unmeasured: nobody has shown
   what it reads on this machine with sessions open and idle (`SG15`). A board mark is a workable
   record of "he said park this" **only** if a session writes it in the one shape the parser
   reads and only on his word; the first is unguarded (`SG2`) and the second is contradicted on
   the manual (`SG5`). The mark has had no use (`SG14`).
2. **Correctness.** Gate: sound, with a silent test seam (`SG8`), loose value parsing (`SG9`) and
   a doctrine bullet a later commit outran (`SG7`). Parked read: `SG1`, `SG2`, `SG3`, `SG11`.
   Withdrawal: complete in code (`SG6` apart). Tests: 7 of 10 mutations killed (`SG10`).
3. **Completeness.** The gate, the ask timing and the withdrawal are swept to every mirror I
   could find. The park is not: the manual and the parser's comment (`SG5`), the child board
   template (`SG13`). The correction commits swept two files of at least five.
4. **Security and privacy.** No value from the environment, the board or git reaches a shell:
   every child process is `spawnSync` with an argument array, paths after `--`. Nothing is
   written. `ccopen` prints ids, titles and (in JSON) park words from the repo's own pushed
   board, so in a public repo it prints what is already public, and in a private one it prints to
   the session only. Findings: `SG8`, `SG9`. `/security-review` discharged above.

## Findings

Each is the principal's to decide (rule 3). Counsel is labelled and sits beneath its finding.

### SG1 — MODERATE · issue (silent) — the change read can miss his answer

`parkChanges` takes "the commit that parked it" to be the newest commit whose diff of the file has
`💤 PARKED` on any added or removed line (`instruments/ccclose:1541`, `git log -1 -G`). So a later
commit that touches such a line becomes the park, and everything before it stops counting.
Scratch-board probes, each a park followed by his answer:

| Case | Read |
| --- | --- |
| answer on a new line | changed (sound) |
| answer on a new line that names the mark ("the 💤 PARKED line above is spent") | **0 changed** |
| answer appended to the park line itself | **0 changed** |
| answer, then the item file or its section folder renamed | **0 changed**, 0 unplaced |

The manual's limits section says a renumbered item "reads as unplaced"; it reads as freshly
parked. Decided by: the legend (`docs/roadmap/README.md:49-51`, a park is skipped "until … its
file … changes after the park; `ccopen` lists those"); V1 for the manual's claim; the brief's
second risk (a park never woken is lost work). An issue, because the constructed case shows it,
and of the silent kind: the line reads "0 changed since parked". No live instance: no park exists,
and the board has had no rename since 2026-11-24. The suite's "a re-park resets what counts as
changed" test pins the mechanism; no test covers these cases.
*Counsel:* find the park commit from the newest park line's own text (its date and words), not
from any line that names the mark; and treat a renamed file as changed or unplaced.

### SG2 — MODERATE · issue (silent) — a park in an ordinary line shape is not a park

`PARKED_LINE` (`instruments/ccclose:1395`) needs the mark to begin the line after spaces or tabs.
Through `parkOf`: an indented or column-0 line is a park; a list bullet (`- 💤 PARKED …`), bold, a
blockquote, a colon after `PARKED`, the date in angle brackets as the legend prints it, and the
state line are all **no park**, and `ccopen` then counts the item as not parked with no warning.
A line with no words after the date, and an impossible date (month 13, day 45), **are** parks. The
legend says only "a line in the item's text" and `COMMUNICATION.md:433-434` "a `💤 PARKED <date>`
line on the item"; only the manual says "beginning". `ccclose.test.js:3806` asserts the bullet
form is not a park, so this is by design, and the design is not in the doctrine. No scanner reads
the mark. Decided by: his reason for the rule (`COMMUNICATION.md:445-449`): a park that is not
read is re-asked. An issue by constructed case, silent.
*Counsel:* state the line shape in the legend, and have `ccopen` (or `pointerscan`) flag an open
item that carries the mark in a shape it did not read, and a park with no quoted words.

### SG3 — MODERATE · risk — an unpark has no written form, and a changed park never clears

The legend and `COMMUNICATION.md:435` both say "until he unparks it". No surface says what a
session writes when he does (`coldsweep "unpark"`: those two lines only), and the parser has no
unpark to read: an open item stays parked while a parsed park line stands. Then either the
recording commit names the mark and the park reads unchanged (`SG1`), or it does not and the item
is listed as "changed since parked" at every later open: probe b2 shows a changed park still
listed after further commits, with no way for a session to clear it short of his new park or an
edit to the park line. Over time the ⚠️ becomes wallpaper. A risk: no park exists yet.
*Counsel:* give the unpark a form the parser reads (a dated line, or striking the park line,
which the parser already ignores), and say when a seen change stops being listed.

### SG4 — MODERATE · risk — the prompt's skip bullet predates his corrections

Prompt lines 57-60 (`dae1786d`, untouched since): skip anything "I've said I'm undecided on or not
doing right now" unless something changed, ending "Don't re-ask what I've parked". That sentence's
only antecedent is the past answers just named, which is the reading `COMMUNICATION.md:437-440`
and the legend (`3386186c`) forbid: a past "not now" is never a park, "stays an answer", and "a
session still reads it before putting the question again". The bullet writes no mark, so it does
not instruct the worst failure; but with no time bound it has a session leave a months-old "not
right now" alone for good, which is close to what he called out, while the doctrine lets the
question be put again after reading. V5. A risk: no instance shown. It is his text, so this is
for him, and reconcile tests it against his words.
*Counsel:* he may want the last sentence to say whether "parked" there means the mark only.

### SG5 — MODERATE · issue — the corrected-away definition survives on the instrument's surfaces

`instruments/man/ccopen.1:285-287` defines a parked item as one where "the principal was asked
and said not now, undecided or hold". `instruments/ccclose:1356-1358` calls the mark "the mark
for 'he was asked and said not now'". Both are `3e12a29c`'s. The legend now says the mark is
written only when he says to park the item and "never from his past answers ('not now', 'hold',
'undecided')" (`3386186c`). The correction swept `COMMUNICATION.md` and the legend and not these.
A third site: `ccopen` prints "parked items changed since you parked them" (`instruments/ccopen:
846`) to the session that reads it, which did not park them and may not. Decided by V3 and V5.
An issue (grep and blame show it). It matters more than a stale comment usually does: the manual
is the one surface that gives the parser's grammar, so it is where a session told to park will
look, and it teaches the inference he corrected twice.

### SG6 — minor · issue — the design note still names the withdrawn check

`instruments/ccopen.design.md:203-205`: unparked asks "belong to `ccclose`'s oldest-asks check,
which shares the parsing". `85da9586` fixed the same sentence in `ccopen` and its manual and did
not touch the design note. V3; the only residue of the round I found.

### SG7 — minor · issue — the doctrine's gate bullet no longer describes the gate

`d2c1b83f` (`490/120`, a later commit) made low free memory a second hold. `CONCURRENCY.md:
1427-1442` still gives load alone and ends "`CCOPEN_MAX_LOAD` overrides it". Driven: 24% free
memory with `CCOPEN_MAX_LOAD=999` reads busy. The prompt ("if it says the machine is busy") is
unaffected. V3 and V5, attributed to `d2c1b83f`, which changed no file under `docs/method`.

### SG8 — minor · issue — the test seam silently replaces the reading

`CCOPEN_LOADAVG`, a test seam read from the real environment on every run, wins over the machine
reading without a word: given `0,0,0` beside a machine reading of 50/50/50 the line prints "quiet:
load 1m 0.00 …" and ends "read by ccfleet status". V1: the line names a source the figures did
not come from. A junk seam value falls back to the real reading, which fails safe.
*Counsel:* say on the line when a seam supplied the figures.

### SG9 — minor · risk — the gate's settings are parsed loosely and echoed raw

`CCOPEN_MAX_LOAD` and `CCOPEN_RECHECK_MIN` go through `Number()`: junk, zero, negatives and
infinities are ignored and the line says so (sound). Accepted without bound: `0x10` (16), `1e3`,
`1e308` (the load hold is then off), a re-check of `0.001` or `1e9` minutes, and 241 minutes,
which is past the prompt's four hours. An ignored value is echoed through `clip()`, which
flattens whitespace and cuts at 20 characters, so a newline cannot forge a line, but ESC and BEL
bytes reach the terminal as they are. The environment is the operator's own, so this is hygiene
(OWASP ASVS V5, input validation and output encoding), not a hole.

### SG10 — minor · risk — three mutations survive

Killed: both-needed (`M1`), `>` at the threshold (`M2`), the park commit counted as a change
(`M4`), cited items never waking (`M5`), a changed park passing (`M7`), the park commit taken as
the file's first commit (`M9`), a 60-minute default (`M10`). **Survived:** a zero or negative
`CCOPEN_MAX_LOAD` taken as the threshold (`M3`); the earlier line winning a date tie, against the
comment's "the later line winning a tie" (`M6`, in both suites); parks past the 200-item cap not
counted as unchecked (`M8`). And no test covers `SG1`'s cases.

### SG11 — minor · risk — three statements of what ends a park's skip

The legend: any change to the item's file or a cited item's file. `COMMUNICATION.md:435-437`: his
answer, a review returning, the waited-on item landing. The instrument: any commit touching those
files, then advice to "read what changed … or the park stands". Probed: a typo fix in the parked
file wakes it; a cited item merely claimed wakes it; a review landing under `docs/reviews/` does
not. The manual owns up to the over-wake. V5; the session is left to reconcile the three.

### SG12 — minor · risk — one verb, opposite permissions

`COMMUNICATION.md:408` ("Park and proceed"), 420-421 ("parked-asks cadence", "park what needs
him") and `CONCURRENCY.md:1421` ("park what does") tell a session to park questions. A few lines
on (437-438), "A session never parks an item on its own judgement". The first is setting a
question aside inside a run; the second is the board mark. Nothing on the page separates them,
on the one subject he has corrected twice. V5.
*Counsel:* a different verb for the session's own setting-aside.

### SG13 — minor · risk — the child board legend has no parked mark

`docs/build/templates/docs/roadmap/README.md:27-41` gives a child's board the tri-state, `⏳` and
`🎯`, and nothing on `💤 PARKED`. `ccopen` reads the mark on any per-item board, the prompt and
`skills/work/plan.md` tell every run to skip parked work, and `COMMUNICATION.md` sends the reader
to `roadmap/README.md`, which in a child is this template. V3.

### SG14 — note — the mark has never been used

`git log -G` for a park line over the item files: 0 commits. Live: 116 open asks, 0 parked (104
and 0 on 2026-11-29). Every claim about parks, mine included, rests on scratch boards. His stated
problem, sessions looping on work he is undecided on, is carried for all 116 by the prompt's
bullet alone; the instrument gives them a count.

### SG15 — note — whether "quiet" is reachable in ordinary use is unmeasured

Through this pass, with one other session and two agents live besides it, the 5-minute average
ran from 17 to 49 on 12 cores, and the CPU was held to 57% of full speed. A run would have waited
its four hours. That is the design while a drain runs. What nobody has recorded is the reading
with sessions open and idle; if that sits at or over the core count, every run waits four hours
for nothing, the brief's first risk. The printed advice also says "other sessions are working the
machine hard", which the read cannot know (the manual says so). And no surface says how a session
waits out the interval. Evidence that would raise this: a few gate readings on an idle machine.

### SG16 — note — the brief's commit list misses two doctrine commits

`222aaf8c` (2026-11-24 17:02Z) took the parked mark out of `COMMUNICATION.md` and the legend;
`3386186c` (17:43Z) put it back as "only he parks". The brief lists the first as a board commit,
barred, and does not name the second. The park text at HEAD is theirs, so the brief's "five
content commits" would have left the worst-failure surface unattributed. The brief's framing is
attackable (rule 1); I widened to both, as disclosed above.

## The standing checklist

- **V1.** Three claims stronger than their evidence: the manual's "reads as unplaced" (`SG1`),
  "read by ccfleet status" under the seam (`SG8`), "`CCOPEN_MAX_LOAD` overrides it" (`SG7`). The
  doctrine's "not a measured figure" is an honest label.
- **V2.** Every line of the re-run list re-run; ledger above.
- **V3.** Swept and sound: the ask timing, the re-check interval (no "hourly" left), the
  withdrawal, the command name. Not swept: `SG5`, `SG6`, `SG7`, `SG13`.
- **V4.** The gate: the prompt (his text) and one doctrine bullet; `skills/work/` holds no copy
  and a test pins that. The park: three homes that have drifted (`SG5`, `SG11`).
- **V5.** `SG4`, `SG11`, `SG12`. Cross-references checked for the rule reached:
  `COMMUNICATION.md` → `roadmap/README.md` reaches the legend's park rule in atelier, and nothing
  in a child (`SG13`); `COMMUNICATION.md` → "the orchestrated-run section of `CONCURRENCY.md`"
  reaches the ask-timing bullet (1416-1426); `CONCURRENCY.md` → `COMMUNICATION.md` § *When to
  ask* reaches the section (line 389); the prompt → § *Orchestrated queue runs* reaches the
  heading (line 940). The legend's and the doctrine's `180/220` and `180/250` point at records
  barred until phase 2; checked at reconcile.
- **V6.** Done by hand, lens 4 above; `/security-review` discharged with grounds.
- **V7.** Stated in the brief and above.

## Per-commit ledger

| Commit | Read body-free | Findings |
| --- | --- | --- |
| `dae1786d` | yes (17 files; 4 board files left out) | `SG4`, `SG12`, `SG13`; gate bullet sound |
| `3e12a29c` | yes (8 files) | `SG1`, `SG2`, `SG5`, `SG6`, `SG8`, `SG10`, `SG11` |
| `8fedad63` | yes | `SG9`, `SG10`; the flip to "quiet needs both" sound |
| `577d3337` | yes | none; wholly withdrawn by `85da9586` |
| `85da9586` | yes | `SG6` (the one site it missed) |
| `222aaf8c` | yes, doctrine and legend hunks only | `SG16` |
| `3386186c` | yes, doctrine and legend hunks only | `SG3`, `SG5` (its sweep), `SG11`, `SG16` |
| `d2c1b83f` (later) | stat only; its code read at HEAD | `SG7` |

## Follow-up checklist

- [ ] `SG1` issue, silent: fix the park-commit rule, add the three cases as tests, correct the
      manual's "unplaced" claim. Before the first park is written.
- [ ] `SG2` issue, silent: state the line shape in the legend; flag an unread mark. Same timing.
- [ ] `SG5` issue: correct the manual, the parser comment and the "since you parked them" line.
- [ ] `SG3` risk: decide the unpark's form and when a seen change stops being listed.
- [ ] `SG4` risk: the principal's, on his own text.
- [ ] `SG6`, `SG7`, `SG8` issues, minor: one-line corrections each.
- [ ] `SG9`–`SG13` risks, minor: board, low priority, with the evidence that would raise each.
- [ ] `SG14`, `SG15`: nothing to fix; `SG15` names the measurement worth taking.
- [ ] `SG16`: for whoever keeps the brief method.

No MAJOR, so no re-check of fixes is owed under `REVIEW.md` § *When a finding is fixed before
use*; each fix closes by being exercised.

**Overall: Sound with findings (PASS-WITH-FINDINGS) — 0 MAJOR · 5 MODERATE · 8 minor · 3 notes.**
Act 1 ends here; the sibling and the barred records are unopened.

### Reconcile

Act 2, 2026-12-20 UTC, after act 1 was committed unrevised as `939ff0e0`. The orchestrator's
release message, as I received it, gave that commit, the held sibling's one path, opened the
records the brief bars until phase 2, and repeated that the orchestrator, not I, folds the
sibling in and deletes the held copy. Nothing above this heading was changed.

**Opened in act 2:** the held sibling (9 questions, 3 facts); item `160/1780`; the intent records
`180/220`, `180/230`, `180/250`; the authoring session's file (`docs/sessions/2026-11-24-0127-…`);
the message bodies of `dae1786d`, `3e12a29c`, `8fedad63`, `222aaf8c`, `3386186c`, `577d3337`,
`85da9586`. **Not opened:** any other session file, any prior verdict, the other board commits'
diffs. The withdrawal's account I took from `180/250`, which carries it whole.

#### Against the sibling's questions

1. **The threshold on drain nights.** Seen live: busy for the whole pass (re-run ledger, `SG15`).
   Nothing tells a run that the load is a review drain. By his words on `180/220` the gate's
   purpose is to wait until "the other sessions have eased off", and a drain's sessions are other
   sessions, so the wait is the stated intent; whether drain nights are an exception is his to say.
2. **"After four hours, start with one worker at a time."** Not in his words. His commission says
   *"pause for 3 or 4 hours … Check each hour"*; the fall-back rests on his pick *"All four, as
   drafted (Recommended)"*, an answer to options. `CONCURRENCY.md:1434-1436` states it beside his
   verbatim intent and does not say which part is a pick. Formed at reconcile: `SG19`.
3. **Load average on macOS.** Not measured as a platform question. The records give evidence the
   number discriminates on this machine: 20–24 on 12 cores while other repos' runs worked, 5 when
   a hand-waited run started, 3.75 at the first real `ccopen` run. That narrows `SG15` (below).
4. **Waking a park on a non-answer.** Yes: `SG11`, probes c and d. The advice line asks for a
   look, not a re-ask; the cost is that the item is then listed at every open (`SG3`).
5. **A read that can only say 0.** `SG14`. A true 0 is harmless. The silent case is `SG2`: a park
   written in a shape the parser does not read also says 0.
6. **The skip bullet against "never turns a past answer into a park".** `SG4`, narrowed below.
7. **The tests after the second rename.** `tools/test_subject_skills.py` lists `work-run` and
   `queue-run` as retired names, which is the "no alias" guard; `test_work_run_single_source.py`
   reads `skills/work/run.md` and still tests what its name says (13 tests OK). Sound.
8. **Check 16's number.** The manual says "sixteen checks", the design note "Sixteen checks run:
   1 to 15, and 17", the live `--json` lists sixteen, and `--help` numbers nothing. Sound.
9. **The variable's name in the prompt.** Formed at reconcile from this question: `SG18`.

The sibling's three facts match what I found: the help wording (now with the memory clause of
`SG7`), the list of `queue-run`/`work-run` hits (sorted under A5), and the ten-minute cut on the
node suites, which I met too.

#### Against the item's "what to test hardest"

- **Each prompt edit says what his picks and words approved, and no more.**
  - *The wait (lines 9-13).* The wait and "ask … before you wait" are in his words. The
    interval follows his *"20 mins or 30 mins … a variable"*. The four-hour fall-back to one
    worker is his pick only (`SG19`). The "30 minutes unless set" clause is `SG18`.
  - *The skip bullet (57-60).* The skip is in his words: *"I dont want you to get stuck on work
    you have previously attempted … Its fine if circumsstances have changed (like a review was
    run)"*, and his reason names work he was undecided on "in a recent past session". The closing
    sentence, "Don't re-ask what I've parked", was drafted and picked before both corrections;
    his word "recent" has no counterpart in the bullet. `SG4` stands, narrowed to those two
    points: the skip itself is his.
  - *Ask at the start or the end (98-104).* His words carry "where possible"; the prompt says
    "not in the middle" without it. His pick approved the draft, and `COMMUNICATION.md` keeps the
    floor, so I raise nothing; he may notice the difference.
  - *The close step (144-148).* "This session's questions only" says what his words of
    2026-11-24 said, and no more. Sound.
  - *The command's name (line 22).* `/atelier:work run` is in his words on `180/230`. Sound.
- **The threshold is a principle and the gate blocks only the start.** A1 and A2 hold. The record
  also shows the author first offered a different threshold and corrected it at build, on the
  2026-11-23 case, which is honest grounding for a figure labelled as unmeasured.
- **"Changed since parked" cannot miss an answer.** It can: `SG1`.
- **The oldest-asks check can never stop a close.** Moot: the check is gone (A4).
- **The rename left no live old name and touched no record.** A5 holds. The alias the body of
  `dae1786d` describes was deleted 40 minutes on by `ee6f384f`, a further content commit the
  brief does not list; it cites `450/020`, so the item's own rule does not catch it either. That
  extends `SG16` to three commits.

#### Against the authors' account, and the act-1 findings

- `SG1`, `SG3`: unchanged. No record gives an unpark a form.
- `SG2`: stronger. `180/220`'s own "shape built" puts the park "on the item's state line", which
  the parser does not read; a session that learns the mark from the item writes an unread park.
- `SG4`: narrowed, as above.
- `SG5`: confirmed in cause. Both the item and the session file say that after his correction
  "the reads stand as built"; nobody went back to the manual's definition.
- `SG6`: consistent. `180/250` lists `ccopen` and its manual as swept, not the design note.
- `SG10`: the body of `3e12a29c` claims tests for "the cap"; that is the five-item display cap.
  The 200-park cap of `M8` is the untested one.
- `SG14`: sharper. The mark was designed so that "the next session can tell a parked question
  from a never-asked one", fed by a sweep of his past answers. His correction voided the sweep.
  The record then also voided its own other idea, listing waiting items whose file changed since
  his last recorded answer, with nothing said about what the answer meant; his correction does
  not speak to that idea. So his first reason on `180/220`, sessions looping on work he is
  undecided on, has no instrument behind it for the 116 open asks. *Counsel:* that idea reads no
  meaning into his answers and may be worth putting to him with `180/250`'s plan.
- `SG15`: narrowed. Quiet is reachable (3.75 and 5 on 12 cores are on record), and one run has
  waited by hand through two hourly checks. What stays unmeasured is the reading with many
  sessions open and idle, and the drain-night case of question 1.
- `SG16`: extended, as above.
- `SG7`, `SG8`, `SG9`, `SG11`, `SG12`, `SG13`: unchanged; the records say nothing on them.

#### Findings formed at reconcile

Each needed the barred records, so none could be formed in act 1.

**SG17 — minor · risk (formed at reconcile) — his words are quoted cut, and one cut drops a
requirement.** His sentence on the re-check interval, on `180/220`: *"I want long enough that
the trend has clearly changed rather than a momentary dip, and time for CPU and memory cooling
etc to take effect"*. `instruments/ccopen:694-695`, `ccopen.design.md:189-191` and the body of
`8fedad63` quote it closed after "dip", with no mark of the cut. No gate surface mentions
cooling (`grep -i cooling`: none), and the later machine reading states a CPU held back for heat
without holding on it; the live read during this pass showed the CPU at 57%. Two smaller cuts of
the same kind: `COMMUNICATION.md:446-449` closes his reason at "questions" where his sentence
runs on, and 456-457 opens a quote mid-sentence. V1.
*Counsel:* mark a cut where one is made, and put the cooling half in front of whoever next
touches the gate's holds.

**SG18 — minor · risk (formed at reconcile, from the sibling's question 9) — the default he
wanted easy to change is written into his prompt.** His words: *"Either way it should be a
variable so its easily changeable"*. The default of 30 now stands in the prompt (line 10, "30
minutes unless set"), `CONCURRENCY.md:1431-1432`, `ccopen`'s help, comment and code, the design
note and the manual twice. The prompt changes only on his say-so, so changing the default means
his prompt drifts from the instrument until he approves an edit. V4.
*Counsel:* the prompt could say "at the interval it gives" and stop there.

**SG19 — note (formed at reconcile, from the sibling's question 2) — the one-worker fall-back
is a pick, not labelled as one.** See question 2. Where the same commit recorded another pick it
said so ("Three is his pick from options offered (an answer)"); the gate bullet does not.

#### Overall, restated

**Sound with findings (PASS-WITH-FINDINGS) — 0 MAJOR · 5 MODERATE · 10 minor · 4 notes
(`SG1`–`SG19`).** No act-1 severity changed. Reconcile added two minor findings and one note,
narrowed `SG4` and `SG15`, strengthened `SG2` and `SG14`, and extended `SG16`. The gate, the
withdrawal and the rename are sound to rely on. The parked mark is not yet sound to rely on for
its first real use: `SG1`, `SG2` and `SG5` come first. Every finding is the principal's to
decide (rule 3); nothing was applied. No MAJOR, so no re-check of fixes is owed.

**Follow-up checklist, additions:**

- [ ] `SG17` risk: mark the cut quotes; carry the cooling half to the gate's next change.
- [ ] `SG18` risk: the principal's, on his own text.
- [ ] `SG19`: label the fall-back's source in `CONCURRENCY.md`.
- [ ] `SG14`: put the "changed since his last recorded answer" idea to him with `180/250` (a).

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-20)

Folded by the pass's headless Opus 5.5 orchestrator (started by drain session
ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3; off-tier, forms no finding). The brief-writer's held
sibling was never committed to the tree: it was held outside the repo from 2026-11-30 and released
to the reviewer (`claude-fable-5-2`) by message only after act 1 was committed and pushed
(`939ff0e0`). Its text follows verbatim. Refused tool calls: none to the orchestrator; one to the
reviewer, by its log, in act 1 (a foreground `sleep` while waiting on the detached `ccclose`
suite, blocked by the harness; it carried on with other reads), and none in act 2.

# Deferred — seeded questions for `2026-11-29-1950-run-start-gates-parked-work-run-cold.md` (`160/1780`)

Held by the orchestrator outside the tree. Open only after act 1 is committed. Written by an Opus 5.5
subagent worker of headless brief-writer 8a554ca5, 2026-11-29 UTC; neither wrote any of the delta, and
the worker forms no finding. A floor, never a fence. The author's own "what to test hardest" list is
in item `160/1780` (barred until phase 2), not here.

## Questions (9)

1. **The threshold under real load.** The brief-writer's own re-run lines met load averages of
   114/108/76 and later 329/299/194 on 12 cores, from concurrent drain passes. The gate's threshold
   is the core count (12). During a drain, every work run started from the prompt would wait four
   hours and then start "one worker at a time". Is that what he wants on drain nights, and does
   anything tell a run that the load is a review drain it should not wait out?
2. **"If it's still busy after four hours, start with one worker at a time."** Is this in his words
   anywhere (his commission said "pause for 3 or 4 hours … check each hour")? The fall-back of one
   worker is not in the quoted words the brief-writer read; is it labelled as the session's reading?
3. **Load average as the signal on macOS.** macOS load averages count threads in uninterruptible
   wait and can run far above CPU saturation; is "runnable work exceeds the CPUs" true of the number
   `os.loadavg()` returns on the machine this runs on? The doctrine calls it "a principle, not a
   measurement"; does the principle hold for the platform?
4. **"Changed since parked."** The legend wakes a park when "its file, or an item it cites, changes
   after the park". Any edit to the item file (a brief-writer appending a review line, a board
   rebuild, a typo fix) is a change. Does the read wake parks on edits that are not his answer, and
   is waking a park on a non-answer the re-ask he complained of?
5. **The parked read depends on a line nobody writes yet.** He restored the status only for parks he
   orders. Until he parks something, read 9 reports 0 parked. Is a read that can only ever say 0 a
   silent check (it reads green while not checking anything), or harmless?
6. **The prompt's "Don't re-ask what I've parked"** sits beside "Skip anything waiting on me … one
   I've said I'm undecided on or not doing right now". The second asks a session to read his past
   answers ("not now") as a reason to skip, which is close to the inference he forbade for parking.
   Do the two lines contradict `COMMUNICATION.md`'s "never turns a past answer … into a park"?
7. **The rename's targets moved again.** `work-run` was itself retired for `skills/work/` and
   `/atelier:work run` by `450/020`. `tools/test_subject_skills.py` lists `work-run` among RETIRED
   names. Is the test that guards "no alias" now in `test_subject_skills`, and does
   `test_work_run_single_source.py` still test what its name says?
8. **Check 16's number retired.** `180/250` says `ccclose` check 16 is "withdrawn (number retired,
   history kept in its design doc)". Do the manual, `--help`, `--json` consumers and any record that
   compares check counts still agree on the numbering?
9. **The re-check line in the prompt** names `CCOPEN_RECHECK_MIN`, an environment variable. The
   prompt is his text, pasted as a session's opening message; is an instrument's variable name in it
   a fact that will drift (one fact, one home, V4)?

## Facts (3)

- At `78bf586e`, `instruments/ccopen` `--help` (lines ~54-61) says "busy while the 5- or 15-minute
  average is at or over $CCOPEN_MAX_LOAD, default the core count"; `CONCURRENCY.md` ~1395-1410 says
  the same in prose.
- `git grep -n -E "queue-run|work-run"` outside records at `78bf586e` returned hits in
  `.atelier-floor.json`, `.spellscanignore`, a decision record, `CONCURRENCY.md` (two session-file
  links), `ECONOMICS.md` ~287, `RECORD.md` ~229, `REVIEW.md` ~173, `ccclose.design.md`,
  `skills/work/run.md` line 3, `tools/test_leakscan.py` and `tools/test_subject_skills.py`; the
  brief-writer did not sort them.
- The brief-writer's first run of the two node suites, under load 114 and then over 300, was cut
  at a 10-minute background limit before `ccclose.test.js` finished; it re-ran them one after the
  other with a longer limit, waiting for other workers' copies in the same worktree to end first.

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

Appended verbatim by the orchestrator at the fold; no token in it needed a placeholder; one line carries a `datescan:allow` marker (form only).

# Review log — atelier 160/1780 (run start gates, parked mark, asks withdrawn, work-run rename)

Reviewer: Fable (`claude-fable-5-2`). Worktree: the pass's own review worktree
(`atelier-160-1780-1141`). HEAD pinned `84ded72b`. Log started 2026-12-20T11:44Z (`date -u`).
Commands, files and evidence only. The verdict is in the brief.

## Act 1

- 2026-12-20T11:44Z `uptime`: load averages 21.86 22.49 25.94 (12 cores). `date -u` read.
- Read the brief whole (306 lines), `docs/reviews/2026-11-29-1950-run-start-gates-parked-work-run-cold.md`.
- Read `docs/method/REVIEW.md` lines 446-668 (standing checklist V1-V7, lifecycle, verdict words,
  method record) and 801-890 (issue vs risk, the five fixed-before-use kinds).
  Verdict words: new words bind from 2026-12-13; a brief written before then may ask for the old
  ones. This brief (2026-11-29) asks PASS / PASS-WITH-FINDINGS / FAIL; I give both.
- Session-log step of the repo read order skipped (rule 2).
- Ancestor checks: `git merge-base --is-ancestor <c> HEAD` for dae1786d 3e12a29c 8fedad63 577d3337
  85da9586: all exit 0.
- Scratch dir made with `mktemp -d /tmp/sg1780.XXXXXX` (deleted at the end of the pass).
- Body-free reads, `python3 tools/coldsweep.py --root . --commit <sha> --path ...` to scratch files:
  dae1786d (paths as the brief gives, 538 lines), 3e12a29c (--path instruments, 1150 lines),
  8fedad63 / 577d3337 / 85da9586 (--path docs/method --path instruments; 254 / 166 / 448 lines).
  All exit 0. Read dae1786d's COMMUNICATION, CONCURRENCY, prompt and legend hunks in full.
- `git log --format='%h %ad %s' 69dbeb3b..HEAD -- <ccopen, its test, manual, prompt,
  COMMUNICATION.md, roadmap/README.md>`: besides the five named content commits, the range holds
  `222aaf8c` (17:02Z 2026-11-24, "board 180/220: no session marks work parked...") and `3386186c`
  (17:43Z, "board, COMMUNICATION: restore the parked status; only he parks work"). Their stats
  (coldsweep --commit, body-free): each changes `docs/method/COMMUNICATION.md` and
  `docs/roadmap/README.md`. The brief lists 222aaf8c as a "board or session-log commit" (barred)
  and does not name 3386186c at all. CANDIDATE (brief framing): two doctrine commits missed.
  Read both commits' docs/method + docs/roadmap/README.md hunks body-free (coldsweep left the
  intent record and the session file out). Disclosed in the verdict. The removed lines of
  3386186c quote his earlier words (the "don't mark parked at all" correction), met there.
- Later commits met on the delta paths (subjects only): bfa38582, 10b32435, f0661fd6, 149966bd,
  fb3b7dc5, fe581458, 8124b8db, d2c1b83f (ccopen takes machine reading from ccfleet, 490/120),
  58b79a54, 71414d39, 93afa05e, 7f04db9b and merges; ccclose: 1de3ef1f, 9e42ddcb, 3b41d60a,
  36d5a588, cff1ec94, afd5cb11, 1168c39a, 6a6e13e0 and others (list in the verdict).
- Read at HEAD: prompt whole (176 lines); CONCURRENCY.md 1410-1450; COMMUNICATION.md 396-462;
  roadmap/README.md 36-60 (the legend; author-written board-store file, disclosed);
  instruments/ccopen 1-140 and 686-951; instruments/ccclose 1345-1580;
  ccopen.design.md 160-215; man/ccopen.1 225-300.
- coldsweep tree sweep, the brief's command verbatim (four --also-exclude, the brief's pattern):
  exit 0, 204 hits over 948 files, 1160 excluded. Hit lines in other board items seen as hit
  lines only (records).
- `grep -n -i 'check 16|oldest ask|...'` over instruments, skills, docs/method, docs/build:
  residue: `instruments/ccopen.design.md:204` still says unparked asks "belong to ccclose's
  oldest-asks check, which shares the parsing" (blame 3e12a29c; 85da9586 did not touch the
  design note). CANDIDATE (A4 residue, V3).
- `git blame -s -L 283,288 instruments/man/ccopen.1`: lines 285-287 "(the principal was asked and
  said not now, undecided or hold; ...)" are 3e12a29c's; legend at HEAD (3386186c) says a park is
  never written from those past answers. `instruments/ccclose:1357` comment likewise ("he was
  asked and said not now"). CANDIDATE (V3/V5: the corrected-away definition survives in the
  manual and the parsing home's comment).
- `uptime` 11.08 17.20 22.94; `pgrep -fl 'node --test'` none from this worktree.
  `nice -n 10 node --test instruments/ccopen.test.js`: exit 0; tests 69, pass 69, fail 0;
  476 s (11:48:20Z to 11:56:17Z). The brief's figure was 50 tests at 78bf586e; later commits
  added tests.
- ccclose suite started detached (`nice -n 10 node --test instruments/ccclose.test.js`), because
  the harness cuts a foreground command at 10 minutes and ccopen's suite alone took 8; one heavy
  process at a time is kept (only greps and file reads beside it). Deviation from "foreground",
  disclosed.
- A2 probe. Scratch script `drive.js` requires `instruments/ccopen` from the worktree and calls
  `readLoad(env, machine)` with constructed values (12 cores):
  5m 11.99/15m 11.99 -> pass (quiet); 5m 12.00/15m 11.99 -> warn busy; 5m 11.99/15m 12.00 -> warn
  busy (the dip); 12/12 -> busy; 1m 500 with 5m/15m at 1 -> quiet; all zero -> quiet.
  SOUND: code matches manual, design note, CONCURRENCY.md 1427-1429 and the prompt.
- Lens 4 probe, same script. `CCOPEN_MAX_LOAD`: "1" busy, "999" quiet; "0", "-5", "abc", "",
  "1e999", "Infinity", "NaN", "12abc", an Arabic-Indic digit, "8\n9", ESC+"[31m5" all ignored
  (threshold stays the core count; the line says "is not a positive number: ignored" where the
  value was non-empty); " 8 " -> 8; "0x10" -> 16 and "1e3" -> 1000 (JavaScript `Number` forms
  accepted); "1e308" -> threshold 1e+308 (quiet by load always); "0.0001" -> busy always.
  `CCOPEN_RECHECK_MIN`: "20" -> 20; "0", "-1", "x", "Infinity" ignored -> 30; "1e9" -> 1000000000
  min accepted; "0.001" accepted; "241" accepted (past the prompt's four hours). No upper or
  lower bound. CANDIDATE (minor risk).
  Printing: `clip()` (ccclose 132-135) flattens whitespace and clips to 20 chars, so a newline
  cannot forge a line; ESC and BEL bytes pass through raw into the load line (drive2.js).
  CANDIDATE (minor, output encoding).
  Seam: `CCOPEN_LOADAVG=0,0,0` given beside a machine reading of load 50/50/50 prints "quiet:
  load 1m 0.00 ... read by ccfleet status" with nothing saying the seam supplied the figures.
  A junk seam value falls back to the real reading silently (fails safe). CANDIDATE (V1).
  Memory: mem 24% free with `CCOPEN_MAX_LOAD=999` -> busy (busy_by memory): the override the
  doctrine names no longer forces a start on its own. Written by d2c1b83f (490/120), a later
  commit; `coldsweep --commit d2c1b83f --path docs/method`: no docs/method file touched, so
  CONCURRENCY.md 1427-1442 still describes a load-only gate. CANDIDATE (V3/V5, later commit).
- A1 probe: `grep -rn -l 'machine busy|recheck_min|readLoad|CCOPEN_MAX_LOAD|CCOPEN_RECHECK_MIN|
  CCOPEN_MIN_MEM_PCT'`: live surfaces are ccopen, its test, design note, manual, the prompt and
  CONCURRENCY.md only; `skills/work/plan.md:45` names the wait in words. No other tool reads the
  load verdict. SOUND (A1 holds: only the prompt and CONCURRENCY act on it, at start).
  NOTE: this was a hand-written grep, not coldsweep; its `-l` output listed the NAMES of some
  barred files (session files, review briefs, board items incl. the three intent records). No
  content of them was printed or read. Disclosed in the verdict.
- Writers of the mark: `grep -rln PARKED instruments tools skills commands templates docs/build
  docs/method`: ccopen's and ccclose's tests, ccclose (parser), ccopen.design.md, man/ccopen.1,
  COMMUNICATION.md. No tool writes a PARKED line; no scanner validates one. SOUND (no code path
  infers a park) / CANDIDATE (nothing warns on a mis-shaped one).
- Legend mirrors: `coldsweep --also-exclude docs/roadmap "no more work owed|tri-state|parked by
  the principal|..."` and `grep -rn '💤|PARKED|parked' docs/build skills commands ADOPT.md
  README.md TOOLBOX.md`: the child board template `docs/build/templates/docs/roadmap/README.md`
  (lines 27-41, last changed 8fcc5ee7 2026-11-20) carries the tri-state, ⏳ and 🎯 and NO 💤 PARKED.
  CANDIDATE (V3: the mark's grammar and its "never on a session's reading" rule are not in the
  child legend, while the prompt and ccopen act on parks in every child).
- "park" as a verb: `grep -n -i '\bpark'` over the method docs: COMMUNICATION.md 408 ("Park and
  proceed"), 420-421 ("parked-asks cadence", "park what needs him"), CONCURRENCY.md 1421 ("park
  what does") tell a SESSION to park; COMMUNICATION.md 432-438 says a session never parks.
  CANDIDATE (V5: one verb, opposite permissions, 12 lines apart).
- A3 probes. Scratch script `park.js` builds scratch git repos under the scratch dir (global and
  system git config pointed at /dev/null), each with a generated-index per-item board, and calls
  `cc.board`, `cc.boardWaiting`, `cc.parkChanges` from the worktree's `instruments/ccclose`:
  a. park, nothing since -> parked=1 changed=[]            (sound)
  a2. an uncited item added -> changed=[]                    (sound)
  b. his answer on a new line -> changed own x1              (sound)
  b2. read again after another commit -> STILL changed own x1 (a changed park never clears)
  c. a typo fix in the parked file -> changed own x1         (over-wake; the manual says so)
  d. the cited item only CLAIMED -> changed cited x1         (over-wake)
  e. his answer on a line that names the 💤 PARKED mark -> changed=[]   (MISSED wake)
  f. his answer appended to the park line itself -> changed=[]          (MISSED wake)
  g. answer, then section folder renamed -> changed=[] unknown=0        (MISSED wake)
  g2. answer, then item file renamed -> changed=[] unknown=0            (MISSED wake)
  k. the review it waits on lands under docs/reviews -> changed=[]      (not woken)
  i. parked item closed -> not counted (sound)
  Cause of e/f/g: the park commit is `git log -1 -G'💤 PARKED' -- <file>` (ccclose 1541): the
  newest commit whose diff of that path has the string on any added or removed line.
  man/ccopen.1 (honest limits) says a renumbered item "reads as unplaced"; g shows unknown=0.
  `git log --since=2026-11-24 --diff-filter=R -M -- docs/roadmap`: 0 renames, so g is unevidenced
  in practice.
  Line shapes through `cc.parkOf`: indented or column-0 line -> a park; a list bullet
  (`- 💤 PARKED ...`), bold, blockquote, colon after PARKED, `<date>` in angle brackets, on the
  state line, lower case, struck through -> null (silently no park); an impossible date
  (2026-13-45) and a line with no words -> accepted as a park. <!-- datescan:allow: the reviewer's deliberately invalid probe date, quoted verbatim from its log -->
  CANDIDATE (MODERATE): missed wakes e/f; silent near-miss shapes; no unpark form.
- `coldsweep ... "unpark"`: COMMUNICATION.md 435 and the legend line 50 say "until he unparks
  it"; no surface says how an unpark is written or read.
- Live, read-only, `--no-fetch` (so no git write at all; the fetch path is covered by the suite),
  2026-12-20T11:59Z, `uptime` 16.62 20.49 23.17; fields allowlisted through a scratch `pick.js`:
  `instruments/ccopen --no-fetch --json`: exit 1 (recover-first on residue unrelated to the
  delta: "2 quiet claims, 2 worktrees left, 2 branches left"); load: warn, busy, 5m 20.80 /
  15m 23.26 on 12 cores, threshold 12.00 from core count, memory 64% free, busy_by [load];
  waiting: pass, open 288, 🎯 116, parked 0, changed 0.
  `CCOPEN_MAX_LOAD=1`: busy (threshold 1.00 from $CCOPEN_MAX_LOAD). `CCOPEN_MAX_LOAD=999`:
  quiet (threshold 999.00). Both sides of the gate seen. Live read: 1 other session, 2 agents.
- 🎯 re-derived by hand: `git grep -h -E '^- \[[ ~]\][^A-Za-z0-9`\[]*🎯' HEAD --
  'docs/roadmap/[0-9]*/[0-9]*.md' | wc -l` = 116. Matches ccopen's 116.
- Has a park ever been written? `git log -G'^[ \t]*💤 PARKED [0-9]{4}' -- 'docs/roadmap/[0-9]*'`:
  0 commits; `git grep -c` at origin/main: 0 files. The mark has never been used on this board.
- `instruments/ccclose --help`: exit 0, 24 lines, no check-16, oldest-asks or chipping wording.
- Withdrawal completeness: functions 3e12a29c/577d3337 added for the round (`itemAges`,
  `ageWords`, `OLDEST_N`, `checkOldestAsks`) are all removed by 85da9586; `grep` at HEAD over
  instruments, skills, commands: none left. ccclose.design.md 162 keeps row 16 struck through as
  withdrawn (a record, sound). SOUND, with the one design-note residue above.
- `mandoc -T lint -W style instruments/man/ccopen.1 instruments/man/ccclose.1`: exit 0, no output.
- `cd tools && nice -n 10 /usr/bin/python3 -m unittest test_work_run_single_source`: 13 tests OK,
  exit 0. `... test_templates`: 71 tests OK (11.1 s), exit 0 (58 at the brief's HEAD).
- skills/work/run.md 5-73 read: the skill holds no rule, it runs the prompt. No doctrine or skill
  text says HOW a session waits out the re-check interval (grep for wakeup/sleep in the method
  docs: none on the gate).
- 8fedad63 changed lines outside the tests read: the flip from "busy needs both" to "quiet needs
  both"; the re-check variable; CONCURRENCY and prompt wording.
- Refused tool call: Bash `sleep 45; ...` (to wait on the detached ccclose suite) was blocked by the harness (foreground sleep). Carried on with other reads; the suite's exit is notified.
- ccclose suite (detached): exit 0; tests 198, pass 198, fail 0; 658 s (165 at the brief's HEAD).
- Mutation probes, scratch copy of `instruments/` and `tools/` only (`mutate.py`, each mutation
  one line, run with `nice -n 10 node --test --test-name-pattern '<load:|waiting:>'
  instruments/ccopen.test.js` in the scratch copy; the worktree's files were never edited,
  `git status --porcelain` empty afterwards):
  M1 loadBusy `||` -> `&&`: KILLED (1 test red). M2 `>=` -> `>`: KILLED. M3 `maxNum > 0` guard
  dropped: SURVIVED (5 pass). M10 default re-check 60: KILLED (3 red).
  M4 park commit counted as a change: KILLED (4 red). M5 cited items never wake: KILLED.
  M6 date tie, earlier line wins (`>=` -> `>` in parkOf): SURVIVED in ccopen's waiting tests and
  in ccclose's 'board helpers' test. M7 changed park passes: KILLED (3 red). M8 `notChecked = 0`:
  SURVIVED. M9 park commit = the commit that added the file: KILLED (1 red).
  7 of 10 killed. CANDIDATE (minor): three untested rules.
- `nice -n 10 instruments/ccclose --json` live on this session, fields allowlisted (check id,
  label, status): 16 checks (worktrees, branches, pushed, prs, session-record, board, claims,
  floor, reviews, bypasses, tree, subagents, scratch, pin, launched, startup); none is an asks
  check; exit 1 on this session's own state (no session file; a subagent running; floor read of a
  sha that may be another session's). ccclose.design.md rows 14-17: row 16 struck through as
  withdrawn, 17 is the startup check. SOUND (A4).
- `git blame -s` on prompt 9-13, 57-60, 98-104, 144-148; COMMUNICATION 432-440; legend 45-51;
  CONCURRENCY 1427-1442: prompt 57-60 are dae1786d (unchanged by the corrections 222aaf8c,
  3386186c); COMMUNICATION 432-440 and legend 45-51 are 3386186c; CONCURRENCY 1428-1434 8fedad63,
  rest dae1786d. CANDIDATE (V5): the prompt's skip bullet vs the corrected doctrine.
- `git diff-tree --no-commit-id --name-status -r dae1786d` (names only): 22 files; no session
  file, changelog or decision record among them. SOUND (A5: no record rewritten).
- Sweeps for stale mirrors: `grep -rn -i "mid-turn or between|won't be here|several hours|closing
  paragraph|re-check hourly|once an hour|hourly"` over method docs, templates, skills, ccopen and
  its docs: no stale gate or ask-timing wording left. SOUND (V3 for those).
- Shell reach (lens 4): ccclose 114-128 `run()` is `spawnSync(cmd, args)` with an argument array,
  no `shell: true` anywhere in ccopen or ccclose (`grep -n 'shell: *true|execSync(|exec('`:
  only RegExp `.exec` hits). SOUND.
- `python3 tools/checklist.py --brief <brief> --commit 85da9586`: exit 0; 7 shared lines, 0 local.
- Floor scanners at HEAD, `--root . .`: stampscan exit 0; blockscan exit 0; pointerscan exit 0;
  pathscan exit 1 (106 tree-wide findings, heuristic; none on a delta file; its output printed
  one finding line of barred item 160/1780, a path on its line 18, disclosed); quotescan needs
  --range / --message-file (commit messages): NOT RUN, bodies are barred.
- Headings reached: COMMUNICATION.md:389 `## When to ask`; CONCURRENCY.md:940 `## Orchestrated
  queue runs`; CONCURRENCY.md:877 `## Surviving an interrupted session`.
- Act 1 written to the brief below a `---` divider; Status line updated. Checks on the brief:
  datescan exit 0 (after replacing one ISO-shaped probe date that it flagged), wrapscan exit 0
  (docs/reviews is in .wrapscanignore; my own check: no verdict line over 100 characters; the
  over-100 lines left are the brief-writer's own), spellscan exit 0, reviewscan exit 0.
- Findings as written: SG1-SG16 (0 MAJOR, 5 MODERATE, 8 minor, 3 notes). Verdict: Sound with
  findings (PASS-WITH-FINDINGS).
- Scratch dir kept until act 2 ends (it holds the saved diffs and probes), then deleted.
- 2026-12-20 ~12:30Z: act 1 saved; stopping for the orchestrator's commit and release.
- Live captures (ccopen/ccclose JSON), the scratch boards and the mutation copy deleted from scratch; saved body-free diffs and probe scripts kept for act 2.

## Act 2

- 2026-12-20T12:21Z: release message received from the orchestrator: act 1 committed unrevised as 939ff0e0; the held sibling's path given; the barred records opened per the brief's phase 2; no fold and no deletion of the held copy by me.
- `git rev-parse --short HEAD` = 939ff0e0; `git status --porcelain` empty; `git diff --stat
  84ded72b HEAD -- <brief>`: 407 insertions, 2 deletions (act 1 as I wrote it). Sibling opened
  only after this check.
- Read the held sibling whole (56 lines: 9 questions, 3 facts). Not copied, moved or deleted.
- Read item `160/1780` whole (51 lines): the author's "what to test hardest" list, the pick, the
  widening, the claim.
- Read `180/220` whole (158 lines): his commission and reasons verbatim, his picks, the build
  account, the first-run figures (load 3.75 on 12 cores quiet; 107 asks, 0 parked), the two
  corrections on the parked mark, the one-question change, the close.
  Evidence used: his re-check sentence runs on past "dip" ("and time for CPU and memory cooling
  etc to take effect"); his commission says "pause for 3 or 4 hours ... Check each hour"; the
  one-worker fall-back appears only as part of the drafted option he picked; "shape built" item 3
  puts the park "on the item's state line"; "the reads stand as built" after the correction.
- Read `180/230` (29 lines) and `180/250` (34 lines) whole.
- Read the authoring session file `docs/sessions/2026-11-24-0127-...` whole (116 lines). No other
  session file opened.
- `git log -1 --format=%B` for dae1786d 3e12a29c 8fedad63 222aaf8c 3386186c 577d3337 85da9586:
  bodies screened. dae1786d's body says an alias skill keeps the old command until 2026-12-24.
- `git log --diff-filter=AMD --name-status dae1786d^..HEAD -- skills/queue-run/SKILL.md`: modified
  by dae1786d (14:36Z), deleted by ee6f384f (15:16Z, "skills: no alias for /atelier:queue-run...",
  cites 450/020). A third content commit outside the brief's list; at HEAD no alias. SOUND at
  HEAD; extends SG16.
- Sibling Q7: `tools/test_work_run_single_source.py:24` reads `skills/work/run.md`;
  `tools/test_subject_skills.py:28-30` RETIRED lists work-run and queue-run. SOUND.
- Sibling Q8: `man/ccclose.1:34` "sixteen checks"; `ccclose.design.md:165` "Sixteen checks run: 1
  to 15, and 17"; live --json listed 16. SOUND.
- Sibling Q9: `grep -n '30 min|default 30|: 30;|Default: 30'`: the default stands in the prompt
  (line 10), CONCURRENCY.md 1431-1432, ccopen 64, 692, 770, ccopen.design.md 188, man/ccopen.1 249
  and 400. FINDING formed at reconcile (SG18, V4).
- `grep -rn -i cooling docs/method instruments/ccopen instruments/ccopen.design.md
  instruments/man/ccopen.1`: no hit. With the cut quote at ccopen 694-695 and design note
  189-191: FINDING formed at reconcile (SG17). COMMUNICATION.md 446-449 and 456-457 are cut
  quotes too (compared with 180/220 and 180/250).
- SG19 (note) formed at reconcile from sibling Q2: CONCURRENCY.md 1434-1436 states the fall-back
  without saying it is a pick.
- Act-1 findings re-weighed against the records: no severity changed; SG4 and SG15 narrowed, SG2
  and SG14 strengthened, SG16 extended; the rest unchanged.
- `### Reconcile` appended beneath the verdict; Status line updated. A Python comparison of the
  text from the `---` divider to the end of act 1 against `git show HEAD:<brief>`: identical, so
  no act-1 text was revised.
- Checks on the brief after act 2: datescan exit 0, wrapscan exit 0 (my own check: no line over
  100 characters below the divider), spellscan exit 0, reviewscan exit 0, leakscan exit 0,
  secretscan exit 0, pathscan exit 0, pointerscan exit 0.
- No tool call was refused in act 2. No test suite was run in act 2 (nothing new needed one).
- Final line: Sound with findings (PASS-WITH-FINDINGS), 0 MAJOR, 5 MODERATE, 10 minor, 4 notes
  (SG1-SG19). The sibling is NOT folded in and the held copy is NOT deleted: the orchestrator's.
- Scratch folder deleted (`rm -rf`), no other scratch made. Worktree: one modified file, the
  brief; nothing committed by me.
