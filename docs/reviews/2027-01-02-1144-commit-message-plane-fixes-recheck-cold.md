# Cold pass — the commit-message plane: the re-check of its fixed MAJOR and the repairs beside it (`160/1390`)

**Board:** `docs/roadmap/160-doctrine-review-owed/1390-rule-4-cold-pass-queued-commit-message-plane.md`
**Status:** QUEUED, 2027-01-02 UTC — briefed, not started; waiting on the principal's approval of
the review tier. No pass, no review-tier model and no cold read has been started.

Briefed 2027-01-02 UTC by a headless Opus 5.6 brief-writer (transcript `200fb17f`, messaging name
`atelier-8c`), started by a fleet health sweep, writing this brief only. It runs only in a drain
the principal orders.

Started by: c569bb71-4321-4a72-949f-63b12b8cb34e

**Pass type:** a re-check of fixes, code and text, cold, per `docs/method/REVIEW.md` rule 4 and
§ *When a finding is fixed before use, and when fixes earn a re-check*. The plane is a gate every
child repo inherits, which is doctrine by function (rule 3), so every finding is the principal's to
decide.
**The question:** was the named finding really fixed, did a fix break or hide something, and what
did the changed code and text add that no pass has seen? A fresh sweep of the whole plane for minor
points is not the point of this pass.
**Tier:** Fable, the newest version there is, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Effort:** `high`, named before the reviewer is spawned and read back from the reviewer's own
transcript before its verdict is accepted (§ *The reviewer's effort*).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Finding prefix:** `GK` (`GK1`, `GK2`, …; no use in the repo when this brief was written). Confirm
it is still free and say so in the verdict. The earlier pass used `MP`; keep those ids for its own
findings.
**Size of this pass:** one reader, one undivided read: two fix commits, a 209-line message reader,
a 67-line hook, two refusals in `tools/floor.py`, their tests, and short passages in six pages.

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
  `79165f65` and its workers, which changed the same files on 2026-12-27 UTC.
- **Authors of what was fixed:** queue run `d0ca5d24` and the worker it dispatched (2026-11-09 UTC).
- **Who wrote this brief:** brief-writer `200fb17f` (Opus 5.6). It wrote no part of the subject.
  **Off-tier for review, disclosed: it forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** every session named above and everything it
  started or instructed; everyone the item names, which adds the earlier brief-writer `3e2239de`
  and the session that started it (`58027096`), the earlier pass's orchestrator `21422696`, its
  drain `eca14b23` and its reviewer; any other session that wrote or instructed a commit on the
  subject's paths; `200fb17f`; and `c569bb71-4321-4a72-949f-63b12b8cb34e`, which started it, with
  every brief-writer that sweep started. Whoever takes the pass checks its own id against this rule
  and says so in the claim.
- **Who reviews:** one fresh Fable session or subagent started for this pass alone, by a session
  that passes rule 4's criterion, and that has not reviewed this plane before. An off-tier
  orchestrator may hold the context partition and commit the records only if it forms no finding,
  writes no severity, and is disclosed in the claim, the pointer and the verdict, with its spawn
  prompt, barred-set choice and release message in the verdict's provenance (path placeholders in
  this public repo).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch prompt:
  the item and its words, the repair notes quoted, the method, the landing steps, where the held
  sibling goes, and a note from the orchestrator (that this is a re-check and what that scopes; that
  the other repairs on the item are in scope; that `namescan`'s own fixes in the shared commit are
  not; who is barred; that the effort is named), with rules on how the brief addresses the reviewer.
  No author session contacted it.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account and verdict material met before
  writing): the item in full, its review-bar note included; **the earlier pass's brief, verdict,
  reconcile and folded sibling**, and the opening of its review log; the message bodies of
  `6aadf82c`, `09ada52b`, `2e8a0b96`, `8f1b44a4` and `90976c66`, and the `CHANGELOG.md` entries the
  first two added; most of `320/810`; lines of `420/060` and `420/080` that name this item; one
  queued brief in full and one held sibling, for house form. It read the diffs of the fix commits
  and ran probes of its own in throwaway repos. Its harness also loaded user-level instruction files
  holding private context this brief does not carry. The claims and assumptions below were written
  after that reading and may overlap it; weigh them as possibly framed. What its probes returned,
  and every question it formed, is in the held sibling.

