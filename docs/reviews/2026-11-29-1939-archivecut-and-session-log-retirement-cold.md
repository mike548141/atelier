# Cold review — `archivecut`, the board archive cut into section 990, and the session log's one-file index retired into `docs/sessions/` (`160/1680`, `160/1700` folded in)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1680-rule-4-cold-pass-queued-archivecut.md`
(and the folded `docs/roadmap/160-doctrine-review-owed/1700-rule-4-cold-pass-queued-session-index-retired.md`)

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4. `archivecut`
rewrites a repo's records irreversibly and is run in every child by the health sweep; the
guards it changed (`sizescan`, `pathscan`, `coldsweep`, `wrapscan`, `ccclose`) decide what
counts as a record, what a cold reviewer may read and when a session may close; and the
session-log doctrine it carries (`RECORD.md`, `CONCURRENCY.md`, `REVIEW.md`, `CLAUDE.md`, the
template, the create and sweep skills) is read by every session at open. Doctrine by function
(rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Finding prefix:** `XC` for the whole pass (the `160/1680` pointer's pick). The folded item
suggested `XS` for its part; one pass takes one numbering, so use `XC` throughout and say so.
**Size of this pass:** large. About ten content commits over 2026-11-20 to 2026-11-27:
`tools/archivecut.py` is 1,750 lines at `78bf586e` and its test 998; the session retirement
commit alone touches 34 files (about 1,330 lines added, 490 removed); two cut commits rewrite
every record under `docs/roadmap/990-done-before-the-split/` and `docs/sessions/`. Budget the
time.

**Why it earns a review.** These cuts are destructive and were run for real, here and in the
children: a one-file record is deleted and its content redistributed across hundreds of files,
with every link across the tree re-pointed. The worst failures:

- **A byte lost or altered with the proof green.** `--verify` and the cut's own multiset and
  byte proofs are what every child's worker trusted to say "nothing was lost"; a proof that can
  pass over a changed or missing line manufactures confidence in an irreversible edit.
- **A re-point that changes a word, or sends a link somewhere other than where it went**, in a
  record that is meant never to change.
- **An entry placed in the wrong session file**, so a session's record carries another
  session's account.
- **A guard that opens a door it used to close:** a retired index or archive no longer barred to
  a cold reviewer, no longer a record to `pathscan`, or a harvest-integrity gate that no longer
  reads the whole archive section; or `ccclose` going red in every child on a day nobody
  expected.

## Spawn provenance

- **Authors of the work under review:** workers of session `19378351` (Opus 5.5, 2026-11-20 UTC),
  which wrote the tool, the cut, the `RECORD.md` rewording, the session retirement and atelier's
  own run, per both pointers and the intent records; later fixes by queue runs `c7a1e36e` and
  `608d8123` (each a Sonnet worker, read by the run before landing) on 2026-11-23, and
  `9c5fa72c` (a Sonnet worker) on 2026-11-27, per `010/280`. The fold was answered by the
  principal in session `4ce066ba`, which wrote none of the delta. No authoring session briefs
  or takes this pass.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, which the principal's review drain started on 2026-11-29; the session handed it
  the item numbers and the method and commits what it wrote. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `8a554ca5` and its workers (whoever writes
  a brief does not run it); `19378351`, `c7a1e36e`, `608d8123`, `9c5fa72c`, their workers and
  everything they started or instructed.
- **Contact, disclosed (rule 4):** the worker's only instruction came from `8a554ca5`: its launch
  brief (item numbers, the method, the header shape, landing steps, where the held sibling goes,
  and that `160/1700` is folded here and its scope must be covered) and one later message
  correcting how this provenance line names the writer. Neither carried any framing of the
  delta. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch brief; `CLAUDE.md`; `docs/method/REVIEW.md` lines 25–315; the review skill's
  `brief.md`; the brief parts of two earlier briefs for house form; the queue pointers
  `160/1680` and `160/1700` whole; the intent records `010/220`, `010/260`, `010/270`, `010/280`
  and `010/290` whole, **including their DONE notes (the authors' accounts of what was built,
  measured, dry-run in the children and left open)**; the subjects and stats of the delta
  commits; `coldsweep --commit` output for `b68cf410` on the four scanners and `REVIEW.md`;
  `tools/archivecut.py`'s docstring at HEAD; the guards' constants at HEAD; the outputs of the
  re-run lines. It did not open any verdict, any delta commit's message body, or the content of
  `docs/sessions/` or section 990 (it counted files only). Its harness also loaded user-level
  and repo instruction files, which hold private context this brief does not carry. Everything
  evaluative it formed is in the held sibling.

## The acceptance test

- **The principal's words on the board archive** (`010/220`), 2026-11-20, verbatim: *"I think we
  should find a way that the old ROADMAP-DONE.md is either split back out into files to match
  the current design for board work management. Or worst case if that is not going to work or
  ruin the historical record held in ROADMAP-DONE.md then we create a theme folder to store
  ROADMAP-DONE.md in so its not in the docs/ folder anymore"*. His pick from offered options
  the same day (an answer, not a ruling): *"Split, fall back to move (Recommended)"*, covering
  `ROADMAP-DONE.md` and `SESSIONS-ARCHIVE.md`.
- **His words on the session log** (`010/270`), 2026-11-20 UTC, typed in answer to three offered
  routes (an answer, not a ruling), verbatim: *"This does not sound like doctrine, they should
  not be in one big sessions file in the first place"*; then his pick from offered options (an
  answer): *"Retire SESSIONS.md"*.
- **The fold** (board `460/040`), 2026-11-27, his pick from options Claude wrote (an answer, not
  a ruling), verbatim: *"Drop 8, merge 6 (Recommended)"*. The folded pass's whole scope is
  reviewed here.
- **The record's own rule:** a record is never rewritten (`RECORD.md`, append-only and
  frozen stores); a re-point "changes a path and never a word" is the delta's own promise, and
  the bar it must meet. REVIEW.md rule 2's barred list, which the guards now encode for the new
  homes. `docs/PERSONAL-DATA.md` (the cut changed its file list).

