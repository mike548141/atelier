# Cold pass — `namescan`: the re-check of its two fixed MAJORs and the repairs beside them (`160/1410`)

**Board:** `docs/roadmap/160-doctrine-review-owed/1410-rule-4-cold-pass-queued-namescan.md`
**Status:** QUEUED, 2027-01-02 UTC — briefed, not started; waiting on the principal's approval of
the review tier. No pass, no review-tier model and no cold read has been started.

Briefed 2027-01-02 UTC by a headless Opus 5.6 brief-writer (transcript `d293351f`, messaging name
`atelier-f6`), started by a fleet health sweep, writing this brief only. It runs only in a drain
the principal orders.

Started by: c569bb71-4321-4a72-949f-63b12b8cb34e

**Pass type:** a re-check of fixes, code and text, cold, per `docs/method/REVIEW.md` rule 4 and
§ *When a finding is fixed before use, and when fixes earn a re-check*. `namescan` is a gate every
public child repo inherits, which is doctrine by function (rule 3), so every finding is the
principal's to decide.
**The question:** were the named findings really fixed, did a fix break or hide something, and what
did the changed code and text add that no pass has seen? A fresh sweep of the whole scanner for
minor points is not the point of this pass.
**Tier:** Fable, the newest version there is, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Effort:** `high`, named before the reviewer is spawned and read back from the reviewer's own
transcript before its verdict is accepted (§ *The reviewer's effort*).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Finding prefix:** `NR` (`NR1`, `NR2`, …; no use in the repo when this brief was written). Confirm
it is still free and say so in the verdict. The earlier pass used `NS`; keep those ids for its own
findings.
**Extent:** one reader, one undivided read: four fix commits and one later commit that reworked a
fix, a 359-line scanner and its tests, two functions of the message reader, one note in the marker
reader, one registry entry, and short passages in three pages.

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
- **Authors of what was fixed:** queue run `d0ca5d24` and the worker it dispatched (2026-11-09 UTC).
- **Who wrote this brief:** brief-writer `d293351f` (Opus 5.6). It wrote no part of the subject.
  **Off-tier for review, disclosed: it forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** every session named above and everything it
  started or instructed; everyone the item names, which adds the earlier brief-writer `51ccf0f9`,
  the session that started it (`58027096`), the drain `21a271a5`, the orchestrator it started and
  the earlier pass's reviewer; any other session that wrote or instructed a commit on the subject's
  paths; `d293351f`; and `c569bb71-4321-4a72-949f-63b12b8cb34e`, which started it, with every
  brief-writer that sweep started. Whoever takes the pass checks its own id against this rule and
  says so in the claim.
- **Who reviews:** one fresh Fable session or subagent started for this pass alone, by a session
  that passes rule 4's criterion, and that has not reviewed this scanner before. An off-tier
  orchestrator may hold the context partition and commit the records only if it forms no finding,
  writes no severity, and is disclosed in the claim, the pointer and the verdict, with its spawn
  prompt, barred-set choice and release message in the verdict's provenance (path placeholders in
  this public repo).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch prompt:
  the item and its words, the repair notes quoted, the method, the landing steps, where the held
  sibling goes, and a note from the orchestrator (that this is a re-check and what that scopes; that
  the other repairs on the item are in scope; that the places still unread are with the principal
  and outside the delta; that examples are made up; who is barred; that the effort is named), with
  rules on how the brief addresses the reviewer. No author session contacted it.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account and verdict material met before
  writing): the item in full, its review-bar note included; **the earlier pass's brief, verdict,
  reconcile and folded sibling**; the message bodies of `6aadf82c`, `2e8a0b96`, `90976c66`,
  `bc6299a7`, `a84bc830` and `8f1b44a4`; the `CHANGELOG.md` entries on these repairs; lines of
  `320/550`, `420/060` and `420/080` that name this scanner; **the queued brief on `160/1390`, its
  session file and its held sibling**, which cover the message reader this scanner rests on. It
  read the diffs of the fix commits and ran probes of its own in throwaway repos. Its harness also
  loaded user-level instruction files holding private context this brief does not carry. The claims
  and assumptions below were written after that reading and may overlap it; weigh them as possibly
  framed. What its probes returned, and every question it formed, is in the held sibling.

## The subject, pinned

**Pinned at `6350adee`** (`main`, 2027-01-02). Confirm your tree holds it and that the subject has
not moved since:

