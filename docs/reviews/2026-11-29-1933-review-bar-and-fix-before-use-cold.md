# Cold review — the bar before a pass is queued, when a finding is fixed before use, and a brief-writing worker's re-run lines (`160/1880`)

**Status:** ACT 1 WRITTEN 2026-12-13 UTC — PASS-WITH-FINDINGS (1 MAJOR, 8 MODERATE, 7 minor,
2 notes; `RB1`–`RB18`), every finding for the principal to decide. Act 2 (the reconcile
against the held sibling and the barred records) has not run.
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1880-rule-4-cold-pass-queued-the-review-bar-and-fix-before-use.md`

**Pass type:** doctrine and code cold pass, per `docs/method/REVIEW.md` rule 4. The delta changes
rule 4 itself and decides, for every session in every adopting repo, whether a cold pass is owed,
when it runs, whether a finding is fixed before the work is next used, and when fixes earn a
re-check. It adds a gate (`pointerscan`'s bar check) that every new pointer is read by. It also
carries the folded pass `160/1830` (a brief-writing worker's re-run lines under the dispatch test
bound), now reviewed here.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Size of this pass:** large. Seven content commits, about 300 lines of doctrine across
`REVIEW.md`, `ECONOMICS.md`, `CONCURRENCY.md`, the dispatch skeleton and the brief skill, about
720 lines of new code in `tools/pointerscan.py` with 464 lines of new tests, `tools/README.md` and
four `CHANGELOG.md` entries. Budget the time.

## Spawn provenance

- **Authors of the work under review** (from the items' text and the commits' subjects; no delta
  commit's message body was read):
  - session `4ccec293` (`atelier-56`, Opus 5.5, principal-opened by `/atelier:work run`): the bar,
    the fix-before-use section, his close answers, the five kinds of risk and the next-drain default
    (`460/020`, `460/050`, `460/060`);
  - session `4ce066ba` (`atelier-c1`, Opus 5.5) and its worker `qr-4ce0-bargate`: the
    `pointerscan` bar gate (`460/030` step 1);
  - session `9c5fa72c` (`atelier-fa`, Opus 5.5) and its worker: the two-way narrowing test and the
    class-keyed re-check (`460/070`, `460/080`);
  - session `f8dd3843` (`atelier-31`, Opus 5.5, a queue run): the brief-writing worker's re-run
    split (`320/910`, the folded `160/1830`).
  Each queued or widened this pass and may neither brief nor take it.
- **Who wrote this brief:** an Opus 5.5 (`claude-opus-5-5`) subagent worker of headless
  brief-writer session `8a554ca5`, started 2026-11-29 under the principal's review drain. Neither
  the worker nor `8a554ca5` wrote any of the delta. **Off-tier for review, disclosed: the worker
  forms no finding and writes no severity**, ran no review, used no Fable model, and stops after
  writing. Note that this brief is itself written under part of the delta (the re-run split in
  `CONCURRENCY.md`): weigh the brief as evidence of how that rule behaves, not as neutral ground.
- **Barred from running or orchestrating this pass:** `4ccec293`, `4ce066ba`, `9c5fa72c`,
  `f8dd3843`, their workers and everything any of them started or instructed; `8a554ca5` and its
  workers, this brief's writer among them (whoever writes a brief does not run it).
- **Contact, disclosed (rule 4):** the worker's only instructions came from `8a554ca5`: the item
  numbers, the brief-writing method, the header shape, the landing steps and one later message
  correcting the provenance wording. They carried no framing of the delta. The worker had no
  contact with any author session.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records only
  if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and the
  verdict, with its spawn prompt, barred-set choice and release message in the verdict's provenance.
- ⚠️ **Brief-writer's exposure, disclosed:** its launch prompt; items `160/1880` and `160/1830`
  whole; the intent records `460/020`, `460/030`, `460/050`, `460/060`, `460/070`, `460/080` and
  `320/910` whole (**they carry the authors' account of every change, the principal's words and
  picks, and each change's answers to the bar**); `REVIEW.md` whole at HEAD; `skills/review/brief.md`
  whole; the brief parts of two earlier briefs for house form (one of them the retired `160/1870`
  brief, whose text describes the drain-code review chain this delta's grounding cites); the stats
  of the seven delta commits and the added lines of `pointerscan.py` filtered to definitions and
  patterns; `tools/floor.py` around the `pointerscan` registry line; the first five lines of one
  prior verdict named under *Deferred reading*; commit subjects through `git log`. It did not open
  any delta commit's message body or any session log. Its harness also loaded user-level and repo
  instruction files, which hold private context this brief does not carry. Everything evaluative it
  formed is in the held sibling.

## The acceptance test

The principal's words that the delta quotes, at HEAD, and is judged against (they are in the delta's
own text, so reading them is not barred): `REVIEW.md` § *Whether work earns a review at all* (his
2026-11-24 commission); § *When a finding is fixed before use, and when fixes earn a re-check*
(his 2026-11-26 words, his picks of 2026-11-26 and his 2026-11-27 words); § *When to review —
inline or batched*, *An owed review waits for the next drain, by default* (his 2026-11-26 words).
Where the text marks a reading as the repo's rather than his, judge whether the label is true and
whether the reading goes beyond his words; where it is unlabelled and goes beyond them, that is a
finding. A pick from options a session wrote is an answer, not a ruling (`COMMUNICATION.md`).

Judge it also against the rules it must agree with: rules 1–4, *Applying decisions to doctrine —
and when the cycle stops*, *Review the design*'s review line, `ECONOMICS.md` (tier set by risk; the
marginal-cost check), `CONCURRENCY.md` § *Orchestrated queue runs* and `RECORD.md`'s full-suite bar
before a push to `main`.

## What the work is

Seven content commits on `main`, UTC:

- **`f239dc3b`** (2026-11-25 13:29) — `method: a brief-writing worker runs its re-run lines; a
  full-suite line is the orchestrator's`. `CONCURRENCY.md`, `REVIEW.md`, the dispatch skeleton,
  `skills/review/brief.md` (`320/910`, the folded `160/1830`).
- **`ec294f16`** (2026-11-26 12:25) — `method: the bar before a review pass is queued, and when a
  finding is fixed before use (460/020)`. `REVIEW.md` (+156/-~30), `ECONOMICS.md`, `CONCURRENCY.md`,
  the dispatch skeleton, `skills/review/brief.md`, `CHANGELOG.md`.
- **`641ec7d2`** (2026-11-26 20:58) — `method: record his close answers on the review bar's two
  readings (460/020)`. `REVIEW.md`.
- **`340e573f`** (2026-11-26 21:17) — `method: five kinds of risk fixed before use, each
  demonstrated where possible (460/050)`. `REVIEW.md`, `CHANGELOG.md`.
- **`bbcbf273`** (2026-11-26 23:44) — `method: an owed review waits for the next drain by default
  (460/060)`. `REVIEW.md`, `CHANGELOG.md`.
- **`27254070`** (2026-11-27 00:27) — `pointerscan: check the review bar on a new queued pass
  (460/030)`. `tools/pointerscan.py` (+719), `tools/test_pointerscan.py` (+464),
  `tools/README.md`, `REVIEW.md` (+7), `CHANGELOG.md`.
- **`a19daefb`** (2026-11-27 09:28) — `review: judge a narrowing both ways; key a re-check off a
  finding's class`. `REVIEW.md` (+80/-~20), `skills/review/brief.md`, `CHANGELOG.md`.

