# Cold review — `ccclose` lists a reopened board item as reopened, not completed (`160/1950`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by an Opus 5.5 subagent worker of headless work-run session ae8b85f3
(atelier-21) for the 2026-11-30 drain. Fable-gated: it runs only in the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1950-rule-4-cold-pass-queued-ccclose-reopened-items.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4 (the queue pointer's words).
`ccclose` is the close gate every session runs to answer "ready to close?", and its
*Identifiers* block is what `RECORD.md` has a session paste into its records as fact; the
pointer queues the pass on that ground. Rule 3 counts a gate as doctrine by function, so treat
every finding as the principal's to decide unless you rule, with grounds, that this delta is
ordinary code.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Size of this pass:** small: one commit, 65 lines added and 11 removed over five files (21 lines
of code in `instruments/ccclose`, 32 of tests, 7 of design note, 7 of manual, a 9-line changelog
entry).

## Spawn provenance

- **Author of the work under review:** headless work-run session `a8aa51a3` (`atelier-50`, Opus
  5.5), started by the review-drain session `3df9970b` on the principal's 2026-11-30 pick, per the
  queue pointer and the claim commit `3c488e74`. It wrote the code, test, design note, manual and
  changelog entry in `3b41d60a` and queued this pass in the same commit. It does not take the
  pass.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless work-run session `ae8b85f3`
  (`atelier-21`), writing briefs only. Neither wrote any part of the delta. **Off-tier for review,
  disclosed: the brief-writer forms no finding and writes no severity**, ran no review, used no
  Fable model, spawned no agent, and stops after writing.
- **Barred from running or orchestrating this pass:** `a8aa51a3` and everything it started or
  instructed (the author); `ae8b85f3` and its workers, this brief's writer among them (whoever
  writes a brief does not run it).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its orchestrator
  `ae8b85f3`: the item number, the delta paths, the author's id, the house rules for writing a
  brief and where the held sibling goes. It carried no framing of the delta. No author session
  contacted the brief-writer. Before briefing, the orchestrator itself read the queue pointer whole
  and the authoring session's session file (the author's account of its run); it passed none of
  that on beyond the facts above.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; the queue pointer `160/1950` whole (it carries the author's questions for the
  pass and its test evidence at authoring, both moved into the held sibling, not repeated here);
  the intent record `210/720` whole, **including its done note** (the author's account and its
  claim of what the test pins); the delta read body-free through `coldsweep`; commit subjects of
  the paths through `git log`; a grep of `instruments/ccclose` and the repo for the board-line
  wording and for `--identifiers` readers; the test file's top-level test names (to pick a subset
  line); `REVIEW.md` rules 3 and 4 and the brief skill; one earlier brief, `titlehook`, and one
  `ccclose` brief, both down to their ends (neither has a verdict yet), for house form. It did
  **not** open any session file, any prior verdict, or the delta commit's message body. Its
  harness also loaded user-level and repo instruction files, which hold private context this
  brief does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

The intent record `210/720` was landed as a hand-up from a child repo in `89553f28`, before the
author claimed it. Its filer's *Owed* line, verbatim, is the done-means:

> judge `completed` by the item's state at the end of the window (or at `HEAD`), and list a
> closed-then-reopened item under its own line ("closed, then reopened") rather than dropping it;
> a test with that sequence.

The failure it names: a worker ticked items `- [x]`, a later commit in the window set them back,
and the block's `completed` line still listed them, so a pasted block recorded open work as done,
"the very false close the orchestrator had just undone". Judge the delta against that, against
what its own changelog, design note, manual and test title claim, and against the house's rule
that the block is pasted as fact. The new line's words "(open at its end)" and the test title's
"never completed" are absolute claims (V1): one sequence of commits for which either is false, or
for which an item that moved in the window lands on neither line or on both, is a finding.

## What the work is

- **`3b41d60a`** — `instruments: ccclose lists a reopened board item as reopened, not completed
  (210/720)` (2026-11-29 19:52 UTC, on `main`).

Delta paths: `instruments/ccclose` (`boardReduce`, `BOARD_KEYS`, `boardChanges`,
`renderIdentifiers`), `instruments/ccclose.test.js` (one new test, `210/720: …`, and two widened
assertions), `instruments/ccclose.design.md` (the *Board* paragraph), `instruments/man/ccclose.1`
(the board groups), and the `210/720` entry at the top of `CHANGELOG.md`.

The commit also adds the queue pointer and edits the intent record and the generated board index;
those are barred until act 2. It adds no session file.

First confirm the tree holds the delta, then read the commit body-free:

