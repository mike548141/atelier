# Cold review — the board index becomes a summary table and the unfinished items only (`160/1670`)

**Status: REVIEWED 2026-12-13 — PASS-WITH-FINDINGS (0 MAJOR, 2 MINOR, 6 NOTE), by a Fable
reviewer (`claude-fable-5-2`); acts 1 and 2 written; the findings await the principal.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it ran in the principal's drain of 2026-12-13.
**Board:** `docs/roadmap/160-doctrine-review-owed/1670-rule-4-cold-pass-queued-index-summary-and-open-only.md`

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4. `tools/board.py`
is a generator every child runs from atelier `main` behind a check that blocks, and the legend
in `docs/roadmap/README.md` and `docs/method/RECORD.md` § *The roadmap* tell every session what
the index it reads at open means: doctrine by function (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Finding prefix:** `BI` (the queue pointer's pick).
**Size of this pass:** medium. One commit: about 200 lines changed in `tools/board.py`, 215
added to `tools/test_board.py`, some 40 lines of legend, doctrine, README and changelog, and the
regenerated index.

**Why it earns a review.** The index is the first thing every session in every repo with a
split board reads, and it now hides finished items. The worst failure is **an owed item that
vanishes from the index** (a state the predicate reads as finished when it is not, so a session
opens believing nothing is owed there) or a summary count that disagrees with the item files,
so the review queue or the waiting-on-the-principal count is read wrong. The second is the
rollout: a grace that accepts something other than this board's own previous form (a stale
index passed as current), or that ends on a different day on one plane than the other, so a
child's commit and its CI disagree, or every child goes red on a day nobody expected.

## Spawn provenance

- **Author of the work under review:** a worker of an orchestrated run (Opus 5.5,
  principal-opened, 2026-11-20 UTC), per the queue pointer; the item it closes, `010/210`, was
  filed by session `19378351`. Neither record names the run's own session id. The authoring
  run queued this pass and does not take it or brief it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, which the principal's review drain started on 2026-11-29; the session handed it
  the item numbers and the method and committed what it wrote. It wrote no part of the delta. **Off-tier for review, disclosed: the
  brief-writer forms no finding and writes no severity**, ran no review, used no Fable model,
  and stops after writing.
- **Barred from running or orchestrating this pass:** `8a554ca5` (whoever writes a brief does
  not run it); session `19378351`; the orchestrated run that built the delta and everything it
  started or instructed.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction was its launch brief: the
  item numbers, the method, the header shape, the landing steps and where the held sibling goes.
  It carried no framing of the delta. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch brief; `CLAUDE.md`; `docs/method/REVIEW.md` lines 25–315; the review skill's
  `brief.md`; the brief parts of two earlier briefs for house form; the queue pointer `160/1670`
  whole; the intent records `010/210` whole, **including its DONE note (the author's account of
  what was built and probed)**, and `010/250` whole; the delta read body-free through
  `coldsweep --commit`; `tools/board.py` at HEAD around the archive rule and the CLI; the head of
  the generated index; commit subjects. A grep for these item numbers under `docs/reviews/` hit
  one line each in two other passes' files; it read only those lines. It did not open any
  verdict or the delta commit's message body. Its harness also loaded user-level and repo
  instruction files, which hold private context this brief does not carry. Everything
  evaluative it formed is in the held sibling.

## The acceptance test

- **The principal's pick**, 2026-11-20, from offered options (an answer, not a ruling in his
  words): *"Summary + open only (Recommended)"*: a table of sections at the top (open, claimed,
  waiting on him, review-queued counts per section), then only the unfinished items; an
  all-done section takes one line. His earlier agreement the same day, verbatim: *"yes I
  agree"*, to finished themes dropping out of what sessions read, item files untouched. The
  sections-only index he floated was not taken.
- **The rollout constraint** the intent record names as owed: a change that does not turn every
  child's `board` check red the day the generator changes (children run atelier's tools from
  `main`).
- `docs/roadmap/README.md` (the legend: the tri-state, `⏳` as the review queue, "the queue is
  the count of `⏳` state lines"), `docs/method/RECORD.md` § *The roadmap*, and REVIEW.md V1: a
  generated summary may not state a count more strongly than the item files hold.

## What the work is

- **`ddc868ff`** — `board: index shows a section summary and only unfinished items`.

Delta paths: `tools/board.py`, `tools/test_board.py`, `tools/README.md`,
`docs/roadmap/README.md` (the new index paragraph and the review-queue sentence),
`docs/method/RECORD.md` (§ *The roadmap*), `CHANGELOG.md` (the entry dated 2026-11-20, *the
board index shows what is owed*), and the regenerated `docs/ROADMAP.md`.

First confirm your tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor ddc868ff HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit ddc868ff --path tools/board.py \
  --path tools/test_board.py --path tools/README.md --path docs/roadmap/README.md \
  --path docs/method/RECORD.md --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). `docs/roadmap/README.md` is a board-store file; `--path` shows it because it is the