## The subject, pinned

**Pinned at `e4f7e9dc`** (`main`, 2027-01-02). Confirm your tree holds it and that the subject has
not moved since:

```
git merge-base --is-ancestor e4f7e9dc HEAD; echo "exit=$?"
git log --oneline e4f7e9dc..HEAD -- tools/commitmsg.py tools/test_commitmsg.py \
  .githooks/commit-msg tools/commit-msg.sample tools/floor.py tools/test_floor.py \
  tools/test_precommit.py tools/namescan.py tools/quotescan.py skills/repo/hook.md \
  skills/repo/SKILL.md skills/fleet/sweep.md docs/method/GUARDS.md
```

The second line printed nothing when this brief was written. If it prints commits, whoever takes
the pass moves the pin to its own starting `HEAD` in its claim and lists them there, so that one
fixed commit is judged and the verdict names it.

**The fix commits**, in order:

| Commit | What it repaired | Read it with |
|---|---|---|
| `6aadf82c` | the MAJOR: comment-led lines, on the message plane and in history | `--path tools/commitmsg.py --path tools/test_commitmsg.py --path tools/floor.py --path tools/README.md` |
| `09ada52b` | the other repairs the item records | `--path tools --path .githooks --path skills` |

The command is `python3 tools/coldsweep.py --root . --commit <sha>` and then the paths. It prints
the subject, stat and diff. Plain `git show <commit>`, and `git log` with bodies, are barred until
act 2: they print the author's account before the diff (rule 1). Without `--path` the diff also
shows `CHANGELOG.md`.

`6aadf82c` also repaired `namescan` (the other spellings of a name, and its statement of what it
does not read), which is `160/1410`'s subject and not this pass's. Later commits changed the same
functions: `2e8a0b96` rewrote how `commits` and `commit_files` call git, and `90976c66` added
`body`. **Judge the code as it stands at the pin**, whichever commit wrote it.

**The subject:**

| What | Where |
|---|---|
| The reader | `tools/commitmsg.py`: the module docstring, `comment_char`, `clean`, `git_strips_comments`, `read_message`, `subject`, `body`, and `commits` as a reader of stored history |
| The flag guard | `tools/floor.py`: `FORBIDDEN_FLAGS`, `forbidden_flags`, and its use where the config is validated |
| The scope refusal | `tools/floor.py`: the `MSG_CHECKS` branch of the `scope` loop in the same place, and `MSG_CHECKS` |
| The note and the refusal in `main` | `tools/floor.py`: `commit_msg_hook_note`, and the `--message-file` refusal |
| The hook | `.githooks/commit-msg` and `tools/commit-msg.sample` |
| One hardening | `tools/commitmsg.py`: `commit_files` and `SHA_RX` |
| The tests | `tools/test_commitmsg.py`; `MsgPlaneTest` in `tools/test_floor.py`; `CommitMsgHookTest` in `tools/test_precommit.py`; the tests in `tools/test_namescan.py` that drive a real commit through a hook |
| What the pages say | `tools/README.md` § *commitmsg.py* and its passage on the commit-message plane; `docs/method/GUARDS.md` § *Which commits the hook plane reaches*; `skills/repo/hook.md`, `skills/repo/SKILL.md` and `skills/fleet/sweep.md` where they name this hook |

**Read for the contract, not judged as the subject:** `tools/namescan.py`, `tools/quotescan.py` and
`leakscan --messages`, the three readers that rest on `commitmsg`; `tools/floorfleet.py` where it
names `MSG_SHIM_PATH`. A disagreement between one of these and the subject is a finding, whichever
side is wrong.

## The acceptance test

Judge the fixes against these, and judge separately whether each was the right fix:

- **Every line that will land in the commit is read before it lands**, by each check on the plane,
  or the plane says what it did not read.
- **A line that will not land does not decide the answer**, in either direction: it neither trips a
  check nor satisfies one.
- **No declaration a child repo can make turns a message check into a run that read nothing** and
  still passes, except `disabled` and `advisory`, which say so.
