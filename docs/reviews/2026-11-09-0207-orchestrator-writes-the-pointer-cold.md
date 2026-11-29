# Cold pass — the orchestrator writes the review pointer at the landing, and the worker writes none

**Pass type:** doctrine cold pass, per `docs/method/REVIEW.md` rule 4 (a guard or a rule is doctrine
by function, rule 3).
**Tier:** Fable 5.1, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Status:** ACT 1 WRITTEN, 2026-11-29 UTC: PASS-WITH-FINDINGS (0 MAJOR, 1 MODERATE, 6 minor, 1
note), by a Fable 5.2 reviewer under off-tier orchestrator session 07693811, approved by the <!-- leakscan:allow:nz-phone: a session id, not a phone number -->
principal for this drain. Act 2 (reconcile) and the sibling's fold are pending. Brief written
2026-11-09 UTC by session `d4a0fcf3`, a headless Opus 5.5 brief-writer.
**Queue pointer:**
`docs/roadmap/160-doctrine-review-owed/986-rule-4-cold-pass-queued-orchestrator-writes-the-pointer.md`.
**Size of this pass:** small: about 20 lines of doctrine in two files.
**Why it earns a review:** This is doctrine every orchestrated run follows, and the pointer it
governs is the first thing a cold reviewer meets. The worst failure is a pointer that cites a ref
that no longer resolves, or a rule that cannot be followed as written.

## Spawn provenance

- **Author of the work under review:** a principal-opened Opus 5.5 queue run, session `deeac927`,
  2026-11-03, which wrote it inline (per the queue pointer). The author queued this pass and does
  not take it.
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
  account; every delta commit body-free through `tools/coldsweep.py --commit`; commit subjects
  through `git log`; `docs/reviews/2026-11-06-2027-secretscan-public-pem-spans-cold.md` whole,
  **including that pass's verdict and folded sibling** (a different subject, read for house form),
  the acceptance-test section and the status and overall verdict lines of
  `docs/reviews/2026-10-26-0928-g3-grace-metadata-sets-cold.md` (the counts only), and the opening
  30 lines of board item `160/980`; three lines of `docs/SESSIONS.md` and the opening of
  `docs/sessions/2026-11-06-2022-fable-passes-850e.md`; the results of the re-run lines below. It
  did **not** open any other prior verdict or any delta commit's message body. Its harness also
  loaded user-level and repo instruction files and a memory index, which hold private context this
  brief does not carry. Everything evaluative it formed is in the sibling.

## The acceptance test

No record the brief-writer read carries a ruling of the principal's on this rule. Judge it against
`docs/method/REVIEW.md` rule 4 (landing = queuing, and what a pointer may hold) and
`docs/method/CONCURRENCY.md` § *Orchestrated queue runs*.

## What the work is

- **`6e610dd`** — `concurrency: the orchestrator writes the review pointer at the landing`.

Delta paths, read at each commit and at HEAD:

- `docs/method/CONCURRENCY.md`, `docs/method/session-open/dispatch-brief.md`

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor 6e610dd HEAD; echo $?
python3 tools/coldsweep.py --root . --commit <sha> --path docs/method/CONCURRENCY.md --path \
  docs/method/session-open/dispatch-brief.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic (rule
1). The commit also touches board records; those are barred until phase 2, so always pass `--path`.

Then see what has landed on those paths since, and read anything new the same way, only as far as it
bears on this delta at HEAD: `git log --oneline 6e610dd..HEAD -- docs/method/CONCURRENCY.md
docs/method/session-open/dispatch-brief.md`.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- "The landing is the orchestrator's merge, not the worker's last commit" (the new paragraph).
- A worker's pointer "can only name what it can see: its branch and its worktree hashes".
- A pointer that names its delta by path and by the item it closes is one "no rebase or teardown can
  move".
