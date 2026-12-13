# Cold review, second full pass — the bar before a pass is queued, when a finding is fixed before use, and a brief-writing worker's re-run lines (`160/2080`)

**Status: BRIEF ONLY, queued.** Written 2026-12-13 UTC by session `f1a8da96` (Opus 5.5) on the
principal's order of that day. It is for a local session on the principal's own machine, never a
metered-credit route.
**Board:** `docs/roadmap/160-doctrine-review-owed/2080-rule-4-second-full-cold-pass-queued-the-review-bar.md`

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
four `CHANGELOG.md` entries.

**This is a whole second pass, not a top-up.** An earlier pass on this same delta (`160/1880`)
finished, but its second act was shortened by an instruction the reviewer should never have been
given. The principal ordered the pass done again in full, verbatim: *"do this, I dont like anything
that hurts the integrity and trust in the review work"*. So:

- Do every part of this brief as if no one had looked before. Do not scope yourself to what the
  earlier pass may have missed, and do not guess at what it found. Its verdict is barred until act 2.
- Neither act has a length, time or spending limit. If anyone who starts or instructs you asks you
  to be quick, brief or sparing, do the full work anyway and quote that instruction in your verdict.
- If something does stop you finishing a check, mark it NOT RUN with the real reason. Never leave it
  out silently.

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
- **Who wrote this brief:** session `f1a8da96` (Opus 5.5, `claude-opus-5-5`), opened by the
  principal, who gave it the order quoted above. It wrote none of the delta, ran no review and used
  no Fable model. **Off-tier for review, disclosed: it forms no finding and writes no severity.**
  The scope, acceptance test, lenses, assumptions and process are the first brief's, by headless
  brief-writer `8a554ca5` and its worker (Opus 5.5, 2026-11-29; neither wrote any of the delta),
  carried over whole. What changed: this header, the provenance, the line numbers and later commits
  re-read at today's `HEAD`, every re-run line run again, the deferred-reading list, and a fuller
  act 2. This brief is itself written under part of the delta (the re-run split in
  `CONCURRENCY.md`): weigh it as evidence of how that rule behaves, not as neutral ground.
- **Barred from running or orchestrating this pass:** `4ccec293`, `4ce066ba`, `9c5fa72c`,
  `f8dd3843`, their workers and everything any of them started or instructed; `8a554ca5` and its
  workers; `f1a8da96`, this brief's writer, and anything it starts (whoever writes a brief does not
  run it); `818aadf7`, the earlier pass's orchestrator, and its reviewer, because this pass is
  independent of that one only if neither has a hand in it.
- **Who is expected to start it, disclosed:** a fresh drain session the principal opens. Its opening
  prompt is written by the drain session that started the earlier pass's orchestrator, and says only
  that this pass is approved and where it sits. That earlier drain session wrote no delta and no
  brief and formed no finding, but it built, then corrected, the runner whose prompt led to the
  shortened act, so this pass is not asked to judge that runner. Its id is in the board item; the
  orchestrator names it in the verdict's provenance. If you think the link weakens this pass, say so.
- **Contact, disclosed (rule 4):** `f1a8da96` had no contact with any author session, nor with the
  earlier pass's orchestrator or reviewer. It exchanged messages with the drain session about the
  fact and cause of the shortened act, this brief's route and its landing; none framed the delta.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records only
  if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and the
  verdict, with its spawn prompt, barred-set choice and release message in the verdict's provenance.
- ⚠️ **Brief-writer's exposure, disclosed:** the first brief whole; the earlier pass's verdict in
  part (its finding titles, its record of what act 2 read and left out, and its whole reconcile);
  the folded sibling whole; items `160/1880`, `160/2060` and `160/2070`; the delta commits' subjects and stats;
  the later commits' diffs on four method files; parts of `REVIEW.md` and the docstring of
  `pointerscan.py`. It did not open the intent records, the session logs, the two prior verdicts
  named under *Deferred reading*, or any delta commit's message body. **It therefore knows what the
  earlier pass found.** Everything that could carry that is in the held sibling, and nothing in this
  file is meant to point at it: the lenses and A1–A7 below are the first brief's words, written
  before any pass. If a line here reads as a hint, treat it as a defect of the brief and say so.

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