```
git merge-base --is-ancestor 3b41d60a HEAD; echo $?
python3 tools/coldsweep.py --root . --commit 3b41d60a --path instruments/ccclose \
  --path instruments/ccclose.test.js --path instruments/ccclose.design.md \
  --path instruments/man/ccclose.1 --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff,
and reading is atomic (rule 1).

Then see what has landed on those paths since, and read anything new the same way, only as far as
it bears on this delta: `git log --oneline 3b41d60a..HEAD -- instruments/ccclose
instruments/ccclose.test.js instruments/ccclose.design.md instruments/man/ccclose.1` (empty when
this brief was written, at `63bfebb1`). Review the code as it stands at your HEAD, attributing
each finding to the commit that introduced it.

**Machine-local surface.** None beyond the tree: the board reading is pure over `git log -p` and
the session transcript. Your own session's live run (below) is the only machine-local read.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- `completed` "now lists only items still `- [x]` at the window's end"; an item ticked and set
  back by a later commit in the window prints on a new line, *completed, then reopened in the
  window (open at its end)*, and is "never completed" (the test's title).
- "A confirmed completion that an unconfirmed commit reopened is reopened, the same end-of-window
  reading the claims get" (the code comment in `boardChanges`).
- The same reading holds in each commit tier: the credited commits, the unconfirmed ones, and a
  left-out squash merge (`reopened` is added to `BOARD_KEYS`, so to `board.unconfirmed` and
  `board.viaSquash`).
- `--json` gains `board.reopened`, and `reopened` inside `board.unconfirmed` and
  `board.viaSquash`; the changelog's *Adopter action* is "None".
- Design note: an item is *completed* "listed only if it is still `- [x]` at the end, and
  otherwise listed as *completed, then reopened*"; "The five lines follow the credited commits
  only".
- Manual: *completed, then reopened* is "an item ticked `- [x]` that a later commit in the window
  set back, so it is open at the end".

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** the other *Identifiers* fields; how a commit is credited, left unconfirmed or left
out as a squash (the IE1–IE14 machinery), except as it decides which tier sees a tick or a reopen;
`ccclose`'s numbered close checks; `board.py` itself, except as its item grammar decides what a
first line can become.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Is "the item's state at the window's end", read from the commits' own diffs of the item store,
   the same thing as the item's state on `main` or at `HEAD`, which is what the hand-up says the
   pasted block contradicted? Is one end-of-window reading right for every tier, when each tier
   is reduced over a different set of commits?
2. **Correctness & quality.** Re-drive each claim above with a probe: build synthetic repos and
   transcripts in your scratchpad with the test file's own helpers (`world`, `repo`, `item`,
   `commit`, `transcript`, `committed`, `parseId`, `idRun`), from a scratch copy of the test file,
   never by editing the real one. Vary the order and tier of ticks, reopens, re-closes, claims and
   file removals, and check every board line and `--json` key against the item files' real state
   at the end. Record each overclaim against the text that makes it, including any claim the tests
   do not pin.
3. **Completeness / harvest.** Every surface that names the board lines or the board `--json`
   keys (V3): the manual, the design note, the changelog, and `RECORD.md` and `CONCURRENCY.md`
   where they describe the *Identifiers* block, the session-open prompt's close section, and any
   tool, skill or test that reads `ccclose --json` board objects. One home for what each board
   line means (V4); no contradiction between them (V5). Find tests that would stay green on a
   broken delta by mutating a scratch copy of `instruments/ccclose`.
4. **Security & privacy**, mandatory. At design altitude: the block is pasted into the records of
   a public repo, so what the new line prints (board ids only, or anything taken from an item's
   text or a commit subject) and whether a private child's board ids or subjects can reach a
   public record through it. At code altitude: the likely vectors for a tool that parses
   `git log -p` output and transcript JSONL (a crafted item path or first line that breaks the
   reduce, a regex that backtracks on long input, output injection into Markdown), checked against
   an open catalogue (OWASP ASVS V5, or equivalent), not memory. `/security-review` reads the
   session's pending diff, not this landed commit: aim it only by reproducing the diff in a scratch
   clone from a clean tree, or discharge it in one line with grounds and do the code-altitude read
   by hand. Never run it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2026-11-29 UTC at `63bfebb1`, from
the worktree root, under `nice`, single-process; results below. Check `uptime` first: other
passes run on this machine and the suite is slow under load. Read exit codes explicitly.

```
nice -n 10 node --test --test-concurrency=1 instruments/ccclose.test.js
```

Observed: `tests 166`, `pass 166`, `fail 0`, exit 0, in 713 s (node v24.18.0), started 2026-11-29
21:01 UTC at a load average near 34 on 12 cores, finished 21:13.

```
nice -n 10 node --test --test-concurrency=1 \
  --test-name-pattern='board|squash|unconfirmed|IE7|720' instruments/ccclose.test.js