- "A hash it cites must already be the one on `main`".
- The dispatch skeleton's new line and its grounding-table row, and the closing sentence's narrowing
  from "the board and review bookkeeping" to "the board bookkeeping".

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** the rest of `dispatch-brief.md` (pass `160/995`); the pointer grammar's own
enforcement in `tools/pointerscan.py`, except where this rule depends on it.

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
python3 tools/pointerscan.py --selftest
nice -n 10 python3 -m unittest discover -s tools
```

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
`docs/reviews/2026-11-09-0207-orchestrator-writes-the-pointer-cold.deferred.md` (a held-back file;
by count: 5 questions, 1 facts), every other item under `docs/roadmap/160-doctrine-review-owed/`
beyond its title, every delta commit's message body, and these intent records beyond their first
line:

- `docs/roadmap/180-orchestrated-queue-runs-from-hand-carrie/190-worker-pointers-cite-a-branch-the-merge-deletes.md`

The delta's own docstrings, comments, README, design note and `CHANGELOG.md` entries carry the
author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/180-orchestrated-queue-runs-from-hand-carrie/190-worker-pointers-cite-a-branch-the-merge-deletes.md \
  'writes the review pointer|writes no pointer|Write no review pointer|by the item it closes'
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions and the re-run
list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you were
spawned, your tier, any orchestrator, what you read, the UTC day), per-lens answers, V1–V7 each
answered or discharged with grounds, each load-bearing assumption damaged or confirmed with its
probe, a per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix
`OP`: `OP1`, `OP2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. Then STOP:
act 1 is committed, unrevised, **before** the sibling is opened. Edit no other file.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the delta's commit bodies;
append `### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions
and the author's account, any finding formed at reconcile marked as such, and the overall line
restated. Never revise act-1 text. Then fold the sibling in below the reconcile and delete it.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.

---

## Verdict — act 1 (cold reviewer, 2026-11-29 UTC)

**Overall: PASS-WITH-FINDINGS — 0 MAJOR, 1 MODERATE, 6 minor, 1 note.**

Moving the pointer from the worker to the orchestrator is the right move, and the paragraph's two
mechanical claims re-drive true. What does not hold is the name the rule tells the orchestrator to
give the delta: "the commit that closes `NNN/NNN`" is, in the landing shape this section governs,
often a board-only commit that carries none of the work (OP1). The rest is wording, mirror sites
and one line of the fixed block that contradicts the line after it.

Written before the held-back sibling, the intent record, any commit body or any prior verdict was
opened. Every finding is the principal's to decide (rule 3): recorded, nothing applied.

### Provenance

- **Reviewer:** a fresh session started for this pass alone. The model I find myself running as is
  Fable 5.2 (`claude-fable-5-2`), by my harness's own statement. The brief's Tier line says "Fable
  5.1"; rule 4 names the tier ("currently Fable"), not a version, and the spawn prompt named tier
  `fable`, checked at selection. I read the version in the brief as stale, not as a stop.
- **Spawned by** headless per-pass orchestrator session 07693811 (Opus 5.5, off-tier), which holds <!-- leakscan:allow:nz-phone: a session id, not a phone number -->
  the context partition, forms no finding and writes no severity. It was started by drain session
  3df9970b, which wrote no brief and built no subject under review; it generated the drain's
  config, ranked and sealed the queue, and started the passes. This is the spawn prompt's account;
  I cannot check either session's history from inside the pass.
- **Barred sessions (the brief's set):** `d4a0fcf3` (brief-writer), `74f2b8cd` (its coordinator)
  and `deeac927` (the author) with everything it started. The barred-set choice: the orchestrator
  took the brief's own barred list as given and checked that neither 3df9970b nor itself is on it.
  Nothing in my context shows a start or an instruction from any barred session.
- **Approval:** approved by the principal for this drain (the words are in the drain's private
  record).
- **Contact, disclosed:** none with the author, the brief-writer or its coordinator. The only
  message I received before writing this is the spawn prompt, quoted below.
- **Review worktree:** `<WORKTREE>`, detached at `48f0a467`. Written by me: this file only. The
  review log lives outside the repo at `<REVIEW_LOG>` and is folded in by the orchestrator.
- **Day:** 2026-11-29 UTC (`date -u`).
- **Start-up reading:** the session-log step was skipped (rule 2). The board index was not read.
  My harness loaded the repo's `CLAUDE.md`, user-level instruction files (private context, none of
  it carried here) and a git-status snapshot with five recent commit subjects before I read the
  brief; the subjects are board claims and unrelated tool commits, and none reads as an account of
  this delta.
- **Read, in order:** the spawn prompt; this brief whole; `docs/method/REVIEW.md` whole; the queue
  pointer's title; the delta body-free through `coldsweep --commit`; then at HEAD
  `CONCURRENCY.md` § *Integration hygiene* and § *Orchestrated queue runs* whole,
  `session-open/dispatch-brief.md` whole, and parts of `session-open/README.md`,
  `session-open-prompt.md`, `docs/roadmap/README.md`, `RECORD.md`, `PROPAGATION.md`,
  `CHANGELOG.md`, `tools/pointerscan.py`, `tools/board.py`, `tools/test_templates.py`,
  `skills/worktree/land.md`. Line ranges are in the review log.
- **Disclosures.**
  - The brief's sweep returned one line of
    `docs/method/census/2026-11-16-1142-record-review-concurrency.md` (row CON68), a later
    record's one-row description of this rule that calls it "directive-only" and says
    `pointerscan` "resolves no hash". It is not a verdict in `docs/reviews/`, but it is another
    hand's judgement of the rule, met before my findings were written. Probe P1 reaches the same
    fact independently.
  - Commit subjects were read through `git log --format='%h %s'`, never a body. Subjects of other
    deltas' commits name what they did ("board: pointers 160/997 and 160/998 cite the commits on
    main"); two of those are evidence in H5 below.
  - Files under `docs/roadmap/160-doctrine-review-owed/` were touched by name only (file lists and
    add dates). No content of any of them, and no content of the barred intent record, was printed
    or read. One counter read added `- [x]` lines in *other* board items, as a count.
  - No `--include-barred` sweep was run. No plain `git show` of a message body was run.
  - A slip of my own: a scratch probe written for the wrong shell created five one-line untracked
    files in the worktree root. They were seen in `git status` at once and removed; the tree is
    back to its start state (the sibling's ` D` line only) and no git state was touched. Detail in
    the log, P2.
- **Path substitution, done:** the spawn prompt below is verbatim except that each absolute path
  is replaced by a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`) and the lines are re-wrapped
  to this file's width. No `<HELD_COPY>` or `<HOME>` path appeared in it.