- **A refusal tells the author what to do** that is not the bypass.

The principal's words that commissioned the checks on this plane, 2026-11-09, asked which of six to
build: *"all six, warnings at first and then move to blocking action. With a staggered turn on of
each so they dont all hit at once"*. The plane itself, the reader and the fixes are the runs'
design, not his words.

## Why it earns a re-check

- **What rests on it:** two checks read a message through this plane and turn from warning to
  blocking by date, with no edit: `namescan` on 2027-05-03 and `quotescan` on 2027-05-31. In a
  public repo they are what stands between a private name and a permanent public title.
- **Worst failure:** a line the check never read lands, under a line that says the message is clean.
- **Why nothing else would show it:** an unread line prints nothing, the tick looks the same, and a
  pushed message cannot be taken back.

## The claims the fixes make

Extracted from the code, tests and pages, not evaluated. They are the authors' claims to test, not
settled scope. Name your own load-bearing assumptions first (lens 1).

**The reader, on the message plane**
- Comment lines are removed only when git will remove them.
- With no editor git keeps them, and tells the hook so by setting `GIT_EDITOR=:`; with an editor it
  strips them.
- `commit.cleanup` is honoured: `strip` always strips; `whitespace`, `verbatim` and `scissors`
  never do.
- A `--cleanup` flag on the command line does not reach the hook, so it cannot be read there.
- A verbose commit's scissors section is removed, as git removes it after the hook.
- `core.commentChar` is honoured, and `auto` reads as `#`.

**The reader, over history**
- Git's cleanup already ran, so every line in the log is a line that landed, and all of it is read.

**The child's declarations**
- `-h`, `--help` and every prefix of it are refused through `flags`, so a check cannot be turned
  into its usage text.
- A `scope` on a message check is refused at load, because it could only skip the check.
- No child repo declared either, so no exit code moved.

**The rest**
- The refusal test now tells the floor's own refusal from a scanner's complaint.
- The hook gives the remedy for a missing `python3` before the bypass, and its sample is identical.
- `commit_files` passes git only a full commit id, followed by `--`.
- The pages name all three hooks, and say that a clone without this one is told on each commit.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** What the reader returns is what lands. Build the matrix on this machine's git: every way a
  message is given, with and without an editor, against every setting that changes what git does to
  it afterwards. For each cell compare the text the reader returned with `git log -1 --format=%B`,
  in both directions.
- **A2.** `GIT_EDITOR` in the hook's environment is a sound signal of what git will do. Ask who else
  sets it, and what the reader does when they have.
- **A3.** The reader and git agree on what a comment line is, what a scissors line is, and what a
  line is.
- **A4.** What the docstring says cannot be read truly cannot, and everywhere that promises cover
  says so too.
- **A5.** Reading history as stored changed nothing for its three readers that it did not mean to.
- **A6.** No argument a child can write under `flags` makes a message check read nothing, or read
  something else, and still exit 0. Carry each through a real config, a real floor run and a real
  commit, not the function alone.
- **A7.** The refusals of `flags` and `scope` refuse nothing a child legitimately needs, and what
  they print tells it what to do.
- **A8.** No other key of `.atelier-floor.json`, and nothing else a child holds, reaches the outcome
  the two refusals close.
- **A9.** The tests would notice. Break one thing at a time in a scratch copy and record which go
  red. Say of each test whether it drives git's own behaviour or a stand-in for it.
- **A10.** No message, path, branch name or git setting makes the reader hang, run something it
  should not, or print what it should not.
- **A11.** The code, its comments, the README, `GUARDS.md` and the skills say the same thing about
  each fix, at the strength the evidence supports.

## Scope

The fixes, whole: the intent behind each, its decisions and assumptions, its code, its tests, its
text and its behaviour. The lenses organise it; they do not bound it. What a fix changed and nobody
has reviewed is in scope even where no finding asked for it. Anything not named a non-goal is in
scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the parts of the plane no fix commit touched, except where a fix now rests on them;
`namescan` as a scanner, its repairs in `6aadf82c` included (`160/1410`); `quotescan` and
`leakscan --messages` as scanners, and the repairs of `2e8a0b96` recorded there (`160/1420`); and
the one thing the item records as the principal's open choice, whether a message check that exits
clean without its count line should fail. A fault in any of these that reaches one of the fixes is
a finding. A MAJOR met outside the delta is still reported, marked as outside it.