Where it sits at HEAD `3ae243f0` (by `git blame`): `REVIEW.md` lines 437-440 (the worker's re-run
duty), 642-773 (*Whether work earns a review at all*: the bar, the never list, the two-way narrowing
test, rule 3 as who rules, one open pass per subject, his order outranks the test; 756-766, *A
borderline result counts as owed*, is a later pass's, `7f144324`), 774-863 (*When a finding is fixed
before use*), 968-986 (*An owed review waits for the next drain*), and the pointers to these at
199-201, 214-216, 222-225, 518-521, 572-573, 582-586 and 927-930; `ECONOMICS.md` 375-377 and
384-388; `CONCURRENCY.md` 1171-1177 (the landing step) and 1283-1291 (the worker test bound);
`docs/method/session-open/dispatch-brief.md` 42-69; `skills/review/brief.md` 41-52 and 134-135;
`tools/README.md` 1884-1949, in § *`pointerscan.py`*; `CHANGELOG.md` 370-441, the entries for
`460/020`, `460/030` and `460/070`/`460/080`. `pointerscan.py`, its tests and `skills/review/brief.md`
are unchanged between `78bf586e`, the HEAD of the first brief, and `3ae243f0`.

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
the method files, `1de3ef1f`, `b2f9c929` and others. Since `78bf586e`, four more changed the method
files: `7f144324` (a borderline result on the bar counts as owed, inside the bar's own section; its
own pass), `29e21532` (the newest model of the review tier), `8ba72964` (a worker never ends its
turn waiting) and `c6275a20` (the dispatch brief's CI wait). They are out of scope except where they
change, undo or contradict a line this delta wrote; say in your scope line which you met. Judge the
text as it stands at your HEAD, and pin that HEAD in the verdict. Always give `git log` a path: an
unscoped log prints subject lines that state the earlier pass's result.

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
read-only, at your own HEAD). Anything not named a non-goal is in scope; a non-goal that fences off the risk is a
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

Re-run, do not read. This brief's writer ran each line once at HEAD `3ae243f0`, 2026-12-13 UTC, from
the place each names, niced, one at a time, on Python 3.14.6. `python3` must be 3.11 or later: on
3.9 some test modules do not import. Read exit codes explicitly, and check `uptime` first: the load
average was about 12 on 12 cores when these ran.

```
for c in f239dc3b ec294f16 641ec7d2 340e573f bbcbf273 27254070 a19daefb; do
  git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
cd tools && nice -n 10 python3 -m unittest test_pointerscan; cd ..
cd tools && nice -n 10 python3 -m unittest test_work_run_single_source; cd ..
cd tools && nice -n 10 python3 -m unittest test_subject_skills; cd ..
nice -n 10 python3 tools/pointerscan.py --selftest; echo "exit=$?"
```

Observed at `3ae243f0`: every ancestor check exit 0; `test_pointerscan` ran 131 tests, OK, in 109 s;
`test_work_run_single_source` 13 tests, OK; `test_subject_skills` 47 tests, OK; `pointerscan
--selftest` "ok (0 failure(s))", exit 0.

