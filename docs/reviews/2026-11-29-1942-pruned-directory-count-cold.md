# Cold review — the shared file walk counts what it prunes, and the scanners warn on it (`160/1860`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1860-rule-4-cold-pass-queued-pruned-directory-count.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4: a change to the walk every
scanner shares and to the tally lines a caller reads as "all read". A check whose green is read
as safe is doctrine by function (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Finding prefix:** none set by the pointer; `WP` (walk, pruned) had no `WP1` under
`docs/reviews/` or `docs/roadmap/` when this brief was written. Take it or another free one and
say so.
**Size of this pass:** medium. Two content commits: about 210 lines changed in
`tools/filewalk.py`, small edits to `report.py`, `secretscan.py`, `leakscan.py` and
`conflictscan.py`, about 460 lines of tests, and README and changelog text.

**Why it earns a review.** The walk decides which files every scanner on it reads, and the new
count is what a reader, or a publish step that refuses on a non-zero count, trusts to tell
"everything was read" from "some files were skipped". The worst failure is **a count that is
wrong in the direction that hides files**: a floor reported as exact, a zero that was never
measured passed off as a measured one, or a path shape nobody tested that drops files uncounted,
so a scan reads green with files unread. The second is a change to **which files are read** in
git mode, which the delta promises it does not make. CI checkouts hold no untracked files, so
the floor only ever sees a zero, and a wrong zero looks the same as a right one.

## Spawn provenance

- **Authors of the work under review:** session `f8dd3843` (`atelier-31`, Opus 5.5,
  principal-opened by `/atelier:work run`) and the Opus worker it dispatched, which wrote the
  plain-tree count (`320/900`); and the queue run of session `4ce066ba` (`atelier-c1`), which
  wrote the git-mode count (`115/560`), per the pointer and intent records. The hand-up was filed
  by a private child's queue run, described here by class only. No authoring session briefs or
  takes this pass.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, which the principal's review drain started on 2026-11-29; the session handed it
  the item numbers and the method and commits what it wrote. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `8a554ca5` and its workers (whoever writes
  a brief does not run it); `f8dd3843`, `4ce066ba`, their workers and everything they started or
  instructed.
- **Contact, disclosed (rule 4):** the worker's only instruction came from `8a554ca5`: its launch
  brief (item numbers, the method, the header shape, landing steps, where the held sibling goes)
  and one later message correcting how this provenance line names the writer. Neither carried
  any framing of the delta. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch brief; `CLAUDE.md`; `docs/method/REVIEW.md` lines 25–315; the review skill's
  `brief.md`; the brief parts of two earlier briefs for house form; the queue pointer `160/1860`
  whole, **which states the pass's two questions**; the intent records `320/900` and `115/560`
  whole, **including their DONE notes and `115/560`'s commitment, worst-failure and
  floor-misses-it lines (the authors' accounts)**; the delta read as `git diff` over
  `tools/filewalk.py` and `tools/report.py` and body-free through `coldsweep --commit` for the
  changelog; commit subjects and stats. It did not open any verdict or a delta commit's message
  body. Its harness also loaded user-level and repo instruction files, which hold private
  context this brief does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

No record the brief-writer read carries a ruling of the principal's on this change. Judge it
against:

- **The hand-up's ask** (summarised, so the reporter's framing stays out of the ask): in the
  plain-tree walk, count the regular files a skip-named prune steps over, and print that count
  in each scanner's suppression tally so a caller can refuse on it; whether a non-zero count
  also warns was left to the house.
- `docs/method/GUARDS.md` and the tally rules the scanners already keep (`tools/report.py`'s
  `suppressed_line` and `coverage_line`, rule (b) of `115/130`: "say so rather than look
  clean"), and REVIEW.md V1: a count may not state more than was measured.
- The filewalk's own guarantees (its module docstring and its `GW` notes): a change to the walk may not
  change what it yields unless it says so.

## What the work is

The pointer names its delta as every commit on `main` after `ddba7cde` up to and including the
commit that lands the pointer (`cfab879a`), on `tools/filewalk.py`, `tools/report.py`,
`tools/secretscan.py`, `tools/leakscan.py`, their tests, `tools/README.md` and `CHANGELOG.md`;
widened on 2026-11-27 by `115/560` to the same paths plus `tools/conflictscan.py` and its test,
up to and including the commit that closes `115/560` (`af5b8e0c`). In that range, the commits
with content on those paths:

- **`6e11c551`** (2026-11-25 UTC) — `tools: count the files the plain-tree walk prunes, and warn
  on them (320/900)`.
- **`e7bcab9c`** (2026-11-27 UTC) — `tools: count the files git mode's skip names drop
  (115/560)`. It also edits the `115/560` item, barred until phase 2.

`cfab879a` and `af5b8e0c` touch only the board. First confirm your tree holds the delta, then
read it body-free:

```
git merge-base --is-ancestor af5b8e0c HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit 6e11c551 --path tools --path CHANGELOG.md
python3 tools/coldsweep.py --root . --commit e7bcab9c --path tools --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). `git diff ddba7cde af5b8e0c -- tools CHANGELOG.md` gives the whole delta at once,
body-free.

**Later commits on the delta paths.** At `78bf586e`, the HEAD this brief was written at,
`git log --oneline af5b8e0c..HEAD -- tools/filewalk.py tools/report.py tools/secretscan.py
tools/leakscan.py tools/conflictscan.py tools/test_filewalk.py tools/test_report.py
tools/test_secretscan.py tools/test_leakscan.py tools/test_conflictscan.py` listed `a08f6f86`,
`365d1782` and `64040380` (other items: the floor's ci plane note, leakscan's "all accepted"
wording, dated line markers). They are out of scope except where they change, undo or
contradict a line this delta wrote (`365d1782` edits leakscan's tally, the obvious place).
Attribute every line you judge (`git blame`) and name the later commits you met.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the authors' claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. In the `os.walk` fallback, a caller passing `PruneCount` gets "the regular files under each
   directory it prunes by skip name" counted, "never opened"; `.git` directories at any depth,
   linked worktrees and initialised submodules (a `.git` file), and symlinked directories are
   not counted ("pruning it hides nothing the walk would have read").
2. `_count_pruned`: "Does not follow directory symlinks … A leaf symlink to a file counts, as
   the walk would have yielded it. An unreadable directory counts as what could be listed: the
   count is a floor, never an inflation."
3. In git mode, "the walk now counts those listed paths the skip names dropped, by the same rule
   as the fallback: a regular file once, a skip-named directory once at its shallowest
   component, a nested clone under a skip name as its regular files; a symlinked parent or a
   linked worktree is still not a skip-named directory". "The set of files yielded is
   unchanged."
4. "Anything git does not list: a gitignored file can never be committed, so it is neither read
   nor counted"; "Tracked files under those names are still read."
5. "The staged (pre-commit) plane never calls this walk: it reads a staged diff, to which skip
   names do not apply, so a staged file under `.vscode/` is read."
6. `PruneCount.git_walks` is informational, "so a zero is always a measured one".
7. The tally ends `N file(s) under a pruned directory`, zero printed; `--json` carries
   `suppressed.files_under_pruned_directory`, "always an integer" since `e7bcab9c`; a non-zero
   count ends the `coverage:` line with a warning; "Exit codes are unchanged"; "Omitted, nothing
   is counted and nothing extra is listed or statted."
8. `conflictscan` "had no count at all, in either walk; it has one now". Other scanners on the
   walk "can take the count without re-implementing it; not wired".
9. The changelog's adopter action: a step that publishes a working tree refuses on a non-zero
   count, "where its untracked files are".

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
live behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the scanners' detection rules themselves; the other scanners on the walk that do
not take the count, except as a completeness question (claim 8); the private child's publish
step, which this repo cannot see.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself first. Is "count, do
   not read" the right answer to "files left unread", against reading them? Is "a gitignored
   file can never be committed" the right test when the caller publishes a working tree rather
   than a commit? Is a warning that never changes the exit code the right strength for a
   publish step's gate, and who, in this repo, actually refuses on it?
2. **Correctness & quality.** Re-drive every claim on throwaway trees, plain and git, never in
   your worktree: nested skip names (`node_modules/x/node_modules`), a skip-named directory that
   is itself a symlink and one with a symlinked parent, an unreadable directory under a skip
   name (does the floor print as exact?), a nested clone and a linked worktree under a skip
   name, an untracked directory git lists as `dir/`, untracked and tracked files mixed under one
   skip name, several roots walked into one tally (double counting), `read_tracked_under_skip`.
   Prove "the set of files yielded is unchanged" by diffing the yielded sets of the walk before
   and after the delta (`git show ddba7cde:tools/filewalk.py` into a scratch module) over the
   same trees.
3. **Completeness / harvest.** Every scanner on the shared walk, wired or not (V3); one home for
   what is and is not counted (V4: module docstring, `walk_files` docstring, `PruneCount`
   docstring, README, changelog); the first changelog entry's `null`/"not counted (git walk)"
   text, superseded two days later, against what the tools print now (V5); tests that stay green
   on a broken count (mutate a scratch copy).
4. **Security & privacy**, mandatory: at design altitude, the publish-a-tree path the hand-up
   came from (a secret under a skip-named directory reaching a public surface while the scan
   reads green) and whether the count closes it; at code altitude, path handling in the counter
   (symlink loops, races between listing and stat, a crafted name containing `/` or newline in
   git's NUL-separated output), checked against an open catalogue (OWASP ASVS V12, files and
   resources; CWE-59, link following). Aim `/security-review` at the delta's Python only from a
   clean tree, as *House rules* says; weigh a clean pass over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at HEAD
`78bf586e`, from `tools/`, under `nice`, with Python 3.14.6 on `PATH`; its results are in the
held sibling. The machine was heavily loaded: check `uptime` first, run one heavy process at a
time with a long timeout, and read exit codes explicitly.

```
cd tools && nice -n 10 python3 -m unittest test_filewalk; cd ..
cd tools && nice -n 10 python3 -m unittest test_report; cd ..
cd tools && nice -n 10 python3 -m unittest test_secretscan; cd ..
cd tools && nice -n 10 python3 -m unittest test_leakscan; cd ..
cd tools && nice -n 10 python3 -m unittest test_conflictscan; cd ..
```

**The live proofs.** Both intent records state a reproduction before the fix and its reversal
after it (a plain tree and a throwaway git repo with a synthetic private-key block and a
documentation-range address under `.vscode/` and under `ctl/`; "2 files opened of 4" and the tally
at zero before; both counted, with the coverage warning, after). Re-drive both, before and after,
in your scratchpad: run `python3 tools/secretscan.py --root <tree>`,
`python3 tools/leakscan.py --root <tree>` and `python3 tools/conflictscan.py --root <tree>` from
your worktree at `ddba7cde` (a scratch checkout) and at HEAD, and record exit codes, the
`suppressed:` and `coverage:` lines and the `--json` value. Use only synthetic, obviously fake
key material, generated in the scratchpad and deleted after. The brief-writer did not run these.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why. No push,
  no write to GitHub, no write to any child.
- **Never print a secret** or any personal data. Probe trees use synthetic material under your
  scratchpad, deleted when you finish; never point a scanner at a real home directory or a
  child.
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
prior verdict in `docs/reviews/`, the delta commits' message bodies, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer included), and
these intent records beyond their first line, since their notes carry the authors' accounts and
reproductions:

- `docs/roadmap/320-child-filed-findings-via-pointing-up/900-hand-up-scanner-walk-prunes-directories-uncounted.md`
- `docs/roadmap/115-guardrail-architecture-mike-commissioned/560-git-mode-skips-untracked-files-under-skip-named-dirs-uncounted.md`

The held sibling, `atelier--2026-11-29-1942-pruned-directory-count-cold.deferred.md`, is kept
outside the tree by the orchestrator and released to you once your findings are committed. The
delta's own docstrings, comments, README and changelog lines carry the authors' account of why;
they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/900-hand-up-scanner-walk-prunes-directories-uncounted.md \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/560-git-mode-skips-untracked-files-under-skip-named-dirs-uncounted.md \
  "PruneCount|pruned=|walk_files\(|files_under_pruned_directory|SKIP_DIR_NAMES"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor
   and the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered with your prefix, each with its evidence and a counselled fix, below a
   divider in this file. Commit them. That commit is the point after which deferred material
   may be read.
3. Phase 2: open the intent records, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed
   at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **PASS**, **PASS-WITH-FINDINGS** or **FAIL**, and record your method beside the
   findings: what you examined, in what order, for which check, each with its exact command or
   file and line and its result, and what you left out and why (`REVIEW.md` § *The lifecycle*).
   The findings are the principal's to decide (rule 3).
