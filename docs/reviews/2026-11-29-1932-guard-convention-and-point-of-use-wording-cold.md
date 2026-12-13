# Cold review — a guard's own-work convention is a shared invariant, and a rule is worded for the moment of decision (`160/1510`)

**Status: REVIEWED 2026-12-13 UTC, both acts — PASS-WITH-FINDINGS (1 MAJOR, 5 MODERATE, 6 minor,
1 note; `GW1`–`GW13`); act 1 landed `6a533c2e`; every finding awaits the principal's ruling; nothing
applied.**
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

---

## Verdict — act 1 (2026-12-13 UTC)

**Overall: PASS-WITH-FINDINGS. 13 findings: 1 MAJOR, 5 MODERATE, 6 minor, 1 note.** The two
texts are honest about their standing (agent-drafted, unaudited, no scanner) and the scanners are
green. The guard subsection names a remedy its own argument says is not enough, and principle 6 is
a second statement of a floor that already has a home and that nothing points to from where a rule
gets written. Rule 3: every finding below is the principal's to decide. Nothing was applied.

### Provenance

- **Reviewer:** a fresh session spawned for this pass alone, running as model id
  `claude-fable-5-2` (Fable, the principal-named review tier, the newest version; tier checked at
  selection by the spawner, and this id is what the harness reports to me).
- **Spawned by:** headless orchestrator session `568dba15-ce93-4ac0-ac07-3ef1a6c92720` (Opus 5.5),
  itself started by drain session `0c4e71bc-fe98-49a7-969d-5b0d98d7c08b` (Opus 5.5). Both are
  rule-4 off-tier orchestrators: they hold the context partition, form no finding and write no
  severity. The spawn prompt says drain session `0c4e71bc` wrote no brief and no delta and started
  no brief-writer. I was not started or instructed by `78ca9153` or anything it started (the
  authors), nor by `8a554ca5` or its workers (the brief-writer). That is the spawner's statement,
  repeated; I cannot check session lineage from inside the pass.
- **The order this runs under**, as the spawn prompt quotes the principal, 2026-12-13: <!-- spellscan:allow: verbatim quote of the principal -->
  *"If we have a working and safe path to use API and/or batch API, there are any reviews that are
  suitable without reducing the integrity or quality of reviews. You can do those reviews using
  Batch and API from now for at least 100 dollars of API credit"*.
- **Barred-set choice:** as the brief names it (§ *Deferred reading*), unchanged.
- **Release message:** none yet. The spawn prompt says it will be the held sibling's path only.
  The sibling is known to me by file and count only (8 questions, 2 facts); I have not looked for
  it anywhere.
- **Contact:** none from any author or brief-writer session. The only instruction was the spawn
  prompt.
- **Review worktree:** `<WORKTREE>` (a linked worktree of this repo, HEAD pinned below). Written:
  this file, and the running log at `<REVIEW_LOG>`. Nothing else.