```
git merge-base --is-ancestor 6350adee HEAD; echo "exit=$?"
git log --oneline 6350adee..HEAD -- tools/namescan.py tools/test_namescan.py \
  tools/commitmsg.py tools/test_commitmsg.py tools/allowmarker.py tools/test_allowmarker.py \
  tools/leakscan.py tools/floor.py tools/README.md docs/method/PROPAGATION.md \
  .githooks/commit-msg
```

The second line printed nothing when this brief was written. If it prints commits, whoever takes
the pass moves the pin to its own starting `HEAD` in its claim and lists them there, so that one
fixed commit is judged and the verdict names it.

**The fix commits**, in order:

| Commit | What it repaired here | Read it with |
|---|---|---|
| `6aadf82c` | `NS1`; `NS2`, its wording half; `NS9` | `--path tools/namescan.py --path tools/test_namescan.py --path tools/commitmsg.py --path tools/test_commitmsg.py --path tools/floor.py --path tools/README.md` |
| `2e8a0b96` | `NS7` | `--path tools/commitmsg.py --path tools/test_commitmsg.py` |
| `90976c66` | `NS3`, `NS4`, `NS5`, `NS8`; `NS10`, one half | `--path tools/namescan.py --path tools/test_namescan.py --path tools/commitmsg.py --path tools/allowmarker.py --path tools/test_allowmarker.py --path tools/README.md --path docs/method/PROPAGATION.md` |
| `bc6299a7` | `NS3` and `NS10`, the `tools/floor.py` halves | `--path tools/floor.py` |
| `d81e905e` | reworked the note that `NS8`'s fix had changed | `--path tools/allowmarker.py --path tools/test_allowmarker.py` |

The command is `python3 tools/coldsweep.py --root . --commit <sha>` and then the paths. It prints
the subject, stat and diff. Plain `git show <commit>`, and `git log` with bodies, are barred until
act 2: they print the author's account before the diff (rule 1). `90976c66` also repaired
`pdlistscan`, which is another item's subject. **Judge the code and text as they stand at the
pin**, whichever commit wrote them.

**The subject:**

| What | Where |
|---|---|
| The reading of glued names | `tools/namescan.py`: `_SEAM_RX`, `_CAMEL_RX`, `seam_forms`, `_scan_line` |
| The exemption | `tools/namescan.py`: `ALLOW_RX`, `exempted`, and its three callers; `tools/commitmsg.py`: `body`, beside `subject` |
| What it says it does and does not read | the docstring of `tools/namescan.py`; `tools/README.md` § *namescan.py*; the comment on the `namescan` entry in `tools/floor.py`; `docs/method/PROPAGATION.md` § *Report without harming the parent*, the bullet *Check before merging*; what the scanner prints |
| The range read, as far as this scanner rests on it | `tools/commitmsg.py`: `commits` |
| The note on a broken marker | `tools/allowmarker.py`: `_note_unparseable` and `_glued_shown`, for a marker that takes no scope |
| The registry entry | `tools/floor.py`: the `namescan` entry's comment and its `declares` |
| The tests | `tools/test_namescan.py`; the parts of `tools/test_commitmsg.py` and `tools/test_allowmarker.py` that the fix commits added |

**Read for the contract, not judged as the subject:** `leakscan`'s `load_local_terms`,
`scan_lines`, `derived_form_regex` and `_term_hit`, which say what an entry in the term list may
be; `.githooks/commit-msg`; `docs/method/GUARDS.md` § *Which commits the hook plane reaches*;
`docs/method/PROPAGATION.md` § *The route*, rule 2. A disagreement between one of these and the
subject is a finding, whichever side is wrong.

## The acceptance test

Judge the fixes against these, and judge separately whether each was the right fix:

- **A name on the term list is found in the branch name and the title, in the spellings a person or
  an agent would give it there**, or the scanner says which spellings it cannot find.
- **A reader of any page or any printed line can tell what was not read.** No line that says
  "clean" is stronger than what the run read.
- **Nothing in a title exempts that title**, and an exemption is one somebody meant to write.
- **The check does not print the name it guards**, on any channel.
- **Once it blocks, it does not stop ordinary titles and branches** that name nobody.

The principal's words that commissioned the check, 2026-11-09, asked which of six to build: *"all
six, warnings at first and then move to blocking action. With a staggered turn on of each so they
dont all hit at once"*. The harm it answers is in `docs/method/PROPAGATION.md` § *The route*, rule
2: a private name on a published surface, which "cannot be retracted". The design, the date and the
fixes are the runs' own, not his words.

## Why it earns a re-check