## What the work is

Content commits on the delta paths, oldest first (the pointers name them by role; the SHAs here
were read from `git log`):

| SHA | Date (UTC) | Role |
| :-- | :-- | :-- |
| `b9d86e32` | 2026-11-20 | the tool and the guards (`archivecut`, `sizescan`, `pathscan`, `coldsweep`, template, standard, README) |
| `e1a63bf3` | 2026-11-20 | atelier's board cut: `docs/ROADMAP-DONE.md` removed, section 990 written, 157 links re-pointed, ignores, `PERSONAL-DATA.md` (adds the `160/1680` pointer) |
| `405f10ac` | 2026-11-20 | `test_archivecut.py` and `PERSONAL-DATA.md` fitted to the open-only index (on the delta paths, named by neither pointer) |
| `f5104d0c` | 2026-11-20 | `RECORD.md`, four places reworded to the store form (`010/260`) |
| `b68cf410` | 2026-11-20 | the session-log retirement: tool, guards (`ccclose`, `pathscan`, `coldsweep`, `sizescan`, `wrapscan`) and doctrine (`RECORD.md`, `CONCURRENCY.md`, `REVIEW.md`, `CLAUDE.md`, `REPO-STANDARD.md`, the template, the create and sweep skills); folded from `160/1700` |
| `e5f9f245` | 2026-11-20 | atelier's session run: `docs/SESSIONS.md` removed, session files written, `docs/sessions/README.md`; folded from `160/1700` |
| `1448f835` | 2026-11-23 | `010/280` items 1–4: root archive, `WRAP` report, label width, the archive section counts zero in `board.py` |
| `1c74f0d4` | 2026-11-23 | `board.py` projects a trailing claim; shorter README marker comment (`010/280`) |
| `27803cfe` | 2026-11-23 | a session log kept at the repo root (`010/280`) |
| `fa3af05d` | 2026-11-27 | `WRAP` also reads placed session files (`010/280`; on the delta paths, not named by a widening) |