- **Spawn prompt, in substance and in its own order** (absolute paths replaced by `<WORKTREE>`,
  `<REVIEW_LOG>` and `<HELD_COPY>`; this was done by me). It is process only. It carried: the item
  number, the worktree and brief paths, and "read the brief in full first and follow it exactly";
  the provenance above; the partition ("do not look for it anywhere … released to you by message
  after your act 1 is committed"); what I may write (this file and the log, no commit, no push);
  the scanners to run on this file before finishing; the review-log duty; live systems read-only,
  no writes, fields allow-listed, no secret printed; load rules (`nice -n 10`, one process, no
  parallel runner); public-repo rules (session ids only, no private name, host or address, child
  repos by count); rule 3 (record all, apply nothing, prefix `GW`); and how to finish each act. It
  held no question about the delta, no pointer to where risk lives and no request about any
  finding. The orchestrator holds the full text; I have not reproduced it word for word, to keep
  this record short, and say so.
- **UTC day:** 2026-12-13. **HEAD pinned:** `b82551405a34` (the claim commit). The brief was
  written at `78bf586e`.

### What I read, and what I did not

Read: the brief whole; `REVIEW.md` whole; the delta, body-free, through `coldsweep --commit`; at
HEAD, `GUARDS.md` lines 1–182, § *What every check declares* and § *A rule with no home*;
`DOCUMENTATION.md` lines 1–200; `PROPAGATION.md` § *When a rule keeps breaking* whole, § *One
statement, stamped copies* and the head of § *Enforcement propagates too*; `EVIDENCE.md` §18 whole;
`DATA-PROTECTION.md` lines 1–62; `CONCURRENCY.md` § *Beyond the repo*; the `370` section README;
items `020/240` and `020/250` whole and the head of `020/220`; **the first line only** of `370/020`
and `020/230`.

Disclosed, because they carry someone's judgement of the two rules: the two enforcement-census
files under `docs/method/census/` (rows GRD6, DOC8, DOC9, and the 2026-11-23 file's § *Doctrine
defects found*) and the head of board item `115/500`. They are not on the barred list and I reached
them through the brief's own sweep. One of them states part of GW9 before I did; GW9 says where.

Not read: the session log, any prior verdict, the done-items archive (the two files the brief
names for it do not exist at this HEAD), the delta's message body, any `160` item beyond its title,
the two intent records beyond their first line, the held sibling. No `--include-barred` sweep was
run.

### Method

1. Confirmed the delta is in the tree and read it body-free. Checked that the three later commits
   on these paths do not touch a line the delta wrote.
2. Named my own load-bearing assumptions (below) before working the brief's A1–A6.
3. Read each doctrine the acceptance test names, at HEAD, for the rule reached and not the file.
4. Ran the brief's sweep for mirror sites, then targeted greps for each review question, each
   cross-pointer and the landing date of each neighbouring rule.
5. Sampled three of atelier's own guards that tell their own work apart, and probed one.
6. Re-ran the four scanner lines, one at a time under `nice`.
7. Privacy: searched the delta paths for the child's name, checked the child's visibility with a
   one-field read, counted the tree.

Every command and what it returned is in `<REVIEW_LOG>`; the ledgers below carry the ones a
finding rests on.

### My own load-bearing assumptions, named first

- **M1.** The remedy (write the convention down at the guard) would have prevented the recorded
  occurrences. **Damaged**, GW1.
- **M2.** The subsection's neighbours are the two it names, and it covers ground they do not.
  **Damaged**, GW2 and GW3.
- **M3.** The word "guard" here means what `GUARDS.md` says a guard is. **Damaged**, GW4.
- **M4.** Principle 6 says something the `PROPAGATION.md` floor does not, and a writer can tell
  which text to follow. **Half holds**: it adds a form and a cost limit; the shared half is stated
  twice. GW6.
- **M5.** A rule's writer meets principle 6 at the moment of wording a rule. **Damaged**, GW9.
- **M6.** "Not keyed to a condition a scanner could evaluate" can be obeyed by every rule.
  **Damaged**, GW7.

### The brief's assumptions

- **A1** (a header-stated convention survives the copy that forks it). **Damaged.** Walked on the
  text's own account: three copies had already drifted. A header line travels with a later copy of
  the file, which a playbook does not, and that much is true. It does not stop an edit to one
  copy's internal name, nothing compares the copies, and the guard still matches nothing and says
  nothing. It makes the drift a visible breach to someone reading that header. The same paragraph
  says a guard has no such reader. GW1.
- **A2** ("convention, not fact" is a line an author can draw). **Partly damaged.** By the text
  alone: `tools/worktree.py` matching a `<repo>-<feature>` directory name is a convention, clearly;
  `tools/stashscan.py` judging a stash by its commit date is a fact, clearly; `instruments/ccclose`
  attributing a claim by a session id written into a free-text line is both (a recorded id, which
  the brief's lens calls a fact, carried by a stamp format, which is a convention). The text gives
  three examples of a convention and none of a fact. GW4.
- **A3** (§18 and `DATA-PROTECTION.md` hold the rules the subsection says). **Half damaged.**
  `DATA-PROTECTION.md` § *Where the act is irreversible, a report is not evidence* holds
  "corroborate from the artefacts": confirmed. §18 does not say "a check shown once to display its
  failing state", and it already claims the guard case. GW2.
- **A4** (principle 6 adds nothing, or adds it without a second source). **Damaged** on the second
  limb. GW6.
- **A5** (both texts meet principle 6). **Split.** The subsection's second sentence is "Where it
  does, state the convention where the guard lives": situation, then act. It meets it. Principle
  6's own first sentence does not name where its reader stands. GW9.
- **A6** (no line of the delta names private context beyond class). **Confirmed** for the delta's
  50 lines. One hop away it does not hold. GW12.

### Lens 1 — approach and assumptions

**The guard subsection.** The class is not "an unwritten convention". On the text's own account it
is two or more copies of an executable whose guard recognises its work by strings the copies hold
separately, and which fails quiet on a miss. Writing the convention down is the cheapest rung and
the text itself rules it out one paragraph later ("the prevention has to be structural"). The house
already holds three stronger answers, none cited: one copy with a test that pins it
(`tools/allowmarker.py`, same class, in-house); a replay test that fails when the check stops
firing on its grounding incident (`GUARDS.md` § *What every check declares*); and a positive
control before a negative counts (`EVIDENCE.md` §18, which lists this very case). GW1, GW2.

**Principle 6.** It is partly new and partly a second statement. New: the form (situation, then
act, in the rule's own sentence), the cost limit, and the binding on new and changed rules. Second
statement: that framing is owed by every rule up front, in nearly the floor's own words. The home
of the obligation is the `PROPAGATION.md` floor; principle 6 would be sound as the home of the form
and the cost limit, pointing at the floor for the rest. Today neither points at the other as its
source in a way a tool can watch, and the floor does not point back at all. GW6. It does not meet
its own test for findability. GW9.

### Lens 2 — correctness, claim by claim

| # | Claim | Result |
|---|---|---|
| 1 | State the convention where the guard lives, and what may differ | The rule as written is clear. Its sufficiency is GW1; its silence on the side that produces the names is GW3 |
| 2 | Duplicating a file forks its conventions; a playbook rule does not travel | Holds as reasoning. It is also the reason the remedy is one copy, not a note in each (GW1) |
| 3 | The incident is accurately described; the header line is the general remedy | Not re-measurable here. Differs from the section README on the copy count (GW5). "The fix was one line" is GW5 |
| 4 | "A guard that cannot recognise the state … is not a guard"; prevention must be structural | The sentence is the section README's, word for word: confirmed. "Structural" contradicts the remedy (GW1) |
| 5 | §18 and `DATA-PROTECTION.md` cover the check and the report; this covers the guard | False as to §18 (GW2) |
| 6 | Binds as a review question; unaudited against atelier's own guards | Honest. The question has no home (GW10). A sample audit is GW13 |
| 7 | Situation then act; not keyed to a scanner's condition | GW7 |
| 8 | It is rung 1 made an obligation, on the floor `020/240` set | The floor says so too, in the same words: confirmed as fact, and that is GW6 |
| 9 | A clause, never a preamble; reword or split, not pad (`020/250`) | Matches `020/250`, which is still an open item. Sound |
| 10 | No scanner; `020/220`'s census to say | Consistent with the floor ("a check not built is a decision with its reason recorded"). The census has since answered (no scanner; GW9) |

### Lens 3 — completeness and harvest

- **Mirror sites (V3).** The brief's sweep found the delta's phrases in `docs/method` only at the
  two delta sites and in two census rows. No skill, child template, build standard or decision
  record states how a guard recognises its work or how a rule is worded, so nothing is stale. What
  is missing is a home for each review question (GW9, GW10).
- **What already existed and was not used.** `CONCURRENCY.md` § *Beyond the repo* rule 1, landed
  2026-11-09, is the other half of this same convention (GW3). `EVIDENCE.md` §18's class list and
  `tools/allowmarker.py` (GW1, GW2).
- **Sample of atelier's own guards.**

  | Guard | How it knows its own | Stated above the code? |
  |---|---|---|
  | `tools/stashscan.py` | It declines to: it reads age from the commit date, a fact, and says why ownership is not its call | Yes (module docstring) |
  | `tools/worktree.py` `_feature_worktree` | A `<repo>-<feature>` directory name | Yes (docstring directly above) |
  | `instruments/ccclose` `checkClaims` | The session id in the claim line, else a `claimed <date> <time>` stamp inside the session's window | No: two bare constants (lines 1193–1194). `instruments/cclive` holds a wider pattern for the same stamp |

  Two of three meet the subsection. The third is GW13.

### Lens 4 — security and privacy

- **Design altitude.** A guard that exempts or targets by a name anyone can choose is a trust
  boundary, and the subsection says nothing about who else can wear the name. The section directly
  above it (*Declare the threat model*) asks exactly that of every guard. GW11.
- **Privacy.** The delta's own lines name no child, host, person or path: confirmed by search (0
  files under `docs/method` carry the child's repository name). The section README the subsection
  cites names the child's repository on its line 9; that repository's visibility reads PRIVATE.
  GW12.
- **Code altitude.** `/security-review` NOT RUN, discharged with grounds: the delta is markdown,
  which the scanner's own exclusions bar, so a clean pass would be empty by definition; and it
  reads the pending diff, which in this worktree is this brief.

### The standing checklist

- **V1 (no claim stronger than its evidence).** GW2, GW5, GW8.
- **V2 (re-run).** The four scanner lines re-run, all exit 0 (ledger below). The incident's
  figures (three copies, 366 GB) are a child's account and cannot be re-measured from this repo.
  No test pins either text.
- **V3 (mirror sites).** Swept; nothing stale. Missing homes: GW9, GW10.
- **V4 (one fact, one home).** GW6.
- **V5 (no contradiction; cross-references checked for the rule reached).** `DATA-PROTECTION.md`:
  rule reached, "corroborate from the artefacts". `EVIDENCE.md` §18: rule reached is "a negative
  needs a positive control first", which is not the gloss given, and which already lists the guard
  case (GW2). `PROPAGATION.md` rung 1 and floor: rules reached, and restated (GW6). `020/240`,
  `020/250`, `020/220`: each holds what principle 6 says it holds. Internal: GW1, GW4, GW7, GW8.
- **V6 (security and privacy).** Lens 4 above.
- **V7 (provenance).** In the brief and repeated above.

### Findings

Each names its class under `REVIEW.md` § *When a finding is fixed before use*. Counsel is mine,
labelled, and binds nobody.

**GW1 — MAJOR — the remedy is the one the subsection's own argument rules out.**
Class: **risk, of the silent kind**. No failure of the doctrine itself was produced; GW13 shows the
class live in this repo with the convention written down beside one of the two copies.
The subsection says a guard "fire[s] when nobody is looking, so the prevention has to be
structural". Its remedy is a sentence in a file header, bound "as a review question". That is a
written rule for a reader, which is what the same paragraph says a guard does not have.
`PROPAGATION.md` § *When a rule keeps breaking* says to test a rung "against the incidents before
stopping on it". Tested: on the text's account the match had "already failed once" on each string
alone, and then failed on both. A header line stops none of those; it lets a reader of that file
see that a rename is a breach. Three things would have stopped or shown it, and the house already
holds each: one copy, pinned by a test (`tools/allowmarker.py`'s docstring records the same class,
a marker convention "applied copy by copy" that "silently voided nine live allow-markers", and
calls single-sourcing "the upstream fix"); a replay that fails when the guard stops firing on its
incident (`GUARDS.md` § *What every check declares*, *Grounding and replay*); and a control that
makes the guard show a match before its "nothing to exclude" counts (`EVIDENCE.md` §18). The
subsection cites none and does not say why no check is owed, which the floor asks for ("a check not
built is a decision with its reason recorded, not silence"). The harm is the brief's worst case:
the doctrine reads as having answered the class.
*Counsel:* keep the stated-convention duty as the least a guard owes, and put the structural
answers above it in order: recognise by a fact where one exists; else one copy; else a replay or a
control that fails when the guard matches nothing it should.

**GW2 — MODERATE — claim 5 is wrong about `EVIDENCE.md` §18.**
Class: **issue** (shown by reading §18 at HEAD and by `git log -S`).
The subsection says §18 is "a check shown once to display its failing state" and that §18 and
`DATA-PROTECTION.md` "cover the check and the report. This covers the guard." §18's rule is that an
instrument must "display a positive: the same instrument, in the same run and syntax, against a
case already known to be present". That is a positive, each run, not a failing state, once. And
§18's own class list ends "a guard matching a naming convention the other copy does not use": it
claims this incident. That line landed in `23b8570f` on 2026-11-09, before the delta. So the split
"they cover the check and the report, this covers the guard" does not describe the tree.
*Counsel:* say §18's control applies to a guard's "nothing found", and that this subsection adds
where the convention is written.

**GW3 — MODERATE — the other half of the same convention is in `CONCURRENCY.md` and the two do
not meet.**
Class: **risk**.
`CONCURRENCY.md` § *Beyond the repo* rule 1 (landed 2026-11-09, from the same day's incidents)
tells whoever *launches* a job to put an owner marker in its name, and records that "the tool there
could not recognise its own unnamed verifier, and restarted it". It ends: the convention "is not
specified further". The new subsection tells whoever writes the *guard* to state the convention
"where the guard lives". A naming convention has two ends, the one that writes the name and the one
that matches it, and each text binds one end without naming the other. The heading says "shared
invariant"; the body never says shared between whom. In the grounding case both ends sat in one
file, which is why a header line could reach both; that is not the general case (GW13 is one where
the writers are board text and skills, and the matchers are two instruments).
*Counsel:* one cross-reference each way, and one sentence saying the convention is stated where
both ends can read it.

**GW4 — minor — "guard", "fact" and "shared invariant" are used past what the file defines.**
Class: **risk**.
`GUARDS.md` opens: "A guard is a check that can refuse work: a scanner, a floor gate, a hook", and
"It does not say how to detect things." The subsection's guard is an operational tool's
restart-exclusion step, and its subject is how a guard detects. "A fact" is never exampled (A2: one
of three sampled guards could not be classed by the text). "Shared invariant" appears only in the
heading.

**GW5 — minor — the incident account differs from the section README, and "the fix was one line"
claims more than a line can do.**
Class: **risk** (to be settled at reconcile against the intent record).
The subsection says "three copies"; the section README's table says "two copies of one tool held
different internal names". The subsection says "The fix was one line in the file's own header". A
comment cannot make three drifted copies match again; either the names were also re-aligned and the
text leaves it out, or the drift stands. The italic words read as a quotation and carry no source.

**GW6 — MODERATE — principle 6 states the floor a second time, unstamped, and the floor does not
point back.**
Class: **risk**.
`PROPAGATION.md`: "keyed to the situation the reader will be standing in when they decide, not to a
condition a scanner can evaluate. This is rung 1 made a design obligation, not a remedy held back
until the third breakage." Principle 6: "names the situation the reader will be standing in when
they decide … not keyed to a condition a scanner could evaluate … rung 1 made an obligation on
every rule up front, not a remedy after the third breakage". `DOCUMENTATION.md` introduces its
principles as ones that "point, rather than restating (principle 1, applied to itself)". Principle
6 names its source, which is half of what § *One statement, stamped copies* asks; it is not marked
as a copy, and it is not narrowing-free in the other direction: it adds a form ("its own sentence
… then the act") and a cost limit the floor does not carry. `grep DOCUMENTATION
docs/method/PROPAGATION.md` returns nothing, so a reader at the floor cannot learn the cost limit
exists. Two texts, each partly canonical, is the shape that section calls the defect.
*Counsel:* the floor keeps the obligation; principle 6 keeps the form, the cost limit and the
binding, points at the floor for the rest, and the floor gains one pointer back.

**GW7 — MODERATE — "not keyed to a condition a scanner could evaluate", made an obligation on
every rule, forbids the form the repo's own hard rules take.**
Class: **risk, of the kind that grows with use** (it binds every new and changed rule).
Principle 6 names "no X in file Y" as the form a rule is not to take. This repo's first hard
constraint reads "No personal data beyond the closed list in `docs/PERSONAL-DATA.md`", and a rule
with a checker has to state the checker's condition somewhere. The programme this came from asked
for doctrine "enforced *and* directive": both. The 2026-11-23 census reads the breach literally
("a rule written as 'no X in file Y'"). Read that way, a writer changing a checked rule must remove
the condition a scanner needs; read the other way ("not *only* keyed") the sentence does not say
so. The same words in the floor are a description of framing; here they are a prohibition with an
example.
*Counsel:* "not only"; the situation leads, the condition may follow.

**GW8 — minor — the opening premise is stronger than the house's own doctrine allows.**
Class: **risk**.
"A guard fires after the act, on a choice already made; only the wording reaches the reasoning
that makes it." `GUARDS.md`'s fourth requirement has guards that "forbid the act"; a commit hook
fires before the commit lands; `DOCUMENTATION.md` itself says an error message is documentation
"read at the highest-stress moment of need"; rung 2 aims a check "at the trigger"; and board item
`020/460` describes a hook plane that puts a rule "in front of the session at the moment it
applies". "Only" is not true of the tree.

**GW9 — MODERATE — principle 6 fails its own question, and nothing brings a rule's writer to
it.**
Class: **risk, silent** (a wording rule nobody is asked to apply fails by not being noticed).
Its test is "could a reader find this from where they stand?" and "a rule whose first sentence
already names the situation has met it". Its own first sentence, "A rule is worded for the moment
of decision", names no situation and no act; the act arrives in sentence three, as a description.
A session wording a rule stands in the file it is editing, the board item, or a skill. Principle 6
sits sixth in a list in the documentation doctrine, between artefact forms and the vendor-docs
seam. No onramp, skill, template, the floor it derives from, or `REVIEW.md`'s checklist points to
it (sweep and greps in the log). **Already on the board in part:** the 2026-11-23 census found
that no review asks the question, and `115/500` (open) carries it as its second defect, with the
census's answer that no scanner is worth building and the question needs a home in `REVIEW.md`'s
checklist. I read that before writing this finding and it states that half first. What this adds:
the self-test, and the writer's side (the floor and the files where rules are written do not point
here either).

**GW10 — minor — the guard subsection's review question has no home either.**
Class: **risk, silent**.
"*What does this guard match to know a thing is its own, and where is that written?*" appears only
in its own paragraph. The census lists the rule (GRD6) as directive-only and files no defect for
it, unlike DOC8. Same class as `115/500`'s second defect; not on the board. `GUARDS.md` § *What
every check declares* is where a guard's author is already made to answer questions.

**GW11 — minor — nothing on who else can wear the convention.**
Class: **risk** (a security question, no hole shown).
A name prefix or marker string is free for any actor to copy, so a guard keyed on one can be made
to exempt, or to target, work that is not its own. The subsection directly above asks every guard
to declare "who it protects, and from whom". One sentence tying own-work recognition to that
declaration is missing. No instance was produced.

**GW12 — note — the delta is class-only; the record it cites is not.**
Class: **risk, irreversible kind, already incurred and outside this delta**.
The subsection says "a child repo" and names nothing. `370/020`'s section README, which the
subsection sends the reader to, names that child's repository; a one-field read shows the
repository is PRIVATE. The name is in 49 tracked files, 27 of them under `docs/roadmap`, none
under `docs/method`. `leakscan` passes that README. This pre-dates the delta and the delta did not
widen it; it is recorded because lens 4 asked whether anything identifies the child, and the honest
answer is "not in these lines, and one pointer away, yes". Whether the board may name private
children is a wider question than this pass.

**GW13 — minor — sampled guard: `ccclose` and `cclive` hold two patterns for one claim stamp, and
`ccclose` states neither.**
Class: **issue at unit level** (shown by probe; `ccclose` was not run end to end).
`ccclose`'s "No live claim left" check attributes a claim to the closing session by the session id
in the line, else by `CLAIM_TIME`, which needs lower-case `claimed` and a time of day. `cclive`'s
`CLAIM_STAMP` accepts upper case and a bare date, and its comment says "some boards write" the
upper-case form. Probe, the two patterns copied out and run in `node` on three stamps: lower-case
with time, both match; `CLAIMED 2026-11-09 12:42 UTC`, `ccclose` false, `cclive` true; date only,
`ccclose` false, `cclive` true. By the code (lines 1219–1236) an unmatched claim without the
session id is counted under "others" and the check returns `pass`, printing the count. So a
session's own claim in either of those forms is not recognised as its own at close. This is the
subsection's class in this repo, and it is also evidence for GW1: `cclive`'s comment writes the
convention down and names the fork, and the fork is still there.

### Sound, with the evidence

- The delta's lines are intact at HEAD; the three later commits touch `GUARDS.md` at lines 548, 605
  and 645 only.
- Claim 4's sentence and "worse than the report cases in one way" match the section README.
- "Agent-drafted … not a ruling of Mike's" appears on both texts, and neither quotes him.
- Principle 6's cost limit matches `020/250`; its floor citation matches `020/240` and the floor.
- The subsection's own lead meets principle 6 (A5).
- No private name, host, person or path in the delta's 50 lines (A6).
- All four scanners exit 0.

### Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `571cd373` (`--path docs/method`; the four board files left out) | yes | GW1–GW11 |
| tree at HEAD beyond the delta (sampling, cited records) | n/a | GW12, GW13 |

### Re-run ledger

Run from `<WORKTREE>`, 2026-12-13 UTC, HEAD `b82551405a34`, each under `nice -n 10`, one at a time.
Load average at the run: 12.7.

| Line | Exit | Coverage |
|---|---|---|
| `tools/linkscan.py --root . <the two files>` | 0 | 2 files, 2 internal links |
| `tools/pathscan.py --root . <the two files>` | 0 | 2 files, 9 path references |
| `tools/spellscan.py --root . <the two files>` | 0 | 2 files, 1,046 lines |
| `tools/leakscan.py --root . <the two files>` | 0 | 2 files, 1,046 lines, 0 advisory |

The brief saw 1,045 lines at `78bf586e`; `7e7b2ef6` has since added one line to `GUARDS.md`. The
brief listed two later commits on these paths; there are three at this HEAD.

NOT RUN, with why: `/security-review` (lens 4 above); `ccclose` end to end (it reads a live
session transcript, and the unit probe plus the code read carry GW13); anything in the child (out
of this repo).

### Follow-up checklist (for the principal's decision; nothing applied)

- [ ] GW1: decide whether the subsection ranks structural answers above the written convention.
- [ ] GW2: correct what §18 is said to hold and to cover.
- [ ] GW3: cross-reference `CONCURRENCY.md` § *Beyond the repo* rule 1 and this subsection.
- [ ] GW4: define the subsection's "guard" and "fact", or use the file's own terms.
- [ ] GW5: settle the copy count and what the fix was, at reconcile.
- [ ] GW6: one home for "framing is owed up front"; a pointer back from the floor.
- [ ] GW7: "not keyed" or "not only keyed".
- [ ] GW8: soften "only the wording".
- [ ] GW9: a home for principle 6 where rules are written; `115/500` already holds the review half.
- [ ] GW10: a home for the guard question.
- [ ] GW11: one sentence on imitable conventions, tied to the threat-model declaration.
- [ ] GW12: outside this delta; whether board records may name a private child.
- [ ] GW13: one claim-stamp pattern for both instruments, stated where it lives.

### Reconcile — act 2, 2026-12-13 UTC

Act 1 was committed as `6a533c2e`, unrevised, before anything below was opened. Nothing above
this heading has been changed.

**Release message, from orchestrator session `568dba15`, paths replaced by placeholders (done by
me):** "Act 1 is committed and pushed to main as 6a533c2e, unrevised. Act 2 may now read this one
held file: `<HELD_COPY>`. You may also now open the records the brief bars until phase 2. Append
`### Reconcile` beneath your verdict in the brief per the brief's Phase 2; never revise act-1 text;
do not fold the sibling in yourself (I fold it verbatim). Keep appending to your review log. Run
the same scanners on the brief before finishing, then end with "ACT 2 SAVED"." Process only: no
question about the delta and no request about a finding.

**Opened at act 2:** the held sibling (8 questions, 2 facts); the delta commit's message body;
intent records `370/020` and `020/230` whole; item `160/1510` whole; and one prior verdict,
`docs/reviews/2026-11-09-0126-ladder-floor-cold.md` (the cold pass on the floor principle 6 rests
on; its findings LF1–LF7 and its reconcile). A second prior verdict
(`2026-11-09-0153-session-doctrine-batch-cold.md`, which covers the shared-host rule) was located
by search and its header and five matching lines seen; I did not read its findings, and no note
below rests on it. Not opened: the session log, other prior verdicts.

**The authors' account, in short.** The commit body calls the incident "a child's near-miss" and
both texts "agent-drafted". `370/020`'s close note says the subsection was "stated as a review
question … no scanner (there is no grep for a convention forked between copies)". `020/230`'s
close note says the home was chosen in `DOCUMENTATION.md` "because the obligation is about how a
rule is worded for its reader", and that `PROPAGATION.md` "already holds the floor (`020/240`) and
is pointed to". `160/1510` names what to test hardest: principle 6 "must not become the preamble
`020/250` warns against, and must not restate `PROPAGATION.md`'s `020/240` floor".

#### Per finding

- **GW1 (MAJOR) — stands.** The sibling's questions 1, 2 and 3 are this finding from three sides
  (would the line have prevented it; is a comment structural; why not a fact). The intent record
  shows where the contradiction came from: `370/020` says "the prevention has to be structural
  instead" and, in its next bullet, offers "the candidate rule, and it is cheap", then hedges the
  general form with "if it is worth generalising". The subsection carried both bullets into
  doctrine and dropped the hedge. One act-1 sentence is narrowed by the record: I wrote that the
  subsection "does not say why no check is owed". The reason exists, on the board, in the close
  note ("there is no grep for a convention forked between copies"). It is not in the doctrine
  text, and it answers a grep only, not a single copy, a replay or a control. So the finding is
  unchanged and the missing reason is "not in the text", not "not recorded anywhere".
- **GW2 (MODERATE) — stands.** The close note says "`030` [is] in `EVIDENCE.md` §18, and the
  section points to both". True of the file. §18 as landed also lists the guard case, which the
  note does not mention. Nothing in the sibling speaks to it.
- **GW3 (MODERATE) — stands, and the source record strengthens it.** `370/020` itself says the
  rule "sits beside `360`, *name what you launch*, which is the same problem approached from the
  launch side rather than the recognition side". The filer saw the two ends; the subsection left
  the sentence out.
- **GW4 (minor) — stands, with one angle added at reconcile** from the sibling's question 8: the
  heading states an invariant, the body states a duty, and the last paragraph calls it a review
  question, so a reader cannot tell which of the three they are being given. Same finding, same
  severity.
- **GW5 (minor) — half withdrawn, half stands as inherited.** The copy count is explained:
  `370/020` says the tool "is meant to exist byte-identically in three places" and that "the two
  copies used different internal names". Three copies, two of which differed; the section README
  counts the two. The subsection's "three copies that had drifted in both directions, with
  different internal names" blurs that but is not wrong. On the fix, the subsection repeats its
  source faithfully ("the instance was fixed by writing … into the header of the file itself").
  Whether the names were also brought back into line is not in any record in this repo, so the
  claim is the child's, carried unchecked, which is what the brief said of the figures. One more
  difference, small: the record says the guard "restarts a live 366 GB transfer" given such a job;
  the subsection's "would have restarted" and the commit body's "near-miss" agree with the section
  README. No harm is recorded.
- **GW6 (MODERATE) — stands, and is the test the authors set.** `160/1510` asks the reviewer to
  check that principle 6 does "not restate" the floor; the sibling's fact F1 sets the two passages
  side by side as I did. The close note's "is pointed to" is true and is half the job. The prior
  verdict adds history: its LF2 (written 2026-11-15, the day before this delta landed) found that
  the floor "states track (b)'s whole ask as doctrine" while `020/230` stayed open, and that what
  remained of `020/230` was "only a home for its review-time check". The delta then closed
  `020/230` by stating the obligation again and still gave the check no home.
- **GW7 (MODERATE) — stands.** Nothing in the sibling or records speaks to it. `020/230`'s own
  words are a contrast ("is not the same sentence as"), not a prohibition; the "is not keyed to …
  ('no X in file Y')" form is the delta's.
- **GW8 (minor) — stands, sharper.** `020/230` says "A guard fires *after* the act — at commit,
  at CI", and "Doctrine's other job is to change the reasoning". The source scoped the claim to
  two planes and said "other job". Principle 6 dropped the scope and wrote "only the wording".
  The overclaim was introduced in the compression.
- **GW9 (MODERATE) — stands.** The close note's reason for the home ("principle 5's neighbour")
  is about what the rule is, not where its reader stands. The prior verdict's LF6 found the same
  of the floor ("no index or writer-facing surface pointing at it") and suggested a *Writing a
  rule* surface; so two passes now say a rule's writer has nowhere to be sent. The sibling's
  question 6 asks whether principles 1–5 meet principle 6 and whether it binds changed rules
  only: the text does say "new and changed rules", so the older principles are not in breach;
  they are written the same declarative way, which is consistent with the self-test half of this
  finding.
- **GW10 (minor) — stands.** The close note confirms it was meant as a review question only.
- **GW11 (minor) — stands.** The sibling's question 5 is the same gap.
- **GW12 (note) — stands, wider than act 1 could see.** With the bar lifted: intent record
  `370/020`, which the subsection cites by number, names two private repositories, the host
  platform, an account's home path and the tool's file names. All of it pre-dates this delta. The
  class and the question for the principal are unchanged; the count of files is as act 1 gave it.
- **GW13 (minor) — stands.** The sibling's question 4 asked for a sample of two; act 1 took
  three. It also names `modelguard`'s own-launch checks, which I did not sample: a search of
  `tools/modelguard.py` for an own-launch match found no such wording, and I looked no further.
  Left out, said so.

#### The sibling's remaining points

- **F2 (author tier).** My provenance repeats no tier for the authors, so V1 is not engaged. For
  the record: the commit's trailers name a Sonnet 5.5 and an Opus 5.5 co-author, and both close
  notes say "a Sonnet worker, to be read by the orchestrator before landing".
- **Question 7 (has the census run).** `020/220` is still an open item, but two slices exist under
  `docs/method/census/`, and the 2026-11-23 slice answers principle 6's question: no scanner is
  worth building. So the line no longer defers to an owner that does not exist; act 1's claim-10
  row said so.

#### Formed at reconcile

None beyond the angle added to GW4. No finding is new, none changed severity, and one half of GW5
is withdrawn.

**Overall, restated: PASS-WITH-FINDINGS. 13 findings: 1 MAJOR, 5 MODERATE, 6 minor, 1 note**
(GW5 narrowed to its inherited half). GW1's class is unchanged: a risk of the silent kind, with
the class shown live in this repo by GW13 and no failure of the doctrine itself produced. Every
finding is the principal's to decide; nothing was applied.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-13)

The brief-writer held this file outside the tree from the day the brief was written; it was
never committed. Headless orchestrator 568dba15-ce93-4ac0-ac07-3ef1a6c92720 (Opus 5.5, off-tier,
forms no finding), started by drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b, released it to
the reviewer only after act 1 was committed and pushed as `6a533c2e`, and folds it here verbatim
after act 2. Release message, as sent: act 1 committed unrevised; the held file and the brief's
barred records now open; append `### Reconcile` beneath the verdict, never revising act 1, and
do not fold the sibling; keep the log; run the same scanners. Refused tool calls: none, the
orchestrator's or the reviewer's (its log records none in either act).

# Deferred sibling — `2026-11-29-1932-guard-convention-and-point-of-use-wording-cold` (`160/1510`)

Held by the orchestrator. Open only after act 1 is committed. Written 2026-11-29 UTC by an Opus
5.5 subagent worker of headless brief-writer session 8a554ca5; it wrote none of the delta and
forms no finding. These are the worker's own attack angles: a floor, never a fence. By count:
8 questions, 2 facts.

## Facts the worker observed (at HEAD `78bf586e`)

- **F1.** `PROPAGATION.md` § *What is owed, and what is earned (2026-11-09)* (about line 1135)
  already says: "Each rule is written down clearly and keyed to the situation the reader will be
  standing in when they decide, not to a condition a scanner can evaluate. This is rung 1 made a
  design obligation, not a remedy held back until the third breakage." Principle 6's second and
  third sentences say nearly the same thing in nearly the same words. Principle 6 says it is "on
  the floor `020/240` set"; whether it is a stamped copy, a pointer or a second source is V4's
  question.
- **F2.** Both `370/020` and `020/230` DONE notes say the text was applied "by queue run 78ca (a
  Sonnet worker, to be read by the orchestrator before landing)". The board item calls the author
  "the worker it dispatched" without naming a model. Not a defect in itself; it bears on V1 only if
  the verdict's provenance repeats a tier.

## Questions

1. The grounding fix was "one line in the file's own header: *filenames may vary, internal names
   must not*". Would that line have prevented the incident, given the two copies had *already*
   drifted in both directions? Or does it only make the next drift visible to a careful reader, which
   the subsection itself says a guard never has?
2. "The prevention has to be structural" (claim 4), but the remedy given is a comment. Is a header
   comment structural in the sense `PROPAGATION.md`'s rung 3 (or the ladder's top rung, *move the
   bytes*) uses the word? If not, the subsection contradicts itself.
3. Why not recognise one's own work by a fact (a recorded PID, a job id written at launch, a lock
   file) rather than a convention? The subsection does not say whether a convention is ever the
   right choice once the failure is known.
4. "Unaudited against atelier's own guards": the house has several tools that tell their own
   sessions, worktrees, stash entries or claims from a peer's (`ccclose`, `cclive`, `stashscan`,
   `worktree`, `modelguard`'s own-launch checks). Does any recognise its own work by a convention
   stated nowhere near the code? A sample of two is enough to make the "unaudited" line a finding
   or retire it.
5. A convention that another actor can produce (a name prefix) is also a way to be wrongly
   *excluded* by the guard. Is the security reading of the class missing from the subsection?
6. Principle 6 tells every rule to open with the situation ("when you are about to X, do Y"), and
   in the same breath forbids a preamble. Do principles 1–5 above it meet principle 6? If not, does
   principle 6 bind changed rules only, and does the text say so?
7. Principle 6 says "where one [scanner] is worth building is `020/220`'s census to say". Has that
   census run (the item's title calls it "the census nobody has run")? If not, the line defers to
   an owner that does not exist.
8. The subsection sits "beside the threat-model section" in `GUARDS.md`. Is it a threat (a guard's
   blind spot), a design rule, or a review question? Its last paragraph says "a review question";
   the heading states an invariant. Which does a reader take away?

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

# Review log — atelier 160/1510 cold pass (act 1)

Reviewer model id: claude-fable-5-2. Worktree: <WORKTREE>. All times UTC.

## 2026-12-13 act 1

- 00:40Z `uptime`: load averages 134 / 141 / 74. No existing log for this item (fresh start).
- Read the brief whole (281 lines). Read `docs/method/REVIEW.md` whole (1089 lines) for the
  verdict shape. Skipped the session-log step of the read order.
- `git rev-parse HEAD` -> b82551405a34. `git merge-base --is-ancestor 571cd373 HEAD` -> exit 0.
- `nice -n 10 python3 tools/coldsweep.py --root . --commit 571cd373 --path docs/method` -> exit 0;
  subject, stat, diff of 2 files (DOCUMENTATION.md +17, GUARDS.md +33); body not printed; 4
  board-store files left out; 0 rule-2 barred files touched.
- `git log --oneline 571cd373..HEAD -- docs/method/GUARDS.md docs/method/DOCUMENTATION.md` ->
  three commits (7e7b2ef6, fbff936d, ef4972e6); the brief listed two at its HEAD 78bf586e.
- `git show --format= -U0 <c> -- <two delta files> | grep '^@@'` for the three later commits:
  hunks at GUARDS.md 548, 605, 645 only; the delta's lines (GUARDS.md 151-182,
  DOCUMENTATION.md 162-178) are untouched at HEAD. No body printed (`--format=`).
- Read at HEAD: `docs/method/GUARDS.md` 1-182 and 688-740 (§ A rule with no home), and
  § What every check declares; `docs/method/DOCUMENTATION.md` 1-200;
  `docs/method/PROPAGATION.md` 958-975, 1088-1185 (§ When a rule keeps breaking, whole),
  1186-1222 (§ One statement, stamped copies); `docs/method/EVIDENCE.md` 403-488 (§18 whole);
  `docs/method/DATA-PROTECTION.md` 1-62; `docs/method/CONCURRENCY.md` 195-250, 1274-1300.
- Read (open per the brief): `docs/roadmap/370-…/README.md` whole; items `020/240`, `020/250`
  whole; `020/220` lines 1-14. Read first line ONLY of `370/020` and `020/230` (`head -1`).
- Read (not barred, disclosed as carrying evaluative text about the delta's rules): the two
  census files under `docs/method/census/` (rows GRD6, DOC8, DOC9 and the 2026-11-23 file's
  § Doctrine defects found, lines 364-392); board item `115/500` lines 1-11; section READMEs
  `360` (lines 44-60) and `020` (lines 422-440), reached through the coldsweep hits.
- Brief's coldsweep (three `--also-exclude`) -> exit 0, 84 hits over 876 files, 1128 excluded.
  The delta's phrases appear in docs/method only at GUARDS.md 151-154 and DOCUMENTATION.md 162,
  plus census rows GRD6 and DOC8. No skill, template, build doc or decision record carries them.
- `grep -rn -i "what does this guard match\|find this from where they stand\|review question"
  skills docs/build docs/method/REVIEW.md docs/decisions` -> no hit. Neither review question
  has a home outside its own paragraph.
- `grep -n DOCUMENTATION docs/method/PROPAGATION.md` -> no hit: the floor does not point at
  principle 6.
- `git log -S"a guard matching a naming convention the other copy" -- docs/method/EVIDENCE.md`
  -> 23b8570f, 2026-11-09. The delta landed 2026-11-16 UTC. So §18 already listed the guard
  case in its class a week before the delta said §18 "cover[s] the check".
- `git log -S"owner marker in its name" -- docs/method/CONCURRENCY.md` -> 2d685d7c, 2026-11-09.
  CONCURRENCY § Beyond the repo rule 1 (the producer side of the same naming convention, same
  incident day) pre-dates the delta; the delta does not cite it.
- `tools/allowmarker.py` 1-45: docstring records a marker convention held in twelve files,
  changed copy by copy on 2026-08-09, silently voiding nine markers in three children; remedy
  was one shared module plus `test_allowmarker.py`. In-house precedent for the same class.
- Sample of atelier's own self-recognising guards (lens 3, A2):
  1. `tools/stashscan.py` 1-60: declines ownership; uses age (committer date), a fact. States it.
  2. `tools/worktree.py` 503-515 `_feature_worktree`: `<repo>-<feature>` directory name, a
     convention, stated in the docstring above the code. Meets the subsection.
  3. `instruments/ccclose` 1193-1194, 1212-1237 `checkClaims`: attributes a claim to this
     session by the 8-hex id in the line, else by `CLAIM_TIME` inside the session's window. No
     comment states the convention. `instruments/cclive` 223-226 holds a wider `CLAIM_STAMP` for
     the same stamp and its comment says so. Does not meet the subsection; two regexes, one
     convention.
  Probe (node, regexes copied from the two files, three stamp forms): lower-case with time ->
  ccclose true, cclive true; upper-case `CLAIMED … 12:42 UTC` -> ccclose false, cclive true;
  date only -> ccclose false, cclive true. exit 0. By the code read, an unmatched claim without
  the session id goes to `others` and the check returns `pass`. Unit-level only: ccclose was
  not run end to end (load; it reads a live transcript).
- 00:43Z `uptime` load 12.7 / 74.9 / 59.6. Re-run list, one at a time under `nice -n 10`:
  linkscan exit 0 (2 files, 2 internal links); pathscan exit 0 (9 path references); spellscan
  exit 0 (1046 lines); leakscan exit 0 (1046 lines, 0 advisory). The brief saw 1,045 lines;
  7e7b2ef6 added one.
- Privacy: `git grep -l` on the delta paths: the child's repository name appears in 0 files
  under docs/method. The cited section README names it (line 9). Tree-wide: 49 tracked files,
  27 under docs/roadmap. `gh repo view <owner>/<name> --json visibility -q .visibility` (read
  only, one field) -> PRIVATE. leakscan on that README -> exit 0. Name not written here.
- CHANGELOG: no entry for the delta (`grep 370/020` none). Sibling doctrine landings are mixed
  (§18 has one, the shared-host rule has none), so no finding formed on it.
- Refused tool calls: none. Two of my own shell lines failed on zsh `=word` expansion in an
  `echo` separator; re-run with quoted separators, nothing lost.
- NOT RUN: `/security-review` (delta is markdown, which its exclusions bar; and the worktree is
  dirty with this brief once the verdict is written). ccclose end to end (see above). The
  child's own tool and figures (outside this repo).

### Candidate findings (act 1)
GW1 MAJOR remedy does not meet the subsection's own "structural" test; GW2 MODERATE claim 5
wrong about §18; GW3 MODERATE producer-side rule in CONCURRENCY not reconciled; GW4 minor
"guard"/"fact"/"shared invariant" undefined against the file's own definition; GW5 minor
incident account differs from the section README, and "the fix was one line"; GW6 MODERATE
principle 6 is a second statement of the floor; GW7 MODERATE "not keyed to a condition a
scanner could evaluate" read literally; GW8 minor premise overclaim; GW9 MODERATE principle 6
fails its own question and has no home; GW10 minor the guard question has no home; GW11 minor
imitable convention unaddressed; GW12 note cited README names a private child; GW13 minor
ccclose/cclive claim-stamp fork. Sound: claims 2 (in part), 4's sentence, 6, 10; A6.
- 00:5xZ verdict appended; Status line updated; datescan, spellscan, leakscan, linkscan, wrapscan exit 0 on the brief; pathscan exit 1 on the brief's own line 233 only (two archive paths the brief names that do not exist at HEAD; not my text, left as is). ACT 1 SAVED.

## 2026-12-13 act 2

- Release message received from orchestrator 568dba15: act 1 committed as 6a533c2e; one held
  path released; barred records opened. `git cat-file -t 6a533c2e` -> commit.
- Read: the held sibling whole (8 questions, 2 facts); `git log -1 --format=%B 571cd373` (body);
  `370/020`, `020/230`, `160/1510` whole.
- `grep -l` over docs/reviews for the floor's wording and the shared-host rule -> two prior
  verdicts. Read `2026-11-09-0126-ladder-floor-cold.md` lines 1-8, 398-476, 537-546, 564-572
  (LF1-LF6 and part of its reconcile). Saw the header and five grep lines of
  `2026-11-09-0153-session-doctrine-batch-cold.md`; its findings not read.
- `grep -n -i "own launch" tools/modelguard.py instruments/modelguard` -> no hit; modelguard not
  sampled further (sibling question 4 names it).
- Reconcile outcomes: GW1 stands (one sentence narrowed: the no-scanner reason is on the board,
  not in the text); GW2, GW3 (strengthened by 370/020's own "sits beside 360"), GW6 (strengthened
  by LF2 and by 160/1510's "must not restate"), GW7, GW8 (sharper: source said "at commit, at
  CI"), GW9 (LF6 same class), GW10, GW11, GW13 stand; GW4 gains one angle; GW5 copy-count half
  withdrawn (three places, two differed), fix half stands as an inherited, unchecked claim; GW12
  wider (the intent record names two private repositories and host detail; not repeated).
- No new finding at reconcile. Overall unchanged: PASS-WITH-FINDINGS, 1 MAJOR, 5 MODERATE,
  6 minor, 1 note.
- Scanners on the brief after the append: datescan, spellscan, leakscan, linkscan, wrapscan,
  reviewscan exit 0; pathscan exit 1 on the brief's own line 233 only (unchanged from act 1).
- Sibling NOT folded by me (orchestrator folds it verbatim). Refused tool calls: none.
  ACT 2 SAVED.