Where it sits at HEAD `78bf586e`: `REVIEW.md` lines ~426-430 (the worker's re-run duty), 631-751
(*Whether work earns a review at all*: the bar, the never list, the two-way narrowing test, rule 3
as who rules, one open pass per subject, his order outranks the test), 752-841 (*When a finding is
fixed before use*), 946-965 (*An owed review waits for the next drain*), and the pointers to these
from rules 3 and 4, lifecycle step 4, the cycle-stop paragraph and *Review the design*'s review
line; `ECONOMICS.md` ~382; `CONCURRENCY.md` ~1159-1163 (the landing step) and ~1265-1278 (the
worker test bound); `docs/method/session-open/dispatch-brief.md` lines ~30-61;
`skills/review/brief.md` (*First: does the work even earn a review?* and item 5); `tools/README.md`
§ *`pointerscan.py`*; `CHANGELOG.md` the entries for `460/020`, `460/030` and `460/070`/`460/080`.

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor a19daefb HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit ec294f16 --path docs/method --path skills \
  --path CHANGELOG.md
```

Repeat the `--commit` line for each of the other six (for `27254070` add `--path tools`). Plain
`git show` is barred: in its default format it prints the message body (the author's account) before
the diff, and reading is atomic (rule 1). Every commit but `27254070` also touches the board or a
session log, barred until phase 2, so always pass `--path`. `git diff b459dd7e a19daefb --
docs/method skills tools/pointerscan.py tools/test_pointerscan.py tools/README.md CHANGELOG.md`
gives the whole of the later six at once, body-free, but it includes commits by other passes in
that window (below); attribute lines with `git blame` or `git log -L`.

**Commits on these paths that are not this delta.** Between `b459dd7e` and HEAD, `git log` on the
delta paths lists other passes' commits too: for `pointerscan`, `865b430d` (a symbolic-ref bound,
its own pass `160/1930`) and `8888bcc6` (line-marker review-by dates); for `CONCURRENCY.md` and
the method files, `1de3ef1f`, `b2f9c929` and others. They are out of scope except where they
change, undo or contradict a line this delta wrote; say in your scope line which you met. Pin your
HEAD in the verdict.

## Why it earns a review

This is the rule that decides which work gets a cold pass at all, and whether a defect found is
fixed before the work is used. The worst failures:

- **The bar lets through a change whose failure is silent or irreversible**, so it goes unreviewed
  and looks the same as reviewed work; or the bar is so loose it reaches the earlier state, every
  change queued, and the principal's commission is unmet.
- **The fix-before-use rule leaves a real defect in use** by classing it a "risk", or the five kinds
  of risk fixed before use are wide enough that everything is fixed before use and the
  review-fix loop he named resumes.
- **The re-check rule stops a chain too early** (a fixed issue that needed a second look closes
  unseen) or never stops it.
- **The gate reads green while not checking**: `pointerscan` passes a pointer whose intent record has
  three labelled lines with nothing real in them, misses a second open pass on one subject, or calls
  a briefed pass unbriefed (or the reverse), so the "one open pass per subject" rule is enforced
  wrongly; or it blocks good commits in every child once wired to block.
- **The worker's re-run split loses the protection it was written to keep**: a brief lands with a
  re-run line that fails from where it says to run it, because the line was the orchestrator's and
  no one ran it, or the test bound is broken by a brief-writer running heavy suites in parallel.

## Scope and non-goals

The widest the work admits: the principal's words and picks, the decisions and readings the text
labels as the repo's, the doctrine text and every compressed copy of it, the gate's code and tests,
and real-world behaviour: how the bar and the gate behave on the board as it stands (exercised live,
read-only). Anything not named a non-goal is in scope; a non-goal that fences off the risk is a
finding.

**Non-goals:** `460/030` step 2 (ranking in the adopter's queue reader, not built) and the
registry line's move to `--staged --block` (owed after this pass) except as the text claims them;
`460/040`'s dequeue round as a set of decisions on individual passes (its use of the bar is in
scope as evidence of how the bar reads); the other passes' commits named above; the neighbouring
briefs written for this drain on overlapping surfaces (for example
`docs/reviews/2026-11-29-1930-pointer-bound-no-symbolic-ref-cold.md`), which are other passes.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, first. Is a three-question
   test answered by the author the right bar, when the author is the party whose judgement the
   review exists to check? Is the issue/risk split (shown happening vs not) the right line for "fix
   before use", and does severity rightly drop out of it? Is "one open pass per subject" right when
   a subject's passes have different risks? Is "the next drain by default" a rule about review or a
   scheduling convenience?
2. **Correctness & quality.** Each quoted word against its source; each "the repo's reading, not a
   ruling" label true; the grounding counts (42 passes, 35/4/3, 13 with no grounds, 8 passes for one
   instrument, 14 in a day; the drain-code chain `FL`, `RK`, `DV`, `PK`, `DP`) re-derived from the
   records they name where the tree lets you. The gate's code against its `tools/README.md` entry,
   its docstring, the `REVIEW.md` sentence that describes its shape, and its tests.
3. **Completeness / harvest.** Every surface that states the bar, the never list, the fix-before-use
   classes or the re-run split (V3): the brief skill, the review `plan` and `run` skills, the
   dispatch skeleton and its grounding table, `CONCURRENCY.md`'s landing step, `ECONOMICS.md`, the
   child templates (`docs/build/templates/`), `tools/README.md`. One home for each (V4). Do the
   sections agree with each other and with *Applying decisions to doctrine* (V5)? Mutate a scratch
   copy of `pointerscan.py` to find tests that stay green on a broken gate.
4. **Security & privacy**, mandatory. Design altitude: the bar narrows what is reviewed, so it is a
   narrowing of a detection; the five kinds of risk include "a security hole" and "harm to others";
   judge whether the text lets a security finding be classed a plain risk and left in use. Code
   altitude for `pointerscan`: it reads untrusted Markdown, follows links to intent records and
   shells out to `git`; check path handling for links that leave the repo (`../`, absolute paths,
   symlinks), regex cost on adversarial input, and argument handling in its `git` calls, against an
   open catalogue (OWASP ASVS V5 input handling, V12 files) rather than memory. `/security-review`
   reads the session's pending diff, not this landed delta: aim it at `tools/pointerscan.py` only by
   reproducing the diff in a scratch clone with a clean tree, never with this brief or its sibling
   dirty; otherwise discharge it in one line with grounds and do the code read by hand. A clean pass
   over the Markdown is definitionally empty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Each is a claim to damage with a probe or confirm by re-driving, never by reasoning alone.

- **A1.** Two sessions applying the bar to the same change reach the same answer. Probe: take three
  or four queued pointers on the board (titles only before phase 2 for items under
  `160-doctrine-review-owed/`; use other sections' items freely) and apply the three questions and
  the never list; say where the text does not decide.
- **A2.** The two-way narrowing test decides every narrowing it is written for. Probe: construct a
  narrowed detection whose "too tight" way is silent and whose "not holding" way is loud, and one
  where neither path is reached by a test; say what the text tells a session to do.
- **A3.** The fix-before-use rule and the re-check rule never contradict *Applying decisions to
  doctrine*'s cycle stop. Probe: walk the drain-code chain the section cites as grounding through
  both rules and say whether each pass was owed.
- **A4.** `pointerscan`'s bar check flags a new pointer whose linked intent record lacks the three
  labelled answers and lacks a `review: not warranted` line, and only then. Probe: build scratch
  repos (in your scratchpad) with pointers whose records carry each shape, including labels inside
  code fences, labels in a quoted block, answers of three words, and a link that resolves outside
  the repo.
- **A5.** "One open pass per subject" as the gate implements it matches the text: a second pointer
  is flagged only when an unbriefed open one overlaps its paths and it does not name that one, and
  a briefed pass is told apart from an unbriefed one by what briefing actually writes on the board.
  Probe: drive the gate on the board as it stands at your HEAD, read-only.
- **A6.** The re-run split keeps PF10's protection: every non-full-suite line is run by the writer
  from where the brief says, and the orchestrator runs the full-suite line before landing. Probe:
  find whether any surface says who records the full-suite result in the brief, and what happens to
  a brief whose orchestrator never runs it.
- **A7.** The next-drain default leaves no pass that is owed but never run, and no pass that runs
  before its delta is complete.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once at HEAD `78bf586e`, 2026-11-29 UTC, from
the place each names, niced and single-process. Read exit codes explicitly; check `uptime` first:
the machine was loaded (load average 18.7 on 12 cores) when these ran.

```
for c in f239dc3b ec294f16 641ec7d2 340e573f bbcbf273 27254070 a19daefb; do
  git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
cd tools && nice -n 10 python3 -m unittest test_pointerscan; cd ..
cd tools && nice -n 10 python3 -m unittest test_work_run_single_source; cd ..
cd tools && nice -n 10 python3 -m unittest test_subject_skills; cd ..
nice -n 10 python3 tools/pointerscan.py --selftest; echo "exit=$?"
```

Observed at `78bf586e`: every ancestor check exit 0; `test_pointerscan` ran 131 tests, OK, in
331 s under that load (give it a long timeout); `test_work_run_single_source` 13 tests, OK;
`test_subject_skills` 45 tests, OK; `pointerscan --selftest` "ok (0 failure(s))", exit 0.

**Full-suite line, for the orchestrator** (per `CONCURRENCY.md` § *Orchestrated queue runs*, the
rule under review; the brief-writer did not run it): `cd tools && nice -n 10 python3 -m unittest
discover -p 'test_*.py'`. The reviewer runs it too, once, foreground.
Observed for the brief-writer (`8a554ca5`, this line's runner under `CONCURRENCY.md`), once,
niced, single-process, from `tools/` at HEAD `78bf586e`, 2026-11-29 20:16–20:53 UTC (load
average 13–80 at start): `Ran 3737 tests in 2244.394s`, `OK`, exit 0.

**Live behaviour, read-only.** Run the gate on the board as it stands, from the worktree root:

```
nice -n 10 python3 tools/pointerscan.py --root . docs; echo "exit=$?"
nice -n 10 python3 tools/pointerscan.py --root . --base 3693786f docs; echo "exit=$?"
```

`3693786f` is the board commit just before `27254070`. Record counts and finding kinds (`--json`
gives `detector` and `bar` per finding), not finding text naming items barred to you. Observed at
`78bf586e`, on a working tree dirty only with this drain's brief-writers' item edits: against
`HEAD`, 951 roadmap files, 1235 items, 23 findings (18 `state`, 5 `grammar`), bar check "0 new
queued pass(es)", exit 0; against `3693786f`, the same coverage, 28 findings (18 `state`, 5
`grammar`, 5 `grammar` marked `bar`), bar check "6 new queued pass(es)", exit 0. Your tree will be
clean, so your counts may differ; say by how much and why.

## House rules for the pass

- **Live systems:** read-only. No push, no write to GitHub, no network service changed. A check that
  needs a write is marked NOT RUN, with why.
- Never print a secret or any personal data. This repo is PUBLIC: quote no private repo name, host,
  path or client; a child's record is described by class only.
- Name your own review worktree in the verdict; it is read-only to you except for THIS file. Other
  sessions may be live: touch nothing outside your worktree and scratchpad. Probes use scratch copies
  and scratch repos under your scratchpad, deleted when you finish.
- One heavy process at a time, foreground, niced, with a long timeout. Run tools as
  `python3 tools/<x>.py` from your worktree, never by bare name from `PATH`.
- **Rule 3 and rule 4:** the delta is self-authored doctrine (the gate included). Every finding is
  the principal's to decide: record all, apply nothing. Counsel per finding is welcome, labelled as
  counsel and kept beneath the finding. This pass is itself judged under the rule it reviews: class
  each finding issue or risk as the delta defines them, and say where that definition was hard to
  apply.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at 100 columns or fewer; NZ English.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (atelier's
`CLAUDE.md` step 4); the log is on rule 2's barred list. If you met any of it, disclose what.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, opened only after the reviewer's phase-1 findings are committed -->

Barred until phase 2 (rule 2): `docs/sessions/` (the authoring sessions' files
among them, one of which holds the bar's grounding annex), every prior
verdict in `docs/reviews/`, every item under `docs/roadmap/160-doctrine-review-owed/` beyond its
title, each delta commit's message body, and:

- **The intent records**, which carry the authors' account and each change's own answers to the
  bar:
  - `docs/roadmap/460-the-bar-before-a-fable-review-is-ordered-mike-comm/` (the whole section:
    `010` to `080` and its README);
  - `docs/roadmap/320-child-filed-findings-via-pointing-up/910-hand-up-dispatch-skeleton-test-bound-vs-brief-writer-re-run-lines.md`.
- **Prior verdicts on the same surfaces:**
  `docs/reviews/2026-11-09-0207-orchestrator-writes-the-pointer-cold.md` (the `CONCURRENCY.md`
  landing step) and `docs/reviews/2026-08-05-1238-pointer-grammar-b4-wiring-cold.md`
  (`pointerscan`'s grammar check and wiring).
- **The held sibling** (attack angles and seeded questions, by count: 10 questions, 3 facts), which
  the orchestrator holds outside the tree and releases after your act 1 is committed:
  `~/.claude/fable-held/atelier--2026-11-29-1933-review-bar-and-fix-before-use-cold.deferred.md`.

The delta's own text quotes the principal and cites the grounding; reading the delta is never
barred, but do not open an intent record to learn what a citation means.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/460-the-bar-before-a-fable-review-is-ordered-mike-comm \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/910-hand-up-dispatch-skeleton-test-bound-vs-brief-writer-re-run-lines.md \
  --also-exclude docs/reviews/2026-11-09-0207-orchestrator-writes-the-pointer-cold.md \
  --also-exclude docs/reviews/2026-08-05-1238-pointer-grammar-b4-wiring-cold.md \
  "Worst failure|not warranted|fixed before use|re-check|full-suite|open pass"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A7 and the
re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you
were spawned, your tier, any orchestrator, what you read, the UTC day); your method record, per
`REVIEW.md` § *The lifecycle* (what you examined, in what order, for which lens; every check with its
exact command or file and line and what it returned; every finding and non-finding with its evidence
and the criterion that decides it); per-lens answers; V1–V7 each answered or discharged with
grounds; a per-commit ledger (read body-free yes/no, findings by id); findings with stable IDs
(prefix `RB`: `RB1`, `RB2`, …), each with a severity (MAJOR / MODERATE / minor / note) and a class
(issue or risk, and which of the five kinds if any); an overall PASS / PASS-WITH-FINDINGS / FAIL
line with counts; a re-run ledger; a follow-up checklist. Then STOP: act 1 is committed, unrevised,
**before** the sibling is opened.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the delta commits' bodies;
append `### Reconcile` beneath your verdict, with notes against the sibling's questions and the
authors' accounts, any finding formed at reconcile marked as such, and the overall line restated.
Never revise act-1 text. Then fold the sibling in below the reconcile and delete the held copy.

---

# Verdict — act 1 (cold, written before the held sibling or any barred record was opened)

**PASS-WITH-FINDINGS** — 1 MAJOR, 8 MODERATE, 7 minor, 2 notes (18 findings, `RB1`–`RB18`).
Every finding is the principal's to decide (rule 3); nothing was applied.

## Provenance

- **Reviewer:** a fresh Fable session, exact model id `claude-fable-5-2`, started for this pass
  alone on 2026-12-13 UTC. Tier checked at selection by the orchestrator and stated to me in the
  spawn prompt.
- **Spawned by:** headless orchestrator session `818aadf7-c444-4aed-bb21-e6dbc1b93c07` (Opus 5.5),
  itself started by drain session `0c4e71bc-fe98-49a7-969d-5b0d98d7c08b` (Opus 5.5). Both are
  off-tier orchestrators under rule 4: they hold the context partition, form no finding and write
  no severity. Neither is on this brief's barred list. I was not started or instructed by
  `4ccec293`, `4ce066ba`, `9c5fa72c`, `f8dd3843`, `8a554ca5` or anything they started, and had no
  contact with any of them.
- **Order it runs under:** the principal's drain order of 2026-12-13, as the spawn prompt quotes it.
- **Worktree:** `<WORKTREE>` (the review worktree the orchestrator made for this pass), HEAD
  `c8ac2a6382ab71412a2ed7c33b03100d795d57f7`, which is the orchestrator's claim commit. I wrote
  this file and my review log, and nothing else. Scratch repos and copies lived under `<SCRATCH>`
  outside the tree and were deleted before this act was handed back.
- **Barred set:** as the brief's *Deferred reading* lists it, taken unchanged from the spawn
  prompt: session logs, prior verdicts, items under `160-doctrine-review-owed/` beyond titles, the
  `460` section, the `320/910` item, the delta commits' message bodies, and the held sibling,
  whose path had not been released to me when this act was written.
- **Release message:** none received before this act; it belongs to act 2's record.
- **The spawn prompt**, verbatim except that each absolute path is replaced by a named
  placeholder (`<WORKTREE>`, `<SCRATCH>`, `<REVIEW_LOG>`) and the lines are re-wrapped:

> You are the cold reviewer for one rule-4 review pass in the atelier repo (PUBLIC,
> mike548141/atelier).
>
> WHO YOU ARE AND WHAT TO REVIEW
> - Item: atelier `160/1880` (the review bar before a pass is queued, when a finding is fixed
>   before use, and a brief-writing worker's re-run lines; folds `160/1830`).
> - Your worktree (read-only to you except the brief file): `<WORKTREE>`. Use absolute paths and
>   `git -C "<WORKTREE>"`; never `cd` into it for git. When a brief line says `cd tools && ...`,
>   run it as a single command with an absolute cd in that same command, e.g. `cd
>   "<WORKTREE>/tools" && nice -n 10 /usr/bin/python3 -m unittest test_pointerscan`.
>   Double-quote every path in every shell command.
> - Brief: `<WORKTREE>/docs/reviews/2026-11-29-1933-review-bar-and-fix-before-use-cold.md`. Read
>   it in full first and follow it: its acceptance test, scope, lenses, A1–A7, re-run
>   obligation, house rules, deferred-reading bars and process. Read `docs/method/REVIEW.md` for
>   the verdict shape (the lifecycle, the standing checklist V1–V7, rules 1–4). Skip the
>   session-log step of the repo's read order: `docs/sessions/` is barred to you until act 2.
>
> PROVENANCE (state it in your verdict)
> - Tier: Fable, the newest version; tier checked at selection. State the exact model id you run
>   as.
> - You were spawned by headless orchestrator session 818aadf7-c444-4aed-bb21-e6dbc1b93c07 (Opus
>   5.5), itself started by drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5). Both
>   are rule-4 off-tier orchestrators: they hold the context partition, form no finding and
>   write no severity. Drain session 0c4e71bc wrote no brief and no delta and started no
>   brief-writer for this pass. Neither is on the brief's barred list.
> - You were not started or instructed by any barred session: `4ccec293`, `4ce066ba`,
>   `9c5fa72c`, `f8dd3843` (the authors, their workers and anything they started), nor
>   `8a554ca5` (the brief-writer) or its workers.
> - You run under the principal's drain order of 2026-12-13, verbatim: "If we have a working and
>   safe path to use API and/or batch API, there are any reviews that are suitable without
>   reducing the integrity or quality of reviews. You can do those reviews using Batch and API
>   from now for at least 100 dollars of API credit".
> - The orchestrator's claim commit on main is `c8ac2a63`; pin your own HEAD in the verdict
>   (`git -C ... rev-parse HEAD`).
>
> THE PARTITION
> The brief's held sibling (`.deferred.md`) is outside the tree on purpose and was never
> committed. Do not look for it in git history, other checkouts, other worktrees, scratchpads,
> ~/.claude or tmp. The orchestrator releases its path to you only after your act 1 is
> committed. The other deferred-reading bars in the brief (session logs, prior verdicts, items
> under 160-doctrine-review-owed beyond titles, the 460 section's intent records, the 320/910
> item, delta commit message bodies) hold until act 2. Use `tools/coldsweep.py` as the brief
> says for sweeps.
>
> WHAT YOU MAY WRITE
> - Only two files: the brief file above, and your review log (below). Nothing else in the
>   worktree. Scratch repos, scratch copies of `pointerscan.py` for mutation testing and probe
>   fixtures go under a scratch directory you create at `<SCRATCH>` (outside the worktree);
>   delete it when act 1 is done, and leave no captures there.
> - Act 1 goes below a `---` divider at the end of the brief. Update the brief's Status line
>   (never to "fold-in owed"). Keep prose wrapped at 100 columns or fewer, absolute ISO 8601
>   dates from `date -u`, NZ English. Verbatim source text that trips a date or spelling gate
>   takes the repo's allow marker; never edit a quote. Before finishing each act, run the repo's
>   own gates on the brief and fix your own text: `/usr/bin/python3 tools/datescan.py`,
>   `spellscan.py`, `wrapscan.py`, `linkscan.py` (check each tool's `--help` for its arguments;
>   run with `--root` pointing at the worktree). The link to the sibling in the brief points at
>   a path outside the tree; leave it for the orchestrator to fix at the fold.
> - Finding IDs prefix `RB` (RB1, RB2, ...), each with severity (MAJOR / MODERATE / minor /
>   note) and class (issue or risk, and which of the five kinds if any), as the brief's Process
>   section says. Every finding is the principal's to decide (rule 3): record all, apply
>   nothing; counsel beneath each finding, labelled counsel.
>
> WHAT YOU MUST NOT DO
> - No commit, no push, no write to GitHub or any network service. The orchestrator commits.
> - No GUI apps. Use `/usr/bin/python3` (macOS has no `timeout`). Never print a secret or
>   personal data. This repo is PUBLIC: in your text name no private repo, host, path or client,
>   no session NAME (only session ids), and no estate fact; a child's record is described by
>   class only.
> - LIVE SYSTEMS: read-only reads of live systems are allowed as the review needs them (the
>   principal, 2026-11-09, verbatim: "reads of live systems is fine as needed, Reviews that need
>   writes should be de-priortised"). A read means nothing on the target changes; if a verb's
>   effect is unsure, treat it as a write. No live writes of any kind; a check that would need
>   one is marked NOT RUN with the reason. Allowlist fields before printing, because provider
>   reads can carry credentials; never dump a user, key or certificate object raw.
> - `/security-review` reads the session's pending diff, not this landed delta. Do not run it in
>   this worktree (the brief file will be dirty). Either reproduce the `pointerscan` diff in a
>   scratch clone with a clean tree, or discharge it in one line with grounds and do the code
>   read by hand, as the brief says.
>
> LOAD (the principal's standing instruction: keep this 16 GB laptop from crashing; several
> passes run at once)
> - Check `uptime` before each heavy run. Run every test suite under `nice -n 10`, one suite at
>   a time, single process (no xdist, `-n auto` or parallel runners), foreground, with a long
>   timeout (the Bash tool's maximum is 600000 ms; for a longer run use `run_in_background` and
>   poll by reading its output file, still one at a time). Prefer the targeted tests a finding
>   needs over the whole suite.
> - The brief asks you to run the full-suite line once (`unittest discover -p 'test_*.py'` from
>   `tools/`); it took about 37 minutes under load before. Run it once, niced, in the background
>   with output to a file under your scratch dir, while you do read-only work; do not start a
>   second heavy process until it ends. If the load average is above 24 when you would start it,
>   wait and re-check rather than start; if it still cannot run before you finish act 1, mark it
>   NOT RUN with the reason.
>
> REFUSED TOOL CALLS
> If any tool call is refused by a hook or a settings deny rule, do not stop: rephrase the call
> or mark the check NOT RUN with the reason, and note every refusal in your review log (the
> tool, what it was for, what you did instead).
>
> REVIEW LOG (the principal, 2026-11-16: a review's work must be open and checkable once it is
> complete)
> Keep a running work log at `<REVIEW_LOG>`, the one file outside the brief you may write.
> Commands, files and evidence only. As you work, append: each step you took (the command run,
> or the file and line range read) and what it showed; each candidate finding with that evidence
> and the rule or requirement it breaks; each item you checked and found sound, with that
> evidence. Enough detail that someone else could repeat the steps. It is the audit trail of the
> review and what you read first if you are interrupted; the verdict itself goes only in the
> brief. No secrets or live captures in it. The partition still holds: your act 1 entries are
> written before the sibling is released. It is private while the pass runs and is folded
> verbatim into the review afterwards.
>
> HOW TO FINISH ACT 1
> Write act 1 in full into the brief, run the gates, delete your scratch directory, then end
> your reply with: the verdict line, the tally, the brief path, and the exact words "ACT 1
> SAVED". Then wait: the orchestrator commits act 1 and sends you the held sibling's path by
> message for act 2 (the reconcile: append `### Reconcile` beneath your verdict, never revising
> act 1 text; then end with "ACT 2 SAVED"). For act 2, do NOT copy the sibling into the brief
> and do NOT delete the held copy: the orchestrator folds it in and removes it.
>

### Disclosures

1. **A hand-written exclusion failed once.** One `grep -rn -i 'brief written'` with a
   hand-written `grep -v` (the trap rule 2 names: the printed paths carried no `./` prefix) showed
   me about eleven lines from items under `160-doctrine-review-owed/`. Each was a stamp of the
   form "BRIEF WRITTEN, a date, by session …": routing text, no finding and no verdict text. I did
   not open the saved full output. It steered one thing, and usefully: it showed that older
   briefings wrote a stamp the gate's pattern matches (`RB1`). Every later sweep used `coldsweep`.
2. **Mechanical reads of barred files, by script, counts and routing words only.** To test A5 I
   ran scripts that (a) called the gate's own `open_unbriefed` on every board item, (b) read the
   first twelve lines of each file in `docs/reviews/` for its `Board:` and `Status:` lines, and
   (c) printed the two words either side of "brief" in the pointers the gate calls unbriefed.
   I saw status stamps ("BRIEF ONLY, not yet run. Briefed … by …") and no evaluative text.
3. **Records of other sections read freely**, as the brief allows: the intent records linked by
   the seventeen pointers queued since the gate landed (only their bar-answer lines, by script,
   skipping any in the `460` or `160` sections or `320/910`), and the first lines of `210/660`.
4. **Onramp reads before the brief:** the repo's `CLAUDE.md` and the user-level instruction files
   the harness loads (private context this verdict does not carry), the commit subjects in the
   harness's status block (two were other passes' fold subjects with their verdict words and
   counts; none about this delta). I skipped the session-log step.
5. **The brief as evidence.** The brief was written under the re-run split it asks me to judge;
   I used its own re-run paragraph as evidence in `RB14`.
6. **No tool call was refused** by a hook or a deny rule.

## Scope

The seven delta commits, read body-free, and the text they wrote as it stands at my HEAD.
Later commits on the same paths that I met and did not review except where they touch the
delta's lines: `7f144324` (2026-11-30, *A borderline result counts as owed*, inside the bar's
section; I cite it where it changes an answer), `29e21532` (rule 4, newest model), `865b430d` and
`8888bcc6` (`pointerscan`), `1de3ef1f`, `8ba72964` and `c6275a20` (`CONCURRENCY.md` and the
dispatch skeleton). None undoes a delta line. Non-goals honoured as written.

