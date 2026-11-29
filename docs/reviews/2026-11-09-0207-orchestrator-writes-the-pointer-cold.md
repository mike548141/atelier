# Cold pass — the orchestrator writes the review pointer at the landing, and the worker writes none

**Pass type:** doctrine cold pass, per `docs/method/REVIEW.md` rule 4 (a guard or a rule is doctrine
by function, rule 3).
**Tier:** Fable 5.1, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Status:** BOTH ACTS WRITTEN, 2026-11-29 UTC: PASS-WITH-FINDINGS (0 MAJOR, 1 MODERATE, 7 minor,
1 note; OP9 formed at reconcile), by a Fable 5.2 reviewer under off-tier orchestrator session
07693811, approved by the principal for this drain. The findings await the principal's <!-- leakscan:allow:nz-phone: a session id, not a phone number -->
decisions (rule 3). The sibling is folded below the verdict (orchestrator, 2026-11-29 UTC).
Brief written 2026-11-09 UTC by session `d4a0fcf3`, a headless Opus 5.5 brief-writer.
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
by count: 5 questions, 1 facts; folded below the verdict at the pass's end and the file removed), every other item under `docs/roadmap/160-doctrine-review-owed/`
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

### Reconcile

*Act 2, same reviewer, 2026-11-29 UTC. Nothing above this heading was revised; the Status line at
the top of the file was updated, as the orchestrator directed.*

**Overall, restated: PASS-WITH-FINDINGS — 0 MAJOR, 1 MODERATE, 7 minor, 1 note.** Act 1's eight
findings stand at their severities. One finding was formed at reconcile (OP9, minor). OP1 is now
shown on live pointers, not only on history.

#### Provenance of act 2

- Act 1 was committed by the orchestrator before anything below was opened: `git log --oneline`
  showed `d306b3e0` on top of `48f0a467`, and `git diff d306b3e0 --stat` showed only the removed
  sibling, so the committed act 1 is byte-equal to what I wrote. That hash is the one in my review
  worktree. If the landing rebases it, this line will cite a hash that is not on `main`, which is
  the class this pass is about (OP2); the release message below names it, so I quote it as given.
- Between the two acts the orchestrator sent one process message, quoted below: the act-1 commit
  was blocked by the leak scanner's phone-number rule reading its own session id. I appended the
  allow marker to the two lines it named in my text and changed no word. It reported adding the
  same marker to two lines inside the quoted spawn prompt; those markers are its edit, and the
  prompt's words are unchanged.
- Opened for act 2, in this order: the held sibling at `<HELD_COPY>` (43 lines: the brief-writer's
  re-run results, a "none found" on prior records, five questions, one fact); the intent record
  `180/190`; the queue pointer `160/986`; the delta's commit body; the two correcting commits the
  grounding rests on, with bodies; the author's session record and the grounding run's (the lines
  that name `180/190`); the other queued pointers, read by script and then in context where the
  script flagged one; six briefs' "What the work is" sections, for the commit each pinned. Two
  prior verdicts name this item in passing and say nothing of this rule. No prior verdict on this
  subject exists.
- No contact with the author, the brief-writer or its coordinator in either act.
- **Path substitution, done:** the release message is verbatim except that the held file's
  absolute path is replaced by `<HELD_COPY>` and the lines are re-wrapped. The marker message
  carried no path.

The marker message (verbatim, re-wrapped). Its second line quotes the marker inside backticks,
which is part of the message; the comment after it, at the very end of that line, is the working
allow marker for the session id on the line and is mine, not the message's:

```text
Act-1 commit blocked by leakscan nz-phone on your own text in the brief, lines 8 and 220 (the
session id 07693811). Please fix your own text: append ` <!-- leakscan:allow:nz-phone: a session id, not a phone number -->` <!-- leakscan:allow:nz-phone: a session id, not a phone number -->
to the end of each of those two lines (no other change; keep the column width rule in mind only
for prose, the marker may overrun). I have already marked the two lines inside the quoted spawn
prompt (292, 297) with that same marker; I did not change the quote's words. Reply "FIXED" when
done. Do not open the sibling yet; the release comes after the commit.
```

The release message (verbatim, path replaced):