#### The spawn prompt (verbatim, paths replaced)

```text
You are the cold reviewer for one rule-4 doctrine cold pass in the public repo `atelier`.

**Who you are and what you review**
- Item: `atelier:160/986` (board item file
  `docs/roadmap/160-doctrine-review-owed/986-rule-4-cold-pass-queued-orchestrator-writes-the-pointer.md`,
  which you may read for its title only; the rest of the 160 folder is barred by the brief).
- Worktree (your review worktree): `<WORKTREE>`. Use absolute paths and `git -C "<WORKTREE>"`
  everywhere; never `cd`. Double-quote every path in a shell command.
- Brief: `<WORKTREE>/docs/reviews/2026-11-09-0207-orchestrator-writes-the-pointer-cold.md`. Read
  it in full first and follow it; use `docs/method/REVIEW.md` for the verdict shape.

**Start-up reading**: skip the repo's session-log step (`docs/sessions/`, `docs/SESSIONS.md`),
whatever the repo's CLAUDE.md read order says: the log is on the barred list (REVIEW.md rule 2),
and both this prompt and the brief say so. Likewise do not read the board index for other items'
state, prior verdicts in `docs/reviews/`, or anything else the brief's *Deferred reading* section
bars, until act 2.

**Provenance** (put this in your verdict's provenance):
- Review tier: `fable`, checked at selection.
- You were spawned by headless per-pass orchestrator session 07693811 (Opus 5.5, off-tier), which <!-- leakscan:allow:nz-phone: a session id, not a phone number -->
  holds the context partition, forms no finding and writes no severity. It was started by drain
  session 3df9970b, which wrote no brief and built no subject under review; it generated the
  drain's config, ranked and sealed the queue, and started the passes.
- Barred sessions (the brief's set): `d4a0fcf3` (brief-writer), `74f2b8cd` (its coordinator), and
  `deeac927` (the author) with everything it started. Neither 3df9970b nor 07693811 is among them, <!-- leakscan:allow:nz-phone: a session id, not a phone number -->
  and you were not started or instructed by any of them. The barred-set choice: the orchestrator
  took the brief's own barred list as given and checked that neither 3df9970b nor itself is on it.
- Approval: the pass runs under the principal's weekly drain order of 2026-11-30 NZDT, which is
  the brief's awaited approval of Fable work. This repo is PUBLIC, so write it as "approved by the
  principal for this drain (the words are in the drain's private record)".
- Quote this spawn prompt, the release message and any resume message in the verdict's provenance
  (REVIEW.md rule 4), verbatim but with each absolute path replaced by a named placeholder:
  `<WORKTREE>` for the worktree path, `<REVIEW_LOG>` for the review log path, `<HELD_COPY>` for
  the held sibling's path, `<HOME>` for any other home-directory path. Say in the verdict that
  this substitution was done.

**The model you run as**: state in the verdict's provenance the model you find yourself running
as. If it is not a Fable model (the review tier you were told), stop at once, review nothing,
write nothing, and reply to the orchestrator saying so.

**The partition**: the brief's `.deferred.md` sibling was removed from the tree on purpose. Never
look for it in git history, other checkouts, scratchpads or temp directories. You will be given
its location after act 1 is committed.

**The review log**: a review earns trust only if its method can be checked, so keep a running log
at `<REVIEW_LOG>` (one path per pass, outside the repo, so it survives a reboot). Record each
check and its result, with the exact command or file and line; each candidate finding with its
evidence and the criterion that decides it; each point checked and not raised. Enough for a third
party to re-run the method and reach the same verdict. No secrets or live captures in it. Keep
the wording to checks and evidence. This is a fresh pass: no log exists at that path yet; create
it.

**Private while running, open once done**: until act 2 is saved, no other session reads, edits or
comments on the log or steers the review, except on the principal's order or to stop harm. At the
fold the orchestrator appends it verbatim to the review under *Review log (reviewer, verbatim;
private while the pass ran, opened at the fold)* and deletes the file. The repo is public, so
write the log as you would public text: no home paths (use the placeholders), no private repo
names, no personal data.

**What you may write**: the review log, and otherwise only the brief file — act 1 below a `---`
divider, an updated Status line, at the file's own column width (≤ 100), absolute ISO dates from
`date -u`, NZ English. Act 2 is `### Reconcile` beneath your verdict. Do NOT fold the sibling in
or delete it yourself: the orchestrator does the fold, so ignore the brief's last sentence of
Phase 2 on that point. Never revise act-1 text in act 2.