## Method record

Order of work, with the lens or assumption each step served. Commands ran from the worktree root
unless a `cd` is shown; `python3` was `/usr/bin/python3` throughout.

1. **Floor.** `git rev-parse HEAD`; the seven `git merge-base --is-ancestor <sha> HEAD` checks,
   all exit 0. Started the full-suite line in the background (re-run ledger).
2. **Reading (lenses 1, 2).** `docs/method/REVIEW.md` lines 25–325 and 418–1089 at HEAD. Each
   delta commit with `python3 tools/coldsweep.py --root <WORKTREE> --commit <sha> --path
   docs/method --path skills --path CHANGELOG.md` (`27254070` with `--path tools` added).
   `tools/pointerscan.py` lines 73–260 (docstring) and 835–1380 (the gate), `main` at 1620–1700;
   `tools/README.md` lines 1903–1945; `tools/floor.py` lines 1096–1124 (the registry entry);
   the bar tests' fixtures and the second-pointer tests in `tools/test_pointerscan.py`.
3. **Live behaviour (A5, lens 2).** The two brief lines, the second with `--json`; then scripts
   over the JSON and the board (disclosure 2). Results under *Live behaviour* below.
4. **Probes (A4, A5, lens 4).** Twenty-six scratch-repo cases built with the test module's own
   `_Repo` and `pointer` helpers, calling `pointerscan.bar_scan`; bounded timing cases; six
   option-shaped `--base` values. Results under each finding and in *Checks that came back sound*.
