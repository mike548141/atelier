# Cold review — a relayed ruling never overrides a direct order, a worker's test runs are bounded, and session hygiene's item 1 reworded (`160/1520`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1520-rule-4-cold-pass-queued-relay-test-bound-session-hygiene.md`

**Pass type:** doctrine cold pass, per `docs/method/REVIEW.md` rule 4. Each change is a rule that
governs future agent behaviour: how a session weighs a peer's message against the principal's
order, what a dispatched worker may run, and when a session should end (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Size of this pass:** small: one commit of about 50 changed lines over three doctrine files, plus
a 12-line sync of the child template's `ECONOMICS.md` in a second commit of the same run.
**Why it earns a review:** the three rules each fail silent. A relay rule that is wrong lets a
peer's message stop or redirect a session against the principal's own order (the incident behind
it), or the reverse: it keeps a session working through a genuine stop. A test bound that is wrong
either lets shared-contract breaks reach `main` unrun (the measured cost the rule names) or
overloads a machine shared by many sessions. A session-hygiene lead-in that misstates the
principal's direction gets quoted back at him, as the old one was. None of these reds a test.

## Spawn provenance

- **Author of the work under review:** principal-opened queue run `78ca9153` (Opus 5.5, 2026-11-16
  UTC) and the worker it dispatched, which wrote both commits (per the board item). The author
  queued this pass and does not take it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d` (Opus 5.5), which the principal's review drain started on
  2026-11-29 UTC to brief owed passes for the 2026-11-30 drain; the session dispatched this worker
  for a set of `160` items. Neither wrote any of this delta. **Off-tier for review, disclosed: the
  worker forms no finding and writes no severity**, ran no review, used no Fable model, and
  stops after writing.
- **Barred from running or orchestrating this pass:** `78ca9153` and everything it started or
  instructed (the authors); `8a554ca5` and its workers, this one included (whoever writes a
  brief does not run it); and queue run `d0ca5d24`, which filed the test-bound intent record
  from its own run's incident (no delta line, barred out of caution).
- **Contact, disclosed (rule 4):** the worker's only instruction came from session `8a554ca5`, its
  orchestrator: the item numbers, the order, a common instruction file naming
  method, header shape, held-sibling location and hard rules, and a provenance correction (say
  this brief was written by a worker). It carried no framing of the delta. No author session
  contacted the worker.
- **Who reviews:** a fresh Fable session spawned for this pass alone by a session that passes rule
  4's criterion. An orchestrator may hold the context partition and commit the records off-tier
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (rule 4).
- ⚠️ **Brief-writer's exposure, disclosed:** its launch prompt and instruction file; `REVIEW.md`
  whole; `skills/review/brief.md` whole; the brief half of two earlier briefs, for house form;
  item `160/1520` whole; the three intent records `320/740`, `180/200` and `270/050` whole
  (**including each DONE note, the authors' account of placement and of what was left undone**);
  both delta commits read body-free through `coldsweep`; the later diff of the dispatch brief to
  HEAD; the test-run paragraph and `RECORD.md`'s full-suite bar at HEAD. It did **not** open any
  prior verdict or either delta commit's message body. It is itself a brief-writing worker under an
  orchestrator, so the test-run rule under review bound its own re-run lines here; it says so
  rather than judge it. Its harness also loaded user-level and repo instruction files, which hold
  private context this brief does not carry. Everything evaluative it formed is in the held
  sibling.

## The acceptance test

Judge the work against what it claims and against the words it answers:

- **On session hygiene**, the principal, 2026-10-03, verbatim (as `270/050` and the delta both
  hold it): *"You made the point that "ECONOMICS.md" says "One task per session". I don't think
  that quote be correctly i.e. you have infered my directions incorrectly. Add a job to the board
  to look at that because I expect you to do more than one task in each claude session
  transcript"*.
- **On the relay rule**, there are no words of the principal's on the rule itself. Its trigger is a
  private child's hand-up of one instance (class only), in which the principal named two holds as
  orders overridden. The rule's text is a candidate the child proposed and the worker adopted.
- **On the test bound**, there are no words of the principal's. Its trigger is a queue run's
  measured incident (load figures in the delta's grounding note).

The doctrine it must keep: `00-APEX.md` (*surface a genuine dilemma*, the principal's authority),
`CONCURRENCY.md` § *Three laws* (law 1: message is awareness, artefact is authority) and its
send list, `COMMUNICATION.md`, `RECORD.md`'s full-suite bar before a push to `main` (about line
227 at HEAD), `REVIEW.md` § *Re-run every "live-proven" claim* (the brief-writer's duty), and the
dispatch brief's own rule that it carries bounds only, never a relaxation of doctrine.

## What the work is

- **`97c73c44`** — `concurrency: relays never override direct orders; bounded worker tests; one
  line of work (320/740)`. `docs/method/CONCURRENCY.md`: a new relay paragraph in § *What the
  channel carries*; the fixed-obligations sentence in § *Orchestrated queue runs* now lists the
  test-run bound; a new paragraph *A worker's test runs are bounded too*.
  `docs/method/session-open/dispatch-brief.md`: one bound line and one table row.
  `docs/method/ECONOMICS.md` § *Session hygiene*: item 1's lead-in and body, and item 7's
  back-reference.
- **`704210fb`** — `records: this run's at-rest dates are UTC 2026-11-16; template ECONOMICS follows
  270/050`. Only its hunk on `docs/build/templates/docs/ECONOMICS.md` is in scope; the rest is
  board-only.

Delta paths: `docs/method/CONCURRENCY.md`, `docs/method/session-open/dispatch-brief.md`,
`docs/method/ECONOMICS.md`, `docs/build/templates/docs/ECONOMICS.md`.

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor 704210fb HEAD; echo "exit=$?"
git merge-base --is-ancestor 97c73c44 HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit 97c73c44 --path docs/method
python3 tools/coldsweep.py --root . --commit 704210fb --path docs/build/templates/docs/ECONOMICS.md
```

Plain `git show` is barred: in its default format it prints the message body (the author's account)
before the diff, and reading is atomic (rule 1). Both commits also touch the board; those hunks are
barred until phase 2, so always pass `--path`.

**Commits since, on these paths.** At `78bf586e`, when this brief was written,
`git log --oneline 97c73c44..HEAD -- docs/method/CONCURRENCY.md docs/method/ECONOMICS.md
docs/method/session-open/dispatch-brief.md docs/build/templates/docs/ECONOMICS.md` listed eleven
commits. Three of them edit the delta's own lines: `f239dc3b` (2026-11-26) extends the test-run
paragraph and the dispatch line with a brief-writing worker's duty (`320/910`); `1de3ef1f`
(2026-11-28) adds the wait rules beside it (`210/690`); `ec294f16` (2026-11-27) changes the
dispatch brief's pointer line (`460/020`). Those additions are other passes' subjects and are
non-goals, except where they change, undo or contradict a line this delta wrote. Judge the delta
as it stands at your HEAD, attribute each line with `git blame` or `git log -L`, and pin your HEAD
in the verdict.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (`CLAUDE.md`
step 4); the log is on rule 2's barred list, whatever your spawn prompt says.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1); these are a floor, never a fence.

**The relay rule (`CONCURRENCY.md` § *What the channel carries*)**

1. A relayed ruling "is awareness, not authority"; law 1, written for reservations, is "worth no
   more for a ruling a peer carries".
2. A direct order stands until the principal changes it; a conflicting relay goes to him "as a
   question quoting both texts"; the receiver goes on under the direct order and "pauses only if he
   says so".
3. A peer can make a session skip work "only through a live artefact claim (a reservation), never
   through a ruling".
4. It is the apex's *surface a genuine dilemma* "applied at the point of receipt".

**The test bound (`CONCURRENCY.md` § *Orchestrated queue runs*; the dispatch brief)**

5. A worker runs "the test modules for what it changed, under `nice`, and no more", plus four named
   modules (`test_allowmarker`, `test_report`, `test_templates`, `test_floor`) when it changes "a
   file other tools share".
6. "The full suite is the orchestrator's, or CI's, run one at a time at the landing, which is where
   `RECORD.md`'s full-suite bar before a push to `main` is met."
7. The dispatch brief carries the line; the bound is one of the fixed obligations every dispatch
   copies. The brief "carries bounds only, never a relaxation of standing doctrine".

**Session hygiene (`ECONOMICS.md` item 1 and item 7; the child template)**

8. The new lead-in, "Stay in one line of work; an unrelated pivot earns a fresh session", carries
   the real rule; "the cost is context carried for no use, not the number of tasks done"; "several
   tasks in one session is the expected case".
9. "A second task that uses what the session already holds belongs in it."
10. The child template's condensed copy says the same as the parent after `704210fb`.

## Scope

The widest the work admits: the incidents and the principal's words, the decisions (what binds,
who runs the full suite, what a peer may stop), the prose, its cross-references and every mirror
site. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope, and
a non-goal that fences off the risk is a finding.

**Non-goals:** the later additions named above (`320/910`, `210/690`, `460/020`), each its own
pass, except where they bear on this delta's lines; the rest of `CONCURRENCY.md` and
`ECONOMICS.md` except where the delta must reconcile with it; the private child's own handling.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself first. Is "awareness, not
   authority" the right rule for every relay, including a relay of the principal's *stop*, which an
   apex-level floor might want honoured first and asked about after? Is "the receiver goes on"
   safe where the relayed text is a safety stop and the direct order is older? Does a module-only
   bound plus four named modules catch the shared-contract class the grounding names, or does it
   rest on a list that will go stale? Is "context carried, not tasks done" the principal's direction
   or the worker's model of it?
2. **Correctness & quality.** Re-drive each claim above. Is claim 6 true of `RECORD.md`'s bar as
   written (does that bar allow a worker to land without the full suite, given workers do not push)?
   Does the dispatch line ("Never the full suite") relax a standing rule, contrary to the brief's
   own preamble? Record each overclaim against the text that makes it, including any line the
   grounding note does not support.
3. **Completeness / harvest.** Every surface that states these rules (V3): the skills that carry
   their own bounds blocks for workers or reviewers (`skills/fleet/`, `skills/review/`,
   `skills/work/`), the child template's `ECONOMICS.md` and `CONCURRENCY.md` copies if any,
   `COMMUNICATION.md`, the session-open prompt; one home per rule (V4); no contradiction with
   `RECORD.md`, the apex or law 1 (V5). Is "a file other tools share" decidable, and is the four-
   module list derived from anything a session can re-derive, or a hand list?
4. **Security & privacy**, mandatory. Design altitude: the relay rule is an authority boundary.
   Can a peer, or text injected into a peer's message, now steer a session by phrasing its relay as
   a direct order, or by holding a claim? Does "a peer can skip you only through a live claim" open
   a way to stall a session by claiming its work? The grounding note describes a private child's
   incident: check it names nothing beyond class (`docs/PERSONAL-DATA.md`). Code altitude: the
   delta is markdown, which `/security-review`'s own exclusions bar, so a clean pass is
   definitionally empty; discharge it in one line with those grounds, or run it only from a
   verifiably clean tree, never over this brief or its sibling.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving.

- **A1.** A receiver can tell a relayed ruling from a direct order in practice (probe: the
  channel's message shapes in `CONCURRENCY.md` and what a relay carries per the send list).
- **A2.** Continuing under the direct order is never the unsafe choice (probe: construct the case
  where the relay carries a stop the principal gave elsewhere, and walk the text).
- **A3.** The four named modules are exactly the shared-contract pins at HEAD (probe: find which
  test modules import or pin shared files, read-only, and compare).
- **A4.** `RECORD.md`'s full-suite bar and the new paragraph agree on who runs the suite and when.
- **A5.** The new item 1 lead-in states what the principal directed, no more and no less, and the
  template copy matches it in substance.
- **A6.** No skill or template copy still states a contradicting bound or the old lead-in.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2026-11-29 UTC at HEAD `78bf586e`,
under `nice`, one process at a time. Read exit codes explicitly. Check `uptime` first; the load
average was near 80 on 12 cores when this was written. Test lines run from `tools/`; scanner lines
from the worktree root.

```
cd tools && nice -n 10 python3 -m unittest test_templates; echo "exit=$?"; cd ..
cd tools && nice -n 10 python3 -m unittest test_work_run_single_source; echo "exit=$?"; cd ..
nice -n 10 python3 tools/linkscan.py --root . docs/method/CONCURRENCY.md docs/method/ECONOMICS.md docs/method/session-open/dispatch-brief.md docs/build/templates/docs/ECONOMICS.md; echo "exit=$?"
nice -n 10 python3 tools/pathscan.py --root . docs/method/CONCURRENCY.md docs/method/ECONOMICS.md docs/method/session-open/dispatch-brief.md docs/build/templates/docs/ECONOMICS.md; echo "exit=$?"
nice -n 10 python3 tools/spellscan.py --root . docs/method/CONCURRENCY.md docs/method/ECONOMICS.md docs/method/session-open/dispatch-brief.md docs/build/templates/docs/ECONOMICS.md; echo "exit=$?"
nice -n 10 python3 tools/leakscan.py --root . docs/method/CONCURRENCY.md docs/method/ECONOMICS.md docs/method/session-open/dispatch-brief.md docs/build/templates/docs/ECONOMICS.md; echo "exit=$?"
```

Observed: `test_templates` ran 58 tests, OK; `test_work_run_single_source` ran 13 tests, OK; each
scanner printed its clean line and exited 0.

**The grounding figures.** "A load of 310 on 12 cores", "10 to 25" after the bound, and "slipped
past module-only runs twice" are a past run's measurements. Re-derive what you can read-only (the
CI history on `main` for the first slip, through `gh run list` read-only; the commits the grounding
names), and say what you could not. The brief-writer did not run these.

No test pins the relay paragraph, the bound line or the item 1 lead-in. Say so rather than infer
one passed.

## House rules for this pass

- **Live systems:** read-only only; no push, no write to GitHub, no network service changed. Never
  send a message on the cross-session channel as a probe. A check that needs a write is marked NOT
  RUN, with why.
- **Never print a secret** or any personal data. Child repos are read-only to you and reported by
  count only, never by name or path.
- Name your review worktree in the verdict. It is read-only to you except for THIS file. Other
  sessions are live on this machine: touch nothing outside your worktree and scratchpad.
- One heavy process at a time, foreground, under `nice -n 10`, never a parallel test runner. Never
  run an installed tool by bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write before phase 2 names the sibling by
  file and count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, private repo name, host or path.
- Rule 3 and rule 4: this is self-authored doctrine, so **every finding is the principal's to
  decide**. Record all; apply nothing. Counsel per finding is welcome, labelled as counsel and kept
  beneath it, and each finding names its class (issue, or which kind of risk) so he can decide what
  is fixed before use (`REVIEW.md` § *When a finding is fixed before use*).
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in a held sibling under the rule-1 split, released by the orchestrator only after the reviewer's phase-1 findings are committed -->

Rule 2 bars, until phase 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every
prior verdict in `docs/reviews/` (prior passes exist on other parts of `CONCURRENCY.md` and
`ECONOMICS.md`; reconcile only after act 1), both delta commits' message bodies, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this item carries the author's framing of
what to test), and these intent records beyond their first line, which carry the authors' account
of the work and of what was left undone:

- `docs/roadmap/320-child-filed-findings-via-pointing-up/740-hand-up-a-relayed-ruling-can-silently-override-a-direct-order.md`
- `docs/roadmap/180-orchestrated-queue-runs-from-hand-carrie/200-the-dispatch-brief-carries-no-bound-on-test-runs.md`
- `docs/roadmap/270-open-questions/050-one-task-per-session-does-the-doctrine-say-what-was-directed.md`

The principal's 2026-10-03 words are quoted in full above, so the `270/050` record holds nothing of
his you need before phase 2.

The held sibling is not in the tree. The orchestrator holds it at
`~/.claude/fable-held/atelier--2026-11-29-1929-relay-test-bound-session-hygiene-cold.deferred.md`
(by count: 8 questions, 2 facts) and releases it after your act 1 is committed. Do not open that
path yourself before then.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/740-hand-up-a-relayed-ruling-can-silently-override-a-direct-order.md \
  --also-exclude docs/roadmap/180-orchestrated-queue-runs-from-hand-carrie/200-the-dispatch-brief-carries-no-bound-on-test-runs.md \
  --also-exclude docs/roadmap/270-open-questions/050-one-task-per-session-does-the-doctrine-say-what-was-directed.md \
  "relay|full suite|test_allowmarker|one task per session|line of work"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A6 and
the re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier, any orchestrator, what you read, the UTC day), per-lens answers, V1–V7
each answered or discharged with grounds, each assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `RT`:
`RT1`, `RT2`, …), each with a severity (MAJOR / MODERATE / minor / note) and a class, an overall
PASS / PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist, and
the method record `REVIEW.md` § *The lifecycle* requires. Then STOP: act 1 is committed, unrevised,
**before** the sibling is released. Edit no other file.

**Phase 2 (act 2).** Receive the sibling; open the barred records and the commit bodies; append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
authors' account, any finding formed at reconcile marked as such, and the overall line restated.
Never revise act-1 text. Then fold the sibling in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing.
