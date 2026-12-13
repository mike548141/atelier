# Cold review, second full pass — the bar before a pass is queued, when a finding is fixed before use, and a brief-writing worker's re-run lines (`160/2080`)

**Status: ACT 1 WRITTEN, 2026-12-13 UTC: PASS-WITH-FINDINGS, 2 MAJOR / 8 MODERATE / 11 minor /
3 note; act 2 (the reconcile) still to come.** Brief written 2026-12-13 UTC by session `f1a8da96`
(Opus 5.5) on the principal's order of that day. It is for a local session on the principal's own
machine, never a metered-credit route.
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

---

## Verdict, act 1 — cold reviewer, 2026-12-13 UTC

**PASS-WITH-FINDINGS.** 2 MAJOR, 8 MODERATE, 11 minor, 3 note. The doctrine text labels most of
what is the repo's reading and not the principal's (one reach is unlabelled, `BV5`), and the bar is
producing reasoned declines. The gate is not ready to block: on atelier's own board it flagged 16 of
the 20 pointers queued since it landed, seven of them wrongly, and passed two for the wrong reason.
Findings are below with stable ids `BV1` to `BV24`. Every finding is the principal's to decide
(rule 3); nothing was applied.

### Provenance (rule 4, V7)

- **Reviewer:** one fresh session, started for this pass alone, running as **`claude-fable-5-2`**
  (Fable 5.2), the id this session's own environment states. The spawn prompt says I was started
  with model `fable`, checked at selection. The id is a Fable id, so the tier check passed and the
  pass went ahead. Whether a newer Fable model exists I cannot tell from inside the session.
- **Who started me:** the per-pass orchestrator, headless session
  `4bca2ae0-2d75-4849-baea-d5bdd0c08bbe` (Opus 5.5, off-tier). It holds the context partition,
  commits the records, forms no finding and writes no severity. It was started by drain session
  `88e24f68-e97d-4145-82fa-e8ed10d5d730` (Opus 5.5), which the principal opened with a prompt
  drafted at his request by drain session `0c4e71bc`. That last one is the drain session the brief's
  *Who is expected to start it* bullet means. All of this is the spawn prompt's account; I cannot
  check it from inside the pass.
- **Barred-set choice:** the brief bars `4ccec293`, `4ce066ba`, `9c5fa72c`, `f8dd3843` and what they
  started, `8a554ca5` and its workers, `f1a8da96` and what it starts, and `818aadf7` and its
  reviewer. None of `4bca2ae0`, `88e24f68`, `0c4e71bc` is on that list. The spawn prompt says the
  orchestrator checked this; I re-read the brief's list and it agrees.
- **The link the brief asks about:** `0c4e71bc` built and corrected the runner whose prompt
  shortened the earlier pass's second act, and drafted the prompt that opened this drain. I was not
  asked to judge that runner and did not. Does the link weaken this pass? Not that I can see from
  here: my spawn prompt holds process only (paths, bars, load, deliverable), no question about the
  delta, no pointer to where risk lives and no limit on length or time. It says the opposite of the
  earlier fault in so many words: "Act 1 has no length, time or spending limit" and "Act 2 is as
  full as act 1". Nobody asked me to be quick, brief or sparing.
- **Contact:** none with any author, brief-writer or earlier reviewer. The only message I received
  is the spawn prompt, quoted next.
- **Review worktree:** the detached checkout the orchestrator made for this pass, `<WORKTREE>` in
  the quotation below. Read-only to me except this file. **HEAD pinned: `a0cc5174`** (the brief was
  written at `3ae243f0`; `git diff --stat 3ae243f0 a0cc5174` shows nine files, all board, review or
  session records, none a method, skill, tool or changelog file, so the brief's line numbers hold).
- **UTC day:** 2026-12-13. Act 1 ran from 09:27Z.

**The spawn prompt, verbatim.** Each absolute path is replaced by a named placeholder (`<WORKTREE>`,
`<REVIEW_LOG>`), as rule 4 asks of a public repo; nothing else is changed but the line wrapping.

> You are the cold reviewer for one rule-4 review pass in the `atelier` repo (PUBLIC,
> `mike548141/atelier`).
>
> **Who you are and what you review**
> - Item: `atelier:160/2080` — a second, full cold pass on the review bar, the fix-before-use rule
>   and a brief-writing worker's re-run lines.
> - Worktree (your read-only review checkout, except for the brief file): `<WORKTREE>`. Use absolute
>   paths and `git -C "<WORKTREE>"` everywhere; never `cd` in a way that persists. Paths may hold
>   spaces: double-quote every path in a shell command. Where the brief says to run a line from a
>   directory (e.g. `cd tools && ...`), run it in a subshell: `( cd "<WORKTREE>/tools" && nice -n 10
>   python3 -m unittest ... )`.
> - Brief:
>   `<WORKTREE>/docs/reviews/2026-12-13-0557-review-bar-and-fix-before-use-second-full-cold.md`.
>   Read it in full first and follow it, with `docs/method/REVIEW.md` for the verdict shape. Act 1
>   has no length, time or spending limit; do every part of the brief in full.
>
> **Start-up reading**: skip the repo's session-log step (`CLAUDE.md` read-order step 4,
> `docs/sessions/`), whatever the repo's read order says: the log is on the barred list (REVIEW.md
> rule 2), and the brief says so too. Honour every other bar in the brief's *Deferred reading*
> section until act 2 is released.
>
> **Provenance (put this in your verdict's provenance)**
> - Review tier: Fable (newest version), checked at selection: you were spawned with model `fable`.
> - You were spawned by the per-pass orchestrator, headless session
>   4bca2ae0-2d75-4849-baea-d5bdd0c08bbe (Opus 5.5, off-tier). It holds the context partition (the
>   held sibling), commits the records, forms no finding and writes no severity.
> - That orchestrator was started by drain session 88e24f68-e97d-4145-82fa-e8ed10d5d730 (Opus 5.5).
>   The principal opened 88e24f68 with a prompt drafted at his request by drain session 0c4e71bc
>   (which ran the first half of the drain and has closed; it is the drain session the brief's *Who
>   is expected to start it* bullet means). 88e24f68 ranked and sealed the queue and started these
>   passes; it wrote no brief, started no brief-writer, built none of the subjects and formed no
>   finding.
> - Barred-set choice: the brief's barred list is `4ccec293`, `4ce066ba`, `9c5fa72c`, `f8dd3843`
>   (and their workers and anything they started or instructed), `8a554ca5` and its workers,
>   `f1a8da96` and anything it starts, and `818aadf7` and its reviewer. Neither 4bca2ae0 nor
>   88e24f68 nor 0c4e71bc is on it, and you were not started or instructed by any barred session.
>   The orchestrator checked this at step 1 against the brief's text.
> - Approval: approved by the principal for this drain.
> - Quote this spawn prompt verbatim in your verdict's provenance (or attach it as a file named in
>   the verdict), and later the release message and any resume message, so a reader can check the
>   orchestrator formed no finding (REVIEW.md rule 4). This repo is PUBLIC: in each quoted message
>   replace every absolute path with a named placeholder — `<WORKTREE>` for the worktree path,
>   `<REVIEW_LOG>` for the review-log path, `<HELD_COPY>` for the held sibling's path — and say in
>   the verdict that you did so.
>
> **The model you run as**: state in the verdict's provenance the model you find yourself running as
> (exact id if you can see it). If it is not Fable, stop at once, review nothing, and tell the
> orchestrator so in your reply.
>
> **The partition**: the brief's held-back sibling was removed on purpose and is held outside the
> repo. Never look for it in git history, other checkouts, scratchpads or temp directories. It is
> released to you only after your act 1 is committed.
>
> **The review log**: a review earns trust only if its method can be checked, so keep a running log
> at `<REVIEW_LOG>` (one path per pass, outside the repo, so it survives a reboot). It does not
> exist yet; create it. Record each check and its result, with the exact command or file and line;
> each candidate finding with its evidence and the criterion that decides it; each point checked and
> not raised. Enough for a third party to re-run the method and reach the same verdict. No secrets
> or live captures in it. Keep the wording to checks and evidence. Until act 2 is saved, no other
> session reads, edits or comments on it, or steers the review, except on the principal's order or
> to stop harm. At the fold the orchestrator appends it verbatim to the review under *Review log
> (reviewer, verbatim; private while the pass ran, opened at the fold)* and deletes the file. If you
> are ever revived, read your own log first. Because it will be published in a PUBLIC repo, write no
> home path, private repo name, host or estate fact in it.
>
> **What you may write**: the review log, and otherwise only the brief file — act 1 appended below a
> `---` divider, an updated Status line, the file's own column width (prose at 100 columns or
> fewer), absolute ISO 8601 dates from `date -u`, NZ English. Probes go in scratch copies and
> scratch repos under your own scratchpad, deleted when you finish.
>
> **Live systems**: read-only reads as the review needs them. A verb of unsure effect counts as a
> write. No live write of any kind (no push, no GitHub write, no network service changed): a check
> that needs one is NOT RUN, with the reason. Allowlist fields before printing, because provider
> reads can carry credentials, and leave no captures in scratch.
>
> **Load**: several review passes run at once on this machine (load average was about 21 on 12 cores
> just now). Run any test suite under `nice -n 10`, one suite at a time, single process (no parallel
> runners), foreground with a long timeout, and prefer the targeted tests a finding needs over the
> whole suite. The brief asks you to run the full-suite line once; do so, niced, single-process,
> foreground (it took about 54 minutes for the brief's writer), and record its result honestly. If a
> run is cut off by a tool timeout, run it in the background and wait for its exit, rather than
> skipping it; if it truly cannot complete, mark it NOT RUN with the real reason.
>
> **What you must not do**: commit or push (the orchestrator commits); open GUI apps; print a
> secret; write to a live system.
>
> **Public repo**: refer to orchestrators and drain sessions by session id only; never a private
> repo's name or path, an estate fact, or a home path.
>
> **How to finish act 1**: append the verdict to the brief per its *Process — Phase 1*, then reply
> to me with the overall verdict line, the tally (counts by severity), the brief's path, and the
> words "ACT 1 SAVED". Then stop and wait: I commit act 1, then send you a release message with the
> held sibling's path for act 2. Act 2 is as full as act 1 (the brief's *Phase 2* list, read whole);
> when it is appended as `### Reconcile`, reply ending "ACT 2 SAVED".