(Dates are UTC; `git log --date=iso` prints them in +13:00.) The skills have moved since:
`skills/create-repo/SKILL.md` is now `skills/repo/create.md` and `skills/fleet-sweep/` is now
`skills/fleet/` (`0c67dc0f`); read the delta's text at its new home with `git log --follow`.

First confirm your tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor fa3af05d HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit b9d86e32 --path tools --path docs/build
python3 tools/coldsweep.py --root . --commit b68cf410 --path tools --path instruments \
  --path docs/method --path docs/build --path skills --path CLAUDE.md --path CHANGELOG.md
```

and the same for each other commit in the table, always with `--path` (every one of them also
edits board items or the index, which are barred until phase 2). Plain `git show` is barred: it
prints the message body before the diff, and reading is atomic (rule 1).

**The cuts themselves (`e1a63bf3`, `e5f9f245`) write into rule-2 barred paths**: the deleted
`docs/ROADMAP-DONE.md` and `docs/SESSIONS.md`, and their new homes
`docs/roadmap/990-done-before-the-split/` and `docs/sessions/`, hold earlier sessions' and
reviews' accounts. Verify them **by machine, not by reading**: run `archivecut --verify`, and
write your own scratch scripts that compare the deleted file's last committed copy
(`git show e1a63bf3^:docs/ROADMAP-DONE.md`, `git show e5f9f245^:docs/SESSIONS.md`, which print
file content, never a message body) with the outputs as multisets, hashes and byte rebuilds,
printing counts, line numbers and file names only, never content. For the 157 re-pointed links
across the tree, compare each changed line before and after with the link targets masked, and
print only `file:line` for any line whose masked text differs. Disclose any content you did read.

**Commits after the delta.** `git log --oneline fa3af05d..HEAD --` over the delta's tool and
guard paths lists the later work; at `78bf586e`, the HEAD this brief was written at, the
commits after `e5f9f245` on the tool, guard, ignore-file and `PERSONAL-DATA.md` paths numbered
21, most of them other items' (the review-by readers, the `ccclose` close-blockers). A later
commit is out of scope except where it changes, undoes or contradicts a line this delta wrote;
attribute every line you judge (`git blame`) and name the later commits you met.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the authors' claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

**The board cut.**

1. Route (a) "proves three things before it writes anything, and falls back to (b) if any
   fails": a multiset over every non-heading line with headings in order; a byte-for-byte
   rebuild with link lines replaced by the files they link; every re-pointed link maps back
   exactly. "`--verify` re-runs it from disk against the last committed copy of the source."
2. "Anything that would make the reading ambiguous fails the proof rather than being guessed
   at": a source line shaped like the tool's link line or marker, an entry not readable as
   `[x]`, a reference-style link whose definition lands in a different file, a link that will
   not map back.
3. Route (b) moves the file whole with `git mv` "so `git log --follow` keeps its history" to a
   `frozen/` subfolder that neither of `board.py`'s planes reads as items.
4. Every Markdown link to the archive, in every tracked `.md` file, records included, is
   re-pointed, "That changes a path and never a word"; both halves of `](` are handled;
   inline links and reference definitions both count.
5. The guards "now know the section": `sizescan`'s integrity gate (`is_archive_path`, by name or
   by a path component), `pathscan`'s records, `coldsweep`'s bar, the spelling and wrap ignores.

**The session retirement (folded from `160/1700`).**

6. Each entry goes "word for word into the session file it links: the one it opens by linking,
   else the only one it links anywhere", after the file's `# ` heading; an entry linking none
   gets a new file named `<date>-<HHMM>-<slug>.md` when it states its time, else
   `<date>-<NN>-<slug>.md`: "the time is never guessed".
7. The proof: a multiset of non-blank lines; no source line shaped like the label or markers;
   every link still has a target and maps back; the outputs rebuild each log byte for byte
   "while every session file that already existed is unchanged but for the placed entries";
   "There is no fallback: where the proof fails, nothing is written."
8. "A session archive cut by the earlier route … still verifies after the index is retired",
   and the old label and comment spellings are still read, so repos already cut still verify.
9. `ccclose` accepts a commit to a kept index as the session record "until 2026-12-04 (the first
   day it is refused)"; `pathscan`, `coldsweep` and `sizescan` keep naming `docs/SESSIONS.md`
   "while a repo not yet swept keeps one".
