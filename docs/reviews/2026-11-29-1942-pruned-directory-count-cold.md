# Cold review — the shared file walk counts what it prunes, and the scanners warn on it (`160/1860`)

**Status: REVIEWED 2026-12-27 UTC — final verdict: Not ready to use (1 MAJOR, 6 MINOR,
2 NIT; WP1 to WP9).** Act 1 (findings) and act 2 (reconcile, final verdict) are below the
divider. The findings are the principal's to decide (rule 3); nothing has been applied. The held
sibling and the reviewer's log are folded below the verdict by the orchestrator; act 1 committed
as `c87851f0`.
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated; run in the principal's weekly drain ordered 2026-12-28 NZDT.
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
outside the tree by the orchestrator and released to you once your findings are committed.
(Pass run: it is now folded verbatim below the verdict, under *Deferred sibling, folded below
the verdict*.) The delta's own docstrings, comments, README and changelog lines carry the
authors' account of why; they are the delta, and reading the delta is never barred.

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

---

# Verdict (reviewer) — act 1, provisional

Written 2026-12-27T16:50Z by the cold reviewer, before the held sibling, the intent records, the
delta commits' message bodies or any prior verdict was opened. Act 2 (the reconcile) follows below
once the orchestrator releases the sibling.

## Provisional verdict

**Not ready to use** as the publish gate the changelog offers, for the one MAJOR below (`WP1`).
**Sound** as a count of exactly what it names: the count was right on every ordinary shape I
built, the set of files read did not change, and exit codes did not change. In the words this
brief asked for, written before 2026-12-13: FAIL, on one MAJOR.

**Tally:** 1 MAJOR · 6 MINOR · 2 NIT. Prefix `WP`, free when taken (the only file under
`docs/reviews/` or `docs/roadmap/` naming a `WP<n>` id was this brief).

The findings are the principal's to decide (rule 3). Nothing was applied by this pass.

## Provenance (rule 4, V7)

- **Reviewer:** a fresh session started for this pass alone. Exact model found running:
  `claude-fable-5-2` (Fable 5.2). Review tier: Fable, checked at selection by the drain; the
  model I found matches the tier I was told.
- **Spawned by:** headless per-pass orchestrator session `415900f1` (Opus 5.5, off-tier), started
  for this pass by drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. The orchestrator holds
  the context partition and commits the records. It formed no finding and wrote no severity: its
  whole direction to me is quoted below so a reader can check that.
- **Barred-set choice (the orchestrator's, as told to me):** the brief's barred set, namely the
  brief-writer `8a554ca5` and its workers, and the authoring sessions `f8dd3843` and `4ce066ba`,
  their workers and everything they started or instructed. Neither the orchestrator nor the
  drain session is any of these, and neither was started or instructed by one of them.
- **Approval:** the principal approved this pass as part of the weekly review drain on Mon
  2026-12-28 ~00:10 NZDT (typing the review run command with no further words, his standing form
  for ordering the weekly drain), as the orchestrator told me.
- **Contact:** none from any author or brief-writer session. The only messages I received are the
  spawn prompt below and, in act 2, the release message.
- **Worktree:** `<WORKTREE>`, detached at `8ddc6730`, read-only to me except this file.
- **Placeholders:** this repo is public, so the orchestrator's messages are quoted with each
  absolute path replaced by a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`, `<SCRATCHPAD>`,
  `<HELD_COPY>`). That replacement was done, and the lines were re-flowed to this file's width;
  no other word was changed.

### The spawn prompt, verbatim

> You are the cold reviewer for one rule-4 review pass in the atelier repo.
>
> WHO YOU ARE AND WHAT YOU REVIEW
> - Item: `atelier:160/1860` (board file
>   `docs/roadmap/160-doctrine-review-owed/1860-rule-4-cold-pass-queued-pruned-directory-count.md`
>   — read its title only; the brief bars the rest until act 2).
> - Worktree (your review worktree, read-only to you except for the brief file): "<WORKTREE>".
>   Use absolute paths and `git -C "<worktree>"` everywhere; never `cd`. Paths may contain
>   spaces: double-quote every path in a shell command.
> - Brief: "<WORKTREE>/docs/reviews/2026-11-29-1942-pruned-directory-count-cold.md". Read it in
>   full first and follow it, with `docs/method/REVIEW.md` for the verdict shape. The brief's run
>   constraints, house rules, deferred-reading bars and process all bind you.
> - Your scratchpad for throwaway probe trees: make a fresh directory of your own under
>   "<SCRATCHPAD>/reviewer" and delete probe material when done.
>
> START-UP READING
> - Skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read
>   order says: the session log is on REVIEW.md rule 2's barred list, and the brief says so too.
>
> PROVENANCE (put this in the verdict's provenance)
> - Review tier: Fable, checked at selection by the drain.
> - You were spawned by headless per-pass orchestrator session 415900f1 (Opus 5.5, off-tier),
>   which was started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The
>   orchestrator holds the context partition, commits the records, forms no finding and writes
>   no severity.
> - Barred-set choice: the brief's barred set — the brief-writer `8a554ca5` and its workers; the
>   authoring sessions `f8dd3843` and `4ce066ba`, their workers and everything they started or
>   instructed. Neither the orchestrator nor the drain session is any of these, and neither was
>   started or instructed by one of them.
> - The principal approved this pass as part of the weekly review drain on Mon 2026-12-28 ~00:10
>   NZDT (typing the review run command with no further words, his standing form for ordering
>   the weekly drain).
> - Put in the verdict's provenance what the orchestrator told you: this spawn prompt, the
>   barred-set choice above, the act-2 release message and any resume message, verbatim or as an
>   attached section (REVIEW.md rule 4), so a reader can check the orchestrator formed no
>   finding. This repo is PUBLIC: quote those messages with each absolute path replaced by a
>   named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`, `<HELD_COPY>`, `<SCRATCHPAD>`), and say in
>   the verdict that this was done.
>
> THE MODEL YOU RUN AS
> - State in the verdict's provenance the exact model you find yourself running as. If it is not
>   Fable (the review tier you were told), stop at once, review nothing, and say so in your
>   reply to the orchestrator.
>
> THE PARTITION
> - The brief's held-back sibling was removed from the tree on purpose. Never look for it in git
>   history, other checkouts, scratchpads or temp directories. It will be released to you by
>   message after act 1 is committed.
>
> THE REVIEW LOG
> - A review earns trust only if its method can be checked, so keep a running log at
>   "<REVIEW_LOG>" (one path per pass, outside the repo, so it survives a reboot). Record: each
>   check and its result, with the exact command or file and line; each candidate finding with
>   its evidence and the criterion that decides it; each point checked and not raised. Enough
>   for a third party to re-run the method and reach the same verdict. No secrets or live
>   captures in it. Keep its wording to checks and evidence.
> - It starts fresh: there is no log at that path now. Create the file and append as you go.
> - Private while running, open once done: until act 2 is saved, no other session reads, edits
>   or comments on the log or steers the review, except on the principal's order or to stop
>   harm. At the fold the orchestrator appends it verbatim to the review under "Review log
>   (reviewer, verbatim; private while the pass ran, opened at the fold)" and deletes the file.
>   If you are ever revived, read your own log first.
>
> WHAT YOU MAY WRITE
> - The review log, and otherwise only the brief file: act 1 below a `---` divider, an updated
>   Status line, keeping the file's own column width (≤ 100 columns), absolute ISO dates from
>   `date -u`, NZ English.
>
> LIVE SYSTEMS
> - Read-only reads only, as the review needs them. A verb of unsure effect counts as a write.
>   No live write of any kind (no push, no GitHub write, no write to any child repo): a check
>   that needs one is marked NOT RUN, with the reason. Allowlist fields before printing anything
>   from a provider read, because such reads can carry credentials, and leave no captures in
>   scratch.
>
> LOAD
> - Several review passes run at once on this machine. Run any test suite under `nice -n 10`,
>   one suite at a time, single process (no parallel runners), foreground with a long timeout;
>   check `uptime` first. Prefer the targeted tests a finding needs over the whole suite, while
>   still running every re-run line the brief names.
>
> THE WHOLE REVIEW
> - Every part the brief and REVIEW.md ask for is done in full, in both acts: each file read
>   whole where the brief says to read it, each re-run line run, each live proof re-driven
>   before and after. No part is skipped, sampled or cut short to finish sooner. A part that
>   truly cannot be done is named NOT DONE, with the reason, beside the verdict, never left for
>   a reader to infer.
>
> WHAT YOU MUST NOT DO
> - Commit or push (the orchestrator commits). Open GUI apps. Print a secret (use only
>   synthetic, obviously fake key material, generated in your scratchpad and deleted after).
>   Write to a live system. Edit any repo file other than the brief.
>
> PUBLIC REPO
> - Refer to orchestrators by session id only. Never write a private repo's name or path, an
>   estate fact, or a home-directory path into the brief file (use placeholders, as above).
>
> HOW TO FINISH
> - Act 1: when your phase-1 findings, method record and provisional verdict are written below
>   the divider in the brief file and the Status line is updated, reply to the orchestrator
>   with: the verdict, the tally (counts by severity), the brief path, and the exact words "ACT
>   1 SAVED". Then wait: the orchestrator commits act 1 and sends you a release message naming
>   the held sibling's path.
> - Act 2: after release, open the barred intent records and the released sibling, reconcile
>   per the brief's process step 3 (for each seeded question, whether your findings already
>   answer it; add any finding formed at reconcile, marked so), finalise the verdict and the
>   method record in the brief file, and reply ending with "ACT 2 SAVED". Do not fold the
>   sibling's text into the file yourself — the orchestrator folds it verbatim below the
>   verdict.

## Scope as reviewed