delta (disclose that you read it, as `coldsweep` asks). The commit also edits the generated
index and three board items (`010/210`, `010/250`, this pass's pointer): leave them out; the
index you can regenerate and read at HEAD.

**Later commits on the delta paths.** `git log --oneline ddc868ff..HEAD -- tools/board.py
tools/test_board.py` lists `1448f835` and `1c74f0d4` (the archive section's done items are
neither listed nor counted; a trailing claim is projected). Both are in `160/1680`'s delta, not
this one: read them only as far as they change what this delta claims at HEAD, attribute every
line you judge with `git blame`, and say in your scope line which you met. The other paths have
later commits too (run the same `git log` over `tools/README.md docs/roadmap/README.md
docs/method/RECORD.md`); a later commit is out of scope except where it changes, undoes or
contradicts a line this delta wrote. At `78bf586e` the HEAD this brief was written at.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. "Unfinished" is "a marker that is not `[x]`, or a `⏳` anywhere on the state line", so "a
   `[x]` line still carrying `⏳` stays listed and counted".
2. The four summary columns count open `[ ]`, claimed `[~]`, `🎯` on the state line and `⏳` on
   the state line, the glyphs "read off the state line, code spans excluded" (a backticked glyph
   is a mention), and "🎯 and ⏳ … overlap Open and Claimed". The total row sums the sections.
3. A section with nothing owed "keeps its table row alone, marked `✅`", and no heading below.
   A section with no README has no link to break.
4. Table cells are safe: links flattened, brackets and pipes as character references ("a bare
   `|` splits the cell").
5. "Every line here is a table row (wrapscan exempts those) or kept inside 85 columns by hand,
   so the summary passes the prose gates in a repo with no ignore file."
6. The index "never writes `[x]`, so `sizescan`'s cold-content gate … can never fire on a
   generated line".
7. The grace: `--check` "accepts an index that matches the PREVIOUS renderer
   (`build_index(full=True)`)" for this board, "until 2026-12-04, the first day it is refused",
   prints ⚠️ with the date and the rebuild command, and passes; it holds on the staged plane;
   `--rebuild` always writes the new form; the clock is the UTC date.
8. The `LEGACY` comment is the full removal list for `010/250`.
9. The legend's new sentence: the review queue is "the index's `⏳ Review` total".
10. The changelog tells children to run `board.py --rebuild`, "the command your index's preamble
    names".

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
live behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the archive-section rule and `archivecut` (`160/1680`), except as they change a
claim above at HEAD; the removal of the grace itself (`010/250`, not yet built); the rest of
`board.py`'s check (number collisions, scope, planes) except as this delta touches it.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself first. Is "a marker
   other than `[x]`, or `⏳` on the state line" the right definition of what a session must see?
   Is equality with this board's own full rendering the right test for "the previous form", and
   the right one when the board has moved since the child last rebuilt? Is a 14-day grace, ending
   on a UTC date, the right rollout for children whose CI and hooks read different clocks?
2. **Correctness & quality.** Re-drive every claim above with a scratch board: each marker and
   glyph combination, glyphs in code spans and on a second physical line, a marker the legend
   does not name, sections with no README, titles carrying `|`, backticks or links. Check the
   counts in this repo's index at HEAD against the item files by your own script, not the
   generator. Drive the grace on both planes on either side of the date, and a full form that is
   one item stale.
3. **Completeness / harvest.** Every reader of the index (the intent record names its own list;
   find the rest yourself with `coldsweep`), every surface that states the legend or the queue
   count (V3), one home for the grace date and the removal list (V4), and tests that stay green
   on a broken delta (mutate a scratch copy).
4. **Security & privacy**, mandatory: at design altitude, whether the summary or the
   rendering exposes anything an item file did not already (the index is published in every
   public child); at code altitude, text from an item file or a section README steering the
   rendering (table-cell and link injection, markdown that a renderer turns into a live link),
   checked against an open catalogue (OWASP ASVS V5, output encoding). Aim `/security-review`
   at `tools/board.py` only from a clean tree, as *House rules* says; weigh a clean pass over
   markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at HEAD
`78bf586e`, from the worktree root (the test line from `tools/`), under `nice`, with Python
3.14.6 on `PATH`; its results are in the held sibling. Read exit codes explicitly. Check `uptime`
first; run one heavy process at a time.

```
cd tools && nice -n 10 python3 -m unittest test_board; cd ..
nice -n 10 python3 tools/board.py --selftest; echo "exit=$?"
nice -n 10 python3 tools/board.py --check; echo "exit=$?"
nice -n 10 python3 tools/board.py --check --staged; echo "exit=$?"
```

**The measurements in the intent record and changelog** ("816 lines to 470", "17 of 46 sections
collapse") are claims as of 2026-11-20: re-derive them from `ddc868ff` and its parent
(`git show ddc868ff^:docs/ROADMAP.md | wc -l` prints file content only, never a message body),
and say what they are at your HEAD. **The child probe** ("all twenty children with a split board
pass on both planes under the grace, and the five largest fail on the end date") is a live claim
the brief-writer did not run: re-run it read-only if child checkouts are on your machine, with a
`today` override in a scratch harness, never by moving a clock or writing to a child; report
counts only, never a child's name or path. If you cannot, say so with grounds.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why. No push,
  no write to GitHub, no write to any child.
- **Never print a secret** or any personal data. Probes use scratch boards under your
  scratchpad, deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Child repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by
  bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- `/security-review` reads the session's pending diff, not this delta. Aim it at the code by
  reproducing the diff in a scratch clone, or discharge it by grounds and do the code-altitude
  read by hand, never with this brief or its sibling dirty.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/`, the delta commit's message body, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer included), and
these two intent records beyond their first line, since `010/210` carries the author's account
of what was built and probed:

- `docs/roadmap/010-board-store-migration-per-item-files-mik/210-the-index-lists-every-finished-item.md`
- `docs/roadmap/010-board-store-migration-per-item-files-mik/250-remove-the-full-form-index-grace-after-its-date.md`

The held sibling, `atelier--2026-11-29-1925-board-index-summary-open-only-cold.deferred.md`, is
kept outside the tree by the orchestrator and released to you once your findings are committed.
The principal's words quoted above are the acceptance test, not deferred material. The delta's
own docstring, comments, README and changelog lines carry the author's account of why; they are
the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/210-the-index-lists-every-finished-item.md \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/250-remove-the-full-form-index-grace-after-its-date.md \
  "ROADMAP.md|is_unfinished|FULL_FORM|⏳ Review"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor
   and the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered `BI1`, `BI2`, …, each with its evidence and a counselled fix, below a
   divider in this file. Commit them. That commit is the point after which deferred material
   may be read.
3. Phase 2: open the intent records, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed
   at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **PASS**, **PASS-WITH-FINDINGS** or **FAIL**, and record your method beside the
   findings: what you examined, in what order, for which check, each with its exact command or
   file and line and its result, and what you left out and why (`REVIEW.md` § *The lifecycle*).
   The findings are the principal's to decide (rule 3).

---

# Verdict, act 1 — cold pass on `160/1670` (findings before any deferred reading)

**PASS-WITH-FINDINGS: 0 MAJOR, 2 MINOR, 5 NOTE.** Written 2026-12-13T05:52Z. Act 2 (the
reconcile against the intent records and the held sibling) is not yet written.

The delta does what the principal picked. The summary table agrees with the item files on
every row, the grace accepted only a board's own previous rendering and ended on one day on
both planes, the recorded child probe reproduces, and every child checkout on this machine
is in the new form today. Nothing owed vanishes from the index by the tools' own reading of
"owed". The two MINOR findings are about the review-queue number: it is read from anywhere on
the first line, so it is two too high on this board today, and the reason the delta gives for
keeping a done item with the glyph listed does not hold.

## Provenance (rule 4, V7)

- **Reviewer:** one fresh session on Fable, model id `claude-fable-5-2`, started for this
  pass alone. It wrote none of the delta and none of the brief.
- **Orchestrators, off-tier and disclosed:** headless session
  `fde4bcf3-5a57-43ab-86c5-a13350bca848` (Opus 5.5) spawned this reviewer; drain session
  `0c4e71bc-fe98-49a7-969d-5b0d98d7c08b` (Opus 5.5) started it. Each holds the context
  partition, forms no finding and writes no severity. By the spawn prompt's account neither
  wrote the brief or the delta, and neither is `8a554ca5`, `19378351` or the authoring run.
- **Barred-set choice:** the brief's own list (`docs/sessions/`, the archive section, prior
  verdicts, the delta's message body, section `160` beyond titles, `010/210` and `010/250`
  beyond their first line), plus the held sibling, which was not in the tree.
- **Review worktree:** `<WORKTREE>`, HEAD `3ae243f0`. Read-only to me except this file.
- **Release message:** none received yet; act 2 records it.
- **Spawn prompt**, verbatim, with each absolute path replaced by a placeholder
  (`<WORKTREE>`, `<REVIEW_LOG>`); nothing else is changed:

<!-- reviewscan:allow:deferral: the block below quotes the orchestrator's spawn prompt, which names the deferred sibling and carries none of it -->

```text
You are the cold REVIEWER for one rule-4 review pass in the atelier repo (PUBLIC repo).

WHO YOU ARE
- Item: atelier `160/1670` (the generated board index becomes a summary table and the unfinished items only, with a dated grace for the previous form).
- Worktree (your review worktree, read-only to you except the brief file): `<WORKTREE>`. Use absolute paths and `git -C "<WORKTREE>"`; never `cd` in a way you rely on later. Paths may contain spaces: double-quote every path in every shell command. Where the brief says to run a command from the worktree root or from `tools/`, use a subshell, e.g. `(cd "<WORKTREE>/tools" && nice -n 10 /usr/bin/python3 -m unittest test_board)`.
- Brief: `<WORKTREE>/docs/reviews/2026-11-29-1925-board-index-summary-open-only-cold.md`. Read it IN FULL first and follow it: its scope, lenses, re-run obligation, house rules and process. Read `docs/method/REVIEW.md` in the worktree for the verdict shape and rules 1–4 and the standing checklist V1–V7. Skip the session-log step of the repo's read order (the log is on rule 2's barred list).

PROVENANCE
- You run on Fable, the principal-named review tier; tier checked at selection. State the exact model id you run as in the verdict.
- You were spawned by headless orchestrator session fde4bcf3-5a57-43ab-86c5-a13350bca848 (Opus 5.5), itself started by drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5). Both are rule-4 off-tier orchestrators: they hold the context partition, form no finding and write no severity. Neither wrote the brief or the delta.
- You were not started or instructed by any of the brief's barred sessions: brief-writer `8a554ca5`, session `19378351`, or the orchestrated run that built the delta.
- You run under the principal's drain order of 2026-12-13 (his words, verbatim: "If we have a working and safe path to use API and/or batch API, there are any reviews that are suitable without reducing the integrity or quality of reviews. You can do those reviews using Batch and API from now for at least 100 dollars of API credit").

THE PARTITION
- The brief's deferred sibling (`*.deferred.md`) was removed from the tree on purpose and is held by the orchestrator. Do NOT look for it in git history, other checkouts, scratchpads, `~/.claude` or tmp. It will be released to you by message after your act 1 is committed. Respect the brief's barred-reading list (rule 2) until then.

REVIEW LOG (the principal, 2026-11-16: a review's work must be open and checkable once it is complete)
- Keep a running work log at `<REVIEW_LOG>`. It is the one file outside the brief you may write. Commands, files and evidence only.
- As you work, append: each step you took (the command run, or the file and line range read) and what that showed; each candidate finding with that evidence and the rule or requirement it breaks; and each item you checked and found sound, with that evidence. Enough detail that someone else could repeat the steps and reach the same verdict. It is the audit trail of the review and what you read first if you are interrupted; the verdict itself goes only in the brief.
- Also record every tool call refused by a hook or settings deny rule: the tool, what it was for, what you did instead. A refusal does not stop the pass: rephrase, or mark the check NOT RUN with the reason.
- No secrets, no personal data and no live captures in the log. Write act 1 entries before the sibling is released. The log will be appended verbatim to the brief at the fold, in this PUBLIC repo: so never write a private repo's name or path, a child repo's name or path (counts only, as the brief says), a session NAME, or any estate fact in it.

WHAT YOU MAY WRITE
- The review log above, and otherwise ONLY the brief file: your act 1 findings below a `---` divider, as the brief's Process says; an updated Status line (never "fold-in owed").
- The file's own column width (prose ≤ 100 columns), absolute ISO 8601 dates from `date -u` in your own prose; NZ English. Before finishing each act, run the repo's prose gates on the brief yourself and fix your own text: `/usr/bin/python3 "<WORKTREE>/tools/datescan.py"` and the other scanners the pre-commit floor runs (check `tools/` for datescan, spellscan, wrapscan, linkscan, leakscan; use `--help` for their arguments). Verbatim source text takes the scanner's allow marker; never edit a quote.
- A link to the sibling file will break the link gate (the sibling is not in the tree); name it by file name only, not as a link.

WHAT YOU MUST NOT DO
- No commit, no push, no write to GitHub, no write to any child repo, no edit anywhere in the worktree except the brief.
- LIVE SYSTEMS: read-only reads of live systems are allowed as the review needs them (the principal, 2026-11-09, verbatim: "reads of live systems is fine as needed, Reviews that need writes should be de-priortised"). A read means nothing on the target changes; if a verb's effect is unsure, treat it as a write. NO live writes of any kind; a check that would need one is marked NOT RUN with the reason. Allowlist fields before printing (provider reads can carry credentials); never dump a user, key or certificate object raw. Never print a secret.
- The child probe: child checkouts are read-only; use a scratch harness with a `today` override, never move a clock or write to a child; report counts only, never a child's name or path.
- Exercise tools on scratch copies or fixtures in your scratchpad; delete them when you finish; leave no captures in scratch.
- Use `/usr/bin/python3` (or `python3 tools/<x>.py` from the worktree; never an installed tool by bare name from PATH). macOS has no `timeout`. No GUI apps.
- LOAD: this laptop runs several passes at once on 16 GB and must not crash. Check `uptime` first. Run every test suite under `nice -n 10`, one suite at a time, single process (no xdist, `-n auto` or parallel runners), foreground with a long timeout; prefer the targeted tests a finding actually needs over the whole suite.
- Public repo: refer to the orchestrators by session id only; never a session name, a private repo's name or path, or an estate fact.
- `/security-review` reads the session's pending diff, not this delta: follow the brief's house rule (aim it via a scratch clone, or discharge it by grounds and do the code-altitude read by hand).

HOW TO FINISH
- Act 1: write your findings (numbered `BI1`, `BI2`, …, each with evidence and a counselled fix) and your verdict below a `---` divider in the brief, plus your method, and update the Status line. Then end your reply with: the verdict (PASS / PASS-WITH-FINDINGS / FAIL), the tally by severity, the brief path, and the exact words "ACT 1 SAVED". Then stop and wait: the orchestrator commits act 1 and then messages you the held sibling's path.
- Act 2 (only after that message): open the intent records named in the brief, then the released sibling (that one file only); reconcile per the brief's Process step 3 (for each seeded question, whether your findings already answer it; add any finding formed at reconcile, marked as such); write that into the brief below your act 1 (do not fold the sibling's text in yourself; the orchestrator folds it verbatim); update the verdict/tally if reconcile changed them. End with the final verdict, tally, path, and "ACT 2 SAVED".
```

## Disclosures

- **A rule-2 slip, mine.** One hand-written residue search (`grep -rn` for the grace date and
  "full form" over the whole tree, with a `grep -v` filter whose path prefix did not match
  the output) printed lines from barred files, each cut to 200 columns: lines 3 and 17 of
  this pass's pointer, lines 1, 5, 6, 13 and 27 of `010/250`, line 42 of `010/210`, and two
  session-log lines. They showed that `010/250` is done, that the author recorded "all
  twenty passed under the grace", and that the pointer asks whether the grace "accepts only
  this board's own full form". My grace probes, the child probe, BI1 and BI2 were already
  in the review log before that command ran, so none of them was formed from it. It is the
  failure `REVIEW.md` rule 2 names (a hand-written exclusion in place of `coldsweep`). I
  opened nothing further and ran no more hand-written sweeps.
- **Item files parsed by script.** My count scripts parsed the first paragraph of every item
  file, barred sections included, and printed counts and file names only. For three items the
  scripts printed where a glyph sits (line number, before or after the title), no text.
- **`docs/roadmap/README.md`** is a board-store file and part of the delta; I read it.
- **The claim commit of this pass** (`3ae243f0`): I read its hunk of the generated index, and
  the first 60 columns of its hunk of this pass's pointer (the claim note it added).
- **Later commits met:** `1448f835` and `1c74f0d4` (the archive rule and trailing claim, in
  `160/1680`'s delta) and `149966bd` (removes the grace, `010/250`). The brief was written
  when the grace still stood; at my HEAD it is gone, so I drove the grace from a scratch
  copy of the tools at `ddc868ff`. Lines I judge are blamed to `ddc868ff` unless I say.
- **`/security-review`: discharged by grounds.** It reads the session's pending diff; this
  delta landed on 2026-11-20 and nothing of it is pending, and this brief is dirty while I
  write. The code-altitude read was done by hand (BI5).
- **No tool call was refused** by a hook or a deny rule.

## Load-bearing assumptions, named first (lens 1)

1. **The marker is the truth about work owed.** Hiding `[x]` items is safe only if `[x]` is
   never written while something is still owed. The legend says so (the tri-state), and the
   delta adds one escape: an `[x]` line carrying the review glyph stays. See BI2.
2. **A glyph on the first physical line is a state.** The counts and the listing predicate
   read the first line with code spans blanked, wherever on it the glyph sits. See BI1.
3. **Nobody reads finished items from the index.** Held: I found no tool that parses index
   item lines for state, and no instruction that searches the index before filing.
4. **A child's committed index equals the previous renderer's output for its own board.**
   Held on 20 of 20 child trees as they stood at the delta's commit time.
5. **Every child rebuilds within 14 days, and both planes read one clock.** Held: both planes
   call the same UTC date function, and 24 of 24 checkouts are in the new form today.

## The claims, re-driven (lens 2)

| # | Claim | Result | Evidence |
|--:|:--|:--|:--|
| 1 | Unfinished = not `[x]`, or the review glyph on the state line | Holds as coded; BI1, BI2 | scratch board; mutation M1 |
| 2 | Four columns, code spans excluded, total sums the sections | Holds; 0 mismatches over 51 rows | own count script, 947 item files |
| 2 | "they overlap Open and Claimed" | Not always | BI4 |
| 3 | All-done section: table row alone; no README, no link | Holds | scratch board; M6, M9, M12 |
| 4 | Cells safe: links flattened, brackets and pipes escaped | Holds for those three; gaps | BI5; M5, M11 |
| 5 | Summary passes the prose gates with no ignore file | Holds | six scanners, exit 0 each |
| 6 | The index never writes `[x]` on a generated line | Holds | `sizescan` exit 0 on scratch |
| 7 | The grace: own previous form only, both planes, one end day | Holds | scratch at `ddc868ff` |
| 8 | The `LEGACY` comment is the full removal list | Holds at HEAD: no residue | `grep` at HEAD |
| 9 | The review queue is "the index's Review total" | Two too high today | BI1 |
| 10 | `board.py --rebuild` is the command the preamble names | Holds (both spellings run) | scratch |

**Re-run lines** (2026-12-13, `/usr/bin/python3` 3.9.6, `nice -n 10`): `unittest test_board`
106 tests OK, exit 0; `--selftest` exit 0; `--check` exit 0; `--check --staged` exit 0.

**Measurements.** The parent's index is 818 lines and the delta's is 472; 17 of 46 sections
collapsed at the commit. At my HEAD the index is 553 lines and 16 of 51 sections are ticked.
The recorded "816 lines to 470" is two lines out on each side (BI6).

**The child probe, re-run read-only, counts only.** Each child's tree as it stood at
2026-11-20T10:18Z was read with `git archive` into scratch and checked with the delta's tool
under a `today` override. 20 children had a split board then. 20 of 20 passed under the
grace on both planes on 2026-11-20 and on 2026-12-03. 20 of 20 were refused on both planes on
2026-12-04, the five largest among them. The recorded claim reproduces. Live today, with the
HEAD tool and no writes: 24 checkouts hold a split board, 24 of 24 pass `--check` and
`--check --staged`, and 24 of 24 indexes are in the summary form.

## Findings

Each is the principal's to decide (rule 3). Nothing was applied.

### BI1 — MINOR, issue (live): the review-queue count reads the glyph anywhere on line one

**What.** The `⏳ Review` column, the listing predicate `is_unfinished` and the flag hoist all
test for the glyph anywhere on the item's first physical line, code spans aside
(`_head_flags`, `tools/board.py` lines 612–632, blamed to `ddc868ff`). The legend's guard,
`pointerscan.queued_state`, reads it only in the state position: the marker itself, or the
run before the bold title (`tools/pointerscan.py` lines 487–490 and 676–682).

**Evidence, live at HEAD.** The table's total says 30. Reading every item file with
`pointerscan.queued_state` gives 28. The two extra are `320/1070` and `320/1120`: open items
whose bold titles mention the glyph without backticks. Index lines 480 and 485 show them with
a hoisted review flag, and their link text has lost the glyph (line 480 reads "carry ,…").
Neither is a queued review.

**Evidence, scratch.** A done item titled "Done: took the (glyph) off the pointer" is listed
as a ticked line with the review flag and counted in the column. So when those two live items
are closed as `[x]` they will stay in the index and in the count until someone rewrites their
titles. The other direction also occurs: an open item with an empty first line and the glyph
opening line two, and a claimed item whose claim fills line one with the glyph on line two,
are both queued by `pointerscan`'s reading and are not counted. That side is a risk; I found
no live instance.

**Why it matters.** The delta rewrote the legend to say the review queue is "the index's
`⏳ Review` total" (`docs/roadmap/README.md`). Today that sentence is false by two (V1, and
the brief's acceptance test: a summary may not state a count more strongly than the item
files hold). The line-one read is older than the delta, as a flag hoist; the delta is what
made it a published count, a listing rule and the legend's definition of the queue.

**Counselled fix.** One definition of "this item's state says a review is queued", shared by
the board and `pointerscan`: the marker, or the run before the title, read over the logical
first paragraph. Use it for the column, for `is_unfinished` and for the hoisted flag. Add a
test for a glyph inside a bold title (not listed when `[x]`, not counted) and for a glyph
that opens line two (counted).

**What would raise it.** A tool or a session that sizes or schedules reviews from this total.
I found none in this repo.

### BI2 — MINOR, risk: `[x]` with the glyph is "unfinished" to the board and "done" to the guard

**What.** The delta's docstring gives its reason for keeping such an item listed: it stays
"so … pointerscan's miscount warning still has something to point at" (`tools/board.py` lines
64–67). No such warning exists for an `[x]` item. `queued_state` returns false for every
`[x]` marker, and `landed_findings` returns nothing unless `queued_state` is true. The
legend, in the file the delta edited, says "Eye-flags are never state — the marker alone
is". So three readers disagree: the board lists and counts the item, `pointerscan` reads it
as done and is silent, and the legend says the marker alone is the state (V5).

**Evidence.** `tools/pointerscan.py` lines 676–700. Scratch item `- [x] (glyph) **Done but
queued**`: listed and counted by the board. The one live instance sat in the archive section
and was carved out four days later by `1448f835`, which is a sign the rule needed an
exception as soon as it met real data. An open board item, `130/040` (filed 2026-12-12),
already names the gap between the two tools; I read its first three lines after forming
this finding.

**Why it matters.** Keeping the item visible is the safe direction, and I would keep it. But
the stated safety net is not there, so an `[x]` item that still carries the glyph sits in
the index and the count with nothing telling anyone to resolve it.

**Counselled fix.** Decide one reading and write it in the legend. My counsel: `pointerscan`
warns on an `[x]` state line that carries the glyph in the state position (either the verdict
landed and the glyph comes off, or the item is not done), and the docstring sentence is then
true. Fold this into `130/040`.

### BI3 — NOTE, outside the delta: claiming a pass took the glyph off, so the count fell

The commit that claimed this pass (`3ae243f0`) changed the pointer's state line from `[ ]`
with the glyph to `[~]` without it. The table went from 31 to 30 reviews while the pass was
running, and index line 297 shows a bare `[~]` with no claim fragment. The legend says "a
pass running under a claim keeps it". This is the claimer's writing, not the generator's, and
`pointerscan`'s unmarked-title check covers `[ ]` items only. Recorded so the count's
accuracy during a drain is not lost; a board item for the claim step would hold it.

### BI4 — NOTE: "they overlap Open and Claimed" is not true of every listed item

The index tells its reader that the two glyph columns "overlap Open and Claimed". An item
whose marker is the glyph itself, and an `[x]` item kept for its glyph, are counted in the
review column and in neither of the first two. On the scratch board nine items are listed and
Open plus Claimed is six. This board has no such item today. Counsel: say "may also be
counted under Open or Claimed", in the generated sentence and in the legend, or add a
"Listed" column so a row can be checked by eye.

### BI5 — NOTE, security lens, severity low: the cell encoder covers three characters

`_table_cell` flattens inline links and encodes `[`, `]` and `|`. Probed with scratch
section titles: a pipe or bracket inside backticks comes out as a character reference inside
a code span, which GitHub shows literally (`a&#124;b`); a title ending in a backslash escapes
the closing bracket of the row's link; an HTML comment or an angle-bracket autolink passes
through. None crosses a trust boundary: a section title comes from that repo's own section
README, which is published beside the index, and the body heading has always written the
title raw. So this is rendering hygiene, not an exposure. At design altitude the summary
publishes nothing the item files did not, and it publishes fewer lines than before. Checked
against OWASP ASVS V5 (output encoding for the context). Counsel: strip backticks from the
cell as `index_title` does for item titles, and encode a backslash.
**Recurrence-prevention:** one encoder for "text inside generated link text", used by item
lines, table cells and the body heading, with a test per metacharacter.

### BI6 — NOTE: the recorded line counts are two out, and two homes disagree

The changelog says the index "went from 816 lines to 470". At the commit it went from 818 to
472 (`git show ddc868ff^:docs/ROADMAP.md | wc -l`, and the same at `ddc868ff`). The module
docstring says "814 lines" for the same thing (V1, V4). The likely cause is a measurement
taken before the commit's own two new items were written. Counsel: drop the figure from the
docstring; leave the changelog as the dated record or correct it in place.

### BI7 — NOTE: "one click from its section's narrative" is looser than it reads

The legend says a finished item "stays in its own file, one click from its section's
narrative". The narrative is a README that does not list its items, and a section with no
README gets a plain row with no link at all (scratch section `40-noreadme`), so nothing in
the index leads to its finished items. All 51 sections of this board have a README today.
Counsel: say "in its section's folder", or link a README-less row to the folder.

## Checked and found sound

- **Counts.** My own parser (own regex, not the generator) over 947 item files in 51
  sections: every row and the total row match the index (`309 | 1 | 123 | 30`).
- **Nothing owed is hidden by the marker rule.** A marker the legend does not name (`[X]`,
  `[-]`) has no state line by `STATE_RE`, is reported as a problem and fails the check; it
  cannot be silently dropped. 92 `[x]` items outside the archive carry the decision mark and
  are not listed; the legend says such a line "reads as done".
- **The grace** (claim 7), at `ddc868ff` in scratch: the parent renderer and
  `build_index(full=True)` agree byte for byte on this board; a full form one item stale, one
  with an unlisted new item, and one with a line removed by hand are each refused inside the
  grace on both planes; `--rebuild` inside the grace writes the new form.
- **One clock.** Both planes call `_today_utc`; a hook and CI cannot disagree about the day.
- **One home for the date** (V4): `FULL_FORM_ACCEPTED_UNTIL`, cited by the READMEs and the
  changelog while it stood; no residue at HEAD after `149966bd`.
- **Mirror sites** (V3): the child template's legend carries the index paragraph
  (`8fcc5ee7`, the same day); `tools/README.md`, `RECORD.md` and the legend agree.
- **Tests bite.** 13 of 13 mutations of the delta's predicates red `test_board`.
- **Readers of the index.** `ccclose`, `cclive`, `ccopen`, `attribscan`, `harvestscan`,
  `pointerscan`, `sizescan`, `floor.py`, `archivecut`: none reads item state from index lines.

## Standing checklist

- **V1** claims against evidence: BI1, BI6. **V2** re-runs: all four lines, the measurements
  and the child probe re-run; results above. **V3** mirrors: sound. **V4** one home: BI6.
- **V5** contradiction: BI2, BI4. Cross-reference checked for the rule it reaches: the
  docstring's `roadmap/README.md` does hold "the review queue is the count of `⏳` state
  lines"; the docstring's appeal to a `pointerscan` warning reaches no such rule (BI2).
- **V6** security and privacy: BI5; `/security-review` discharged by grounds, above.
- **V7** provenance: stated in the brief and above.

## Method

In order. Exact commands and results are in the review log, which the orchestrator appends.

1. Read the brief whole, then `REVIEW.md` rules 1–2, the lenses, the checklist and the
   lifecycle. Confirmed `ddc868ff` is an ancestor of HEAD `3ae243f0`.
2. Read the delta body-free with `coldsweep --commit`, then `tools/board.py` at HEAD (lines
   171–650 and 852–1076) and `pointerscan`'s state functions.
3. Ran the four re-run lines.
4. Counted this board from the item files with my own script and compared every table row.
5. Compared the board's review predicate with `pointerscan.queued_state` on every item.
6. Built a scratch board of 16 items in 5 sections covering each marker and glyph placement
   and the awkward section titles; rebuilt it and ran six prose scanners over the result.
7. Extracted the tools at `ddc868ff` and at its parent into scratch and drove the grace on
   both planes either side of the date, with a stale, an extended and a hand-cut full form.
8. Re-derived the line counts; ran the child probe, historical and live, read-only.
9. Swept for readers of the index and for mirror sites with `coldsweep`.
10. Mutated a scratch copy of the tools 13 ways and ran the unit suite and selftest on each.
11. Ran the delta's own suite at its commit (109 tests OK, 1 skipped).
12. Security read by hand.

**Left out, and why.** The archive rule and `archivecut` (a non-goal; `160/1680`). A dead
`if history: continue` after the listing test at HEAD belongs to that delta and is not
judged here. The whole-repo test suite: the delta is covered by `test_board`, and the machine
was under load (load average 34 at the first run). `/security-review`, discharged above. How
GitHub renders the scratch titles was reasoned from the GFM specification, not rendered live.
Scratch files were deleted when I finished.

---

# Verdict, act 2 — the reconcile (written 2026-12-13T05:58Z)

**Final: PASS-WITH-FINDINGS: 0 MAJOR, 2 MINOR, 6 NOTE.** The reconcile changed no severity.
It added one NOTE (BI8), amended BI6 and added one reader to BI1's fix.

**Release message**, from orchestrator `fde4bcf3-5a57-43ab-86c5-a13350bca848`, verbatim with
the held file's path replaced by `<HELD_COPY>`:

<!-- reviewscan:allow:deferral: the block below quotes the orchestrator's release message, which names the deferred sibling and carries none of it -->

```text
Act 2 released: your act 1 is committed and pushed (1aa9fc74 on origin/main). You may now read the intent records the brief names and this one held file, and nothing else barred: <HELD_COPY>
Do act 2 as the brief's Process step 3 says: reconcile each seeded question against your findings, add any finding formed at reconcile (marked as such), update verdict/tally if changed, write it into the brief below act 1, append to your review log. Do not fold the sibling's text in yourself; the orchestrator folds it verbatim. Same rules as before: write only the brief and your log, no commit, run the prose gates on the brief. End with final verdict, tally, path, and "ACT 2 SAVED".
```

**Read at reconcile, in this order:** `git log` to confirm `1aa9fc74` holds act 1; the intent
records `010/210` and `010/250` whole; then the held sibling, that one file. Nothing else
barred was opened.

## The intent records against act 1

- `010/210` records the same pick and the same owed list the brief gives. Its account of the
  child probe ("all twenty … pass on both planes under the grace, and the five largest fail
  on the end date") is what my re-run reproduced, 20 of 20.
- It says the filing-day measurement was 814 lines and the build-day one 816 to 470. So the
  docstring's "814" is the filing figure, not a second claim about the build. **BI6 is
  amended:** the two homes record two different days; what stands is that the build-day
  figure is two lines out at its own commit (818 to 472).
- `010/250` says the removal ran on 2026-12-05 and that the child survey ran after the date,
  not before it as the item asked. No child was caught, and my live count agrees (24 of 24).
  That is `010/250`'s work, outside this delta; I note it and judge nothing.

## The seeded questions

1. **Glyph read position; a marker that is the glyph.** Answered in act 1. A glyph-marker
   item is always listed (its marker is not `[x]`), is counted under Review, and lands in
   neither Open nor Claimed (scratch item `030`; BI4). The columns and the listing rule share
   `_head_flags`, so they agree with each other; what they disagree with is `pointerscan`
   (BI1).
2. **A marker outside the tri-state.** Answered in act 1, and the question's premise does not
   hold: `[-]` and `[X]` do not match `STATE_RE`, so the item has no state line, the check
   reports it and exits 1 (scratch board `p2`). It is not listed uncounted. There is no check
   that a row sums to what is listed (BI4).
3. **The decision mark on a done item.** Answered in act 1: 92 such items outside the archive,
   none listed or counted, and the legend says such a line "reads as done". It is the
   opposite choice from the review glyph, which the delta keeps; BI2 is where that asymmetry
   is put to the principal.
4. **Second physical line.** Counted, in act 1 and again now. On this board no item carries
   either glyph in the state position (before the title) beyond line one: 0 for the review
   glyph, 0 for the decision mark. The glyphs I found on later lines are all prose mentions
   after the title. The shape is possible (scratch items `100` and `110`) and is the risk
   side of BI1.
5. **Table-cell escaping.** Answered by BI5: the title reaches the cell escaped, and inside a
   code span the character reference shows literally. Rendering was reasoned from the GFM
   specification, not rendered live.
6. **Grace equality on a moved board.** Answered in act 1 for the cases I drove (stale,
   extended and hand-cut full forms are refused). A child whose index came from an older
   renderer was already stale before the delta, because the check has always compared against
   the current renderer; the delta did not cause that red. On the 20 child trees of
   2026-11-20 none was in that state.
7. **Clock planes.** Half answered in act 1: one UTC function serves both planes. The other
   half, two versions of the tool, I had not written down. See BI8, formed at reconcile.
8. **The grace's exit code.** Answered from the delta as read in act 1: the grace branch and
   the "current" branch both return `1 if problems else 0`, and the stale branch returns 1.
   The same.
9. **Archive interplay.** A non-goal here (`160/1680`). What bears on this delta: the
   difference between the table's 30 and `pointerscan`'s 28 is not the archive (the archive
   item is not counted at HEAD); it is the two titles in BI1. The legend at HEAD does not
   state the archive exception; that is for `160/1680`'s pass.
10. **Readers of the index.** Answered in act 1 by sweep. One addition at reconcile:
    `instruments/ccclose.design.md` line 888 says `ccclose` credits a review glyph "following
    board.py's grammar: the file's first line … outside backtick code spans". It reads item
    files, not the index, so the delta does not break it; but it shares the line-one reading,
    so **BI1's fix should sweep `ccclose` as well**.
11. **Preamble against changelog.** Answered in act 1 (claim 10): the preamble prints the bare
    word `rebuild` and the changelog says `--rebuild`; both run and do the same thing. Not
    literally the same string; no finding.
12. **The removal list.** At the delta's commit the list was complete. `010/250` records one
    more removal, an entry in `tools/test_floor.py`'s dated-constant list; `git log -S` shows
    that entry was added by a later commit (`6ff96d9f`, 2026-11-29), so the delta could not
    have listed it, and the removal took it out. No finding.
13. **Readers who now see less.** Answered in act 1: a second `coldsweep` found no doctrine
    step or prompt that searches the index for finished work.

**The sibling's re-run results.** It saw 113 tests at its HEAD; I saw 106 at mine, the
difference being the grace tests removed since. Its 818 and 472 match mine (BI6).

## Finding formed at reconcile

### BI8 — NOTE, risk (formed at reconcile, not probed): the two planes can run two tools

A child's hook runs the tool from a local checkout (the preamble's command resolves
`ATELIER_TOOLS` or `git config hooks.atelierTools`); its CI runs the tool from the published
mainline. One UTC clock does not help if the two tools differ. With a local checkout older
than the delta, the hook writes and demands the full form; inside the grace CI accepted
that, and from the end date CI refused what the hook required until the checkout was
updated. I did not reproduce this, and the grace is gone, so nothing is owed on this delta.
It is the general shape for the next generator change with a dated grace. Counsel: the
warning a grace prints could name the tool's own commit, or the removal item's survey could
check each child's local tool version as well as its index.

## Final tally

| Finding | Severity | Class | Changed at reconcile |
|:--|:--|:--|:--|
| BI1 | MINOR | issue, live | fix also sweeps `ccclose` |
| BI2 | MINOR | risk | no |
| BI3 | NOTE | outside the delta | no |
| BI4 | NOTE | issue, scratch only | no |
| BI5 | NOTE | security hygiene, low | no |
| BI6 | NOTE | record | amended: "814" is the filing-day figure |
| BI7 | NOTE | wording | no |
| BI8 | NOTE | risk, formed at reconcile | new |

**PASS-WITH-FINDINGS.** No MAJOR, so by the close rule this pass does not call for another.
The findings are the principal's to decide (rule 3); nothing was applied.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-13)

The brief-writer's held sibling, `atelier--2026-11-29-1925-board-index-summary-open-only-cold.deferred.md`,
follows verbatim. It was kept outside the tree and never committed; the orchestrator (headless
session fde4bcf3-5a57-43ab-86c5-a13350bca848, Opus 5.5, off-tier, forming no finding) released it
to the reviewer only after act 1 was committed as `1aa9fc74`, and the reviewer's reconcile against
it is act 2 above. The orchestrator did not read it before the release and edited none of it. No
tool call was refused to the orchestrator or, per its log, to the reviewer, in this pass.

# Held sibling — `2026-11-29-1925-board-index-summary-open-only-cold` (`160/1670`)

Written 2026-11-29 UTC by an Opus 5.5 subagent worker of headless brief-writer session 8a554ca5.
Open only after your phase-1
findings are committed. These are the brief-writer's own attack angles and observations; they are
a floor, never a fence, and carry no severity.

## Re-run results observed at `78bf586e` (2026-11-29 ~19:23 UTC, load ~10.7 on the machine)

- `cd tools && nice -n 10 python3 -m unittest test_board` — Ran 113 tests, OK.
- `python3 tools/board.py --selftest` — "selftest OK — board", exit 0.
- `python3 tools/board.py --check` — "board index current", advisory 0, exit 0.
- `python3 tools/board.py --check --staged` — "board index current … the staged docs/roadmap/", exit 0.
- `git merge-base --is-ancestor ddc868ff HEAD` — exit 0.
- `git show ddc868ff^:docs/ROADMAP.md | wc -l` printed 818 and `git show ddc868ff:docs/ROADMAP.md | wc -l`
  printed 472, against the claimed "816 lines to 470". Two lines each way: is it a counting
  convention, or did the claim come from a different tree than the commit?
- At HEAD the index is 505 lines.

## Seeded questions

1. **Glyph read position.** `⏳ Review` counts `s.marker == "⏳" or "⏳" in head flags`, but
   `is_unfinished` only checks head flags and `marker != "[x]"`. Can the marker ever be `⏳` (a
   legacy pointer form, `- ⏳ [`)? If so, is such an item always unfinished, and does it land in
   Open or Claimed? Does every column's test agree with the predicate that decides listing?
2. **A marker outside the tri-state** (`[-]`, `[?]`, a typo): is it listed (it is "not `[x]`")
   but counted in no column, so the table's totals understate the listed items without a word?
   Is there any check that the rows sum to what is listed?
3. **`🎯` on a done item.** An `[x]` item whose state line still says `🎯` is not listed and not
   counted. Is that right against "waiting on him", or is it the same class as the `⏳` case the
   delta chose to keep?
4. **Second physical line.** The glyphs are read from "the first physical line only". A wrapped
   state line that puts `⏳` or `🎯` on its second line: invisible to the count and, for `[x]`,
   to the listing. How often does the board wrap the state line before its glyph? Count it.
5. **Table-cell escaping.** `_table_cell` flattens links and replaces `|` with `&#124;`. A title
   with a code span containing `|` — GFM splits the cell even inside backticks, and `&#124;`
   inside a code span renders literally. Does the title reach the cell raw or escaped, and how
   does GitHub render it?
6. **Grace equality on a moved board.** The grace accepts `have == build_index(full=True)` of the
   board as it stands now. A child that last rebuilt in full form and then edited one item without
   rebuilding: stale either way, refused — good. But what of a child whose full form differs only
   by a renderer change between its last rebuild and `ddc868ff` (an earlier generator version)? It
   is refused as stale; is that the intended day-one red the rollout was meant to prevent?
7. **Clock planes.** `_today_utc()` is UTC. A child's pre-commit hook in NZ local time on
   2026-12-04 morning (still 2026-12-03 UTC) passes; its CI an hour later may also pass; at
   2026-12-04 00:00 UTC both refuse. Is there any path (CI cache, a pinned atelier checkout) where
   the two planes read different `board.py` versions and so different end dates?
8. **The grace's exit code.** `return 1 if problems else 0` in the grace branch: does a grace pass
   with advisory problems return 1 where the non-grace current path would return 0 (or the reverse)?
   Compare with the normal "current" branch's exit logic.
9. **Archive interplay (later commit `1448f835`).** At HEAD, done items in section 990 are neither
   listed nor counted "whatever `⏳` they carry", which narrows claim 1 for one section. Is that
   stated in the legend and RECORD.md, or does the legend's "a `[x]` line still carrying `⏳` stays
   listed" now overclaim? Does the review-queue count (`⏳ Review` total) now differ from
   pointerscan's count of `⏳` state lines?
10. **Readers of the index.** The intent record lists `cclive`, `ccclose`, a review-queue reader,
    `pointerscan`, `sizescan`, `harvestscan`. Which other tools, skills or prompts grep
    `docs/ROADMAP.md` for `- ⏳` or `- ✅` lines (the old legend said "the index's `- ⏳` lines")?
    Grep `skills/`, `instruments/` and `tools/` for `ROADMAP.md` and for `- ⏳`. A reader that
    counted `- ✅` lines for done work now reads zero.
11. **Preamble vs changelog.** The changelog says "Run `board.py --rebuild` (the command your index's
    preamble names)"; the preamble at HEAD names `python3 tools/board.py rebuild` (bare word,
    accepted by argparse per its description). Minor, but is the claim literally true?