5. **Mirror sweep (lens 3, V3, V4).** The brief's `coldsweep` line with its five
   `--also-exclude` paths and the pattern widened to `Worst failure|not warranted|fixed before
   use|re-check|full-suite|open pass|earns a review|three questions|review bar`: exit 0, 298 hits
   over 867 files, 1139 excluded. Read every hit in `skills/`, `docs/build/templates/`,
   `docs/method/` and `tools/reviewscan.py`.
6. **Measures (lens 1, A1, A7).** `git log --diff-filter=A --name-only -- 'docs/roadmap/160-*/*.md'`
   counted by ISO week; `git log -p -- docs/roadmap` filtered to added `review: not warranted`
   lines before and after `ec294f16`; a script listing open `160` items, their queue state and
   whether a brief names them.
7. **Doctrine walk (lens 1, A1–A3, A6, A7, V5).** By reading, each claim tied to a line and,
   where the tree allowed, to a live instance.
8. **Mutation (lens 3).** A scratch copy of `tools/`, twenty mutants of the gate, the six `Bar*`
   test classes run against each. Results in `RB17`.
9. **Left out, and why.** The grounding counts (42; 35/4/3; 13; 8; 14) and the drain-code chain
   (`FL`, `RK`, `DV`, `PK`, `DP`) cannot be re-derived before act 2: every record they name is
   barred. I checked only that 35 + 4 + 3 = 42. Each of the principal's quoted words likewise has
   its source in a barred record, except one: *"Put it on the board to work on as a low priority
   until it is evidenced as an issue"*, which `210/660` carries word for word. The rest is act 2's.
   `/security-review` was not run: it reads a session's pending diff, the delta is landed, and my
   tree was dirty with this file; the code read and the probes in `RB15` stand in.

