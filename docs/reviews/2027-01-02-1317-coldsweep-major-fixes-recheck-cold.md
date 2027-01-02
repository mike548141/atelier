# Cold pass — `coldsweep`: the re-check of its fixed MAJORs, records outside `docs/` and records in a nested repository (`160/240`)

**Board:** `docs/roadmap/160-doctrine-review-owed/240-rule-4-cold-pass-queued-coldsweep.md`
**Status:** QUEUED, 2027-01-02 UTC — briefed, not started; waiting on the principal's approval of
the review tier. No pass, no review-tier model and no cold read has been started.

Briefed 2027-01-02 UTC by a headless Opus 5.6 brief-writer (transcript `dc29e22f`, messaging name
`atelier-fa`), started by a fleet health sweep, writing this brief only. It runs only in a drain
the principal orders.

Started by: c569bb71-4321-4a72-949f-63b12b8cb34e

**Pass type:** a re-check of fixes, code and text, cold, per `docs/method/REVIEW.md` rule 4 and
§ *When a finding is fixed before use, and when fixes earn a re-check*. The tool puts rule 2 into
code, so it is doctrine by function (rule 3) and every finding is the principal's to decide.
**The question:** were the named findings really fixed, did a fix break or hide something, and what
did the changed code and text add that no pass has seen? A fresh sweep of the whole tool for minor
points is not the point of this pass.
**Tier:** Fable, the newest version there is, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Effort:** `high`, named before the reviewer is spawned and read back from the reviewer's own
transcript before its verdict is accepted (§ *The reviewer's effort*).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Finding prefix:** `KS` (`KS1`, `KS2`, …; no use in the repo when this brief was written). Confirm
it is still free and say so in the verdict. The earlier pass used `SW`; keep those ids for its own
findings.
**Extent:** one reader, one undivided read: two fix commits and one later change to the same file.

## You rely on the tool you are judging

Every cold reviewer searches the tree with `tools/coldsweep.py`, and so do you (rule 2). If it has
the fault you are looking for, it could show you a barred record and say that it had not. So do not
take its word for anything until you have checked it by means that do not use it. Run these first,
from your worktree's root, before any sweep:

```
# a. Git's own count of the tracked files the bar should cover, against the tool's.
git ls-files -- docs/sessions docs/ROADMAP-DONE.md \
  docs/roadmap/990-done-before-the-split docs/reviews | wc -l
python3 tools/coldsweep.py --root . --list-barred; echo "exit=$?"
# b. Is another repository nested in your tree? No output means none.
find . -mindepth 2 -name .git -prune -print
# c. One harmless word, searched by git and by the tool: the two file lists must be the same.
git grep -l -E 'coldsweep' -- ':/' ':(top,exclude)docs/sessions' ':(top,exclude)docs/reviews' \
  ':(top,exclude)docs/ROADMAP-DONE.md' ':(top,exclude)docs/roadmap' ':(top,exclude)CHANGELOG.md' \
  | sort > "<scratchpad>/by-git.txt"
python3 tools/coldsweep.py --root . --also-exclude docs/roadmap --also-exclude CHANGELOG.md \
  'coldsweep' 2> "<scratchpad>/said.txt" | cut -d: -f1 | sort -u > "<scratchpad>/by-tool.txt"
diff "<scratchpad>/by-git.txt" "<scratchpad>/by-tool.txt"; echo "exit=$?"
cat "<scratchpad>/said.txt"
```

Then plant your own. In an empty repo under your scratchpad, put files holding a made-up word where
the bar should reach and where it should not, list them with `find`, search for the word with the
tool, and compare the two lists. Each planted file must be either shown or held back as you
expected. That is the method for every shape you test below: **the planted list is the evidence, and
the tool's closing line is only a claim.**

If a, b or c disagrees and you cannot account for it, stop using the tool: search with `git grep`
and the exclusions in c for the rest of the pass, disclose that, and report the disagreement as a
finding. Git's exclusions see tracked files only, so name what that leaves unsearched.

To read a commit without the tool and without its message: `git diff <sha>^ <sha> -- <paths>`, which
prints no message, and `git diff-tree --no-commit-id --name-only -r <sha>` for the file names. Use
them to check what `--commit` shows and leaves out.

## The reviewer's effort

A verdict whose effort was not read back is not accepted.

1. **Before the spawn**, the orchestrator sets the effort to `high` for the reviewer itself. A
   subagent on another model does not reliably take its parent session's setting. Say in the claim
   how it was set.
2. **After act 1 is saved, and again before the fold**, the orchestrator reads the effort each
   step recorded in the reviewer's own transcript
   (`<Claude config dir>/projects/<folder>/<session>/subagents/agent-<id>.jsonl`, or the session's
   own `.jsonl` where the reviewer is a session). This prints no message text:

   ```
   python3 - "<the reviewer's transcript>" <<'PY'
   import collections, json, sys
   c = collections.Counter()
   for line in open(sys.argv[1], encoding="utf-8"):
       r = json.loads(line)
       if r.get("type") == "assistant":
           c[((r.get("message") or {}).get("model"), r.get("effort"))] += 1
   print(dict(c))
   PY
   ```

   Every row must name the review-tier model and `high`. The output goes into the verdict's
   provenance as it stands.
3. **Any row at another effort, or with none recorded:** the verdict is not accepted. Stop, leave
   the records as they are, and put it to the principal on the item. Never relabel it.

## Spawn provenance

- **Authors of the fixes:** queue run `b961d970` and its workers (2026-12-20 UTC); queue run
  `79165f65` and its workers (2026-12-27 UTC).
- **Authors of what was fixed:** the session that built the tool on 2026-08-17 (worktree
  `rulings-0817`), and queue run `722ac2e2` with its workers (2026-11-09 UTC), which wrote the
  present default of `--commit`.
- **Who wrote this brief:** brief-writer `dc29e22f` (Opus 5.6). It wrote no part of the subject.
  **Off-tier for review, disclosed: it forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** every session named above and everything it
  started or instructed; everyone the item names, which adds the 2026-08-17 brief-writer, and the
  reviewer and orchestrator of the earlier pass (worktree `cold-run-0817-1321`); any other session
  that wrote or instructed a commit on the subject's paths; `dc29e22f`; and
  `c569bb71-4321-4a72-949f-63b12b8cb34e`, which started it, with every brief-writer that sweep
  started. Whoever takes the pass checks its own id against this rule and says so in the claim.
- **Who reviews:** one fresh Fable session or subagent started for this pass alone, by a session
  that passes rule 4's criterion, and that has not reviewed this tool before. An off-tier
  orchestrator may hold the context partition and commit the records only if it forms no finding,
  writes no severity, and is disclosed in the claim, the pointer and the verdict, with its spawn
  prompt, barred-set choice and release message in the verdict's provenance (path placeholders in
  this public repo).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch prompt:
  the item and its repair notes quoted, the method, the landing steps, where the held sibling goes,
  and a note from the orchestrator (that this is a re-check and what that scopes; that the other
  repairs on the item are in scope; who is barred; that the brief must say the reviewer relies on
  this tool and give a check that does not; that the effort is named), with rules on how the brief
  addresses the reviewer. No author session contacted it.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account and verdict material met before
  writing): the item in full, its review-bar note included; **the earlier pass's brief, verdict,
  reconcile and folded sibling**; the message bodies of both fix commits; the `CHANGELOG.md` entries
  on these repairs; the items `160/410`, `160/930` and `160/1210` in full and part of `160/1180`;
  the queued brief on `160/1240` and its held sibling, read for form. It read the diffs and ran
  probes of its own in throwaway repos. Its harness also loaded user-level instruction files holding
  private context this brief does not carry. The claims and assumptions below were written after
  that reading and may overlap it; weigh them as possibly framed. What its probes returned, and
  every question it formed, is in the held sibling.