- **Delta:** `6e11c551` and `e7bcab9c`, read body-free through `coldsweep --commit` (both whole),
  and `tools/filewalk.py` read whole at HEAD. `git merge-base --is-ancestor af5b8e0c HEAD` gave
  exit 0. HEAD pinned at `8ddc6730`.
- **Later commits met.** The brief listed three; at my HEAD about 85 commits after `af5b8e0c`
  touch the delta's paths. Every line I judge was blamed. `tools/filewalk.py`'s counting code
  and its docstrings are still the delta's (`6e11c551`, `e7bcab9c`), bar one later line
  (`5cbbc79a`, the git environment, not judged). `tools/README.md` 3769–3786 is the delta's.
  Later commits that bear on a finding: `ba7cb05a` (2026-12-15, `320/140`) moved the pruned part
  off the end of `secretscan`'s line (`WP5`); `365d1782`, `2e5e9963` and the `020/040` series
  added the "accepted" verdict wording around the tally and changed none of the delta's counts.
- **Not opened in act 1:** `docs/sessions/`, every prior verdict, the two intent records beyond
  their first line, the pointer beyond its title, the delta commits' message bodies, the held
  sibling. Two sweeps printed single matched lines from unbarred board items (`020/040`,
  `020/160`, `110/110`, `115/080`, `115/250`); none gave an account of this delta. No
  `--include-barred` sweep was run.

## Load-bearing assumptions, named before probing (lens 1)

Written to the review log before the first probe ran:

- **LA1.** "Files under a skip-named directory" is the class of unread file a caller needs
  counted, so a zero lets a caller conclude the tree was read. **False** (`WP1`).
- **LA2.** "A gitignored file can never be committed" is the right exclusion for a caller that
  publishes a working tree rather than a commit. **False** (`WP1`).
- **LA3.** The number printed is exact, or where it is a floor the output says so. **False for
  an unreadable directory** (`WP2`).
- **LA4.** Counting does not change which files are yielded. **Held** on every shape.
- **LA5.** The git-mode count follows the same rule as the fallback, so one tree gives one count
  in both walks. **Held on ordinary shapes; fails on `.git`-file checkouts** (`WP3`).
- **LA6.** One counter summed over several roots counts each unread file once. **False for
  overlapping targets**, in the inflating direction (`WP8`).
- **LA7.** A warning that never changes the exit code is strong enough, and something refuses
  on the count. **The strength matches the house rule; nothing in this repo refuses on it** (not
  raised, see *Checked and not raised*).
- **LA8.** The three wired scanners are the ones where an unread file matters. **Held.**
- **LA9.** The tests would red if the count were wrong in the hiding direction. **Mostly; four
  hiding-direction mutants survive** (`WP4`).

## Findings

Each carries its evidence, the criterion that decides it, a counselled fix, and my reading of its
class under *When a finding is fixed before use* (the decision names the class; this is counsel).
Probe names (`P3`, `T5b`, `M8`) refer to the method record and the review log.

### WP1 — MAJOR — a zero does not mean the tree was read, and the changelog offers it as the gate

**What.** The count covers one of the ways the walk leaves files unread. Two others still drop
files with nothing said, and the tally does not say which walk ran:

1. **Gitignored files, in git mode.** Neither read nor counted, by design
   (`tools/filewalk.py` 128–130). The reason given, "a gitignored file can never be committed",
   is a commit-plane reason. The caller the changelog entries name is a step that publishes a
   tree ("a plain tree", `CHANGELOG.md` 1683; "a working tree", 1582–1583), and a tree
   publisher (a sync, an archive, an upload of the directory) carries ignored files. They are
   also the files most likely to hold a secret, and the skip-named directories themselves are
   commonly ignored: this repo's own `.gitignore` ignores five of the nine non-`.git` skip
   names.
2. **A directory holding a `.git` file** (a linked worktree, an initialised submodule, or any
   directory with a file of that name), **in both walks.** Pruned whole, unread, and
   deliberately left out of the count (`tools/filewalk.py` 126–127).

**Evidence (re-drivable).**
- `P3`: a git repo whose `.gitignore` lists `.vscode/` and `.env`, with a synthetic private-key
  block in `.vscode/notes.txt` and in `.env`. `secretscan`, `leakscan` and `conflictscan` at
  HEAD each exit 0, print `✓ … clean`, `0 file(s) under a pruned directory`, a `coverage:` line
  with no warning, and `--json` gives `files_under_pruned_directory: 0`, `clean: true`,
  `verdict: "clean"`. The same files as a plain tree (`P3b`): `secretscan` and `leakscan` exit 1
  on `.env`, and count 2 with the warning.
- `P8`: a plain tree with `vendor/lib/.git` (a file) and a synthetic key in
  `vendor/lib/config.txt`. `secretscan` and `leakscan` exit 0, `clean`, `0 file(s) under a
  pruned directory`, no warning. The same in a git tree (`P8g`).
- `T10`: at the walk, ignored files under and outside a skip name give `files=0`. `T23`: two
  ignored files under `.vscode/` go uncounted beside one that is counted.
- No scanner prints `filewalk.LAST_MODE`, so the output of a git-mode run and a plain run look
  alike. The first commit's `not counted (git walk)` text was the one place a reader could tell;
  the second removed it.
- This worktree: the floor's three boundary scanners print `0 file(s) under a pruned directory`
  while 17 ignored files sit unread under `tools/`.

**Criterion.** GUARDS.md, *Fail noisy, then subtract*: a guard "says so rather than looking
clean"; the brief's acceptance test; and the delta's own claim 9, which hands the count to a tree
publisher as the thing to refuse on. The docs do say, in the same entry and in the README, that
ignored files are not counted, so this is not a hidden behaviour. It is a design gap: the second
commit set out to serve a tree publisher in a git checkout, and there it counts the files `git
status` already shows and stays silent on the ones nothing shows.

**Counselled fix.** In order of cost:
- (a) Say it where the caller reads it. Reword the adopter action and the README bullet: a zero
  covers skip-named directories only; in a git checkout ignored files, and in any tree a
  directory holding a `.git` file, are unread and uncounted; a step that publishes a working
  tree scans a plain export of exactly what it publishes, or publishes only what git lists.
- (b) Count the other prunes when a counter is passed, each as its own tally part and JSON key,
  each with the coverage warning: files under a `.git`-file directory (`_count_pruned` already
  does that listing), and in git mode the ignored entries from one extra
  `git ls-files --others --ignored --exclude-standard --directory` (entries, no descent, so the
  cost `110/110` removed does not come back).
- (c) Print which walk ran on the `coverage:` line.

**Security marks (lens 4).** Severity MAJOR. Recurrence-prevention step: one table-driven test
that, for every way the walk leaves a file unread, asserts either a count or a named
"not counted" part in the tally, so a prune cannot be added or kept silent again. Route: these
are documented limits (`tools/README.md` says ignored files and `.git`-file directories are not
read), so `SECURITY.md` puts them outside its private-disclosure path; nothing here is new to a
reader of the README.

**Class (counsel).** An issue: the green, zero-count run over an unread key file is shown by
command. Of the *silent* kind, and its harm is a publication, which is irreversible. It bites
only a caller that publishes a working tree; the floor's own planes guard commits, where both
exclusions are sound.

### WP2 — MINOR — an unreadable directory makes the count a floor, printed as exact

**What.** `_count_pruned` swallows `OSError` (`tools/filewalk.py` 217–220) and its docstring
says so: "the count is a floor, never an inflation". The tally prints the floor as a plain
number, and when the skip-named directory itself cannot be listed the number is zero with no
warning. Claim 6, "a zero is always a measured one", does not hold there.

**Evidence.** `T5`: `.vscode/open.txt` plus an unreadable `.vscode/locked/` holding two files
gives `files=1` in both walks (true unread 3). `T5b`/`P4`: `.vscode/` unreadable with two
synthetic key files: all three scanners exit 0, `clean`, `0 file(s) under a pruned directory`,
no warning; the fallback recorded `dirs=1` and nothing prints it. In git mode `git ls-files`
exits 0 and writes `warning: could not open directory '…': Permission denied`; the walk reads
git's stderr only on a non-zero exit (`tools/filewalk.py` 405–413), so the warning is dropped.
No test builds an unreadable directory (`M17` survives).

**Criterion.** REVIEW.md V1, as the brief puts it: a count may not state more than was measured.

**Counselled fix.** Count the directories that could not be listed on the `PruneCount`; print
`at least N` and fire the coverage warning whenever that count is non-zero, at `N = 0` too; add
the test (skipped when run as root). The ordinary walk has the same blind spot for a directory
that is not skip-named (pre-delta lines, `os.walk` with no `onerror`, and the dropped git
warning): outside this delta, worth its own board item.

**Class (counsel).** An issue, shown by command; of the *silent* kind. Narrow: it needs a scan
user who cannot list a directory the publisher can.

### WP3 — MINOR — "a linked worktree is not counted" fails under a skip name, differently per walk

**What.** Claims 1 and 3 and the README ("linked worktrees … excepted") say a `.git`-file
checkout is not counted, and that git mode counts "by the same rule as the fallback". Both hold
for a skip-named directory *inside* such a checkout. Neither holds for a checkout *under or at*
a skip name:

| Shape | Plain walk | Git walk |
| --- | --- | --- |
| real `git worktree add node_modules/wt` (`A`) | counted, 3 | counted, 3 |
| `node_modules/wt/` with the tests' fake `.git` file (`T7a`) | counted, 2 | 0 |
| `.vscode/` itself holding a `.git` file (`T7b`, `D`) | counted, 2 | 0 |

Each count includes the `.git` file itself as a regular file. The cause: `_count_pruned` skips
`.git` directories and has no check for a `.git` file; `_os_walk` counts a skip-named directory
without the `.git`-file test that `_git_walk` applies at 395; and git lists a real linked
worktree as one directory entry, which `note_pruned` counts whole.