### What I read, and what I did not

- **Read whole:** this brief; `docs/method/REVIEW.md` (1089 lines); `tools/pointerscan.py` (1784
  lines); `tools/test_pointerscan.py` 685-1243; `docs/method/session-open/dispatch-brief.md`;
  `skills/review/brief.md`; `skills/fleet/brief-prompt.md`; `skills/review/fold-prompt.md`;
  `docs/decisions/2026-07-18-0820-review-the-design-not-only-the-build.md`.
- **Read in part:** `docs/method/CONCURRENCY.md` 1150-1185 and 1262-1305; `docs/method/ECONOMICS.md`
  355-400; `tools/README.md` 1884-1952; `CHANGELOG.md` 368-442; `skills/fleet/briefs.md` 20-83;
  `skills/review/plan.md` 50-80 and 118-130; `skills/review/run.md` 108-150 and 415-428;
  `tools/floor.py` 570-585, 1085-1125 and its print site at 3185; the three child templates under
  `docs/build/templates/docs/`; `SECURITY.md` 37-55; and, for grounding and for A1 and A3, the
  non-barred board records `115/520`, `020/110`, `320/1000`, `210/840`, `115/550`, `320/420`,
  `210/470`, `210/600`, `210/620`, `210/630`, `210/660`, `210/700`, `320/1040`, `115/420`.
- **Each delta commit, body-free:** `coldsweep.py --commit` for all seven, with `--path docs/method
  --path skills --path CHANGELOG.md` (and `--path tools` for `27254070`). Each run printed "message
  body not printed".
- **Not read (barred until act 2):** every commit message body; `docs/sessions/`; every prior
  verdict; the earlier pass's file; the `460` section; `320/910`; every `160` item beyond its file
  name. The held sibling was not looked for.
- **Disclosures.**
  1. Before I read the brief I ran one unscoped `git log --oneline -3`, and the harness showed me
     five recent commit subjects at start. Two were about pass `160/1930`, another pass, and one
     states that pass's verdict line. None is a subject of the earlier pass on this delta.
  2. `coldsweep --commit` prints the names of the board and session files each commit touched. I saw
     those names, the `460` items' among them, and opened none.
  3. Count-only scripts parsed every roadmap file, the `160` items included, and counted over
     `docs/sessions/`. They printed board refs, booleans, counts and the two or three words after
     "brief". No item prose and no review text reached me. The scripts are in the review log by name
     and method.
  4. Sampling a pointer outside the `160` section for A1, I printed the head of `300/040`. It
     carries, inline, a summary of an unrelated pass's verdict (2026-08-18, another subject). It
     touches nothing here.
  5. The 0820 decision record names a child repo. I do not repeat the name.
  6. A5's wording in this brief ("told apart from an unbriefed one by what briefing actually writes
     on the board") points straight at what became `BV1`. The brief says A1 to A7 are the first
     brief's words, written before any pass. I took that at its word; act 2 can check it against the
     first brief.

### Scope, as examined