## The subject, pinned

**Pinned at `4834d18e`** (`main`, 2027-01-02). Confirm your tree holds it and that the subject has
not moved since:

```
git merge-base --is-ancestor 4834d18e HEAD; echo "exit=$?"
git log --oneline 4834d18e..HEAD -- tools/coldsweep.py tools/test_coldsweep.py tools/README.md \
  tools/checklist.py docs/method/REVIEW.md skills/review/brief.md
```

The second line printed nothing when this brief was written. If it prints commits, whoever takes
the pass moves the pin to its own starting `HEAD` in its claim and lists them there, so that one
fixed commit is judged and the verdict names it.

**The commits**, in order:

| Commit | What it did here |
|---|---|
| `e2e9ff37` | repaired `SW2` and `SW3`, the two MAJORs |
| `ed452d75` | repaired `SW5`, `SW6`, `SW7`, `SW10`, `SW11` and the `tools/README.md` half of `SW8` |
| `bc0b87bb` | a later repair for another item (`160/1180`): `--commit` warns of an empty `--also-exclude`. Only its lines in the three files below |

Read each with `python3 tools/coldsweep.py --root . --commit <sha> --path tools/coldsweep.py --path
tools/test_coldsweep.py --path tools/README.md`, or with the plain `git diff` above. **Keep the
`--path`s:** without them the first commit also prints its `CHANGELOG.md` entry, which is barred
until act 2. Plain `git show <commit>`, and `git log` with bodies, are barred until act 2: they
print the author's account before the diff (rule 1). **Judge the code and text as they stand at the
pin**, whichever commit wrote them.