- **What rests on it:** on 2027-05-03 the message plane turns from warning to blocking with no edit,
  in every repo that declares itself public. From then a clean line is read as permission to push.
- **Worst failure:** a private name is published in a branch name or a title under a clean line, and
  cannot be taken back.
- **Why nothing else would show it:** a name can be spelled in open-ended ways, and a miss prints
  the same clean line as a true clean.

## The claims the fixes make

Extracted from the code, tests and pages, not evaluated. They are the authors' claims to test, not
settled scope. Name your own load-bearing assumptions first (lens 1).

**Glued names (`NS1`)**
- A ref glues words with `_`, digits and case changes, which the engine's word boundary does not
  split, and has no space for a two-word term.
- So the listed terms are also read over the title and the branch with those seams opened into
  single spaces, and again with camel-case seams opened.
- The first of those two forms keeps a term that is itself camel-cased whole.
- A word that only contains the term is not a hit. A spelling already found is counted once.
- Only the listed terms are read that way; the structural shapes are read as before.
- Over 24 child repos, 2,877 recent titles and ref names gave no new hit.

**What is not read (`NS2`, `NS3`)**
- A pull-request title; a ref named at push, renamed after its commits, or made after a commit on a
  detached HEAD; a commit replayed by rebase or cherry-pick; any commit in a clone without the hook.
- The CI plane holds no term list by design: it sees structural shapes, not names.
- A clean line covers this commit's title and the branch checked out, no more.

**The exemption (`NS4`)**
- It is read from the message body only, its reason on the marker's own line.
- The title is not read for it, so a subject cannot exempt itself. A bare marker exempts nothing.
- No message in 24 child repos or here carried the marker, so no exemption changed.

**The rest**
- The branch and range tests assert the finding line, so they can fail (`NS5`).
- A range is read as revisions only (`NS7`); history is read as git stored it (`NS9`).
- The note on a broken marker that takes no scope stops at its colon, so it echoes no name (`NS8`).
- `PROPAGATION.md` says what reads a title and a branch and what nothing reads; the registry entry
  cites § *The route* (`NS10`).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** The two opened forms cover the spellings a listed name takes in a branch or a title. Build
  the matrix: every kind of entry the term list accepts, against every spelling that kind of entry
  would be given in a ref, in both the message plane and the range plane. Record hit or miss for
  each cell, now and on the tree before the fix.
- **A2.** Opening the line cannot lose, hide or merge a finding that the plain reading had, or two
  that are different.
- **A3.** Opening the line adds no finding on ordinary titles and branches. Measure it, with lists
  of the kinds of word a real list could hold, over titles that name nobody.
- **A4.** What the scanner calls the title is what the world sees as the title, and what it calls
  the body is the rest. Compare with git and with what a forge shows.
- **A5.** An exemption found in the body was meant, and reaches no further than its author would
  expect.
- **A6.** The list of what is not read is complete, true on this machine's git, and the same
  everywhere it is stated. Drive each way a commit, a branch or a title comes to exist, and record
  whether the check ran.
- **A7.** No page, comment, help text or printed line still promises more than that, in this
  scanner's own section or anywhere else in the repo that names it.
- **A8.** No channel prints a listed name: findings, notes, errors, `--json`, and a broken scan.
- **A9.** The tests would notice. Break one thing at a time in a scratch copy and record which go
  red, for each fix.
- **A10.** No title, branch name, range or list entry makes the scanner hang, run something it
  should not, or end in an exit code that reads as clean.

## Scope

The fixes, whole: the intent behind each, its decisions and assumptions, its code, its tests, its
text and its behaviour. The lenses organise it; they do not bound it. What a fix changed and nobody
has reviewed is in scope even where no finding asked for it. Anything not named a non-goal is in
scope, and a non-goal that fences off the risk is a finding.

**Non-goals:**

- **Whether to read the places still unread**, and whether to hold the dates of the warning checks.
  Both are with the principal (`420/080`). Whether the statement of what is unread is true and
  complete is in scope.
- **How the message plane decides which lines git will keep** (`160/1390`, briefed on its own). Take
  what `read_message` returns as given, and report only what reaches this scanner's answer.
- **`quotescan` and `leakscan --messages`** as scanners (`160/1420`), and `pdlistscan` (`160/1340`).
- **The coverage line's form** (`160/1380`), though not whether what it says here is true.
- **The reading of the message body for names and credentials** (`320/550`), except what the fixes
  changed in it.

A fault in any of these that reaches one of the fixes is a finding. A MAJOR met outside the delta is
still reported, marked as outside it.

