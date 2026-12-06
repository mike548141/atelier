# Cold review — the memory-store measurement and its recommendation (`470/010`, `160/1990`)

**Board:** `docs/roadmap/160-doctrine-review-owed/1990-rule-4-cold-pass-queued-memory-store-measurement.md`
**Status:** QUEUED, 2026-12-06 — briefed, not started; waiting on the principal's approval of
the review tier. No pass has run.

Briefed 2026-12-06 UTC by a headless Opus 5.5 brief-writer (transcript `1c3fed28`), started by a
fleet health sweep (orchestrator session `5ceec9c9`), writing this brief only. Fable-gated: it
runs only in a drain the principal approves.

**Pass type:** analysis cold pass, per `docs/method/REVIEW.md` rule 4 (the queue pointer's
words). The subject is a measurement record and a recommendation the principal will rule on for
every repo, including a bulk cleanup of a record store. It changes no rule itself; the rule it
recommends is doctrine by function, so findings are the principal's to decide (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Where it can run:** only on the principal's laptop. The evidence and the stores it measures
are machine-local and outside every repo; a sandboxed or cloud lane cannot see them.
**Size of this pass:** medium: one 313-line record, six short scripts (about 21 KB), frozen
tables (about 350 KB) and a corpus of several thousand local transcripts to re-measure against.
It is never thinned to fit a budget.
**Finding prefix:** `MS` (`MS1`, `MS2`, …).

## Spawn provenance

- **Authors of the work under review:** queue run `73f853c9` (`atelier-19`, Opus 5.5
  orchestrating an Opus 5.5 worker, principal-opened, 2026-11-30 UTC) and the worker it
  dispatched for the memory study, per the queue pointer and the commit's trailer. The author
  queued the pass and does not take it.
- **Who wrote this brief:** headless brief-writer `1c3fed28` (Opus 5.5), started by the fleet
  health sweep's orchestrator `5ceec9c9`. Neither wrote any part of the subject. **Off-tier for
  review, disclosed: the brief-writer forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `73f853c9`, its workers and everything
  else it started or instructed (the authors); `1c3fed28` (this brief's writer) and `5ceec9c9`,
  which started it.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its
  orchestrator: the item number, a quotation of the item's first line, the house rules for
  writing a brief and where the held sibling goes. It carried no framing of the subject. No
  author session contacted the brief-writer.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): the
  queue pointer `160/1990` whole (its bar answers and *Questions for the pass*, moved into the
  held sibling, not repeated here); the intent record `470/010` whole, including the author's
  step-5 summary and the record of the principal's answer at the close; the section README; the
  landing commit's message body (printed by `git show --stat` before the brief-writer switched to
  `coldsweep`); a handful of lines of the authoring run's session file, met by `grep`; the paths
  (only) of files the authoring run wrote, read from its transcript to find the evidence folder;
  the evidence folder's listing, the scripts' input and output lines (by `grep`), and the column
  names and class counts of the frozen tables; the record itself whole; `REVIEW.md` § *Whether
  work earns a review at all* and rule 4; the brief action; one earlier brief, for house form. It
  did **not** open any prior verdict, the evidence's `analysis.html`, or any memory's text. Its
  harness also loaded user-level and repo instruction files, which hold private context this
  brief does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

The principal's words that bear on this pass, verbatim from the section README and the intent
record:

- Commissioning, 2026-11-30: *"I dont like how we are using memory files in recent months, I
  find them ineffective and potentially dangerous as they drift, go stale, or mis-interpret my
  expectations etc... Put work on the board to analyse the use case, look at past transcripts,
  impact analysis (risks, issues, benefits etC) and how is best to address the need."* · *"We
  endlessly create memories and then you do the same thing again in the same and future
  sessions"*
- His framing, the same day: *"agreed. There is probably still a use case for memories as
  Anthropic created it for but I think we are misusing it"*
- 💬 His answer at the authoring run's close (an answer, not a ruling): *"Wait for the review"*.
  His decision on the recommendation waits on this verdict, so a reader will act on it.

Judge the record against those words and against what it claims of itself: that its counts
follow from its stated method, that its recommendation follows from its evidence, that a
cleanup it proposes loses nothing that has no other home, and that it holds classes and totals
only. A measurement must not state a share, a rate or a cause more strongly than its method
supports (V1 applies to the numbers as much as to prose).

