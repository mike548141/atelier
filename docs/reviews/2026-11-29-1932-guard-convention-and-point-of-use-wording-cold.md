# Cold review — a guard's own-work convention is a shared invariant, and a rule is worded for the moment of decision (`160/1510`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1510-rule-4-cold-pass-queued-guard-convention-and-point-of-use-wording.md`

**Pass type:** doctrine cold pass, per `docs/method/REVIEW.md` rule 4. `GUARDS.md` governs how
every guard in the estate is designed; `DOCUMENTATION.md`'s principles govern how every rule is
worded. Both changes bind future agent behaviour (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Size of this pass:** small: one commit, 50 added lines over two doctrine files.
**Why it earns a review:** both texts are agent-drafted obligations with no scanner behind them, so
they bind only as written. The worst failures: the guard rule names the wrong remedy (a written
convention, where the defect class it grounds is a fork no comment prevents), so guards keep
failing quiet while the doctrine reads as having answered the class; and principle 6, an
obligation on *every* rule's wording, either duplicates a floor that already has its home (two
sources that will drift) or becomes the directive preamble on every rule that its own source item
warns against. A wording rule fails silent by being followed.

## Spawn provenance

- **Author of the work under review:** principal-opened queue run `78ca9153` (Opus 5.5, 2026-11-16
  UTC) and the worker it dispatched, which wrote the commit (per the board item). The author queued
  this pass and does not take it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d` (Opus 5.5), which the principal's review drain started on
  2026-11-29 UTC to brief owed passes for the 2026-11-30 drain; the session dispatched this worker
  for a set of `160` items. Neither wrote any of this delta. **Off-tier for review, disclosed: the
  worker forms no finding and writes no severity**, ran no review, used no Fable model, and stops
  after writing.
- **Barred from running or orchestrating this pass:** `78ca9153` and everything it started or
  instructed (the authors); `8a554ca5` and its workers, this one included (whoever writes a brief
  does not run it).
- **Contact, disclosed (rule 4):** the worker's only instruction came from session `8a554ca5`, its
  orchestrator: the item numbers, the order, a common instruction file naming method, header
  shape, held-sibling location and hard rules, and a provenance correction (say this brief was
  written by a worker). It carried no framing of the delta. No author session contacted the
  worker.
- **Who reviews:** a fresh Fable session spawned for this pass alone by a session that passes rule
  4's criterion. An orchestrator may hold the context partition and commit the records off-tier
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (rule 4).
- ⚠️ **Worker's exposure, disclosed:** its launch prompt and instruction file; `REVIEW.md` whole;
  `skills/review/brief.md` whole; the brief half of two earlier briefs, for house form; item
  `160/1510` whole; the intent records `370/020` (with its section README, which names private
  repos this brief does not repeat) and `020/230` whole, **including each DONE note, the authors'
  account of the placement and of what was not done**; the first lines of `020/240` and `020/250`;
  the delta read body-free through `coldsweep`; `PROPAGATION.md` § *When a rule keeps breaking*
  around its 2026-11-09 floor; `DOCUMENTATION.md`'s principle headings. It did **not** open any
  prior verdict or the delta commit's message body. Its harness also loaded user-level and repo
  instruction files, which hold private context this brief does not carry. Everything evaluative it
  formed is in the held sibling.

## The acceptance test

Neither text carries a ruling of the principal's: both say "agent-drafted … not a ruling of
Mike's". Judge them against the doctrine they must keep:

- **`PROPAGATION.md` § *When a rule keeps breaking*,** its rung 1 and its 2026-11-09 floor
  (*What is owed, and what is earned*), which rests on the principal's pick *"Written always,
  checker by value"* (an answer to options, recorded there, not a ruling in his words). Principle 6
  says it is that floor "made an obligation on every rule up front".
- **`DOCUMENTATION.md`'s own principles 1–5**, above all principle 1 (*one fact, one home*), which
  principle 6 sits beside.
- **`GUARDS.md`**, the threat-model section the new subsection follows, and `EVIDENCE.md` §18 and
  `DATA-PROTECTION.md`, which it names as the neighbouring answers for the check and the report.
- **`00-APEX.md`** (no claim stronger than its evidence) and `docs/PERSONAL-DATA.md` with the
  class-only rule for a private child's incident (`CLAUDE.md`, *Hard constraints*).

## What the work is

- **`571cd373`** — `guards: a guard's own-work convention is a shared invariant; rules worded for
  the moment of use (370/020)`. `docs/method/GUARDS.md`: a new subsection, *Where a guard
  recognises its own work by a convention, the convention is a shared invariant*, after the threat
  model. `docs/method/DOCUMENTATION.md`: principle 6, *A rule is worded for the moment of
  decision*.

Delta paths: `docs/method/GUARDS.md`, `docs/method/DOCUMENTATION.md`.

First confirm the tree holds the delta, then read the commit body-free:

```
git merge-base --is-ancestor 571cd373 HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit 571cd373 --path docs/method
```

Plain `git show` is barred: in its default format it prints the message body (the author's account)
before the diff, and reading is atomic (rule 1). The commit also touches the board (the two intent
records and the queue pointer); those are barred until phase 2, so always pass `--path`.

**Commits since, on these paths:** `git log --oneline 571cd373..HEAD -- docs/method/GUARDS.md
docs/method/DOCUMENTATION.md` listed two at `78bf586e` (`fbff936d`, `ef4972e6`); both edit other
sections of `GUARDS.md`, not a line the delta wrote. Pin your HEAD in the verdict.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (`CLAUDE.md`
step 4); the log is on rule 2's barred list, whatever your spawn prompt says.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1); these are a floor, never a fence.

**`GUARDS.md`, the convention subsection**

1. A guard that tells its own work from everyone else's by "a convention, not a fact" (a name
   prefix, a path, a marker string) must "state the convention where the guard lives, above the
   code that depends on it, and say which parts of a copy may differ and which may not".
2. "Duplicating a file duplicates its data and silently forks its conventions"; a rule in a
   playbook beside the guard "is one the next copy does not carry".
3. The grounding incident (a private child, 2026-08-23, described in the text) is accurately
   described, and its fix ("one line in the file's own header") is the general remedy.
4. "A guard that cannot recognise the state it exists to detect is not a guard"; for a guard "the
   prevention has to be structural" because no reader corroborates it.
5. `EVIDENCE.md` §18 and `DATA-PROTECTION.md` "cover the check and the report. This covers the
   guard."
6. "It binds new guard work as a review question … unaudited against atelier's own guards."

**`DOCUMENTATION.md`, principle 6**

7. "A rule's own sentence names the situation the reader will be standing in when they decide,
   then the act", and "is not keyed to a condition a scanner could evaluate".
8. It is `PROPAGATION.md`'s rung 1 "made an obligation on every rule up front", "on the floor
   `020/240` set", without restating that floor.
9. "The situation is a clause in the rule's own sentence, never a directive preamble"; a rule that
   would need a paragraph "is reworded or split, not padded" (the `020/250` cost guard).
10. It binds new and changed rules as a review question, with no scanner; whether one is worth
    building is "`020/220`'s census to say".

## Scope

The widest the work admits: the incident and its class, the decisions (placement, remedy, no
scanner), the prose, its cross-references and its mirror sites. The lenses organise it; they do not
bound it. Anything not named a non-goal is in scope, and a non-goal that fences off the risk is a
finding.

**Non-goals:** the private child's own tool and its fix (outside this repo; a public verdict names
no private child); the rest of `GUARDS.md` and `DOCUMENTATION.md` except where the delta must
reconcile with it; the `020/220` census itself. Whether atelier's own guards obey the new
subsection is **in scope**: the text says it is unaudited, and a reviewer may sample.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself first. Is writing the
   convention down the right remedy for the class, or is the class "two copies of an executable"
   and the remedy one copy, a check, or recognition by a fact (a PID, a recorded id) rather than a
   convention? Is principle 6 a new rule or a second statement of the `PROPAGATION.md` floor; if
   the latter, which is the home and which the pointer? Does principle 6 meet its own test: can a
   writer find it from where they stand when wording a rule?
2. **Correctness & quality.** Re-drive each claim above. Is claim 5 true of what `EVIDENCE.md` §18
   and `DATA-PROTECTION.md` say at HEAD (V5, checked for the rule reached, not only the file)? Does
   the incident's account in the text match what the intent record's title line and section README
   say (read those only as far as rule 2 allows, below)? Record each overclaim.
3. **Completeness / harvest.** Every surface that states how guards are built or how rules are
   worded (V3): the child templates, `skills/` that write rules or guards, the repo standard, the
   check-declaration standard under `docs/decisions/`; one home per rule (V4); no contradiction
   with principle 1, the `PROPAGATION.md` floor, or `GUARDS.md`'s own sections (V5). Sample two or
   three of atelier's own guards that identify their own work (the tools and instruments that
   recognise their own sessions, stash entries, claims or worktrees by name) and say whether each
   states its convention where it lives.
4. **Security & privacy**, mandatory. Design altitude: a guard that recognises its own work by a
   convention is a trust boundary; a convention another actor can imitate (a name prefix, a marker
   string) lets that actor be exempted or targeted. Does the subsection say anything about that, and
   should it? Privacy: the grounding paragraph describes a private child's tool, its names and a
   data size; check that nothing names or identifies the child, its host or its owner beyond class
   (`docs/PERSONAL-DATA.md`). Code altitude: the delta is markdown, which `/security-review`'s own
   exclusions bar, so a clean pass is definitionally empty; discharge it in one line with those
   grounds, or run it only from a verifiably clean tree, never over this brief or its sibling.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving.

- **A1.** A convention stated in a file's header survives the copy that forks it (probe: walk the
  grounding case; would the header line have stopped the drift, or only made it detectable?).
- **A2.** "Convention, not fact" is a distinction a guard's author can draw (probe: classify two of
  atelier's own guards' self-recognition by the text alone).
- **A3.** `EVIDENCE.md` §18 and `DATA-PROTECTION.md` hold the rules the subsection says they hold.
- **A4.** Principle 6 adds nothing the `PROPAGATION.md` floor does not already say, or says it
  without a second source (V4).
- **A5.** Principle 6's own wording meets principle 6, and the subsection's lead sentence does too.
- **A6.** No line of the delta names private context beyond class.

## Re-run obligation

Re-run, do not read. The worker ran each line once on 2026-11-29 UTC, from the worktree root, at
HEAD `78bf586e`, under `nice`, one process at a time. Read exit codes explicitly. Check `uptime`
first; the load average was about 222 on 12 cores when this was written.

```
nice -n 10 python3 tools/linkscan.py --root . docs/method/GUARDS.md docs/method/DOCUMENTATION.md; echo "exit=$?"
nice -n 10 python3 tools/pathscan.py --root . docs/method/GUARDS.md docs/method/DOCUMENTATION.md; echo "exit=$?"
nice -n 10 python3 tools/spellscan.py --root . docs/method/GUARDS.md docs/method/DOCUMENTATION.md; echo "exit=$?"
nice -n 10 python3 tools/leakscan.py --root . docs/method/GUARDS.md docs/method/DOCUMENTATION.md; echo "exit=$?"
```

Observed: each printed its clean line and exited 0 (linkscan 2 internal links checked; pathscan 9
path references checked; spellscan and leakscan 1,045 lines read over the 2 files).

The figures in the grounding paragraph (three copies, a 366 GB transfer) are a child's account, not
re-measurable from this repo; say so rather than treat them as re-run. No test pins either new
text. Say so rather than infer one passed.

## House rules for this pass

- **Live systems:** read-only only; no push, no write to GitHub, no network service changed. A
  check that needs a write is marked NOT RUN, with why.
- **Never print a secret** or any personal data. Child repos are read-only to you and reported by
  count only, never by name or path.
- Name your review worktree in the verdict. It is read-only to you except for THIS file. Other
  sessions are live on this machine: touch nothing outside your worktree and scratchpad.
- One heavy process at a time, foreground, under `nice -n 10`, never a parallel test runner. Never
  run an installed tool by bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write before phase 2 names the sibling by
  file and count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, private repo name, host or path. The intent record's
  section README names private repos; never carry those names into your verdict.
- Rule 3 and rule 4: this is self-authored doctrine, so **every finding is the principal's to
  decide**. Record all; apply nothing. Counsel per finding is welcome, labelled as counsel and kept
  beneath it, and each finding names its class (issue, or which kind of risk) so he can decide what
  is fixed before use (`REVIEW.md` § *When a finding is fixed before use*).
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in a held sibling under the rule-1 split, released by the orchestrator only after the reviewer's phase-1 findings are committed -->

Rule 2 bars, until phase 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every
prior verdict in `docs/reviews/` (prior passes exist on other parts of `GUARDS.md` and on the
`PROPAGATION.md` ladder; reconcile only after act 1), the delta commit's message body, every item
under `docs/roadmap/160-doctrine-review-owed/` beyond its title (this item carries the author's
framing of what to test), and these intent records beyond their first line, which carry the
authors' account of placement and of what was not done:

- `docs/roadmap/370-the-report-can-lie-while-the-work-is-fine/020-a-guard-that-cannot-see-what-it-guards.md`
- `docs/roadmap/020-policy-as-code-programme-five-tracks-mik/230-b-the-half-with-no-owner-doctrine-that-reaches.md`

The section README `docs/roadmap/370-the-report-can-lie-while-the-work-is-fine/README.md` (the
incident class) and items `020/240` and `020/250` (the floor and the cost the delta cites) are open
to you; they are sources the delta points at, not accounts of it.

The held sibling is not in the tree. The orchestrator holds it at
`~/.claude/fable-held/atelier--2026-11-29-1932-guard-convention-and-point-of-use-wording-cold.deferred.md`
(by count: 8 questions, 2 facts) and releases it after your act 1 is committed. Do not open that
path yourself before then.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/370-the-report-can-lie-while-the-work-is-fine/020-a-guard-that-cannot-see-what-it-guards.md \
  --also-exclude docs/roadmap/020-policy-as-code-programme-five-tracks-mik/230-b-the-half-with-no-owner-doctrine-that-reaches.md \
  "shared invariant|moment of decision|own work|convention, not a fact|point of use"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A6 and
the re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier, any orchestrator, what you read, the UTC day), per-lens answers, V1–V7
each answered or discharged with grounds, each assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `GW`:
`GW1`, `GW2`, …), each with a severity (MAJOR / MODERATE / minor / note) and a class, an overall
PASS / PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist, and
the method record `REVIEW.md` § *The lifecycle* requires. Then STOP: act 1 is committed, unrevised,
**before** the sibling is released. Edit no other file.

**Phase 2 (act 2).** Receive the sibling; open the barred records and the commit body; append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
authors' account, any finding formed at reconcile marked as such, and the overall line restated.
Never revise act-1 text. Then fold the sibling in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing.