12. **The `LEGACY` removal list.** Does it name every grace-only line? For instance `Callable` is
    imported for `SUMMARY_COLUMNS`, not the grace, so it stays; is anything grace-only left off
    (the selftest, the CLI test `test_the_real_cli_says_so_and_passes`, the changelog's child
    instruction)?
13. **Readers who now see less.** RECORD.md § *The roadmap* now says the read at open "is then
    what is owed". A session hunting a finished item's decision now has to open folders; is any
    doctrine step (e.g. "check whether it was already done") written assuming the index lists done
    items?

---

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

# Review log: atelier 160/1670 cold pass (reviewer, claude-fable-5-2)

Started 2026-12-13T05:28Z. Worktree: `<review-worktree>` (HEAD `3ae243f0`). Act 1.

## Steps

- `uptime`: load 18.8 / 16.3 / 15.0 at start; all runs under `nice -n 10`, one at a time.
- Read the brief whole (265 lines). Read `docs/method/REVIEW.md` lines 25-140 (rules 1-2),
  326-640 (lenses, re-run, V1-V7, lifecycle).
- `git merge-base --is-ancestor ddc868ff HEAD` -> exit 0. HEAD pinned `3ae243f0`.
- Delta read body-free: `python3 tools/coldsweep.py --root . --commit ddc868ff --path
  tools/board.py --path tools/README.md --path docs/roadmap/README.md --path
  docs/method/RECORD.md --path CHANGELOG.md` (test file read separately). Disclosed:
  `docs/roadmap/README.md` is a board-store file shown because `--path` named it.