**Criterion.** V5 (the work agrees with itself) and the tally's own contract that two runs
compare. The direction is inflation, so nothing is hidden; but "what the walk would have read"
is over-stated, and the same tree gives different numbers in the two walks.

**Counselled fix.** Decide the rule once. I counsel counting them (for a tree publisher they are
unread files, which also serves `WP1`), under their own part; make both walks agree; never count
the `.git` file itself; test with a real `git worktree add`, since the fake fixture takes a
different path through git's listing.

**Class (counsel).** An issue (shown), not of a fixed-before-use kind.

### WP4 — MINOR — the tests stay green on four mutants that hide files from the count

**Evidence.** On a scratch copy of HEAD's `tools/`, one change at a time, running
`test_filewalk`, the three scanners' pruned-count test classes and `test_report`'s two line
classes. Killed: ten mutants (no descent, `.git` descent, symlinked skip directory, top-level
only, no root dedupe, symlinked parent counted, nested clone counts zero, nested clone's own
skip directories, warning threshold, deep untracked file). **Survived, hiding direction:**
- `M1`: a leaf symlink to a file under a pruned directory is no longer counted (claim 2 says it
  counts; no test builds one).
- `M8`: in git mode a skip-named directory that is itself a nested clone is no longer counted.
- `M17`: the unreadable-directory handling (see `WP2`).
- `M21`: the fallback taken inside a git tree (`os.walk:root-ignored`, `os.walk:git-failed`)
  gets no counter.

Survived in the inflating direction or on the unprinted `dirs` field only: `M12`, `M18`, `M19`.

**Criterion.** A test that cannot red on the failure the review names verifies nothing
(REVIEW.md, scope: test code is reviewed on the same footing). The code is right at HEAD on the
three I could probe (`T11`, `F`, `T25`); nothing holds it there.

**Counselled fix.** Four small tests, one per survivor.

**Class (counsel).** A risk: no wrong count at HEAD.

### WP5 — MINOR — the pruned part is no longer the last part of `secretscan`'s line

**What.** `tools/README.md` 3774 (the delta's line) says the three scanners print the count "as
the last part of their `suppressed:` line", and `CHANGELOG.md` 1575 says the line "ends" with
it. At HEAD `secretscan` prints `… · N file(s) under a pruned directory · 0 by vouched value`
(`tools/secretscan.py` 343–344, blamed to `ba7cb05a`, 2026-12-15, `320/140`). `leakscan` and
`conflictscan` still end with it.

**Why it matters.** The changelog tells an adopter to refuse on this number. A caller that took
"ends" at its word and anchors a text match on the end of the line now matches nothing on
`secretscan`, and a match that finds nothing is easily read as zero.

**Criterion.** V5; and the brief's rule for later commits: in scope where one contradicts a line
this delta wrote.

**Counselled fix.** Say "a part of", name `--json`'s `suppressed.files_under_pruned_directory`
as the thing to refuse on, and drop "last". The line's own contract is "new mechanisms append"
(`tools/secretscan.py`, `Tally.summary`), so position was never safe to promise.

**Class (counsel).** An issue in the docs (shown at HEAD); whether any caller parses by position
is not known to me.

### WP6 — MINOR — the count names no directory, so a caller cannot tell editor settings from litter

**What.** The tally gives one number. `PruneCount.dirs` is collected and tested and no renderer
reads it; no path or skip name is printed, in text or `--json`. In a plain tree the skip set
includes `__pycache__`, `.pytest_cache`, `node_modules` and virtual environments, so any tree
that has been worked in is non-zero: `P9` (only `__pycache__/` and `.pytest_cache/` litter)
counts 2 with the warning, and a plain walk of this review worktree counts 17. A publish step
that "refuses on a non-zero count" therefore refuses on litter and on `.vscode/launch.json`
alike, and the output does not say which it met.

**Criterion.** GUARDS.md, *Fail noisy, then subtract*: a guard "keeps the suppressed set
retrievable, so the question 'what is this repo currently not looking at' has an answer that
does not require reading every file". A gate that fires on the normal state and cannot be
narrowed gets switched off.

**Counselled fix.** A breakdown line under the tally, as the allow-marker breakdown already
gives (`.vscode×2, __pycache__×15`), and the pruned roots with their counts in `--json`,
capped. Separately, for the three boundary guards, weigh reading `.vscode/` and `.idea/` in the
fallback instead of counting them: they are small, hand-written, and a known home for
credentials, which is the reasoning GW1 already applies to them when tracked.

**Class (counsel).** A risk.

### WP7 — MINOR — the by-hand scan skill does not carry a coverage warning (V3)

**What.** `skills/repo/scan.md` tells a session how to report each scanner's result and lists
four states: clean, all accepted, advisory, or the findings (lines 36–39). A coverage warning is
none of them. A session following it reports `secretscan: clean` over a run whose `coverage:`
line said files were not read. The delta added that warning and did not sweep the one place in
this repo where a session is told how to relay a scan. (The older "scanned nothing" warning is
missing there too; that part predates the delta.)

**Criterion.** V3, a changed rule is swept to every mirror site, skills named.

**Counselled fix.** One clause in the skill: relay any `⚠️` on a `coverage:` line, and say what
was not read.

**Class (counsel).** A risk: I did not run a session through the skill.

### WP8 — NIT — overlapping targets count the same files twice

`P6`: `secretscan --root <tree> <tree> <tree>/sub` with two files under `sub/.vscode/` prints 4
(`T16` at the walk: 5 for a true 3, both walks). The walk also yields the overlapping files
twice, as it did before the delta, so the count is consistent with the read; the direction is
inflation. The `PruneCount` docstring says "summed over every `walk_files` call". Counsel: say
so in the README, or key the sum on the resolved pruned root.

### WP9 — NIT — the homes for "what is not counted" disagree in small ways (V4)

- The module docstring's *Not counted* list (`tools/filewalk.py` 122–130) has no line for a
  symlinked directory; the README's list has it and lacks the gitignored line, which it gives
  three sentences later.
- `PruneCount`'s docstring still opens "What the `os.walk` fallback stepped over", and the
  README bullet is still headed "What the `os.walk` fallback prunes", though git mode has
  counted since `e7bcab9c`.
- The floor behaviour for an unreadable directory is stated only in `_count_pruned`'s
  docstring; overlapping targets are stated nowhere.

Counsel: keep the list in the module docstring, which `walk_files` already points at, and have
the README point there.

## The delta's nine claims, each re-driven

1. **The fallback counts regular files under a skip-named prune, never opened; `.git` directories,
   `.git`-file checkouts and symlinked directories are not counted.** Holds for the count, for
   `.git` directories (`T6`, `M3` killed), for symlinked directories (`T3`, `T4`), and for "never
   opened" (no `open` on any count path; a FIFO under `.vscode/` neither blocks nor counts, `T17`).
   Fails for a `.git`-file checkout under or at a skip name (`WP3`).
2. **`_count_pruned`: no directory symlinks followed; a leaf symlink to a file counts; an unreadable
   directory makes a floor.** Holds as behaviour (`T4`, `T11`, `T5`). The floor is printed as exact
   (`WP2`); the leaf-symlink rule is untested (`WP4`).
3. **Git mode counts by the same rule; the yielded set is unchanged.** Yielded set: unchanged on all
   88 rows, before the delta against after, with and without a counter. Same rule: holds on
   the ordinary shapes, fails on the `WP3` shapes and on `T5b`'s `dirs`.
4. **Ignored files neither read nor counted; tracked files under a skip name still read.** Both hold
   as behaviour (`T9`, `T10`, `T23`, `P3`). The reason given is the wrong test for the caller named
   (`WP1`).
5. **The staged plane never calls the walk.** Holds (`P5`: a staged key and conflict under
   `.vscode/` block all three scanners).
6. **`git_walks` is informational, so a zero is always measured.** No renderer reads `git_walks`.
   "Always measured" fails for an unreadable directory (`WP2`), and a zero is measured only for what
   it names (`WP1`).
7. **Tally part, zero printed; JSON key always an integer; warning on non-zero; exit codes
   unchanged; nothing extra done without a counter.** Hold (`P1`, `P2`, and the same trees at
   `ddba7cde` and at `6e11c551`). Exit codes were 1/1/1 before and after, and a
   clean tree with a non-zero count still exits 0 (`P9`). "Ends" no
   longer holds on `secretscan` (`WP5`). Without a counter every count path sits behind `if pruned
   is not None`.
8. **`conflictscan` had no count and has one; the other scanners are not wired.** Holds: absent at
   `ddba7cde` and at `6e11c551`, present at HEAD. Twelve other callers of `walk_files` pass no
   counter, as the README says.
9. **Adopter action: a step that publishes a working tree refuses on a non-zero count.** The count
   reaches such a step in both walks. A zero does not license the publish (`WP1`); a non-zero does
   not say where (`WP6`).

The two recorded live proofs, as the brief summarises them, reproduce: before the first commit,
two files opened of four and no pruned part, in a plain tree and in a git repo; after the first,
counted and warned in the plain tree and `not counted (git walk)` with JSON `null` in git; at
HEAD, counted and warned in both, exit codes unchanged throughout.

## The four lenses

1. **Approach and assumptions.** Counting, not reading, is the right answer for dependency and
   cache directories, where reading costs the walk `110/110` removed and floods the result. It
   is a weaker answer for `.vscode/` and `.idea/` (`WP6`). "Can never be committed" is the wrong
   test for a tree publisher (`WP1`). A warning that never changes the exit code is what
   GUARDS.md prescribes for coverage, and it is what the hand-up asked for.
2. **Correctness and quality.** The count is right, and equal in both walks, on nested skip
   names, symlinks either side of a skip name, nested clones, mixed tracked and untracked files,
   awkward names (newline, tab, space, non-ASCII, leading dashes), a FIFO, a tracked-then-deleted
   file, a gitignored root and a skip-named base. It is wrong or unstated on an unreadable
   directory (`WP2`), a `.git`-file checkout under a skip name (`WP3`) and overlapping targets
   (`WP8`).
3. **Completeness.** The three wired scanners are the three boundary guards that also pass
   `read_tracked_under_skip=True`; the rest are prose, link, size and licence checks whose skip
   contract the walk's docstring already defends, and the README says they are not wired. One
   mirror site was missed (`WP7`), the homes drift a little (`WP9`), a later commit broke "last
   part" (`WP5`), and the tests have four holes (`WP4`).
4. **Security and privacy.** Design altitude: `WP1`, `WP2`. Code altitude, read by hand against
   OWASP ASVS V12 (files and resources) and CWE-59 (link following): the counter opens no file,
   follows no directory symlink, prints no file name, and takes its paths only from `os.scandir`
   and git's NUL-separated listing, so a crafted name (newline, leading dash, `/` cannot occur)
   reaches neither a shell nor the output (`T12`). A directory swapped for a symlink between
   git's listing and the count can inflate a number and nothing else. A deep or wide pruned tree
   costs a listing: 20,000 files took 0.06 s in the fallback and 0.8 s in git mode, with an
   explicit stack, no recursion. Privacy: the counter reads directory entries only. No finding at
   code altitude.

## The standing checklist

- **V1** — `WP2` (a floor printed as exact), `WP1` (a zero read as more than it measured).
- **V2** — both recorded proofs re-driven before and after, at three revisions; they reproduce.
  The brief's five re-run lines all exit 0 at HEAD (`test_filewalk` 48 tests, `test_report` 114,
  `test_secretscan` 345; `test_leakscan` and `test_conflictscan` by exit code). The floor's ci
  plane exits 0 on this worktree.