## The four lenses

1. **Approach & assumptions.** Is opening the line the right design, against widening each listed
   term, or both? Is stating a gap a fix for it, when what it guards against cannot be undone? Is a
   commit-time check the right place for each thing it claims?
2. **Correctness & quality.** Drive the tracked hook with real commits; do not reason about it. Build
   the repos under a throwaway `HOME`, with a made-up term list named by `ATELIER_LEAKSCAN_TERMS` and
   a config that declares the repo public, or the scanner is out of scope and proves nothing.
3. **Completeness / harvest.** Every kind of list entry, every way a ref or title is made, every page
   that says what this check reads (V3). One home for each fact (V4); the pages agree with the code
   and each other (V5), and each cross-reference reaches the rule it names.
4. **Security & privacy**, mandatory. Treat the title, the branch name and the message as written by
   someone who wants a name to land unread, and then by someone in a hurry who does not. Then the
   other way: what the scanner prints into a terminal or a public CI log. Check the likely vectors
   against open catalogues (OWASP Top 10 and ASVS; CWE-20, CWE-88, CWE-117, CWE-176, CWE-178,
   CWE-184, CWE-532, CWE-1333), not from memory. `/security-review` reads a pending diff and this
   pass has none: aim it at the files by adding them to an empty scratch repo, or discharge it in one
   line with grounds. Never run it with this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## The fixes to confirm

This is **act 2 work**: a prior verdict may not be opened before act 1 is committed. In act 1, judge
the code and text as they stand, so that your own view of each fix exists first.

In act 2, open `docs/reviews/2026-11-14-0239-namescan-private-names-branches-titles-cold.md`, find
the findings, and say of each whether it is **fixed as counselled, fixed another way, partly fixed
or not fixed**, with the evidence. Re-drive the finding's own probe on the pin, and on the tree
before the fix to show that the probe still tells them apart.

| Finding | Fixed in |
|---|---|
| `NS1`, a MAJOR | `6aadf82c` |
| `NS2`, a MAJOR, its wording half only | `6aadf82c` |
| `NS9` | `6aadf82c` |
| `NS7` | `2e8a0b96` |
| `NS3`, `NS10` | `90976c66` and `bc6299a7`, a half each |
| `NS4`, `NS5` | `90976c66` |
| `NS8` | `90976c66`, reworked by `d81e905e` |
| `NS6`, `NS11` to `NS14` | no repair note on the item; say where each stands |

**For `NS1` and `NS2`, each on its own, also say** whether what the finding was about is now safe to
rely on, whether the fix was narrower than the finding, and what the fix put in its place that could
fail silently. Say whether anything in the fixes as built bears on the 2027-05-03 date. The other
repairs need their evidence and one line each.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2027-01-02 UTC at `6350adee`, from the
worktree root, with Python 3.14.6 and git 2.50.1 (Apple Git-155); its results are in the held
sibling. Read exit codes explicitly. Check `uptime` first.

```
(cd tools && nice -n 10 python3 -m unittest test_namescan); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_commitmsg); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_allowmarker); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_floor.MsgPlaneTest); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_floor.FourthRenderStateTest); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_floor.DeclarationRegistryTest); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_floor.DeclarationReaderTest); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_precommit.CommitMsgHookTest); echo "exit=$?"
python3 tools/namescan.py --selftest; echo "exit=$?"
python3 tools/namescan.py --range pushed --root . --warn; echo "exit=$?"
python3 tools/namescan.py --range HEAD --root . --warn; echo "exit=$?"
python3 tools/namescan.py --range nosuch..HEAD --root . --warn; echo "exit=$?"
python3 tools/namescan.py --range=--output=<scratchpad>/w.txt --root . --warn; echo "exit=$?"
python3 tools/floor.py --plane msg --list --root .; echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2027-01-02-1230-namescan-major-fixes-recheck-cold.md \
  --commit 6aadf82c --commit 2e8a0b96 --commit 90976c66 --commit bc6299a7 --commit d81e905e
```

The `nosuch` and `--output` lines are meant to refuse, and the second must write no file. Use the
dotted names only from inside `tools/`, as above: `python3 -m unittest tools.test_<name>` raises
`ModuleNotFoundError` here.

**That the tests fail on the code before each fix** is a recorded proof. Re-drive it:

```
mkdir -p "<scratchpad>/b1" "<scratchpad>/b2"
git archive 6aadf82c^ tools | tar -x -C "<scratchpad>/b1"
git archive 90976c66^ tools | tar -x -C "<scratchpad>/b2"
cp tools/test_namescan.py "<scratchpad>/b1/tools/test_now.py"
cp tools/test_namescan.py "<scratchpad>/b2/tools/test_now.py"
(cd "<scratchpad>/b1/tools" && nice -n 10 python3 -m unittest test_now); echo "exit=$?"
(cd "<scratchpad>/b2/tools" && nice -n 10 python3 -m unittest test_now); echo "exit=$?"
```

The checklist line prints the reviewer's checklist: work through it. Every "probed", "measured" and
"no message carries it" in the code's comments, the pages and the item is a recorded proof in scope
(V2), the two probes over 24 child repos among them. List any that cannot be re-driven, with the
reason.

**Live reads, all read-only:** this repo's own history, refs and pull-request list
(`gh pr list --state all --json number,title,headRefName`); the local child checkouts, for recent
titles and ref names read by the scanner's own functions, and for whether each carries the
`commit-msg` hook. Report those by count alone, and name no repo.

**NOT RUN, and not to be run:** a commit, a branch, a push, a pull request or a hook install in any
real repo or on GitHub. Build each in a throwaway repo with a throwaway bare remote, and say in the
verdict what the real one would have shown.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why.
- **The machine's term list is private.** The scanner may load it for a count. Never open, print,
  quote or count it by term, and write no term anywhere. Every probe of spelling uses a made-up list
  in your scratchpad. If a real run's output shows what looks like a term, stop, record it by shape
  only, and do not paste the output.
- Build every repo, hook and message under your scratchpad, with a throwaway `HOME` and
  `GIT_CONFIG_NOSYSTEM=1`, and delete them when you finish. Your own shell may already hold a
  `GIT_EDITOR`: read it, and set or unset it in each probe on purpose.
- Your review worktree is read-only to you except for THIS file. Other sessions are live on this
  machine: touch nothing outside your worktree and scratchpad, and stop only processes you
  started, by the process id you recorded, never by name.
- Give a probe of slow input its own limit (`ulimit -t`), so a hang is a result and not a stall.
- Run the worktree's own copies (`python3 tools/<x>.py`), never an installed tool by bare name.
- Use made-up names only, and quote no line from a child repo.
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
under `docs/roadmap/` beyond its title, `160/1410` above all; `CHANGELOG.md`, whose entries carry
the authors' account of each change; and every commit's message body. A probe that reads this repo's
history through the tool under test reads messages by machine; print counts from it, not text.

The subject's own comments, tests and pages cite earlier findings by id (`160/1410 NS1`) and say why
the code is as it is. That is the subject, and reading it is never barred. Treat each as a claim,
and do not follow the id to its verdict before act 2.

The held sibling, `2027-01-02-1230-namescan-major-fixes-recheck-cold.deferred.md`, is kept outside
the tree and released to you once act 1 is committed. Do not look for it.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root "<your worktree>" \
  --also-exclude docs/roadmap \
  --also-exclude docs/reviews \
  --also-exclude docs/sessions \
  --also-exclude CHANGELOG.md \
  "<pattern>"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the pin and the empty since-line, reproduce the re-run lines, and print the checklist.
2. **Act 1.** Name your own assumptions; then the glued names, the exemption, the statement of what
   is not read, the smaller repairs and the pages; then the four lenses, A1–A10 and V1–V7. Write
   each part down before the next is opened. Findings are numbered `NR1`…, each with its evidence
   and a counselled fix, below a `---` divider in this file, with a provisional verdict. The
   orchestrator commits them unrevised. That commit is the point after which barred material may be
   read.
3. **Act 2.** Confirm the fixes as the table above asks. Read the repair notes on the item and the
   `CHANGELOG.md` entries for the fix commits, and say where the code and its record disagree. Then
   the released sibling: say for each seeded question whether act 1 already answers it, and add any
   finding it surfaces as formed at reconcile.
4. **The effort is read back** (§ *The reviewer's effort*) before the verdict is accepted.
5. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md` § *The
   lifecycle* step 3): one verdict for the whole subject, with a line of its own for `NS1` and one
   for `NS2`, naming each new finding's class (issue, or which kind of risk) as § *When a finding is
   fixed before use* asks, and saying whether the chain of passes on these fixes closes here. Record
   your method beside the findings: what you examined, in what order, for which check, each with its
   exact command or file and line and its result, and what you left out and why.
6. The sibling is folded in below the verdict, verbatim, and the held copy deleted once the fold is
   checked.