- `git log --format='%h %ad %s' ddc868ff..HEAD -- tools/board.py tools/test_board.py` ->
  `1448f835`, `1c74f0d4` (2026-11-24), `149966bd` (2026-12-06, removes the grace, `010/250`).
  The brief (written at `78bf586e`) says the removal was not yet built; at my HEAD it is.
- Read `tools/board.py` at HEAD lines 171-650 and 852-1076.
- Re-run lines, `/usr/bin/python3` 3.9.6, under `nice -n 10`, load 34 at the time:
  `unittest test_board` exit 0; `board.py --selftest` exit 0 ("selftest OK"); `--check`
  exit 0; `--check --staged` exit 0. Tree clean after.
- Own count script (scratch `count.py`, own regex, not the generator) over 947 item files in
  51 sections vs the table in `docs/ROADMAP.md` at HEAD: 0 row mismatches, 0 tick mismatches;
  total row `309 | 1 | 123 | 30` equals my sums. 310 item lines, 16 tick rows, 36 `##` body
  headings (35 sections + Summary), 553 lines. SOUND: the table agrees with the generator's
  own predicate. Exposure disclosed: the script parsed the first paragraph of every item
  file, barred sections included, and printed file names and counts only.
- Same script: 92 `[x]` items outside the archive carry a target glyph on the state line (23
  more in the archive); none is listed or counted. Legend (`docs/roadmap/README.md` line
  ~68): an `[x]` line still carrying the target glyph "reads as done". SOUND against the
  legend.