```text
Release for act 2: act 1 is committed unrevised as d306b3e0 in your worktree. Act 2 may now read
this one held file, the brief's deferred sibling: "<HELD_COPY>" (read only; do not move, edit or
delete it), together with the records the brief bars until phase 2 (its Deferred reading list and
the delta's commit bodies). Append `### Reconcile` beneath your verdict in the brief per the
brief's Phase 2, restate the overall line, update the Status line, and keep your review log
current. Do not fold the sibling in or delete anything: the orchestrator does the fold. Do not
commit. This release message goes into your verdict's provenance verbatim, with each absolute
path replaced by a named placeholder (`<HELD_COPY>` for the held file), and say that was done.
Watch the leak scanner on any new 8-digit session id: append the same nz-phone allow-marker to
such a line. End with "ACT 2 SAVED".
```

#### The checks act 1 left owed

- **How pointers written since the rule name their delta (C1, C2).** 100 pointers queued since
  the delta are still in the tree. 58 use the closing form; 10 use rule 4's "lands this pointer"
  bound. In the 49 where the phrase is followed by item ids I could parse, it makes 64 item
  references: 44 resolve to a commit that carries work on the pointer's own paths, 18 resolve to a
  board-only commit, and 2 name an item that has never been closed. The 18 sit in 12 pointers.
  Read in context, eleven use the phrase as the delta (`160/1100`, `1110`, `1170`, `1200`,
  `1290`, `1320`, `1540`, `1640`, `1650`, `1710`, `1740`) and one (`1860`) uses it as an upper
  bound, which a board-only commit serves correctly. The never-closed case is "the commit that
  closes `430/010` slice 2" (`160/1630`, and its folded copy in `160/1490`).
- **Whether takers coped (C3).** Six of the eleven have a brief of their own, and each brief pins
  the work commit, not the board commit. In every one the work commit cites its item in its
  subject, which is how it can be found. No pass was shown to review a wrong or short delta. Three
  have no brief yet (`1540`, `1640`, `1710`); `1650` is folded into `1540`, and `1740` was taken
  up by another pass's brief and not traced further.
- **Stale hashes (C4).** No pointer queued since the rule names its delta by a hash that is not
  on `main`. Two pointer files cite a commit object that is not an ancestor of HEAD: `160/1070`,
  in a pass-ran stamp ("act 1 `aa68389e`"; on `main` that commit is `04a48608`), and `160/1790`,
  which names a pre-landing hash beside its landed form and says so.
- **The grounding (C5).** "Four of five" holds against the intent record and the two correcting
  commits: three pointers named a worker branch, one named a branch and a worktree hash.
  "Corrected by hand the same hour" does not fully hold: OP9.

#### Per finding

- **OP1 — stands, MODERATE; now shown live.** Eleven queued pointers name as their delta a commit
  that holds none of it, and one names a close that never happened. No harm is shown yet, because
  each brief-writer so far pinned the work by hash. The author's account explains where the form
  came from and why it looked sound: the intent record offered it as a worker-side shape, and
  the author's own run landed by amending "each landing commit … to carry its pointer" (its
  session record), so in that run the closing commit *was* the work commit. The queue pointer for
  this pass is the proof: "the commit that closes `180/190`" is `6e610dd`, the delta. The
  paragraph never states that mechanic. Runs since have mostly closed the item in a board commit
  after the work, and the phrase went with them. The sibling's question 5 asks the neighbouring
  question (several items closed by one commit; a reopened item): 22 of the 64 references resolve
  to a commit that closes more than one item, which does no harm read from item to commit, and 6
  of 316 closed items have been closed more than once, one of them (`360/020`) named by a queued
  pointer. Both are smaller than the board-only case.
  > *Counsel, added at reconcile:* a second way to settle it is to state the author's mechanic:
  > the landing commit carries the work, the close and the pointer. That keeps the phrase true
  > but binds every orchestrator to amending or squashing. Rule 4's bound needs no such promise.
  > The three unbriefed pointers (`1540`, `1640`, `1710`) and the never-closed reference are
  > worth correcting whichever way the rule goes.
- **OP2 — stands, minor.** The sibling's question 1 comes at the same sentence from the other
  side: the landing commit cannot name its own hash, so does path-and-item carry the whole load?
  Yes, and OP1 is what that load rests on. Reconcile adds two live instances of the class. The
  grounding's own repair wrote one (`29021b9`, OP9). A review-pass stamp wrote the other
  (`aa68389e`). Neither is a delta citation in a pointer queued under the rule, and C4 found none
  of those stale, so the clause has held where it was aimed. The severity stays. The intent
  record's reason for giving the orchestrator the pointer, "at the merge, where the final hashes
  exist", is the assumption P2 damages: a hash is final only once the push is accepted.
- **OP3, OP4 — stand, minor.** The intent record names two "shapes" (the worker cites by path and
  item; or the orchestrator writes every pointer) and records the fix as "both shapes, as one
  rule". The block's citation line is the first shape, kept beside the second without a home in
  CONCURRENCY.md and without an exemption for the marker. The grounding run's record says the
  same of its own later dispatches ("cite by path and closing item").
- **OP5 — stands, minor; the author's own record agrees.** The intent record's first shape has a
  worker naming its delta by path and item, so "can only name … its branch and its worktree
  hashes" contradicts the reasoning the rule was built from. The commit body repeats the phrase.
- **OP6 — stands, minor.** The sibling's question 2 is this finding: who runs `pointerscan` when
  the orchestrator writes the pointer, and does rule 4 still read true. Found independently in act
  1; nothing in the barred records answers it.
- **OP7 — stands, minor.** Nothing in the author's account mentions the CHANGELOG.
- **OP8 — stands, note.** The count the counsel waited on is in: no stale delta hash in 100
  pointers. On that evidence a reachability check is not earned by this rule's own record; the two
  stale hashes that do exist were written outside a pointer's delta line.
- **OP9 (minor) — formed at reconcile. "Corrected by hand the same hour" is stronger than the
  record.** CONCURRENCY.md lines 1156–1158 say four of five worker pointers "were corrected by
  hand the same hour"; the intent record says "Fixed by hand in two commits the same hour"; the
  commit body says "mended by hand". Of the two commits, `c3736c75` rewrote pointer `160/990` to
  cite "commits `7bc0f87` and `29021b9` … all on `main`". `29021b9` is a commit object that is
  not an ancestor of HEAD: it has the subject and author time of the landed `2ba261b` and a
  committer time one minute earlier, so one more rebase came between. The other ten hashes the two
  corrections wrote are on `main`. The pointer still carries `29021b9`, with a note dated
  2026-11-09 beneath it; the sibling's one held fact is this instance. So three of the four were
  corrected, and the fourth was given a second dead ref by the hand that was fixing the first.
  *Criterion:* V1 and V2 (a recorded proof, re-run, that does not fully reproduce). It is also the
  best evidence for OP2: the orchestrator, writing after the merge, cited a hash that was not
  final.
  > *Counsel:* "three were corrected the same hour; the fourth was given another pre-rebase hash,
  > which went unnoticed for six days" is the true sentence, and a stronger grounding for the rule
  > than the one it has.

#### The sibling's other questions

- **Question 3** (does the rule reach a worker that lands its own work, a single-session build, a
  child with no orchestrator; is "the worker" scoped). The paragraph opens "in this shape" inside
  § *Orchestrated queue runs* and its line lives in a worker's dispatch prompt, so it reaches a
  dispatched worker and no one else. A single session, and a child with no orchestrator, stay
  under rule 4 as written. A worker that lands its own work is ruled out elsewhere (QR3, and the
  block's "Do not push, merge or open pull requests"). Not raised; OP6 is the nearest finding,
  since rule 4 does not say where its orchestrated case lives.
- **Question 4** (mirror sites: the queue-run skill, the plugin's commands, child templates).
  Swept in act 1 (S2, S4): none names the worker as the one who queues a pointer. The skill the
  sibling names has since moved to `skills/work/`; it and the run prompt do not mention the
  pointer at all.
- **The sibling's re-run results** agree with mine: the selftest line is identical, and the suite
  was green then (2,643 tests at `b1f9499`) and is green now (3,737 at HEAD).

#### Follow-up checklist, as it stands after reconcile

- [ ] 🎯 Principal: decide OP1–OP9 (rule 3). OP1 is shown happening on live pointers; by
      `REVIEW.md` § *When a finding is fixed before use* that is the evidence that makes a finding
      an issue, and the class is his to name. OP2 falls away if OP1's first counsel is taken.
- [ ] Whoever applies a decision on OP1: correct the eleven pointers C2 lists and the never-closed
      reference, the three unbriefed ones first, and sweep `pointerscan`'s closing-family blind
      spot (P1) in the same change or record why not.
- [ ] Orchestrator of this pass: the fold and the commit are yours; `d306b3e0` above is a worktree
      hash.

## Deferred sibling, folded below the verdict (orchestrator, 2026-11-29)

*Released to the reviewer only after its act-1 findings were committed unrevised (worktree commit
`d306b3e0`, rebased at landing; its hash on `main` is on the board item's PASS RAN line); folded
here verbatim (headings demoted two levels, 0 line(s) over 100 columns wrapped, one demoted heading
left over 100 columns because a heading cannot wrap, no word changed) and the sibling file removed,
per the brief. The orchestrator, headless Opus 5.5 session `07693811` started by drain session <!-- leakscan:allow:nz-phone: a session id, not a phone number -->
`3df9970b`, held the partition, formed no finding and wrote no severity; drain session `3df9970b`
wrote no brief and no delta for this pass.*

### Sibling to the orchestrator-writes-the-pointer cold pass — held under rule 1's split

Sibling of `docs/reviews/2026-11-09-0207-orchestrator-writes-the-pointer-cold.md`, held under
`docs/method/REVIEW.md` rule 1's split. **Open only after the phase-1 findings in the brief are
committed.** Written 2026-11-09 UTC by the brief-writer, session `d4a0fcf3` (Opus 5.5), named in the
brief's provenance; it forms no finding and assigns no severity. Fold this file in below the
reconcile and delete it at phase 2.

#### Re-run results held back from the brief

Run once by the brief-writer, 2026-11-09 UTC, from the worktree root at `b1f9499`, machine load
averages 10 to 22 throughout:

- `python3 tools/pointerscan.py --selftest`: exit 0 (pointerscan selftest: ok (0 failure(s))).
- Full suite, `nice -n 10 python3 -m unittest discover -s tools`, Python 3.14.6: 2,643 tests, OK,
  exit 0, 1,167 s. An earlier run on the system Python 3.9.6: 2,307 tests, 4 import errors
  (`test_floor`, `test_floorfleet`, `test_personal_data`, `test_precommit`: a module-level `str |
  None` annotation) and 1 timeout under load (`test_spellscan.BoundedMemory`, which passed alone on
  3.14).

#### Prior records on nearby surfaces (named by filename, not opened unless the brief says so, not exhaustive)

None found in the sweep.

#### Seeded questions (the brief-writer's suspicions, a floor not a fence)

1. "A hash it cites must already be the one on `main`": the landing commit cannot name its own hash.
   Is the rule followable for the pointer's most natural citation, and does the path-and-item form
   then carry the whole load?
2. `REVIEW.md` rule 4 makes "the author" queue the pointer and says the author runs `pointerscan` on
   it, "the one reader who can act on the warning for free". When the orchestrator writes it, who
   runs pointerscan, and does rule 4's text still read true (V3, V5)?
3. Does the rule reach a worker that lands its own work, a single-session build, and a child that
   has no orchestrator? Is "the worker" scoped?
4. Mirror sites (V3): `skills/queue-run/`, the plugin's commands, and any child template that tells
   a worker to queue its own `⏳`.
5. "By the item it closes" fails if a commit closes several items, or if an item is reopened. Does
   the form name one commit?

#### Facts held back from the brief

- Live instance of the class, same repo: board item `160/990` cites `29021b9`, a pre-rebase hash
  that is not on `main`; the landed commit is `2ba261b`. That pointer predates this rule by hours.

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

*Form fixes only: headings demoted two levels; 1 line(s) over 100 columns wrapped at word
boundaries, no word changed; one nz-phone allow-marker appended to a line that names the
orchestrator's session id, which the leak scanner reads as a phone number. No placeholder was
needed.*

### Review log — atelier 160/986, cold pass on "the orchestrator writes the review pointer"

Reviewer: a fresh session running as Fable 5.2 (`claude-fable-5-2`), spawned by per-pass
orchestrator session 07693811. Review worktree: `<WORKTREE>`. Paths below are relative to it. <!-- leakscan:allow:nz-phone: a session id, not a phone number -->
All times UTC from `date -u`.

#### 0. Start-up (2026-11-29T20:20Z)

- `uptime` -> load averages 18.57 24.02 62.19 (falling). Heavy lines run under `nice -n 10`, one at
  a time.
- `git status --short` -> one entry: ` D docs/reviews/2026-11-09-0207-…-cold.deferred.md` (the
  sibling, removed by the orchestrator for the partition). Not looked for anywhere.
- HEAD = `48f0a467`.
- Read: the spawn prompt; the brief whole (196 lines); `docs/method/REVIEW.md` whole (1067 lines);
  the queue pointer's first 5 lines (title only).
- Session-log step skipped (REVIEW.md rule 2). Board index not read.
- Harness-loaded context, disclosed: the harness put the repo `CLAUDE.md`, a user-level instruction
  file and a git-status snapshot with five recent commit subjects into context before the brief.
  The five subjects are board claims and unrelated tool/review commits; none reads as the author's
  account of this delta.
- Tier check: the brief names "Fable 5.1"; the spawn prompt names tier `fable`; REVIEW.md rule 4
  names "currently Fable" and says the bar survives model generations. I run as Fable 5.2: on the
  named tier. Recorded as a note on the brief's stale version number, not a stop.

#### 1. Floor reproduced

- `git merge-base --is-ancestor 6e610dd HEAD; echo $?` -> `0`. `git rev-parse 6e610dd` ->
  `6e610dd0b509090d8878fd1bd611afa172448a1b`.
- `python3 tools/coldsweep.py --root <WORKTREE> --commit 6e610dd --path docs/method/CONCURRENCY.md
  --path docs/method/session-open/dispatch-brief.md` -> exit 0; 2 files, +20 −2; tool reports
  "message body not printed", 4 board-store files left out, 0 rule-2 barred files touched.
  Delta: one 13-line paragraph added to CONCURRENCY.md § Orchestrated queue runs (after the
  dispatch-skeleton paragraph, before "Tier at open"); in dispatch-brief.md one 3-line bullet in
  the fixed block, one grounding-table row, and the closing sentence narrowed from "the board and
  review bookkeeping" to "the board bookkeeping".

#### 2. Load-bearing assumptions, named before further reading (lens 1)

Written after reading the diff only, before reading the surrounding doctrine at HEAD.

- A1. In an orchestrated queue run there is one identifiable "landing" per item and it is the
  orchestrator's act (a merge/rebase onto `main`), so "the commit that lands the work" (rule 4) has
  a referent the orchestrator controls.
- A2. The orchestrator can write the pointer "in the landing itself", i.e. in the same commit that
  lands the work, as rule 4's landing = queuing demands, whatever landing mechanic the run uses
  (fast-forward, rebase, merge commit, squash).
- A3. The orchestrator, which did not write the work, knows enough to write the pointer: whether a
  pass is owed (the bar's three questions are the *author's* to answer in the intent record), the
  delta paths and the intent record.
- A4. "The commit that closes NNN/NNN" resolves to exactly one commit for a reviewer, and stays
  resolvable (one commit closes an item; the item id is stable; work that closes no item, or lands
  as several commits, still has a nameable bound).
- A5. The pointer shape the new rule prescribes agrees with rule 4's own pointer grammar ("up to and
  including the commit that lands this pointer"; no symbolic refs) and with what `pointerscan`
  accepts.
- A6. "A hash it cites must already be the one on `main`" is achievable and checkable at the time
  the pointer is written (the landing commit cannot cite itself).
- A7. The worker brief line ("Write no review pointer") reaches every worker, including workers of
  kinds that are not builders (brief-writers, reviewers), and does not collide with other duties a
  worker has under rule 4 (the author's handoff: answer the bar's questions, run `pointerscan`).
- A8. Every other surface that tells a worker or an author to queue a pointer (rule 4 itself, the
  work/review skills, the session-open prompt, child templates) was swept to agree (V3/V5).
- A9. The grounding claim ("four of five worker pointers in one run … corrected by hand the same
  hour") is true to the record (checkable only in act 2 where it rests on barred records; partly
  checkable now from git history of the pointer files, body-free).

#### 3. What has landed on the delta paths since (2026-11-29T20:25Z)

- `git log --oneline 6e610dd..HEAD -- docs/method/CONCURRENCY.md
  docs/method/session-open/dispatch-brief.md` -> 26 commits (subjects read; none reads as an
  account of this delta).
- `git log --format='%h %ad %s' 6e610dd..HEAD -L1146,1164:docs/method/CONCURRENCY.md -s` -> one
  commit touched the paragraph: `ec294f16` (2026-11-27, `460/020`). Read body-free with
  `coldsweep --commit ec294f16 --path docs/method/session-open/dispatch-brief.md`: it appends the
  bar sentences ("Before it writes one, the orchestrator asks `REVIEW.md`'s bar …" in
  CONCURRENCY.md; "In your report, answer the review bar's three questions …" in the block; the
  table row gains "; answer the bar"). The delta's own sentences are byte-unchanged at HEAD. That
  extension has its own queued pass by title (`160/1880`); read here only as far as it bears.
- Read at HEAD: CONCURRENCY.md lines 252–374 (§ Integration hygiene) and 930–1418 (§ Orchestrated
  queue runs, whole); dispatch-brief.md whole (66 lines); session-open/README.md lines 30–50;
  session-open-prompt.md lines 120–135; `docs/roadmap/README.md` lines 40–95 (the board preamble);
  RECORD.md lines 108–136; PROPAGATION.md lines 20–36 and 396–412; `tools/pointerscan.py` lines
  1–140, 510–640, 1480–1503, 1620–1660; `tools/board.py` lines 1–80; `tools/test_templates.py`
  lines 615–700; `skills/worktree/land.md`; CHANGELOG.md lines 1–30 and 1795–1822.

#### 4. Sweeps

- S1. The brief's sweep line, verbatim, with both `--also-exclude` paths -> exit 0, 7 hits over 829
  files, 1077 excluded. Hits: `docs/ROADMAP.md:220` (this pass's own index line, title only);
  CONCURRENCY.md:1146, 1152; dispatch-brief.md:42, 44, 61; and
  `docs/method/census/2026-11-16-1142-record-review-concurrency.md:235`. Disclosed: that census line
  is a later record's one-row description of this rule (row CON68: "directive-only … `pointerscan`
  resolves no hash"). It is not a verdict in `docs/reviews/`; it is someone else's judgement of the
  rule's enforcement class, met before my findings were written. It agrees with what probe P1 below
  shows independently.
- S2. `python3 tools/coldsweep.py --root <WORKTREE> --also-exclude docs/roadmap -i 'review
  pointer|queues? the .{0,6}⏳|queue (a|the|its) (review )?pointer|pointer (it|the author)
  writes|landing = queuing|landing is queuing'` -> 47 hits over 312 files. Surfaces that state who
  queues a pointer or what it names: REVIEW.md:223–233 (rule 4, "the author … queue the review
  pointer … in the same commit that lands the work"), REVIEW.md:556–558, CONCURRENCY.md:1146 and
  1248 ("the run queues the `⏳`"), `instruments/ccclose.design.md:691` ("The orchestrating
  session queues the `⏳`"), `skills/review/plan.md:62`, `docs/roadmap/README.md:78–95`,
  `tools/README.md:1866–1890`, `tools/pointerscan.py` docstring. No surface says a worker queues
  one. (First attempt of S2 failed on a shell quoting error and printed only usage; nothing read.)
- S3. `grep -rn "dispatch-brief"` over tools, skills, instruments, docs/method, docs/build, README,
  .claude-plugin -> two referrers only: CONCURRENCY.md:1140 and session-open/README.md:40. No test,
  skill or prompt names the file.
- S4. `grep -rn "⏳"` over docs/build, skills, RECORD.md, ECONOMICS.md, GLOSSARY.md,
  docs/roadmap/README.md -> no surface contradicts "the orchestrator writes it"; RECORD.md:130 has
  the session list "the `⏳` review items it queued".
- S5. `grep -n -i "branch name\|commit hash\|by path and\|worktree hash\|pre-rebase"` over
  docs/method/*.md and session-open/*.md -> the worker-side wording "cite it by path and by the item
  it closes, never by branch name or commit hash" exists only in dispatch-brief.md:43–44. The
  CONCURRENCY.md paragraph states the path-and-item form for the *pointer*, not for a worker's item
  or report.
- S6. CHANGELOG: `grep -n "180/190"` -> 0 hits; `grep -n -i "orchestrator writes\|review pointer at
  the landing\|writes no pointer\|no review pointer"` -> 0 hits; `git show --stat 6e610dd --
  CHANGELOG.md` -> empty. PROPAGATION.md:29–30 ("`CHANGELOG.md` carries one human-readable line per
  doctrine change", in the file since `c3676eea`, 2026-07-10) and :404–405 ("a commit that changes
  what a skill, command or method file tells a session to do carries its entry in the same commit",
  added by `ddbe669c`, 2026-11-09, six days after the delta). Sibling doctrine paragraphs of the
  same day (`180/120`, `180/130`, `180/140`, `180/150`, `180/160`, `320/680`, `320/700`) -> 0
  CHANGELOG hits between them: the gap is the run's habit, not this delta's alone.

#### 5. Probes

- P1. pointerscan on synthetic pointers (in-process, `pointerscan.parse_items` +
  `grammar_findings`, one `⏳` item each, synthetic ids):
  A "paths …: the commit that closes `210/600`" -> pointer, grammar `[]`;
  B "the commits that close `210/600`" -> `[]`;
  C "the commits citing `210/600`, on `main`, after `a1cc5f2d`" -> flagged (citation alone, PK21);
  D "the work that closes `210/600`" -> `[]`;
  E "`a1cc5f2d` up to and including the commit that lands this pointer" -> `[]`;
  F "branch `atelier-qr-4c65-widget`, commit `deadbee1` on that branch" -> `[]`.
  Reading: the tool is silent on the rule's prescribed form (A) and equally silent on the failure
  the rule exists to stop (F). It flags the citing family (C) but not the closing family (A, B).
- P2. Scratch repo (`<scratchpad>/p2`, bare origin + orchestrator clone + worker worktree + peer
  clone), script `<scratchpad>/p2.sh`, exit 0:
  1. worker hash in its worktree `328195c`;
  2. after a rebase landing the work is `e595d5f`; `328195c` is not an ancestor of `main`, and is
     still a commit object in the local store;
  3. pointer written in the landing cites `e595d5f`, an ancestor of local `main` at write time;
  4. a peer lands first; the orchestrator's push is rejected;
  5. after `git pull --rebase origin main` and the push, the pointer on `main` still says `e595d5f`,
     which is no longer an ancestor of `main`; the work on `main` is `a1cf2f4`;
  6. branch `qr-work` does not resolve after teardown;
  7. in a fresh clone neither `328195c` nor `e595d5f` resolves.
  Reading: the delta's two mechanical claims re-drive true (a rebase landing rewrites the hash;
  teardown deletes the branch). "No longer resolve" is exact for a fresh clone and for the branch;
  on the landing machine a pre-rebase hash still resolves as an unreachable object, so the test
  that matters is ancestry, not resolution. And a hash that "is already the one on `main`" in the
  local sense can still be moved by the rebase a rejected push forces.
  Slip, disclosed: the first run of this probe was written for a shell that splits a variable into
  words; in this shell every git call failed with "command not found" and five one-line files
  (`f.txt`, `other.txt`, `peer.txt`, `pointer.md`, `work.txt`) were written into the worktree root
  instead of the scratch repo. Seen in `git status --short` at once (five `??` lines), removed with
  `rm`, and `git status --short` re-read: only the sibling's ` D` line remains; HEAD unchanged at
  `48f0a467`; no git state was touched (no git call ran). The probe was re-run from a script file
  with `set -eu` and a `cd` into the scratch directory first.
- P3. Mutation (lens 3). Scratch copy `<scratchpad>/mut` made with `git archive HEAD -- .
  ':!docs/reviews' ':!docs/sessions' ':!docs/SESSIONS.md' ':!docs/ROADMAP-DONE.md'
  ':!docs/roadmap'` (so no barred record and no sibling is materialised), `git init` + one commit.
  Baseline, each under `nice -n 10`: `unittest discover -s tools -p` for `test_templates.py` (58
  tests OK), `test_stampscan.py` (exit 0), `test_pathscan.py` (exit 0),
  `test_work_run_single_source.py` (13 OK), `test_subject_skills.py` (45 OK); `stampscan` exit 0;
  `pathscan` exit 1 (the scratch copy lacks the excluded trees); `wrapscan` 0; `spellscan` 0.
  Mutation: the "Write no review pointer …" bullet and its table row deleted from
  dispatch-brief.md, and the whole CONCURRENCY.md paragraph replaced by "**The worker writes the
  review pointer.** It cites its branch and its worktree hashes." (diff stat: 1 insertion, 26
  deletions). Result: every test module still exits 0 with the same counts; stampscan 0, pathscan 1
  with byte-identical output, wrapscan 0, spellscan 0; the only output differences are the
  lines-read coverage counts (19859 -> 19834). Nothing reds on the inverted rule.
  `grep -rln` for the delta's phrases in `tools/test_*.py` and `instruments/*.test.js` -> none.

#### 6. Live behaviour read from git history (no barred content printed)

- H1. `git log --first-parent --diff-filter=A --format='%h %ad' 6e610dd^..HEAD --
  docs/roadmap/160-doctrine-review-owed/` -> 94 commits since the delta (inclusive) added a file
  to the review-owed folder. For each, file names only (`git show --format= --name-only`) and the
  count of added `- [x]` lines outside that folder (`git show --format= -U0 … | grep -c '^+-
  \[x\]'`,
  count only): 34 carry non-board files and close an item; 15 carry non-board files and close
  none; 17 are board-only and close an item; 28 are board-only and close none.
- H2. The 17 board-only closing commits, by subject and file names: the pattern is "board NNN/NNN:
  close; queue its cold pass as 160/NNNN". Six sampled against the commits before them
  (`git log --first-parent -4`): `e9f041c6`, `cfab879a`, `989be317`, `24868e07`, `cbf0d67a`,
  `034ecd70`. In each the work sits in one to three earlier commits (rebased: committer time later
  than author time, or true merges "merge 210/630 worker …") and the board-only commit is the one
  that flips the item to `[x]`.
- H3. `020/450`, the delta's own grounding day: `git log -S'- [x]' -- <item file>` -> one commit,
  `f96a5847` ("board: close 020/450 (parts 1 and 2 landed); widen the queued G3 cold-pass
  pointer"), which touches three board files and nothing else. The work is `2ba261b5` (part 1,
  which also added pointer `160/990`) and `1297df4f` (part 2). So "the commit that closes
  `020/450`" is a commit that holds none of the delta.
- H4. Pushed together or apart? `git reflog show origin/main --format='%h %gs'` (1710 entries, the
  local record of pushes and fetches): for seven work/pointer-commit pairs from H2, the work commit
  was never a pushed tip of `origin/main` (0 of 7) and the board-only pointer commit was the pushed
  tip in 5 of 7 (the other two went up under a later tip). So the practice pushes the work and its
  pointer commit in one push: rule 4's "last commit of the series, never a follow-up push" holds
  in the sample. Checked and not raised.
- H5. The grounding's "corrected by hand the same hour", from file adds and commit times only
  (local time of the commits): pointers `160/990` added 20:49, `160/997` 20:56, `160/999` 21:23,
  `160/998` 21:33; commits `c3736c75` ("pointers 160/990 and 160/999 cite the commits on main")
  and `580a6dc8` ("pointers 160/997 and 160/998 cite the commits on main") both 21:38. Four
  pointers, corrected within 49 minutes of the oldest: consistent with the parenthetical. "Of five"
  and "a deleted branch or a pre-rebase hash" rest on the barred intent record and on the barred
  pointer diffs: NOT RUN in act 1, owed at reconcile.
- NOT RUN in act 1, owed at reconcile: reading the queued pointers written since the delta to
  count how many use the "commit that closes" form, and how many cite a hash that is not an
  ancestor of HEAD. Those files are barred beyond their titles until act 2.

#### 7. Candidate findings, each with its evidence and deciding criterion

- OP1 (MODERATE). "the commit that closes `NNN/NNN`" (CONCURRENCY.md:1153–1155) is not the delta
  in an orchestrated landing. Evidence: H1 (17 board-only closing commits of 94), H2 (six
  sampled), H3 (`020/450`: `f96a5847` closes, `2ba261b5` + `1297df4f` carry the work); P1 forms A/B
  silent, C flagged; REVIEW.md:234–240 and the `pointerscan` docstring (lines 39–59) name a
  different grammar (path and bound; "up to and including the commit that lands this pointer");
  `git log -S'lands this pointer' -- docs/method/REVIEW.md` -> `865b430d`; `git log -S'DELTA
  BOUND' -- tools/pointerscan.py` -> `9d52835a`; both after the delta. Criterion: the brief's
  worst failure ("a rule that cannot be followed as written"), V5, lens 2. Severity reasoning: a
  taker lands on bookkeeping and rebuilds the delta from unbounded paths (26 commits on this
  pass's two paths since); a missed commit is silent. Not MAJOR: a brief-writer pins hashes in the
  brief and would see a board-only commit holds no work. Whether a real pointer uses the form:
  NOT RUN (barred), owed at reconcile.
- OP2 (minor). "must already be the one on `main`" (CONCURRENCY.md:1155–1156) does not say which
  `main`. Evidence: P2 steps 3–5; P1 form F. Criterion: V1 and the brief's other worst failure.
  Severity reasoning: the clause is optional (the rule steers to path and item), the stale hash is
  caught by an ancestry check at brief-writing; could rise if reconcile finds live instances.
- OP3 (minor). dispatch-brief.md:43–44 ("never by branch name or commit hash" in "your item or
  report") against :48 (`WORKER DONE: <branch>@<final sha>`), CONCURRENCY.md:1067–1070 and
  RECORD.md:118–126. Criterion: V5.
- OP4 (minor). The worker-side citation rule exists only in the block (S5), while
  dispatch-brief.md:9–12 and session-open/README.md:40–44 say the block holds no rule of its own.
  Criterion: V4; V5 cross-reference (rule reached).
- OP5 (minor). "can only name what it can see: its branch and its worktree hashes"
  (CONCURRENCY.md:1149–1150): a worker also sees its paths and item, which the same paragraph
  prescribes and the block's line asks of the worker. Criterion: V1.
- OP6 (minor). REVIEW.md:222–233 not pointed at the specialisation; REVIEW.md:101–103 and 426–428
  show the house habit of pointing. Criterion: V3.
- OP7 (minor). No CHANGELOG entry (S6). Criterion: V3; PROPAGATION.md:29–30.
- OP8 (note). Nothing mechanical holds the rule (P3, P1 form F, S3). Criterion: lens 3.

#### 8. Checked and not raised

- "The landing is the orchestrator's merge, not the worker's last commit": true of the act; with a
  rebase landing no merge commit exists and the pointer rides a later board commit, which rule 4's
  series clause allows and H4 shows is pushed with the work.
- The closing sentence's narrowing to "the board bookkeeping": with the line in the fixed block no
  per-dispatch review bookkeeping is left.
- Board item ids as a stable name: `tools/board.py` lines 755–777 assert unique numbers and
  renumber only on a collision; `git log --diff-filter=R -M90% 6e610dd..HEAD -- docs/roadmap/`
  (outside the review-owed and archive folders) -> 0 renames since the delta.
- Other surfaces that say who queues a pointer (S2, S4): none tells a worker to.
- Whether the block reaches workers at all (the run prompt and skill do not name
  dispatch-brief.md, S3): the block as a whole is the brief's non-goal (`160/995`); not raised.
- The brief's Tier line ("Fable 5.1") against the model running (Fable 5.2): rule 4 names the tier,
  not a version; recorded in provenance, not a finding on the work.
- Lens 4: design-altitude threats enumerated in the verdict (what the pointer publishes, what it
  trusts, credentials and personal data); code altitude discharged (no code); `/security-review`
  not run (pending diff is the brief and the removed sibling; markdown is outside its reach).

#### 9. Housekeeping notes

- `git diff --stat` (no pathspec) was run once to confirm what the tree holds; it printed the
  sibling's line count (43 deletions) and no content. Content diffs were always scoped to the
  brief's path.
- Verdict appended to the brief below a `---` divider; Status line updated; two tables turned into
  lists to keep the file's 100-column width (one line stays at 105: an unbreakable path inside the
  quoted spawn prompt, as the brief's own line 11 is).

#### 10. The brief's re-run lines

- R1. `python3 tools/pointerscan.py --selftest` from the worktree root (2026-11-29T20:26Z) ->
  `pointerscan selftest: ok (0 failure(s))`, exit 0. `python3` is 3.14.6, the first on `PATH`.
- R2, first run. `nice -n 10 python3 -m unittest discover -s tools` from the worktree root, started
  2026-11-29T20:34:30Z in the foreground with a 600 s limit, output to a scratch file with an exit
  line. `uptime` just before: 23.83 44.24 53.40 on 12 cores; `ps` showed two other sessions'
  copies of the same suite running. The harness moved it to the background at 600 s and stopped it
  at its background limit about 28 minutes in, before it finished: roughly two thirds of the
  suite's dots printed (3705 `def test_` lines in `tools/test_*.py`), no `FAIL`, `ERROR` or
  `Traceback` line among them, and no exit line. NOT a result: a stopped run proves nothing.
- R2, second run. Same line, restarted 2026-11-29T21:03Z as a background command with a two-hour
  limit, because the harness caps a foreground command at ten minutes and the suite needs longer
  on this load. One copy of mine at a time: the first was confirmed gone (`ps`) before the second
  started. Result recorded below when it exits.

#### 11. Late act-1 checks

- H6. Is "the worker writes no pointer" kept, where history can show it? `git log --diff-filter=A
  --format=%h 6e610dd^..HEAD -- docs/roadmap/160-doctrine-review-owed/` with and without
  `--first-parent` -> 94 and 94: every commit that added a review-owed item since the delta is on
  the first-parent line of `main`. `git log --merges --first-parent 6e610dd..HEAD` -> 13 merges,
  of which four are worker branches landed as true merges (`0a6a6911`, `02ad154e`, `8c7adf87`,
  `9e04ffc8`, all `210/630`); the rest are hand-up pull requests and one file-history merge. So no
  commit on the worker side of any merge added a pointer. For a rebase landing git cannot tell a
  worker's replayed commit from the orchestrator's own, so this shows compliance only for those
  four. Checked, consistent with the rule being kept, not raised.
- The intent record's first line (allowed by the brief) was read: its title only.
- Verdict wording tightened before act 1 was declared: "usually" -> "often" in OP1 (17 of the 51
  closing commits are board-only, a third); a QR4 citation removed from lens 4 (QR4 is about item
  text, not a worker's report); "narrower" -> "no wider" in lens 4.
- R2, second run, result: `Ran 3737 tests in 2245.489s`, `OK`, exit line `exit=0`; started
  2026-11-29T21:02:53Z, ended 21:40:20Z. The tree at the time held the act-1 verdict in the brief
  and the sibling's ` D` line, nothing else (`git status --short`).

#### 12. Act 1 closed (2026-11-29T21:41Z)

- Verdict in the brief: PASS-WITH-FINDINGS, 0 MAJOR, 1 MODERATE (OP1), 6 minor (OP2–OP7), 1 note
  (OP8). Status line updated. Nothing else in the repo written.
- Scratch: my own files deleted by name (the mutation copy, the scratch repositories, the probe
  script, the history listings, the test outputs and both suite outputs). `ls -A` of the
  scratchpad then shows seven entries that are not mine (`*.log` files and one `.sh`): the harness
  gave me the orchestrator's scratchpad, as CONCURRENCY.md § *Orchestrated queue runs* says it
  does. They were not opened, read or touched. Disclosed: my first clean-up command was a wildcard
  delete of the whole scratchpad, written before I had listed it; the harness refused it and
  nothing ran, so nothing of anyone else's was removed. Listing first is the check I skipped.
- Not opened at any point in act 1: the sibling, the intent record beyond its first line, any
  review-owed item beyond its file name, any commit message body, any prior verdict, the session
  log, the board index (one index line for this pass's own item came back in sweep S1).
- Pre-commit forewarning, read-only: `python3 tools/reviewscan.py <the brief>` -> clean ("1 review
  brief(s) keep deferred material out of the brief"). `python3 tools/secretscan.py <the brief>` ->
  0 findings. `python3 tools/leakscan.py <the brief>` -> 4 findings, all the `nz-phone` rule
  reading the orchestrator's all-digit session id, at the brief's lines 8, 220, 292 and 297 (the
  last two inside the quoted spawn prompt). False positives; the marker is the orchestrator's to
  add at commit, as the spawn prompt says.
- A grep of the brief and this log for the home-directory prefix, the temp-directory prefix and
  the log store's directory name -> no hit: no home path in either. (Re-run at the close of act 2
  with the held store's directory name added: no hit.)

#### 13. After act 1 was declared, before the commit (2026-11-29 UTC)

- Message from the orchestrator (process only): the act-1 commit was blocked by `leakscan`'s
  `nz-phone` rule on the session id at the brief's lines 8 and 220; append the allow marker
  `<!-- leakscan:allow:nz-phone: a session id, not a phone number -->` to each, no other change.
  It said it had already marked lines 292 and 297 inside the quoted spawn prompt without changing
  the quote's words, and that the sibling stays closed until the release.
- Done: the marker appended to lines 8 and 220 only. `python3 tools/leakscan.py <the brief>` ->
  no finding; "suppressed: 4 by allow-marker", breakdown `nz-phone×4`. No verdict wording changed.
  Lines 292 and 297 carry the orchestrator's marker, so the quoted prompt now differs from what I
  received by that trailing comment on two lines; its words are unchanged.
- The sibling was not opened.

#### 14. Act 2 — reconcile (2026-11-29T21:45Z onward)

- Release message received from the orchestrator (quoted in the verdict with `<HELD_COPY>`).
  Before opening anything: `git log --oneline -3` -> `d306b3e0 reviews: act 1 of the 160/986 cold
  pass …` on top of `48f0a467`; `git diff d306b3e0 --stat` -> only the sibling's 43 deleted lines,
  so the brief in the tree is byte-equal to the committed act 1.
- Opened, in this order: the held sibling at `<HELD_COPY>` (43 lines: the brief-writer's re-run
  results, "no prior records found", five questions, one fact); the intent record `180/190`
  whole; the queue pointer `160/986` whole; `git log -1 --format=%B 6e610dd` (the delta's body);
  the two correcting commits `c3736c75` and `580a6dc8` with bodies and their pointer hunks; the
  author's session record `docs/sessions/2026-11-03-1129-queue-run-deea.md` lines 18–46 and the
  grounding run's record `docs/sessions/2026-11-03-0630-queue-run-4c65.md` lines 76–84; grep hits
  only in two prior verdicts that name this item (`2026-11-09-0207-dispatch-brief-shared-surfaces-
  cold.md` lines 126, 276, 782–783: this paragraph is that pass's non-goal;
  `2026-11-09-0126-ccclose-board-order-cold.md`: the item number as a sort example). No prior
  verdict on this subject exists.

##### Checks owed from act 1

- C1. The pointers queued since the rule. Script over every file under
  `docs/roadmap/160-doctrine-review-owed/` added on `main`'s first-parent line in `6e610dd^..HEAD`
  and still in the tree: 100 files. 58 contain "commit(s) that close(s)" or "commit(s) closing";
  10 contain the self-referential bound ("lands this pointer"); 55 cite at least one backticked
  hex token.
- C2. Does the closing form reach the delta? For the 49 of those files where the phrase is
  followed by parseable item ids (64 item references): the item's closing commit was found by
  walking `git log --reverse -- <item file>` and reading the first line at each revision (the
  last flip to `- [x]`); its file list was split into board and non-board, and the non-board files
  matched against the pointer's own delta paths (`pointerscan.delta_paths`, `_paths_overlap`).
  Result: 44 references resolve to a commit that carries work on the pointer's paths; 18 resolve
  to a board-only commit; 2 name an item that has never been closed; 0 resolve to work off the
  pointer's paths; 22 resolve to a commit that closes more than one item.
  The 18 board-only references sit in 12 files: `160/1100` (`320/070` -> `8ef6d59c`), `1110`
  (`020/240` -> `034ecd70`), `1170` (`160/960`, `010/160` -> `2149b88f`), `1200` (`210/130` ->
  `49c534ec`), `1290` (`360/020` -> `26a528fa`), `1320` (`320/340` -> `03acf390`), `1540` and
  `1650` (`115/440`, `320/040`, `115/410` -> `e1534c27`), `1640` (`010/190`, `115/460` ->
  `cbf0d67a`), `1710` (`210/460` -> `f003c8a3`), `1740` (`210/560` -> `e9f041c6`), `1860`
  (`115/560` -> `af5b8e0c`). Read in context: eleven use the phrase as the delta; `1860` uses it
  as an upper bound ("up to and including the commit that closes `115/560`"), which a board-only
  commit serves correctly. The two never-closed references are `430/010` "slice 2" in `160/1630`
  and in its folded copy inside `160/1490`.
- C3. Did the takers cope? Six of the affected pointers have a brief of their own, and each
  brief's "What the work is" pins the work commit, not the board commit: `b12c4b15` for `1100`,
  `4458a157` for `1110`, `2744f6aa` and `4e3b3984` for `1170`, `c23fb6f1` for `1200`, `6890e9db`
  for `1290`, `6a4eeee2` for `1320`. Each of those work commits cites its item in its subject
  (`git log --grep`), which is how a taker can find it. `1740` was taken up by another pass's
  brief and not traced further. `1540`, `1640` and `1710` have no brief yet; `1650` is folded
  into `1540`. No pass was shown to review a wrong or short delta.
- C4. Stale hashes. Among the 100 files, backticked hex tokens that are commit objects and not
  ancestors of HEAD: two. `160/1070` cites `aa68389e` in its "PASS RAN … act 1 `aa68389e`" line;
  the act-1 commit on `main` is `04a48608` (same subject). `160/1790` cites `e917a98b` beside
  its landed form ("`3620c908`, landed from `e917a98b` unchanged"), a disclosed pre-landing hash.
  37 further tokens resolve to nothing; read in context, each is a session id. So no pointer
  queued since the rule names its *delta* by a hash that is not on `main`.
- C5. The grounding. The intent record: five workers wrote pointers; "Three named the delta as
  'the commits on the `qr-4c65-…` branch', and one named a part-2 commit by its worktree hash";
  "Fixed by hand in two commits the same hour". The two commits' hunks agree on the before-state:
  `160/999`, `997`, `998` named a branch; `160/990` named branch `qr-4c65-g3part2` and hash
  `f9f8c8f`. "Four of five" holds. The after-state does not fully hold: `c3736c75` rewrote
  `160/990` to "commits `7bc0f87` and `29021b9` … all on `main`". Ancestry of every hash the two
  corrections wrote (`git merge-base --is-ancestor <h> HEAD`): `7bc0f87`, `1297df4`, `ef9e975`,
  `ba4e95b`, `3b1cb23`, `24ac5b8`, `92dd817`, `b5e6ead`, `625f29a`, `7673da1` on `main`;
  `29021b9` a commit object, NOT an ancestor of HEAD (same subject and author time as the landed
  `2ba261b`, committer times 21:07 and 21:08 local: one more rebase). `160/990` still carries
  `29021b9` at line 14, with a note at lines 26–27 dated 2026-11-09 saying so. The sibling's one
  held fact is this instance.
- C6. The queue pointer `160/986` itself uses the rule's form ("the commit that closes `180/190`,
  on `main`, 2026-11-03"). `git log -S'- [x]' -- <180/190 file>` -> `6e610dd`: here the closing
  commit is the delta. The author's session record says how its own run landed: worker lanes
  "cherry-picked onto `main` in a landing worktree, each landing commit amended to carry its
  pointer". Under that mechanic the closing commit and the work commit are one.
- C7. The sibling's question 5, measured: of 316 closed items outside the review-owed and archive
  folders, 6 have more than one commit that changes the count of `- [x]` in the item file
  (`330/010`, `320/420`, `200/100`, `010/180`, `020/380`, `360/020`); `360/020` is one that a
  queued pointer (`160/1290`) names by its close.
- The sibling's re-run results against mine: selftest identical; suite 2,643 tests OK in 1,167 s
  at `b1f9499` on 2026-11-09 against 3,737 tests OK in 2,245 s at HEAD today. Both green.

##### Findings at reconcile

- OP1 stands, MODERATE. Evidence class moves from "referent shown wrong on history" to live:
  eleven queued pointers name a board-only commit as their delta, and one names the close of an
  item never closed (C2). No harm shown: the briefed ones were pinned correctly (C3). The author's
  mechanic (amend the landing commit, C6) is what made the form sound, and the paragraph does not
  state it.
- OP2 stands, minor. Two live instances of the class (an orchestrator-written record citing a
  hash a later rebase moved): `29021b9` (C5) and `aa68389e` (C4). Neither is a delta citation in
  a pointer queued after the rule; C4 shows none of those is stale. Not raised in severity.
- OP3 to OP8 stand unchanged. OP5 and OP3/OP4 are explained by the intent record's two "shapes"
  landed "as one rule".
- OP9 (minor), FORMED AT RECONCILE: the grounding's "were corrected by hand the same hour" is
  stronger than the record. One of the four corrections wrote a hash that was itself not on
  `main` (C5). Criterion: V1, V2.

##### Act 2 closed (2026-11-29T21:52Z)

- `### Reconcile` appended beneath the verdict: act-2 provenance with the marker message and the
  release message quoted (`<HELD_COPY>` substituted), the owed checks C1–C5, a note per finding,
  the sibling's questions 3 and 4, OP9 marked as formed at reconcile, the overall line restated,
  the follow-up checklist as it now stands. Status line updated to both acts.
- `git diff d306b3e0 -- <the brief>`: 177 insertions, 3 deletions; the only removed lines are the
  three old Status lines. No act-1 text was revised.
- Overall: PASS-WITH-FINDINGS, 0 MAJOR, 1 MODERATE (OP1), 7 minor (OP2–OP7, OP9), 1 note (OP8).
- Scanners on the brief, read-only: `leakscan` no finding (5 suppressed by allow-marker, all
  `nz-phone` on the orchestrator's session id: lines 9, 220, 292, 297 and the quoted marker
  message; a first attempt put the fifth marker on the wrong line of that quote and was moved);
  `secretscan` 0; `reviewscan` clean.
- The held sibling was read once at `<HELD_COPY>` and not moved, edited or deleted. Nothing was
  folded, nothing committed. Act 2 wrote no scratch file. The seven files in the shared
  scratchpad that are not mine remain untouched and unread.
- One correction made during act 2, before the section was declared: the count of affected
  pointers without a brief is three (`1540`, `1640`, `1710`), not four; `1650` is folded into
  `1540`.