### Live behaviour

| Run | Coverage | Findings | Bar check | Exit |
| --- | --- | --- | --- | --- |
| `pointerscan.py --root . docs` | 1004 files, 1288 items | 33 (28 `state`, 5 `grammar`) | 0 new, against `HEAD` | 0 |
| `… --base 3693786f --json docs` | the same | 49 (28 `state`, 5 `grammar`, 16 `grammar` marked `bar`) | 17 new | 0 |

Against the brief's figures (951 files, 1235 items, 23 and 28 findings, 6 new): 53 more files
and items and 10 more `state` findings, because the board grew over the fourteen days between;
11 more new pointers, because eleven more passes were queued after the brief was written.

The sixteen bar findings sit on twelve of the seventeen new pointers:

- five pointers whose record lacks all three answers: `160/1950`, `160/1960`, `160/1970`,
  `160/1990`, `160/2010`;
- eleven "second pass on a subject with an open, unbriefed one": `160/1900`, `160/1920`,
  `160/1930`, `160/1950`, `160/1970`, `160/1980`, `160/2010`, `160/2030`, `160/2040`,
  `160/2050`, `160/2060`, against the siblings `160/1570`, `160/1620`, `160/1640`, `160/1670`
  and `160/1680`.

### Re-run ledger

| Line | Brief's figure at `78bf586e` | This pass, at `c8ac2a63` |
| --- | --- | --- |
| seven `merge-base --is-ancestor` checks | exit 0 each | exit 0 each |
| `cd tools && nice -n 10 python3 -m unittest test_pointerscan` | 131 tests, OK | 131 tests, OK, exit 0 (42.8 s) |
| `… test_work_run_single_source` | 13 tests, OK | 13 tests, OK, exit 0 |
| `… test_subject_skills` | 45 tests, OK | 47 tests, OK, exit 0 (two added since) |
| `python3 tools/pointerscan.py --selftest` | "ok (0 failure(s))", exit 0 | the same, exit 0 |
| full-suite line, `unittest discover -p 'test_*.py'` | 3737 tests, OK, exit 0 | see below |
| the two live lines | 23 and 28 findings, 0 and 6 new | 33 and 49 findings, 0 and 17 new (table above) |

The full-suite line ran once, niced, single process, in the background, from `tools/`, load
average 6.9 at the start and over 100 for part of the run (other passes on the machine). Under
`/usr/bin/python3`, the interpreter the spawn prompt named (version 3.9): `Ran 3240 tests in
1591.584s`, `FAILED (errors=6)`, exit 1. All six errors are import-time and all are the
interpreter: `test_floor` and `test_floorfleet` raise "this suite needs Python 3.11 or later,
found 3.9. Run it with python3.12", and `test_archivecut`, `test_personal_data`, `test_precommit`
and `test_sweepscan` fail on the same version boundary (a `str | None` annotation evaluated at
import). No test that loaded failed. I then ran those six modules, and only those, under the
`python3` on `PATH` (the brief's own line; version 3.14), niced, single process:
`Ran 552 tests in 517.161s`, `OK`. Together 3792 tests, none failing (the brief's 3737 plus what
landed since). Running the six on a second interpreter departs from the spawn prompt's
"use `/usr/bin/python3`"; the suite's own guard asks for it, and I disclose it here.
The three targeted lines above ran under `/usr/bin/python3`; the commit hook runs the gate under
that interpreter, so that is the plane that matters for `pointerscan`.

## Findings

Classes follow the delta's own definitions: an **issue** has its failure shown happening (a
command, a red test or a live instance); anything else is a **risk**, and I name which of the
five kinds it is where one fits. Where the definition was hard to apply I say so; `RB5` and `RB8`
are about that difficulty.

### RB1 — MAJOR · issue (live instance and probe); also the *silent* kind

**The gate cannot tell a briefed pass from an unbriefed one on the board as it is written.**

`open_unbriefed` (`tools/pointerscan.py` 1182–1191) calls a pointer briefed when its body matches
`\bbrief\s+written\b`. The board's briefing stamp since the 2026-11-30 drain reads "⏳ **Review:**
brief […], BRIEF ONLY, not yet run. Briefed <date> by …", which does not match. No doctrine or
skill fixes the stamp's wording; the test (`test_a_briefed_open_pass_is_not_widened`) pins the
pattern against a fixture that writes "Brief written", so it stays green.

Evidence:

- At HEAD the gate reads 21 pointers as open and unbriefed. A brief file names every one of the 21
  on its `Board:` line (20 with `Status: BRIEF ONLY`, one "briefed and not yet run"). The gate is
  wrong on 21 of 21.
- Of the eleven live "second pass" findings, seven were false when the pointer landed: the
  sibling's brief file was added before the new pointer was (`160/1970`, `160/1980`, `160/2010`,
  `160/2030`, `160/2040`, `160/2050`, `160/2060`; `git log --diff-filter=A` on both files). The
  gate told each of those landings to "widen that pointer's delta", which the rule forbids once a
  brief pins the delta.
- Probe P7: the same scratch pointer stamped "Brief written" or "BRIEF WRITTEN" is exempt;
  stamped in the live board's words it is flagged.

Why MAJOR: this is one of the brief's named worst failures, at a rate of 100 % on the live board.
Followed, the advice puts a change inside a pass whose brief does not cover it, so the change
looks queued and is never reviewed. And the registry line's move to `--staged --block`, which the
delta says is owed after this pass, would on this evidence block a good commit seven times in
eleven.

*Counsel:* decide the briefed state from something briefing must write, not from prose. Either
the rule names one stamp and `/atelier:review brief` writes it, or the gate looks for a
`docs/reviews/` file whose `Board:` line names the item (the join my script used; it found all
21). Do not move the registry line to block before this is fixed and re-driven on the live board.

