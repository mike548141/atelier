# Cold pass at "high" effort — the whole of `ccfleet`, `modelguard` and the `/atelier:` subject skills, as they stand (`160/2250`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2250-full-rerun-at-high-ccfleet-modelguard-subject-skills.md`
**Status:** QUEUED, 2027-01-02 UTC — briefed, not started; waiting on the principal's approval of
the review tier. No pass, no review-tier model and no cold read has been started.

Briefed 2027-01-02 UTC by a headless Opus 5.6 brief-writer (transcript `14083d49`, messaging name
`atelier-6b`), started by a fleet health sweep, writing this brief only. It runs only in a drain
the principal orders.

Started by: c569bb71-4321-4a72-949f-63b12b8cb34e

**Pass type:** code, design and doctrine cold pass, per `docs/method/REVIEW.md` rule 4. The
subject is a tool that starts unattended sessions, a hook that judges every shell command, and
skills whose text a model takes as its instructions. Skills, prompts and gates are doctrine by
function (rule 3), so every finding is the principal's to decide.
**Whole subject, not a delta.** Everything in the files named below is in scope, whoever wrote it
and whenever it landed. The principal ordered this pass on 2026-12-20, so whether it is owed is
not a question for it.
**Tier:** Fable, the newest version there is, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Effort:** `high`, named before the reviewer is spawned and read back from the reviewer's own
transcript before its verdict is accepted (§ *The reviewer's effort*).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Finding prefix:** `WH` (`WH1`, `WH2`, …; no use under `docs/reviews/`, `docs/roadmap/` or
`CHANGELOG.md` when this brief was written). Confirm it is still free and say so in the verdict.
**Size of this pass:** very large: about 5,540 lines of `ccfleet`, 3,066 of its man page, 876 of
`modelguard.py` with the tokeniser it imports, about 3,090 lines of skill text in 35 files, and
about 6,800 lines of tests. Too much to read well as one undivided read, so it is split into seven
named parts (§ *The reading, in seven parts*). All seven are one pass with one verdict. None is
optional and none is sampled.

## The reviewer's effort

This pass exists to read the subject at a known effort, so a verdict whose effort was not read
back is not accepted.

1. **Before the spawn**, the orchestrator sets the effort to `high` for the reviewer itself. A
   subagent on another model does not reliably take its parent session's setting. In the Claude
   Code version on the brief-writer's machine (2.1.358), `CLAUDE_CODE_EFFORT_LEVEL=high` was set in
   the environment and recent review-tier subagents recorded `high`. Say in the claim how it was
   set.
2. **After act 1 is saved, and again before the fold**, the orchestrator reads the effort each
   step recorded in the reviewer's own transcript
   (`<Claude config dir>/projects/<folder>/<session>/subagents/agent-<id>.jsonl`), which prints no
   message text:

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

- **Authors of the work under review:** many sessions, from 2026-11-14 to 2026-12-28. Named in the
  records the brief-writer read: `559edaec`, `84b7932e`, `64f984ac`, `19378351`, `523be3be`,
  `0ee74059`, `b04df0da`, `5e236e34`, `608d8123`, `4ccec293`, `3649656e`, `73f853c9`, `862b74c2`,
  `a8aa51a3`, `f19ce704`, `7191800f`, `4817868d`, `722ac2e2` and `79165f65`, with the workers each
  started. That list was gathered from the board, not proved complete.
- **Who wrote this brief:** brief-writer `14083d49` (Opus 5.6). It wrote no part of the subject.
  **Off-tier for review, disclosed: it forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** every session named above and everything it
  started or instructed; any other session that wrote or instructed a commit on the subject's
  paths; `14083d49`; and `c569bb71-4321-4a72-949f-63b12b8cb34e`, which started it, with every
  brief-writer that sweep started. Whoever takes the pass checks its own id against this rule and
  says so in the claim.