## What the work is

One commit on `main`, read body-free:

| Commit | Subject | Path in scope |
|---|---|---|
| `f480ddd7` | `research: measure the auto memory store's use against its design (470/010)` | `docs/method/census/2026-11-30-1136-memory-store-use-and-drift.md` |

First confirm the tree holds it, then read it body-free:

```
git merge-base --is-ancestor f480ddd7 HEAD || echo MISSING
python3 tools/coldsweep.py --root . --commit f480ddd7
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff,
and reading is atomic (rule 1). The record has had no later commit when briefed (at `423a82fc`);
recheck with `git log --oneline f480ddd7..HEAD -- docs/method/census/2026-11-30-1136-memory-store-use-and-drift.md`.

**The evidence, outside the repo.** The record's per-memory half lives in the principal's
synced working folder, not in any repo. Find it with:

```
ls -d ~/Library/CloudStorage/*/*/Claude/memory-store-analysis
```

(one match when briefed). It holds `analysis.html` (the per-memory tables with a narrative),
`audit.csv`, `stores.csv`, `step2_sample.csv`, `hand_labels.json`, `recurrence_edits.json`,
`cross_store_pairs.json`, and `scripts/` with `inventory.py`, `audit.py`, `scan_writes.py`,
`scan_loads.py`, `scan_user.py` and `make_html.py`. It is part of the subject: read it. It
carries the principal's private memory text, his words and repo names: **quote none of it in the
verdict.** Cite a memory only by its row number in `audit.csv` or `step2_sample.csv`.

The record also rests on things it does not hold: Anthropic's memory documentation (it quotes
`https://code.claude.com/docs/en/memory` and `https://code.claude.com/docs/en/errors`, fetched
2026-11-30), the live memory stores under `~/.claude/projects/*/memory/`, the session
transcripts beside them, and the atelier doctrine it cites (`RECORD.md`, `AUTONOMY.md`,
`GUARDS.md`). All are read-only to you.

## The claims the record makes

Extracted from the record, not evaluated here. They are the author's claims to test, not
settled scope. Name your own load-bearing assumptions first (lens 1).

**What the feature is for.** The quoted documentation says what it says; auto memory is context,
not enforcement; topic files load on demand; the index loads to 200 lines or 25 KB; scope is per
repository and machine-local; it is not loaded into subagents, yet 1,160 of 1,275 subagent
transcripts since 2026-11-01 carry the index on this machine.

**Transcript study.** 4,647 of 6,295 transcripts mention a memory path; 998 sessions' index loads
read, 2026-09-05 to 2026-11-30; a 42-memory sample (six per store, fixed seed, seven stores);
the sample table (40 indexed and loaded in 3,993 of 3,996 later loads; 7 bodies opened by
another session; 12 duplicates; 3 stale; 1 over-read; 2 repeats); 1,722 tool writes and 404 to
indexes, 237 shell writes; 78 of 954 bodies read by another session (8%, up to about 30% with
shell reads); 22 recurrence-worded edits of which 10 record a repeat after the memory existed.

**Audit of 954 memories in 15 stores.** The duplicate test (a verbatim quote in a source, or 30%
or more of seven-word runs); its calibration on a 41-memory hand sample (13 of 13 right, 13 of
16 found); the stale and contradiction tests discarded on that sample; the class table (298
duplicates, about 37% allowing for misses; 169 stale flagged; 11 self-declared contradictions;
19 paraphrases; 457 unique); 220 of 789 index lines restate a position of the principal's; the
kind table (20 of 41 in the designed use); 129 memories hold the only copy of a quote of his;
the index sizes; the repeated-topic table; "roughly ±15 points" on the hand-sample shares.

**Options and recommendation.** Options A to F with benefits, risks and costs; F recommended in
four parts (a charter in the user-level onramp, a warn-first hook on every memory write
including shell writes, one scripted triage shown to the principal by class before anything
moves, a 30-day re-run); why F beats the others; and a doctrine defect in `RECORD.md`
§ *Record and close* flagged for the board.

**What it does not say.** Its six stated limits.

## Scope

The widest the work admits: the question asked, the method, the assumptions, the numbers, the
options and the recommendation, and the real behaviour of the store on this machine. The lenses
organise it; they do not bound it. Anything not named a non-goal is in scope, and a non-goal
that fences off the risk is a finding.