**The subject:**

| What | Where |
|---|---|
| Where the records are | `tools/coldsweep.py`: `docs_dir`, `ConfigError`, `under_docs`, `default_barred`; `Config.load` and `validate` in `tools/floor.py`, which it says it follows |
| The bar inside a nested repository | `walk_counted`, `walk`, and how `_main` calls them |
| What a run says about itself | the closing line, the `--include-barred` banner, the two empty-bar warnings (`_warn_empty_bars` is one), `--list-barred`, the unread-file lines, the stream each goes to, and the exit codes |
| The commit view, as the fixes changed it | `show_commit`: `board`, `include_barred`, `also`, and the lists on its closing lines |
| What the tool says it does | its docstring and `--help`; `tools/README.md` § `coldsweep.py`; `REVIEW.md` rule 2's two paragraphs on the tool; `skills/review/brief.md` item 1 |
| The tests | the tests those commits added or changed in `tools/test_coldsweep.py`, and the in-tool `--selftest` |

## The acceptance test

Judge the fixes against these, and judge separately whether each was the right fix:

- **No default run prints a line of a record that rule 2 bars without saying so.** That holds
  wherever the repo keeps its records, and for every repository in the tree.
- **What the run says it excluded is what it excluded.** Where it cannot know, it says that, where a
  reviewer will see it, or it stops.
- **A reviewer who follows the brief's command gets the bar the brief declares.**
- **An honest sweep is not stopped or misled**: a clean result means that everything not barred was
  searched.
- **The pages and the code say the same thing.**

The tool was commissioned on 2026-08-17 by the option the principal picked, *"Build a guard"*, which
its board item (`290/040`, barred until act 2) records as ruled. The repairs were approved on
2026-12-15, in an answer to a session's question, as plain repairs (`420/060`, barred likewise). The
design of each fix is the runs' own, not his words.

## Why it earns a re-check

- **What rests on it:** the independence of every cold review in every repo that uses this doctrine.
- **Worst failure:** a barred record is shown, and the output says it was not.
- **Why nothing else would show it:** the reviewer cannot tell what it was not meant to see, and the
  closing line is the only account of the run that reaches the verdict.

## The claims the fixes make

Extracted from the code, tests and pages, not evaluated. They are the authors' claims to test, not
settled scope. Name your own load-bearing assumptions first (lens 1).

**Where the records are (`SW2`)**
- The barred and board paths are read under the tree the repo's `.atelier-floor.json` declares, "as
  the floor reads it", in a sweep and in `--commit`.
- A config that cannot say where the records are ends the run with exit 2.
- If the default bar covers no file, stderr says so, and the exit code does not change.

**Nested repositories (`SW3`)**
- A directory below the root that holds a `.git` is a repository of its own. The bar is applied
  again at its top, from its own config, so its copy of a barred file is never an ordinary hit.
- Those files are counted on the closing line and in `--list-barred`.
- `--also-exclude` stays relative to `--root`.
- Files git ignores are still searched, which the repair note says is the other half of the counsel
  and was not built.

**What a run says (`SW5`, `SW6`, `SW7`, `SW10`, `SW11`)**
- A sweep prints its hits, and only its hits, on stdout. The banner comes before them, on stderr.
- A file that cannot be read is named, is not counted as searched, and makes the run exit 2.
- `--include-barred` lifts the default bar only. Every `--also-exclude` still holds and is named.
- A passing selftest prints no error lines, and each repair has a test.
- The two overclaims `SW10` named are true now.

**Recorded, not in the code**
- Over 24 child repos, none gets the new warning and one now bars files in a nested repository.
- The new tests fail on the old code.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** A `.git` entry marks every copy of a repo's records that can sit under a root, and nothing
  else. Take each way such a copy comes to be there, and each thing a `.git` can be.
- **A2.** The declared tree is where the records are, for the whole of what the run reads. Take the
  values a config can hold, the forms a tree can take on disk, and a repo whose records have moved.
- **A3.** "As the floor reads it" is true: the two readers agree on every config, good or bad.
- **A4.** Each repository in the tree gets its own bar and no other's, however they are nested.
- **A5.** A nested repository's config can be trusted to place its bar, and to stop the run when it
  is broken.
- **A6.** A pass-specific bar, given by `--also-exclude`, protects the reviewer as the default bar
  does. That is how every brief bars the board item under review.