- Scratch `where.py`: board's Review predicate vs `pointerscan.queued_state` on every item:
  board 30, pointerscan 28. Differ on `320/1070` and `320/1120` (`[ ]`, glyph inside the bold
  title on line 1, not in a code span) and on one archive `[x]` item (not counted at HEAD).
  Index lines 480 and 485 show a hoisted hourglass flag for those two. CANDIDATE BI1.
- `git show 3ae243f0 -- docs/ROADMAP.md` (generated index only; item hunk cut to 60 columns):
  the claim of this pass's own pointer changed its state line from `[ ] hourglass` to `[~]`
  with no hourglass and no `(claimed ...)` fragment; table went 310/0/123/31 to 309/1/123/30.
  Legend: "a pass running under a claim keeps it". Outside the delta; NOTE candidate.
- `pointerscan.queued_state` (lines 676-682) returns False for any `[x]` item, and
  `landed_findings` returns [] unless queued_state: so no pointerscan warning ever fires on a
  `[x]` line carrying the hourglass. The delta's docstring says such an item stays listed so
  "pointerscan's miscount warning still has something to point at". CANDIDATE BI2.
- Scratch board `p1` (5 sections, 16 items; every marker, glyph in code span, glyph on line
  two, glyph in the bold title, empty head, wrapped claim, odd backtick, README-less section,
  section titles with pipe, link, comment, trailing backslash, backticked pipe and brackets),
  rebuilt with HEAD `tools/board.py --rebuild --root <scratch>`. Results:
  - `[x]` + hourglass before the title: listed as a tick line with the flag, counted in
    Review only (claim 1 holds).
  - `[x]` with the hourglass in a code span, on physical line two, or after an odd backtick:
    not listed, not counted (as designed; pointerscan also reads `[x]` as not queued).
  - `[x]` whose bold TITLE mentions the hourglass unbackticked: LISTED and COUNTED in Review,
    flag hoisted, glyph dropped from the title text. (BI1.)
  - `[ ]` with an empty head and the hourglass opening line two, and `[~]` with a long claim
    on line one and the hourglass on line two: listed, NOT counted in Review; both read as
    queued by `pointerscan.queued_state`. (BI1, the under-count side.)
  - A marker-hourglass item and the `[x]` + hourglass item count in neither Open nor Claimed:
    9 listed, Open 4 + Claimed 2. The index sentence says the two glyph columns "overlap
    Open and Claimed". (BI4 candidate, NOTE.)
  - README-less section: plain directory name, no link (claim 3 holds). Section with nothing
    listed: tick row, no heading (claim 3 holds).
  - Section title "a|b" and "[x]" inside backticks: the cell shows the character references
    inside the code span, which GitHub renders literally. Trailing backslash in a title
    escapes the closing bracket of the row's link. HTML comment in a title passes through.
    (BI5 candidate, NOTE.)
  - `wrapscan`, `linkscan`, `pathscan`, `sizescan`, `datescan`, `spellscan` over the scratch
    index, no ignore file: all exit 0 (claims 5 and 6 hold on this board; the three summary
    prose lines are 78, 77 and 39 columns).