- **V3** — `WP7`. The other mirror sites were swept by `coldsweep`: no child template, skill or
  method doc states the tally's parts.
- **V4** — `WP9`.
- **V5** — `WP3`, `WP5`. The first changelog entry's `null` and `not counted (git walk)` text is
  history, superseded in so many words by the entry above it; the tools print neither. The
  cross-reference in `walk_files` ("see the module docstring for what is and is not counted")
  reaches that list.
- **V6** — lens 4 above. `/security-review`: **NOT RUN**, discharged on grounds. It reads the
  session's pending diff; this delta landed in November, my worktree was clean, and my session
  cannot be re-rooted onto a scratch clone holding the diff as pending. The code-altitude read
  was done by hand instead.
- **V7** — provenance stated in the brief and above.

## Checked and not raised

- **The yielded set.** Unchanged, as claimed.
- **Warn, never fail.** GUARDS.md says the coverage count "never changes an exit status", and
  the hand-up asked for a count "so a caller can refuse on it". No tool, hook, template or skill
  in this repo refuses on it (two sweeps, no consumer). This repo publishes commits, not working
  trees, so it has no step that should; the caller is an adopter's.
- **`--json` shape.** The count sits under `suppressed` beside `clean: true`, and the `coverage`
  object has no twin of the warning. The hand-up asked for the suppression tally, and `020/040`
  decided that a coverage gap does not make a run "accepted". A consumer must read the one key.
- **The staged plane prints `0`** although no walk ran there: true as written, nothing was
  pruned.
- **Unwired scanners.** Honestly described; see lens 3.
- **`iter_files` in `secretscan` and `leakscan`.** Two mutants there survive, but nothing in
  production calls those helpers.
- **Cost.** As documented: a listing in the fallback, a stat per dropped path in git mode,
  nothing without a counter.

## Method record

In order. Every command, with its output, is in the review log the orchestrator folds in below;
this is the index.

1. Read this brief whole, then `docs/method/REVIEW.md` whole. Session log skipped.
2. `merge-base --is-ancestor` (exit 0); HEAD pinned; both delta commits read through
   `coldsweep --commit`; later commits listed; `tools/filewalk.py` read whole.
3. Assumptions LA1–LA9 written to the log.
4. The five re-run lines, one at a time under `nice -n 10`, from `tools/` (through a wrapper
   that sets the working directory, since `cd` was barred to me). All exit 0.
5. The brief's `coldsweep` line, and a second for consumers and mirror sites.
6. Scratch copies of `tools/` at `ddba7cde`, `6e11c551`, `af5b8e0c` and HEAD by `git archive`.
7. `probe_walk.py`: 21 tree shapes, plain and git, both settings of `read_tracked_under_skip`,
   five yields compared per row (88 rows), counts recorded.
8. `probe2.py`, `probe4.py`: real linked worktrees and `--separate-git-dir` checkouts, git's
   handling of an unreadable directory, a skip-named nested clone, the cost of counting.
9. `probe3.py`, `probe5.py`, `probe6.py`: the live proofs at the CLI at three revisions, and the
   `WP1`, `WP2`, `WP6`, `WP8` demonstrations.
10. `mutate.py`: 19 mutants on a scratch copy.
11. The floor's ci plane on this worktree (exit 0); `tools/checklist.py` for this brief.
12. Blame for every judged line; README, changelog, GUARDS.md, `SECURITY.md` and
    `skills/repo/scan.md` read at the places cited.

**Left out, and why.**
- `/security-review`: NOT RUN, grounds under V6.
- The private child's publish step: a non-goal; this repo cannot see it.
- A sparse checkout, unmerged index entries and a submodule added with `git submodule add`:
  not built. The `.git`-file shapes I did build take the same path through the walk.
- The whole test suite: not run, by the load rule; the five named suites and the targeted
  classes were.
- No live system was written or read beyond this worktree and my scratch trees. All probe trees
  were removed by the scripts that made them.

---

# Verdict (reviewer) — act 2, final

Written 2026-12-27T17:00Z, after act 1 was committed (`c87851f0`, this file only) and the
orchestrator released the held sibling. Act 1 above stands as written; this act reconciles it and
closes the verdict.

## Final verdict

**Not ready to use** as the publish gate the changelog offers, for one MAJOR (`WP1`). **Sound**
as a count of what it names, and it meets the hand-up's ask in full. In this brief's older
words: FAIL, on one MAJOR. Unchanged from act 1.

**Final tally:** 1 MAJOR · 6 MINOR · 2 NIT (`WP1`–`WP9`). No finding was formed at reconcile,
none was withdrawn, and no severity moved. Two points are sharpened below (`WP1`'s reach, `WP6`'s
counsel), and two observations outside the delta are named for the board.

**NOT DONE:** `/security-review` was not run; the grounds are under V6 in act 1, and the
code-altitude read was done by hand. Every other part the brief and REVIEW.md ask for was done.

The findings are the principal's to decide (rule 3). Nothing was applied.

## The release message, verbatim

Quoted with the absolute path replaced by `<HELD_COPY>` and the lines re-flowed to this file's
width; no other word changed. It is the only message I received after the spawn prompt.

> Act 2 is released: act 1 is committed and landed on main as c87851f0 (the brief file only,
> unchanged by the orchestrator). You may now read the barred intent records and this one held
> file, the brief's deferred sibling: "<HELD_COPY>". Read that file only from the held location;
> do not copy it into the worktree and do not fold its text into the brief (the orchestrator
> folds it verbatim below the verdict). Reconcile per the brief's process step 3, finalise the
> verdict and method record in the brief file, keep appending to your review log, delete your
> scratch copies, and reply ending "ACT 2 SAVED". This release message goes into the verdict's
> provenance verbatim, with each absolute path replaced by a named placeholder (here
> `<HELD_COPY>`), since the repo is public.

Neither message carries a question about the delta, a pointer to where its risk lies, or a
request to change a finding.

## What was opened in act 2, in order

1. The intent record `320/900`, whole.
2. The intent record `115/560`, whole, and this pass's queue pointer, whole.
3. The two delta commits' message bodies (`git log -1 --format=%B`).
4. The held sibling, whole (68 lines), read from the held location only and copied nowhere.

Not opened in either act: `docs/sessions/`, and any prior verdict's body (the brief points at
none). To copy the house form of a closing `Status:` line I printed the first `Status:` line of
the 2026-11-2x review files, and nothing else of them.

## Reconcile with the intent records

- **The ask is met.** `320/900` asks, for the plain-tree walk, that the walk count the regular
  files it prunes and that `leakscan` and `secretscan` print the count in their suppression
  tally, with the warning left to the house. `P1` shows exactly that.
- **Both records' proofs reproduce (V2).** `320/900`: both scanners exit 1, name only the `ctl/`
  file, open 2 files of 4, every tally 0 (`P1` at `ddba7cde`). `115/560`: all three scanners name
  only `ctl/`, the tally reads `not counted (git walk)` and `conflictscan` prints no pruned part
  (the same tree at `6e11c551`); after it, both files are counted and warned (`P2` at HEAD).
- **`115/560` states the commitment `WP1` tests, in the authors' words:** "the pruned count and
  coverage line a reader, or a publish step that refuses on a non-zero count, trusts to tell
  'all read' from 'some skipped'". `P3` and `P8` are runs where some files were skipped and the
  count and the coverage line both read as all read. Its worst-failure line, "silently too low
  on a path shape nobody tested", is `WP2`.
- **`WP1`'s reach, sharpened.** `320/900` says the reporting child publishes a plain tree and
  closed its own instance by refusing any path with a skip-named part. In a plain tree the walk
  reads ignored files, so the first limb of `WP1` (ignored files in a git checkout) does not
  reach that caller as described; the second limb (a directory holding a `.git` file) and `WP2`
  can. The git-mode half was the house's own extension, and its adopter action is addressed to
  any step that publishes a working tree. The severity stands on the commitment the record
  states; the reach today is as narrow as this paragraph says.