### RB2 — MODERATE · issue (live instances); the *silent* kind

**As wired, the gate holds neither rule, and its CI line can never find anything.**

Since `27254070` landed, seventeen passes were queued. Five link records with no bar answer in
any shape (a search of each record for "commitment", "worst failure", "floor misses", "not
warranted" and "review bar" returns nothing); they landed on 2026-11-30 and 2026-12-01, after
both the rule and the gate. Four more (`160/1900`, `160/1920`, `160/1930`, `160/1950`) opened a
second pointer while the sibling the gate names was still unbriefed, and do not name it. So eight
of seventeen landings (one is in both lists) broke a rule the gate reported on and nothing stopped.

Two reasons, both in the wiring. The hook runs the tool warn-only, and a headless worker or an
orchestrator landing a commit has no reader for a warning. And the CI plane's arguments
(`tools/floor.py`, the registry entry: `--root {root} {scope}`) leave `--base` at `HEAD`, so in
a clean checkout nothing is ever new (probe P12: the same failing pointer, once committed, gives
"0 new queued pass(es)"). CI still prints a `bar check:` line and, on a clean board, "✓ pointerscan
clean". `tools/README.md` says the gate "reports and blocks nothing" at the hook; no surface says
the CI line is structurally empty. The planned `--staged --block` covers the hook only: a commit
made with the hook skipped, or in a checkout with no hook, is never read by anything afterwards.

*Counsel:* give the CI plane a real base (the push's parent, or the merge base with the default
branch) so the gate reads what a push added; say in the README what each plane can see. Whether
the eight landings above are sent back or left is his call; five of them are plain breaches of
the bar.

### RB3 — MODERATE · issue (live instances and probe); the *silent* kind

**A queued pass goes green on a line that says no review is warranted.**

`record_gaps` returns no gap when the linked record carries `review: not warranted — …`, whatever
the pointer does. So a new pointer that queues a pass passes the gate because its record says a
pass is not owed. Live: `160/1920` (its record's not-warranted line is about other parts of that
item) and `160/1930` (its record: "a finding filed for consideration, taking no decision"). Probe
P17 reproduces it; P18 shows a line that merely quotes the rule ("review: not warranted —
<grounds> is what the rule says to write") also passes.

The sentence in `REVIEW.md` that describes the gate reads either way: "a new pointer whose linked
record has no such line, or no `review: not warranted` line, is flagged".

*Counsel:* for a pointer that queues a pass, accept the three answers only. The not-warranted
line is the decline path, and the gate has no decline to read (it reads pointers); say so.

### RB4 — MODERATE · risk (plain); evidence that would raise it is named

**The third question has an answer that fits any code, and the gate accepts filler.**

Lens 1, A1. The bar rests on the author answering "why the floor misses it" honestly. The
question presupposes that the floor does miss it, and the dispatch skeleton asks every worker to
answer it. Of the ten new pointers whose records carry answers, all ten give the third answer in
one family: the tests cover what the author thought of, use stubs or fixtures, or a wrong result
looks right. That is true of every tested program, so it does not separate the work the
commission called "work that simply should not qualify" from the rest. The gate adds nothing
here by design ("not that it is a good one"): probe P2 passes a record whose three answers are
the rule's own question text, and P3 passes "tbd tbd tbd tbd".

Against that, and measured: the bar did change behaviour. New `160` items per ISO week ran 20,
41, 27, 22 in the four weeks to the bar's landing and 11 and 2 after; added `review: not
warranted` lines under `docs/roadmap` went from 5 (in the 17 days and 751 commits before) to 26
(in the 17 days and 316 commits after). So the written decline is being used. What the numbers
cannot show is whether the passes still queued are the right ones.

Where the text did not decide for me (A1): a new detector added to a reviewed, tested scanner
(`160/1930`'s subject) is not a "fix", so the never list does not reach it, and its miss is silent
like every detector's, so question 3 is always answerable. The later borderline paragraph
(`7f144324`) then tips every such case to owed. I expect two sessions to agree on such a change,
and to agree on "owed" every time, which is the earlier state for tools.

*Evidence that would raise it:* a dequeue round or a drain in which he says of passes queued
with all three answers that they should not have qualified.
*Counsel:* reword question 3 so that "nothing; the floor catches it" is an ordinary answer, and
name the generic answer ("the tests only cover what I thought of") as reach-like: true of
everything, so not an answer on its own.

### RB5 — MODERATE · issue (this verdict is the instance)

**"Fixed before the work is next used" cannot be met for work already in use, and rule 3
forbids the fix meanwhile.**

The section says an issue "is fixed, and the fix proven, before the work is next used". Doctrine
text and a gate on `main` are used by every session at every commit from the moment they land.
A cold pass runs at the next drain (this one ran sixteen days after the delta's last commit),
and its findings on self-authored doctrine are the principal's to decide, the author applying
nothing until he does (rule 3, lifecycle step 4). So for the class of work rule 4 exists for, an
issue found by a pass is in use before the pass, during it and until a ruling, and the text
names no interim step: not a revert, not a suspension, not an early ask. `RB1` is an issue in a
gate that ran at every commit hook while this verdict was being written.

The same paragraph leaves "used" undefined. It fits work with discrete uses (the drain code of
the grounding: used at the next drain). It does not say what the next use of a rule is.

*Counsel:* say what "next used" means for a rule or gate already binding, and give the interim
step for an issue on self-authored doctrine: the section's own early ask ("work that should not
be used before the pass") turned round, so that an issue of one of the five kinds goes to him at
once and not at the next batch of rulings.

### RB6 — MODERATE · issue (two lines that disagree on the section's own grounding case)

**The bar and the re-check rule give opposite answers for a fix that itself changes a guard.**

The bar: a change that narrows or changes what a guard accepts is judged both ways, and "either
silent: … a pass is owed, or the change joins the subject's open pass". The never list exempts
only "a fix whose failure is loud". The re-check rule: "The fixes of a pass with no such MAJOR
close by lifecycle step 5, each fix exercised, with no further pass."

A3, walked on the chain the section cites. `FL` failed with 2 MAJOR; its fixes earned `RK`
(0 MAJOR), which closes the chain. The fixes after `RK`, and after `PK`, changed a guard. By the
re-check rule no pass was owed on them. By the bar, each such fix is a guard change whose
not-holding way is silent, so a pass is owed or it joins an open one. The section's own example
shows what rides on the difference: `DP`, a pass the re-check rule says was not owed, found
`DP1`, "a guard passing launches it denied before the fix". The text is candid that under its
reading that pass would not have run, and puts the reading to him. What it does not do is say
which rule governs a fix that is itself a bar-meeting change, so a session fixing findings can
cite either.

*Counsel:* one sentence deciding it. My reading of his words is that the stop is about loops on
unproven risks; a fix that widens what a guard lets through is new work with its own silent
failure, and I would let the bar govern it (it joins the subject's open pass, or opens one),
with the re-check rule governing only whether the *fixes as fixes* get a second look.

### RB7 — MODERATE · risk; the *security hole* kind, by reasoning

**The text lets a security hole found by reading be left in use as a plain risk.**

Lens 4, design altitude. The five kinds include a security hole, with the right reason ("an
attacker would supply the evidence first"). The closing paragraph then requires, for every kind,
"a demonstration wherever one is possible", lets reasoning stand in only "where the
demonstration would itself cause the harm", and ends: "Without either, it is a risk like any
other". A constructed exploit is nearly always *possible*. It is often not *made*: a cold pass
under read-only house rules (this one) may not write to a live system, and no line says who owes
the demonstration. A reviewer who reasons to a hole and cannot build the case within the pass
has, on the text, found a plain risk: a low-priority board item, the work used meanwhile, and no
re-check of whatever is fixed.

I could not show this happening without reading barred verdicts, so it is a risk; it is fixed
before use, on the section's own terms, only if my reasoning here counts as "reasoning shown in
the decision". That I cannot tell which is `RB8`.

*Counsel:* for the security kind (and harm to others), let reasoned grounds stand wherever the
demonstration was not made, whatever the cause, and put the duty to build the case on whoever
weighs the finding before it is classed down.

### RB8 — minor · risk (plain)

**The five kinds reduce to one case, and the paragraph reads two ways.**

"Some risks are fixed before use all the same" — then each needs a demonstration where possible,
"which makes it an issue", and without one it is "a risk like any other". Read strictly, the only
risk ever fixed before use is one whose demonstration would itself cause the harm. Read by the
bullets, a silent failure is fixed before use because it is silent. A probe that shows a silent
failure is almost always possible, so the *Silent* bullet never applies as a risk under the
strict reading and always applies under the loose one. Two sessions classing one finding can
differ, and the re-check rule ("an issue, or one of the five kinds of risk above") inherits the
doubt. Classing my own findings, I met it on `RB7`, `RB11` and `RB15`.

*Counsel:* state the rule once, in the order it is applied: demonstrated, an issue; not
demonstrated but one of the five kinds with reasons shown, fixed before use; otherwise plain.

### RB9 — MODERATE · issue (shown by sweep)

**The fix-before-use classes reach no skill, and four mirror sites still state the review line
without the bar (V3).**

- No file under `skills/` mentions "fixed before use", an issue-or-risk class or the re-check
  rule (sweep: 0 hits). `skills/review/brief.md` line 169 still tells the author to record
  `[fixed]`, `[backlog]` or `[rejected: grounds]`, with no class; `run.md` and `plan.md` say
  nothing of how a verdict's findings are put to him by class. Lifecycle step 4 and the section
  both say the decision and the ask name each finding's class. The one place a reviewer was told
  to class findings in this pass was this brief.
- The child templates `docs/build/templates/docs/roadmap/README.md` (lines 51–54) and
  `…/decisions/README.md` (lines 19–22), atelier's own `docs/roadmap/README.md` (the home of
  "the review-pointer rules" the child template points at), and the docstring of
  `tools/reviewscan.py` (lines 53–56, which paraphrases the old blockquote) all still give the
  review line as "a queued pointer, or not warranted", with no word that queuing now needs the
  three answers. `REVIEW.md`'s blockquote was changed by this delta; these copies were not.

*Counsel:* add the class to the skill's decision step and to the run skill's fold and ask; sweep
the four copies.

### RB10 — MODERATE · issue (two paragraphs of one section)

**"An owed review waits for the next drain" sits beside an inline path it does not reconcile.**

*When to review — inline or batched* opens "Both are sanctioned for routine work; pick per cost
and how blocking the result is", and its first bullet has the building session spawn the review
as a background agent "when economics allow". The paragraph this delta added says a pass the bar
owes is in the drain queue "from the moment its pointer lands", that a session "asks only to
propose running one sooner", and quotes him: "all reviews go into the queue for the next drain
by default". For routine, non-doctrine work that meets the bar the section now gives two
defaults, and an inline spawn spends review budget on the session's own choice, which is what
his words withdraw. The added paragraph is labelled with his words; the bullet above it was left
as it stood.

*Counsel:* say whether the inline path survives, and if it does, for what (a non-review-tier
self-check that is not "a review" in his sense, or nothing).

### RB11 — minor · issue (probe); the *silent* kind

**On a one-file board the second-pointer check never fires; the review-owed section is found by
the number 160.**

`_bar_reasons` skips every sibling in the new pointer's own file (`if srel == rel: continue`), so
where a repo keeps its queue in a single `ROADMAP.md`, two pointers on one subject are never
compared (probe P6: 2 siblings seen, no finding). And "any open item newly added to a
review-owed section" is read by `_REVIEW_OWED_DIR`, a pattern on `160-`, atelier's own section
number. Both make the gate quieter in a child laid out differently, with the same green line.

*Counsel:* compare by item, not by file; take the section from the floor's config or drop the
number.

### RB12 — minor · risk (plain)

**The two-way test does not define "too tight" for a narrowed detection.**

A2. Narrowing a grant or a guard makes it stricter; narrowing a detection makes it looser. The
text's "too tight" ("it refuses what it should allow") has no meaning for a detection that now
flags less; its "not holding" bullet covers the detection's one new failure (a true case now
missed). A session told to "name both ways" of a narrowed detection has only one to name, and
the brief's first constructed case (too tight silent, not holding loud) cannot be built for it.
The second case (neither way reached by a test) the text does decide: both silent, a pass is
owed. For the first, at the delta's own text there is no answer; `7f144324` later sends it to
owed.

*Counsel:* for a detection, name the pair as "still too wide" (loud: the false flag that
prompted the change) and "now misses" (silent unless a test pins the true case).

### RB13 — minor · issue (two paragraphs of one README)

**`tools/README.md` says the tool "lints no field into existence anywhere" beneath a gate that
demands three labelled lines.**

The paragraph after the gate's description still says so, and that the tool only "forbids
content". The module docstring (lines 73–78) was updated and leaves the question to this pass:
is the gate the rung the 2026-07-18 decision refused? My answer: not the same rung. That decision
refused a lint under every roadmap heading, which would fire on prose; this fires only on a new
pointer, a self-identifying act. But it is a lint that demands content, the README should say
so, and the refused lint's stated danger (a check "trained away") is live here: `RB4`'s filler.

### RB14 — minor · risk (plain)

**The re-run split names nobody to record the full-suite result, and bounds nothing where each
brief-writer has its own orchestrator.**

A6. `CONCURRENCY.md` and the skeleton say the worker names a full-suite line in its report and
the orchestrator "runs it before it lands the brief". No surface says who writes the observed
result into the brief, what happens when the run fails from where the brief says, or how a
reader tells a brief whose orchestrator never ran it; nothing checks. In this brief the
orchestrator did record it, unprompted, in a paragraph that calls the session both "the
brief-writer" (which "did not run it") and "this line's runner". And the bound the split protects
(four workers' suites drove the load to 310) is not kept one level up: that paragraph records a
37-minute full suite at a load average of 13 to 80, in a drain where several brief-writing
sessions each had one worker and each owed the same line.

*Evidence that would raise it:* a brief landed with a full-suite line no one ran, or a load
incident traced to parallel brief-writers' suites.
*Counsel:* one clause: the orchestrator writes the result under the line, and a drain of
brief-writers runs full-suite lines one at a time across the drain, or leaves them to the
reviewer.

### RB15 — minor · risk; robustness and security of the gate's input handling

Lens 4, code altitude, against OWASP ASVS V5 (input handling) and V12 (files). The gate reads
Markdown a hand-up or a merge can bring in, follows links and calls `git`.

- **Quadratic link pattern (shown).** `intent_links` on a pointer body of repeated `](`: 2,000
  pairs 1.7 s, 4,000 pairs 6.1 s, 8,000 pairs over 20 s. Sixteen kilobytes in one item stalls
  every commit hook that reads the board. `record_gaps` is mildly quadratic on repeated short
  label lines (1 s at 8,000 lines).
- **Symlink followed on one plane only (shown).** A tracked symlink ending `.md` that points
  outside the repo is read and accepted as an intent record on the working-tree plane; on
  `--staged` it is not (the blob is the link text). The read leaks nothing but which labels the
  target lacks. Links with `../` or an absolute path are refused on both planes (P4a, P4b), with
  the message "names no intent record", which misdescribes them.
- **A newline in a tracked roadmap file's name desyncs `_blobs` (shown, staged plane).** The
  name splits into two requests to `git cat-file --batch`; in probe P20 two of three files were
  dropped and one file's text came back under another's path.
- **Labels the docstring says are not read, that are (shown):** inside a multi-line HTML
  comment, inside an indented code block, and inside a `>` quotation (P15, P11, P1). And one
  shape a writer would expect to pass that does not: answers as sub-bullets under a bare label
  (P13).

None is exploitable for more than a stalled hook or a wrong green on a self-inflicted layout;
together they are the gate's untested edge.

### RB16 — minor · issue (labelling; to be checked against the intent records in act 2)

**Three readings in the bar are the session's design and carry no label.**

The text is careful with the two readings it put to him and with the five kinds ("answers, not
his own wording"). It is not with three others that go past his commission, which asked for "a
clearer bar or definition": that rule 3's definition is not a trigger (this narrows what rule 4,
his 2026-07-15 ruling, was read to cover), the never list, and one open pass per subject. Each
is written as settled doctrine with no "the repo's reading" label and no pointer to an ask. The
brief's acceptance test makes an unlabelled reading beyond his words a finding. If the intent
records show he was asked and picked, the fix is a label; if not, three asks.

### RB17 — note · test gaps found by mutation

A scratch copy of `tools/`, one change at a time to `pointerscan.py`, the six `Bar*` test classes
run against each (`python3 -B -m unittest test_pointerscan.BarAnswersTest …`); the unchanged copy
passes. Twelve of twenty mutants were killed (the briefed pattern, the `reviews/` exclusion, the
repo-escape refusal, the review-owed section rule, the rename rule, both `--block` exit codes, the
allow marker, the staged record read, the not-warranted line, the reworded-pointer rule, untracked
files). Eight survived, so these behaviours are stated in the docstring and pinned by no test:

- the answer floor of four words (a floor of two passes every test), and the grounds floor of
  three (a floor of one passes);
- the "bare top-level directory is too broad" clause of `_paths_overlap`: removing it changes
  nothing, because the test's delta `tools` is dropped earlier by `_norm_path`; the clause is
  reached only by `tools/` with its slash, which no test writes;
- with several intent links, "any one record with the answers passes" (making the last link
  decide passes);
- the exemption by the sibling's file name (the board-ref exemption alone passes);
- the same-file sibling skip (`RB11`: no test has two pointers in one file, either way);
- that a ticked `[x]` sibling is not an open pass; and that an open sibling must be in the queued
  state.

The tests are otherwise thorough for the shapes they name. The gap that mattered, `RB1`, is not
a missing test but a test that pins the code to a fixture instead of to the board's wording.

### RB18 — note · lens 1 on "one open pass per subject"

The rule turns the unit of review from a change into whatever accumulates on a file before a
brief is written. This pass is the worked case: seven commits by four sessions, a folded pass,
about 300 lines of doctrine and 720 of code, on a "subject" (`REVIEW.md`) that every doctrine
change shares. The gate's subject test (shared delta path) makes `REVIEW.md` and
`tools/floor.py` single subjects; five of the eleven live second-pass findings share one of
those two. Fewer, larger, later passes is what the commission's grounding ("8 passes for one
instrument") asked for; the cost is that a narrow, urgent change waits inside a broad one and a
verdict's overall line covers unrelated risks. No finding; a trade to keep in view when the gate
blocks.

## Per-lens answers

1. **Approach and assumptions.** The load-bearing assumptions I named before reading the brief's
   list: (a) an author can answer question 3 against interest (`RB4`: it has a universal answer;
   the measured fall in queuing says the written decline still helps); (b) "shown happening" is
   the right line for fix-before-use (sound for code with discrete uses; `RB5`, `RB7` and `RB8`
   are where it strains: work already in use, security, and prose findings, where "shown" is a
   pair of quoted lines); (c) board prose is stable enough for a gate to read state from
   (`RB1`: false); (d) a warn-only hook reaches every landing (`RB2`: false); (e) severity can
   drop out (yes for the fix-before-use decision; the text rightly keeps it for the re-check and
   labels that as its own reading); (f) the next-drain default is his own words and a scheduling
   rule, not a review rule: it decides when, and the section says use is not gated meanwhile,
   which is his choice and stated as such.
2. **Correctness and quality.** The gate does what its docstring says on the shapes its tests
   pin; it departs from the text on briefed state (`RB1`), the not-warranted line (`RB3`) and the
   one-file board (`RB11`). The README contradicts itself once (`RB13`). The "repo's reading"
   labels that exist are true to the text around them; three readings lack one (`RB16`). Quotes
   and counts wait for act 2, bar the one verified.
3. **Completeness.** `RB9` (skills and four mirror sites), `RB10`, `RB14`, `RB17`. One home each:
   the bar's home is `REVIEW.md`, and the copies in `ECONOMICS.md`, `CONCURRENCY.md`, the
   skeleton and the brief skill point back to it; the skill's copy is stamped.
4. **Security and privacy.** Design: `RB7`. Code: `RB15`; the `git` calls are sound (below).
   `/security-review` discharged with grounds in the method record. Privacy: the delta adds no
   personal data; the gate prints an item's first 120 characters and label names only.

## Standing checklist

- **V1** No claim stronger than its evidence: `RB2` (the CI line), `RB13`, `RB16`. The section's
  own grounding is candid about what its reading costs (`RB6`).
- **V2** Re-ran every line on the brief's list and the two live lines; ledger above.
- **V3** `RB9`.
- **V4** One home each; copies point back. No second source found.
- **V5** `RB3` (the "or" sentence), `RB5`, `RB6`, `RB10`, `RB13`. Cross-references checked for the
  rule reached: rules 3 and 4, lifecycle step 4, the cycle-stop paragraph and *Review the
  design*'s blockquote each reach the section they name, and that section holds the rule.
  `ECONOMICS.md` and `CONCURRENCY.md` reach *Whether work earns a review at all*; the skeleton's
  grounding table reaches § *Orchestrated queue runs*, which holds both lines.
- **V6** Lens 4 above.
- **V7** Provenance stated in the brief and repeated here, with the spawn prompt.

## A1–A7

- **A1** Not confirmed as written: sessions will agree, but on "owed" (`RB4`).
- **A2** Decides a guard or grant; does not define one of its two ways for a detection (`RB12`).
- **A3** Contradiction on fixes that are themselves guard changes (`RB6`); otherwise the two
  rules and the cycle stop agree, and the cycle-stop paragraph was updated to match.
- **A4** Holds for the plain shapes; departs on the not-warranted line (`RB3`), filler (`RB4`),
  and the edge shapes in `RB15`. A link leaving the repo is refused.
- **A5** False on the briefed test (`RB1`) and on one-file boards (`RB11`).
- **A6** The split is stated on four surfaces and agrees across them; who records the result and
  what bounds parallel orchestrators is unsaid (`RB14`).
- **A7** At HEAD no queued pass lacks a brief (21 queued, 21 briefed), and a brief pins its delta,
  so I found no pass owed-and-unbriefed and no pass running ahead of its delta. The queue has no
  ageing rule: the oldest queued, briefed pointer was added in ISO week 46 and had waited five
  weeks. That is the default working as he worded it, not a defect.

## Checks that came back sound

- Existing pointers are never failed: only files changed against the base are read (P10, P12 and
  the live `HEAD` run's "0 new").
- A missing base, or no git tree: "bar check: NOT RUN", exit 0 without `--block` and exit 2
  with it (run in a scratch directory with no repository).
- `--base` handling: `--output=<path>`, `-p`, `HEAD --output=<path>`, `HEAD;touch <path>`,
  `$(touch <path>)` and `--help` each end "is not a commit here"; no file was written. Every
  `git` call is an argument list with no shell, pathspecs follow `--`, and object specs are one
  argument.
- Links with `../`, an absolute path, a URL or a target under `reviews/` are not followed.
- A three-word answer, a `<placeholder>`, a fenced example, a heading-form label and a table row
  are not accepted (P3b, P14, P16 and the tests).
- `pointerscan --selftest`: "ok (0 failure(s))", exit 0.
- The bar's measured effect on queuing and on written declines (`RB4`).
- The re-run split reads the same in `CONCURRENCY.md`, `REVIEW.md`, the skeleton and the brief
  skill, and the skeleton's grounding table cites both items.
- The cycle-stop paragraph, rule 3, rule 4 and lifecycle step 4 each carry the pointer the delta
  says it added, and the wording agrees with the section pointed at.

## Per-commit ledger

| Commit | Read body-free | Findings |
| --- | --- | --- |
| `f239dc3b` | yes | `RB14` |
| `ec294f16` | yes | `RB4`, `RB5`, `RB9`, `RB16`, `RB18` |
| `641ec7d2` | yes | none of its own (its labels are true to the text) |
| `340e573f` | yes | `RB7`, `RB8` |
| `bbcbf273` | yes | `RB10` |
| `27254070` | yes | `RB1`, `RB2`, `RB3`, `RB11`, `RB13`, `RB15`, `RB17` |
| `a19daefb` | yes | `RB6`, `RB12` |

## Overall

**PASS-WITH-FINDINGS — 1 MAJOR (`RB1`), 8 MODERATE (`RB2`–`RB7`, `RB9`, `RB10`), 7 minor (`RB8`,
`RB11`–`RB16`), 2 notes (`RB17`, `RB18`).** By the delta's own classes: 10 issues, 6 risks, 2
notes; the MAJOR is an issue, so on the section's terms a re-check of its fix is owed.

The doctrine is a real improvement on what it replaced and its effect is measurable. It passes
because the bar, the issue/risk line and the next-drain default are each coherent and mostly
candid about what is his and what is the repo's. The findings cluster in two places: the gate,
which as built and wired enforces little and misreads the board's state, and the seams where the
new sections meet rule 3, the inline path and each other.

## Follow-up checklist (for the principal's rulings; nothing applied)

- [ ] `RB1` decide how "briefed" is read; hold the registry line's move to block until re-driven
      on the live board.
- [ ] `RB2` a real base for the CI plane; rule on the eight landings.
- [ ] `RB3` the not-warranted line is not grounds for a queued pass; fix the "or" sentence.
- [ ] `RB4` question 3's wording; the generic answer named.
- [ ] `RB5` "next used" for binding work; the interim step under rule 3.
- [ ] `RB6` which rule governs a fix that is a guard change.
- [ ] `RB7`, `RB8` restate the five kinds in the order applied; security by reasoning.
- [ ] `RB9` classes into the skills; sweep four mirror sites.
- [ ] `RB10` the inline path.
- [ ] `RB11`–`RB15` gate and text repairs as listed.
- [ ] `RB16` labels or asks, after act 2's check of the intent records.
- [ ] `RB17` tests for the surviving mutants.
- [ ] Act 2: quotes against their sources, the grounding counts, the chain, the commit bodies.