- Grace, at the delta commit: `git archive ddc868ff tools` and `ddc868ff^ tools` into scratch;
  `ddc868ff^` board store and index into scratch `brd`. Scratch `grace.py`/`grace2.py`:
  - parent `build_index()` == delta `build_index(full=True)` byte for byte on this board
    (818 lines); the committed parent index equals it.
  - `run_check(today=...)`: 2026-11-20 and 2026-12-03 -> rc 0 with the warning, both planes;
    2026-12-04 and 2026-12-05 -> rc 1 stale, both planes.
  - full form one item stale (an open item flipped, not rebuilt): rc 1 on both planes inside
    the grace. A new done item not in the index: rc 1. A full form with one done line
    removed by hand: rc 1. So only this board's own exact previous rendering is accepted.
  - `--rebuild` inside the grace writes the summary form (471 lines); it then checks clean
    on either side of the date. SOUND: claim 7 holds as written.
- Measurements: `git show ddc868ff^:docs/ROADMAP.md | wc -l` = 818; `git show
  ddc868ff:docs/ROADMAP.md | wc -l` = 472; 17 tick rows of 46 at the commit. Changelog says
  "816 lines to 470", docstring said "814 lines". At HEAD: 553 lines, 16 tick rows of 51.
  (BI6 candidate, NOTE: figures two lines off at their own commit, and two homes disagree.)