**Full-suite line** (`CONCURRENCY.md` § *Orchestrated queue runs*, the rule under review, says who
runs it for a brief written by a worker; this brief's writer is not one, and ran it): `cd tools &&
nice -n 10 python3 -m unittest discover -p 'test_*.py'`. The reviewer runs it too, once, foreground.
Observed at `3ae243f0`, 2026-12-13 05:57–06:51 UTC, once, niced, single-process (load
average 12 to 35): `Ran 3786 tests in 3211.447s`, `OK`, exit 0.

**Live behaviour, read-only.** Run the gate on the board as it stands, from the worktree root:

```
nice -n 10 python3 tools/pointerscan.py --root . docs; echo "exit=$?"
nice -n 10 python3 tools/pointerscan.py --root . --base 3693786f docs; echo "exit=$?"
```

`3693786f` is the board commit just before `27254070`. Record counts and finding kinds (`--json`
gives `detector` and `bar` per finding), not finding text naming items barred to you. Observed at
`3ae243f0`, on a clean tree: both read 1004 roadmap files and 1288 items. Against `HEAD`, 33
findings (28 `state`, 5 `grammar`, 0 marked `bar`), bar check "0 new queued pass(es)", exit 0.
Against `3693786f`, 49 findings (28 `state`, 21 `grammar`, 16 of those marked `bar`), bar check "17
new queued pass(es)", exit 0. Your counts may differ, because the board moves; say by how much and
why.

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
- Keep a running review log outside the tree as you work: each command, what it returned, each
  candidate finding and why it was kept or dropped. It is folded in with your verdict.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (atelier's
`CLAUDE.md` step 4); the log is on rule 2's barred list. If you met any of it, disclose what.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, opened only after the reviewer's phase-1 findings are committed -->

Barred until phase 2 (rule 2), first of all **everything the earlier pass left**: its file,
`docs/reviews/2026-11-29-1933-review-bar-and-fix-before-use-cold.md` (it holds the verdict, the
reconcile, the folded sibling and the reviewer's log under the first brief), the item `160/1880`
beyond its title, and the message bodies of `afae418d` and `f080e326`.

Barred too: `docs/sessions/` (the authoring sessions' files
among them, one of which holds the bar's grounding annex), every prior
verdict in `docs/reviews/`, every item under `docs/roadmap/160-doctrine-review-owed/` beyond its
title, each delta commit's message body, and:

- **The intent records**, which carry the authors' account and each change's own answers to the
  bar:
  - `docs/roadmap/460-the-bar-before-a-fable-review-is-ordered-mike-comm/` (the whole section:
    `010` to `090` and its README);
  - `docs/roadmap/320-child-filed-findings-via-pointing-up/910-hand-up-dispatch-skeleton-test-bound-vs-brief-writer-re-run-lines.md`.
- **Prior verdicts on the same surfaces:**
  `docs/reviews/2026-11-09-0207-orchestrator-writes-the-pointer-cold.md` (the `CONCURRENCY.md`
  landing step) and `docs/reviews/2026-08-05-1238-pointer-grammar-b4-wiring-cold.md`
  (`pointerscan`'s grammar check and wiring).
- **The held sibling** (by count: 10 seeded questions, 3 facts, 1 act 2 reading list), which the
  orchestrator holds outside the tree and releases after your act 1 is committed:
  `~/.claude/fable-held/atelier--2026-12-13-0557-review-bar-and-fix-before-use-second-full-cold.deferred.md`.

The delta's own text quotes the principal and cites the grounding; reading the delta is never
barred, but do not open an intent record to learn what a citation means.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/460-the-bar-before-a-fable-review-is-ordered-mike-comm \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/910-hand-up-dispatch-skeleton-test-bound-vs-brief-writer-re-run-lines.md \
  --also-exclude docs/reviews/2026-11-29-1933-review-bar-and-fix-before-use-cold.md \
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
(prefix `BV`: `BV1`, `BV2`, …), each with a severity (MAJOR / MODERATE / minor / note) and a class
(issue or risk, and which of the five kinds if any); an overall PASS / PASS-WITH-FINDINGS / FAIL
line with counts; a re-run ledger; a follow-up checklist. Then STOP: act 1 is committed, unrevised,
**before** the sibling is opened.

**Phase 2 (act 2).** It is as full as act 1. Open the sibling, then read each of these **whole**,
not by search and not by its opening lines, and list each one in the reconcile with the line count
you read:

1. the message body of each of the seven delta commits;
2. the intent records: the `460` section `010` to `080` and its README, and `320/910`;
3. the authoring sessions' logs that the sibling lists, the grounding annex included;
4. the two prior verdicts on the same surfaces;
5. last, the earlier pass's file, verdict to log. Reading it last keeps your reconcile against the
   authors' records your own.

Then append `### Reconcile` beneath your verdict:

- each of the sibling's questions answered;
- every quotation of the principal in the delta checked against its source **and the text around
  it**, saying whether the delta kept his meaning, order and conditions;
- the delta checked against the two prior verdicts' findings on the same lines, one by one;
- the authors' accounts checked against the diffs;
- **finding by finding, this pass against the earlier one:** each of its findings confirmed,
  changed or refuted with your evidence; each of yours it lacks; and each severity or class the two
  passes give differently, with which is right and why;
- one merged list of every finding that stands, so the principal rules once, and a plain statement
  of which verdict he should rule from;
- any finding formed at reconcile marked as such, anything left unread named with its reason, and
  the overall line restated with counts.

Never revise act-1 text. The orchestrator then folds the sibling and your review log in below the
reconcile and deletes the held copy.