- **Who reviews:** one fresh Fable session or subagent started for this pass alone, by a session
  that passes rule 4's criterion, and that has not reviewed this subject before. An off-tier
  orchestrator may hold the context partition and commit the records only if it forms no finding,
  writes no severity, and is disclosed in the claim, the pointer and the verdict, with its spawn
  prompt, barred-set choice and release message in the verdict's provenance (path placeholders in
  this public repo).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch prompt:
  the item, its words, the method, the landing steps, where the held sibling goes, and a note from
  the orchestrator (that the principal ordered the pass; that it is a whole subject at a pinned
  commit; that `160/580`'s re-check joins it; that the reading may be split and no part dropped;
  that the effort is named), with rules on how the brief
  addresses the reviewer. No author session contacted it.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): the items
  `160/2250`, `160/580`, `160/1450`, `160/1790`, `160/1800` and `160/1810` whole or nearly so,
  parts of `160/1820`, `160/1870`, `160/1980`, `160/2070`, `160/2160`, `160/2280`, `320/1200`,
  `115/580`, `115/590`, `210/660` and `210/850`, with the tallies and one-line findings they
  carry; the commit subjects on the subject's paths; two queued briefs and one held sibling, for
  house form. It opened no verdict's findings in full. Its harness also loaded user-level
  instruction files holding private context this brief does not carry. The claims and lens prompts
  below were written after that reading and may overlap it; weigh them as possibly framed.
  Everything evaluative it formed is in the held sibling.

## The subject, pinned

**Pinned at `743debac`** (`main`, 2027-01-02). Confirm your tree holds it and that the subject has
not moved since:

```
git merge-base --is-ancestor 743debac HEAD; echo "exit=$?"
git log --oneline 743debac..HEAD -- instruments/ccfleet instruments/man/ccfleet.1 \
  instruments/ccfleet.example.json instruments/fixtures/review_queue_reference.py \
  instruments/claudecall.py instruments/ccstore.py instruments/atelier-menu \
  instruments/test_ccfleet.py instruments/test_ccfleet_dp.py instruments/test_ccfleet_status.py \
  tools/modelguard.py tools/commandwords.py tools/test_modelguard.py \
  tools/test_subject_skills.py skills .claude-plugin
```

The second line printed nothing when this brief was written. If it prints commits, whoever takes
the pass moves the pin to its own starting `HEAD` in its claim and lists them there, so that one
fixed commit is judged and the verdict names it. Plain `git show <commit>` and `git log` with
bodies are barred until act 2: they print the author's account before the diff (rule 1).

**The board item says `instruments/ccfleet/`; there is no such folder.** `instruments/ccfleet` is
one executable Python file. This brief reads "the whole of" it as that file and what ships with it.

**The subject (read whole, judged):**

| What | Files |
|---|---|
| `ccfleet` | `instruments/ccfleet`, `instruments/man/ccfleet.1`, `instruments/ccfleet.example.json`, `instruments/fixtures/review_queue_reference.py`, and its three test files |
| `modelguard` | `tools/modelguard.py`, `tools/test_modelguard.py`, `tools/fixtures/claude-help-2.1.302.txt`, and the names it imports from `tools/commandwords.py` |
| The subject skills | every file under `skills/` (`fleet`, `repo`, `review`, `session`, `work`, `worktree`), `instruments/atelier-menu/`, `.claude-plugin/`, and `tools/test_subject_skills.py` |

**Read for the contract, not judged as the subject:** `instruments/claudecall.py` and
`instruments/ccstore.py` (what `ccfleet` launches and reads through); `instruments/README.md`'s
`ccfleet` row and `tools/README.md` § *`modelguard.py`*; `tools/test_session_close_single_source.py`,
`tools/test_work_run_single_source.py` and `ReviewBriefSkillTest` in `tools/test_templates.py`; and
the doctrine the subject compresses or obeys: `docs/method/REVIEW.md`, `ECONOMICS.md`,
`CONCURRENCY.md` § *Orchestrated queue runs*, `AUTONOMY.md` § *Always confirm*,
`PROPAGATION.md` § *The standard child doctrine block*, `RECORD.md`, `COMMUNICATION.md`,
`docs/build/REPO-STANDARD.md` and `docs/method/session-open/session-open-prompt.md`. A
disagreement between one of these and the subject is a finding, whichever side is wrong.

**Runs beside.** `160/1960` (`modelguard`'s runners), `160/2000` (`/atelier:fleet plan` and
`ccfleet close`), `160/2060` (`ccfleet`'s weekly reset and the queue contract), `160/1770` (the
skill lists) and `160/2230` (`/atelier:session adopt`) are briefed, unrun passes on earlier deltas
inside this subject. They do not narrow this pass: judge that code here as it stands. Whether this
verdict also closes any of them is the principal's.

## Why it earns a review

The principal ordered it. What rests on the subject, and how each part fails in silence:

- **`ccfleet`** starts unattended sessions in every listed repo with the operator's git and forge
  credentials, decides whether a review's verdict was clean, releases its claim and removes its
  worktree. Its worst failures: an unfinished or off-tier review read as a finished one; a
  session's unlanded work removed; a session given more than the config grants; a private name or
  file reaching a public repo's session. Each leaves a log that reads as normal.
- **`modelguard`** is a live hook on every shell and agent call where it is wired. A launch it
  misreads goes through on a tier nobody chose and nothing is logged; a hook that cannot start
  may let every call through and look the same.
- **The skills** are instructions. A wrong sentence is obeyed in every repo and by every plugin
  user, and the tests pin phrases, not what a model does on reading them.

## The reading, in seven parts

Work them in this order. **After each part, write its findings and its checks to the draft (and
the review log, where the orchestrator gives one) before opening the next**, so that nothing read
early is lost by the time the last is done. Part 0 is first because lens 1 is.

| Part | What is read whole | Lines at the pin |
|---|---|---|
| **0. Approach** | `ccfleet`'s docstring, `man ccfleet` DESCRIPTION and THREATS, `modelguard`'s docstring, the six `SKILL.md` routers. Name your own load-bearing assumptions before anything else | docstring: `ccfleet` 2–467 |
| **A. A session: grant, prompt, launch, verdict** | `ccfleet`'s config, settings, imports, prompt rendering and private-name guard, git facts, landing text, launch, harvest, result files, worktree removal, `run_one` | 468–1222, 1454–2541 |
| **B. Drivers and the queue** | locks, children, the governor, pacing, spend limits, `drive`, `drain`, the pass, resume and fold, and the reference queue | 1223–1291, 2542–3773, 4210–4387 |
| **C. Readings** | the machine, `plan`, `close`, `status`, `check`, the command line, the example config, and the whole man page against the code | 1292–1453, 3774–4209, 4388–5540 |
| **D. `modelguard`** | the hook, the tokeniser names it imports, its deny and pass tables and the saved help | whole files |
| **E. Review and work skills** | `skills/review/` (seven files) and `skills/work/` | whole files |
| **F. Fleet skills and prompts** | `skills/fleet/` (ten files) | whole files |
| **G. Repo, session and worktree skills, and the plugin** | `skills/repo/`, `skills/session/`, `skills/worktree/`, the menu and the manifests | whole files |

The three `ccfleet` test files are read with parts A, B and C, and `test_subject_skills.py` with E,
F and G: each test beside the code or text it holds. Then read **across** the parts: every promise
a skill makes about `ccfleet` against the code, and every prompt's final block against the reader
that parses it.

**A part that cannot be finished is named NOT DONE beside the verdict, with what was not read.**
The pass is then unfinished: it is resumed by the same reviewer, never handed to another as if
complete, and never closed on the parts that were done.

## The claims the work makes

Extracted from the code, man page and skills, not evaluated. They are the authors' claims to test,
not settled scope. Name your own load-bearing assumptions first (lens 1).

**A. A session**
- The config is the whole grant: no user-level settings load, a session gets them less their allow
  rules, default mode, extra directories and approving hooks, and everything that still widens it
  is named by `check` or printed at launch.
- A public or unknown-visibility repo's session is never told a configured private name, is given
  no imported instruction file, is not told where one is, is denied reading it, and has auto memory
  switched off.
- An end is clean only when the session exited 0, its log flags no error, and its `RESULT:` line
  stands in the final-output shape. A cut-off session, a quoted line, a line of narration and an
  ambiguous report never read as `DONE`.
- A clean word that left unlanded work reads `UNLANDED`. No worktree is ever removed by force, or
  while it holds uncommitted files or commits on no remote branch.
- Every session has a known id before it starts. One whose launcher died is found, and no second
  session is started in its worktree.
- A placeholder nothing fills refuses the launch.

**B. Drivers and the queue**
- Nothing starts without headroom, after the reset, past a stop file, or while another driver holds
  the `kit_dir`. The governor only withholds starts.
- A spend limit that cannot be measured never reads as room, and no limit stops a running pass.
- A drain starts nothing until this run's whole ranking is sealed. The queue refuses a brief to the
  session that wrote it and to the one that started its writer.
- A failing queue is never read as an empty one. A refused claim is not a bad end. Three unclean
  ends in a row stop the drain.
- A resume and a fold run after the reset only for a pass that started before it, and write the
  pass's own result file.