- Child probe, read-only (scratch `children.py`; child trees read with `git archive` into
  scratch and deleted; counts only). 24 checkouts beside this repo hold a split board today.
  - Historical, each child's tree as of 2026-11-20T10:18Z with the delta's tool and a `today`
    override: 20 had a split board then (3 had none yet, 1 had no commit yet). 20 of 20 pass
    under the grace on both planes on 2026-11-20 and 2026-12-03; 20 of 20 are refused on both
    planes on 2026-12-04, the five largest among them. The recorded claim REPRODUCES.
  - Live, HEAD tool `--check` and `--check --staged` (no writes): 24 of 24 pass on both
    planes and 24 of 24 indexes are in the summary form.
- `coldsweep` with the brief's three `--also-exclude` flags and its pattern: 368 hits over 876
  files. Readers of the index found: `ccclose` (detects a generated board by its banner),
  `cclive` (design says it reads the item store), `ccopen` (names the queue file only),
  `attribscan`, `harvestscan`, `pointerscan` (skips the generated index), `sizescan`,
  `floor.py`, `archivecut`. None parses index item lines for state. SOUND so far.
- RULE-2 SLIP, DISCLOSED. A hand-written residue grep (`grep -rn '2026-12-04|full
  form|FULL_FORM|previous form' .` with a `grep -v '^./docs/...'` filter whose prefix did not
  match the output) printed, cut to 200 columns: two lines of this pass's pointer (lines 3
  and 17), five lines of `010/250` (1, 5, 6, 13, 27), one line of `010/210` (42), and two
  session-log lines. What they showed: `010/250` is `[x]`; "all twenty passed under the
  grace" on 2026-11-20; the pointer asks whether "the grace accepts only this board's own
  full form". My grace probes, the child probe and BI1/BI2 were already in this log before
  that command ran. Nothing else of those files was opened. No further hand-written sweeps.