**Non-goals:** building or testing the proposed hook, charter or triage (none exists yet; judge
the design as recommended); `470/020` (the `RECORD.md` defect's own item) beyond whether the
record's claim about it holds; any edit to a memory or an index.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Among the places to look: that "context, not enforcement" is the right line between what the
   store should hold and what it should not; that a repeat recorded inside a memory measures the
   memory's failure rather than something else; that the index line, not the body, is what a
   later session acts on; that a duplicate of a source is safe to remove; that the options listed
   are the real option set, and the recommendation is derived from the evidence rather than from
   house doctrine the study started from.
2. **Correctness & quality.** Re-derive the numbers. Re-run the scripts (below) and rebuild what
   no saved script produces from the stated method, saying how you did it. Test each class's
   method on cases of your own choosing, read by hand. Check every sample's size against the
   share it carries and the margin the record states. Check every quotation of the documentation
   against the live page, and every quotation of atelier doctrine against the file. Record each
   overclaim against the sentence that makes it.
3. **Completeness / harvest.** What the study should have measured and did not; sources the
   duplicate test does not read and what that does to the cleanup; what the triage would remove
   that has no other home; other house text that describes the memory store (V3, V4, V5 across
   `RECORD.md`, `AUTONOMY.md`, `GUARDS.md`, the onramps, skills); prior art in the house
   (the census folder's other records) that the study should have matched or reused.
4. **Security & privacy**, mandatory. This repo is public and the record is published. At design
   altitude: whether the record, its tables' summaries or its examples let a reader recover any
   memory, any repo other than atelier, any of the principal's words or any personal fact;
   whether the recommendation moves private material (his quotes) somewhere more public than it
   is now; what the proposed write-time hook would read and print. Check against the closed list
   in `docs/PERSONAL-DATA.md` and the house's privacy rules, and against an open catalogue for
   the hook's design (OWASP ASVS V8 data protection), not memory. At code altitude: the saved
   scripts read untrusted transcript text and shell out; read them for injection or path
   handling. `/security-review` reads the session's pending diff, not a landed commit, and skips
   markdown: discharge it in one line with grounds and do this lens by hand. Never run it with
   this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran the two lines below once, 2026-12-06 02:19–02:21 UTC
at `423a82fc`, under `nice -n 10`, with Python 3.14.6, writing only into its own scratch folder.
Check `uptime` first: other sessions run on this machine. Point `O` at a folder in your own
scratchpad; the scripts write only there.

```
E=$(ls -d ~/Library/CloudStorage/*/*/Claude/memory-store-analysis)
O=<your scratchpad>/memory-rerun; mkdir -p "$O"
nice -n 10 python3 -I "$E/scripts/inventory.py" "$O"
nice -n 10 python3 -I "$E/scripts/audit.py" "$O"
```

Observed (load average about 7 to 11 on 12 cores): `inventory.py` exit 0 in under a second,
writing `inventory.json` (968 memories) and `stores.json` (48 project folders). `audit.py` ran
84 s and printed three counters:

- `{'unique and still true': 357, 'duplicates a source': 304, 'contradicts / self-corrected': 171, 'stale': 119, 'paraphrases the principal': 17}`
- `{'feedback': 620, 'project': 218, 'reference': 112, 'user': 17, '': 1}`
- `{'POINTS': 431, 'RECUR': 390, 'DUP': 304, 'CONTRA?': 269, 'QUOTES_PRINCIPAL': 266, 'STALE?': 228, 'PARA': 31}`

The stores have grown since the record was made: 968 memories in 15 non-empty stores on
2026-12-06, against the record's 954 in 15. Weigh drift before calling a difference a finding,
and where you can, test the frozen tables against the stores as they stand.

`scan_writes.py`, `scan_loads.py` and `scan_user.py` each take a list file of transcripts as
their first argument; no list file is saved in the folder, and the brief-writer did not run
them. Build the list from the record's stated method, say how, and run them. `make_html.py`
builds `analysis.html`; you need not run it.

**Live reads.** Fetch the two documentation pages, read-only. Read the stores and transcripts
read-only, through scripts that print counts and row numbers, never text. The brief-writer ran
none of these.

## House rules for this run

- **Live systems:** read-only. No edit, move or deletion of any memory, index, transcript or
  file in the evidence folder; no hook installed; no settings change; no triage, even a dry run
  that writes anywhere but your scratchpad. A check that needs a write is marked NOT RUN, with
  why. No push beyond the orchestrator's own landing of the records, no write to GitHub.
- **Never print a secret** or any personal data. Memory text, transcript text, the principal's
  words from the evidence, other repos' names and paths stay out of the verdict and your log;
  cite by row number and count. Delete your scratch outputs when the pass ends: they copy
  private text.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside
  your worktree and scratchpad.
- One heavy process at a time, foreground, with a long timeout.
- This pass is pending while you run it: anything you write to a pointer or a commit subject
  before act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This
  repo is PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Review deep, not fast: a finding needs a probe or a re-derived number behind it, and says
  whether it is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a finding is fixed
  before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever
your spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway,
disclose what. Do not run `ccopen` at start-up: it prints session-file names.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every
prior verdict in `docs/reviews/`, every item under `docs/roadmap/160-doctrine-review-owed/`
beyond its title (the queue pointer carries the author's bar answers and questions), the landing
commit's message body, and beyond their first line:

- `docs/roadmap/470-claude-memory-files-ineffective-mike-commissioned/010-analyse-the-memory-store-and-decide-what-meets-the-need.md`
- `docs/roadmap/470-claude-memory-files-ineffective-mike-commissioned/020-record-md-says-no-session-reads-the-memory-store.md`

(the intent record and the item the study filed, each carrying the author's account; the
principal's words that bear on this pass are quoted above). The section's `README.md` holds only
his commissioning words and scope, and is not barred. The board index, `docs/ROADMAP.md`, lists
items by title; read no further in it than a title. Do not read the authoring run's transcripts.

**This brief's held sibling is not in the tree.** Its file name is
`2026-12-06-0221-memory-store-measurement-cold.deferred.md`. Whoever orchestrates the pass holds
it outside the repo and every worktree and releases it to you only after your act 1 is
committed; by count it holds 6 questions and 7 facts. Never look for it in git history, other
checkouts, scratchpads or temporary directories. Run by hand with no orchestrator, you open it
yourself, as a deliberate second act, after act 1 is committed, and disclose when.

The record itself, and the evidence folder including `analysis.html`, are the subject; reading
them is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/470-claude-memory-files-ineffective-mike-commissioned/010-analyse-the-memory-store-and-decide-what-meets-the-need.md \
  --also-exclude docs/roadmap/470-claude-memory-files-ineffective-mike-commissioned/020-record-md-says-no-session-reads-the-memory-store.md \
  --also-exclude docs/ROADMAP.md \
  "memory store|auto memory|MEMORY\.md"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the measurement first: the re-run lines, then the numbers no saved script
produces. Work the lenses and your own assumptions. Append your verdict below a `---` divider in
THIS file: provenance repeated (how you were spawned, your tier and the model you find yourself
running as, any orchestrator with its spawn prompt, what you read, the UTC day, the HEAD you
pinned, the store counts on that day), per-lens answers with one line for each section of the
record (1 to 5 and *What this does not say*), V1–V7 each answered or discharged with grounds,
each load-bearing assumption damaged or confirmed with its probe, a number ledger (each figure
the record states: reproduced, differs with drift explained, differs unexplained, or not
reproducible from what was saved), findings with stable IDs (prefix `MS`), severities (MAJOR /
MODERATE / minor / note) and the *reproduced* / *risk* label, an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts and the MAJOR count first, a re-run ledger, a
live-behaviour ledger (each NOT RUN with its grounds), the method record `REVIEW.md` § *The
lifecycle* requires, and a follow-up checklist. Then STOP: act 1 is committed, unrevised,
**before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen the landing commit's body. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and
the author's account, any finding formed at reconcile marked as such with an `MS` id after your
last, and the overall line restated, MAJOR count first. Never revise act-1 text. Then the
sibling is folded in below the reconcile, minus anything private it names (it says what).

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.
Under the overall verdict, say plainly in three lines, for a reader deciding the recommendation:
whether the record's numbers can be trusted as stated; whether the proposed cleanup could lose
anything that has no other home; and whether the recommendation follows from the evidence.