- **Count or read.** `115/560` left the choice open ("counts those paths … or reads them") and
  records it as "fixed the cheap way", with no ground beyond cost. `WP6`'s counsel therefore
  applies to both walks: for the three boundary guards, reading `.vscode/` and `.idea/` is the
  stronger answer wherever they are met, and counting stays right for dependency and cache
  directories, which git lists in full wherever a repo does not ignore them (the house template
  ignores none).
- **"Fields append".** The first commit's own message calls the count "the last part of the
  `suppressed:` line (fields append …)". Appending is what made "last" untrue three weeks later
  (`WP5`).

## The sibling's seeded questions, each against act 1

1. **A floor printed as exact.** Answered by `WP2` (`T5`, `T5b`, `P4`): the zero with no warning
   is shown.
2. **A zero passed off as measured; the tree publisher's premise.** Answered by `WP1`, which
   goes wider: ignored files anywhere in the tree, not only under a skip name, and `.git`-file
   directories in both walks.
3. **`os.walk:git-failed`, and a count shared across a failed git attempt.** Not covered in act
   1; probed at reconcile, no finding. The choice of walk is made before any counting
   (`_git_unusable`), so a refused repository is counted once by the fallback (a corrupt `HEAD`:
   mode `os.walk:git-failed`, files 2, dirs 1, one stderr line). A `git ls-files` that fails
   mid-stream raises `RuntimeError` and never falls back, so nothing is counted twice; the
   scanner stops loudly. The fallback-with-a-counter path is untested (`M21`, in `WP4`).
4. **Directory entries from git; nested clones in both walks.** Answered by probes. Git emits a
   directory entry for a nested repository without `--directory` (`? node_modules/wt/`,
   `? .vscode/sm/`, `? node_modules/`), so the branch is live. A nested clone with a `.git`
   directory under a skip name counts the same in both walks (`T6`: 3 files), and neither walk
   counts its `.git` directory; the docstring's "not counted" is about that directory, not the
   clone's working files. The two walks part only on `.git`-file checkouts (`WP3`).
5. **What `dir_ok(parent, False)` means.** Answered. It is "no symlinked ancestor and no
   ancestor holding a `.git` file", skip names aside. For a tracked file under
   `read_tracked_under_skip`, `honour` is false, so a drop there is never a skip-name drop and
   is never counted (`T9`, `T14`); removing the test is caught (`M7`). Its one surprise is `WP3`:
   a skip-named directory that itself holds a `.git` file fails it, so git mode counts nothing
   where the fallback counts.
6. **Several roots.** Answered by `WP8`. No scanner passes overlapping roots by default: each
   takes `args.paths or [str(root)]`, the floor's ci plane passes `--root {root} {scope}`
   (`tools/floor.py` 762, 816, 868), and the by-hand skill runs `--root . .`.
7. **`if pruned:` and the object passed for the number.** Checked at reconcile, no finding. All
   three callers pass `self.pruned.files` (`secretscan.py` 261, `leakscan.py` 574,
   `conflictscan.py` 263); nothing puts a `PruneCount` in a set or a dict key.
8. **Unwired scanners.** Covered in act 1 (lens 3, *Checked and not raised*): twelve callers
   pass no counter, each a content check with its own skip contract, and the README says so. I
   hold that. The sibling's sharper form, a scanner a publish step relies on, points off the
   shared walk; see the observations below.
9. **Who refuses?** Answered in act 1: nothing in this repo reads
   `files_under_pruned_directory` (two tree-wide sweeps, `instruments/` included). The
   protection is the adopter's, and `320/900` confirms the child wrote its own.
10. **The first changelog entry's text.** Answered (V5 in act 1). My sweep agrees with the
    sibling's: the phrase survives in the changelog as history, in `filewalk.py`'s docstring as
    history, and in test docstrings; no tool prints it.
11. **The staged plane.** Answered by `P5`, for each of the three scanners: a staged key and a
    staged conflict under `.vscode/` block, and the findings name `.vscode/`.
12. **Race and link following.** Answered in act 1, lens 4. `-z` confirmed at
    `tools/filewalk.py` 329; names with a newline pass through (`T12`).

**The sibling's re-run results against mine.** Same lines, same exit codes. Test counts moved
with the later commits: `test_filewalk` 46 then, 48 at my HEAD; `test_report` 112, 114;
`test_secretscan` 278, 345; `test_leakscan` 481, 508; `test_conflictscan` 92, 103. All OK.

## Observations outside the delta, for the board

Not findings of this pass; each is a line this delta did not write.