10. Atelier's run: 340 entries, 295 placed and 45 new files, proof and `--verify` passing; the
    `160/1700` pointer says "302 session files written".

**The field fixes (`010/280`).** 11. A re-point that lengthens a line past the limit, in a tree
file or a placed session file, is listed as `WRAP`, and prose is never re-wrapped; the label and
the README comment fit 85 columns; the board archive and the session logs are found at the root
when `docs/` has none, `docs/` winning when both exist; `board.py` neither lists nor counts a
`[x]` item in section 990.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
live behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** `010/280` item 5 (the `attribscan` record-path decision, the principal's and not
built); the removal of the graces (`010/290`, not yet built); the children's own runs, except
as read-only evidence reported by count; `board.py`'s summary and open-only index (pass
`160/1670`), except the archive-section rule above.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself first. Is a multiset
   plus a byte rebuild the right proof of losslessness for a cut that re-points links, given the
   rebuild maps links back by the tool's own inverse? Is "the session file it links" the right
   test for whose entry it is? Is moving a record's text into a file that already had a session's
   own record a change to a record? Is a 14-day `ccclose` grace the right rollout?
2. **Correctness & quality.** Re-drive every claim on scratch repos: archives with
   reference-style links, duplicate entries, an entry that links two session files or the log
   itself, CRLF and a missing final newline, Unicode headings, a source line already shaped
   like the label, a root and a `docs/` copy both present, a cut followed by an edit to an item
   in section 990 (does `--verify` then fail, as it should, or pass?). Mutate a scratch copy of
   the tool and see which tests catch it.