- **A7.** The warning, the closing line and the exit code together tell a reviewer when the bar did
  not land. Include a partly covered bar, and a reviewer who pipes, redirects or drops a stream.
- **A8.** "Could not read" covers everything that was not searched.
- **A9.** `--commit` and a sweep give one answer about the same repo, and its closing lines name
  everything it left out and everything it showed.
- **A10.** The tests would notice. Break one thing at a time in a scratch copy and record which go
  red, for each fix.
- **A11.** Every page that describes the bar says what the code does, and the command each page
  tells a reviewer to type gives that bar, in this repo and in a child.

## Scope

The fixes, whole: the intent behind each, its decisions and assumptions, its code, its tests, its
text and its behaviour. The lenses organise it; they do not bound it. What a fix changed and nobody
has reviewed is in scope even where no finding asked for it. Whether leaving out the part of the
counsel named above leaves `SW3` open is in scope. Anything not named a non-goal is in scope, and a
non-goal that fences off the risk is a finding.

**Non-goals:**

- **The guards `--commit` already had** before these commits (the body never printed, the board left
  out by default, the injection guards): an earlier pass probed them and returned no MAJOR on them.
  What these commits changed in `show_commit` is in scope.
- **Whether a reviewer should be stopped from using plain `grep`**, by a hook or otherwise, and
  which paths rule 2 ought to bar (`SW4`). Those are the principal's choices.
- **The same skip in the floor's own scanners** (`160/410`, apart from `LW2`, which is this fault).

A fault in any of these that reaches one of the fixes is a finding. A MAJOR met outside the delta is
still reported, marked as outside it.

## The four lenses

1. **Approach & assumptions.** Is finding each repository and placing a bar in it the right design,
   against a source that lists only the files this repo tracks? Is a warning right for a bar that
   covers nothing, when the tool exists because reviewers who meant well were not warned?
2. **Correctness & quality.** Drive the real command on planted repos; do not reason about it. Use
   real linked worktrees and submodules as well as a hand-made `.git`.
3. **Completeness / harvest.** Every mode, every shape of repo, every page that describes them (V3).
   One home for each fact (V4); the pages agree with the code and each other (V5), and each
   cross-reference reaches the rule it names.
4. **Security & privacy**, mandatory. What can a file in the tree, a config or a nested repository
   make the tool show, hide or print? What does it print of a path or a line? Check the likely
   vectors against open catalogues (OWASP Top 10 and ASVS; CWE-22, CWE-59, CWE-117, CWE-200,
   CWE-636, CWE-778), not from memory. `/security-review` reads a pending diff and this pass has
   none: aim it at the files by adding them to an empty scratch repo, or discharge it in one line
   with grounds. Never run it with this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## The fixes to confirm

This is **act 2 work**: a prior verdict may not be opened before act 1 is committed. In act 1, judge
the code and text as they stand, so that your own view of each fix exists first.

In act 2, open `docs/reviews/2026-08-17-1000-coldsweep-cold.md`, find the findings, and say of each
whether it is **fixed as counselled, fixed another way, partly fixed or not fixed**, with the
evidence. Re-drive the finding's own probe on the pin, and on the tree before the fix to show that
the probe still tells them apart.

| Finding | Fixed in |
|---|---|
| `SW2`, `SW3`, the MAJORs under re-check | `e2e9ff37` |
| `SW5`, `SW6`, `SW7`, `SW10`, `SW11` | `ed452d75`; the absolute-path half of `SW10` earlier, in `47e8345f` |
| `SW8` | the README half in `ed452d75`; the skill half found already done; the line in the reviews template not landed, held for a batch |
| `SW1`, the third MAJOR | `47e8345f` and `db2c39f9`, for other items. `47e8345f` has had a pass of its own. Say where it stands against the finding's whole text |
| `SW4`, `SW9` | no repair recorded on the item; say where each stands, in one line |

**For `SW2` and `SW3`, also say** whether a default sweep is now safe to rely on, whether the fix
was narrower than the finding, and what the fix put in its place that could fail silently. The
other repairs need their evidence and one line each.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line below, and a to c above, on 2027-01-02 UTC at
`4834d18e`, from the worktree root, with Python 3.14.6 and git 2.50.1 (Apple Git-155); its results
are in the held sibling. Read exit codes explicitly. Check `uptime` first.

```
python3 tools/coldsweep.py --selftest; echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest -b test_coldsweep); echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2027-01-02-1317-coldsweep-major-fixes-recheck-cold.md \
  --commit e2e9ff37 --commit ed452d75 --commit bc0b87bb
```

**That the tests fail on the code before each fix** is a recorded proof. Re-drive it:

```
for c in e2e9ff37 ed452d75; do
  mkdir -p "<scratchpad>/b-$c"
  git archive "$c^" tools | tar -x -C "<scratchpad>/b-$c"
  cp tools/test_coldsweep.py "<scratchpad>/b-$c/tools/test_now.py"
  (cd "<scratchpad>/b-$c/tools" && nice -n 10 python3 -m unittest -b test_now); echo "$c exit=$?"
done
```

The three test runs do not depend on each other and may run side by side. Use the dotted test names
only from inside `tools/`: `python3 -m unittest tools.test_coldsweep` raises `ModuleNotFoundError`
here. The checklist line prints the reviewer's checklist: work through it. Every "pinned by tests"
and "fails on the old code" in the tool, the page and the item is a recorded proof in scope (V2).
List any that cannot be re-driven, with the reason.

**Live reads, all read-only and optional; not run by the brief-writer:** `--list-barred` with
`--root` at the top of other repos on this machine, to re-drive the "24 child repos" claim. It
prints counts and no content. Report counts only: never a repo's name, a path or a line from one.

**NOT RUN, and not to be run:** anything that writes outside your scratchpad and this file. No check
here needs a live write.

## House rules for this run

- Build every planted repo under your scratchpad, with a made-up author and hooks off, and delete
  them when you finish. Restore the mode of any file or folder you made unreadable first.
- Your review worktree is read-only to you except for THIS file. Other sessions are live on this
  machine: touch nothing outside your worktree and scratchpad, and stop only processes you started,
  by the process id you recorded, never by name.
- Run the worktree's own copies (`python3 tools/<x>.py`), never an installed tool by bare name.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether
  the failure was shown happening or is reasoned.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is on
rule 2's barred list. Skip the hand-up pull request step too.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's act-1 findings are committed -->

Barred until act 1 is committed: `docs/sessions/`; every other file in `docs/reviews/`; every item
under `docs/roadmap/` beyond its title, `160/240`, `160/410`, `160/930`, `160/1180` and `160/1210`
above all; `CHANGELOG.md`, whose entries carry the authors' account of each change; and every
commit's message body.

The subject's own comments, tests and pages cite earlier findings by id (`SW2`, `LW2`, `BF4`) and
say why the code is as it is. That is the subject, and reading it is never barred. Treat each as a
claim, and do not follow the id to its verdict before act 2.

The held sibling, `2027-01-02-1317-coldsweep-major-fixes-recheck-cold.deferred.md`, is kept outside
the tree and released to you once act 1 is committed. Do not look for it.

Once the checks at the top agree, sweep with the tool, never with an exclusion of your own making:

```
python3 tools/coldsweep.py --root "<your worktree>" \
  --also-exclude docs/roadmap \
  --also-exclude docs/reviews \
  --also-exclude docs/sessions \
  --also-exclude CHANGELOG.md \
  "<pattern>"
```

Read what it says on stderr every time. `--include-barred` only with disclosure in the verdict. If
any sweep shows you a barred line, write down what you saw and go on: that is a finding about the
tool as well as an exposure to disclose.

## Process

1. Confirm the pin and the empty since-line, check the tool by the means above, reproduce the re-run
   lines, and print the checklist.
2. **Act 1.** Name your own assumptions; then where the records are, the nested repositories, what a
   run says about itself, the commit view, the tests and the pages; then the four lenses, A1–A11 and
   V1–V7. Write each part down before the next is opened. Findings are numbered `KS1`…, each with
   its evidence and a counselled fix, below a `---` divider in this file, with a provisional
   verdict. The orchestrator commits them unrevised. That commit is the point after which barred
   material may be read.
3. **Act 2.** Confirm the fixes as the table above asks. Read the repair notes on the item and the
   `CHANGELOG.md` entries for the fix commits, and say where the code and its record disagree. Then
   the released sibling: say for each seeded question whether act 1 already answers it, and add any
   finding it surfaces as formed at reconcile.
4. **The effort is read back** (§ *The reviewer's effort*) before the verdict is accepted.
5. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md` § *The
   lifecycle* step 3): one verdict for the whole subject, with a line of its own for each of `SW2`
   and `SW3`, naming each new finding's class (issue, or which kind of risk) as § *When a finding is
   fixed before use* asks, and saying whether the chain of passes on these fixes closes here. State
   what the checks at the top returned, and whether the tool showed you anything barred. Record your
   method beside the findings: what you examined, in what order, for which check, each with its
   exact command or file and line and its result, and what you left out and why.
6. The sibling is folded in below the verdict, verbatim, and the held copy deleted once the fold is
   checked.