**C. Readings**
- `plan`, `close` and `status` start no session and write nothing under `kit_dir`. An unreadable
  value is said to be unknown, never zero and never fine.
- `/usage` calls no model. The man page and `--doc` state what the code does, exit codes included.

**D. `modelguard`**
- Every Agent call but a fork, and every `claude` launch it can see in a Bash command, names a
  model or is refused with a reason the session can act on.
- What it does not see is listed in full in its docstring, and each bypass found is in the deny
  table.
- It never blocks on a malformed payload, and a command that names `claude` and cannot be parsed is
  denied.

**E. Review and work skills**
- `plan.md` is the one finder, ranker and router of owed reviews; nothing else repeats it.
- `brief.md` compresses `REVIEW.md` and never contradicts it.
- The pass, resume and fold prompts carry everything their session needs with no path into the
  skill, keep the reviewer partitioned from the held sibling, bar trimming a review, and bar
  telling the reviewer why anyone might want it trimmed.
- `work run` and `session close` hold no rule of their own: they run the principal's committed
  prompt, and say when an edit to it is pending.
- Words a model composed are never taken as the principal's.

**F. Fleet skills and prompts**
- A sweep touches only repos the config lists and never another owner's; each repo's work bills
  that repo.
- `ground-rules.md` is the one home of the rules every fleet prompt carries.
- A commit refused on content ends the job; the worker never rewords past it.
- Nothing is deleted that is not proved spent.

**G. Repo, session and worktree skills**
- A bare subject, or a first word not in the table, shows the menu and runs nothing.
- Each router's grant is the narrowest that lets it work.
- `repo create` stamps no identity of its own and fabricates nothing. `repo hook` fails closed and
  asks before replacing a repo's own hooks.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** The final-output shape separates a real verdict from every other text a session can end
  on. Feed `harvest` and `result_word` reports a real prompt's session could write, and try to get
  `DONE` from one that was not, and no verdict from one that was.
- **A2.** "On some remote branch" means landed. Follow a clean end through `unlanded_work`, the
  release and the worktree's removal for a commit that is pushed but not on the mainline.
- **A3.** `--setting-sources project,local` with a written `--settings` file leaves nothing of the
  operator's grants in the session, in the installed Claude Code and not only in the version the
  comments name.
- **A4.** What keeps a private name out of a public session is complete: the prompt, the appended
  instructions, the notes that replace imports, the deny rules, auto memory, the environment and
  plugins.
- **A5.** A process id and a command line identify a live session or driver well enough to refuse,
  sweep or report on.
- **A6.** The queue contract is kept by text alone wherever an adopter writes its own queue. Trace
  each refusal from the line a brief-writer writes to the field the queue compares.
- **A7.** The set of running passes, the meter and the reset a driver acts on agree after a crash,
  a restart, a changed config and a week's turn.
- **A8.** `modelguard` fails closed as a hook, not only as a function: consider how Claude Code
  treats a hook that exits with an error, cannot import a sibling or is not found.
- **A9.** The saved `claude --help` still describes the installed CLI well enough for the flag and
  subcommand tables to judge today's launches.
- **A10.** A model that reads a router obeys "the first word only", and the grant bounds it if it
  does not.
- **A11.** The prompts carry what `REVIEW.md` now requires of a pass. Compare them clause by
  clause, in both directions, including what this brief had to add by hand.
- **A12.** A phrase pinned by `test_subject_skills.py` holds the rule it names. Keep the phrase,
  invert the sentence around it in a scratch copy, and see what still passes.
- **A13.** `ccfleet` is one file of 5,540 lines, with a docstring of about 465 lines and a
  3,066-line manual that restate each other. Is that the right shape, or is it a cause of defects you found?

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in
scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** `tools/sessionguard.py`, its engine and `commandwords.commands()` (`160/2160`),
beyond what `modelguard` imports; `ccclose`, `ccopen`, `cclive`, `ccci`, `pins.py`, `floorfleet.py`
and the floor's scanners themselves, beyond whether the subject describes and calls them truly;
`ADOPT.md` (`160/2230`), beyond whether `skills/session/adopt.md` matches it; the wording of
doctrine pages the subject does not contradict; an adopter's private queue and config, which are
outside this repo.

## The four lenses

1. **Approach & assumptions.** Are these the right tools in the right shape: one launcher for both
   sweeps and reviews, a text-reading hook as the guard on a launch, prose as the program a drain
   runs? Where the subject rests on a model obeying a sentence, is there a mechanical check that
   could hold it, and does the text say which it is?
