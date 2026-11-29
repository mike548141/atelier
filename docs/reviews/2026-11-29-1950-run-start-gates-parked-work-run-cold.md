# Cold review — a run's start gates, the parked mark, the asks backlog (withdrawn) and the rename to `work-run` (`160/1780`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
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
  the orchestrator holds outside the tree and releases after your act 1 is committed:
  `~/.claude/fable-held/atelier--2026-11-29-1950-run-start-gates-parked-work-run-cold.deferred.md`.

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