3. **Completeness / harvest.** Every surface that names `ROADMAP-DONE.md`, `SESSIONS.md` or
   `SESSIONS-ARCHIVE.md` as live (V3), across doctrine, skills, prompts, templates, tools and
   their READMEs; one home for the grace dates and the record lists (V4); the doctrine's read
   order (`CLAUDE.md` step 4 and the child template's) against what the tools now bar.
4. **Security & privacy**, mandatory: at design altitude, whether the cut moves any text across
   a privacy boundary (a record that was barred becoming readable, a file that was ignored by a
   scanner becoming scanned or the reverse, `PERSONAL-DATA.md`'s file list still matching the
   tree); at code altitude, path handling in a tool that writes and `git rm`s files from parsed
   link targets (path traversal, a crafted link writing outside `docs/`, shell-free subprocess
   use), checked against an open catalogue (OWASP ASVS V5 and V12, files and resources). Aim
   `/security-review` at `tools/archivecut.py` and `instruments/ccclose` only from a clean tree,
   as *House rules* says; weigh a clean pass over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at HEAD
`78bf586e`, from the worktree root (the unit lines from `tools/`), under `nice`, with Python
3.14.6 on `PATH`; its results are in the held sibling. The machine was heavily loaded (a load
average above 70 at one point): check `uptime` first, run one heavy process at a time, give
each line a long timeout, and read exit codes explicitly.

```
nice -n 10 python3 tools/archivecut.py --verify; echo "exit=$?"
nice -n 10 python3 tools/archivecut.py --plan; echo "exit=$?"
cd tools && nice -n 10 python3 -m unittest test_archivecut; cd ..
cd tools && nice -n 10 python3 -m unittest test_sizescan; cd ..
cd tools && nice -n 10 python3 -m unittest test_coldsweep; cd ..
cd tools && nice -n 10 python3 -m unittest test_pathscan; cd ..
cd tools && nice -n 10 python3 -m unittest test_board; cd ..
nice -n 10 node --test instruments/ccclose.test.js; echo "exit=$?"
nice -n 10 python3 tools/board.py --check; echo "exit=$?"
```

One line did not pass when the brief-writer ran it: the `ccclose` suite exited 1 with one failing
test that this delta did not write, on a machine so loaded the suite took over 18 minutes. Run it
alone on a quiet machine and judge the result yourself; the observed detail is in the held sibling.

**The measurements** ("218 `[x]` entries under 62 headings", "4,604 non-heading lines", "157
links in 27 files", "63 re-pointed links mapping back", "340 entries (295 placed, 45 new
files)", "302 session files") are claims as of 2026-11-20: re-derive each from the commits by
your own count-only script and say what it is. **The children's dry runs and cuts** ("ten of
twelve board archives would cut and two would move whole", "eleven … cut … and one moved
whole", "fourteen children … would pass", "every child's … `--verify` passed") are live claims
the brief-writer did not run: re-run `archivecut --verify` and `--plan` read-only in child
checkouts on your machine if there are any, reporting counts only, never a child's name or
path; if you cannot, say so with grounds.

## House rules for this run

- **Live systems:** read-only. `archivecut --cut` only in a scratch clone under your scratchpad,
  never in your worktree or a child. A check that needs a write is marked NOT RUN, with why. No
  push, no write to GitHub, no write to any child.
- **Never print a secret** or any personal data, and never print the content of a barred record:
  the cut's proofs are checked by count, hash and line number.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Child repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by
  bare name from `PATH`: use `python3 tools/<x>.py` or `instruments/<x>` from your worktree.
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
on rule 2's barred list, and here it is also part of the delta, to be checked by machine.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/` and `docs/roadmap/990-done-before-the-split/` by
content (count and hash them, never read them), every prior verdict in `docs/reviews/`, every
delta commit's message body, every item under `docs/roadmap/160-doctrine-review-owed/` beyond
its title (both pointers included), and these intent records beyond their first line, since
their notes carry the authors' accounts and measurements:

- `docs/roadmap/010-board-store-migration-per-item-files-mik/220-the-pre-split-archives-sit-outside-the-store.md`
- `docs/roadmap/010-board-store-migration-per-item-files-mik/260-recordmd-still-names-roadmapdone-as-the-archive.md`
- `docs/roadmap/010-board-store-migration-per-item-files-mik/270-session-index-rotation-names-a-retired-archive.md`
- `docs/roadmap/010-board-store-migration-per-item-files-mik/280-archivecut-in-the-field-five-rough-edges.md`
- `docs/roadmap/010-board-store-migration-per-item-files-mik/290-remove-the-retired-session-index-grace-after.md`

The held sibling, `atelier--2026-11-29-1939-archivecut-and-session-log-retirement-cold.deferred.md`,
is kept outside the tree by the orchestrator and released to you once your findings are
committed. The principal's words quoted above are the acceptance test, not deferred material.
The delta's own docstrings, comments, READMEs, man page and changelog entries carry the authors'
account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion (its defaults already bar the session log
and the archive section):

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/220-the-pre-split-archives-sit-outside-the-store.md \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/260-recordmd-still-names-roadmapdone-as-the-archive.md \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/270-session-index-rotation-names-a-retired-archive.md \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/280-archivecut-in-the-field-five-rough-edges.md \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/290-remove-the-retired-session-index-grace-after.md \
  "ROADMAP-DONE|SESSIONS.md|SESSIONS-ARCHIVE|990-done-before-the-split|RETIRED_INDEX"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor
   and the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7 over both halves
   (the board cut and the session retirement), and write your findings, numbered `XC1`, `XC2`,
   …, each with its evidence and a counselled fix, below a divider in this file. Commit them.
   That commit is the point after which deferred material may be read.
3. Phase 2: open the intent records, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed
   at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **PASS**, **PASS-WITH-FINDINGS** or **FAIL**, and record your method beside the
   findings: what you examined, in what order, for which check, each with its exact command or
   file and line and its result, and what you left out and why (`REVIEW.md` § *The lifecycle*).
   The verdict lands on `160/1680`; `160/1700` is already closed as folded. The findings are the
   principal's to decide (rule 3).