## The four lenses

1. **Approach & assumptions.** Is predicting git's cleanup the right design, against reading the
   text both ways, or reading what landed straight after? Is a list of refused arguments the right
   shape for checks with so few options? Is the fix at the right place, or does it treat one
   symptom?
2. **Correctness & quality.** Drive the hook with real commits; do not reason about it. Build the
   repos under a throwaway `HOME`, with a made-up term list named by `ATELIER_LEAKSCAN_TERMS` and a
   config that declares the repo public, or `namescan` is out of scope and proves nothing.
3. **Completeness / harvest.** Every reader of a message, every setting git consults when it cleans
   one, every argument form argparse accepts, every page that says what this plane reads (V3). One
   home for each (V4); the pages agree with the code and each other (V5).
4. **Security & privacy**, mandatory. Treat the message, the branch name, the repo's git settings
   and the child's config as written by someone who wants a name to land unread. Then the other way:
   what the plane prints into a terminal or a public CI log. Check the likely vectors against open
   catalogues (OWASP Top 10 and ASVS; CWE-20, CWE-88, CWE-117, CWE-184, CWE-436, CWE-1333), not from
   memory. `/security-review` reads a pending diff and this pass has none: aim it at the files by
   adding them to an empty scratch repo, or discharge it in one line with grounds. Never run it with
   this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## The fixes to confirm

This is **act 2 work**: a prior verdict may not be opened before act 1 is committed. In act 1, judge
the code and text as they stand, so that your own view of each fix exists first.

In act 2, open `docs/reviews/2026-11-14-0258-commit-message-plane-cold.md`, find the findings, and
say of each whether it is **fixed as counselled, fixed another way, partly fixed or not fixed**,
with the evidence. Re-drive the finding's own probe on the pin, and on the tree before the fix to
show that the probe still tells them apart.

| Finding | Fixed in |
|---|---|
| `MP1`, the MAJOR | `6aadf82c` |
| `MP2` (first half), `MP3`, `MP4`, `MP5`, `MP7` (b) to (d), `MP8`, `MP9` | `09ada52b` |
| `MP7` (a) | recorded as already met by `floorfleet`'s `MSG_SHIM_PATH`; confirm it |
| `MP6` | no repair note on the item; say where it stands |

**For `MP1`, also say** whether what it was about is now safe to rely on, whether the fix was
narrower than the finding, and what the fix put in its place that could fail silently. Say whether
the two dates should stand on the plane as it is. The other repairs need their evidence and one
line each.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2027-01-02 UTC at `e4f7e9dc`, from the
worktree root, with Python 3.14.6 and git 2.50.1 (Apple Git-155); its results are in the held
sibling. Read exit codes explicitly. Check `uptime` first.

```
(cd tools && nice -n 10 python3 -m unittest test_commitmsg); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_floor.MsgPlaneTest); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_precommit.CommitMsgHookTest); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_namescan); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_quotescan); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_floor); echo "exit=$?"
python3 tools/floor.py --selftest; echo "exit=$?"
python3 tools/floor.py --plane msg --list --root .; echo "exit=$?"
python3 tools/floor.py --plane msg --root .; echo "exit=$?"
diff .githooks/commit-msg tools/commit-msg.sample && echo IDENTICAL
python3 tools/leakscan.py --messages --root .; echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2027-01-02-1144-commit-message-plane-fixes-recheck-cold.md \
  --commit 6aadf82c --commit 09ada52b; echo "exit=$?"
```

The third `floor.py` line is meant to refuse. The whole `test_floor` module runs for many minutes on
a busy machine: give it a long timeout, or run its 28 classes by name, every one of them, as the
brief-writer did. Use the dotted names only from inside `tools/`, as above:
`python3 -m unittest tools.test_<name>` raises `ModuleNotFoundError` here.