2. **Correctness & quality.** Drive the functions; do not reason about them. Build synthetic repos,
   a stand-in `claude` and a made-up config under your scratchpad, as the test files do, and run
   `run`, `drive`, `drain`, `pass`, `resume` and the fold shape end to end, each through a clean
   end, a cut-off, a signal to the launcher, a refused release and an interrupted driver. For
   `modelguard`, write launches it should refuse and ordinary commands it should pass, beyond the
   two tables, and judge it both ways (`REVIEW.md` § *A narrowing is judged both ways*). Break one
   thing at a time in a scratch copy of each file and record which tests go red.
3. **Completeness / harvest.** Every command, flag, exit code, config key, variable and result word
   in the code appears in the man page, `--doc`, `--help`, the README row, the example config and
   the skills that use it, and the other way round (V3, V4, V5). Every `{PLACEHOLDER}` in every
   prompt is filled by what launches it and listed where the skill says to look. Every command a
   skill tells a session to run exists, with those flags, from the folder it will be in.
4. **Security & privacy**, mandatory. Who can steer an unattended session and what bounds it;
   prompt injection through a brief, a jobs file, a queue row, a repo's own instruction or settings
   files; argument and path injection through repo names, labels, items, branches and session ids;
   the files `ccfleet` writes, their modes and how long they live; the grant each router gives;
   the credentials in reach. Check the likely vectors against open catalogues (OWASP Top 10, its
   LLM list, ASVS), not from memory. This repo is public: confirm the subject names no private
   repo, host, client, person or estate fact (`docs/PERSONAL-DATA.md`). `/security-review` reads a
   pending diff and this pass has none: aim it at the Python files by adding them to an empty
   scratch repo, or discharge it in one line with grounds. Weigh a clean pass over markdown as
   nothing. Never run it with this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## The fix to confirm: `160/580` `RB1`

`160/580`'s owed re-check joins this pass. It is **act 2 work**: a prior verdict may not be opened
before act 1 is committed. In act 1, judge `skills/review/brief.md` against `REVIEW.md` rules 3 and
4 as you judge the rest of part E.

In act 2, open
`docs/reviews/2026-10-16-1550-review-brief-applies-nothing-cold.md`, find `RB1`, and say whether it
is **fixed as counselled, fixed another way, partly fixed or not fixed**, with the evidence. The
fix is `9e4b255d` (`skills/review/brief.md`, `tools/test_templates.py`, `CHANGELOG.md`). Break it in
a scratch copy and see its test fail. The same item also owes a re-check of `RB5`, `RB6` and `RB9`
(`6b4a6c13`, and the changelog entry that item names): confirm those the same way, so the item
holds one answer. Name each by its id in the verdict.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2027-01-02 UTC at `743debac`, from the
worktree root, with Python 3.14.6 on `PATH`; its results are in the held sibling. Read exit codes
explicitly. Check `uptime` first, run one suite at a time in the foreground, and give
`test_ccfleet` a long timeout: it is much the longest.

```
(cd tools && nice -n 10 python3 -m unittest test_modelguard); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_commandwords); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_subject_skills); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_session_close_single_source); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_work_run_single_source); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_templates); echo "exit=$?"
(cd instruments && nice -n 10 python3 -m unittest test_atelier_menu); echo "exit=$?"
(cd instruments && nice -n 10 python3 -m unittest test_claudecall); echo "exit=$?"
(cd instruments && nice -n 10 python3 -m unittest test_ccstore); echo "exit=$?"
(cd instruments && nice -n 10 python3 -m unittest test_ccfleet_dp); echo "exit=$?"
(cd instruments && nice -n 10 python3 -m unittest test_ccfleet_status); echo "exit=$?"
(cd instruments && nice -n 10 python3 -m unittest test_ccfleet); echo "exit=$?"
CLAUDE_CONFIG_DIR="<an empty scratch folder>" python3 instruments/ccfleet \
  --config instruments/ccfleet.example.json check; echo "exit=$?"
echo '{"tool_name":"Bash","tool_input":{"command":"claude -p hi"}}' \
  | /usr/bin/python3 -I tools/modelguard.py; echo "exit=$?"
python3 instruments/atelier-menu/menu.py review; echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2027-01-02-0416-full-rerun-ccfleet-modelguard-subject-skills-cold.md
```