- The same grep, on unbarred paths: no grace sentence remains in `tools/README.md`,
  `docs/roadmap/README.md` or `tools/board.py` at HEAD; `CHANGELOG.md` line 156 records the
  removal. The child template legend (`docs/build/templates/docs/roadmap/README.md` lines
  19-24) carries the index paragraph, added by `8fcc5ee7` the same day as the delta.
- Mutation run (scratch `mutate.py`: copy of HEAD `tools/`, one edit each, `unittest
  test_board` then `--selftest`): 13 mutations (listing predicate without the hourglass;
  Review column without the marker form, and without the head glyph; Waiting reading the
  whole paragraph; totals not accumulated; no pipe escape; no tick on an all-done row; flags
  read from code spans; Open counting claimed; all-done section keeps its heading; links not
  flattened in a cell; README-less row linked; counts including unlisted done items). All 13
  red the unit suite; the selftest alone reds 3 of them. SOUND: the tests bite.
- The delta's own suite at its commit (scratch copy of `ddc868ff` tools): 109 tests OK, 1
  skipped. HEAD: 106 tests OK.
- Claim 10: the delta tool and HEAD both accept the positional `rebuild` the preamble prints
  and `--rebuild` (scratch board, exit 0 each). SOUND.
- Claim 8 at HEAD: `grep` finds no `FULL_FORM`, `_full_form`, `_today_utc`, `today`, `full=`
  or `datetime` import in `tools/board.py`, no `FullFormGrace` in `tools/test_board.py`, no
  grace sentence in the two READMEs. Removal `149966bd` left none of the listed residue.
- Second `coldsweep` (`--also-exclude docs/roadmap`) for instructions that rely on finished
  items being in the index (grep of the index before filing, "already on the board"): none
  found. SOUND.
- Waiting column on this board: 123 counted, 122 with the glyph before the title, 1 with it
  inside the title (`210/020`, a real decision mark). No false count found for that column.
- Board item `130/040` (open, filed 2026-12-12, first three lines read): says the board
  counts a done item's queued glyph that pointerscan never reads. Overlaps BI2; read after
  BI2 was logged above.
- Security lens: `/security-review` discharged by grounds (landed delta, nothing pending for
  it to read; this brief will be dirty). Hand read of `_table_cell`, `_escape_link_text`,
  `section_title`, `build_index` rows; scratch titles with pipe, link, comment, backslash,
  backticks. No subprocess, path or file write added by the delta. Candidate BI5 (NOTE).
- Act 1 verdict written to the brief: PASS-WITH-FINDINGS, 0 MAJOR, 2 MINOR, 5 NOTE.
- Scratch board `p2`: markers `[X]` and `[-]` -> "no state line" problem for each, rebuild
  exit 1. An unnamed marker cannot drop out silently. SOUND.
- Prose gates on the brief after writing act 1: `datescan`, `spellscan`, `wrapscan`,
  `linkscan`, `leakscan`, `reviewscan`, `pathscan`, `attribscan`, `secretscan`, each exit 0.
  `quotescan` takes no path argument (it reads commits): NOT RUN on the file.
- Scratch directory deleted. `git status --short`: the brief only. Act 1 ended
  2026-12-13T05:58Z; waiting for the release message.

## Act 2 (reconcile)

- Correction: the clock read 05:57Z after act 1 was saved; the "05:58Z" above was an estimate.
- Release message received from the orchestrator. `git log --oneline -2`: `1aa9fc74` holds
  act 1. Read `010/210` and `010/250` whole, then the held sibling (one file).
- `git log -S FULL_FORM_ACCEPTED_UNTIL -- tools/test_floor.py`: added by `6ff96d9f`
  (2026-11-29), removed by `149966bd`. The delta's removal list was complete at its commit.
- `git show ddc868ff --stat --format=`: 10 files, none of them `tools/test_floor.py`.
- Script over every item file: glyph in the state position (before the title, joined
  paragraph) but not on line one: 0 for the hourglass, 0 for the target.
- `instruments/ccclose.design.md` lines 885-888: `ccclose` reads the hourglass from an item
  file's first line, code spans aside; same line-one reading as the board (added to BI1).
- `grep -n -i archive docs/roadmap/README.md`: the legend does not state the archive
  exception to the listing rule (belongs to `160/1680`).
- Formed at reconcile: BI8 (NOTE, risk, not probed): hook and CI can run different tool
  versions. BI6 amended from `010/210` (814 was the filing-day figure).
- Final: PASS-WITH-FINDINGS, 0 MAJOR, 2 MINOR, 6 NOTE. Prose gates re-run on the brief.