**That each fix's tests fail on the code before it** is a recorded proof. Re-drive it:

```
mkdir -p "<scratchpad>/b1" "<scratchpad>/b2"
git archive 6aadf82c^ tools | tar -x -C "<scratchpad>/b1"
git archive 09ada52b^ tools .githooks skills docs .atelier-floor.json | tar -x -C "<scratchpad>/b2"
cp tools/test_commitmsg.py "<scratchpad>/b1/tools/test_now.py"
cp tools/test_floor.py "<scratchpad>/b2/tools/test_now.py"
(cd "<scratchpad>/b1/tools" && python3 -m unittest test_now); echo "exit=$?"
(cd "<scratchpad>/b2/tools" && python3 -m unittest test_now.MsgPlaneTest); echo "exit=$?"
```

The checklist line prints the reviewer's checklist: work through it. Every "probed", "measured" and
"checked when this was written" in the code's comments, the pages and the item is a recorded proof
in scope (V2), the two probes over 24 child repos among them. List any that cannot be re-driven,
with the reason.

**Live reads, all read-only:** this repo's own history; the local child checkouts, for what each
declares under `flags` and `scope`, whether it carries the hook, and what the message plane says
there of a made-up message file. Report those by count alone, and name no repo.

**NOT RUN, and not to be run:** a commit, a push or a hook install in any real repo; an edit to a
child's config; a real pushed range on GitHub. Say in the verdict what each would have shown.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why.
- Build every repo, hook and message under your scratchpad, with a throwaway `HOME` and
  `GIT_CONFIG_NOSYSTEM=1`, and delete them when you finish. Your own shell may already hold a
  `GIT_EDITOR`: read it, and set or unset it in each probe on purpose.
- Your review worktree is read-only to you except for THIS file. Other sessions are live on this
  machine: touch nothing outside your worktree and scratchpad, and stop only processes you
  started, by the process id you recorded, never by name.
- Give a probe of slow input its own limit (`ulimit -t`), so a hang is a result and not a stall.
- Run the worktree's own copies (`python3 tools/<x>.py`), never an installed tool by bare name.
- Use made-up names only. Never print a term from a real term list, and quote no line from a child
  repo.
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
under `docs/roadmap/` beyond its title, `160/1390` above all; `CHANGELOG.md`, whose entries carry
the authors' account of each change; and every commit's message body. A probe that reads this repo's
history through the tool under test reads messages by machine; print counts from it, not text.

The subject's own comments, tests and pages cite earlier findings by id (`160/1390 MP1`) and say why
the code is as it is. That is the subject, and reading it is never barred. Treat each as a claim,
and do not follow the id to its verdict before act 2.

The held sibling, `2027-01-02-1144-commit-message-plane-fixes-recheck-cold.deferred.md`, is kept
outside the tree and released to you once act 1 is committed. Do not look for it.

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
2. **Act 1.** Name your own assumptions; then the reader on the message plane, the reader over
   history, the two refusals, the hook and the smaller repairs, the pages; then the four lenses,
   A1–A11 and V1–V7. Write each part down before the next is opened. Findings are numbered `GK1`…,
   each with its evidence and a counselled fix, below a `---` divider in this file, with a
   provisional verdict. The orchestrator commits them unrevised. That commit is the point after
   which barred material may be read.
3. **Act 2.** Confirm the fixes as the table above asks. Read the repair notes on the item and the
   `CHANGELOG.md` entries for the fix commits, and say where the code and its record disagree. Then
   the released sibling: say for each seeded question whether act 1 already answers it, and add any
   finding it surfaces as formed at reconcile.
4. **The effort is read back** (§ *The reviewer's effort*) before the verdict is accepted.
5. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md` § *The
   lifecycle* step 3): one verdict for the whole subject, with a line of its own for `MP1`, naming
   each new finding's class (issue, or which kind of risk) as § *When a finding is fixed before use*
   asks, and saying whether the chain of passes on these fixes closes here. Record your method
   beside the findings: what you examined, in what order, for which check, each with its exact
   command or file and line and its result, and what you left out and why.
6. The sibling is folded in below the verdict, verbatim, and the held copy deleted once the fold is
   checked.