The seven commits, judged as the text and code stand at `a0cc5174`. Later commits I met on the same
lines, read and not judged except where they touch a line the delta wrote: `7f144324` (*A borderline
result counts as owed*, `REVIEW.md` 756-766; it softens "No answer to the third, no pass" and I say
where that matters); `29e21532` (the newest review model, in rule 4); `8ba72964` and `c6275a20` (two
lines of the dispatch skeleton); `865b430d` and `8888bcc6` (`pointerscan`'s moving-bound leg and
marker deferments). Non-goals honoured: `460/030` step 2, the registry line's move to `--staged
--block` (judged only as the text claims it, and as evidence of what would happen), `460/040`'s
individual decisions, the neighbouring briefs. No non-goal fences off the risk: the one that might,
the move to blocking, is exactly what the live evidence below speaks to, and the brief lets it in
"as the text claims".

### Method, in order

The full record is the review log, folded in below this verdict by the orchestrator. In outline:

1. **Floor** (V2): the ancestor checks, the three targeted test modules, the selftest, then the full
   suite once, niced, single process, in the background with its exit waited for.
2. **Lens 2, reading:** the doctrine at HEAD, then each commit body-free, then the gate's code
   whole, then its tests, then every compressed copy.
3. **Lens 3, harvest:** the brief's `coldsweep` sweep (235 hits over 867 files), a `grep` of every
   skill for the bar, the classes, the re-check and the re-run split, and the child templates.
4. **Real-world behaviour** (A4, A5): the two live lines; a count-only breakdown of the live board;
   a replay of the gate at each of the 20 landing commits since it shipped, in a scratch clone;
   about 35 scratch-repo probes of record and pointer shapes; the gate driven as a real `pre-commit`
   hook and on a clean checkout.
5. **Lens 4:** the code read against OWASP ASVS 4.0.3 V5 and V12, fetched for this pass; timing
   probes on adversarial input; a symlink, an escaping link, an option-shaped `--base` and a newline
   in a file name.
6. **Lens 1 and A1 to A3, A6, A7:** the bar applied to four queued passes and to the 15 declines
   written since it landed; the chain the text cites walked through both rules from the non-barred
   fix items; the re-run split traced across every surface that states it.
7. **Mutation:** 34 single edits to a scratch copy of the gate, each run against the whole test
   module and the selftest.

### The headline evidence: how the gate and the bar behaved on this repo's own board

The gate shipped on 2026-11-27, reporting only. Since then 20 pointers were added to the review-owed
section (`160/1890` to `160/2080`). I replayed the gate at each one's landing commit, in a scratch
clone, using that commit's own copy of the tool and `--base <commit>^`, which is what the commit
hook would have compared.

| Result at the landing commit | Count | Items |
| --- | --- | --- |
| Clean | 4 | 1890, 2020, 2070, 2080 |
| Flagged "second pass on a subject with an open, unbriefed one" | 12 | 1900, 1910, 1920, 1930, 1950, 1970, 1980, 2010, 2030, 2040, 2050, 2060 |
| Flagged "record carries neither the three answers nor not-warranted" | 8 | 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010 |
| Flagged on either ground | 16 | |

Then, for each flag, whether it was right:

- **Second-pass flags, 12.** In 5 the sibling it named really had no brief yet (1900, 1910, 1920,
  1930, 1950): the flag was right and the second pointer landed anyway. In 7 the sibling was already
  briefed (1970, 1980, 2010, 2030, 2040, 2050, 2060): its item said "Briefed <date>" and "BRIEF
  ONLY" and a brief file named it, but the gate looks only for the words `brief written`. Seven
  false flags in twelve.
- **Record flags, 8.** In all 8 the linked record held none of the three labels in any shape. In
  four of them (1980, 1990, 2000, 2010) one of the three labels occurs inside the pointer item
  itself; I have not read those items, which are barred until act 2. Three of the eight (1950, 1960,
  1970) are code landings that add the pointer and edit the intent record in one commit.
- **Passes for the wrong reason, 2.** `160/1920` and `160/1930` passed because their records hold a
  `review: not warranted` line. That line is about a different part of each record. The three
  answers for the queued pass are there too, written inline in one paragraph, where the gate cannot
  read them.

At HEAD the same picture holds: 27 pointers wear the queued glyph; the gate calls 19 of them
unbriefed; all 19 have a brief.

### Per-lens answers

**Lens 1 — approach and assumptions.** The assumptions I named for myself as I read the delta. The
brief comes first, so its A1 to A7 were already read; these are the ones I would have had to attack
with or without them:

1. An author can tell, as it lands a change, whether that change fails silent.
2. Asking for written grounds both ways leaves neither path the easy one.
3. A warning printed at the commit hook is acted on.
4. Every finding can be sorted by "is its failure shown happening".
5. What briefing writes on the board is fixed enough to key a gate on.
6. A subject is what its delta paths show.
7. Severity can drop out of fix-before-use without loss.
8. A pointer is checked where it is written, so no second plane is needed.
9. One intent record speaks for one change.

Of these, 3, 5, 8 and 9 are shown false on live data (`BV2`, `BV1`, `BV4`, `BV3`); 4 and 7 fail on a
constructed case and on the principal's own ruling (`BV6`, `BV5`); 1, 2 and 6 held up as far as I
could drive them.

The brief's four questions:

- *Is a three-question test answered by the author the right bar?* On the queue side, yes, as far as
  the evidence goes. It is checked again downstream by the brief-writer, the plan and the principal,
  and it is discriminating: outside the barred sections, 15 reasoned declines were written since it
  landed, against 7 "owed" lines and 20 pointers. The declines I read name what catches the failure.
  On the decline side nobody looks again (`BV10`). And in two landings in five the answers were not
  written at all (`BV2`).
- *Is the issue/risk split the right line, and does severity rightly drop out?* The split is his own
  distinction and it is the right line for deciding what waits for evidence and what earns a
  re-check. As a gate on use it is not: every shown defect of any size becomes "fixed before next
  use", which is not what he ruled on the chain the section is grounded in (`BV5`). And the line has
  no meaning for work that does not run (`BV6`).
- *Is "one open pass per subject" right when a subject's passes carry different risks?* It was
  written to stop one pass per landing on one subject, and I did not measure whether it has. What I
  can show is that it is not yet what sessions do: in all five landings where widening was owed, the
  session opened a second pointer instead. Its cost showed on this pass, which is seven commits by
  four authoring sessions with one pass folded in. A widened pass cannot put its riskiest part first
  while ranking (`460/030` step 2) is unbuilt. I raise no finding on the rule itself; the evidence
  is in `BV1` and `BV2`.
- *Is "the next drain by default" a rule about review or a scheduling convenience?* Scheduling, in
  his words, and sound as that. Its side effect is that "before the work is trusted" becomes "within
  one budget period of use", and the text leaves it to each session to notice which work should wait
  (`BV21`).

**Lens 2 — correctness and quality.**

- *Quotations.* From sources the bar let me open: `tools/test_leakscan.py` 1160-1161 is quoted
  verbatim at `REVIEW.md` 733-735; his typed answer on `210/660` ("Put it on the board to work on as
  a low priority until it is evidenced as an issue") is verbatim and is rightly called an answer.
  The other quotations' sources are barred until act 2. NOT CHECKED in act 1: the commission
  (2026-11-24), the two 2026-11-26 quotations, the picks, the 2026-11-27 words, the next-drain block
  quote.
- *Labels.* True where given: the five kinds are called picks, "Apply to code too" is called a pick,
  and keeping MAJOR beside the class is called the repo's reading, put to him. Missing where needed:
  the rule that an issue gates use (`BV5`), and the amended cycle stop in *Applying decisions*
  (`BV19`). Two design choices are stated flat and are the repo's: "Rule 3 decides who rules on
  findings, not whether a pass is owed" and "One open pass per subject". Neither is offered as his
  words, so I raise no finding on the labelling. The first is the largest narrowing in the delta,
  since it takes tool, gate, template and skill changes out of rule 4's automatic reach, and he may
  want to confirm it in so many words.
- *Grounding counts.* "42 passes then queued": 42 items wore the queued glyph in the `160` section
  at the last commit before 2026-11-25T00:00Z (`3620c908`). Confirmed. "One run queued 14 in a day":
  14 item files were added on 2026-11-16 UTC; consistent, though git cannot show a "run". 35/4/3, 13
  with no grounds and 8 passes for one instrument live in `460/010`: NOT RE-DERIVED in act 1.
- *The chain.* From the fix items: `FL` is pass `160/1450` with two MAJORs (FL1, FL2); `RK` is
  `160/1790`; `DV` and `PK` are `160/1800` and `160/1810`, both on RK's fixes; `DP` is `160/1820`,
  MODERATEs DP1 to DP5; `160/1870` is closed. All as the text says. "0 MAJOR each" matches the
  items' "the MODERATEs first"; the verdicts themselves are barred.
- *The `160/1760` example.* `tools/test_templates.py` 272-278 pins the top-level `permissions:
  contents: read` block and nothing reads a job-level block. The text's account is right.
- *The gate against its four descriptions.* Code, docstring and `tools/README.md` agree on: new
  against a base, the three labels, four words, three words of grounds, a `reviews/` link not being
  a record, the second-pass leg, the allow-marker, the exit codes. They disagree in `BV17`. What
  none of them says: the gate reads nothing on a clean tree (`BV4`).

**Lens 3 — completeness and harvest.** Where each rule is stated:

| Rule | Home | Copies that agree | Copies missed |
| --- | --- | --- | --- |
| The bar and the never list | `REVIEW.md` 664-702 | `ECONOMICS.md` 384-387; brief skill 43-52; `CONCURRENCY.md` 1171-1177; dispatch skeleton 51-54 and its table; `tools/README.md` 1916-1933; `CHANGELOG.md`; later: fleet brief prompt step 2, fleet briefs 71-83, review plan 70-74 | child reviews template; child roadmap and decisions templates (`BV7`) |
| Issue, risk, five kinds, re-check | `REVIEW.md` 774-862, step 4, cycle stop | `CHANGELOG.md` | every skill and prompt (`BV8`) |
| The re-run split | `CONCURRENCY.md` 1283-1291 | `REVIEW.md` 437-440; dispatch skeleton 42-44; brief skill 134-135 | fleet brief prompt (`BV9`) |
| The next-drain default | `REVIEW.md` 968-986 | `CHANGELOG.md`; review plan and run are consistent | none found |
| The gate's reading shape | `pointerscan.py` docstring | `tools/README.md`; `REVIEW.md` 684-689 | drift, `BV17` |

Mutation: 34 edits, 19 killed, 15 survived (`BV16`).

**Lens 4 — security and privacy.**

- *Design altitude.* The bar narrows what is reviewed, so by the delta's own test it is judged both
  ways. Not holding (it queues what it should not): loud, because the queue is read by a
  brief-writer, the plan and the principal. Too tight (it declines what should be reviewed): silent,
  because a reasoned decline is read by no one else (`BV10`). Can a security finding be classed a
  plain risk and left in use? Yes: where a demonstration is possible and nobody builds one, the text
  says it is "a risk like any other" (`BV20`).
- *Code altitude.* Against ASVS 4.0.3, fetched for this pass (through a summarising fetch, so I cite
  numbers, not text): V5.3.8, OS command injection: every `git` call is an argument list with no
  shell, and a `--base` value shaped like an option never reaches `git diff` (probed:
  `--output=<file>`, `-p`, `--no-index` all end "NOT RUN", no file written). V5.3.9 and V12.3.1,
  file inclusion and traversal: a link five levels out of the repo, an absolute path and a URL are
  all refused (probed). A symlink inside the repo is followed on the working-tree plane and not on
  the index plane; what leaks is only whether the target has three labelled lines. V5.1.3 and
  V5.1.4, bounded and validated input: not met. Three inputs cost quadratic time, one of them 23
  seconds at 24 KB, and a newline in a tracked file name shifts the index-plane read by one file
  (`BV14`). No secret is read or printed. Finding excerpts print 120 characters of board text, which
  is public here.
- *`/security-review`.* NOT RUN, discharged with grounds: it reads this session's pending diff, the
  delta is landed, and this session's working directory cannot be pointed at a scratch clone. Over
  the Markdown it would be empty by definition. The code read was done by hand.

### A1 to A7

- **A1 (two sessions, same answer): damaged in three places.** I applied the bar to four queued
  records (`115/520`, `020/110`, `320/1000`, `210/840`): each is owed on any reading. Then to the 15
  declines. The text does not decide (i) a doctrine rule change whose failure is loud: `320/1040`
  declined one, while the kinds list says such text earns a review and question 3 offers "it changes
  what binds" as an answer; (ii) a silent failure nothing rests on: `115/420` declined one, though
  by the letter question 3 is answered and questions 1 and 2 have no part in the decision; (iii) the
  universal third answer, "the tests cover the cases the author imagined", true of any tested change
  and the gate's own model of a good answer. `BV18`.
- **A2 (the two-way test decides): confirmed for the two constructed cases, with two soft spots.**
  Too-tight silent with not-holding loud: "either silent", so owed. Neither path reached by a test:
  both silent, so owed. Soft: how much of the case space "a test reds on that case" must cover, and
  "silent" meaning two things (`BV22`). A live use, `210/700`, applied it fairly.
- **A3 (no contradiction with the cycle stop): damaged.** Walking the chain: RK returned no MAJOR,
  so the chain closes there and DV, PK, DP and `160/1870` were not owed; his own pick approved DP
  before the rule existed, and his order outranks. That agrees with the text. But the rule and his
  ruling part on DP itself: DP1 was an issue by the section's own account, the rule says an issue is
  fixed and proven before next use whatever its severity, and his ruling of 2026-11-25 was "Given
  the low severity of the findings … This code is ready to use for the drain" (`BV5`). Also, whether
  RK was owed under the 2026-11-27 wording depends on the class of FL1 and FL2, which the text does
  not give (`BV19`).
- **A4 (flags a record lacking both, and only then): damaged both ways.** It passes records that
  lack the answers (`BV3`, `BV11`) and flags pointers that name their record (`BV12`).
- **A5 (one open pass, as implemented, matches the text): refuted on live data.** `BV1`.
- **A6 (the split keeps PF10's protection): damaged.** No surface says who writes the full-suite
  result into the brief, what the brief says of a line its writer did not run, or what happens when
  the orchestrator's run fails; and the fleet brief-writer's prompt was left out of the sweep
  (`BV9`). This brief is itself evidence of the rule in its other shape: its writer was not a
  worker, ran the full-suite line itself and recorded the result with its date and the load, and
  every re-run line reproduced from where the brief says to run it. That shows the plain
  brief-writer's duty holding. It shows nothing about the worker shape.
- **A7 (no owed pass never run, none run before its delta is complete): confirmed.** The plan's
  unbriefed list and "Briefs are never left owed" cover the first; the pointer landing with the last
  commit, the brief pinning the delta and a new pointer after it cover the second. One gap beside
  it: `BV21`.

### The standing checklist

- **V1, no claim stronger than its evidence.** "The cause was mostly the text, not sessions ignoring
  it" (`REVIEW.md` 771-772): with the text fixed, 8 of 20 landings still wrote no answers (`BV2`).
  `tools/README.md` 1934, "It lints no field into existence anywhere", is no longer true of this
  tool (`BV17`). `CHANGELOG.md` 411, "flags a pointer new against `HEAD`", is true only before the
  commit exists (`BV4`).
- **V2, re-run recorded proofs.** Done; the ledger is below. Every figure the brief recorded
  reproduced, with the two live counts one higher for the one item added since.
- **V3, a changed rule swept to every mirror.** Three misses: `BV7`, `BV8`, `BV9`.
- **V4, one fact, one home.** The gate's reading shape is stated three times and has drifted
  (`BV17`). Otherwise each rule has one home and stamped pointers to it.
- **V5, no internal contradiction.** `BV5`, `BV18`, `BV19`, `BV22`. Cross-references checked for the
  rule they reach, not only the file: `REVIEW.md` 439 to `CONCURRENCY.md` § *Orchestrated queue
  runs* reaches the worker test bound; `CONCURRENCY.md` 1284 to `REVIEW.md` reaches the
  brief-writer's duty at 432-436; `ECONOMICS.md` 387 and the brief skill 52 reach the bar; the
  skeleton's table rows reach the two paragraphs they name; `REVIEW.md` 798 to `210/660` reaches a
  low-priority item that names the evidence which would raise it.
- **V6, security and privacy.** Lens 4 above; the scanner discharged with grounds.
- **V7, spawn provenance.** In the brief and repeated above, with the spawn prompt.

### Per-commit ledger

| Commit | Read body-free | Findings that touch it |
| --- | --- | --- |
| `f239dc3b` | yes | `BV9` |
| `ec294f16` | yes | `BV2`, `BV5`, `BV6`, `BV7`, `BV8`, `BV10`, `BV18`, `BV22` |
| `641ec7d2` | yes | `BV5` |
| `340e573f` | yes | `BV6`, `BV20` |
| `bbcbf273` | yes | `BV21` |
| `27254070` | yes | `BV1`, `BV2`, `BV3`, `BV4`, `BV11` to `BV17`, `BV23`, `BV24` |
| `a19daefb` | yes | `BV18`, `BV19`, `BV22` |

### Findings

Each carries a severity and a class as the delta defines them: an **issue** has its failure shown
happening (a command, a red test, a live instance); anything else is a **risk**, with the kind named
where it is one of the five fixed before use. Counsel is mine, labelled, and sits beneath each
finding. Where the class was hard to call I say so, and `BV6` collects why. Ids are stable, not a
ranking: `BV24` was formed last and sits with the minors.

#### BV1 — MAJOR, issue. The gate calls a briefed pass unbriefed

- **What.** `open_unbriefed` (`pointerscan.py` 1182-1191) treats a pointer as briefed only when its
  item holds the words `brief written` (`_BRIEFED`, line 1018). No doctrine fixes what briefing
  writes on the board. The one surface that speaks of it, `skills/fleet/brief-prompt.md` step 4,
  says "its review line: brief written, path, waiting on approval", which is a description and not a
  form.
- **Evidence.** At HEAD 27 pointers wear the queued glyph. Eight say `brief written`. The other 19
  say "Briefed <date>" and "BRIEF ONLY", and every one of the 19 is named by a brief file's
  `**Board:**` line. The gate counts all 19 as unbriefed. At the landing commits, 7 of its 12
  second-pass flags named a sibling that was already briefed. Against the brief's own base
  (`3693786f`) at HEAD, the 11 second-pass flags it prints, and a twelfth that `160/2080`'s marker
  suppresses, all name a briefed sibling. In a scratch repo a sibling marked "Briefed 2026-11-29
  (…): BRIEF ONLY, queued." is treated as unbriefed; so is one marked "Brief: [link], waiting on
  approval", and one that is claimed and running.
- **Why it matters.** The text says a briefed pass is the first exception that opens a new pointer,
  because "a brief pins its delta" (`REVIEW.md` 748-750). The gate's message tells the author the
  opposite: "widen that pointer's delta instead". An author who obeys widens a delta its brief has
  already pinned, and the change is then in no reviewer's scope. Once the registry line adds
  `--block`, each of these is a refused commit for doing what the text says. This is the brief's
  fourth worst failure, shown.
- **Criterion.** A5; `REVIEW.md` 744-750; the README's own claim that the leg flags "an open,
  unbriefed pointer".
- **Counsel.** Decide first what briefing writes, in one home, then have the gate read that. Reading
  the fact is safer than reading a phrase: the drain's own queue finds a brief by its files, never
  by words on the board, and a brief file's `**Board:**` line names its item. Keep the phrase as a
  fallback. Add a red-first test built from a real "Briefed <date>" line.

#### BV2 — MAJOR, issue. The bar did not hold in use

- **What.** The delta's rule is that the author answers three questions in the intent record before
  it queues a pass, and widens an open, unbriefed pointer in place of a second one. The gate was
  shipped to report only, and `REVIEW.md` rule 4 rests on the author acting on it ("the author is
  the one reader who can act on the warning for free").
- **Evidence.** The replay above: 16 of 20 landings carried a bar finding at the commit that made
  them. Eight records held no answer in any shape at landing; five still hold none (`210/720`,
  `210/650`, `320/780`, `470/010`, `210/670`, behind `160/1950`, `1960`, `1970`, `1990`, `2010`).
  Three of those were ordinary code landings by a session that edited the record in the same commit.
  In all five cases where the sibling truly had no brief, a second pointer was opened and the open
  one was neither widened nor named. None of the sixteen carries an allow-marker; the only one on
  the twenty is `160/2080`'s, for a pass the principal ordered, as the rule says. The hook prints
  the scanner's whole output (`floor.py` 3185), so each bar finding arrived among the 33 standing
  ones this tool prints on every run.
- **Why it matters.** He commissioned the bar because work was being queued that should not qualify,
  and asked whether the cause was weak doctrine or sessions ignoring it. The delta answered "mostly
  the text" (`REVIEW.md` 771-772) and grounded that on 13 of 42 passes having given no grounds.
  Since the text was fixed, 8 of 20 gave none at landing: 13 in 42 before, 8 in 20 after. On that
  measure nothing has moved, so the diagnosis is not borne out and the commission is not yet met.
  What the evidence shows is the house's own first principle: a rule that is read is not a rule that
  is complied with.
- **Limits of this evidence.** I have not read the `160` items. Four of the eight carry one of the
  three labels inside the pointer item, so some may have answered there in another shape; the rule
  puts the answers in the record and keeps the pointer refs-only, so that would be a second defect,
  not a cure. Whether any of the eight was the principal's order is for act 2.
- **Criterion.** `REVIEW.md` 669-671, 684-689, 744-748 and rule 4's handoff; V1.
- **Counsel.** The warning does not work, so the choice is between blocking and dropping the claim
  that the gate enforces anything. Blocking needs `BV1`, `BV3`, `BV4`, `BV12` and `BV13` fixed
  first, or it will refuse lawful commits about as often as unlawful ones. Until then, have
  `/atelier:review plan` list every queued pointer whose record lacks the answers, so the principal
  sees them before a drain spends on them.

#### BV3 — MODERATE, issue (silent). A not-warranted line passes a queued pointer

- **What.** `record_gaps` (1060-1067) returns "no gaps" as soon as any line of the record matches
  `review: not warranted — <three words>`. It does not ask whether that line is about the pass being
  queued. And the three answers count only when each label starts a line.
- **Evidence.** Live, twice: `160/1920` links `115/550` and `160/1930` links `320/420`. Each record
  carries two review lines, a `not warranted` for one part of the item and an `owed` for the part
  the pass is queued on, with the three answers run together in one paragraph as `*Commitment:* …
  *Worst failure:* … *Why the floor misses it:* …`. The gate cannot read the answers and passes both
  pointers on the line about the other work. Across the board 37 records pass by that line alone and
  20 by the three answers, so any pointer that links one of the 37 passes with nothing checked.
  Constructed: a session record that declines change A and says nothing of change B passes a pointer
  for B; a queued pass whose own record says the review is not warranted passes too.
- **Why it matters.** This is the check reading green while not checking, the failure the tool's own
  test header calls "the worst failure here". The outcome on the two live cases was right only
  because the answers happened to exist. A record that serves several changes is normal on this
  board, and the text assumes one record, one change.
- **Criterion.** A4; `REVIEW.md` 684-692 ("The record carries `review: not warranted` … instead":
  instead of a pass, so a queued pointer beside it is a contradiction, not a discharge).
- **Counsel.** For a queued pointer, do not accept a not-warranted line at all; the bar says that
  line means no pass. If one record may hold both, the gate needs a way to tie a line to a pass,
  such as the pass's board ref on the same line, which both live records already write ("Cold pass
  queued as `160/1920`"). Accept a label after other text on the line, or say plainly in `REVIEW.md`
  that a run-in paragraph is not read.

#### BV4 — MODERATE, issue (silent). On a clean tree the gate reads nothing

- **What.** "New" means changed against `--base`, default `HEAD`. A committed tree does not differ
  from `HEAD`. The floor registry runs the same argv on the hook and in CI, with no base (`floor.py`
  1100-1103).
- **Evidence.** A scratch repo with a pointer whose record does not exist, already committed:
  `pointerscan docs`, `--block docs` and `--staged --block docs` all exit 0 with "0 new queued
  pass(es) read against HEAD". Only `--base HEAD^` finds it. The pre-commit hook does not run on a
  fast-forward merge, a `--no-ff` merge, a rebase or a cherry-pick (probed), nor under
  `--no-verify`, nor in a clone where no hook is installed. This brief's own live line against
  `HEAD` reads "0 new" for the same reason.
- **Why it matters.** The gate has one plane. Everything that reaches `main` by a route that skips
  the hook is never read, and the CI line can never say anything but zero while looking like a check
  that ran. Rule 4 tells the author to run `pointerscan` on the pointer it writes; an author who
  runs it after committing is told nothing. Neither the README nor the docstring says so, and
  `CHANGELOG.md` 411 tells adopters it "flags a pointer new against `HEAD`".
- **Criterion.** The Silent kind's own example, "a check that reads green while not checking"
  (`REVIEW.md` 809-810); V1.
- **Counsel.** Give the CI plane a base that means something, the way `harvestscan`'s window already
  reads "HEAD against its parent": the merge base with the default branch on a pull request, the
  pushed range on a push. Say in the `bar check:` line when the tree equals the base, in words that
  cannot be read as a pass.

#### BV5 — MODERATE, issue. The use-gate on every issue is not his words, nor his ruling

- **What.** `REVIEW.md` 790-796 makes every finding whose failure is shown a gate on the next use,
  and 827-828 says severity alone does not decide it. His quoted words cover the other half: a risk
  waits for evidence, and a re-check does not hold up use.
- **Evidence.** On `210/630`, his ruling of 2026-11-25 on the `DP` pass, verbatim: "Given the low
  severity of the findings I am ruling that * This code is ready to use for the drain so we can
  continue to switch over to it * That we will fix the findings we know about". The section's own
  grounding says `DP` "had returned issues, shown by probe (`DP1` …)". So on the grounding case the
  rule says fix and prove before the next use, and he said use it now, because the severity was low.
  His answer on `210/660` ("until it is evidenced as an issue") says when work on a finding starts,
  not that use stops. And `641ec7d2` took out the sentence that promised to mark such reaches
  ("where it reaches past them it says so").
- **Why it matters.** The house asks that every finding rest on a probe, so nearly every finding of
  a careful pass is an issue under this definition. Of this verdict's 21 classed findings, 17 are.
  Read as written, the rule holds up use for all of them, a nit shown by one command included, while
  an unproven MAJOR waits. That is the brief's second worst failure reached by another door: not the
  five kinds being too wide, but the issue class being nearly everything.
- **Class note.** Shown by a constructed case (the rule applied to `DP`) and by two documents in the
  tree that disagree, so I call it an issue; see `BV6` on why that is arguable for a finding about
  text.
- **Criterion.** The brief's acceptance test ("where it is unlabelled and goes beyond them, that is
  a finding"); A3; `COMMUNICATION.md` on answers and rulings.
- **Counsel.** Put it to him as a question with his 2026-11-25 words beside it: does a shown issue
  of low severity hold up use, or is it fixed in the ordinary course? If severity has a part, say
  what part. Label the sentence as the repo's reading until he answers.

#### BV6 — MODERATE, risk (grows with use). Issue and risk are undefined beyond running code

- **What.** Three gaps in `REVIEW.md` 790-831. (a) "Shown happening: a command, a test that reds, or
  a live instance" presumes something that runs. A design, a decision and doctrine prose do not, and
  *Review the design* exists because those are the cheapest things to review. By the letter every
  finding on a design is a risk that "waits for evidence", and the evidence arrives only once the
  design is built, which is the rework the 2026-07-18 ruling set out to avoid. The five kinds help
  only partly: each "still needs a demonstration wherever one is possible", reasoning stands in only
  "where the demonstration would itself cause the harm", and a demonstration that is simply
  impossible is not covered. (b) "Before the work is next used" fits a drain that runs weekly. A
  commit hook and a method file are in use at every commit and by every session, so the phrase gives
  no moment. (c) "The decision names each finding's class" (828-829), and for ordinary code the
  decision is the builder's (lifecycle step 4). The party the review exists to check decides whether
  a finding holds up use and, through the class, whether a re-check is owed. The reviewer is given
  no part in the class.
- **Evidence.** This pass is the constructed case. The brief asked me to class each finding. For the
  findings on code the definition worked at once. For the findings on text (`BV5`, `BV7`, `BV8`,
  `BV17`, `BV18`, `BV19`, `BV22`) it did not: the defect is shown by a command or by two lines that
  disagree, but the harm, a session misled, is not shown. I called the ones with a command or a live
  instance issues and say so on each; another reviewer could call all of them risks with equal
  right, and the fix-before-use outcome would flip for each. For `BV1`, a tool in use at every
  commit, "before the work is next used" names no point I could act on.
- **Why it matters.** This section decides, in every adopting repo, which findings are acted on.
  Most of the `160` queue is doctrine. If the class of a doctrine finding is open, the rule does not
  decide the cases it will most often meet.
- **Criterion.** Lens 1; V5 against *Review the design, not only the build*; the brief's instruction
  to say where the definition was hard to apply.
- **Counsel.** Say what "shown" means for text: for instance, two readings a careful session could
  each defend that lead to different actions, or a live record where the text was followed to a
  wrong result. Say what "next used" means for standing work: perhaps the next release, pin bump or
  drain. Have the reviewer state a class with its evidence and the decider confirm or change it with
  grounds, the shape rule 3 already uses for rejections.

#### BV7 — MODERATE, issue. The child templates still carry the old trigger

- **What.** `docs/build/templates/docs/reviews/README.md` describes itself as "a thin floor (enough
  to act on without opening atelier)". Line 55 lists "doctrine text, because a wrong rule propagates
  everywhere it is inherited" with no "that adds or changes a rule", and 37-41 say self-authored
  doctrine by function "is reviewed from a session its author neither started nor instructed". It
  says nothing of the three questions, the never list or `not warranted` as the outcome of the bar.
  It last changed on 2026-11-24, two days before the delta. The roadmap template's review line
  (`docs/build/templates/docs/roadmap/README.md` 51-54) and the decisions template (20-21) still
  give the two-way choice the delta reworded in `REVIEW.md` 925-930.
- **Evidence.** The files, at the lines given. The delta changed the same words in `REVIEW.md`,
  `ECONOMICS.md` and the brief skill and gave as grounding that three passes met the old bar "only
  because a correction counted as 'doctrine text'". The template's own history shows its trigger
  list is a deliberate mirror (`ebb358b6`).
- **Why it matters.** Every child stamped from this file reads the old trigger at the point of use,
  and the template is not compared by `stampscan`, so a child keeps what it was given. The
  over-queuing he commissioned the bar to stop is exactly what this copy still invites.
- **Class note.** The stale text is shown by a command; a child misled by it is not shown.
- **Criterion.** V3; the template's own "narrowing-free: this may compress the parent, never
  contradict it".
- **Counsel.** Bring the three lines level, add one sentence naming the bar, and note for adopters
  that a child created before the fix re-copies the file.

#### BV8 — MODERATE, issue. The classes are in no skill, prompt or fold step

- **What.** `REVIEW.md` step 4 now says each finding is named an issue or a risk, 828-831 say the
  decision and the ask to the principal name each finding's class and recommend from the rule, and
  833-847 key a re-check off the class.
- **Evidence.** `grep` over `skills/` for "an issue", "a risk", "fixed before", "re-check" and
  "class": no hit that states the rule. `skills/review/brief.md` 164-176 still tells an author to
  record `[fixed]`, `[backlog]` or `[rejected]` and nothing more. `skills/review/fold-prompt.md`
  step 5 writes the board's ask as "the standing MAJOR(s) one line each", and `skills/review/run.md`
  step 7 reports "the principal's rulings owed, MAJORs first".
- **Why it matters.** The drain writes the asks he rules from, and it still writes them in MAJORs
  alone. That is the frame he corrected on 2026-11-27: "we now have a better definition than just
  'are there any major findings'". A reviewer is asked for a class only when a brief-writer
  remembers to ask, as this brief did.
- **Criterion.** V3; `PRINCIPLES.md` §6 by way of the checklist.
- **Counsel.** One line in the brief skill's landing section, one in the orchestrator prompt's
  deliverable, and the fold and report steps changed to carry class beside severity.

#### BV9 — MODERATE, risk. The re-run split has no home for its result; one prompt was missed

- **What.** `CONCURRENCY.md` 1283-1291 has a brief-writing worker name a full-suite line in its
  report for the orchestrator to run "before it lands the brief".
- **Evidence.** (a) No surface says who writes the result into the brief, what the brief says about
  a line its writer did not run, or what follows when the orchestrator's run fails. `REVIEW.md`
  432-434 still says the brief-writer runs every line "before writing it down". So a brief can state
  a full-suite line with no observed result, or with one its writer never saw. (b)
  `skills/fleet/brief-prompt.md`, in the tree since 2026-11-14 and untouched by `f239dc3b`, starts
  headless brief-writers under a fleet orchestrator. It carries no test bound (the sibling worker
  and task prompts carry "niced … single-process"; this one does not), its writer commits, lands and
  pushes its own brief (step 4), and its final-message block has fixed fields with nothing for a
  line left to the orchestrator. `skills/fleet/briefs.md` step 5, the orchestrator's check of each
  result, runs no test line. In that shape the full-suite line is either run by every writer at
  once, which is the load `180/200` measured, or run by nobody.
- **Why it matters.** PF10's protection is that a reviewer's first act is not spent on a line that
  fails from where it is told to run it. For the full-suite line in the fleet shape, nothing keeps
  it.
- **Class note.** No brief with an unrun line was found, because the other briefs are barred or out
  of scope; hence a risk. A failing line is loud to the reviewer who meets it, so this is no silent
  kind.
- **Criterion.** A6; V3.
- **Counsel.** Say in the split that the brief marks a full-suite line as "run by the orchestrator,
  <result>, <date>", written by the orchestrator in the landing. In the fleet prompt, either give
  the writer the bound and a `FULL-SUITE LINE:` field, or say outright that a headless brief-writer
  is not a worker and runs it once, niced.

#### BV10 — MODERATE, risk (silent). Nothing looks again at a decline

- **What.** The author applies the bar to its own change. If it queues, a brief-writer applies the
  bar again, the plan lists the pass and the principal sees the queue. If it declines, the `review:
  not warranted` line is the end of it. The gate reads pointers only.
- **Evidence.** 15 declines written since the bar landed, outside the barred sections. I read all 15
  lines and three in context. Most name what catches the failure. Two sit where the text does not
  decide (`320/1040`, `115/420`; see `BV18`). I found none I would call wrong, so I cannot show the
  failure, and by the delta's rule this is a risk. It is the silent kind: an unreviewed risky change
  with a plausible line reads the same as a rightly declined one. That is the first worst failure
  this brief names.
- **Criterion.** Lens 1's first question; lens 4 at design altitude; the delta's own two-way test
  applied to the bar.
- **Counsel.** A cheap second look, not a pass: have `/atelier:review plan` list the declines
  written since the last drain, one line each with its grounds, for the principal to skim. Evidence
  that would raise this to an issue: one decline that a later defect shows was wrong.

#### BV11 — minor, issue (silent). The gate reads quoted and templated labels as answers

- **Evidence.** Each of these, as the whole of a linked record, passes a new pointer: the three
  labels inside a block quote; inside an HTML comment; in an indented code block; inside a
  four-backtick fence that holds a three-backtick fence; and `REVIEW.md` itself, whose numbered list
  at 673-682 is the three questions. So a record that quotes the questions and answers none passes.
  Four filler words per label pass, and so does a third answer that says the floor does catch it;
  the text states that limit ("not that it is a good one"), and I raise only the shapes it does not
  state.
- **Criterion.** A4; the docstring's "a fenced example is not read".
- **Counsel.** Drop `>` from the lead pattern, skip comment blocks, track the fence's own length,
  and add a twin test for each shape.

#### BV12 — minor, issue. A bold `Intent record` label can read as no intent record

- **Evidence.** `intent_links` cuts the region at the next label (`_NEXT_LABEL`, 1015), and that
  pattern can match from the closing `**` of the label itself to the opening `**` of the next bold
  run, because an item's lines are joined into one. The tool's own specimen of a correct pointer,
  `_SPEC_FURTHER_PASS` (1449-1455), returns no links. So does `*Intent record:* the **session**
  record, [link]`. The live board uses the single-asterisk form, so no live flag yet; a child that
  bolds its labels gets a false flag on every new pointer, and a refused commit once blocking.
- **Criterion.** A4 ("and only then").
- **Counsel.** Start the search for the next label after the current label's own closing marks; add
  the specimen as a test.

#### BV13 — minor, issue. `--staged --block` refuses a repository's first commit

- **Evidence.** In a repo with no commit yet, `pointerscan --root . --staged --block docs` exits 2
  with "NOT RUN — base `HEAD` is not a commit here", pointer or no pointer. The README states exit 2
  when the gate cannot run, so this is as designed; the design did not weigh an unborn `HEAD`, where
  everything is new and the empty tree is the honest base.
- **Counsel.** Compare against the empty tree when `HEAD` does not exist, before the registry line
  changes.

#### BV14 — minor, issue (security). Quadratic patterns and a shifted index read

- **Evidence.** (a) `_LINK` (1016) backtracks quadratically on a pointer body holding many `](` with
  no closing bracket: 6 KB takes 2 s, 24 KB takes 23 s, 96 KB took 7 minutes on this machine. (b)
  `_PLACEHOLDER` is quadratic on a long run of `<` (5.5 s at 32 KB), and `_labelled` copies the rest
  of the file for every label line (12 s for 32,000 short labels). (c) `_blobs` (869-896) writes one
  object spec per line to `git cat-file --batch`. A tracked roadmap file whose name holds a newline
  splits into two specs, and every later file on the index plane is shifted by one: with files 005,
  a newline-named 010, 020 and 030 staged, the plane returns 005 correctly, drops 020 and returns
  030 with 020's text. With one such file sorting first, the staged scan opens nothing and the bar
  check reads "0 new". (d) A symlink in the repo that points outside it is followed on the
  working-tree plane; only pass or fail leaks.
- **Reach.** (a) and (b) need a new or changed pointer in the scanned tree, so today they cost only
  the committer. They become a way to stall CI on a pull request the day the CI plane gets a base
  (`BV4`). (c) needs a file name with a newline in a roadmap folder, and blinds the one plane the
  gate has.
- **Criterion.** ASVS 4.0.3 V5.1.3, V5.1.4 and V5.3.8, by number; CWE-1333 for the regex.
- **Counsel.** Bound the body and record size before matching; rewrite `_LINK` to stop at whitespace
  or a bracket without the optional tail; iterate by index in `_labelled`; use NUL-delimited batch
  input (`-z`) or refuse a name with a newline, loudly. Recurrence step: a timing test in the suite,
  in the manner of the existing memory test.

#### BV15 — minor, issue (silent). Run as a script, the test file runs 76 of 131 tests

- **Evidence.** `tools/test_pointerscan.py` 778 is `if __name__ == "__main__": unittest.main()`. The
  seven bar-gate classes begin at 808, below it. `python3 test_pointerscan.py` exits at 778 before
  they are defined: "Ran 76 tests … OK". `python3 -m unittest test_pointerscan` and CI's discover
  run all 131. The dispatch skeleton names test files by path (`tools/test_allowmarker.py` and the
  rest), which invites the script form.
- **Counsel.** Move the two lines to the end of the file.

#### BV16 — minor, issue. Mutation: 15 of 34 edits leave the tests green

- **Method.** One textual edit at a time to a scratch copy of `pointerscan.py`, with the whole
  `test_pointerscan` module and the selftest run against each. Killed means a test went red. In the
  scratch copy one older test skips itself for want of `docs/ROADMAP.md`; it is not a bar-gate test.
- **Killed, 19.** The legs that matter most are pinned: a fenced example, a `reviews/` link, a `../`
  escape, the not-warranted stand-in, a briefed and a landed sibling, the board-ref exception, exit
  2 when the gate cannot run, the section README, a missing record, the delta region, a rename,
  untracked files, the index plane, the second-pass leg itself, a placeholder, all three labels, a
  new item in the `160` section, a git error.
- **Survived, 15.**

| Edit to the gate | What a green suite then allows |
| --- | --- |
| Answer minimum 4 words to 3, and to 2 (two edits) | the stated minimum is not pinned; only a one-word answer is tested |
| Grounds minimum 3 words to 1 | the stated minimum is not pinned |
| An absolute-path link is followed | the gate reads a file outside the repo; no test holds that guard |
| A wrapped answer runs on through a following bullet or heading | a one-word answer passes when a list follows it |
| A wrapped answer runs on through a following label or not-warranted line | the same |
| A URL or a non-Markdown target counts as a record link | unpinned |
| Links are read past the next label | unpinned (this cut is also what misfires in `BV12`) |
| The generated board index is read for new pointers | every index rebuild would be flagged |
| A sibling with no queued glyph counts as open | unpinned |
| A top-level directory makes one subject | the test of that name passes for another reason: a bare `tools` is dropped earlier as not a path, and the `tools/` form that reaches the guard has no test |
| Delta paths under the board, reviews and sessions folders count | unpinned |
| A file-level allow-marker no longer exempts a bar finding | unpinned |
| Naming the open sibling by file name no longer excepts it | unpinned |
| A block quote before a label is no longer allowed | unpinned either way (see `BV11`) |

- **Criterion.** Lens 3; the test file's own header, "every 'passes' leg below has a 'flagged'
  twin".
- **Counsel.** A twin test for each row, the absolute-path one first.

#### BV17 — minor, issue. Four statements about the gate that the code does not match

- **Evidence.** (a) `REVIEW.md` 686-688: "a new pointer whose linked record has no such line, or no
  `review: not warranted` line, is flagged". Read as written, a record with the three answers and no
  not-warranted line is flagged. The code and the README flag a record that has neither. (b)
  `tools/README.md` 1934: "It lints **no field into existence** anywhere", in the paragraph straight
  after the one that describes a gate requiring an `Intent record` link and three labelled lines.
  The docstring (73-78) leaves open whether this is the rung the 0820 record refused and hands the
  question to the cold pass. My answer: it is a different rung. The 0820 record refused a lint under
  every roadmap heading because it would fire on prose; this fires on one self-identifying item
  class, on what a commit adds, and has two stand-ins. The README sentence is still untrue as it
  stands. (c) The floor registry's declaration for `pointerscan` (`floor.py` 1110-1125) names only
  the independence rule and "whether a phrase in a pointer steers the pass"; the bar is not
  declared. (d) `CHANGELOG.md` 411: see `BV4`.
- **Criterion.** Lens 2; V4; V5.
- **Counsel.** One wording fix each. For (a): "has neither such lines nor a `review: not warranted`
  line".

#### BV18 — minor, issue. Five cases the bar's text does not decide

- **Evidence.** (a) A doctrine rule change whose failure is loud. The kinds list says "doctrine text
  that adds or changes a rule" earns a review and question 3 lists "it changes what binds" as an
  answer; the question itself asks whether normal use would surface the failure. `320/1040` (a new
  rule in the dispatch skeleton) was declined on the question. A second session could queue it on
  the list. (b) A silent failure with nothing resting on it. "No answer to the third, no pass" makes
  question 3 the whole test, so questions 1 and 2 are written and then play no part. `115/420` was
  sensibly declined against the letter. (c) The universal third answer, which the gate's fixtures
  model as the good one. (d) A widening: rule 4's handoff reads "answer the bar's three questions …
  then queue the review pointer, or widen the subject's open one", while the never list lets a
  change with no answers "join the subject's open pass". Whether a widening owes answers is not
  said, and the gate reads none (probed: a widened pointer with a new, empty record is not read at
  all). (e) A fix that itself adds a rule or narrows a detection: 840-842 say the fixes of a pass
  with no counted MAJOR close "with no further pass", and the bar says such a change is owed one.
- **Why minor.** In practice the answers I read are specific and the declines are reasoned, and
  since `7f144324` a borderline case counts as owed, so these lean towards one pass too many, not
  one too few.
- **Counsel.** Give questions 1 and 2 a stated part (a pass is owed when something rests on it and
  the floor would miss its worst failure), drop or define "it changes what binds", and say which
  rule wins in (d) and (e).

#### BV19 — minor, issue. The amended cycle stop reads as settled; three slips in the grounding

- **Evidence.** (a) `a19daefb` changed *Applying decisions to doctrine* (`REVIEW.md` 571-573 and
  582-586) so that a doctrine pass whose MAJORs are all plain risks closes the cycle and its
  application lands with no pointer. That alters how his 2026-07-13 ruling is stated, on a reading
  the text itself calls the repo's, "put to him to confirm (`460/080`)". The label is at 849-852,
  270 lines on; at 582-586 the change reads as settled. (b) "It is put to him to confirm" has no
  date and no way to tell, from the text, whether he has; sixteen days on, either the reading is
  confirmed and the line is stale or an unconfirmed reading has been in force that long. (c) "He
  released that fourth on 2026-11-27": in this file "release" elsewhere means let go ahead (the
  release message, releasing the sibling). `160/1870` is closed, so here it means dropped. (d)
  "which under this rule closes the chain": whether `RK` was owed at all under the 2026-11-27
  wording turns on the class of FL1 and FL2, which the grounding does not give.
- **Counsel.** Repeat the label at 582-586, date the ask, say "dropped", and give FL1 and FL2 their
  class.

#### BV20 — minor, risk (a security hole). A hole stays in use when no one builds the demonstration

- **Evidence.** `REVIEW.md` 814-825: a security hole is fixed before use, but "each still needs a
  demonstration wherever one is possible"; reasoning stands in only where the demonstration would
  itself cause harm; "without either, it is a risk like any other". "Needs" is a filter here, not a
  duty laid on anyone. A hole a reviewer raises from reading, which could be demonstrated and is
  not, falls to a low-priority board item with the work in use, and for ordinary code the author
  makes that call (`BV6`). The same paragraph says why that is unsafe: "an attacker would supply the
  evidence first".
- **Class note.** By reasoning only; I built no case, so a risk.
- **Counsel.** For this one kind, make the demonstration a duty on whoever weighs the finding, or
  let shown reasoning stand in whenever the demonstration has not been built.

#### BV24 — minor, issue. The principal-ordered marker also switches off the refs-only checks

- **Evidence.** Bar findings are `grammar` findings, so the gate asks a pass the principal ordered
  to carry his words in `pointerscan:allow:grammar:` (docstring 211-213, README). That marker
  exempts the whole grammar detector for the item. A pointer that asks a question, aims the reviewer
  and names `..HEAD` as its bound gives three findings without the marker and none with it (probed).
  `160/2080` carries the marker now. The docstring presents the shared kind as a convenience and
  does not state the cost.
- **Counsel.** A scope of its own for the bar (`pointerscan:allow:bar:`), keeping the printed id
  where other tools pin three kinds.

#### BV21 — note. No test for work that should not be used before its pass

- `REVIEW.md` 977-985 lets a session propose an earlier pass for "work that should not be used
  before the pass" and says no more. The delta holds findings of five kinds back from use; it holds
  no unreviewed work back, though the bar's own second answer says what the worst failure is. The
  authors of the gate kept it report-only until this pass, which is that judgement made by hand. A
  lesser point: the text says an owed pass waits "with no approval asked", while the fleet brief
  prompt marks each brief "waiting on the principal's approval of the review tier". Rule 4 says
  approval is a separate setting, so the two can both be true, but the board then shows "waiting on
  approval" on passes the doctrine says wait on nothing.

#### BV22 — note. "Silent" means two things

- In the two-way test a failure is silent "when only a rarely taken path shows it", which is late
  but loud when it comes. In the five kinds it is "a failure normal use never shows". A finding that
  is silent in the first sense is not of the Silent kind in the second, and a session moving between
  the sections can carry the wrong one across.

#### BV23 — note. `160-` is written into the gate

- `_REVIEW_OWED_DIR` (999) reads any open item newly added under a `160-` folder as a queued pass.
  The docstring says "(atelier's `160`)". A child whose review-owed section has another number gets
  only the glyph leg. Stated in the code, not in the README's account for adopters.

### Where the issue and risk definition was hard to apply

- Easy: every finding on the gate's behaviour (`BV1` to `BV4`, `BV11` to `BV16`, `BV24`). A command
  or a live instance shows the failure.
- Hard: findings on text (`BV5`, `BV7`, `BV8`, `BV17`, `BV18`, `BV19`). The defect is shown; the
  harm is not. I called them issues where a command, two disagreeing lines or a live record shows
  the defect, and I would not argue long with a reader who called them risks.
- Hard the other way: `BV10` and `BV20` are the two I rate as most worth acting on among the
  unproven, and the rule files both as low priority because nothing has gone wrong yet. `BV10` is of
  a kind the rule fixes before use only with a demonstration, and a demonstration of a wrongly
  declined review needs the defect the review would have found.
- No meaning: "before the work is next used" for a tool that runs at every commit.

### Checked and not raised

- **An option-shaped `--base`.** `git rev-parse --verify` refuses it before `git diff` sees it;
  three values probed, no file written. Criterion: ASVS V5.3.8.
- **Links that leave the repo.** Five `../`, an absolute path and a URL are each refused. Criterion:
  ASVS V5.3.9, V12.3.1. (No test holds the absolute-path guard: `BV16`.)
- **The hook itself.** `git commit`, `git commit -a`, a linked worktree, and a record fixed only on
  disk all behave as the docstring says. Criterion: the README's plane claims.
- **The two-way narrowing test in live use.** `210/700` narrowed a detection and declined a pass on
  a pinned test and stated reasoning; a fair application. Criterion: `REVIEW.md` 703-726.
- **"One open pass per subject" and "Rule 3 decides who rules" as rules.** The commissioned design,
  not offered as his words. Answered under lenses 1 and 2; no finding.
- **Widening as a way round the bar.** A widened pointer is not read by the gate, but joining an
  open pass means more review, not less. Only the text's silence is raised (`BV18`).
- **A7.** No owed pass is left unrun by rule and none runs before its delta is complete.
- **The older `CHANGELOG.md` line** keying a re-check off any MAJOR (436-437). Dated history; the
  2026-11-27 entry says it replaces it.
- **The 0820 record's refused rung.** The bar gate is a different rung; only the README sentence is
  raised (`BV17`).
- **The brief's own facts.** Seven commits, the line counts, the blame map, the "unchanged since
  `78bf586e`" claim and every re-run figure reproduced.

### Overall

**PASS-WITH-FINDINGS — 2 MAJOR / 8 MODERATE / 11 minor / 3 note (24 findings).** Issues: 17 (`BV1`
to `BV5`, `BV7`, `BV8`, `BV11` to `BV19`, `BV24`). Risks: 4 (`BV6` grows with use, `BV10` silent,
`BV20` a security hole, `BV9` plain); notes carry no class.

Under the rule this pass reviews, the two MAJORs are issues, so a re-check of their fixes would be
owed, one pass, scoped to the fixes.

What I would rest on and what I would not. The doctrine text of the bar, the never list, the two-way
test and the next-drain default: usable as it stands, with `BV18` and `BV7` tidied. The
fix-before-use section: usable for what waits and what earns a re-check; its use-gate (`BV5`) and
its reach beyond code (`BV6`) want his word first. The gate: fine as a report, not fit to block
until `BV1`, `BV3`, `BV4`, `BV12` and `BV13` are fixed. The re-run split: sound in the dispatch
shape, unhomed in the fleet shape.

### Re-run ledger

| Line | Result at `a0cc5174`, 2026-12-13 UTC |
| --- | --- |
| Seven `git merge-base --is-ancestor <c> HEAD` | exit 0, all seven |
| `( cd tools && nice -n 10 python3 -m unittest test_pointerscan )` | Ran 131 tests in 85.8 s, OK, exit 0 |
| `… test_work_run_single_source` | Ran 13 tests, OK, exit 0 |
| `… test_subject_skills` | Ran 47 tests, OK, exit 0 |
| `nice -n 10 python3 tools/pointerscan.py --selftest` | "ok (0 failure(s))", exit 0 |
| Full suite, `( cd tools && nice -n 10 python3 -m unittest discover -p 'test_*.py' )`, once, single process | Ran 3786 tests in 2965.5 s, OK, exit 0 (09:29:08Z to 10:18:37Z; load average about 12 to 146 on 12 cores). Brief: 3786 tests in 3211 s, OK. |
| `pointerscan.py --root . docs` | exit 0; 33 findings (28 state, 5 grammar, 0 bar); 1005 files, 1289 items; "0 new queued pass(es)". Brief: 1004 and 1288; the difference is `160/2080`. |
| `pointerscan.py --root . --base 3693786f docs` | exit 0; 49 findings (28 state, 21 grammar, 16 marked bar); "18 new queued pass(es)". Brief: 17; the difference is `160/2080`. |
| The brief's `coldsweep` sweep | exit 0; 235 hits over 867 files; 1142 files excluded as barred |

NOT RUN: `/security-review` (reason above). No check needed a live write.

### Follow-up checklist, for after his rulings

- [ ] `BV1`: fix what briefing writes on the board, in one home; the gate reads it; a red-first test
  from a real "Briefed" line.
- [ ] `BV2`: his call on blocking; meanwhile the plan lists queued pointers whose record lacks the
  answers; correct or qualify `REVIEW.md` 771-772.
- [ ] `BV3`: a not-warranted line no longer discharges a queued pointer, or is tied to its pass;
  inline answers read or ruled out in the text.
- [ ] `BV4`: a real base on the CI plane; an honest `bar check:` line on a clean tree; the README
  and `CHANGELOG.md` say which plane checks.
- [ ] `BV5`: the question put to him with his 2026-11-25 words; the sentence labelled until he
  answers.
- [ ] `BV6`: "shown" defined for text and design; "next used" defined for standing work; who states
  the class.
- [ ] `BV7`: the three templates brought level; adopters told to re-copy.
- [ ] `BV8`: class carried in the brief skill, the orchestrator prompt, the fold step and the drain
  report.
- [ ] `BV9`: a home for the full-suite result; the fleet brief prompt given the bound or exempted in
  words.
- [ ] `BV10`: the plan lists declines since the last drain.
- [ ] `BV11` to `BV16`, `BV24`: the code fixes, each with its twin test; the two test-file lines
  moved.
- [ ] `BV17` to `BV19`, `BV22`: the wording fixes.
- [ ] `BV20`: the demonstration made a duty for a security hole, or reasoning allowed to stand in.
- [ ] `BV21`, `BV23`: his word on whether either wants a rule.
- [ ] Act 2 to check: every quotation against its source; 35/4/3, 13 and 8; whether any of the eight
  unanswered landings was his order; whether `460/080` was confirmed; whether A1 to A7 are the first
  brief's words unchanged.