The last line is the reviewer's checklist: work through what it prints. It takes no `--commit`,
because the subject is not a landing. The whole `tools/` and `instruments/` suites were not run by
the brief-writer; CI runs them at the landing commit.

Every "checked against", "found on a real run", "measured" and "tested on" in the code's comments,
the man page and the skills is a recorded proof in scope (V2). Re-drive each that can be, and list
those that cannot with the reason.

**Live reads, all read-only:** `claude --version` and `claude --help` (for A9 and part D);
`python3 instruments/ccfleet status --machine`; the installed CLI's own text, where a claim is about
what it does. Optional, and said in the verdict if used: `ccfleet meter` against a made-up config,
which starts the CLI's `/usage`; one bare `/atelier:<subject>` in a headless session on a named
model that is not the review tier, to see the menu and nothing else. The brief-writer ran neither.

**NOT RUN, and not to be run:** a real `run`, `drive`, `drain`, `pass` or `resume` against a real
repo, a real config or the real `claude`; any queue command of a real queue; `/atelier:fleet`,
`/atelier:review run`, `/atelier:work run`, `/atelier:session close` or `/atelier:repo create`
carried out for real; anything that pushes, opens a pull request or writes to GitHub; any change to
the live hook or to user-level settings. Say in the verdict what each would have shown.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why.
- **Never print a secret**, or what the operator's own settings or instruction files hold. Point
  `CLAUDE_CONFIG_DIR` and `HOME` at a scratch folder for every probe that reads them, and delete
  your captures when you finish.
- Your review worktree is read-only to you except for THIS file. Other sessions are live on this
  machine: touch nothing outside your worktree and scratchpad, and stop only processes you
  started, by the process id you recorded, never by name.
- Run the worktree's own copies (`python3 instruments/ccfleet`), never an installed tool by bare
  name: the one on `PATH` may be another checkout's.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is on
rule 2's barred list. Skip the hand-up pull request step too.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's act-1 findings are committed -->

Barred until act 1 is committed: `docs/sessions/`; every other file in `docs/reviews/`; every item
under `docs/roadmap/` beyond its title; `docs/method/census/`, whose pages list defects others
found in these files; `CHANGELOG.md`, whose entries carry the authors' account of each change; and
every commit's message body.

The subject's own comments and tests cite earlier findings by id (`RK3`, `PK4`, `DP2`) and say why
the code is as it is. That is the subject, and reading it is never barred. Treat each as a claim,
and do not follow the id to its verdict before act 2.

The held sibling, `2027-01-02-0416-full-rerun-ccfleet-modelguard-subject-skills-cold.deferred.md`,
is kept outside the tree and released to you once act 1 is committed. Do not look for it.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root "<your worktree>" \
  --also-exclude docs/roadmap \
  --also-exclude docs/reviews \
  --also-exclude docs/method/census \
  --also-exclude CHANGELOG.md \
  "<pattern>"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the pin and the empty since-line, reproduce the re-run lines, and print the checklist.
2. **Act 1.** Part 0, then A to G in order, each written down before the next is opened; then the
   read across the parts, the four lenses and V1–V7. Findings are numbered `WH1`…, each with its
   part, its evidence and a counselled fix, below a `---` divider in this file, with a provisional
   verdict. The orchestrator commits them unrevised. That commit is the point after which barred
   material may be read.
3. **Act 2.** Confirm `RB1`, `RB5`, `RB6` and `RB9` (above). Then open the earlier passes on this
   subject (`160/1450`, `160/1790`, `160/1800`, `160/1810`, `160/1820`, `160/1870`, `160/1980` and
   `160/2070` point at them): say which of their findings still stand in the code at the pin, and
   which of yours they already held. Then the released sibling: say for each seeded question
   whether act 1 already answers it, and add any finding it surfaces as formed at reconcile.
4. **The effort is read back** (§ *The reviewer's effort*) before the verdict is accepted.
5. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md` § *The
   lifecycle* step 3), one verdict for the whole subject with one line each for `ccfleet`,
   `modelguard` and the skills, naming each finding's class (issue, or which kind of risk) as
   § *When a finding is fixed before use* asks. Record your method beside the findings: what you
   examined, in what order, for which check, each with its exact command or file and line and its
   result, and what you left out and why.
6. The sibling is folded in below the verdict, verbatim, and the held copy deleted once the fold is
   checked.