```

Observed: `tests 15`, `pass 15`, `fail 0`, exit 0, in 59 s, run alone at 21:13 UTC at a load
average near 25. This is the brief-writer's own board subset, a quick line for
a loaded machine; it is not the author's subset, and it never stands in for the full file.

```
mandoc -T lint -W style instruments/man/ccclose.1; echo $?
```

Observed: no output, `0`.

**The live proof.** Run `instruments/ccclose --identifiers --json` once on your own review session,
read-only, from your worktree, and record the board object's keys and counts (ids only, no item
text). Then reproduce the hand-up's sequence end to end in a scratch repo (items filed, ticked by
one commit, set back by a later one, the session crediting some commits and not others) and paste
the block's board lines into your verdict beside each item file's first line at the end. The
brief-writer did not run these.

## House rules for this run

- **Live systems:** read-only reads only. Every probe runs in a scratch repo under your
  scratchpad; never commit to, reset or check out anything in a real checkout. A check that needs a
  live write is marked NOT RUN, with why. No push beyond the orchestrator's own landing of the
  records, no write to GitHub.
- **Never print a secret** or any personal data. Your own transcript is read only through
  `ccclose` or a script that prints counts and types; quote none of its content.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside your
  worktree and scratchpad. Child repos are read-only and reported by count only, never by name or
  path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by bare
  name from `PATH`: use `instruments/<x>` or `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write to a pointer or a commit subject before
  act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether it
  is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a finding is fixed before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever your
spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway, disclose what.
Do not run `ccopen` at start-up: it prints session-file names.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every prior <!-- pathscan:allow: rule 2's barred list names both, though this tree no longer carries either -->
verdict in `docs/reviews/` (earlier passes on `ccclose` included), every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (the queue pointer carries the author's
questions and test evidence), the delta commit's message body, and beyond its first line:

- `docs/roadmap/210-instruments-open-features/720-ccclose-lists-a-reopened-item-as-completed.md`
  (the intent record; its filer's *Owed* line is quoted above, and its done note is the author's
  account and claim of what the test pins)

The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a title.

**This brief's held sibling is not in the tree.** Whoever orchestrates the pass holds it outside
the repo and every worktree and releases it to you only after your act 1 is committed; by count it
holds 11 questions and 4 facts. Never look for it in git history, other checkouts, scratchpads or
temporary directories. Run by hand with no orchestrator, you open it yourself, as a deliberate
second act, after act 1 is committed, and disclose when.

The delta's own comments, tests, design note, manual and changelog entry carry the author's account
of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/720-ccclose-lists-a-reopened-item-as-completed.md \
  --also-exclude docs/ROADMAP.md \
  "boardReduce|boardChanges|BOARD_KEYS|reopened|claimedMoved|viaSquash"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first; work the lenses, your own assumptions and the re-run list.
Append your verdict below a `---` divider in THIS file: provenance repeated (how you were spawned,
your tier and the model you find yourself running as, any orchestrator with its spawn prompt, what
you read, the UTC day, the HEAD you pinned), per-lens answers, V1–V7 each answered or discharged
with grounds, each load-bearing assumption damaged or confirmed with its probe, a per-commit ledger
(read body-free yes/no, findings by id), findings with stable IDs (prefix `RO`: `RO1`, `RO2`, …),
severities (MAJOR / MODERATE / minor / note) and the *reproduced* / *risk* label, an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts and the MAJOR count first, a re-run ledger, a
live-behaviour ledger (each NOT RUN with its grounds), the method record `REVIEW.md`
§ *The lifecycle* requires, and a follow-up checklist. Then STOP: act 1 is committed, unrevised,
**before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen the delta commit's body. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
author's account, any finding formed at reconcile marked as such with an `RO` id after your last,
and the overall line restated, MAJOR count first. Never revise act-1 text. Then the sibling is
folded in below the reconcile.

Record every finding and apply nothing until the principal rules (rule 3, as above). Counsel per
finding is welcome, labelled as counsel and kept beneath it. Under the overall verdict, say plainly
in two lines: whether a pasted *Identifiers* block can still record an item that is open at the
window's end as completed; and whether it can record an item that is closed at the end as reopened
and open, or leave an item that moved in the window off every board line.