**Live systems**: read-only reads as the review needs them. A verb of unsure effect counts as a
write. No live write of any kind (no push, no write to GitHub, no network service changed): a
check that needs one is NOT RUN, with the reason. Allowlist fields before printing, because
provider reads can carry credentials, and leave no captures in scratch. Probes use scratch copies
and synthetic fixtures under your own scratchpad, deleted when you finish.

**Load**: several passes run at once on this machine. Check `uptime` first. Run any test suite
under `nice -n 10`, one suite at a time, single process (no parallel runners), foreground with a
long timeout, and prefer the targeted tests a finding needs over the whole suite (run the brief's
re-run lines, but nothing heavier than they need).

**What you must not do**: commit or push (the orchestrator commits); open GUI apps; print a
secret; write to a live system; touch any file outside the brief file, your log and your
scratchpad.

**Public repo**: refer to orchestrators by session id only; never write a private repo's name or
path, a session name, an estate fact, or a home path (see Provenance for the placeholders). The
repo's pre-commit scan will check the brief; note that 8-digit session ids can trip the leak
scanner's phone-number rule, which the orchestrator will handle at commit with a marker if
needed.

**How to finish act 1**: when the act-1 verdict is written into the brief and your log is
current, reply with the overall verdict line, the tally (counts by severity), the brief's path,
and the words "ACT 1 SAVED". Then wait: the orchestrator will commit act 1 and send you a release
message naming the held sibling's path. Act 2 then reads that one file and the brief's barred
records, appends `### Reconcile`, restates the overall line, and ends with "ACT 2 SAVED".
```

### Method

In this order; each step's exact commands and returns are in the review log.

1. **Floor.** `git merge-base --is-ancestor 6e610dd HEAD` returned 0. The delta was read body-free
   with the brief's `coldsweep --commit` line: two files, 20 insertions, 2 deletions.
2. **My own assumptions**, written down after the diff and before any surrounding doctrine was
   read (lens 1, below).
3. **The delta at HEAD.** 26 later commits touch the two paths; one (`ec294f16`, `460/020`)
   touches the delta's own lines, appending the review-bar sentences. Read body-free, and only as
   far as it bears: it has its own queued pass. The delta's own sentences are unchanged at HEAD.
4. **Sweeps** with `coldsweep` (the brief's line, then a wider one for every surface that says who
   queues a pointer or what a pointer names) and three plain greps over unbarred trees.
5. **Probes.** P1: `pointerscan` on six synthetic pointers. P2: a scratch repository that re-drives
   the rebase, teardown and rejected-push cases. P3: a mutation of both delta surfaces in a scratch
   copy, with the tests and scanners that read them run before and after.
6. **Live behaviour from history**, by file names, commit subjects, counts and the local
   remote-tracking reflog only (H1 to H6): how landings in this repo have been shaped since the
   rule.
7. **The brief's two re-run lines.**

Left out, and why: the queued pointers written since the delta (their text is barred until act 2),
so how many of them use the rule's quoted form, and how many cite a hash that is not on `main`, is
NOT RUN here and owed at reconcile; `/security-review` (lens 4 below); any live or network read
(none was needed).

### Lens 1 — approach and assumptions

**Right problem, right hands.** The failure is real and mechanical: P2 shows a rebase landing
rewriting a worker's hash (`328195c` became `e595d5f`), the branch gone after teardown, and neither
old ref resolving in a fresh clone. Giving the pointer to the session that performs the landing
fits the rest of the section: the merge is already the orchestrator's (QR3, CONCURRENCY.md
lines 962–966), a worker's delta is the run's authorship (QR2, lines 1361–1364), and rule 4 puts
the pointer in the commit that lands the work. The altitude is one paragraph plus one copied line
in the dispatch skeleton, which is how this section carries every other worker bound. I found no
better home, and no surface that names the worker as the one who queues (rule 4's "the author" is
OP6).

**The assumptions I named, each with its probe:**

- **A1.** Each item has one landing, and it is the orchestrator's act. *Confirmed* (QR3; H4).
- **A2.** The orchestrator can write the pointer "in the landing itself" under any landing
  mechanic. *Confirmed in practice* (H4: the work and the pointer commit go up in one push).
- **A3.** The orchestrator knows enough to write it without having built the work. *Confirmed at
  HEAD only*: `ec294f16` added the worker's bar answers, and that is not this delta.
- **A4.** "The commit that closes `NNN/NNN`" names one commit, and that commit is the delta.
  ***Damaged*** (H1–H3; OP1).
- **A5.** The prescribed form agrees with rule 4's grammar and with `pointerscan`. ***Damaged***
  at HEAD (P1; OP1).
- **A6.** "Already the one on `main`" is achievable and stays true once written. ***Damaged***
  (P2 steps 3–5; OP2).
- **A7.** The worker line reaches every worker and collides with no other duty. ***Damaged***
  (OP3, OP4, OP6).
- **A8.** Every surface that says who queues a pointer was swept to agree. *Mostly confirmed*
  (S2, S4; OP6, OP7).
- **A9.** The grounding parenthetical is true to the record. *Partly confirmed* (H5); the rest at
  reconcile.

A2's note, not raised as a finding: with a rebase landing there is no merge commit, so "the
landing is the orchestrator's merge, not the worker's last commit" is true of the *act* and not of
the commit. The pointer then rides a board commit the orchestrator adds after the work. Rule 4's
series clause ("the last commit of the series … never in a follow-up push") makes that lawful, and
the reflog shows the practice honours it: in seven sampled landings the work commit was never a
pushed tip on its own.

### Lens 2 — correctness: the brief's claims, re-driven

- *"The landing is the orchestrator's merge, not the worker's last commit."* Holds as an act
  (above). Not raised.
- *A worker's pointer "can only name what it can see: its branch and its worktree hashes."*
  Overclaim: OP5.
- *A pointer that names its delta by path and by the item it closes is one "no rebase or teardown
  can move."* True of the words, and beside the point where the closing commit is not the delta:
  OP1.
- *"A hash it cites must already be the one on `main`."* Ambiguous between the local branch and
  the remote one, and the local reading reproduces the failure: OP2.
- *The dispatch skeleton's new line, its table row, and the closing sentence's narrowing.* The
  line contradicts the marker line beneath it (OP3) and states a rule its cited paragraph does not
  hold (OP4). The narrowing from "the board and review bookkeeping" to "the board bookkeeping" is
  right: with the line in the fixed block, no review bookkeeping is left for a dispatch to vary.
  Not raised.

- *Is "the worker writes no pointer" kept?* Where history can show it, yes (H6): all 94 commits
  that added a review-owed item since the delta sit on `main`'s first-parent line, and none of
  the four worker branches landed as true merges carries one on the worker side. For a rebase
  landing git cannot tell a worker's replayed commit from the orchestrator's own.

### Lens 3 — completeness and harvest

- **Mirror sites (V3).** No surface names the worker as the one who queues a pointer (S2, S4).
  `instruments/ccclose.design.md` line 691 and CONCURRENCY.md line 1248 already say the
  orchestrating session or the run queues it. Two sites were not swept: rule 4 itself (OP6) and
  the CHANGELOG (OP7).
- **One home (V4).** The rule lives in CONCURRENCY.md and the block copies it, except for the
  worker-side citation rule, which lives only in the copy (OP4).
- **Tests green on a broken delta.** P3: with the block's line and table row deleted and the
  CONCURRENCY.md paragraph replaced by its opposite ("The worker writes the review pointer. It
  cites its branch and its worktree hashes."), `test_templates` (58 tests), `test_stampscan`,
  `test_pathscan`, `test_work_run_single_source` (13) and `test_subject_skills` (45) all still
  pass, and `stampscan`, `pathscan`, `wrapscan` and `spellscan` return what they returned before.
  Nothing mechanical holds this rule: OP8.

### Lens 4 — security and privacy

- **Design altitude.** Threats that bear on a rule about who writes a published pointer, and what
  the design does with each: (1) *what the pointer publishes* — a push is publication here, and a
  pointer by path and item publishes less run-internal naming than one by branch (branch and
  worktree names carry a session's short id); nothing personal either way. (2) *what the pointer
  trusts* — at HEAD the orchestrator writes it from the worker's report, which is the author's own
  account of its work, and the pointer is the first thing a brief-writer meets, so a worker's
  framing could ride its report into the pointer. Rule 4's refs-only ceiling and `pointerscan`'s
  grammar leg bound that, warn-only; the old shape had the worker write the pointer directly, so
  the channel is no wider than it was. (3) *credentials, permissions, network, personal data* — the
  delta touches none.
- **Code altitude.** Discharged with grounds: the delta is two prose files and no code, so there
  is no vector class to check against a catalogue, and none was consulted.
- **`/security-review`.** Not run, with grounds: it reads the session's pending diff, which here
  is this brief and the removed sibling, and its exclusions bar markdown, so a clean pass would be
  empty by definition.

### The standing checklist

- **V1** (no claim stronger than its evidence): OP5; also the reach of "no rebase or teardown can
  move" in OP1 and of "already the one on `main`" in OP2.
- **V2** (re-run recorded proofs): the only recorded proof in the delta is the grounding
  parenthetical. Re-driven as far as unbarred history allows (H5): four pointers, queued between
  20:49 and 21:33 local time on the day, were corrected by two commits at 21:38 whose subjects say
  they now "cite the commits on main". "Of five" and what the four cited before are owed at
  reconcile. The mechanics behind it re-drive true (P2).
- **V3** (mirror sites): OP6, OP7; the rest swept clean.
- **V4** (one home): OP4.
- **V5** (no contradiction; cross-references checked for the rule reached): OP1, OP3, OP4.
  Cross-reference line: the paragraph's "`REVIEW.md` rule 4 puts a `⏳` pointer in the commit that
  lands the work" reaches REVIEW.md line 231, which holds that rule. The block's table row reaches
  CONCURRENCY.md lines 1146–1164, which hold "the worker writes no pointer" and do **not** hold
  "cite by path and item" for a worker's item or report.
- **V6** (security and privacy): lens 4 above; `/security-review` discharged with grounds.
- **V7** (spawn provenance): the brief states it; this verdict repeats it, with the spawn prompt.

### Per-commit ledger

- `6e610dd` (the delta): read body-free, yes (`coldsweep --commit` with both `--path`s).
  Findings: OP1–OP8.
- `ec294f16` (later; bears on the delta's lines): read body-free, yes (`coldsweep --commit`, the
  block's path). None raised: it has its own pass.

### Findings

Evidence labels (S, P, H) are the review log's. Each finding ends with the criterion that decides
it. Counsel is labelled and sits beneath its finding.

**OP1 (MODERATE) — "the commit that closes `NNN/NNN`" is not the delta in the shape this rule
governs.** CONCURRENCY.md lines 1153–1155 tell the orchestrator to name the delta "by path and by
the item the work closes ("the commit that closes `NNN/NNN`")". That phrase reaches the work only
when the commit that flips the item to `[x]` also carries the work. In an orchestrated landing it
often does not:

- H1: of the 94 commits since the delta (itself included) that added a review-owed item, 51 also
  close an item, and 17 of those 51 touch board files only. Their subjects follow one pattern,
  "board NNN/NNN: close; queue its cold pass as 160/NNNN".
- H2: six of those sampled against their predecessors (`e9f041c6`, `cfab879a`, `989be317`,
  `24868e07`, `cbf0d67a`, `034ecd70`). In each, the work is in one to three earlier commits, and
  the board-only commit is the one that closes the item. `24868e07`'s work is two worker merges
  and a changelog commit, so there is no single commit to name.
- H3: on the rule's own grounding day, `git log -S'- [x]'` on item `020/450` returns one commit,
  `f96a5847`, which touches three board files. The work is `2ba261b5` and `1297df4f`. Resolved the
  way `tools/board.py` says an item is resolved ("an item's own `git log` is its provenance —
  which commit flipped its state"), "the commit that closes `020/450`" is a commit with none of
  the delta in it.

So a taker who follows the pointer lands on bookkeeping and must rebuild the delta from the paths.
Paths alone do not bound it: 26 commits have touched this pass's two paths since its own landing.
That is the defect `pointerscan`'s delta-bound leg records for the citing family (a pointer that
named its commits by citation "missed three of the seven commits on its own path list"), and P1
shows the tool is silent on the closing family: "the commit that closes `210/600`" and "the
commits that close `210/600`" both pass, where "the commits citing `210/600`" is flagged.

At HEAD two homes now answer "how does a pointer name its commits", differently. Rule 4
(REVIEW.md lines 234–240) and `pointerscan` say path and a bound, the upper end spelled "up to and
including the commit that lands this pointer". This paragraph says path and item, and mentions no
bound. In a board-only landing commit the two phrases name the same commit, which is a correct
upper bound and a wrong delta. Both of those texts landed more than three weeks after this delta
(`9d52835a` and `865b430d`), so the divergence was theirs to sweep; the weak referent is the
delta's own.

The claim that such a name is one "no rebase or teardown can move" is true. It does not move; it
points at the wrong commit.

*Criterion:* the brief's stated worst failure ("a rule that cannot be followed as written"); V5
(agreement with the sibling docs it must reconcile with); lens 2. *Evidence class:* the referent
is shown wrong on real history (H3). Whether any queued pointer was written in this form is not
yet shown: NOT RUN, owed at reconcile.

> *Counsel:* drop the quoted phrase and point at rule 4's form instead: paths, a lower bound that
> is already on the remote, and "up to and including the commit that lands this pointer". The item
> can stay as the pointer's link to its intent record, which is what an item reference is good
> for. That form survives a rebase, a teardown and a rejected push, and it is the one
> `pointerscan` already treats as lawful.

**OP2 (minor) — "a hash it cites must already be the one on `main`" does not say which `main`, and
the local one can still move.** Rule 4 has the pointer ride the same push as the work. P2: the
orchestrator rebases the worker's branch, fast-forwards local `main`, writes a pointer citing the
new hash (an ancestor of local `main` at that moment), and pushes; a peer has landed first, the
push is rejected, `git pull --rebase` replays the series, and the pointer now on the remote cites
`e595d5f` while the work is `a1cf2f4`. The orchestrator followed the sentence as written and
reproduced the failure the paragraph exists to stop. A rejected push is ordinary where every
session pushes after each commit (§ *Integration hygiene*) and a run has shared the machine with
"about a dozen sessions" (CONCURRENCY.md line 1262). Nothing checks it: `pointerscan` resolves no
hash (P1, form F passes).

*Criterion:* V1; the brief's worst failure ("a pointer that cites a ref that no longer resolves").
*Evidence class:* shown in a constructed case; no live instance looked for in act 1 (barred).

> *Counsel:* say "on the remote's `main`", or say the pointer cites no hash of the work it lands.
> OP1's counsel removes the need: a lower bound is on the remote before the landing starts.

**OP3 (minor) — the block's new line forbids what the next line requires.** dispatch-brief.md
lines 43–44: "Where your item or report names your change, cite it by path and by the item it
closes, never by branch name or commit hash." Line 48, in the same block: "End your final reply
with the line: WORKER DONE: <branch>@<final sha>". CONCURRENCY.md lines 1067–1070 require that
marker to name the branch and final commit, and RECORD.md lines 118–126 have the orchestrator
confirm its workers' commits "by hand from the workers' reports". The report is the hand-back,
read by the orchestrator before teardown; a hash in it goes stale in no record. The surface that
outlives the branch is the item.

*Criterion:* V5. The block is copied whole into every worker prompt, and the section itself
calls the worker's "the least-capable seat" (CONCURRENCY.md line 1210), the reader least able to
settle a contradiction by judgement.

> *Counsel:* keep the ban for the item (and any other record the worker commits); for the report,
> ask for path and item *as well as* the hashes, and exempt the marker by name.

**OP4 (minor) — the worker-side citation rule has no home outside the copy.** dispatch-brief.md
lines 9–12 and `session-open/README.md` lines 40–44 both say the block "holds no rule of its own":
each line points at the CONCURRENCY.md rule that grounds it. The table row for this line points at
the paragraph, and the paragraph states path-and-item for the *orchestrator's pointer* only. No
method file says what a worker's item or report may cite (S5).

*Criterion:* V4; V5's cross-reference test (the pointer reaches a file that does not hold the
rule).

> *Counsel:* one clause in the paragraph ("and a worker's item cites its change the same way")
> gives the line its home; or cut the line back to what the paragraph says.

**OP5 (minor) — "can only name what it can see: its branch and its worktree hashes" is stronger
than the facts.** A worker can also see its paths and its item, the two things the paragraph goes
on to prescribe, and the block's own line asks the worker to cite by exactly those. So the stated
reason does not carry "So the worker writes no pointer": a worker told to name its delta by path
and item would have written a pointer no rebase could move, in the same commit as the work. The
reasons that do carry the move are the paragraph's first sentence (the landing commit is the
orchestrator's) and QR2; the "So" hangs on the weaker one.

*Criterion:* V1; lens 2 (overclaim recorded against the text that makes it).

> *Counsel:* "A worker's pointer named its branch and its worktree hashes" states what happened
> and claims no more.

**OP6 (minor) — rule 4 was not pointed at its orchestrated-run specialisation.** REVIEW.md lines
222–233 still read "The author's handoff … then queue the review pointer … in the same commit that
lands the work" and "the author runs `pointerscan` on the pointer it writes", with no word that
under an orchestrator the worker writes none. A worker that reads rule 4 meets a duty its bounds
remove, and the block says of itself that it "carries bounds only, never a relaxation of standing
doctrine". The two reconcile only through QR2, which is written for the spawn criterion. REVIEW.md
already points at § *Orchestrated queue runs* for two other specialisations (lines 101–103 and
426–428). Who runs `pointerscan` on an orchestrator-written pointer follows from QR2 and is said
nowhere.

*Criterion:* V3 (a changed rule is swept to every mirror site).

**OP7 (minor) — no CHANGELOG entry.** PROPAGATION.md lines 29–30, in the file since 2026-07-10:
"`CHANGELOG.md` carries one human-readable line per doctrine change". The delta changes what a
method file tells every orchestrator and every worker to do; `6e610dd` does not touch
CHANGELOG.md, and no later entry names `180/190` or the rule (S6). For a plugin-only adopter the
CHANGELOG is, by PROPAGATION.md lines 403–406, "the one signal left". The same run's other
doctrine paragraphs (`180/120` to `180/160`, `320/680`, `320/700`) have none either, so the gap is
the run's habit and not this delta's alone.

*Criterion:* V3.

**OP8 (note) — nothing mechanical holds the rule.** P3: both surfaces can be deleted or inverted
with every test and scanner that reads them still green. P1: `pointerscan` passes a pointer that
names a worktree branch and a hash on that branch, the exact failure in the grounding. The block
has two referrers and no test (S3); the block as a whole belongs to pass `160/995`, so this note
is about the new line only. The house's own ladder (PROPAGATION.md § *When a rule keeps breaking*)
is where a further instance would send this.

> *Counsel:* "every hash a queued pointer cites is an ancestor of the pushed head" is one
> `git merge-base --is-ancestor` per hash on the CI plane, where a rebase can no longer move it.
> Whether it is worth building depends on what reconcile finds in the pointers written since.

### Overall

**PASS-WITH-FINDINGS — 0 MAJOR, 1 MODERATE (OP1), 6 minor (OP2–OP7), 1 note (OP8).**

### Re-run ledger

- `git merge-base --is-ancestor 6e610dd HEAD; echo $?` returned `0`.
- `python3 tools/pointerscan.py --selftest` printed `pointerscan selftest: ok (0 failure(s))`,
  exit 0.
- `nice -n 10 python3 -m unittest discover -s tools` printed `Ran 3737 tests in 2245.489s` and
  `OK`, exit 0 (2026-11-29T21:02:53Z to 21:40:20Z).

All three ran from the worktree root with the first `python3` on `PATH` (3.14.6). The suite ran
with this verdict already in the file and the sibling removed, so it passed on the tree as the
pass leaves it. Disclosed: it took two runs. The first, started in the foreground at 20:34:30Z
with load averages of 23.83 44.24 53.40 on 12 cores and two other sessions' copies of the same
suite running, was moved to the background by the harness at its ten-minute cap and stopped at the
background limit about 28 minutes in, unfinished, with no failure printed; a stopped run is no
result. The second ran as a background command with a two-hour limit, one copy at a time, which
departs from the spawn prompt's "foreground" because the harness cannot hold a foreground command
that long.

### Follow-up checklist

- [ ] 🎯 Principal: decide OP1–OP8 (rule 3). OP1 is the one that changes what an orchestrator
      writes; OP2 falls away if OP1's counsel is taken.
- [ ] Reconcile (act 2): read the pointers queued since the delta and count (a) those that name
      their delta as "the commit that closes …", (b) those citing a hash that is not an ancestor
      of HEAD; check "four of five" and what the four corrected pointers cited, against the intent
      record and the two correcting commits.
- [ ] Whoever applies a decision on OP1: sweep `pointerscan`'s closing-family blind spot (P1, forms
      A and B) in the same change, or record why not.