- **The ordinary walk drops an unreadable directory in silence** (`os.walk` with no `onerror`;
  git's warning discarded on exit 0). Named in `WP2`.
- **`publishscan` on a plain tree** prints `✓ publishscan — not a git repository, so nothing is
  tracked and nothing can be published from here` and exits 0. For a step that publishes a plain
  tree that sentence is untrue. `publishscan` and `pdlistscan` read the tracked set and are not
  on the shared walk.

## Follow-up checklist, for the decision

In the order I would take them; each is counsel.

1. `WP1` (a): reword the adopter action and the README bullet. Cheap, and it removes the reading
   that a zero licenses a publish.
2. `WP1` (b), (c) and `WP2` together: count `.git`-file directories and git-ignored entries as
   their own parts, count directories that could not be listed, print which walk ran. One change
   to `PruneCount` and `report.py`, with the table-driven test as the recurrence-prevention step.
3. `WP3`: one rule for `.git`-file checkouts in both walks, tested with a real linked worktree.
4. `WP4`: the four tests.
5. `WP5`, `WP9`: the README and changelog wording.
6. `WP6`: the breakdown, and the decision on reading `.vscode/` and `.idea/`.
7. `WP7`: the clause in the scan skill.
8. `WP8`: a sentence, or the dedupe.

Under *When a finding is fixed before use*: `WP1` and `WP2` are shown by command and are of the
silent kind, so on my reading they are fixed before the count is next offered as a publish gate;
the rest wait on the board. A re-check of the fixes would be owed for `WP1` alone, as the one
MAJOR of a fixed-before-use kind.

## Method record, act 2

Continues act 1's list; every command is in the review log.

13. Release received; the three board records, the two commit bodies and the sibling read, in
    that order.
14. `probe7.py` (HEAD walk): the `git-failed` fallback with a counter; a `git ls-files` made to
    fail mid-stream; `publishscan` on a plain tree.
15. Greps for seeded questions 6, 7 and 12 (`args.paths or`, the three `pruned=` call sites, the
    `-z` flag).
16. `test_leakscan` and `test_conflictscan` run again for their counts: 508 and 103 tests, OK,
    exit 0. Act 1 recorded these two by exit code only.
17. Scratch copies, scripts and outputs deleted. The worktree's only change is this file.

**Corrections to act 1:** none of substance. Its V2 line gives two suites "by exit code"; the
counts are in step 16.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The held sibling, written 2026-11-29 UTC by the brief-writer's worker and kept outside the repo
(user-local, never committed) from then until this fold. It was released to the reviewer by
message only after act 1 was committed and landed as `c87851f0`; the reviewer read it from the
held location for act 2. The orchestrator, headless session 415900f1 (started by drain session
6c31d9bd-5900-4cce-9a86-bbf09fc0defb), folds it here verbatim, unchanged, below the verdict, and
forms no finding on it.

# Held sibling — `2026-11-29-1942-pruned-directory-count-cold` (`160/1860`)

Written 2026-11-29 UTC by an Opus 5.5 subagent worker of headless brief-writer session 8a554ca5.
Open only after your phase-1 findings are committed. These are the brief-writer's own attack
angles and observations; they are a floor, never a fence, and carry no severity.

## Re-run results observed at `78bf586e` (2026-11-29 UTC, heavily loaded machine)

Run from `tools/`, one at a time, ~20:02–20:06 UTC:

- `test_filewalk` — Ran 46 tests in 25.4 s, OK (exit 0).
- `test_report` — Ran 112 tests in 25.0 s, OK (exit 0).
- `test_secretscan` — Ran 278 tests in 53.5 s, OK (exit 0).
- `test_leakscan` — Ran 481 tests in 89.9 s, OK (exit 0).
- `test_conflictscan` — Ran 92 tests in 30.2 s, OK (exit 0).
- `git merge-base --is-ancestor af5b8e0c HEAD` — exit 0.
- Not run: the before/after live re-drives on throwaway trees (the brief asks the reviewer).

## Seeded questions

1. **A floor printed as exact.** `_count_pruned` swallows `OSError` on an unreadable directory and
   returns "what could be listed: the count is a floor". The tally prints `N file(s) under a pruned
   directory` with no "at least" and the coverage warning fires only when N > 0. A skip-named
   directory that is unreadable (mode 000, or an EACCES subtree) yields N = 0 and **no warning at
   all**: exactly "a floor reported as exact", the pointer's first question. Drive it.
2. **A zero passed off as measured.** `PruneCount.git_walks` claims "a zero is always a measured one"
   in git mode. Cases where git mode counts nothing yet files are dropped: gitignored files under a
   skip name (claim 4 says not counted *by design*, since "a gitignored file can never be committed")
   — but a step that **publishes a working tree** (the hand-up's case, and the changelog's own
   adopter action) does publish ignored files. Is the design's premise the caller's premise?
3. **`_git_unusable` and `os.walk:git-failed`.** When git fails mid-stream (GW2), the fallback reads
   ignored files again; is the PruneCount shared across the failed git attempt and the fallback, so
   counts double, or reset?
4. **Directory entries from git.** `note_pruned` handles `is_dir_entry` (a `rel` ending `/`). Does the
   delta's `git ls-files` invocation ever emit a directory entry (only with `--directory`)? If not, the
   branch is dead; if so, an untracked nested clone under a skip name is counted via `_count_pruned`,
   which skips `.git` — fine — but the module docstring says nested clones are not counted in the
   fallback ("counting a nested clone's object store would make every tree holding one warn"). Same
   rule in both modes?
5. **`dir_ok(parent, False)` as the "skip names alone dropped it" test.** The intent is: count only
   when the drop was due to a skip name, not a symlinked parent or a linked worktree. Does
   `dir_ok(parent, honour=False)` actually mean "would be OK without skip names", or does it mean
   something else for tracked files when `read_tracked_under_skip` is set?
6. **Several roots into one tally.** A scanner walking overlapping roots (`--root . docs`) counts the
   same pruned files twice — an inflation, the safe direction, but the number is then not "files left
   unread". Check whether any scanner passes overlapping roots by default.
7. **`if pruned:` in `coverage_line`.** `pruned` is an int; `None` and `0` both add nothing. Is there
   a caller that passes the `PruneCount` object instead of `.files` (always truthy, so the warning
   fires at zero, or `__eq__`-based comparisons break)? `__hash__ = None` — any set/dict use?
8. **Unwired scanners.** Which other tools call `walk_files` (pathscan, linkscan, spellscan,
   wrapscan, sizescan, licenscan…) and print a coverage line that still reads "all read" over a tree
   with pruned files? A scanner a publish step relies on that is not wired is the same hole.
9. **Who refuses?** The house's call made the count warn-only. Is there any caller in atelier (the
   floor, `ccfleet`, a skill's publish step, the repo scan action) that reads
   `files_under_pruned_directory` and refuses? If none, the protection is entirely the child's.
10. **The first changelog entry's text.** `6e11c551`'s adopter action says "In git mode the part reads
    `not counted (git walk)` and the JSON value is `null`"; `e7bcab9c` says those are gone. The older
    entry was left as written (record). Does anything else (README, docstrings, a `--help`) still say
    `null` or "not counted (git walk)"? A grep at HEAD found the phrase only in `filewalk.py`'s
    docstring, as history.
11. **Staged plane claim.** "The staged (pre-commit) plane never calls this walk … so a staged file
    under `.vscode/` is read." Verify for each of the three scanners that the staged plane really does
    not filter by skip name somewhere else.
12. **Race and link following.** `_count_pruned` uses `os.scandir` and `is_dir(follow_symlinks=False)`;
    `note_pruned` uses `p.is_symlink()` then `p.is_dir()` (TOCTOU, harmless for a count?). A symlink
    loop below a skip name: not followed, so no loop. A path in git's output containing a newline is
    safe only because the stream is NUL-separated: confirm `-z`.

---

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The Fable reviewer's running log, kept outside the repo while the pass ran and read by no other
session until act 2 was saved. Appended verbatim by the orchestrator at the fold; no form fix was
needed. The file outside the repo is deleted.

# Review log — atelier 160/1860 cold pass (pruned-directory count)

Reviewer: fresh session, model claude-fable-5-2 (Fable 5.2), spawned by orchestrator 415900f1.
Worktree: <WORKTREE>. Scratch: <SCRATCHPAD>/reviewer. All times UTC from `date -u`.

## Start-up

- 2026-12-27T16:20:21Z `uptime`: load 12.95 10.73 11.77 (heavy; suites run niced, one at a time).
- `git -C <WORKTREE> rev-parse HEAD` = 8ddc6730280010ab8b3691e7f1395f82e60c96f9; status clean.
- No log existed at this path; created fresh.
- Read the brief whole (282 lines). Model check: running as claude-fable-5-2 = Fable tier; proceed.
- Session log (`docs/sessions/`) NOT read (rule 2 bar).
- Read `docs/method/REVIEW.md` whole (1139 lines) for rules 1-4, the lenses, V1-V7, the lifecycle
  and the verdict words (Sound / Sound with findings / Not ready to use since 2026-12-13; the
  brief, written 2026-11-29, asks for the older PASS words - I use the new ones and give the map).

## Process step 1 - delta in tree

- `git -C <WORKTREE> merge-base --is-ancestor af5b8e0c HEAD; echo exit=$?` -> exit=0.
- HEAD pinned: 8ddc6730.
- `python3 tools/coldsweep.py --root <WORKTREE> --commit 6e11c551 --path tools --path CHANGELOG.md`
  -> exit 0; subject, stat, diff of 10 files, body not printed; 0 board files; 0 barred.
- same for `e7bcab9c` -> exit 0; 12 files; 1 board-store file left out (the 115/560 item, barred).
- Both diffs read whole (751 + 684 lines incl. footers).
- Later commits on delta paths, `git log --format='%h %s' af5b8e0c..HEAD -- <the ten files + README>`:
  ~85 commits (the brief, written at 78bf586e, listed three). Every line judged is blamed below.
- Read `tools/filewalk.py` at HEAD whole (487 lines).

## Lens 1 first act - load-bearing assumptions, named by me before probing

- LA1. "Files under a skip-named directory" is the class of unread file a caller needs counted, so
  a zero lets a caller conclude "everything in this tree was read". (Other unread classes: files
  git ignores; a linked worktree/submodule checkout; a symlinked directory; `.git`; an unreadable
  directory; modes where no walk runs.)
- LA2. "A gitignored file can never be committed" is the right exclusion for a caller that
  publishes a working TREE (not a commit).
- LA3. The number printed is exact, or where it is a floor the output says so.
- LA4. Counting does not change which files are yielded, in either walk, with or without a counter.
- LA5. The git-mode count follows "the same rule as the fallback": the same tree gives the same
  count in both walks (ignore rules aside).
- LA6. One counter summed over several roots/walks counts each unread file once.
- LA7. A warning that never changes the exit code is strong enough for a gate; and something in
  this repo (or a named adopter step) actually refuses on the count.
- LA8. The three wired scanners are the ones where an unread file matters; the unwired scanners on
  the walk are honestly described.
- LA9. The tests would red if the count were wrong in the hiding direction.

## Re-run obligation (the brief's five lines)

Run with cwd = `<WORKTREE>/tools` through a scratch wrapper (`runin.py <dir> <cmd...>`, a
`subprocess.run(cmd, cwd=dir)` that prints the exit code), because the spawn prompt bars `cd`; the
command run is the brief's own: `nice -n 10 python3 -m unittest <module>`, one at a time, with
`PYTHONDONTWRITEBYTECODE=1` so the worktree is not written. Python 3.14.6. HEAD 8ddc6730.

- 2026-12-27 ~16:23Z load 7.04. `test_filewalk` -> Ran 48 tests, OK, exit=0 (22 s).
- `test_report` -> Ran 114 tests, OK, exit=0 (22 s).
- load 9.92. `test_secretscan` -> Ran 345 tests, OK, exit=0 (39 s).
- `test_leakscan` -> exit=0 (66 s) (count line cut by my `tail`; exit code read explicitly).
- load 11.43. `test_conflictscan` -> exit=0 (27 s).
- `git -C <WORKTREE> status --short` after the runs: empty (worktree still clean).

## Sweeps

- The brief's coldsweep line (three `--also-exclude`s), pattern
  `PruneCount|pruned=|walk_files\(|files_under_pruned_directory|SKIP_DIR_NAMES`: 153 hits over 952
  files, 1197 barred files excluded. Non-test, non-wired hits: CHANGELOG.md 1576, 1681;
  tools/README.md 3718, 3770, 3776; and the unwired callers of `walk_files`: allowmarker 1117,
  attribscan 831, datescan 878, indexscan 564/755, licenscan 697, linkscan 1016, pathscan 1638,
  pointerscan 1095, sizescan 586, spellscan 741, stampscan 1127, wrapscan 638.
- Second coldsweep, same exclusions, pattern
  `pruned directory|pruned_part|not counted \(git walk\)|\.pruned\b|prune`: no hit in
  `tools/floor.py`, `tools/publishscan.py`, `tools/pre-commit.sample`, `skills/`, `docs/method/`
  (GUARDS.md included), `docs/build/`, `.github/`. The count has no consumer in this repo.
- Disclosure: both sweeps printed single matched lines from unbarred board items (020/040 lines
  50, 101; 020/160; 110/110; 115/080; 115/250) and the ROADMAP index line 295 (this pass's title).
  None is an account of the delta; 020/040's two lines say coverage gaps "(untracked, pruned)" do
  not make a run "accepted". No `--include-barred` was used.

## Probes (all trees under <SCRATCHPAD>/reviewer, built by script, removed by the script)

Scratch copies of `tools/` by `git -C <WORKTREE> archive <rev> tools | tar -x`: `old` = ddba7cde
(before the delta), `mid` = af5b8e0c (delta's end), `head` = 8ddc6730. Scripts: `probe_walk.py`
(walk level, three revisions), `probe2.py`, `probe4.py` (walk level, HEAD), `probe3.py`,
`probe5.py` (CLI), `mutate.py`. Synthetic material only: the OpenSSH container's public header
bytes between BEGIN/END lines (the string the repo's own tests use), a TEST-NET-1 address
(192.0.2.10), and conflict markers. Outputs printed: exit codes, first line, `suppressed:` tail,
`coverage:` line, `--json` values; never a finding's text.

### probe_walk.py - yielded sets, old vs mid vs head, with and without a counter (claim 3, LA4)
21 shapes, each as a plain tree and a git tree, each with `read_tracked_under_skip` False and
True; plus several-roots and skip-named-base cases. For every row the five yielded lists (old,
mid, head, mid+counter, head+counter) were equal ("yielded-same-all-5=True" on all 94 rows).
Counts at HEAD (mid identical on every row):
- T1 basic: plain 3 files/3 dirs; git 3/3.
- T2 `node_modules/x/node_modules/y.js` + `node_modules/x/z.js`: 2/1 both walks.
- T3 skip-named dir is a symlink: 0/0 both. T4 dir symlink under a skip name not counted; a
  skip dir behind a symlinked parent not counted via the link, counted once at its real path.
- T5 `.vscode/open.txt` + unreadable `.vscode/locked/` holding 2 files: files=1 both walks (true
  unread 3). T5b `.vscode/` itself unreadable, 2 files: plain files=0 dirs=1; git files=0 dirs=0.
- T6 nested clone under `node_modules/` with its own `.vscode/`: 3/1 both.
- T7a `node_modules/wt/` with a `.git` FILE (`gitdir: x`, the repo's test fixture form) + f.txt:
  plain files=2 (f.txt and the `.git` file); git files=0.
- T7b `.vscode/` itself holding a `.git` FILE: plain files=2; git files=0.
- T8 nested clone with own skip dirs: 2/2 both; `clone/f.txt` yielded.
- T9 tracked+untracked under `.vscode/`: git rtus=True files=2 and the tracked file yielded;
  rtus=False files=3; plain 3.
- T10 `.gitignore` = `.vscode/`, `.env`, `build/`: git files=0, yielded only `.gitignore`,
  `a.txt`; plain files=1 and `.env`, `build/out.bin` yielded.
- T11 leaf symlink to a file counted (1), broken symlink not. T12 names with newline, space,
  tab, non-ASCII, leading dashes: 3/2 both. T13 a FILE named `node_modules`/`.vscode`: yielded, 0.
- T14 tracked-then-deleted under a skip name: git rtus=False counts the surviving file only.
- T17 FIFO under a skip name: not counted, not opened. T20 tracked gitlinks: unchanged yields.
- T23 `*.log` ignored under `.vscode/`: plain 3, git 1.
- T16 several roots into one counter: bases [root, root/two] -> files=5 (true unread 3), both
  walks; [root, root] -> 6.
- T18 base itself skip-named: read. T25 gitignored root inside a git tree: `os.walk:root-ignored`,
  counted (1/1).

### probe2.py / probe4.py (HEAD walk)
- A: REAL `git worktree add node_modules/wt`: git lists `? node_modules/wt/`; git walk files=3
  dirs=1 (a.txt, extra.txt and the `.git` file); plain copy 3/1.
- B: skip dir inside a real worktree (`wt/.vscode/s.json`): 0/0.
- C: `git init --separate-git-dir` checkout at `.vscode/sm`: git files=2 dirs=1.
- D: `node_modules/` itself a `.git`-FILE checkout: git 0/0 (plain form, T7b: 2/1).
- E: `git ls-files` with unreadable dirs: exit 0, stderr `warning: could not open directory
  '<dir>/': Permission denied` (one per dir, skip-named or not); the walk prints nothing of it
  (filewalk.py 405-413 reads stderr only when rc != 0); files=1.
- F: `node_modules/` itself a nested clone with a `.git` DIR: git files=1 dirs=1.
- G: 20,000 files under `node_modules/`: plain 0.025 s without a counter, 0.063 s with; git
  0.151 s without, 0.824 s with. Count 20000 both.

### probe3.py - the live proofs at the CLI, before (old) and after (HEAD)
`python3 <tools>/{secretscan,leakscan,conflictscan}.py --root <tree> [--json]`.
- P1 plain tree, key+address and a conflict under `.vscode/` and `ctl/` (4 files).
  old: rc 1/1/1; coverage `2 file(s) opened · 9 line(s) read`; no pruned part; JSON key absent.
  HEAD: rc 1/1/1 (unchanged); `2 file(s) under a pruned directory`; coverage line ends
  `⚠️ 2 file(s) under a pruned directory were not read, so this result does not cover them.`;
  JSON `suppressed.files_under_pruned_directory` = 2 (int). No output line names `.vscode/`.
- P2 git repo, nothing added, nothing ignored: old and HEAD exactly as P1 (2 opened of 4; 2
  counted and warned at HEAD; rc unchanged 1/1/1).
- P3 git repo, `.gitignore` = `.vscode/` + `.env`, key in `.vscode/notes.txt` and `.env`,
  conflict in `.vscode/c.txt`: HEAD rc 0/0/0; first line `✓ ... clean`; `0 file(s) under a pruned
  directory`; coverage `2 file(s) opened · 3 line(s) read`, no warning; JSON pruned=0,
  clean=true, verdict=clean.
- P3b the same files as a plain tree: secretscan rc 1, leakscan rc 1 (they read `.env`),
  conflictscan rc 0; pruned=2 with the warning.
- P4 plain tree, `.vscode/` (2 key files) chmod 000: rc 0/0/0; `0 file(s) under a pruned
  directory`; no warning; JSON 0, clean=true.
- P5 `--staged` (cwd = tree), a staged key and conflict under `.vscode/`: rc 1/1/1, findings
  name `.vscode/`; pruned part prints 0 (no walk runs on this plane). Claim 5 holds.
- P6 plain tree, targets `<tree> <tree>/sub`, 2 files under `sub/.vscode/`: pruned=4.
- P7 git repo, real linked worktree under `node_modules/`: pruned=2 with the warning.
- secretscan's `suppressed:` line at HEAD ends `· N file(s) under a pruned directory · 0 by
  vouched value`: the pruned part is second-last there, last on leakscan and conflictscan.

### mutate.py - do the tests red on a broken count? (scratch copy of HEAD tools)
Tests run per mutant: `test_filewalk`, `test_secretscan.TestPrunedDirectoryCount`,
`test_leakscan.TestPrunedDirectoryCount`, `test_conflictscan.PrunedDirectoryCount`,
`test_report.TestReportLines`, `test_report.TestScannerLinePins`. M0 baseline: OK.
KILLED: M2 (no descent), M3 (descends into `.git`), M4 (counts a symlinked skip dir), M5
(top-level skip dirs only), M6 (no dedupe of roots), M7 (counts under symlinked parent/linked
worktree), M9 (nested clone under a skip name counts 0), M10 (nested clone's own skip dirs
uncounted), M14 (warning only above 1), M22 (untracked file two levels under a skip name
uncounted).
SURVIVED, hiding direction: M1 (a leaf symlink to a file not counted), M8 (git: a skip-named
directory that is itself a nested clone not counted), M17 (unreadable directory: outer handler
changed so it raises; no test builds one), M21 (the fallback inside a git tree, root-ignored or
git-failed, given no counter).
SURVIVED, inflating or `dirs`-only: M12, M18, M19.
SURVIVED but in helpers nothing calls in production (`iter_files` in secretscan and leakscan;
`grep -n "iter_files(" tools/secretscan.py tools/leakscan.py` shows definitions only): M23, M24.
Not raised.

### Other checks
- Floor reproduced: `nice -n 10 python3 tools/floor.py --plane ci --root <WORKTREE>` -> exit 0;
  secretscan, leakscan, conflictscan each print `0 file(s) under a pruned directory`; worktree
  clean after. `git -C <WORKTREE> ls-files --others --ignored --exclude-standard | wc -l` -> 17,
  all under `tools/` (bytecode caches): unread, and not in the count.
- `tools/checklist.py --brief <brief> --commit 6e11c551 --commit e7bcab9c`: 7 shared, 0 local, 3
  brief sections (acceptance test, claims, re-run). Worked through below.
- `.gitignore` (house): ignores `__pycache__/`, `.venv/`, `.pytest_cache/`, `.ruff_cache/`,
  `.mypy_cache/` (5 of the 9 non-`.git` skip names); `docs/build/templates/gitignore` ignores none.
- No scanner prints `filewalk.LAST_MODE` (`grep -n LAST_MODE tools/{secretscan,leakscan,
  conflictscan,report}.py` -> no hit): the output does not say which walk ran.
- Blame, filewalk.py lines 112-143, 162-221, 322-402, 436-487: 6e11c551 (88), e7bcab9c (62),
  pre-delta 19fe630a/c1a2f120/ef43deb1 (72), later 5cbbc79a (1 line, the git env). README
  3769-3786: 6e11c551 and e7bcab9c only. secretscan.py 343-344: ba7cb05a (2026-12-15, later).
- Disclosure: my first two `coldsweep` runs were without `-B`/`PYTHONDONTWRITEBYTECODE`, so
  Python may have refreshed bytecode caches under `tools/__pycache__/` (gitignored). `git status`
  stayed clean throughout.

### probe5.py, probe6.py (CLI, HEAD and 6e11c551)
- P8 plain tree, `vendor/lib/.git` is a FILE, synthetic key in `vendor/lib/config.txt`:
  secretscan rc 0, leakscan rc 0, first line `✓ ... clean`, `0 file(s) under a pruned directory`,
  coverage `1 file(s) opened`, no warning, JSON 0. P8g (same in a git tree): identical.
- P9 plain tree with only `pkg/__pycache__/m.cpython-314.pyc` and `.pytest_cache/v/cache/
  lastfailed`: secretscan rc 0, `2 file(s) under a pruned directory`, warning printed.
- `filewalk._os_walk(<WORKTREE>, SKIP, PruneCount())` (listing only): yielded 2150, pruned
  files=17 dirs=1.
- `dataclasses.asdict(secretscan.Tally())["pruned"]` -> `PruneCount(files=0, dirs=0,
  git_walks=0)` (the value-semantics comment holds).
- probe6, tools at 6e11c551 on the P1/P2 trees: plain -> secretscan, leakscan last part
  `2 file(s) under a pruned directory`, warning, JSON 2; conflictscan no part, JSON key absent.
  git -> secretscan, leakscan last part `file(s) under a pruned directory not counted (git
  walk)`, no warning, JSON null; conflictscan no part. rc 1 on all six. (The recorded "before"
  of the second commit reproduces.)

### Mirror-site and doc checks
- `grep -n "git_walks\|pruned\.dirs\|\.dirs\b" tools/*.py` outside filewalk and tests: no hit.
  No renderer reads `dirs` or `git_walks`.
- `grep -n chmod tools/test_filewalk.py`: one hit (a hook), none builds an unreadable directory.
  `grep -n worktree tools/test_filewalk.py`: the pruned-count tests use the fake `gitdir: x`
  form only (lines 457, 541 region); the real `git worktree add` (line 96) is in a pre-delta
  test without a counter.
- `skills/repo/scan.md` (47 lines, read whole): report states at 36-39 are clean / all accepted
  / advisory / findings; no word for a coverage warning. `grep -rn "scanned nothing\|covers
  nothing\|not read" skills/`: no relevant hit.
- `docs/method/GUARDS.md` 590-640 read: coverage "never changes an exit status"; a guard "keeps
  the suppressed set retrievable".
- `SECURITY.md` read: documented scanner limits are out of its private-disclosure scope.
- `grep -rlE "\bWP[0-9]+\b" docs/reviews docs/roadmap` (file names only): this brief alone.
  Prefix `WP` taken.
- CHANGELOG.md 1572-1583 and 1675-1685, tools/README.md 3716-3788 read at HEAD.

## Candidate findings -> act 1 (evidence, criterion)

- WP1 MAJOR. A zero does not mean the tree was read: gitignored files (git mode) and `.git`-file
  directories (both walks) are unread and uncounted, no line says which walk ran, and the
  changelog hands the count to a tree publisher. Evidence P3, P3b, P8, P8g, T10, T23, the 17
  ignored files in this worktree. Criterion: GUARDS "say so rather than look clean"; claim 9;
  LA1, LA2. Class counsel: issue, silent kind, harm is a publication.
- WP2 MINOR. Unreadable directory: floor printed as exact, zero unmeasured (T5, T5b, P4, E,
  M17). Criterion V1.
- WP3 MINOR. `.git`-file checkout under/at a skip name: counted in the fallback, differently in
  git mode (A, C, D, T7a, T7b, P7). Criterion V5; inflating direction.
- WP4 MINOR. Hiding-direction mutants M1, M8, M17, M21 survive. Criterion: test code reviewed as
  code.
- WP5 MINOR. Pruned part not last on secretscan since ba7cb05a; README 3774 and CHANGELOG 1575
  say last/ends. Criterion V5 and the brief's later-commits rule.
- WP6 MINOR. No directory named; `dirs` never rendered; litter makes non-zero the normal state
  of a plain tree (P9; 17 in this worktree). Criterion GUARDS "retrievable".
- WP7 MINOR. `skills/repo/scan.md` has no report state for a coverage warning. Criterion V3.
- WP8 NIT. Overlapping targets double count (P6, T16).
- WP9 NIT. Homes for "not counted" disagree; stale "os.walk fallback" headlines. Criterion V4.

## Checked and not raised

- Yielded set unchanged (88 rows). Exit codes unchanged (P1, P2, P9). Staged plane reads a staged
  file under `.vscode/` (P5). JSON value an int on all three scanners.
- Warn-not-fail: matches GUARDS and the summarised ask; no in-repo consumer refuses on the count,
  and this repo has no tree-publishing step.
- JSON placement under `suppressed`, `clean: true` with a non-zero count: the ask named the
  suppression tally; 020/040 keeps coverage gaps out of "accepted".
- Staged-plane `0`: true as written.
- Unwired scanners: honestly stated; the three wired are the three with
  `read_tracked_under_skip=True`.
- Code-altitude security (ASVS V12, CWE-59): no file opened, no directory symlink followed, no
  name printed, NUL-separated input; a listing/stat race can change a number only.
- `/security-review`: NOT RUN; nothing pending for it to read (delta landed 2026-11; worktree
  clean when it could have been aimed; session cannot be re-rooted).

## Act 1 written

- 2026-12-27T16:50Z-17:0xZ: act 1 appended to the brief below a `---` divider; Status line
  updated. My lines all <= 100 columns (the seven longer lines are the brief's own, above the
  divider). Scanners run on the brief file alone, each `--root <WORKTREE> <brief>`: reviewscan,
  wrapscan, datescan, spellscan, secretscan, leakscan, linkscan, conflictscan all print a pass
  line (wrapscan and spellscan: the file is in their ignore lists).
- `git -C <WORKTREE> status --short`: only the brief modified.
- Provisional verdict: Not ready to use (as the publish gate the changelog offers), 1 MAJOR,
  6 MINOR, 2 NIT. Waiting for the release message.

## Act 2

- Release message received from the orchestrator after my ACT 1 SAVED reply: act 1 committed and
  landed on main as c87851f0 (brief file only); the held sibling is at <HELD_COPY>. Barred
  material is opened only from this point, in the brief's order: intent records, then the sibling.
- Opened, in order: `docs/roadmap/320-.../900-...md` whole; `docs/roadmap/115-.../560-...md`
  whole; the pointer `160/1860` whole; `git -C <WORKTREE> log -1 --format='%h%n%B'` for 6e11c551
  and e7bcab9c; then <HELD_COPY> whole (68 lines), read in place, not copied.
- From the records: 320/900's ask is the plain-tree walk, for `leakscan` and `secretscan`; the
  reporting child publishes a plain tree and wrote its own refusal on skip-named path parts.
  115/560 carries the bar's three answers; its Commitment line: the count and coverage line are
  what a reader or a publish step "trusts to tell 'all read' from 'some skipped'". 115/560 left
  "counts ... or reads" open and records "fixed the cheap way". 6e11c551's message: "the last
  part of the suppressed: line (fields append ...)".
- V2 against the records: 320/900's before (exit 1, only `ctl/` named, 2 of 4 opened, tallies 0)
  = P1 at ddba7cde; 115/560's before ("not counted (git walk)", conflictscan no part) = probe6 at
  6e11c551; after = P2 at HEAD. All reproduce.

### Seeded questions (12) against act 1
1 -> WP2. 2 -> WP1 (wider). 3 -> not in act 1; probed now (below), no finding. 4 -> probes A, C,
D, F, T6; WP3 for the `.git`-file case. 5 -> T9, T14, M7; WP3 for the one surprise. 6 -> WP8;
defaults checked now. 7 -> checked now, no finding. 8 -> act 1 lens 3 / not raised; held.
9 -> act 1 not raised (no consumer). 10 -> act 1 V5. 11 -> P5. 12 -> act 1 lens 4; `-z` at
filewalk.py 329.

### probe7.py (HEAD walk) and reconcile greps
- Q3: repo with `.git/HEAD` overwritten by garbage, `a.txt`, `.vscode/s1.json`, `.vscode/s2.json`:
  mode `os.walk:git-failed`, yielded `['a.txt']`, files=2 dirs=1 git_walks=0, one stderr line.
- Q3b: `subprocess.Popen` patched so `ls-files` prints one record then exits 3: `walk_files`
  raises `RuntimeError("filewalk: `git ls-files` failed (exit 3)...")`; one file had been counted
  before the raise; no fallback runs.
- Q8 observation: `python3 tools/publishscan.py --root <plain tree holding .env>` -> rc 0,
  `✓ publishscan — not a git repository, so nothing is tracked and nothing can be published from
  here.` (off the shared walk; outside the delta; named for the board, not a finding).
- Q6: `grep -n "args.paths or" tools/{secretscan,leakscan,conflictscan}.py` -> each defaults to
  `[str(root)]`; `tools/floor.py` 762, 816, 868: ci args `--root {root} {scope}`.
- Q7: the three `coverage_line(... pruned=self.pruned.files)` call sites (secretscan 261,
  leakscan 574, conflictscan 263); no set/dict use of a PruneCount.
- Q10: `grep -n "not counted (git walk)" tools/*.py` -> filewalk.py 134 (history), three test
  docstrings.
- Re-run for counts, same wrapper, niced, one at a time, load 23: `test_leakscan` Ran 508 tests,
  OK, exit=0 (90 s); `test_conflictscan` Ran 103 tests, OK, exit=0 (32 s). Sibling's counts at
  78bf586e: 46/112/278/481/92; mine at 8ddc6730/c87851f0: 48/114/345/508/103.
- To copy the house form of a closing Status line: `grep -h -m1 "^\*\*Status"
  docs/reviews/2026-11-2[0-9]*.md` (first Status line of each file, nothing else read).

### Result of the reconcile
- No finding formed at reconcile; none withdrawn; no severity moved. WP1's reach sharpened (the
  reporting child publishes a plain tree, so limb 1 does not reach it as described; limb 2 and
  WP2 can). WP6's counsel extended to both walks. Two observations outside the delta named.
- Final verdict: Not ready to use (as the publish gate the changelog offers), 1 MAJOR, 6 MINOR,
  2 NIT. NOT DONE: `/security-review` (grounds in act 1, V6).
- 2026-12-27T17:0xZ: act 2 appended to the brief below a second `---`; Status line updated; my
  lines <= 100 columns; the floor's scanners run on the brief file alone all print a pass line.
- Scratch (`<SCRATCHPAD>/reviewer`) deleted whole. Worktree change: the brief only.
- `pathscan --root <WORKTREE> <brief>` (the file named directly): 4 `missing-path` notes, all
  probe-tree paths quoted in my findings (`.vscode/notes.txt`, `vendor/lib/config.txt`,
  `.vscode/open.txt`, `.vscode/launch.json`). pathscan is warn-only on the floor and leaves
  review records out of its whole-tree run by default (the floor's run earlier opened 71
  Markdown files, records excluded), so the floor is unaffected. Left as written.
- 2026-12-27T17:00Z: act 2 saved. End of log.
